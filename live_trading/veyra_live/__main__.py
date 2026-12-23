"""Run it: ``python -m veyra_live <command>`` from ``live_trading/``.

``run``       today's session, from any time before the close, until after it; ends by itself.
              Without ``--orders`` it is the shadow mode: everything but the orders is real
``status``    account, positions and open orders, ours and the broker's
``kill``      cancel every order and refuse new ones; ``--flatten`` also closes every position
``release``   undo ``kill``
``report``    write a session's page again
"""

from __future__ import annotations

import argparse
import ctypes
import logging
import math
import socket
import sys
import threading
import time
from datetime import date, datetime, timedelta
from pathlib import Path

from . import guard, norms, prices, report, timing
from .broker import Alpaca, Broker, BrokerError
from .edgar import Form4Feed
from .engine import Engine, window
from .journal import Journal
from .model import InsiderBuy, Norm, now
from .settings import KILL, LIMITS, LIVE, NY
from .sim import Sim

log = logging.getLogger("veyra_live")

EVERY = 5  # seconds between rounds
POLL = 15  # seconds between two looks at EDGAR
PENDING = 3  # filings listed but not downloaded: with more than this the picture is not complete
AFTER = timedelta(minutes=20)  # the session ends for us this long after the close
PORT = 47_821  # held while the program runs, so that it cannot run twice


class Filings:
    """EDGAR in a thread of its own: a slow answer there must not hold up orders. The loop sees the
    last complete picture only."""

    def __init__(self, since: datetime) -> None:
        self._since = since
        self._events: list[InsiderBuy] = []
        self.fresh_at: datetime | None = None
        self.problem: str | None = "EDGAR has not been read yet"
        self._stop = threading.Event()
        threading.Thread(target=self._run, name="filings", daemon=True).start()

    def _run(self) -> None:
        with Form4Feed(self._since) as f:
            while not self._stop.is_set():
                try:
                    f.poll()
                    h = f.health()
                    self._events, self.problem = f.events(), h.problem()
                    if h.pending or h.unreadable:
                        log.warning("filings: %d not downloaded, %d unreadable", h.pending, h.unreadable)
                    if not self.problem and h.pending <= PENDING:
                        self.fresh_at = h.last_poll
                except Exception:  # noqa: BLE001 - goes stale by itself if it lasts
                    log.exception("filings")
                self._stop.wait(POLL)

    def poll(self) -> None: ...

    def events(self, since: datetime) -> list[InsiderBuy]:
        return [e for e in self._events if e.accepted > since]

    def close(self) -> None:
        self._stop.set()


class Market:
    """``prices`` in the broker's symbols."""

    def __init__(self, names: dict[str, Norm]) -> None:
        self.ticker = {n.symbol: n.ticker for n in names.values()}
        self._seen: dict[str, float] = {}
        self._at = -1e9

    def _call(self, f, symbols, *a) -> dict[str, tuple[float, datetime]]:
        back = {self.ticker.get(s, s): s for s in symbols}
        return {back[t]: (q.price, q.at) for t, q in f(list(back), *a).items()}

    def premarket_last(self, symbols, session):
        return self._call(prices.premarket_last, symbols, session)

    def latest(self, symbols):
        return {s: q for s, q in self._call(prices.latest, symbols).items() if math.isfinite(q[0])}

    def recent_volume(self, symbol: str, at: datetime) -> float:
        """Shares a minute over the last half hour of the session."""
        a = max(at - timedelta(minutes=30), at.replace(hour=9, minute=30, second=0, microsecond=0))
        m = max((at - a).total_seconds() / 60, 1.0)
        return sum(prices.minute_volume(self.ticker.get(symbol, symbol), a, at).values()) / m

    def price(self, symbol: str) -> float:
        """For the simulated broker, which asks for one name at a time: all it asked for at once."""
        if symbol not in self._seen or time.monotonic() - self._at > EVERY:
            self._seen |= {s: p for s, (p, _) in self.latest([*self._seen, symbol]).items()}
            self._at = time.monotonic()
        return self._seen[symbol]


def awake(on: bool) -> None:
    """Keep Windows from sleeping while the program runs."""
    if sys.platform == "win32":
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | (0x1 if on else 0))


def alert(text: str) -> None:
    log.warning("ALERT %s", text)
    print("\a", end="", flush=True)


def journal(shadow: bool) -> Journal:
    return Journal(LIVE / ("shadow" if shadow else "paper") / "journal.sqlite")


def splits(j: Journal, market: Market, today: date) -> list[tuple[date, str, float]]:
    """Stock splits of what we hold, since the oldest lot was opened."""
    held = {market.ticker.get(s, s): s for s in j.book()}
    if not held:
        return []
    first = min((x.exit_session for x in j.lots()), default=today) - timedelta(days=10)
    return [(date.fromisoformat(r["execution_date"]), held[r["ticker"]], r["split_to"] / r["split_from"])
            for r in prices.pages("/v3/reference/splits", {"execution_date.gte": f"{min(first, today)}",
                                                           "execution_date.lte": f"{today}", "limit": 1000})
            if r["ticker"] in held]  # fmt: skip


def run(shadow: bool) -> None:
    lock = socket.socket()
    try:
        lock.bind(("127.0.0.1", PORT))
    except OSError:
        raise SystemExit("it is running already") from None
    today = now().astimezone(NY).date()
    where = LIVE / ("shadow" if shadow else "paper")
    (where / "logs").mkdir(parents=True, exist_ok=True)
    logging.getLogger().addHandler(h := logging.FileHandler(where / "logs" / f"{today}.log", encoding="utf8"))
    h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
    off = timing.offset()
    log.info("clock offset %.3f s", off)
    if abs(off) > LIMITS.clock_offset:
        raise SystemExit(f"the PC's clock is off by {off:.1f} s: synchronise it first")
    real = Alpaca()
    cal = real.sessions(today - timedelta(days=45), today + timedelta(days=20))
    if today not in cal:
        raise SystemExit(f"{today} is not a session")
    if now() >= cal[today]:
        raise SystemExit("today's session is over")
    x = norms.load(today)
    days = sorted(cal)
    prev = days[days.index(today) - 1]
    market, j = Market(x), journal(shadow)
    feed = Filings(window(prev))
    inner: Broker = real
    if shadow:
        inner = Sim(market.price, cal, now, j, real.assets())
    b = guard.Guard(inner)
    e = Engine(b, j, feed, market, x, norms.names_by_cik(today), today, cal, alert, splits=splits(j, market, today))
    awake(True)
    log.info("%s session %s, %d names", "SHADOW" if shadow else "PAPER", today, len(x))
    checked = time.monotonic()
    try:
        while now() < cal[today] + AFTER:
            t0 = time.monotonic()
            e.step(now())
            if t0 - checked > 3600:
                checked = t0
                if abs(off := timing.offset()) > LIMITS.clock_offset:
                    e.halted = f"clock off by {off:.1f} s"
                    alert(e.halted)
            time.sleep(max(1.0, EVERY - (time.monotonic() - t0)))
    finally:
        awake(False)
        feed.close()
        log.info("report: %s", page(j, b, today, shadow))


def page(j: Journal, b: Broker, session: date, shadow: bool) -> Path:
    """The session's report; without the broker's side if it does not answer."""
    held = acc = None
    try:
        held, acc = {s: q.qty for s, q in b.positions().items()}, b.account()
    except BrokerError as e:
        log.error("the broker did not answer for the report: %s", e)
    return report.write(LIVE / ("shadow" if shadow else "paper") / "reports", j, session, held, acc)


def status() -> None:
    b, j = Alpaca(), journal(False)
    a = b.account()
    print(f"equity ${a.equity:,.2f} ({a.equity - a.last_equity:+,.2f} today), blocked: {a.blocked}, "
          f"kill switch: {KILL.exists()}, clock offset {timing.offset():.2f} s")  # fmt: skip
    print("broker:", {s: p.qty for s, p in b.positions().items()}, "| our book:", j.book())
    for o in b.orders(now() - timedelta(days=5)):
        if not o.over:
            print("open:", o.id, o.symbol, o.side * o.qty, o.kind, o.status)


def main() -> None:
    p = argparse.ArgumentParser(prog="veyra_live", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)  # fmt: skip
    p.add_argument("command", choices=["run", "status", "kill", "release", "report"])
    p.add_argument("--orders", action="store_true", help="send orders to the paper account")
    p.add_argument("--flatten", action="store_true")
    p.add_argument("--session", type=date.fromisoformat)
    p.add_argument("--shadow", action="store_true", help="report: of the shadow journal")
    a = p.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    if a.command == "run":
        run(shadow=not a.orders)
    elif a.command == "status":
        status()
    elif a.command == "kill":
        print(guard.kill(Alpaca(), a.flatten))
    elif a.command == "release":
        guard.release(Alpaca())
        print("released")
    else:
        j = journal(a.shadow)  # a shadow session has no broker's side any more
        s = a.session or now().astimezone(NY).date()
        print(page(j, Sim(lambda _: 0.0, {}, now, j) if a.shadow else Alpaca(), s, a.shadow))


if __name__ == "__main__":
    main()
