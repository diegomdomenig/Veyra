"""Run it: ``python -m veyra_live <command>`` from ``live_trading/``.

``watch``     the whole day, to be started before the open: builds the norms, runs ``run`` as a
              program of its own and starts it again if it ends early or hangs
``run``       today's session, from any time before the close, until after it; ends by itself.
              Without ``--orders`` it is the shadow mode: everything but the orders is real. Without
              ``--news`` only the insider trades
``status``    account, positions and open orders, ours and the broker's
``kill``      cancel every order and refuse new ones; ``--flatten`` also closes every position
``adopt``     make our book follow the broker where it holds less than we think (closed by hand, by a
              merger, by ``kill --flatten``); lists what it cannot explain
``release``   undo ``kill``; refuses while the positions and our book differ
``report``    write a session's page again
"""

from __future__ import annotations

import argparse
import ctypes
import logging
import math
import os
import shutil
import socket
import subprocess
import sys
import threading
import time
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import IO

import httpx

from . import decide_news, early, guard, norms, prices, report, timing
from .broker import Alpaca, Broker, BrokerError
from .desk import Desk
from .edgar import Form4Feed
from .engine import Engine, window
from .journal import Journal
from .model import InsiderBuy, NewsEvent, Norm, now
from .news import NewsFeed
from .settings import KILL, LIMITS, LIVE, NY, ROOT, secret
from .sim import Sim

log = logging.getLogger("veyra_live")

EVERY = 5  # seconds between rounds
POLL = 15  # seconds between two looks at EDGAR
POLL_NEWS = 5  # and at the news
PENDING = 3  # filings listed but not downloaded: with more than this the picture is not complete
AFTER = timedelta(minutes=20)  # the session ends for us this long after the close
PORT = 47_821  # held while the program runs, so that it cannot run twice
TWICE = 3  # exit code: it is running already
HUNG = 300  # seconds without a finished step of a round
NORMS_BY = 9, 5  # New York time: the session starts by then, with or without today's norms
PAUSE = 30  # seconds without prices after Massive failed, so that rounds stay short


class Clock:
    """Checks the PC's clock in a thread, since time servers can be slow to answer."""

    def __init__(self) -> None:
        self.problem, self.asked = "the clock could not be checked", threading.Event()
        threading.Thread(target=self._run, name="clock", daemon=True).start()

    def _run(self) -> None:
        while True:
            try:
                off = timing.offset()
                self.problem = f"the clock is off by {off:.1f} s" if abs(off) > LIMITS.clock_offset else ""
                log.info("clock offset %.3f s", off)
            except Exception as e:  # noqa: BLE001 - no network: the last finding stands
                log.warning("clock not checked: %s", e)
            self.asked.set()
            time.sleep(60 if self.problem else 3600)


class Filings:
    """EDGAR in a thread of its own: a slow answer there must not hold up orders. The loop sees the
    last complete picture only."""

    def __init__(self, since: datetime, sessions: list[date]) -> None:
        self._since, self._sessions = since, sessions
        self._events: list[InsiderBuy] = []
        self.fresh_at: datetime | None = None
        self.warning = ""
        self._stop = threading.Event()
        threading.Thread(target=self._run, name="filings", daemon=True).start()

    def _run(self) -> None:
        while not self._stop.is_set():
            try:
                with Form4Feed(self._since, sessions=self._sessions) as f:
                    while not self._stop.is_set():
                        self._look(f)
                        self._stop.wait(POLL)
            except Exception:  # noqa: BLE001 - goes stale by itself if it lasts
                log.exception("filings")
                self._stop.wait(POLL)

    def _look(self, f: Form4Feed) -> None:
        f.poll()
        h, ends = f.health(), f.loose_ends()
        self._events, problem = f.events(), h.problem()
        self.warning = f"filings not judged: {', '.join(ends)}" if ends else problem or ""
        if not problem and h.pending <= PENDING:
            self.fresh_at = h.last_poll

    def poll(self) -> None: ...

    def events(self, since: datetime) -> list[InsiderBuy]:
        return [e for e in self._events if e.accepted > since]

    def close(self) -> None:
        self._stop.set()


class Stories:
    """The news in a thread of its own, like the filings."""

    def __init__(self, since: datetime, back: datetime, names: dict[str, Norm], by_cik: dict, days: list[date]) -> None:
        """``back``: results are kept from here on, everything else from ``since``."""
        self._args, self._back = (since, names, by_cik, days), back
        self._events: list[NewsEvent] = []
        self._revised: set[str] = set()
        self.fresh_at: datetime | None = None
        self.warning, self.delay = "", math.nan
        self._stop = threading.Event()
        threading.Thread(target=self._run, name="news", daemon=True).start()

    def _run(self) -> None:
        while not self._stop.is_set():
            try:
                with NewsFeed(*self._args) as f:
                    while not self._stop.is_set():
                        f.poll()
                        h = f.health()
                        self._events, self._revised = f.events(self._back), f.revised()
                        self.warning, self.delay = h.problem() or "", h.delay
                        if not self.warning:  # else it goes stale, which stops the news trades
                            self.fresh_at = h.last_poll  # last: the rest is there
                        self._stop.wait(POLL_NEWS)
            except Exception:  # noqa: BLE001 - goes stale by itself if it lasts
                log.exception("news")
                self._stop.wait(POLL)

    def events(self, since: datetime | None = None) -> list[NewsEvent]:
        return [e for e in self._events if since is None or e.at > since]

    def revised(self) -> set[str]:
        return self._revised

    def close(self) -> None:
        self._stop.set()


class Early:
    """``early`` in the broker's symbols, for the desk."""

    def __init__(self, names: dict[str, Norm], etf: dict[str, Norm], session: date) -> None:
        self.names = {n.security_id: n for n in names.values() if n.member}
        self.etf, self.day = etf, session
        self.ticker = {n.symbol: n.ticker for n in names.values()}
        self.symbol = {t: s for s, t in self.ticker.items()}
        threading.Thread(target=lambda: early.listing(session), name="listing", daemon=True).start()

    def _call(self, f, symbols, *a) -> dict:
        return {self.symbol[t]: v for t, v in f([self.ticker[s] for s in symbols], *a).items()}

    def last(self, symbols):
        return {s: q.price for s, q in self._call(prices.premarket_last, symbols, self.day).items()}

    def dollars(self, keys):
        x = early.dollars([(self.ticker[s], t) for s, t in keys], self.day)
        return {(self.symbol[s], t): v for (s, t), v in x.items()}

    def opened(self, symbols):
        return self._call(early.opened, symbols, self.day)

    def openings(self):
        return {self.symbol[t]: v for t, v in early.openings_for_fade(self.names, self.etf, self.day).items()}

    def before(self, symbols, minute):
        return self._call(early.last_before, symbols, self.day, minute)

    def low(self, symbols, minute):
        return self._call(early.low_before, symbols, self.day, minute)


class Market:
    """``prices`` in the broker's symbols."""

    def __init__(self, names: dict[str, Norm]) -> None:
        self.ticker = {n.symbol: n.ticker for n in names.values()}
        self._seen: dict[str, float] = {}
        self._at, self._down = -1e9, -1e9

    def _call(self, f, symbols, *a) -> dict[str, tuple[float, datetime]]:
        back = {self.ticker.get(s, s): s for s in symbols}
        return {back[t]: (q.price, q.at) for t, q in f(list(back), *a).items()}

    def premarket_last(self, symbols, session):
        return self._call(prices.premarket_last, symbols, session)

    def latest(self, symbols):
        if (wait := self._down + PAUSE - time.monotonic()) > 0:
            raise ConnectionError(f"Massive failed a moment ago, asked again in {wait:.0f} s")
        try:
            return {s: q for s, q in self._call(prices.latest, symbols).items() if math.isfinite(q[0])}
        except Exception:
            self._down = time.monotonic()
            raise

    def recent_volume(self, symbol: str, at: datetime) -> float:
        """Shares a minute over the last half hour of the session."""
        a = max(at - timedelta(minutes=30), at.replace(hour=9, minute=31, second=0, microsecond=0))  # not the auction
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


def tell(text: str, always: bool = False) -> None:
    """To the owner's phone by ntfy.sh, if ``NTFY_TOPIC`` is in ``.env``; without it only to the log."""
    log.info("TELL %s", text)
    try:
        topic = secret("NTFY_TOPIC")
    except RuntimeError:
        return
    if len(_told) >= TELL_MOST and not always:
        return
    _told.append(text)

    def send() -> None:
        try:
            httpx.post(f"https://ntfy.sh/{topic}", content=text[:1000].encode(), timeout=10).raise_for_status()
        except httpx.HTTPError as e:
            log.warning("not told: %s", type(e).__name__)

    threading.Thread(target=send, name="tell").start()


_told: list[str] = []
TELL_MOST = 60  # messages of one run: a bad day must not become hundreds


def alert(text: str) -> None:
    log.warning("ALERT %s", text)
    tell(text)


def journal(shadow: bool) -> Journal:
    return Journal(LIVE / ("shadow" if shadow else "paper") / "journal.sqlite")


def splits(j: Journal, market: Market, today: date) -> list[tuple[date, str, float]]:
    """Stock splits of what we hold, since the oldest lot was opened."""
    held = {market.ticker.get(s, s): s for s in j.book()}
    first = min((x.exit_session for x in j.lots()), default=today) - timedelta(days=10)
    return [(date.fromisoformat(r["execution_date"]), held[r["ticker"]], r["split_to"] / r["split_from"])
            for r in prices.pages("/v3/reference/splits", {"execution_date.gte": f"{min(first, today)}",
                                                           "execution_date.lte": f"{today}", "limit": 1000})
            if r["ticker"] in held]  # fmt: skip


def insist(f, what: str):
    """The answer of the broker, without which nothing can start."""
    while True:
        try:
            return f()
        except BrokerError as e:
            log.error("%s: %s; asking again", what, e)
            time.sleep(10)


def run(shadow: bool, news: bool = False) -> None:
    """Whatever is missing at the start only stops new trades: what is held must get out all the same."""
    lock = socket.socket()
    try:
        lock.bind(("127.0.0.1", PORT))
    except OSError:
        log.error("it is running already")
        raise SystemExit(TWICE) from None
    today = now().astimezone(NY).date()
    where = LIVE / ("shadow" if shadow else "paper")
    (where / "logs").mkdir(parents=True, exist_ok=True)
    logging.getLogger().addHandler(h := logging.FileHandler(where / "logs" / f"{today}.log", encoding="utf8"))
    h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
    real = Alpaca()
    cal = insist(lambda: real.sessions(today - timedelta(days=45), today + timedelta(days=20)), "sessions")
    if today not in cal:
        return log.info("%s: not a session", today)
    days = sorted(cal)
    i = days.index(today)
    j, clock, feed = journal(shadow), Clock(), Filings(window(days[i - 1]), days)
    known = insist(real.assets, "tradable stocks") if shadow else {}

    def make() -> Engine:
        why, x, names = "", {}, {}
        try:
            x, names = norms.load(today), norms.names_by_cik(today)
        except Exception as e:  # noqa: BLE001
            log.exception("norms")
            why = f"no norms for today ({type(e).__name__})"
        m = Market(x)
        b = guard.Guard(Sim(m.price, cal, now, j, known) if shadow else real)
        b.know({n.symbol: n.ref for n in x.values()})
        desk = None
        if news and x:
            etf, back = norms.etfs(today), days[i - 1 - decide_news.REPORTED : i + 1]
            stories = Stories(window(back[-2]), window(back[0]), x, names, days)
            desk = Desk(stories, Early(x, etf, today), x, etf, back)
        e = Engine(b, j, feed, m, x, names, today, cal, alert, desk=desk, splits=lambda: splits(j, m, today))
        e.beat = (where / "heartbeat").touch
        if why:
            e.halts["norms"] = why
            e.say(f"{why}: no new trades")
        log.info("%s session %s, %d names", "SHADOW" if shadow else "PAPER", today, len(x))
        return e

    e = make()
    clock.asked.wait(10)
    awake(True)
    try:
        while True:  # after the close once all the same: the last fills are not in the journal yet
            t0, last = time.monotonic(), now() >= cal[today] + AFTER
            try:
                if "norms" in e.halts and norms.norms_path(today).exists():
                    e = make()
                if clock.problem:
                    e.halts["clock"] = clock.problem
                    e.say(clock.problem, "clock")
                else:
                    e.halts.pop("clock", None)
                if feed.warning:
                    e.say(feed.warning, "filings warning")
                if e.desk and e.desk.feed.warning:
                    e.say(e.desk.feed.warning, "news warning")
                e.step(now())
                e.beat()
            except Exception:  # noqa: BLE001 - whatever it was, the next round tries again
                log.exception("round failed")
            if last:
                break
            time.sleep(max(1.0, EVERY - (time.monotonic() - t0)))
    finally:
        awake(False)
        feed.close()
        if e.desk:
            e.desk.feed.close()
            log.info("news reached us after %.1f s (median)", e.desk.feed.delay)
        try:
            log.info("report: %s", page(j, e.b, today, shadow))
            left = [x.id for x in j.lots() if x.left and x.exit_session <= today]
            tell(f"{today}: done. " + (f"STILL HELD, should have left: {left}" if left else "Nothing left over."), always=True)
        except Exception:  # noqa: BLE001 - a page about the day must not make it look failed
            log.exception("report")
            alert("the session's report could not be written")


def frozen(out: IO[str]) -> Path:
    """A copy of this program to run the day from: others work in the folder it lives in, and a restart must
    not load a half-edited file. A copy that does not even load is not used, but the last one that does."""
    code = LIVE / "code"
    new = code / f"{now().astimezone(NY):%Y%m%d-%H%M%S}"
    shutil.copytree(Path(__file__).parent, new / "veyra_live", ignore=shutil.ignore_patterns("__pycache__"))
    for x in sorted(code.iterdir(), reverse=True):
        if not subprocess.run([sys.executable, "-c", "import veyra_live.__main__, veyra_live.norms"], cwd=x,
                              env=ENV, stdout=out, stderr=out).returncode:  # fmt: skip
            if x != new:
                alert(f"the program does not load as it is now: running the copy of {x.name}")
            return x
    raise SystemExit("the program does not load")


ENV = os.environ | {"VEYRA_ROOT": str(ROOT)}


def build(today: date, cwd: Path, out: IO[str], running: list) -> None:
    """Today's norms, beside the session if they take long: ``run`` takes them up if it has none."""
    for _ in range(3):  # last night's stay in place if this fails
        p = subprocess.Popen([sys.executable, "-m", "veyra_live.norms", "--session", f"{today}"], cwd=cwd,
                             env=ENV, stdout=out, stderr=out)  # fmt: skip
        running[:] = [p]
        try:
            if p.wait(900) in (0, norms.SHUT):
                return
            log.error("the norms were not built")
        except subprocess.TimeoutExpired:
            log.error("the norms took too long")
            p.kill()
        time.sleep(60)
    alert(f"no new norms for {today}" + ("; last night's are used" if norms.norms_path(today).exists() else ""))


def watch(shadow: bool, news: bool = False) -> None:
    """Keeps ``run`` alive. All state is in the journal, so it may be stopped at any moment."""
    at = now().astimezone(NY)
    today, where = at.date(), LIVE / ("shadow" if shadow else "paper")
    where.mkdir(parents=True, exist_ok=True)
    awake(True)
    with (where / "watch.log").open("a", encoding="utf8") as out:
        cwd = frozen(out)
        opened = at.replace(hour=NORMS_BY[0], minute=NORMS_BY[1], second=0, microsecond=0)
        building: list[subprocess.Popen] = []
        if at < opened or at.hour < 16 and not norms.norms_path(today).exists():
            t = threading.Thread(target=build, args=(today, cwd, out, building), name="norms", daemon=True)
            t.start()
            t.join(max((opened - at).total_seconds(), 0))
        me = [sys.executable, "-m", "veyra_live", "run", *([] if shadow else ["--orders"]), *(["--news"] if news else [])]
        twice = False
        while True:
            began = time.time()
            p = subprocess.Popen(me, cwd=cwd, env=ENV, stdout=out, stderr=out)
            while p.poll() is None:
                time.sleep(5)
                beat = where / "heartbeat"
                if time.time() - max(began, beat.stat().st_mtime if beat.exists() else 0) > HUNG:
                    alert("the program hangs: stopping it")
                    p.kill()
            if p.returncode == 0:
                for b in building:
                    if b.poll() is None:
                        b.kill()
                return tell(f"{today} is over for this program. The next session needs a new start.")
            if p.returncode == TWICE:  # one without a watch may be running: be there when it ends
                if not twice:
                    alert("the program runs already, or something else holds its port: trying again every minute")
                twice = True
                time.sleep(60)
                continue
            alert(f"the program ended with code {p.returncode}: starting it again")
            time.sleep(5 if time.time() - began > 60 else 30)


def page(j: Journal, b: Broker, session: date, shadow: bool) -> Path:
    """The session's report; without the broker's side if it does not answer."""
    held = acc = None
    try:
        held, acc = {s: q.qty for s, q in b.positions().items()}, b.account()
    except BrokerError as e:
        log.error("the broker did not answer for the report: %s", e)
    return report.write(LIVE / ("shadow" if shadow else "paper") / "reports", j, session, held, acc)


def differences(b: Broker, j: Journal) -> dict[str, tuple[int, int]]:
    """Our book and the broker's positions where they differ, after the latest word on our orders."""
    if way := [s.id for s in b.orders(now() - timedelta(days=7)) if j.heard(s) and not s.over]:
        log.warning("still open: %s", way)
    for r in j.open_orders():
        if r["status"] == "waiting" and not b.find(r["id"]):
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


def main() -> None:
    p = argparse.ArgumentParser(prog="veyra_live", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)  # fmt: skip
    p.add_argument("command", choices=["watch", "run", "status", "kill", "adopt", "release", "report"])
    p.add_argument("--orders", action="store_true", help="send orders to the paper account")
    p.add_argument("--news", action="store_true", help="also the news trades (EV122, EV39, EV12, LL58)")
    p.add_argument("--flatten", action="store_true")
    p.add_argument("--session", type=date.fromisoformat)
    p.add_argument("--shadow", action="store_true", help="report: of the shadow journal")
    a = p.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    if a.command == "run":
        run(not a.orders, a.news)
    elif a.command == "watch":
        watch(not a.orders, a.news)
    elif a.command == "status":
        status()
    elif a.command == "kill":
        guard.block(a.flatten)  # before the keys are read: without them this alone stops a running program
        print(guard.kill(Alpaca(), a.flatten))
    elif a.command == "release":
        b, j = Alpaca(), journal(False)
        if diff := differences(b, j):
            raise SystemExit(f"not released: positions differ (ours, the broker's): {diff}. See ``adopt``")
        guard.release(b)
        print("released")
    elif a.command == "adopt":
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
    else:
        j = journal(a.shadow)  # a shadow session has no broker's side any more
        s = a.session or now().astimezone(NY).date()
        print(page(j, Sim(lambda _: 0.0, {}, now, j) if a.shadow else Alpaca(), s, a.shadow))


if __name__ == "__main__":
    main()
