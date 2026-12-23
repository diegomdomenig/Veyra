"""The loop: once every few seconds, look at the time and the state and do what is due.

Nothing is remembered between two rounds except in the journal, so a restart at any minute goes on where
the last round stopped. Every step may run twice without harm: an order's id follows from what it is for,
and the journal and the broker both take an id once.
"""

from __future__ import annotations

import json
import logging
import math
import sqlite3
from collections import defaultdict
from collections.abc import Callable, Iterable
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, time, timedelta
from typing import TYPE_CHECKING, Protocol

from . import decide, model
from .broker import CLOSE, DEAD, MARKET, OPEN, Asset, Broker, BrokerError, Order, Rejected, State
from .guard import Busy, Refused
from .journal import HEDGE, IN, OUT, WAITING, Journal, Lot, share_out
from .model import Decision, InsiderBuy, Norm
from .settings import ETFS, KILL, LIMITS, NY, SIZING, TIMES, Sizing

if TYPE_CHECKING:
    from .desk import Desk, Stories

log = logging.getLogger(__name__)

FEED_AGE = timedelta(minutes=3)  # filings older than this: no new trades
PRICE_AGE = timedelta(minutes=5)  # SPY's last price, as a sign that prices arrive
QUOTE_AGE = timedelta(minutes=3)  # of a stock that is about to be bought in the session: older in a halt
FILL_WITHIN = timedelta(minutes=3)  # an entry at the market that takes longer is in a halt: cancelled
PATIENCE = 10  # minutes after which an event of the session is too old to trade
RESEND = timedelta(minutes=3)  # an entry that never reached the broker is given up after this
AT_ONCE = 8  # orders sent at the same time
ASSETS_AGE = timedelta(hours=1)  # what can be shorted is asked again after this
NOTHING = Asset("", False, False)
SOON = time(9, 40)  # until then a refused opening order is bought at the market
SETTLED = timedelta(seconds=15)
SMALL = 500.0  # dollars of hedge not worth an order
LAST = timedelta(minutes=10)  # before the close: no time to lose
BARE, BARE_FOR = 2_000.0, timedelta(minutes=4)  # more hedge than that missing for longer: no new trades
MARGIN = 0.98  # of the room under a limit is used, so that a price move does not break it
WRONG_GAP = -0.25  # 2012-2021 had none below -0.15: a spinoff's first day or a split the norms missed
WRONG = {"LL58": (-0.25, 0.5)}  # price against the previous close beyond which that is what it looks like:
WRONG_ELSE = (-0.45, 0.8)  # news can move a price further than nothing can
NEWS_AT = {"fade": 5, "quiet": 15}  # minutes after 09:30: LL58, EV12
NEWS_LATE = 5  # minutes after which they are too old to trade
TAPE = 4 / 60  # minutes until the trades up to a moment can all be read
REPEAT = timedelta(minutes=5)  # the same alert is not repeated within this


class Feed(Protocol):
    def poll(self) -> None: ...
    def events(self, since: datetime) -> list[InsiderBuy]: ...  # accepted after ``since``
    @property
    def fresh_at(self) -> datetime | None: ...  # when it last knew everything


class Prices(Protocol):
    """A name whose request failed is missing; one without a trade has a NaN price."""

    def premarket_last(self, symbols: list[str], session: date) -> dict[str, tuple[float, datetime]]: ...
    def latest(self, symbols: list[str]) -> dict[str, tuple[float, datetime]]: ...
    def recent_volume(self, symbol: str, at: datetime) -> float: ...  # shares a minute lately


def window(previous: date) -> datetime:
    """Filings accepted after this belong to the session that follows ``previous``: an item counts one
    minute after its acceptance, and the day is over at 16:00."""
    return datetime(previous.year, previous.month, previous.day, 15, 59, tzinfo=NY)


def split(n: int, shares: list[float]) -> list[int]:
    """``n`` shares in the proportions ``shares``, whole, the first ones getting what is left."""
    out = [math.floor(n * s / sum(shares)) for s in shares]
    for i in range(n - sum(out)):
        out[i] += 1
    return out


class Engine:
    def __init__(self, broker: Broker, journal: Journal, feed: Feed, prices: Prices, norms: dict[str, Norm],
                 names: dict[str, list[Norm]],
                 session: date, sessions: dict[date, datetime], alert: Callable[[str], None],
                 sizing: Sizing = SIZING, desk: Desk | None = None, splits: Callable[[], Iterable[tuple[date, str, float]]] = tuple):  # fmt: skip
        """``splits``: asks for day, symbol and new shares per old one of the stock splits of what we hold,
        when the positions differ. ``desk``: the news trades, None: not traded."""
        self.b, self.j, self.feed, self.px, self.alert, self.size = broker, journal, feed, prices, alert, sizing
        self.session, self.close = session, sessions[session]
        self.days = sorted(sessions)
        i = self.days.index(session)
        prev = self.days[i - 1]
        self.since = window(prev)
        self.early = self.close.time() < datetime(2000, 1, 1, 16).time()
        self.etf = {s: n for n in norms.values() if (s := n.symbol) in ETFS}
        self.names = names  # by issuer CIK; a company can have several
        self.norm = {n.symbol: n for n in norms.values()}
        self.desk = desk
        self.splits, self._splits_at = splits, self.since
        self.agreed = False  # the broker's positions were our book's when we last looked
        self.heard = False  # a first long look back at our orders is done
        self.off = 0  # rounds in a row in which the broker held something else than our book
        self.halts: dict[str, str] = {}  # why no new trades are opened, by who says so
        self._last: dict[str, float] = {}  # the last price seen of each symbol
        self._pre: dict[str, tuple[float, datetime]] = {}  # this morning's pre-market prices
        self.beat: Callable[[], object] = lambda: None  # called before every step: a sign of life
        self.tag = f"{session:%Y%m%d}"
        self.at = self.since  # the time of the round
        self._said: dict[str, datetime] = {}
        self._late: set[str] = set()  # orders our own limit held back: never sent, so not looked for
        self._bare: dict[str, datetime] = {}  # ETFs of which we hold too much or too little, and since when
        self._pool = ThreadPoolExecutor(AT_ONCE, "orders")
        self._assets: dict[str, Asset] = {}
        self._assets_at: datetime | None = None

    # ------------------------------------------------------------------- the round

    def step(self, at: datetime) -> None:
        """One round at time ``at``. A step that fails is reported and does not stop the others."""
        at = at.astimezone(NY)
        t = (at - datetime(at.year, at.month, at.day, 9, 30, tzinfo=NY)).total_seconds() / 60
        clock, self.at = at.time(), at
        go = not KILL.exists()
        if not go:
            self.say("the kill switch is on: watching only")
        for name, due, do in (
            ("orders", True, self.hear),
            ("filings", at < self.close, lambda _: self.feed.poll()),
            ("tradable stocks", go, self.look_up),
            ("reconcile", True, self.reconcile),
            ("opening", go and TIMES.decide_open <= clock and at < self.close and not self.early, self.opening),
            ("opening news", self.desk and go and TIMES.decide_open <= clock and at < self.close and not self.early,
             self.opening_news),
            ("opening fallback", go and t >= 1 and at < self.close, self.after_open),
            ("session events", go and t >= 5 and at < self.close and not self.early, self.day),
            ("session news", self.desk and go and t >= 1 and at < self.close and not self.early, self.day_news),
            ("timed exits", go and t >= 5 and at < self.close, self.timed_exits),
            ("late exits", go and t >= 5 and at < self.close, self.late_exits),
            ("closing", go and self._closing_time(at) and at < self.close, self.closing),
            ("hedges", go and t >= 1 and at < self.close, self.hedge),
            ("trades left undecided", at >= self.close, self.undecided),
            ("news looked at again", self.desk and t >= 400 and not self.early, self.audit),
        ):
            if not due:
                continue
            self.beat()
            try:
                do(at)
            except Exception as e:  # noqa: BLE001 - the rest of the round must still run
                log.exception("%s", name)
                self.say(f"{name} failed: {type(e).__name__}: {e}", name)

    def _closing_time(self, at: datetime) -> bool:
        if self.early:  # no closing auction orders on such a day: out at the market
            return at >= self.close - timedelta(minutes=10)
        return at.time() >= TIMES.send_close

    def say(self, text: str, key: str = "") -> None:
        """Alert, but the same thing (``key``) only every few minutes."""
        key = key or text
        if key in self._said and self.at - self._said[key] < REPEAT:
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

    # ------------------------------------------------------------------- prices

    def latest(self, symbols: Iterable[str]) -> dict[str, tuple[float, datetime]]:
        """Current prices; without an answer an empty one, for getting out must not depend on it."""
        try:
            got = self.px.latest(sorted(set(symbols)))
        except Exception as e:  # noqa: BLE001
            self.say(f"no prices: {type(e).__name__}: {e}", "prices")
            return {}
        self._last |= {s: p for s, (p, _) in got.items()}
        return got

    def _about(self, symbol: str) -> float:
        """Some price of a stock we hold, for the size checks of an order that gets us out."""
        if p := self._last.get(symbol):
            return p
        r = self.j._all("select price from orders where symbol=? and price>0 order by made_at desc limit 1", symbol)
        return r[0]["price"] if r else self.norm[symbol].ref if symbol in self.norm else 1.0

    # ------------------------------------------------------------------- orders

    def look_up(self, at: datetime) -> None:
        """The list of what can be traded and shorted, asked for before it is needed and not when it is busy."""
        busy = time(9, 20) < at.time() < time(9, 35) or at.time() > time(15, 35)
        if not self._assets or (at - self._assets_at > ASSETS_AGE and not busy):
            self._assets, self._assets_at = self.b.assets(), at

    def send(self, orders: list[tuple[Order, str, dict[str, int]]]) -> None:
        """Write all orders down, then send them side by side. (order, what it is for, shares by lot)"""
        try:
            out = self._write(orders)
        except sqlite3.Error as e:  # a full disk must not keep us in: the ids are the same next time, so
            out = [o for o, _, _ in orders if o.reduce]  # an order that is there already is found again
            self.say(f"the journal cannot be written ({e}): only orders that get out are sent", "journal")
        self._submit(out)

    def _write(self, orders: list[tuple[Order, str, dict[str, int]]]) -> list[Order]:
        with self.j.together():
            return [o for o, purpose, parts in orders
                    if self.j.order(o, self.session, purpose, {k: v for k, v in parts.items() if v})]  # fmt: skip

    def _submit(self, orders: list[Order]) -> None:
        def one(o: Order) -> State | Exception:
            try:
                return self.b.submit(o)
            except Exception as e:  # noqa: BLE001 - told apart below, in the journal's thread
                return e

        for o, r in zip(orders, self._pool.map(one, orders), strict=True):
            if isinstance(r, State):
                self.j.heard(r)
                self.j.log("info", "sent", id=o.id, symbol=o.symbol, side=o.side, qty=o.qty, kind=o.kind)
                self._late.discard(o.id)
            elif isinstance(r, Rejected | Refused):
                self.j.failed(o.id, f"{type(r).__name__}: {r}")
                self.say(f"order {o.id} not placed: {r}", f"not placed {o.symbol} {o.side}")
            else:  # Unsent, Unknown or a surprise: stays "waiting", and ``hear`` settles it
                (self._late.add if isinstance(r, Busy) else self._late.discard)(o.id)
                self.say(f"no answer for order {o.id}: {type(r).__name__}: {r}", type(r).__name__ if o.id in self._late else "")

    def hear(self, at: datetime) -> None:
        """The broker's latest word on our orders: today's (one that is over can still change), those
        that are open, and at the start those of the last week."""
        since = at.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=0 if self.heard else 7)
        mine = self.j.recent(since)
        if not mine:
            return self._first_word()
        first = min(datetime.fromisoformat(r["made_at"]) for r in mine) - timedelta(minutes=5)
        got, again = {s.id: s for s in self.b.orders(first)}, []
        for r in mine:
            s = got.get(r["id"])
            if not s and r["status"] == WAITING and r["id"] not in self._late:
                try:
                    s = self.b.find(r["id"])
                except BrokerError as e:  # may be there or not: the next round asks again
                    self.say(f"{r['id']} not looked up: {e}", "look-up")
                    continue
            if s:
                if self.j.heard(s) and s.over:
                    self.j.log("info", "over", id=s.id, status=s.status, filled=s.filled, price=s.price)
                    if s.filled < r["qty"]:
                        self.say(f"{s.id}: {s.status} with {s.filled} of {r['qty']} shares filled")
                age = at - datetime.fromisoformat(r["made_at"])
                if s.status == "suspended":
                    self.say(f"{s.id} is suspended at the broker: cancelling it")
                    self._cancel(s)
                elif not s.over and r["purpose"] == IN and s.kind == MARKET and age > FILL_WITHIN:
                    self.say(f"{s.id} did not fill in {FILL_WITHIN} (a halt?): cancelling it")
                    self._cancel(s)
            elif r["status"] == WAITING:  # it never got there
                o = Order(r["id"], r["symbol"], r["side"], r["qty"], r["kind"], r["ref_price"], bool(r["reduce"]))
                age = at - datetime.fromisoformat(r["made_at"])
                late = {OPEN: at.time() > TIMES.last_open_order, CLOSE: at.time() > TIMES.last_close_order,
                        MARKET: r["purpose"] == IN and age > RESEND}[o.kind]  # fmt: skip
                if late or r["session"] != self.session.isoformat():
                    self.j.failed(o.id, "never reached the broker")
                    self.say(f"{o.id} never reached the broker")
                else:
                    again.append(o)
            elif r["status"] != "filled" and r["status"] not in DEAD:
                self.say(f"the broker does not list our order {r['id']}")
        self._first_word()
        self._submit(again)

    def _first_word(self) -> None:
        if not self.heard:  # not before: a fill that came while we were off belongs to its lot
            self.j.tidy(self.session)
        self.heard = True

    def _cancel(self, s: State) -> None:
        try:
            self.b.cancel(s)
        except Exception as e:  # noqa: BLE001 - one order must not hold up the others
            self.say(f"{s.id} not cancelled: {e}")

    def reconcile(self, at: datetime) -> None:
        """Do the broker's positions equal our fills? If not, no new trades; twice in a row is reported."""
        self.agreed = False
        book, real = self.j.book(), {s: p.qty for s, p in self.b.positions().items() if p.qty}
        bad = {s: (book.get(s, 0), real.get(s, 0)) for s in {*book, *real} if book.get(s, 0) != real.get(s, 0)}
        self.off, self.agreed = self.off + 1 if bad else 0, not bad
        if self.off >= 2:
            if "positions" not in self.halts:
                self.say(f"positions differ (ours, broker's): {bad}; no new trades")
            self.halts["positions"] = "positions differ from our book"
        elif not bad and self.halts.pop("positions", None):
            self.say("positions agree again")
        lots: dict[str, int] = defaultdict(int)
        for x in self.j.lots():
            lots[x.symbol] += x.side * x.left
        if lost := {s: (lots[s], book.get(s, 0)) for s in {*lots, *book} if s not in ETFS and lots[s] != book.get(s, 0)}:
            self.say(f"shares that belong to no trade (trades, book): {lost}; no new trades", "lots")
            self.halts["lots"] = "shares that belong to no trade"
        else:
            self.halts.pop("lots", None)
        if bad and at - self._splits_at > timedelta(minutes=1):
            self._splits_at = at
            for day, s, ratio in self.splits():
                ours, theirs = bad.get(s, (0, 0))
                near = ours and abs(theirs - ours * ratio) <= 2  # fractions are paid out
                if near and self.j.split(day, self.session, s, ratio, theirs - ours):
                    self.say(f"{s} split {ratio:g} for 1: {ours} shares are {theirs} now")

    # ------------------------------------------------------------------- new trades

    def trouble(self, at: datetime, feed: Feed | Stories | None = None, need: datetime | None = None) -> str:
        """Why no new trade may be opened now ("" if none). ``feed``: what it is based on (the filings); ``need``:
        until when that must be known, by default now."""
        if self.halted or not self.agreed:
            return self.halted or "positions and our book could not be compared, or differ"
        f = (feed or self.feed).fresh_at
        if f is None or (f < need if need else at - f > FEED_AGE):
            return f"{'news' if feed else 'filings'} are stale (last complete at {f})"
        if not self._assets:
            return "the list of tradable stocks is missing"
        spy = self.latest(["SPY"]).get("SPY")
        if spy is None or at - spy[1] > PRICE_AGE:
            return f"prices are stale (SPY at {spy and spy[1]})"
        return ""

    def opening(self, at: datetime) -> None:
        """09:25: decide everything for the opening auction, once. Too late, it is written down all the same."""
        if self.j.did(self.session, "opening"):
            return
        why, late = self.trouble(at), at.time() > TIMES.last_open_order
        fresh = self.feed.fresh_at
        if fresh is None or (why and not late):
            return self.say(f"opening trades wait: {why}", "opening waits")
        if fresh < at.replace(hour=9, minute=25, second=0, microsecond=0) and at.time() < TIMES.ask_until:
            return  # one more look at the filings: what was accepted by 09:24 counts
        ev = self.feed.events(self.since)
        cik = {e.issuer_cik for e in ev if e.value >= decide.LEAST}
        want = {n.symbol for c in cik for n in self.names.get(c, ()) if n.member}
        need = want | set(ETFS) if want else set()
        if ask := sorted(need - set(self._pre)):
            self._pre |= self.px.premarket_last(ask, self.session)
        if lost := need - set(self._pre):  # not the same as "no trade": ask again
            if self._clock() < TIMES.ask_until:
                return self.say(f"no answer on pre-market prices of {sorted(lost)}: asking again", "pre-market")
            self.say(f"left out, their pre-market price is unknown: {sorted(lost)}")
        last = {s: p for s, (p, _) in self._pre.items()}
        ds = decide.insider_open(self.session, ev, self.names, self.etf, last)
        for d in [d for d in ds if lost & {d.symbol, self.norm[d.symbol].sector or "SPY"}]:
            self.j.decide(d, "missed", "pre-market price unknown")
        for d in [d for d in ds if d.inputs["gap"] < WRONG_GAP and not self.j.known(d.id)]:
            self.j.decide(d, "skipped", "reference price looks wrong")
            self.say(f"{d.id} skipped: a gap of {d.inputs['gap']:.0%} looks like a wrong reference price")
        self._auction(ds, last, why, "open")
        self.j.do(self.session, "opening", at)

    def _auction(self, ds: list[Decision], last: dict[str, float], why: str, tag: str) -> None:
        """Into the opening auction, or written down as missed. ``last``: pre-market prices; ``why``: not."""
        ds = [d for d in ds if not self.j.known(d.id)]
        now_px = self.latest(d.symbol for d in ds) if ds else {}
        if self._clock() > TIMES.last_open_order:  # looked at only now: the requests take their time
            why = why or "too late for the opening auction"
        if why:
            return self._missed(ds, why)
        if not ds:
            return None
        self._note(tag, ds, {"pre-market": last, "now": now_px})
        price = {}
        for d in ds:
            seen = (last[d.symbol], now_px.get(d.symbol, (math.nan,))[0], self.norm[d.symbol].ref)
            price[d.symbol] = next(p for p in seen if math.isfinite(p))
        cap = {d.symbol: self.size.auction_share * self.norm[d.symbol].open_vol20 for d in ds}
        self.enter(ds, price, cap, OPEN, tag)

    def _note(self, what: str, ds: list[Decision], data: dict[str, dict]) -> None:
        """The prices and volumes behind decisions, with those of the ETFs, to check them by hand later."""
        try:
            want = {d.symbol for d in ds} | set(ETFS)
            of = lambda k: k[0] if isinstance(k, tuple) else k  # noqa: E731 - (symbol, minute)
            x = {n: {str(k): str(v) for k, v in m.items() if of(k) in want} for n, m in data.items()}
            self.j.log("info", "inputs", of=what, data=x)
        except Exception:  # noqa: BLE001 - a note must not cost a trade
            log.exception("inputs not noted")

    def _missed(self, ds: list[Decision], why: str) -> None:
        ds = [d for d in ds if not self.j.known(d.id)]
        for d in ds:
            self.j.decide(d, "missed", why)
        if ds:
            self.say(f"missed: {[d.id for d in ds]}: {why}")

    def opening_news(self, at: datetime) -> None:
        """EV122 and EV39 at 09:25, apart from the insider trades: trouble with one feed leaves the other alone."""
        if self.j.did(self.session, "opening news"):
            return
        why, late, fresh = self.trouble(at, self.desk.feed), at.time() > TIMES.last_open_order, self.desk.feed.fresh_at
        if fresh is None or (why and not late):
            return self.say(f"opening news trades wait: {why}", "opening news waits")
        if fresh < at.replace(hour=9, minute=25, second=0, microsecond=0) and at.time() < TIMES.ask_until:
            return
        ds, lost = self.desk.decide("open")
        if lost:
            if self._clock() < TIMES.ask_until:
                return self.say(f"{len(lost)} pre-market prices for the news trades missing: asking again", "news prices")
            self.say(f"news trades without {sorted(n.symbol for n in lost)}: their pre-market price is unknown")
        self._auction(self._allowed(ds)[0], self.desk.got["last"], why, "opennews")
        self.j.do(self.session, "opening news", at)

    def _allowed(self, ds: list[Decision]) -> tuple[list[Decision], list[str]]:
        """Without the shorts that Rule 201 forbids, which are written down; and those of which it is not known."""
        ds = [d for d in ds if not self.j.known(d.id)]
        bar = self.desk.barred(ds)
        for d in ds:
            if bar[d.id]:
                self.j.decide(d, "skipped", "Rule 201: no short after a fall of 10%")
        return [d for d in ds if bar[d.id] is False], [d.symbol for d in ds if bar[d.id] is None]

    def day_news(self, at: datetime) -> None:
        """LL58 at 09:35 and EV12 at 09:45."""
        t = (at - datetime(at.year, at.month, at.day, 9, 30, tzinfo=NY)).total_seconds() / 60
        for name, due in NEWS_AT.items():
            if self.j.did(self.session, name):
                continue
            if t < due:
                if name == "quiet" and self.desk.feed.fresh_at:
                    self.desk.prepare()
                continue
            if t < due + TAPE:
                continue
            # EV12 needs the news until 09:25 only, LL58 those until now
            need = at.replace(hour=9, minute=25, second=0, microsecond=0) if name == "quiet" else None
            late, why = t - due > NEWS_LATE, self.trouble(at, self.desk.feed, need)
            if self.desk.feed.fresh_at is None or (why and not late):
                self.say(f"{name} waits: {why}", f"{name} waits")
                continue
            if not need and self.desk.feed.fresh_at < at.replace(
                    hour=9, minute=30 + due, second=0, microsecond=0) and t < due + 1:  # fmt: skip
                continue  # one more look at the news: what was published a minute before counts
            ds, lost = self.desk.decide(name)
            if ds:
                self._note(name, ds, self.desk.got | {"fade": self.desk._fade})
            found = ds
            ds, unsure = self._allowed(ds)
            if late:
                self._missed(ds, why or f"decided {t - due:.0f} minutes late")
                if lost:
                    self.say(f"{name}: too late, and no answer on {sorted({n.symbol for n in lost})[:20]}")
            else:
                wait = [*(n.symbol for n in lost), *unsure, *self._market(ds, at, name)]
                if wait and t < due + NEWS_LATE - 1:
                    self.say(f"{name}: no answer yet on {sorted(set(wait))[:20]}: asking again", f"{name} data")
                    continue
                if wait:
                    self.say(f"{name}: decided without {sorted(set(wait))}")
                    self._missed([d for d in found if d.symbol in wait], "no current price, or Rule 201 unknown")
            self.j.do(self.session, name, at)

    def audit(self, at: datetime) -> None:
        """Once after the close: what late news would have changed, for the report."""
        if self.j.did(self.session, "audit"):
            return
        rows = self.j._all("select id, inputs from decisions where session=?", self.session.isoformat())
        refs = {r["id"]: json.loads(r["inputs"]).get("ref", "") for r in rows}
        for text in self.desk.audit(set(refs), refs):
            self.say(text)
        self.j.do(self.session, "audit", at)

    @staticmethod
    def _clock() -> time:
        return model.now().astimezone(NY).time()

    def unseen(self) -> None:
        """Filings for the opening that we saw only after it."""
        done = self.j.when(self.session, "opening")
        ev = [e for e in self.feed.events(self.since) if done and e.seen and e.seen > done]
        for d in decide.insider_open(self.session, ev, self.names, self.etf, {}) if ev else ():
            if not self.j.known(d.id):
                self.j.decide(d, "missed", "its filing was seen after the opening trades")
                self.say(f"{d.id} missed: its filing was seen after the opening trades")

    def after_open(self, at: datetime) -> None:
        """What the opening auction did not buy is bought at the market instead, once and soon: orders the broker refused,
        and those it gave back unfilled. On paper that is common: there is no auction there, only 30 seconds of quotes."""
        bell = at.replace(hour=9, minute=30, second=0, microsecond=0)
        for tag, feed in (("open", None), ("opennews", self.desk and self.desk.feed)):
            if self.j.did(self.session, f"fallback {tag}"):
                continue
            mine = {o["id"]: o for o in self.j.orders(self.session)}
            todo, wait = [], False
            for o in mine.values():
                if o["kind"] != OPEN or not o["id"].startswith(f"{self.tag}-{tag}-") or o["id"] + "-mkt" in mine:
                    continue
                refused = o["status"] == "rejected" and (o["error"] or "").startswith("Rejected")
                since = datetime.fromisoformat(o["updated_at"]) if o["updated_at"] else at
                # before the bell somebody took it back on purpose
                back = o["status"] in ("expired", "canceled") and since >= bell and o["filled"] < o["qty"]
                if o["status"] != "filled" and (o["status"] not in DEAD or (back and at - since < SETTLED)):
                    wait = True  # a last fill may still be reported
                    continue
                if refused or back:
                    parts = self.j.parts(o["id"])
                    got = share_out(o["filled"], list(parts.values()))
                    rest = {k: q - f for (k, q), f in zip(parts.items(), got, strict=True)}
                    todo.append((Order(o["id"] + "-mkt", o["symbol"], o["side"], o["qty"] - o["filled"], MARKET,
                                       o["ref_price"]), IN, rest))  # fmt: skip
            if todo and at.time() > SOON:
                self.say(f"not bought at the open and too late to buy now: {[o.symbol for o, _, _ in todo]}")
            elif todo and (why := self.trouble(at, feed)):
                self.say(f"not bought at the open, and not since: {why}", "fallback waits")
                continue
            elif todo:
                self.say(f"the opening auction left {len(todo)} orders unfilled: buying at the market", f"left {tag}")
                self.send(todo)
            if not wait or at.time() > SOON:
                self.j.do(self.session, f"fallback {tag}")

    def day(self, at: datetime) -> None:
        """Events of the session, each at its minute."""
        self.unseen()
        t = (at - datetime(at.year, at.month, at.day, 9, 30, tzinfo=NY)).total_seconds() / 60
        ds = decide.insider_day(self.session, self.feed.events(self.since), self.names)
        ds = [d for d in ds if d.t <= t and not self.j.known(d.id)]
        for d in [d for d in ds if t - d.t > PATIENCE]:
            self.j.decide(d, "missed", f"seen {t - d.t:.0f} minutes late")
            self.say(f"{d.id} missed: seen {t - d.t:.0f} minutes late")
        ds = [d for d in ds if t - d.t <= PATIENCE]
        if not ds:
            return
        if why := self.trouble(at):
            return self.say(f"{len(ds)} trades wait: {why}", "day waits")
        if wait := self._market(ds, at, ""):
            self.say(f"no current price or volume of {wait}: asking again", "day data")

    def undecided(self, at: datetime) -> None:
        """After the close: what waited for a price until the end, or was seen only now, is written down."""
        if not self.early:
            self.unseen()
            self._missed(decide.insider_day(self.session, self.feed.events(self.since), self.names),
                         "not decided before the close")  # fmt: skip
            for name, done in (("open", "opening news"), ("fade", "fade"), ("quiet", "quiet")):
                if self.desk and not self.j.did(self.session, done):
                    self._missed(self.desk.decide(name).trades, "not decided in time: no news or no prices")
                    self.j.do(self.session, done, at)

    def _market(self, ds: list[Decision], at: datetime, tag: str) -> list[str]:
        """Enter at the market. Returns the names without a current price or volume, which were left out."""
        ds = [d for d in ds if not self.j.known(d.id)]
        if not ds:
            return []
        got = self.latest(d.symbol for d in ds)
        self._note(tag or "day", ds, {"price": {s: p for s, (p, _) in got.items()}})
        price = {s: p for s, (p, seen) in got.items() if at - seen <= QUOTE_AGE}
        vol = dict(zip(price, self._pool.map(lambda s: self._volume(s, at), price), strict=True))
        wait = sorted({d.symbol for d in ds if vol.get(d.symbol) is None})
        ds = [d for d in ds if d.symbol not in wait]
        cap = {s: self.size.minute_share * 3 * v for s, v in vol.items() if v is not None}
        self.enter(ds, price, cap, MARKET, tag or f"t{max((d.t for d in ds), default=0)}")
        return wait

    def _volume(self, symbol: str, at: datetime) -> float | None:
        try:
            return self.px.recent_volume(symbol, at)
        except Exception:  # noqa: BLE001 - one name must not hold up the others
            log.exception("volume of %s", symbol)
            return None

    def enter(self, ds: list[Decision], price: dict[str, float], cap: dict[str, float], kind: str,
              tag: str) -> None:  # fmt: skip
        """Size the decisions of one moment and send one order per name. ``cap``: shares; ``tag``: in the
        orders' ids, another one for each call."""
        held: dict[tuple[str, int], float] = defaultdict(float)
        for x in self.j.lots():
            p = max(x.price or 0.0, price.get(x.symbol) or 0.0) or self.norm[x.symbol].ref
            held[x.symbol, x.side] += (x.left + x.entering) * p
        want: dict[str, float] = {}
        for d in ds:
            room = MARGIN * self.size.name - held[d.symbol, d.side] - sum(
                want[q.id] for q in ds if q.id in want and (q.symbol, q.side) == (d.symbol, d.side))  # fmt: skip
            want[d.id] = min(self.size.unit, max(room, 0.0))
        total = sum(want.values())
        f = min(1.0, max(MARGIN * self.size.book - sum(held.values()), 0.0) / total) if total else 0.0
        if f:
            has = self.j.hedges()  # the hedges of earlier trades that are still to come need theirs
            wait = sum((x.left + x.entering) * (x.price or self._about(x.symbol)) for x in self.j.lots()
                       if x.id not in has and not self.j.released(x.id))  # fmt: skip
            f = min(f, max(self._power() - wait, 0.0) / (2 * total))
        with self.j.together():  # a decision is never written down without its order
            new = self._size(ds, price, cap, kind, tag, held, want, f)
        self._submit(new)

    def _power(self) -> float:
        """Dollars the broker lets us trade: each trade takes them twice, for the stock and for its hedge."""
        try:
            p = 0.95 * self.b.account().buying_power
        except BrokerError as e:
            self.say(f"buying power unknown: {e}")
            return math.inf
        if p < 100_000:
            self.say(f"only ${p:,.0f} of buying power left: trades are cut to it", "power")
        return max(p, 0.0)

    def _size(self, ds, price, cap, kind, tag, held, want, f) -> list[Order]:
        batch: dict[tuple[str, int], dict[str, int]] = defaultdict(dict)
        used: dict[str, int] = defaultdict(int)  # of the share of the auction, by all trades in it
        there = set()
        for o in self.j.orders(self.session):
            there.add(o["id"])
            if o["kind"] == kind == OPEN:
                used[o["symbol"]] += o["qty"]
        for d in ds:
            p, c = price[d.symbol], cap[d.symbol] - used[d.symbol]
            lo, hi = WRONG.get(d.trade, WRONG_ELSE)
            why, a = "", self._assets.get(d.symbol, NOTHING)
            if not a.tradable or (d.side < 0 and not a.shortable):
                why = "not easy to borrow" if a.tradable else "not tradable"
            elif not (math.isfinite(p) and p > 0):
                why = "no price"
            elif not math.isfinite(c):
                why = "normal volume unknown"
            elif not lo < p / self.norm[d.symbol].pc - 1 < hi:
                why = f"reference price looks wrong ({p / self.norm[d.symbol].pc - 1:+.0%})"
                self.say(f"{d.id} skipped: {why}")
            elif f"{self.tag}-{tag}-{d.symbol}" in there:
                why = "an order of this moment is there already"  # after a restart, with a late event
            elif any(s == d.symbol and k != d.side for s, k in batch) or held[d.symbol, -d.side]:
                why = "opposite position"  # one account cannot hold both sides of a stock
            n = 0 if why else math.floor(min(want[d.id] * f / p, c))
            if n < 1:
                self.j.decide(d, "skipped", why or f"no room or volume (${want[d.id] * f:,.0f}, {c:,.0f} shares)")
                continue
            i = self.days.index(self.session)
            self.j.decide(d, "traded", "", [self.days[i + e.days] for e in d.exits])
            for e, q in zip(d.exits, split(n, [e.share for e in d.exits]), strict=True):
                batch[d.symbol, d.side][f"{d.id}/{e.label}"] = q
            if kind == OPEN:
                used[d.symbol] += n
        new = self._write([
            (Order(f"{self.tag}-{tag}-{s}", s, side, sum(parts.values()), kind, price[s]), IN, parts)
            for (s, side), parts in batch.items()
        ])  # fmt: skip
        if len(new) != len(batch):
            raise RuntimeError(f"an order id of {tag} is taken")  # undoes the decisions too
        return new

    # ------------------------------------------------------------------- hedges

    def hedge(self, at: datetime, kind: str = MARKET) -> None:
        """Equal dollars the other way for every lot held; one order per ETF, at most once a minute."""
        lots = {x.id: x for x in self.j.lots()}
        if self.agreed and time(9, 40) <= at.time() and not self._closing_time(at):
            for k, when in self.j.freed().items():  # its stock was to leave in an auction, and did not
                if (x := lots.get(k)) and x.left and at - when > timedelta(minutes=5):
                    self.say(f"{k} did not leave: hedging it again")
                    self.j.unrelease(k)
        have = {k: h for k, h in self.j.hedges().items() if k in lots}  # what is gone needs no hedge
        gap = {}
        for x in lots.values():
            h = have.get(x.id)
            usd = x.bought * (x.price or 0.0)
            done = abs(h["qty"]) * h["price"] if h else 0.0
            if x.left and not self.j.released(x.id) and usd - done > 1.0:
                gap[x.id] = usd
        target: dict[str, float] = defaultdict(float)
        etfs = {lots[k].hedge for k in gap} | {h["etf"] for h in have.values()}
        book, way, moving = self.j.book(), defaultdict(int), set()
        for o in self.j.open_orders():
            way[o["symbol"]] += o["side"] * (o["qty"] - o["filled"])
            if o["kind"] == MARKET:
                moving.add(o["symbol"])
        etfs |= {s for s in (*book, *way) if s in ETFS}
        if not etfs:
            return self._watch(at, {})
        self.latest(etfs)
        seen = {s: p for s, (p, _) in self._pre.items() if p > 0} | self._last  # an older price beats no hedge
        px = {s: seen.get(s) or self.norm[s].ref for s in etfs if s in seen or s in self.norm}
        for k, usd in gap.items():
            x = lots[k]
            if p := px.get(x.hedge):
                self.j.hedge(k, x.hedge, -x.side * usd / p, p)
        for k, h in self.j.hedges().items():
            if (x := lots.get(k)) and x.bought:  # as much of it as is left of the stock
                target[h["etf"]] += h["qty"] * x.left / x.bought
        out = []
        self._watch(at, {s: abs(round(target[s]) - book.get(s, 0)) * (px.get(s) or self._about(s)) for s in etfs}
                    if not self._closing_time(at) else {})  # then they wait for the auction
        for s in sorted(etfs):
            goal, now_ = round(target[s]), book.get(s, 0)
            if s in moving:
                continue  # wait for what is on its way
            through = now_ * goal < 0  # in two orders, and not in the auction, which takes only one
            how, n = MARKET if through else kind, (0 if through else goal) - now_ - way[s]
            p = px.get(s) or (self._about(s) if n * now_ < 0 else 0.0)  # getting out needs no price
            # against an order for the closing auction, which the broker would refuse, or behind one
            if n * way[s] < 0 or (through and way[s] and abs(goal) * (p or self._about(s)) > SMALL):
                if self._clock() <= TIMES.last_close_order:  # still to be had back; the rest follows next minute
                    for o in self.j.open_orders():
                        if o["symbol"] == s and (b := self.b.find(o["id"])):
                            self._cancel(b)
                continue
            if not n or not p or (goal and abs(goal - now_ - way[s]) * p < SMALL):  # the whole way, not this step
                continue
            # once a minute, and in every round of the last ones
            t = "close" if how == CLOSE else f"{at:%H%M}" if self.close - at > LAST else f"{at:%H%M%S}"
            most = max(int(MARGIN * LIMITS.etf_order / p), 1)
            for i, q in enumerate(range(0, abs(n), most)):
                out.append((Order(f"{self.tag}-hedge{t}-{s}" + (f"-{i}" if i else ""), s, 1 if n > 0 else -1,
                                  min(most, abs(n) - q), how, p, now_ * n < 0), HEDGE, {}))  # fmt: skip
        self.send(out)

    def _watch(self, at: datetime, off: dict[str, float]) -> None:
        """No new trades while the hedge of what we hold is missing for minutes, for want of buying power perhaps."""
        self._bare = {s: self._bare.get(s, at) for s, usd in off.items() if usd > BARE}
        if lack := sorted(s for s, since in self._bare.items() if at - since > BARE_FOR):
            self.say(f"the hedge in {lack} is not what it should be for minutes: no new trades", "bare")
            self.halts["hedge"] = "a hedge is missing"
        else:
            self.halts.pop("hedge", None)

    # ------------------------------------------------------------------- exits

    def _due(self) -> list[Lot]:
        return [x for x in self.j.lots() if x.exit_session <= self.session]

    def exit(self, lots: list[Lot], kind: str, tag: str) -> None:
        by: dict[tuple[str, int], dict[str, int]] = defaultdict(dict)
        for x in lots:
            if x.left - x.leaving > 0:
                by[x.symbol, -x.side][x.id] = x.left - x.leaving
        if not by:
            return
        out = []
        self.latest(s for s, _ in by)
        for (s, side), parts in by.items():
            k = f"{self.tag}-{tag}-{s}-"
            n, last = self.j.tries(k)  # a refused exit is tried again under a new number, a minute later
            if last and self.at - last < timedelta(minutes=1):
                continue
            out.append((Order(f"{k}{n}", s, side, sum(parts.values()), kind, self._about(s), True), OUT, parts))
        self.send(out)

    def leave(self, lots: list[Lot], kind: str, tag: str) -> None:
        """Out, and the hedges with them. In the closing auction, and in the last minutes, a hedge goes once the order
        for its stock is accepted; at the market it follows what was sold, for in a halt nothing is."""
        self.exit(lots, kind, tag)
        if kind == MARKET and self.close - self.at > LAST:
            return
        after = {x.id: x for x in self.j.lots()}
        stuck = {k for o in self.j.open_orders() if o["purpose"] == OUT and o["kind"] == MARKET  # in a halt
                 and self.at - datetime.fromisoformat(o["made_at"]) > FILL_WITHIN for k in self.j.parts(o["id"])}  # fmt: skip
        for x in lots:
            y = after.get(x.id)
            if (y is None or y.leaving >= y.left) and x.id not in stuck and not self.j.released(x.id):
                self.j.release(x.id)

    def closing(self, at: datetime) -> None:
        """What leaves today goes into the closing auction with its hedges; once that is shut, or refuses,
        to the market."""
        due = self._due()
        for o in self.j.open_orders():  # nothing may still come in against what goes out
            if o["purpose"] == IN:
                try:
                    if s := self.b.find(o["id"]):
                        self._cancel(s)
                except BrokerError as e:
                    self.say(f"{o['id']} not looked up: {e}")
        auction = not self.early and self._clock() <= TIMES.last_close_order
        if auction and not self.j.did(self.session, "closing"):
            self.leave(due, CLOSE, "close")
            self.hedge(at, CLOSE)
            self.j.do(self.session, "closing")
        else:
            self.leave(due, MARKET, "closemkt")

    def timed_exits(self, at: datetime) -> None:
        """Positions that leave at a minute of the session."""
        t = (at - datetime(at.year, at.month, at.day, 9, 30, tzinfo=NY)).total_seconds() / 60
        due = [x for x in self._due() if x.exit_session == self.session and x.exit_at is not None and t >= x.exit_at]
        for at_ in sorted({x.exit_at for x in due if x.left > x.leaving}):
            self.leave([x for x in due if x.exit_at == at_], MARKET, f"t{at_}")

    def late_exits(self, at: datetime) -> None:
        """Positions that should have left on an earlier session."""
        old = [x for x in self.j.lots() if x.exit_session < self.session and x.left > x.leaving]
        if old:
            self.say(f"{len(old)} positions should have been closed before today: closing them now", "late exits")
            self.leave(old, MARKET, "late")
