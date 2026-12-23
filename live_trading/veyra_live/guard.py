"""Hard limits around a broker. Every order passes here, whatever the strategy code believes: the guard
asks the broker itself what is held and what is on its way."""

from __future__ import annotations

import logging
import threading
import time
from collections import deque
from datetime import timedelta

from .broker import Broker, BrokerError, Order, State, Unknown, Unsent
from .model import now
from .settings import ETFS, KILL, LIMITS, Limits

log = logging.getLogger(__name__)


class Refused(BrokerError):
    """A limit stopped the order before it was sent."""


class Busy(Unsent):
    """Too many orders in the last minute: this one waits and is sent again."""


class Guard:
    """A broker that sends only what the limits allow. Reading and cancelling pass through."""

    def __init__(self, broker: Broker, limits: Limits = LIMITS, fresh: float = 10.0):
        self.broker, self.limits, self.fresh = broker, limits, fresh
        self._lock = threading.RLock()  # orders are sent from several threads
        self._sent: deque[float] = deque()
        self._at = -1e9
        self._held: dict[str, int] = {}  # shares, signed
        self._way: dict[str, State] = {}  # orders on their way
        self._px: dict[str, float] = {}
        self._loss = 0.0

    def __getattr__(self, name: str):
        return getattr(self.broker, name)

    def _look(self) -> None:
        """What the broker holds and has open, at most ``fresh`` seconds old."""
        if time.monotonic() - self._at < self.fresh:
            return
        # orders first: one that fills in between is counted twice, never missed
        way = {o.id: o for o in self.broker.orders(now() - timedelta(days=5)) if not o.over}
        pos, a = self.broker.positions(), self.broker.account()
        if a.blocked:
            raise Refused("the account is blocked or suspended")
        self._way, self._held = way, {s: p.qty for s, p in pos.items()}
        self._px |= {s: p.price for s, p in pos.items()}
        self._loss = a.last_equity - a.equity
        self._at = time.monotonic()

    def _coming(self, symbol: str) -> list[int]:
        return [o.side * (o.qty - o.filled) for o in self._way.values() if o.symbol == symbol]

    def _worst(self, symbol: str) -> int:
        """The largest position, in shares, that the open orders can lead to."""
        h, c = self._held.get(symbol, 0), self._coming(symbol)
        return max(abs(h + sum(q for q in c if q > 0)), abs(h + sum(q for q in c if q < 0)))

    def check(self, o: Order) -> None:
        """Raise :class:`Refused` if the order breaks a limit. What looks wrong on a picture a few seconds
        old is looked at again: an exit must not fail because its position was not in it yet."""
        try:
            self._check(o)
        except Refused:
            if KILL.exists() or time.monotonic() - self._at < 0.5:
                raise
            self._at = -1e9
            self._check(o)

    def _check(self, o: Order) -> None:
        lim = self.limits
        if KILL.exists():
            raise Refused("the kill switch is on")
        if o.side not in (1, -1) or o.qty <= 0 or not 0 < o.price < 1e6:
            raise Refused(f"not a sensible order: {o}")
        self._look()
        clock = time.monotonic()
        while self._sent and clock - self._sent[0] > 60:
            self._sent.popleft()
        self._px[o.symbol] = o.price
        held, etf = self._held.get(o.symbol, 0), o.symbol in ETFS
        same = sum(q for q in self._coming(o.symbol) if q * o.side > 0)
        after = held + same + o.side * o.qty
        if held * after < 0:  # also catches an exit sent twice
            raise Refused(f"{o.symbol}: would turn a position of {held} into {after}")
        if o.dollars > (lim.etf_order if etf else lim.stock_order):
            raise Refused(f"{o.symbol}: ${o.dollars:,.0f} in one order")
        less = held * o.side < 0  # it only reduces a position: always allowed, if need be a little later
        if len(self._sent) >= lim.orders_per_minute * (1.5 if less else 1):
            raise Busy(f"{len(self._sent)} orders in the last minute")
        if less:
            return
        if self._loss >= lim.day_loss:
            raise Refused(f"${self._loss:,.0f} lost today: no new positions")
        if etf:
            return
        if abs(after) * o.price > lim.stock_position:
            raise Refused(f"{o.symbol}: position would be ${abs(after) * o.price:,.0f}")
        names = {s for s in (*self._held, *(q.symbol for q in self._way.values())) if s not in ETFS}
        total = sum(self._worst(s) * self._px.get(s, 0.0) for s in names)
        if total + o.dollars > lim.stock_total:
            raise Refused(f"stock positions would be ${total + o.dollars:,.0f}")

    def submit(self, o: Order) -> State:
        with self._lock:
            self.check(o)
            self._sent.append(time.monotonic())
            # counted as on its way before we know: a lost answer must not hide it
            self._way[o.id] = State(o.id, o.symbol, o.side, o.qty, o.kind, "unknown")
        try:
            s = self.broker.submit(o)
        except BrokerError as e:
            if not isinstance(e, Unknown):
                with self._lock:
                    self._way.pop(o.id, None)
            raise
        with self._lock:
            self._way[o.id] = s
            self._held[o.symbol] = self._held.get(o.symbol, 0) + o.side * s.filled
        return s


def kill(broker: Broker, flatten: bool = False) -> str:
    """Stop: no new orders from any of our programs, everything open cancelled. ``flatten`` also
    closes all positions at the market; without it Alpaca is told to refuse new orders too."""
    KILL.parent.mkdir(parents=True, exist_ok=True)
    KILL.write_text(f"{now():%Y-%m-%d %H:%M:%S} UTC flatten={flatten}\n")
    n = broker.cancel_all()
    if flatten:
        return f"{n} orders cancelled, {broker.close_all()} positions being closed"
    broker.suspend(True)
    return f"{n} orders cancelled, trading suspended at the broker, positions kept"


def release(broker: Broker) -> None:
    """Undo :func:`kill`. Only ever on the owner's word."""
    broker.suspend(False)
    KILL.unlink(missing_ok=True)
