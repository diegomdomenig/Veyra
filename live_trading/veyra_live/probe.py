"""Handoff steps 1 and 2: one share at a time, what does each kind of order do at Alpaca?

``python -m veyra_live.probe night``  any time the market is shut (after 19:00): ids, opposite orders,
cancelling, suspending, and an opening-auction order that stays queued;
``... opening`` before 09:28 and ``... day`` in the session; ``... closing`` at 15:40-15:50;
``... speed`` at 09:25-09:27: how fast are 30 orders for the opening auction taken? They are cancelled again;
``... show`` what became of all probe orders. Each step is added to ``data/live/probe/log.jsonl``.
"""

from __future__ import annotations

import argparse
import json
import statistics
import time
from datetime import timedelta

from . import timing
from .broker import CLOSE, MARKET, OPEN, Alpaca, BrokerError, Order, State
from .guard import Guard
from .hands import journal
from .model import now
from .outbox import Outbox
from .settings import ETFS, LIMITS, LIVE, NY

OUT = LIVE / "probe" / "log.jsonl"
LIQUID = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA", "AVGO", "JPM", "V", "WMT", "XOM", "UNH", "MA", "JNJ", "PG", "HD", "COST", "ABBV", "BAC", "MRK", "CVX", "PEP", "AMD", "ADBE", "CRM", "NFLX", "TMO", "WFC", "DIS"]  # fmt: skip


def note(step: str, **kw) -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    row = {"at": f"{now().astimezone(NY):%Y-%m-%d %H:%M:%S}", "step": step, **kw}
    with OUT.open("a", encoding="utf8") as f:
        f.write(json.dumps(row, default=str) + "\n")
    print(row["at"], step, {k: v for k, v in kw.items()})


def free() -> bool:
    """May the account be used for tests? Not once the strategy trades on it: ``closing`` would sell what it holds."""
    j, sign = journal(False), LIVE / "paper" / "heartbeat"
    return not j.book() and not j.open_orders() and not (sign.exists() and time.time() - sign.stat().st_mtime < 600)


class Probe:
    def __init__(self) -> None:
        off = timing.offset()
        if abs(off) > LIMITS.clock_offset:
            raise SystemExit(f"the clock is off by {off:.1f} s")
        self.b = Guard(Alpaca())
        self.b.look()
        self.tag = f"{now().astimezone(NY):%m%d%H%M%S}"
        note("clock", offset=round(off, 3), broker=self.b.clock())

    def send(self, step: str, symbol: str, side: int, kind: str = MARKET, price: float = 700.0, qty: int = 1,
             id: str | None = None):  # fmt: skip
        o = Order(id or f"probe-{self.tag}-{step}", symbol, side, qty, kind, price, limit=price * (1 + 0.3 * side))
        t0 = time.monotonic()
        try:
            s = self.b.submit(o)
        except BrokerError as e:
            note(step, order=f"{symbol} {side:+d} {kind}", error=type(e).__name__, why=str(e))
            return None
        note(step, order=f"{symbol} {side:+d} {kind}", status=s.status, id=s.id,
             seconds=round(time.monotonic() - t0, 2))  # fmt: skip
        return s

    def wait(self, step: str, s, seconds: float = 20):
        """Until the order is over; how long that took."""
        t0 = time.monotonic()
        while s and not s.over and time.monotonic() - t0 < seconds:
            time.sleep(0.5)
            s = self.b.find(s.id)
        if s:
            note(step + ": later", status=s.status, filled=s.filled, price=s.price,
                 submitted=s.submitted, filled_at=s.filled_at, waited=round(time.monotonic() - t0, 1))  # fmt: skip
        return s

    def night(self) -> None:
        a = self.send("queued-open", "SPY", 1, OPEN)
        if a:
            self.send("same-id-again", "SPY", 1, OPEN, id=a.id)
        self.send("opposite-while-open", "SPY", -1, OPEN)
        self.send("opposite-market", "SPY", -1)
        c = self.send("queued-close", "XLF", 1, CLOSE, 60)
        d = self.send("queued-market", "XLK", 1, MARKET, 300)
        for s in (c, d):
            if s:
                self.b.cancel(s)
                self.wait("cancel", s)
        if d:  # may the id of a dead order be used again?
            self.send("id-of-a-cancelled-order", "XLK", 1, MARKET, 300, id=d.id)
        self.b.broker.suspend(True)
        try:  # past the guard, which would stop it itself
            r = self.b.broker.submit(Order(f"probe-{self.tag}-suspended", "XLV", 1, 1, MARKET, 200, limit=260))
            note("order-while-suspended", status=r.status)
            self.b.cancel(r)
        except BrokerError as e:
            note("order-while-suspended", error=type(e).__name__, why=str(e))
        finally:
            self.b.broker.suspend(False)
        note("account", **self.b.account().__dict__)

    def opening(self) -> None:
        self.send("open-long", "XLF", 1, OPEN, 60)
        self.send("open-short", "XLE", -1, OPEN, 100)

    def day(self) -> None:
        for step, side in (("buy", 1), ("sell", -1)):  # handoff step 1
            self.wait(step, self.send(step, "XLP", side, MARKET, 100))
        self.wait("short", self.send("short", "XLU", -1, MARKET, 100))
        self.send("open-too-late", "XLB", 1, OPEN, 100)
        # a long position sold for two shares: does it flip? (past the guard, which forbids it)
        self.wait("long", self.send("long", "XLV", 1, MARKET, 200))
        try:
            r = self.b.broker.submit(Order(f"probe-{self.tag}-flip", "XLV", -1, 2, MARKET, 200, limit=140))
            self.wait("flip", r)
        except BrokerError as e:
            note("flip", error=type(e).__name__, why=str(e))
        note("positions", **{s: p.qty for s, p in self.b.positions().items()})

    def speed(self) -> None:
        """Through the sender that the engine uses."""
        out, t0 = Outbox(self.b), time.monotonic()
        for i, s in enumerate(LIQUID):
            out.put(Order(f"probe-{self.tag}-speed-{i}", s, 1, 1, OPEN, 700.0, limit=1000.0), until=now() + timedelta(seconds=60))
        got = []
        while len(got) < len(LIQUID) and time.monotonic() - t0 < 75:
            time.sleep(0.05)
            got += [(r, time.monotonic() - t0) for r in out.results()]
        out.close()
        fine = sorted(r.seconds for r, _ in got if isinstance(r.said, State))
        note("speed", sent=len(LIQUID), taken=len(fine), all_after=round(max((t for _, t in got), default=0), 2),
             median=round(statistics.median(fine), 2) if fine else None, slowest=round(fine[-1], 2) if fine else None,
             refused=[f"{r.order.symbol}: {r.said}" for r, _ in got if not isinstance(r.said, State)][:5])  # fmt: skip
        t0, n = time.monotonic(), 0
        for r, _ in got:
            if isinstance(r.said, State):
                try:
                    self.b.cancel(r.said)
                    n += 1
                except BrokerError as e:
                    note("cancel", id=r.order.id, error=str(e))
        note("cancelled", orders=n, seconds=round(time.monotonic() - t0, 2))

    def closing(self) -> None:
        """Every probe position leaves: stocks in the closing auction, ETFs, which the paper account does not fill there, now."""
        for s, p in self.b.positions().items():
            self.send(f"close-{s}", s, -1 if p.qty > 0 else 1, MARKET if s in ETFS else CLOSE, p.price, abs(p.qty))

    def show(self) -> None:
        for s in self.b.orders(now() - timedelta(days=7)):
            if s.id.startswith("probe"):
                note("order", id=s.id, kind=s.kind, side=s.side, symbol=s.symbol, status=s.status,
                     filled=s.filled, price=s.price, submitted=s.submitted, filled_at=s.filled_at)  # fmt: skip
        note("positions", **{s: p.qty for s, p in self.b.positions().items()})


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("step", choices=["night", "opening", "speed", "day", "closing", "show"])
    step = p.parse_args().step
    if step != "show" and not free():
        raise SystemExit("the strategy trades on this account: no tests")
    getattr(Probe(), step)()
