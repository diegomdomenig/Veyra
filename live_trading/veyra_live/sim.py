"""A broker that trades on paper of our own: for the shadow day (orders switched off) and the tests. Market
orders fill at once at the latest price, auction orders after the auction."""

from __future__ import annotations

import threading
from collections.abc import Callable
from dataclasses import replace
from datetime import date, datetime

from .broker import (
    CLOSE,
    MARKET,
    OPEN,
    Account,
    Asset,
    BrokerError,
    Order,
    Position,
    Rejected,
    State,
    unlimited,
)
from .journal import Journal
from .settings import CAPITAL, ETFS, NY, TIMES


class Sim:
    """``price(symbol)``: the latest price. ``journal``: positions and open orders are taken over from it."""

    def __init__(self, price: Callable[[str], float], sessions: dict[date, datetime],
                 clock: Callable[[], datetime], journal: Journal | None = None,
                 known: dict[str, Asset] | None = None, capital: float = CAPITAL):  # fmt: skip
        """``known``: what :meth:`assets` answers, the real broker's list on a shadow day."""
        self.capital = capital
        self.known = known or {}
        self.price, self._sessions, self._clock = price, sessions, clock
        self.held: dict[str, int] = dict(journal.book()) if journal else {}
        self.all: dict[str, State] = {}
        self.halted, self.used = False, 0
        self.auctions = TIMES.hedges_close is None  # does an ETF fill in an auction? Not in Alpaca's paper account
        self._lock = threading.RLock()
        for o in journal.open_orders() if journal else ():
            if o["broker_id"]:
                self.all[o["id"]] = State(o["id"], o["symbol"], o["side"], o["qty"], o["kind"], o["status"],
                                          o["filled"], o["price"], o["broker_id"], o["made_at"], None, o["lim"])  # fmt: skip

    def _price(self, symbol: str) -> float | None:
        try:
            return self.price(symbol)
        except (LookupError, OSError):  # a name without a usable quote, or no answer
            return None

    def _settle(self) -> None:
        with self._lock:
            self._trade()

    def _trade(self) -> None:
        at = self._clock().astimezone(NY)
        m = at.hour * 60 + at.minute
        shut = self._sessions.get(at.date())
        for k, s in list(self.all.items()):
            due = {MARKET: 570, OPEN: 571, CLOSE: 961 if not shut else shut.hour * 60 + 1}[s.kind]
            if not s.over and s.kind == MARKET and s.submitted and self._gone(datetime.fromisoformat(s.submitted), at):
                self.all[k] = replace(s, status="expired")
            elif not s.over and shut and m >= due and not (s.kind == MARKET and at >= shut):
                gone = s.kind != MARKET and s.symbol in ETFS and not self.auctions
                if gone or (p := self._price(s.symbol)) is None:
                    if s.kind != MARKET:  # an auction gives back what it does not fill; at the market it waits
                        self.all[k] = replace(s, status="expired")
                    continue
                if s.limit is not None and s.side * (p - s.limit) > 0:
                    if s.kind == MARKET:
                        continue  # it waits for a better price
                    self.all[k] = replace(s, status="expired")  # the auction was at a worse price
                    continue
                self.all[k] = replace(s, status="filled", filled=s.qty, price=p, filled_at=at.isoformat())
                self.held[s.symbol] = self.held.get(s.symbol, 0) + s.side * (s.qty - s.filled)
        self.held = {s: q for s, q in self.held.items() if q}

    def _gone(self, sent: datetime, at: datetime) -> bool:
        """A day order ends with its session; one sent after the close is for the next."""
        shut = self._sessions.get(sent.astimezone(NY).date())
        return bool(shut and sent < shut <= at)

    def account(self) -> Account:
        return Account(self.capital, self.capital, 4 * self.capital, self.halted)

    def clock(self) -> datetime:
        return self._clock()

    def sessions(self, start: date, end: date) -> dict[date, datetime]:
        return {d: c for d, c in self._sessions.items() if start <= d <= end}

    def assets(self) -> dict[str, Asset]:
        return self.known

    def positions(self) -> dict[str, Position]:
        with self._lock:
            self._trade()
            held = dict(self.held)
        return {s: Position(s, q, self._price(s) or 0.0) for s, q in held.items()}

    def submit(self, order: Order) -> State:
        with self._lock:
            return self._submit(order)

    def _submit(self, order: Order) -> State:
        if order.id in self.all:
            return self.all[order.id]
        if not order.limit and not unlimited(order):
            raise Rejected("an order without a limit: none is ever sent")
        at = self._clock().astimezone(NY)
        m = at.hour * 60 + at.minute
        if (order.kind == OPEN and 568 <= m < 1140) or (order.kind == CLOSE and 950 <= m < 1140):
            raise Rejected("too late for the auction")
        if self.halted:
            raise Rejected("new orders are rejected by user request")
        a = self.known.get(order.symbol)
        if a and not a.shortable and order.side < 0 and self.held.get(order.symbol, 0) < order.qty:
            raise Rejected("cannot be sold short")
        if any(not s.over and s.symbol == order.symbol and s.side != order.side for s in self.all.values()):
            raise Rejected("potential wash trade detected")
        held = self.held.get(order.symbol, 0)
        same = sum(s.qty - s.filled for s in self.all.values() if not s.over and s.symbol == order.symbol and s.side == order.side)
        if held * order.side < 0 and order.qty + same > abs(held):
            raise Rejected(f"insufficient qty available for order (requested: {order.qty}, available: {abs(held) - same})")
        self.all[order.id] = State(order.id, order.symbol, order.side, order.qty, order.kind, "accepted",
                                   broker_id="sim-" + order.id, submitted=at.isoformat(), limit=order.limit)  # fmt: skip
        self._settle()
        return self.all[order.id]

    def find(self, order_id: str) -> State | None:
        self._settle()
        return self.all.get(order_id)

    def orders(self, after: datetime) -> list[State]:
        self._settle()
        return list(self.all.values())

    def cancel(self, state: State) -> None:
        t = self._clock().astimezone(NY)
        m = t.hour * 60 + t.minute
        if (state.kind == OPEN and 568 <= m < 571) or (state.kind == CLOSE and 950 <= m <= 961):
            return  # Alpaca answers 422, as for an order that is over
        if not self.all[state.id].over:
            self.all[state.id] = replace(self.all[state.id], status="canceled")

    def cancel_all(self) -> int:
        n = [s for s in self.all.values() if not s.over]
        for s in n:
            self.cancel(s)
        return len(n)

    def close_all(self) -> int:
        if self.halted and self.held:
            raise BrokerError("new orders are rejected by user request")
        n, self.held = len(self.held), {}
        return n

    def suspend(self, on: bool) -> None:
        self.halted = on
