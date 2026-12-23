"""What the owner does by hand, with the broker's account in view: ``status``, ``kill``, ``release``, ``adopt``."""

from __future__ import annotations

import logging
from datetime import datetime, timedelta

from . import guard, timing
from .broker import Alpaca, Broker
from .journal import WAITING, Journal
from .model import now
from .settings import KILL, LIVE, NY

log = logging.getLogger("veyra_live")

LOST = timedelta(minutes=10)  # an order that was written down and is not at the broker after so long never will be


def journal(shadow: bool) -> Journal:
    return Journal(LIVE / ("shadow" if shadow else "paper") / "journal.sqlite")


def differences(b: Broker, j: Journal) -> dict[str, tuple[int, int]]:
    """Our book and the broker's positions where they differ, after the latest word on our orders."""
    if way := [s.id for s in b.orders(now() - timedelta(days=7)) if j.heard(s) and not s.over]:
        log.warning("still open: %s", way)
    old = now() - LOST  # a younger one may still be sent by the program that runs
    for r in j.open_orders():
        if r["status"] == WAITING and datetime.fromisoformat(r["made_at"]) < old and not b.find(r["id"]):
            j.failed(r["id"], "never reached the broker")
    ours, real = j.book(), {s: p.qty for s, p in b.positions().items() if p.qty}
    return {s: (ours.get(s, 0), real.get(s, 0)) for s in {*ours, *real} if ours.get(s, 0) != real.get(s, 0)}


def status() -> None:
    b, j = Alpaca(), journal(False)
    a = b.account()
    try:
        off = f"{timing.offset():.2f} s"
    except Exception as e:  # noqa: BLE001 - the positions matter more
        off = f"unknown ({type(e).__name__})"
    print(f"equity ${a.equity:,.2f} ({a.equity - a.last_equity:+,.2f} today), blocked: {a.blocked}, "
          f"kill switch: {KILL.exists()}, clock offset {off}")  # fmt: skip
    print("broker:", {s: p.qty for s, p in b.positions().items()}, "| our book:", j.book())
    for o in b.orders(now() - timedelta(days=5)):
        if not o.over:
            print("open:", o.id, o.symbol, o.side * o.qty, o.kind, o.status)


def kill(flatten: bool) -> None:
    guard.block(flatten)  # before the keys are read: without them this alone stops a running program
    print(guard.kill(Alpaca(), flatten))


def release() -> None:
    b, j = Alpaca(), journal(False)
    if diff := differences(b, j):
        raise SystemExit(f"not released: positions differ (ours, the broker's): {diff}. See ``adopt``")
    guard.release(b)
    print("released")


def adopt() -> None:
    b, j = Alpaca(), journal(False)
    differences(b, j)
    for _ in range(5):  # until nothing of ours moved while we looked: it would be counted twice
        book, real = j.book(), {s: p.qty for s, p in b.positions().items() if p.qty}
        differences(b, j)
        way = [r["id"] for r in j.open_orders()]
        if not way and j.book() == book:
            break
    else:
        raise SystemExit(f"not now: orders are still open: {way}")
    done, rest = j.adopt(now().astimezone(NY).date(), real)
    print("changed:", done or "nothing", "\nto be closed by hand:", rest or "nothing")
