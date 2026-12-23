"""Hard limits around a broker. Every order passes here, whatever the strategy code believes: the guard
asks the broker itself what is held and what is on its way."""

from __future__ import annotations

import logging
import math
import threading
import time
from collections import Counter
from dataclasses import dataclass, replace
from datetime import datetime, timedelta

from .broker import Account, Broker, BrokerError, Order, State, Unknown, Unsent
from .model import now
from .settings import ETFS, KILL, LIMITS, Limits

log = logging.getLogger(__name__)


class Refused(BrokerError):
    """A limit stopped the order before it was sent."""


class Blind(Unsent):
    """What the broker holds is not known well enough for this order now: it waits."""


@dataclass(frozen=True)
class Picture:
    """What the broker holds and has open, read so that nothing was filled in between."""

    orders: dict[str, State]  # every one since the moment asked for, by our id
    held: dict[str, int]  # shares, signed
    price: dict[str, float]
    at: float  # ``time.monotonic`` before the first request


AGAIN = 2.0  # seconds: a refusal has the picture taken again, at most this often
OLD = 60.0  # seconds after which a picture is too old to open or enlarge a position
MONEY_OLD, MONEY_DEAD = 30.0, 600.0  # the same for the account: asked again, and not good enough any more
MOST_A_DAY, MOST_A_NAME = 4_000, 60  # orders that open or enlarge: far beyond any real day, against a loop gone wild


class Guard:
    """A broker that sends only what the limits allow. Reading and cancelling pass through.

    The picture is taken by ``look``, once a round, and serves the engine as well. An order that only makes a position
    smaller never waits for it: it goes by the last one there is."""

    def __init__(self, broker: Broker, limits: Limits = LIMITS):
        self.broker, self.limits = broker, limits
        self._lock = threading.RLock()  # orders are sent from several threads
        self._looking, self._tried = threading.RLock(), -1e9  # when the last look began, whatever came of it
        self.picture: Picture | None = None
        self.money: Account | None = None
        self._money_at = -1e9
        self._since = now() - timedelta(days=5)
        self._held: dict[str, int] = {}  # as in the picture, with what our own orders filled since
        self._way: dict[str, State] = {}  # orders on their way, ours of this moment included
        self._mine: dict[str, float] = {}  # when an order of ours was sent
        self._px: dict[str, float] = {}
        self._count: Counter[str] = Counter()

    def know(self, prices: dict[str, float]) -> None:
        """Rough prices, to count open orders of names we do not hold yet, as after a restart."""
        self._px = prices | self._px

    def __getattr__(self, name: str):
        return getattr(self.broker, name)

    # ------------------------------------------------------------------- the picture

    def look(self, since: datetime | None = None) -> Picture:
        """Orders (submitted after ``since``, by default as the last time) and positions as they are now."""
        with self._looking:
            self._since = since or self._since
            t = self._tried = time.monotonic()
            before = self._orders()
            for _ in range(3):  # until nothing was filled while we looked
                pos = self.broker.positions()
                after = self._orders()
                if {k: o.filled for k, o in after.items()} == {k: o.filled for k, o in before.items()}:
                    break
                before = after
            p = Picture(after, {s: x.qty for s, x in pos.items() if x.qty}, {s: x.price for s, x in pos.items()}, t)
            with self._lock:
                new = {k: o for k, o in self._way.items() if k not in after and self._mine.get(k, -1e9) >= t - 1}
                self._way = {k: o for k, o in after.items() if not o.over} | new
                self._held, self.picture = dict(p.held), p
                self._px |= {s: x for s, x in p.price.items() if x > 0}
            self._look_at_money()
            return p

    def _orders(self) -> dict[str, State]:
        return {o.id: o for o in self.broker.orders(self._since)}

    def _look_at_money(self) -> None:
        if time.monotonic() - self._money_at < MONEY_OLD:
            return
        try:
            self.money, self._money_at = self.broker.account(), time.monotonic()
        except Exception as e:  # noqa: BLE001 - nothing new is opened once the last answer is too old; the fills are read all the same
            log.warning("account not read: %s: %s", type(e).__name__, e)

    # ------------------------------------------------------------------- the limits

    def _coming(self, symbol: str) -> list[int]:
        return [o.side * (o.qty - o.filled) for o in self._way.values() if o.symbol == symbol]

    def _worst(self, symbol: str) -> int:
        """The largest position, in shares, that the open orders can lead to."""
        h, c = self._held.get(symbol, 0), self._coming(symbol)
        return max(abs(h + sum(q for q in c if q > 0)), abs(h + sum(q for q in c if q < 0)))

    def _check(self, o: Order) -> Order:
        """The order as it may be sent; :class:`Refused` if it breaks a limit."""
        lim = self.limits
        if KILL.exists():
            raise Refused("the kill switch is on")
        if o.side not in (1, -1) or o.qty <= 0 or not 0 < o.price < 1e6 or (o.limit is not None and not 0 < o.limit < 1e6):
            raise Refused(f"not a sensible order: {o}")
        self._px[o.symbol] = o.price
        held, etf = self._held.get(o.symbol, 0), o.symbol in ETFS
        same = sum(q for q in self._coming(o.symbol) if q * o.side > 0)
        less = held * o.side < 0  # it reduces a position: always allowed
        if o.reduce:
            if self.picture is None:
                return o  # nothing is known of the broker, and it refuses by itself to sell more than is there
            room = abs(held) - abs(same) if less else 0
            if room <= 0:
                raise Refused(f"{o.symbol}: nothing left to close (the broker holds {held}, {same} on their way)")
            if room < o.qty:
                log.error("%s: only %d of %d shares are there to close", o.id, room, o.qty)
                o = replace(o, qty=room)
        after = held + same + o.side * o.qty
        if held * after < 0:  # also catches an exit sent twice
            raise Refused(f"{o.symbol}: would turn a position of {held} into {after}")
        if less:
            return o
        if self.picture is None or time.monotonic() - self.picture.at > OLD:
            raise Blind(f"{o.symbol}: the broker's positions are not known at the moment")
        if o.dollars > (lim.etf_order if etf else lim.stock_order):
            raise Refused(f"{o.symbol}: ${o.dollars:,.0f} in one order")
        if abs(after) * o.price > (lim.etf_position if etf else lim.stock_position):
            raise Refused(f"{o.symbol}: position would be ${abs(after) * o.price:,.0f}")
        if self._count[""] >= MOST_A_DAY or self._count[o.symbol] >= MOST_A_NAME * (1 + 9 * etf):
            raise Refused(f"{o.symbol}: too many orders today ({self._count['']}, {self._count[o.symbol]} in this name)")
        if etf:
            return o  # a hedge, wanted all the more on a bad day
        if self.money is None or time.monotonic() - self._money_at > MONEY_DEAD:
            raise Blind(f"{o.symbol}: the account is not known at the moment")
        if self.money.blocked:
            raise Refused("the account is blocked or suspended")
        if (loss := self.money.last_equity - self.money.equity) >= lim.day_loss:
            raise Refused(f"${loss:,.0f} lost today: no new positions")
        names = {s for s in (*self._held, *(q.symbol for q in self._way.values())) if s not in ETFS}
        total = sum(self._worst(s) * self._px.get(s, 0.0) for s in names)
        if total + o.dollars > lim.stock_total:
            raise Refused(f"stock positions would be ${total + o.dollars:,.0f}")
        return o

    def check(self, o: Order) -> Order:
        """What looks wrong on a picture a few seconds old is looked at again: an exit must not fail because its
        position was not in it yet."""
        for again in (True, False):
            with self._lock:
                try:
                    x, why = self._check(o), None
                except (Refused, Blind) as e:
                    x, why = o, e
                if why is None and x.qty == o.qty:
                    return x
            if not again or KILL.exists() or (self.picture and time.monotonic() - self.picture.at < AGAIN):
                break
            asked = time.monotonic()
            try:
                with self._looking:
                    if self._tried < asked:  # else another thread has looked while this one waited for its turn
                        self.look()
            except BrokerError as e:
                log.warning("not looked again: %s", e)
                break
        if why:
            raise why
        return x

    def submit(self, o: Order) -> State:
        with self._lock:  # what one thread is about to send counts for the others
            if (p := self.picture) and o.id in p.orders:  # an earlier attempt arrived after all
                return p.orders[o.id]
            self._way.pop(o.id, None)  # a second attempt does not count beside the first
        o = self.check(o)
        with self._lock:
            o = self._check(o)
            self._mine[o.id] = math.inf  # until there is an answer, however long that takes
            # counted as on its way before we know: a lost answer must not hide it
            self._way[o.id] = State(o.id, o.symbol, o.side, o.qty, o.kind, "unknown")
            if not o.reduce:
                self._count.update(["", o.symbol])
        try:
            s = self.broker.submit(o)
        except Exception as e:
            with self._lock:
                self._mine[o.id] = time.monotonic()
                if isinstance(e, BrokerError) and not isinstance(e, Unknown):
                    self._way.pop(o.id, None)
            raise
        with self._lock:
            self._mine[o.id] = time.monotonic()
            if s.over:
                self._way.pop(o.id, None)
            elif o.id in self._way:
                self._way[o.id] = s
            if self.picture is None or o.id not in self.picture.orders:  # else a look since has counted it
                self._held[o.symbol] = self._held.get(o.symbol, 0) + o.side * s.filled
        return s


def block(flatten: bool = False) -> str:
    """Write the file that stops our programs. Returns what is wrong, "" if nothing."""
    try:
        KILL.parent.mkdir(parents=True, exist_ok=True)
        KILL.write_text(f"{now():%Y-%m-%d %H:%M:%S} UTC flatten={flatten}\n")
    except OSError as e:  # the broker's side matters more
        return f"; THE FILE {KILL} COULD NOT BE WRITTEN, a running program goes on: {e}"
    return ""


FOR_AUCTION = 90  # more tries, five times as far apart, while orders are open: those of an auction cannot be cancelled before it
QUIET = 8  # looks in a row without an open order (and position) until we believe it: about 15 seconds


def kill(broker: Broker, flatten: bool = False, tries: int = 30, pause: float = 2.0) -> str:
    """Stop: no new orders from any of our programs, everything open cancelled. ``flatten`` also
    closes all positions at the market; without it Alpaca is told to refuse new orders too. Goes on
    past every failure, and for a while after all is quiet: the last orders may still be arriving. An order that waits
    for an auction cannot be cancelled in its last minutes: then it goes on until the auction is over."""
    no_file = block(flatten)
    n, left, trouble, quiet, way, held = 0, "not looked at", "", 0, [], {}
    # an earlier ``kill`` suspended the account, and closing takes orders
    steps = ((lambda: broker.suspend(False) or 0, broker.cancel_all, broker.close_all) if flatten
             else (broker.cancel_all, lambda: broker.suspend(True) or 0))  # fmt: skip
    for i in range(tries + FOR_AUCTION):
        if i >= tries and not way and (quiet or not held):
            break
        if i == tries:
            log.warning("%d orders cannot be cancelled now: waiting for their auction. Leave this running", len(way))
        if i:
            time.sleep(pause * (5 if i >= tries and way else 1))
        trouble = ""
        for do in steps if not quiet else ():
            try:
                n += do()
            except Exception as e:  # noqa: BLE001 - nothing may end this early
                trouble += f"; {e or type(e).__name__}"
        try:
            way = [o.id for o in broker.orders(now() - timedelta(days=5)) if not o.over]
            held = {s: p.qty for s, p in broker.positions().items() if p.qty} if flatten else {}
        except Exception as e:  # noqa: BLE001
            trouble, quiet = f"{trouble}; {e or type(e).__name__}", 0
            continue
        left = f"still open: {way or 'no orders'}" + (f", {held or 'no positions'}" if flatten else "")
        quiet = 0 if way or held or trouble else quiet + 1
        if quiet >= QUIET:
            break
    done = "positions closed" if flatten else "trading suspended at the broker, positions kept"
    ok = not trouble and quiet
    return f"{n} cancelled or closed; {left}" + (f"; {done}" if ok else f"; PROBLEMS{trouble or ': not finished'}") + no_file


def release(broker: Broker) -> None:
    """Undo :func:`kill`. Only ever on the owner's word."""
    broker.suspend(False)
    KILL.unlink(missing_ok=True)
