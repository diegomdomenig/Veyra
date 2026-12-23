"""Sends orders in a few threads of its own, the most important first, so that a slow broker holds up nothing else.

The loop writes an order down and puts it here; what became of it is fetched with ``results`` and written down by the
loop, for the journal belongs to its thread. An order waits here while Alpaca's requests of a minute are used up, and is
given up when its time is over. After a restart this is empty: the journal knows which orders were never answered.
"""

from __future__ import annotations

import logging
import threading
import time
from collections import deque
from dataclasses import dataclass, field
from datetime import datetime

from . import model
from .broker import Broker, BrokerError, Order, State, Unknown, Unsent

log = logging.getLogger(__name__)

EXIT, HEDGE, ENTRY = 0, 1, 2  # in this order
AT_ONCE = 16  # orders sent at the same time
AGAIN = 1.0  # seconds until an order that did not arrive is sent again


class TooLate(BrokerError):
    """Its time was over before it could be sent."""


@dataclass(order=True)
class Item:
    rank: tuple[int, float]  # what it is for, and minus what it is worth
    n: int
    order: Order = field(compare=False)
    until: datetime | None = field(compare=False)  # no new attempt after that
    urgent: bool = field(compare=False)  # may use the requests that are kept back
    after: float = field(compare=False, default=0.0)  # not before


@dataclass(frozen=True)
class Result:
    order: Order
    said: State | Exception
    seconds: float  # that the last attempt took


class Outbox:
    def __init__(self, broker: Broker, requests: int = 190, keep: int = 40, threads: int = AT_ONCE) -> None:
        """``threads`` = 0: everything is sent within ``pump``, for the tests."""
        self.b, self.most, self.keep = broker, requests, keep
        self._items: list[Item] = []
        self._busy: set[str] = set()
        self._done: deque[Result] = deque()
        self._go = threading.Condition()
        self._n, self._stop = 0, False
        for i in range(threads):
            threading.Thread(target=self._run, name=f"orders {i}", daemon=True).start()

    def put(self, order: Order, what: int = ENTRY, worth: float = 0.0, until: datetime | None = None,
            urgent: bool = False) -> None:  # fmt: skip
        with self._go:
            self._n += 1
            self._items.append(Item((what, -worth), self._n, order, until, urgent or what != ENTRY))
            self._go.notify()

    def __contains__(self, order_id: str) -> bool:
        """It waits here or is being sent, or its answer was not fetched yet."""
        with self._go:
            return (order_id in self._busy or any(i.order.id == order_id for i in self._items)
                    or any(r.order.id == order_id for r in self._done))  # fmt: skip

    def __len__(self) -> int:
        with self._go:
            return len(self._items) + len(self._busy)

    def take_back(self, order_id: str) -> bool:
        """True if it had not been sent and now never will be."""
        with self._go:
            n = len(self._items)
            self._items = [i for i in self._items if i.order.id != order_id]
            return len(self._items) < n

    def results(self) -> list[Result]:
        with self._go:
            out = list(self._done)
            self._done.clear()
            return out

    def close(self) -> None:
        with self._go:
            self._stop = True
            self._go.notify_all()

    # ------------------------------------------------------------------- the threads

    def _next(self) -> Item | None:
        """The most important order that may go now."""
        t, used = time.monotonic(), self.b.used
        for i in sorted(self._items):
            if (late := i.until is not None and model.now() > i.until) or (
                    i.after <= t and used + len(self._busy) < self.most - (0 if i.urgent else self.keep)):  # fmt: skip
                self._items.remove(i)
                if not late:
                    self._busy.add(i.order.id)
                    return i
                self._done.append(Result(i.order, TooLate("its time was over before it could be sent"), 0.0))
        return None

    def _send(self, i: Item) -> None:
        t = time.monotonic()
        try:
            said: State | Exception = self.b.submit(i.order)
        except Exception as e:  # noqa: BLE001 - told apart by the loop
            said = e
        with self._go:
            self._busy.discard(i.order.id)
            if isinstance(said, Unsent) and not isinstance(said, Unknown) and i.until is not None:
                log.warning("%s did not arrive (%s): again", i.order.id, said)
                i.after = time.monotonic() + AGAIN
                self._items.append(i)
            else:
                self._done.append(Result(i.order, said, time.monotonic() - t))

    def _run(self) -> None:
        while True:
            with self._go:
                while not self._stop and (i := self._next()) is None:
                    self._go.wait(0.2)
                if self._stop:
                    return
            self._send(i)

    def pump(self) -> None:
        """Without threads: try everything that waits once."""
        for _ in range(len(self._items)):
            with self._go:
                i = self._next()
            if i:
                self._send(i)
