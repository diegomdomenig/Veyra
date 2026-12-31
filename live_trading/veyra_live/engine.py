"""The loop: every few seconds, look at the time and the state and do what is due.

A round is always the same. The broker's orders and positions are read once. The rules say what they decided; a decision
gets its shares and becomes lots that *want* something until a certain moment. Then, for every stock, what the lots want
is set against what they have (``plan``), and the difference is ordered. The hedge ETFs follow the stocks held.

What a restart could not find again is in the journal, so it goes on at any minute where the last round stopped; the
engine itself only remembers prices, what it has said, and since when something is odd. Every step may run twice without harm: what is on its way is in the journal before it is sent, and counts.
"""

from __future__ import annotations

import logging
import math
import sqlite3
from collections import defaultdict
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta
from typing import Protocol

from . import model, settings, size
from .broker import CLOSE, DEAD, MARKET, OPEN, Asset, BrokerError, Order, State, Unknown
from .guard import Guard, Picture
from .journal import HEDGE, STOCK, WAITING, Journal, Lot
from .model import LAST_OPEN, Decision, Norm
from .outbox import ENTRY, EXIT, Outbox
from .outbox import HEDGE as FOR_HEDGE
from .plan import Want, plan
from .settings import ETFS, KILL, LIMITS, NY, PAYING, SIZING, TIMES, Limits, Sizing

log = logging.getLogger(__name__)

BLIND = timedelta(seconds=60)  # positions older than this: no new trades
FILL_WITHIN = timedelta(minutes=3)  # an entry at the market that takes longer is in a halt: cancelled
PATIENCE = 10  # minutes after which an event of the session is too old to trade
CATCH_UP = timedelta(minutes=5)  # after the bell: until then the market gives what the opening auction did not
FIRST = timedelta(seconds=60)  # after the bell: until then the auction may still answer
HEDGE_FROM = timedelta(seconds=10)  # after the bell
AUCTION_TOLD = timedelta(minutes=2)  # after the bell: what became of the limit orders of the opening auction
PRACTICE = timedelta(minutes=30)  # before an early close: no new trade of the practice any more
ASSETS_AGE = timedelta(hours=1)  # what can be shorted is asked again after this
NOTHING = Asset("", False, False)
LAST = timedelta(minutes=10)  # before the close: no time to lose
BARE, BARE_FOR = 0.02, timedelta(minutes=3)  # more hedge than this share of the capital missing for longer: no new trades
ODD = 0.05  # positions we cannot explain, as a share of the capital: beyond, or with more than ``ODD_MOST`` names, no new trades
ODD_MOST = 5
WRONG = (-0.45, 0.8)  # price against the previous close beyond which it looks like a split that the norms missed
TRIES, WAIT = 3, timedelta(seconds=10)  # an entry that is refused is tried so often, with so long in between
ETF_PAUSE = timedelta(seconds=15)  # between two orders in one hedge ETF
STRAY = timedelta(seconds=60)  # so long a difference in an ETF must stand before our book follows: positions come after fills
SPLITS = (1.5, 2, 3, 4, 5, 10)  # so many times our shares, or as few: perhaps a split, which is not taken for stray shares
FEW = 5  # a difference of so few shares may look like a split by chance, and matters little either way
SLICES = 3  # orders, a minute apart, for what enters or leaves in the session: the backtest pays the mean of three minutes
REPRICE = timedelta(seconds=30)  # an exit or a hedge that the price has left behind waits so long
HANGS = timedelta(minutes=4)  # and one that does not fill although its limit looks right, perhaps for want of a quote; paper took 212 s
ASKED = timedelta(seconds=15)  # so long after we asked for an order back it is not asked for again
MOST_BACK = 8  # exits and hedges taken back in one round: Alpaca takes 200 requests a minute
OVERDUE = timedelta(minutes=5)  # an exit that has not filled for so long is told
AGAIN_WITHIN = timedelta(minutes=10)  # earlier tries than this do not make a new one dearer
QUOTE_AGE = timedelta(seconds=60)  # an older bid or ask is not used
STUCK = timedelta(seconds=45)  # a market order without a fill for so long: a halt
TOLD_AFTER = timedelta(seconds=60)  # what a trade of the session waits for is told then: after a start the feeds need a moment
HEDGES_OUT = time(15, 49, 15)  # from here on the hedge of an exit that is to go at ``out_close`` may have to go before it: ``hedge``
REPEAT = timedelta(minutes=5)  # the same alert is not repeated within this


@dataclass(frozen=True)
class Ready:
    """An order to be written down and handed over."""

    order: Order
    purpose: str
    parts: dict[str, int]  # shares by lot
    rank: int  # ``outbox``: what goes first
    worth: float


@dataclass
class Found:
    """What the rules say at one moment."""

    trades: list[Decision] = field(default_factory=list)  # all of the window, those of earlier rounds too
    waits: dict[str, str] = field(default_factory=dict)  # by trade: what it still waits for
    price: dict[str, float] = field(default_factory=dict)  # by symbol, for the size of an order
    volume: dict[str, float] = field(default_factory=dict)  # by symbol: normal shares of the auction or of the minutes
    skipped: list[tuple[Decision, str]] = field(default_factory=list)  # decided, and then not to be traded
    later: list[Decision] = field(default_factory=list)  # decided too, but bought after the bell: their share of the money is kept


class Rules(Protocol):
    """The strategy: feeds, norms and prices on one side, decisions on the other. A trade that lacks something is named in
    ``Found.waits`` and does not hold up the others."""

    weight: Mapping[str, float]  # by the label of an exit
    known: Callable[[str], bool]  # is a decision, by its id, in the journal? Set by the engine

    def opening(self, at: datetime) -> Found: ...  # for the opening auction, by what is known now
    def session(self, at: datetime) -> Found: ...  # at the market, at any minute
    def closing(self, at: datetime) -> Found: ...  # for the closing auction
    def leaving(self, lots: list[Lot], at: datetime) -> set[str]: ...  # lots whose exit is an event that came
    def missed(self, at: datetime) -> list[tuple[Decision, str]]: ...  # after the close: seen too late


class Prices(Protocol):
    def latest(self, symbols: list[str]) -> dict[str, tuple[float, datetime]]: ...


def window(previous: date) -> datetime:
    """Filings accepted after this belong to the session that follows ``previous``: an item counts one
    minute after its acceptance, and the day is over at 16:00."""
    return datetime(previous.year, previous.month, previous.day, 15, 59, tzinfo=NY)


class Engine:
    def __init__(self, broker: Guard, journal: Journal, rules: Rules, prices: Prices, norms: Mapping[str, Norm], session: date,
                 sessions: dict[date, datetime], alert: Callable[[str], None], sizing: Sizing = SIZING, limits: Limits = LIMITS,
                 splits: Callable[[], Iterable[tuple[date, str, float]]] = tuple, outbox: Outbox | None = None) -> None:  # fmt: skip
        """``splits``: asks for day, symbol and new shares per old one of the stock splits of what we hold, when the positions
        differ. ``norms``: by symbol, stocks and ETFs."""
        self.b, self.j, self.rules, self.px, self.alert, self.size, self.limits = broker, journal, rules, prices, alert, sizing, limits
        self.norm, self.session, self.close = norms, session, sessions[session]
        rules.known = journal.known
        self.days = sorted(sessions)
        self.early = self.close.time() < time(16)
        self.practice = False  # trade on a day that closes early too, but in the auction at the end
        self.bell = datetime(session.year, session.month, session.day, 9, 30, tzinfo=NY)
        self.splits, self._splits_at = splits, self.bell - timedelta(days=1)
        self.out = Outbox(broker, limits.requests, limits.keep) if outbox is None else outbox
        self.halts: dict[str, str] = {}  # why no new trades are opened, by who says so
        self.odd: dict[str, tuple[int, int]] = {}  # our shares and the broker's, where they differ twice in a row
        self._differ: dict[str, tuple[int, int]] = {}
        self._differ_since: dict[str, datetime] = {}  # since when by exactly so many shares
        self._compared = False  # the positions agreed once, or were compared twice
        self.picture: Picture | None = None
        self.seen_at: datetime | None = None  # when the broker was last looked at
        self.heard = False  # a first long look back at our orders is done
        self.beat: Callable[[], object] = lambda: None  # called before every step: a sign of life
        self.tag = f"{session:%Y%m%d}"
        self.at = self.bell - timedelta(days=1)  # the time of the round
        self._last: dict[str, float] = {}  # the last price seen of each symbol
        self._said: dict[str, datetime] = {}
        self._bare: dict[str, datetime] = {}  # ETFs of which we hold too much or too little, and since when
        self._assets: dict[str, Asset] = {}
        self._assets_at: datetime | None = None
        self._made = 0
        self._waits: datetime | None = None  # since when trades of the session wait for something
        self._ours: set[str] = set()  # orders that we took back ourselves
        self._unwritten = False  # the journal took no orders the last time
        self._asked: dict[str, datetime] = {}  # orders that we asked back, and when
        self._due: dict[str, datetime] = {}  # lots that are to leave now, and since when
        self._hung: set[str] = set()  # lots whose exit did not fill for minutes, for no reason we see: their hedge stays

    # ------------------------------------------------------------------- the round

    def step(self, at: datetime) -> None:
        """One round at time ``at``. A step that fails is reported and does not stop the others."""
        at = self.at = at.astimezone(NY)
        clock, go, open_, since = at.time(), not KILL.exists(), at < self.close, at - self.bell
        new = go and open_ and (not self.early or self.practice and at < self.close - PRACTICE)
        if not go:
            self.say("the kill switch is on: watching only", "kill")
        for name, due, do in (
            ("answers", True, self.answers),
            ("broker", True, self.look),
            ("reconcile", True, self.reconcile),
            ("tradable stocks", go and open_, self.look_up),
            ("kill switch", not go, self.stand_down),
            ("opening", new and clock >= TIMES.decide_open, self.opening),
            ("session", new and since >= timedelta(0) and clock < TIMES.decide_close, self.day),
            ("closing entries", new and not self.early and TIMES.decide_close <= clock, self.closing),
            ("limit orders of the opening", since >= AUCTION_TOLD and open_, self.came_back),
            ("exits by event", go and since >= timedelta(0) and open_, self.events),
            ("halted entries", go and since >= timedelta(0) and open_, self.unblock),
            ("limits left behind", go and since >= timedelta(0) and open_, self.reprice),
            ("orders", go and clock >= TIMES.decide_open and open_, self.trade),
            ("hedges", go and since >= HEDGE_FROM and open_, self.hedge),
            ("what was missed", not open_ and (not self.early or self.practice), self.after),
        ):
            if not due:
                continue
            self.beat()
            try:
                do(at)
            except Exception as e:  # noqa: BLE001 - the rest of the round must still run
                log.exception("%s", name)
                self.say(f"{name} failed: {type(e).__name__}: {e}", name)

    def say(self, text: str, key: str = "") -> None:
        """Alert, but the same thing (``key``) only every few minutes."""
        key = key or text
        if key in self._said and timedelta(0) <= self.at - self._said[key] < REPEAT:
            return
        self._said[key] = self.at
        for tell in (lambda: self.j.log("alert", text), lambda: self.alert(text)):
            try:
                tell()
            except Exception:  # noqa: BLE001 - a locked journal must not stop the round
                log.exception("alert not passed on: %s", text)

    @property
    def halted(self) -> str:
        return "; ".join(self.halts.values())

    @property
    def trouble(self) -> str:
        """Why no new trade may be opened now ("" if none). What a single trade lacks is in ``Found.waits``."""
        if self.halted:
            return self.halted
        if self.seen_at is None or self.at - self.seen_at > BLIND:
            return "the broker's positions are not known"
        if not self._compared:
            return "the positions are being compared"
        return "" if self._assets else "the list of tradable stocks is missing"

    @staticmethod
    def _clock() -> time:
        return model.now().astimezone(NY).time()

    def _when(self, t: time) -> datetime:
        return datetime.combine(self.session, t, tzinfo=NY)

    # ------------------------------------------------------------------- the broker

    def answers(self, at: datetime) -> None:
        """What became of the orders that were sent since the last round."""
        for r in self.out.results():
            o = r.order
            if isinstance(r.said, State):
                self.j.heard(r.said)
                self.j.took(o.id, r.seconds)
            elif isinstance(r.said, Unknown) or not isinstance(r.said, BrokerError):
                self.say(f"no answer for order {o.id}: {type(r.said).__name__}: {r.said}", "no answer")  # ``look`` finds out
            else:
                self.j.failed(o.id, f"{type(r.said).__name__}: {r.said}")
                self.say(f"order {o.id} not placed: {type(r.said).__name__}: {r.said}", f"not placed {o.symbol} {o.side}")

    def look(self, at: datetime) -> None:
        """The broker's latest word on our orders, and its positions. At the start those of the last week."""
        back = at.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=0 if self.heard else 7)
        mine = self.j.recent(back)
        first = min([datetime.fromisoformat(r["made_at"]) for r in mine] + [back]) - timedelta(minutes=5)
        self.picture = p = self.b.look(first)
        self.seen_at, lost = at, []
        self._last |= {s: x for s, x in p.price.items() if x > 0}
        for r in mine:
            s = p.orders.get(r["id"])
            if s is None:
                if r["status"] == WAITING and r["id"] not in self.out:
                    if r["kind"] == MARKET:
                        lost.append(r)
                    else:  # Alpaca takes an id once while its order is open, and until the auction it is
                        self._again(r, at)
                elif r["status"] not in (WAITING, "filled", *DEAD):
                    self.say(f"the broker does not list our order {r['id']}")
            elif self.j.heard(s) and s.over:
                self.j.log("info", "over", id=s.id, status=s.status, filled=s.filled, price=s.price)
                if s.status == "canceled" and s.kind == OPEN and at < self.bell and s.id not in self._ours:
                    self.j.give_up(self.j.parts(s.id))  # somebody took it back on purpose
                if s.filled < r["qty"] and s.id not in self._ours and not self.j.strict(s.id):
                    self.say(f"{s.id}: {s.status} with {s.filled} of {r['qty']} shares filled", f"unfilled {s.kind}")
            elif s.status == "suspended":
                self.say(f"{s.id} is suspended at the broker: cancelling it")
                self._cancel(s)
        for r in lost[:10]:  # the rest in the next rounds: they count as on their way until then
            try:
                s = self.b.find(r["id"])
            except BrokerError as e:  # one that cannot be looked up hides nothing of the others
                self.say(f"{r['id']} could not be looked up: {e}", "not looked up")
                break
            if s is None:
                self._again(r, at)
            else:
                self.j.heard(s)
        if not self.heard:  # not before: a fill that came while we were off belongs to its lot
            self.j.tidy(self.session)
        self.heard = True

    def _again(self, r: sqlite3.Row, at: datetime) -> None:
        """An order that was written down, and that the broker does not know: the program stopped before it was sent."""
        o = Order(r["id"], r["symbol"], r["side"], r["qty"], r["kind"], r["ref_price"], bool(r["reduce"]), r["lim"])
        until = self._until(o)
        if r["session"] != self.session.isoformat() or at > until or at - datetime.fromisoformat(r["made_at"]) > FILL_WITHIN:
            self.j.failed(o.id, "never reached the broker")
            return self.say(f"{o.id} never reached the broker", "never reached")
        self.out.put(o, EXIT if o.reduce else ENTRY, until=until, urgent=True)

    def _until(self, o: Order) -> datetime:
        """After that an order of this kind is not sent any more."""
        if o.kind == MARKET:
            return min(model.now().astimezone(NY) + timedelta(seconds=60), self.close)
        return self._when(TIMES.send_open if o.kind == OPEN else TIMES.send_close)

    def _cancel(self, s: State) -> None:
        self._ours.add(s.id)
        try:
            self.b.cancel(s)
        except Exception as e:  # noqa: BLE001 - one order must not hold up the others
            self.say(f"{s.id} not cancelled: {e}")

    def _cancel_order(self, r: sqlite3.Row) -> None:
        if self.out.take_back(r["id"]):
            return self.j.failed(r["id"], "taken back before it was sent")
        if self.picture and (s := self.picture.orders.get(r["id"])) and not s.over:
            self._cancel(s)

    def reconcile(self, at: datetime) -> None:
        """Do the broker's positions equal our fills? A stock in which they differ gets no new trades; if it is much, or many,
        nothing does. Not believed before the second time: a fill can be on one list and not yet on the other."""
        if self.picture is None or self.seen_at != at:
            return
        book, real = self.j.book(), self.picture.held
        bad = {s: (book.get(s, 0), real.get(s, 0)) for s in {*book, *real} if book.get(s, 0) != real.get(s, 0)}
        self.odd = {s: x for s, x in bad.items() if self._differ.get(s) == x or s in self.odd}
        self._compared |= not bad or bool(self._differ)
        self._differ_since = {s: self._differ_since.get(s, at) if self._differ.get(s) == x else at for s, x in bad.items()}
        self._differ = bad
        dollars = sum(abs(a - b) * self._about(s) for s, (a, b) in self.odd.items())
        if self.odd:
            self.say(f"positions differ (ours, broker's): {self.odd}; no new trades in these", f"odd {sorted(self.odd.items())}")
        if dollars > ODD * self.limits.capital or len(self.odd) > ODD_MOST:
            self.halts["positions"] = "positions differ from our book"
            self.say(f"positions differ in {len(self.odd)} names: no new trades at all", "positions")
        elif self.halts.pop("positions", None):
            self.say("positions agree again, or nearly")
        mine = defaultdict(int)
        for x in self.j.lots():
            mine[x.symbol] += x.side * x.left
        if lost := {s: n for s, n in book.items() if s not in ETFS and n != mine[s]}:
            self.say(f"shares that no trade of ours explains, nothing will sell them: {lost}", f"no trade {sorted(lost)}")
        if self.odd and at - self._splits_at > timedelta(minutes=1) and not self._busy(at):  # it may take half a minute
            self._splits_at = at
            try:
                self._split()
            except Exception as e:  # noqa: BLE001 - stray shares are dealt with all the same
                self.say(f"no list of splits: {type(e).__name__}: {e}", "splits")
        self._adopt(at)  # what no split explains

    def _split(self) -> None:
        for day, s, ratio in self.splits():
            ours, theirs = self.odd.get(s, (0, 0))
            near = ours and abs(theirs - ours * ratio) <= 2  # fractions are paid out
            if near and self.j.split(day, self.session, s, ratio, theirs - ours):
                self.say(f"{s} split {ratio:g} for 1: {ours} shares are {theirs} now")
                del self.odd[s]

    def _adopt(self, at: datetime) -> None:
        """ETFs are held as hedges only, so the broker's word is taken over: while the two differ, the broker refuses every order
        that would go through zero, and one stray share leaves a whole sector without its hedge."""
        moving, stray = {o["symbol"] for o in self.j.open_orders()}, {}
        for s, (ours, theirs) in self.odd.items():
            big, small = max(abs(ours), abs(theirs)), min(abs(ours), abs(theirs))
            split = ours * theirs > 0 and big - small > FEW and any(abs(big - small * r) <= r / 2 for r in SPLITS)
            if s in ETFS and s not in moving and not split and at - self._differ_since.get(s, at) >= STRAY:
                stray[s] = theirs
        if stray:  # the book is read again: a split, or a fill, may have been entered since it was compared
            done, _ = self.j.adopt(self.session, self.j.book() | stray)
            self.say(f"our book follows the broker in ETFs: {done}")
            for s in stray:
                del self.odd[s]

    @staticmethod
    def _busy(at: datetime) -> bool:
        return time(9, 20) < at.time() < time(9, 35) or at.time() > time(15, 35)

    def look_up(self, at: datetime) -> None:
        """The list of what can be traded and shorted, asked for before it is needed and not when it is busy."""
        if not self._assets or (at - self._assets_at > ASSETS_AGE and not self._busy(at)):
            self._assets, self._assets_at = self.b.assets(), at

    def stand_down(self, at: datetime) -> None:
        """The kill switch: what was still to be bought is not bought when it is taken off again."""
        self.j.give_up(x.id for x in self.j.lots())

    # ------------------------------------------------------------------- prices

    def latest(self, symbols: Iterable[str]) -> dict[str, tuple[float, datetime]]:
        """Current prices; without an answer an empty one, for getting out must not depend on it."""
        try:
            got = self.px.latest(sorted(set(symbols)))
        except Exception as e:  # noqa: BLE001
            self.say(f"no prices: {type(e).__name__}: {e}", "prices")
            return {}
        self._last |= {s: p for s, (p, _) in got.items() if p > 0}
        return got

    def _about(self, symbol: str) -> float:
        """Some price, for the size checks of an order that gets us out."""
        if p := self._last.get(symbol):
            return p
        r = self.j._all("select price from orders where symbol=? and price>0 order by made_at desc limit 1", symbol)
        return r[0]["price"] if r else self.norm[symbol].ref if symbol in self.norm else 1.0

    # ------------------------------------------------------------------- limits: no order goes without one

    def _part(self, symbol: str, x: tuple[float, float, float]) -> float:
        """A share of the stock's normal day, between a least and a most (``settings.Paying``)."""
        n = self.norm.get(symbol)
        sigma = n.sigma if n and math.isfinite(n.sigma) else 0.02
        return min(max(x[0] * sigma, x[1]), x[2])

    def _touch(self, symbol: str, side: int) -> float:
        """What a buyer pays now, or a seller gets: the other side of the quote, else the last price."""
        return self._quote(symbol, side) or self._about(symbol)

    def _quote(self, symbol: str, side: int) -> float | None:
        q = getattr(self.px, "seen", lambda _: None)(symbol)
        if q and model.now() - q[2] <= QUOTE_AGE and math.isfinite(p := q[1] if side > 0 else q[0]) and p > 0:
            return p
        return None

    def _enter_at(self, symbol: str, side: int, kind: str, lots: Iterable[str]) -> float:
        """The limit of what enters, by the price it was decided at: the same as long as it is wanted. So what the opening auction
        leaves is wanted at the auction's limit, and nothing is sent after a price that runs away."""
        ids, far = set(lots), {OPEN: PAYING.opening, MARKET: PAYING.enter, CLOSE: PAYING.closing}
        at = [(self.j.decided_at(x.id) or self._about(symbol)) * (1 + side * self._part(symbol, far[x.entry]))
              for x in self.j.lots() if x.id in ids]  # fmt: skip
        return (min if side > 0 else max)(at) if at else self._about(symbol) * (1 + side * self._part(symbol, far[kind]))

    def _leave(self, symbol: str, side: int, kind: str) -> float:
        """The limit of what leaves, and of a hedge. It has to be done, so each new try may cost more, up to a most."""
        p, etf = self._about(symbol), symbol in ETFS
        if kind != MARKET:
            return p * (1 + side * self._part(symbol, PAYING.auction_out))
        n = sum(r["symbol"] == symbol and r["side"] == side and r["kind"] == MARKET and r["status"] == "canceled"
                and self.at - datetime.fromisoformat(r["made_at"]) < AGAIN_WITHIN for r in self.j.orders(self.session))  # fmt: skip
        n += 2 if self._ending() else 0
        far = (PAYING.hedge if etf else self._part(symbol, PAYING.leave)) * 2 ** min(n, 10)
        most = PAYING.hedge_most if etf else self._part(symbol, PAYING.leave_most) * (2 if self._ending() else 1)
        want = self._touch(symbol, side) * (1 + side * far)
        return min(want, p * (1 + most)) if side > 0 else max(want, p * (1 - most))

    def _ending(self) -> bool:
        """The last minutes: what does not trade now is held over night."""
        return self.at >= self._end

    @property
    def _end(self) -> datetime:
        return self.close - LAST if self.early else self._when(TIMES.out_close)

    def _still(self, x: Lot) -> bool:
        """May what the opening auction left be bought in the minutes after it? At the auction's limit, and never dearer than the
        session opened: there a real auction would have filled. A trade with a limit of its own only if the opening was within it."""
        if (p := self._opened(x.symbol)) is None:
            self.latest([x.symbol])
            p = self._opened(x.symbol)
        return p is not None and (x.limit is None or x.side * (x.limit - p) >= 0)

    def _opened(self, symbol: str) -> float | None:
        return getattr(self.px, "opened", lambda _: None)(symbol)

    def reprice(self, at: datetime) -> None:
        """Exits and hedges whose limit the price has left behind are taken back; the next rounds send them again at a new one. So are
        those that hang for minutes, for without a quote nobody sees that the price has left; and once when the last minutes begin."""
        entries = self._entries()
        old = [r for r in self.j.open_orders() if r["kind"] == MARKET and r["id"] not in entries and r["lim"] is not None
               and r["status"] != WAITING and at - datetime.fromisoformat(r["made_at"]) >= REPRICE / (2 if self._ending() else 1)]  # fmt: skip
        if old:
            self.latest(r["symbol"] for r in old)
        back = 0
        for r in sorted(old, key=lambda r: r["made_at"]):
            made = datetime.fromisoformat(r["made_at"])
            hangs = at - made >= HANGS or made < self._end <= at
            if settings.last_call(at):  # they go again without a limit; not what the market would pay already: it would only wait anew
                hangs |= self._quote(r["symbol"], r["side"]) is None
            behind = r["side"] * (self._touch(r["symbol"], r["side"]) - r["lim"]) > 0
            if (behind or hangs) and (back < MOST_BACK or settings.last_call(at)) and self._ask_back(r):
                back += 1
                if not behind and not r["filled"] and at - made >= HANGS:
                    self._hung |= {*self.j.parts(r["id"])}

    def _ask_back(self, r: sqlite3.Row) -> bool:
        """Take an order back, but do not ask again while the broker is at it."""
        if (last := self._asked.get(r["id"])) and timedelta(0) <= self.at - last < ASKED:
            return False
        self._asked[r["id"]] = self.at
        self._cancel_order(r)
        return True

    # ------------------------------------------------------------------- new trades

    def opening(self, at: datetime) -> None:
        """For the opening auction: a first pass over everything that is known at 09:25, sized together, and then again every
        round for what comes later."""
        first = not self.j.did(self.session, "opening")
        if at.time() > TIMES.last_open:
            if first or not self.j.did(self.session, "opening over"):
                self.miss(self.rules.opening(at), self.trouble if first and self.trouble else "too late for the opening auction")
                self.j.do(self.session, "opening", at)
                self.j.do(self.session, "opening over", at)
            return
        if why := self.trouble:
            return self.say(f"opening trades wait: {why}", "opening waits")
        x = self.rules.opening(at)
        if x.waits:
            self.say(f"opening trades wait: {x.waits}", "opening waits")
            if first and at.time() < TIMES.ask_until:
                return
        self.enter(x, self.bell + CATCH_UP, late=not first)
        self.j.do(self.session, "opening", at)

    def day(self, at: datetime) -> None:
        """Trades of the session, each at its minute."""
        x, t = self.rules.session(at), (at - self.bell).total_seconds() / 60
        old = [d for d in x.trades if t - d.t > PATIENCE and not self.j.known(d.id)]
        for d in old:
            self.j.decide(d, "missed", f"seen {t - d.t:.0f} minutes late")
            self.say(f"{d.id} missed: seen {t - d.t:.0f} minutes late", "seen late")
        x.trades = [d for d in x.trades if d.t <= t and d not in old]
        self._waits = (self._waits or at) if x.waits else None
        if x.waits and at - self._waits >= TOLD_AFTER:
            self.say(f"trades of the session wait: {x.waits}", "session waits")
        if not any(not self.j.known(d.id) for d in x.trades):
            return self._skip(x)
        if why := self.trouble:
            return self.say(f"trades of the session wait: {why}", "session waits")
        self.enter(x, at + FILL_WITHIN)

    def closing(self, at: datetime) -> None:
        """For the closing auction."""
        if self.j.did(self.session, "closing"):
            return
        late = at.time() > TIMES.send_close
        why = self.trouble or ("too late for the closing auction" if late else "")
        x = self.rules.closing(at)
        if late:
            self.miss(x, why)
        elif why or (x.waits and at.time() < TIMES.exits_close):
            return self.say(f"closing trades wait: {why or x.waits}", "closing waits")
        else:
            self.enter(x, self._when(TIMES.send_close))
            if x.waits and at.time() < time(15, 48):
                return None
        self.j.do(self.session, "closing", at)

    def miss(self, x: Found, why: str) -> None:
        self._skip(x)
        ds = [d for d in x.trades if not self.j.known(d.id)]
        for d in ds:
            self.j.decide(d, "missed", why)
        if ds:
            self.say(f"missed: {[d.id for d in ds][:10]} ({len(ds)}): {why}", "missed")

    def _skip(self, x: Found) -> None:
        for d, why in x.skipped:
            if not self.j.known(d.id):
                self.j.decide(d, "skipped", why)

    def enter(self, x: Found, until: datetime, late: bool = False) -> None:
        """Give the new decisions of a moment their shares, all together, and write them down as lots."""
        self._skip(x)
        ds, lots = [*{d.id: d for d in x.trades if not self.j.known(d.id)}.values()], self.j.lots()
        if not ds:
            return
        self._last |= {s: p for s, p in x.price.items() if math.isfinite(p) and p > 0}
        held: dict[tuple[str, int], float] = defaultdict(float)
        for q in lots:
            p = max(q.price or 0.0, self._last.get(q.symbol) or 0.0) or self._about(q.symbol)
            may = q.want - q.bought if self.at < q.until else q.entering
            held[q.symbol, q.side] += (max(q.left, 0) + may * (self.size.fills if q.limit else 1.0)) * p
        no, asks, prices = {}, [], {}
        for d in ds:
            n, a, p = self.norm.get(d.symbol), self._assets.get(d.symbol, NOTHING), x.price.get(d.symbol, math.nan)
            if n is None or not math.isfinite(d.ratio):
                no[d.id] = "no norms" if n is None else "the size of its hedge is unknown"
            elif not a.tradable or (d.side < 0 and not a.shortable):
                no[d.id] = "not easy to borrow" if a.tradable else "not tradable"
            elif d.symbol in self.odd:
                no[d.id] = "our book and the broker differ in this stock"
            elif not (math.isfinite(p) and p > 0):
                no[d.id] = "no price"
            elif not math.isfinite(x.volume.get(d.symbol, math.nan)):
                no[d.id] = "normal volume unknown"
            elif not WRONG[0] < p / n.pc - 1 < WRONG[1]:
                no[d.id] = f"reference price looks wrong ({p / n.pc - 1:+.0%})"
                self.say(f"{d.id} skipped: {no[d.id]}")
            else:
                prices[d.id] = p
                asks += [size.Ask(f"{d.id}/{e.label}", d.symbol, d.side,
                                  size.wanted(self.size, n.sigma, e.share, self.rules.weight.get(e.label, 1.0)),
                                  self.size.fills if d.limit else 1.0) for e in d.exits]  # fmt: skip
        room = self.size.capital * (1 + (self.size.late if late else 0.0)) - sum(held.values())
        asks += [size.Ask(f"{d.id}/{e.label}", d.symbol, d.side, size.wanted(self.size, self.norm[d.symbol].sigma, e.share,
                          self.rules.weight.get(e.label, 1.0))) for d in x.later if d.symbol in self.norm and not self.j.known(d.id) for e in d.exits]  # fmt: skip
        want = {a.lot: a.dollars for a in asks}
        power = self._power(lots, asks, {d.id: d.ratio for d in [*ds, *x.later]})
        if power < min(room, sum(want.values())):
            self.say(f"the broker's buying power is enough for ${power:,.0f} of new stock only, not ${room:,.0f}", "power")
        got = size.shared(asks, held, min(room, power), self.size.name)
        share = self.size.minute_share if ds[0].entry == MARKET else self.size.auction_share
        used: dict[str, int] = defaultdict(int)  # of the share of the auction, by all trades in it
        now_: dict[tuple[str, int], float] = defaultdict(float)  # dollars given in this moment
        for q in lots:
            if q.entry == ds[0].entry and q.entry != MARKET and q.decision.startswith(self.tag):
                used[q.symbol] += q.want
        i = self.days.index(self.session)
        with self.j.together():
            for d in ds:
                if d.id in no:
                    self.j.decide(d, "skipped", no[d.id])
                    continue
                p, cap = prices[d.id], max(math.floor(share * x.volume[d.symbol]) - used[d.symbol], 0)
                usd = [got[f"{d.id}/{e.label}"] for e in d.exits]
                n = [round(v / p) for v in usd]
                if sum(n) > cap:
                    n = [math.floor(k * cap / sum(n)) for k in n]
                key = d.symbol, d.side
                while sum(n) and held.get(key, 0.0) + now_[key] + sum(n) * p > self.size.name:  # rounded up beyond what a name may have
                    n[n.index(max(n))] -= 1
                how = {"price": p, "cap": cap, "wanted": [round(want[f"{d.id}/{e.label}"]) for e in d.exits],
                       "given": [round(v) for v in usd], "late": late, "sigma": self.norm[d.symbol].sigma,
                       "weight": [self.rules.weight.get(e.label, 1.0) for e in d.exits]}  # fmt: skip
                if not sum(n):
                    self.j.decide(d, "skipped", f"no room, no volume or less than a share (${sum(usd):,.0f}, {cap:,} shares)", size=how)
                    continue
                edge = float(d.inputs.get("edge") or 0.0) / 1e4
                edge = edge if math.isfinite(edge) else 0.0
                self.j.decide(d, "traded", "", [self.days[i + e.days] for e in d.exits], n, until,
                              [edge * k * p for k in n], how)  # fmt: skip
                used[d.symbol] += sum(n)
                now_[key] += sum(n) * p

    def _power(self, lots: list[Lot], asks: list[size.Ask], ratio: dict[str, float]) -> float:
        """Dollars of stock that the broker's buying power leaves for ``asks``: each takes it for its hedge as well, and so do
        the lots that are still to be bought or hedged."""
        if self.b.money is None:
            return math.inf  # the guard stops new positions by itself then
        have = self.j.hedges()
        wait = sum((q.want - q.bought) * (1 + abs(q.ratio)) * self._about(q.symbol) for q in lots if self.at < q.until)
        wait += sum(q.left * abs(q.ratio) * self._about(q.symbol) for q in lots if q.left > 0 and q.hedge and q.id not in have)
        total = sum(a.dollars for a in asks)
        each = sum(a.dollars * (1 + abs(ratio[a.lot.rsplit("/", 1)[0]])) for a in asks) / total if total else 2.0
        return max(0.95 * self.b.money.buying_power - wait, 0.0) / each

    # ------------------------------------------------------------------- desired minus current

    def events(self, at: datetime) -> None:
        """Lots that leave on an event which has come."""
        t = int((at - self.bell).total_seconds() // 60)
        # one that is leaving already keeps its minute: its three orders are counted from it
        held = [x for x in self.j.lots() if x.left and not x.going
                and not (x.exit_session <= self.session and x.exit_at is not None and x.exit_at <= t)]  # fmt: skip
        for k in self.rules.leaving(held, at) if held else ():
            self.j.leave_now(k, self.session, t)

    def unblock(self, at: datetime) -> None:
        """An entry that does not fill at its limit is not wanted dearer; and before the close nothing may still come in from earlier."""
        shut = at >= self.close - LAST if self.early else at.time() >= TIMES.decide_close
        entries = self._entries()
        # on its way to zero at the market, before the rest goes into the closing auction
        final = {w.order for x in self.j.lots() if x.entry == CLOSE for w in x.coming}
        # what the opening auction left has until a fixed minute, however late the broker told us
        past = {w.order for x in self.j.lots() if x.entry == OPEN and at >= x.until for w in x.coming}
        for r in self.j.open_orders():
            old = r["kind"] == MARKET and (at - datetime.fromisoformat(r["made_at"]) > FILL_WITHIN or r["id"] in past)
            if r["id"] in entries and r["kind"] != CLOSE and (old or (shut and r["id"] not in final)):
                if not self._ask_back(r):
                    continue
                self.j.log("info", "not filled in time", id=r["id"], filled=r["filled"], qty=r["qty"])
                self.j.give_up(self.j.parts(r["id"]))

    def came_back(self, at: datetime) -> None:
        """Told once a day: limit orders of the opening auction without a fill although the price is one we would have paid. A few
        are normal, for the price moves after the auction; if it is all of them, the auction does not take part."""
        if self.j.did(self.session, "auction told"):
            return
        mine = [r for r in self.j.orders(self.session) if r["kind"] == OPEN and self.j.strict(r["id"])]
        back = [r for r in mine if r["status"] in DEAD and r["filled"] < r["qty"]]
        px = self.latest(r["symbol"] for r in back) if back else {}
        good = [r["symbol"] for r in back if r["symbol"] in px and (px[r["symbol"]][0] - r["lim"]) * r["side"] <= 0]
        if good:
            self.say(f"{len(back)} of {len(mine)} limit orders of the opening auction came back, {len(good)} of them although the"
                     f" price is within the limit now: {good[:10]}")  # fmt: skip
        self.j.do(self.session, "auction told", at)

    def _entries(self) -> set[str]:
        """The open orders with which nothing leaves."""
        lots = self.j.lots()
        return {w.order for x in lots for w in x.coming} - {w.order for x in lots for w in x.going}

    def _wants(self, at: datetime) -> dict[tuple[str, str], list[Want]]:
        """By stock and kind of order: what every lot wants now and has not ordered yet."""
        out: dict[tuple[str, str], list[Want]] = defaultdict(list)
        refusals = self.j.failures(self.session)

        def failed(lot: str, kind: str) -> tuple[int, datetime | None]:
            """How often it was refused, and when last. What is for the auction may have gone at the market: ``_stock``."""
            got = [x for k in ((CLOSE, MARKET) if kind == CLOSE else (kind,)) if (x := refusals.get((lot, k)))]
            return sum(n for n, _ in got), max((last for _, last in got), default=None)

        t, clock = (at - self.bell).total_seconds() / 60, at.time()
        in_open, in_day = clock <= TIMES.send_open, at >= self.bell + FIRST
        ready = self.j.did(self.session, "opening") or clock >= TIMES.ask_until
        lots, due_ = self.j.lots(), {}
        # what enters in the closing auction shuts out the other way in that stock: there what leaves goes through the auction too
        shared = {x.symbol for x in lots if x.entry == CLOSE and (x.entering or x.want > x.bought and at < x.until)}
        for x in lots:
            if x.left <= 0 < x.bought and x.exit_session <= self.session and x.exit_at is not None and t >= x.exit_at:
                continue  # it has left with what it had bought, and does not begin again
            if x.left <= 0 or x.exit_session > self.session:
                how = None
            elif x.exit_session < self.session:
                how = MARKET if in_day else None
            elif x.exit_at == LAST_OPEN:
                how = OPEN if in_open and ready and not self.early else MARKET if in_day else None
            elif x.exit_at is not None:
                due = t >= x.exit_at or (self.early and at >= self.close - LAST)
                how = MARKET if due and in_day else None
            elif self.early:
                how = MARKET if at >= self.close - LAST else None
            elif clock >= TIMES.out_close:
                how = MARKET
            else:
                both = self.j.did(self.session, "closing") and clock >= TIMES.decide_close
                how = CLOSE if (both or clock >= TIMES.exits_close) and clock <= TIMES.send_close else None
                if not (TIMES.exits_auction and self.session not in settings.LAST_CALL_DAYS) and x.symbol not in shared:
                    how = None  # it goes from ``out_close`` on
            if how == MARKET and x.left > sum(w.qty for w in x.going if w.kind == CLOSE):  # what is in the auction is on its way
                due_[x.id] = since = self._due.get(x.id, at)
                if at - since >= OVERDUE:
                    self.say(f"{x.id} should have left {(at - since).total_seconds() / 60:.0f} minutes ago: {x.left} shares are still"
                             " held (a halt, no quote, or a wide one)", f"overdue {x.symbol}")  # fmt: skip
            if how:
                _, last = failed(x.id, how)
                stay = 0
                calm = at < (self.close - LAST if self.early else self._when(TIMES.decide_close)) - FILL_WITHIN  # else all at once
                if how == MARKET and x.exit_at not in (None, LAST_OPEN) and x.exit_session == self.session and calm:
                    stay = x.bought * max(SLICES - 1 - int(t - x.exit_at), 0) // SLICES  # over three minutes too
                if (rest := x.left - x.leaving - stay) > 0 and not (last and at - last < WAIT):
                    out[x.symbol, how].append(Want(x.id, -x.side * rest, True))
                continue  # what leaves buys no more
            rest = x.want - x.bought - x.entering
            if x.entry == MARKET:  # a third at once, and one more each minute
                k = min(int((at - (x.until - FILL_WITHIN)).total_seconds() // 60) + 1, SLICES)
                rest = math.ceil(x.want * max(k, 1) / SLICES) - x.bought - x.entering
            if rest <= 0 or at >= x.until or self.trouble or x.symbol in self.odd:
                continue
            kind = x.entry
            if kind == OPEN and not in_open:
                kind = MARKET if in_day and self._still(x) else ""
            n, last = failed(x.id, kind)
            if kind and n < TRIES and not (last and at - last < WAIT) and not (kind == CLOSE and clock > TIMES.send_close):
                out[x.symbol, kind].append(Want(x.id, x.side * rest, False, x.limit, x.worth))
        self._due = due_
        return out

    def trade(self, at: datetime) -> None:
        """For every stock: what is wanted, less what is there and on its way, as orders."""
        wants = self._wants(at)
        if not wants:
            return
        if soon := {s for s, kind in wants if kind != OPEN}:
            self.latest(soon)
        way: dict[str, list[int]] = defaultdict(list)
        for o in self.j.open_orders():
            way[o["symbol"]].append(o["side"] * (o["qty"] - o["filled"]))
        held = self.j.book()
        new: list[Ready] = []
        for (s, kind), ws in sorted(wants.items()):
            try:
                new += self._stock(s, kind, ws, held.get(s, 0), way[s])
            except Exception as e:  # noqa: BLE001 - one stock must not keep the others from leaving
                log.exception("orders of %s", s)
                self.say(f"no order in {s}: {type(e).__name__}: {e}", f"no order {s}")
        self._send(new, at)

    def _stock(self, s: str, kind: str, ws: list[Want], held: int, way: list[int]) -> list[Ready]:
        """The orders of one kind in one stock, as :meth:`_send` takes them. They are added to ``way``."""
        p, new = plan(ws, held, way), []
        try:
            if p.buys:
                self.j.cross(self._id(s, "x"), self.session, s, p.buys, p.sells, self._about(s))
            for w, why in p.dropped:
                self.j.give_up([w.lot])
                self.j.log("info", "dropped", lot=w.lot, why=why)
        except sqlite3.Error as e:  # a full disk: the order for the net amount goes out all the same
            self.say(f"the journal cannot be written ({e})", "journal")
        for g in p.legs:
            side = 1 if g.qty > 0 else -1
            # Through zero takes two orders: this one now, for the rest to be in the auction.
            first = kind == CLOSE and held + g.qty == 0 and any(w.qty * side > 0 for w in p.waits)
            how = MARKET if first else kind
            less = held * side < 0
            # (what enters against shares of another trade is still an entry, and is not sent after the price)
            limit = g.limit or (self._leave(s, side, how) if g.out else self._enter_at(s, side, how, g.parts))
            if how == MARKET and g.out and less and settings.last_call(self.at):
                limit = None
            if how == MARKET and not g.out and any(x.id in g.parts and x.entry == OPEN for x in self.j.lots()):
                limit = (min if side > 0 else max)(limit, self._opened(s) or limit)
            o = Order(self._id(s, how), s, side, abs(g.qty), how, g.limit or self._about(s), less, limit)
            new.append(Ready(o, STOCK, g.parts, EXIT if g.out else ENTRY, g.worth))
            way.append(g.qty)
        if any(w.out for w in p.waits):  # an order the other way is open: it makes room, and what leaves both ways is netted
            entries, d = self._entries(), 1 if p.waits[0].qty > 0 else -1
            for r in self.j.open_orders():
                if r["symbol"] == s and (r["id"] in entries or r["side"] == -d):
                    self._cancel_order(r)
        if kind == CLOSE and self.at.time() >= HEDGES_OUT:
            for w in p.waits:  # what leaves goes at the market after this
                if not w.out:
                    self.say(f"{w.lot} is not opened: an order the other way in {s} is in the closing auction already", f"waits {w.lot}")
        return new

    def _id(self, symbol: str, kind: str) -> str:
        self._made += 1
        return f"{self.tag}-{model.now().astimezone(NY):%H%M%S}-{kind}-{symbol}-{self._made}"

    def _send(self, orders: list[Ready], at: datetime) -> None:
        """Write all orders down, then hand them over to be sent."""
        first = self.j.when(self.session, "opening")
        late = first is not None and at > first
        try:
            with self.j.together():
                for x in orders:
                    if not self.j.order(x.order, self.session, x.purpose, x.parts):
                        raise RuntimeError(f"the order id {x.order.id} is taken")
            self._unwritten = False
        except sqlite3.Error as e:  # a full disk must not keep us in: the guard sends no more than is held
            orders, self._unwritten = [x for x in orders if x.order.reduce], True
            self.say(f"the journal cannot be written ({e}): only orders that get out are sent", "journal")
        for x in orders:
            self.out.put(x.order, x.rank, x.worth, self._until(x.order), urgent=late and x.order.kind != MARKET)

    # ------------------------------------------------------------------- hedges

    def hedge(self, at: datetime) -> None:
        """The other side of what is held: so many shares of an ETF against each share, fixed at the price of the hedge's first
        order. One order an ETF at a time. At the end it is what the lots will hold after the closing auction: from 15:43 on
        if the hedges go through the auction too, else from ``TIMES.hedges_close`` on, at the market."""
        auctions = not self.early and TIMES.hedges_close is None
        end = auctions and TIMES.exits_close <= at.time() <= TIMES.send_close
        final = at >= (self.close - LAST if self.early else self._when(TIMES.hedges_close or TIMES.exits_close))
        lots = [x for x in self.j.lots() if x.hedge]
        book, way, last, moving = self.j.book(), defaultdict(int), {}, set()
        there = set()  # what the broker has accepted: before that a stock's order may still be refused, or be too late
        for o in self.j.open_orders():
            way[o["symbol"]] += o["side"] * (o["qty"] - o["filled"])
            if o["status"] != WAITING:
                there.add(o["id"])
            if o["kind"] == MARKET:
                moving.add(o["symbol"])
        for o in self.j.orders(self.session):
            if o["purpose"] == HEDGE:
                last[o["symbol"]] = max(last.get(o["symbol"], at - ETF_PAUSE), datetime.fromisoformat(o["made_at"]))
        etfs = {x.hedge for x in lots} | {s for s in (*book, *way) if s in ETFS}
        if not etfs:
            return self._watch(at, {})
        self.latest(etfs)
        have, goal = self.j.hedges(), dict.fromkeys(etfs, 0.0)
        auction = {(x.hedge, x.side * a) for x in lots for a, ws in ((1, x.going), (-1, x.coming))
                   for w in ws if w.kind == CLOSE and w.order in there}  # fmt: skip
        for x in lots:
            n = x.left
            if final:  # what is about to leave needs none any more, unless it is stuck in a halt
                n -= sum(w.qty for w in x.going if w.order in there and (w.kind == CLOSE or at - w.made_at < STUCK and x.id not in self._hung))
                n += sum(w.qty for w in x.coming if w.order in there and w.kind == CLOSE)
            if x.symbol in self.odd:  # the broker holds less than our book says: no hedge for shares that are gone
                ours, theirs = self.odd[x.symbol]
                n = math.floor(n * min(max(theirs / ours, 0.0), 1.0)) if ours else n
            # An exit that is not in the auction goes from ``out_close`` on, and its hedge after it. Not if the same ETF is in the auction the
            # other way: Alpaca refuses the second side, so the hedge goes with the auction.
            out = auctions and at >= self._when(HEDGES_OUT) and (x.hedge, -x.side) in auction
            if x.exit_session <= self.session and (out or final and self._unwritten):
                n = 0  # as above; or its exit was sent, and could not be written down
            if n <= 0:
                continue
            if x.id not in have:
                if not (p := self._last.get(x.hedge) or (self.norm[x.hedge].ref if x.hedge in self.norm else 0.0)):
                    self.say(f"no price of {x.hedge}: {x.id} is not hedged", f"no price {x.hedge}")
                    continue
                self.j.hedge(x.id, x.hedge, p)
                have[x.id] = p
            goal[x.hedge] -= x.side * x.ratio * n * (x.price or self._about(x.symbol)) / have[x.id]
        self._watch(at, {s: abs(round(goal[s]) - book.get(s, 0)) * self._about(s) for s in etfs} if not final else {})
        out = []
        for s in sorted(etfs):
            now_, want = book.get(s, 0), round(goal[s])
            n = want - now_ - way[s]
            if not n or at - last.get(s, at - ETF_PAUSE) < ETF_PAUSE:
                continue
            if way[s]:
                if n * way[s] < 0 and (not end or self._clock() < TIMES.send_close):  # still to be had back
                    for r in self.j.open_orders():
                        if r["symbol"] == s:
                            self._cancel_order(r)
                    continue
                if (s in moving and not end) or n * way[s] < 0:
                    continue  # wait for what is on its way; not for the auction, which is minutes off
            kind = CLOSE if end else MARKET
            if (now_ + way[s]) * (now_ + way[s] + n) < 0:  # to zero first, and at once: the rest is for the auction
                n, kind = -(now_ + way[s]), MARKET
            if way[s] and now_ * n < 0 and abs(way[s] + n) > abs(now_):  # through zero with an order in the auction: at the market first
                for r in self.j.open_orders() if end and self._clock() < TIMES.send_close else ():
                    if r["symbol"] == s and r["kind"] == CLOSE:
                        self._cancel_order(r)
                continue
            if not n:
                continue
            p, side = self._about(s), 1 if n > 0 else -1
            most = max(int(0.98 * self.limits.etf_order / p), 1)
            for q in range(0, abs(n), most):
                limit = None if kind == MARKET and now_ * n < 0 and settings.last_call(at) else self._leave(s, side, kind)
                o = Order(self._id(s, kind), s, side, min(most, abs(n) - q), kind, p, now_ * n < 0, limit)
                out.append(Ready(o, HEDGE, {}, FOR_HEDGE, abs(n) * p))
        self._send(out, at)

    def _watch(self, at: datetime, off: dict[str, float]) -> None:
        """No new trades while the hedge of what we hold is missing for minutes, for want of buying power perhaps."""
        self._bare = {s: self._bare.get(s, at) for s, usd in off.items() if usd > BARE * self.limits.capital}
        if lack := sorted(s for s, since in self._bare.items() if at - since > BARE_FOR):
            self.say(f"the hedge in {lack} is not what it should be for minutes: no new trades", "bare")
            self.halts["hedge"] = "a hedge is missing"
        else:
            self.halts.pop("hedge", None)

    # ------------------------------------------------------------------- after the close

    def after(self, at: datetime) -> None:
        """What was seen too late, or never got a price, is written down."""
        if self.j.did(self.session, "after"):
            return
        for d, why in self.rules.missed(at):
            if not self.j.known(d.id):
                self.j.decide(d, "missed", why)
                self.say(f"{d.id} missed: {why}", "missed")
        self.j.do(self.session, "after", at)
