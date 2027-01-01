"""Today's session in one program: puts the parts together, then a round every few seconds until after the close.

Whatever is missing at the start only stops new trades: what is held must get out all the same."""

from __future__ import annotations

import logging
import sqlite3
import threading
import time
from collections.abc import Callable
from datetime import date, datetime, timedelta
from datetime import time as clock
from pathlib import Path

import httpx

from . import backup, guard, norms, prices, report, sessions, timing, weights
from .alerts import alert, tell
from .broker import Alpaca, Broker, BrokerError
from .engine import Engine, Found
from .hands import journal
from .journal import Journal
from .market import Market
from .model import now
from .settings import KILL, LIMITS, LIVE, NY
from .sim import Sim
from .supervise import EXTRAS, PORT, awake, folder, hold, whole

log = logging.getLogger("veyra_live")

EVERY = 5  # seconds between rounds
SETTLE = timedelta(seconds=60)  # after the start the feeds need a moment
AFTER = timedelta(minutes=20)  # the session ends for us this long after the close
READY = clock(9, 10)  # New York time: the message that all is there, or what is not
SWAP_UNTIL = clock(9, 24)  # norms that come later are for a session that has none
EXTRAS_IN = (clock(4), clock(9, 20)), (clock(9, 45), clock(15))  # when links and tables that came late are taken up,
EXTRAS_ALL = clock(9, 15)  # until then only when all are there: the feeds begin anew each time
WAITED = 3  # unanswered questions to the broker after which the owner hears of it
ASK = 6  # times the broker is asked for its calendar before ours has to do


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


class NoRules:
    """In place of the strategy when it cannot start: no trade is opened, and what is held leaves at its time."""

    weight: dict[str, float] = {}
    remarks: tuple[str, ...] = ()

    def opening(self, at: datetime) -> Found:
        return Found()

    session = closing = opening

    def leaving(self, lots, at) -> set[str]:
        return set()

    def missed(self, at) -> list:
        return []

    def check(self, at) -> str:
        return ""

    def close(self) -> None: ...


class Living(httpx.HTTPTransport):
    """Every request of the loop is a sign of life: the broker's answers may be slow one after the other."""

    def __init__(self, beat: Callable[[], None]) -> None:
        super().__init__()
        self._beat = beat

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        if threading.current_thread() is threading.main_thread():
            self._beat()
        return super().handle_request(request)


def splits(j: Journal, market: Market, today: date) -> list[tuple[date, str, float]]:
    """Stock splits of what we hold, since the oldest lot was opened."""
    held = {market.ticker.get(s, s): s for s in j.book()}
    first = min((x.exit_session for x in j.lots()), default=today) - timedelta(days=10)
    return [(date.fromisoformat(r["execution_date"]), held[r["ticker"]], r["split_to"] / r["split_from"])
            for r in prices.pages("/v3/reference/splits", {"execution_date.gte": f"{min(first, today)}",
                                                           "execution_date.lte": f"{today}", "limit": 1000})
            if r["ticker"] in held]  # fmt: skip


class Session:
    def __init__(self, shadow: bool, today: date) -> None:
        self.shadow, self.today, self.where, self.began = shadow, today, folder(shadow), now()
        self.remarks: tuple[str, ...] | list[str] = ()
        self.texts = True  # are the texts of the news looked after
        self._log()
        self.beat()
        self._journal()
        self.real = Alpaca(Living(self.beat))
        self.cal, self.doubt = self._calendar()

    def beat(self) -> None:
        """A sign of life for ``watch``. It may fail on a full disk, the round goes on."""
        try:
            (self.where / "heartbeat").touch()
        except OSError as e:
            log.warning("no sign of life: %s", type(e).__name__)

    def _log(self) -> None:
        try:
            (self.where / "logs").mkdir(parents=True, exist_ok=True)
            h = logging.FileHandler(self.where / "logs" / f"{self.today}.log", encoding="utf8")
        except OSError as e:
            return alert(f"the disk takes no log: {type(e).__name__}")
        h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
        logging.getLogger().addHandler(h)

    def _journal(self) -> None:
        self.path = self.where / "journal.sqlite"
        if why := backup.mend(self.path):
            alert(why, critical=True)
        self.save()
        self.j = journal(self.shadow)

    def save(self) -> None:
        try:
            backup.save(self.path)
        except (OSError, sqlite3.Error) as e:
            alert(f"the journal could not be copied: {type(e).__name__}: {e}")

    def _ask(self, f, what: str, tries: float = float("inf")):
        """The broker's answer, asked for again until it comes; None after ``tries``."""
        failed = 0
        while tries > 0:
            self.beat()
            try:
                return f()
            except BrokerError as e:
                tries, failed = tries - 1, failed + 1
                if failed == WAITED:
                    alert(f"the program waits for the broker's answer ({what}): {e}", critical=True)
                log.error("%s: %s; asking again", what, e)
                if tries > 0:
                    time.sleep(10)
        return None

    def _calendar(self) -> tuple[dict[date, datetime], str]:
        """The sessions with their closes; and why no new trade should be opened today, if the broker knows no session."""
        first, last = self.today - timedelta(days=45), self.today + timedelta(days=20)
        ours = sessions.known(first) and sessions.known(last)
        got = self._ask(lambda: self.real.sessions(first, last), "sessions", ASK if ours else float("inf"))
        cal, why = sessions.settle(self.today, got or {}, first, last)
        for x in why:
            alert(x, critical=True)
        believed = got and len(set(cal) - set(got)) <= sessions.MISSING
        return cal, "the broker knows no session today" if believed and self.today in cal and self.today not in got else ""

    # ------------------------------------------------------------------- the parts

    def make(self, known: dict) -> Engine:
        """The engine with the norms there are now."""
        why, x, names, before = "", {}, {}, self.remarks
        try:
            x, names = norms.load(self.today), norms.names_by_cik(self.today)
        except Exception as e:  # noqa: BLE001
            log.exception("norms")
            why = f"no norms for today ({type(e).__name__})"
        self.fresh, self.extras = bool(x) and norms.fresh(self.today), self._extras()
        m = Market(x)
        b = guard.Guard(Sim(m.price, self.cal, now, self.j, known) if self.shadow else self.real)
        by = {n.symbol: n for n in x.values() if n.symbol}
        b.know({s: n.ref for s, n in by.items()})
        days, rules, broken = sorted(self.cal), NoRules(), ""
        weight, self.remarks = weights.load(self.today)
        if x:
            try:  # imported here: a mistake in it must not keep what is held from leaving
                from . import strategy

                rules = strategy.start(x, names, self.today, days, m, weight,
                                       self.cal[self.today].time() < clock(16) and not self.shadow)
            except Exception as e:  # noqa: BLE001
                log.exception("strategy")
                broken = f"the strategy does not start ({type(e).__name__}: {e})"
        e = Engine(b, self.j, rules, m, by, self.today, self.cal, alert, splits=lambda: splits(self.j, m, self.today))
        e.beat, e.practice = self.beat, self.shadow
        for k, text in (("norms", why), ("strategy", broken), ("calendar", self.doubt)):
            if text:
                e.halts[k] = text
                alert(f"{text}: no new trades", critical=True)
        self.remarks += rules.remarks
        for text in self.remarks:  # before the message at 09:10 only written down, for it names them all
            (alert if self.j.did(self.today, "ready") and text not in before else log.warning)(text)
        log.info("%s session %s, %d names", "SHADOW" if self.shadow else "PAPER", self.today, len(x))
        return e

    def newer(self, e: Engine) -> bool:
        """There are better norms, links or tables than those in use, and it is a good moment to take them."""
        if len(e.out):  # orders on their way belong to this engine
            return False
        if "norms" in e.halts:
            return norms.built(self.today) is not None
        t = now().astimezone(NY).time()
        if not self.fresh and t < SWAP_UNTIL and norms.fresh(self.today):
            return True
        return (self._extras() > self.extras and any(a <= t < b for a, b in EXTRAS_IN)
                and (len(whole(self.today)) == len(EXTRAS) or t >= EXTRAS_ALL))  # fmt: skip

    def _extras(self) -> set[tuple[str, bool]]:
        """The links and tables of today that are there, and those that are whole."""
        there = {name for name, _, file, _ in EXTRAS if (LIVE / file.format(self.today)).exists()}
        return {(name, False) for name in there} | {(name, True) for name in whole(self.today)}

    # ------------------------------------------------------------------- the day

    def run(self) -> None:
        known = (self._ask(self.real.assets, "tradable stocks") or {}) if self.shadow else {}
        checked, hours = Clock(), sessions.Hours(self.real.sessions, self.cal[self.today])
        self._texts("start")
        e = self.make(known)
        checked.asked.wait(10)
        awake(True)
        try:
            while True:  # after the close once all the same: the last fills are not in the journal yet
                t0, last = time.monotonic(), now() >= self.cal[self.today] + AFTER
                e = self._part(e, "taking up new norms or tables", self._renew, e, known) or e
                self._part(e, "the check of clock, feeds and hours", self._check, e, checked, hours)
                self._part(e, "the round", self._step, e)
                self._part(e, "the message at 09:10", self._ready, e)
                if last:
                    break
                time.sleep(max(1.0, EVERY - (time.monotonic() - t0)))
        finally:
            awake(False)
            hours.stop()
            e.rules.close()
            self._end(e)
            self._texts("stop")

    def _texts(self, what: str) -> None:
        """Keep the text of the news from now on, see whether that is done, or end it. No trade needs it: it may fail, and is told once."""
        try:
            from . import newstext

            getattr(newstext, what)()
        except Exception as e:  # noqa: BLE001
            log.exception("news text")
            if self.texts:
                alert(f"the texts of the news may not be saved ({what}: {type(e).__name__}). Trades are not affected", critical=False)
            self.texts = False

    def _part(self, e: Engine, what: str, f, *args):
        """One part of a round. Whatever is wrong with it, the others still run, above all the one that sells; the next round tries again."""
        try:
            return f(*args)
        except Exception as x:  # noqa: BLE001
            log.exception(what)
            e.say(f"{what} failed: {type(x).__name__}: {x}", what)

    def _step(self, e: Engine) -> None:
        e.step(now())
        self.beat()

    def _renew(self, e: Engine, known: dict) -> Engine | None:
        if not self.newer(e):
            return None
        new = self.make(known)
        e.rules.close()
        e.out.close()
        return new

    def _check(self, e: Engine, checked: Clock, hours: sessions.Hours) -> None:
        if checked.problem:
            e.halts["clock"] = checked.problem
            e.say(checked.problem, "clock")
        else:
            e.halts.pop("clock", None)
        if hours.problem:
            e.say(hours.problem, "hours")
        if hours.close < e.close:
            self.cal[self.today] = e.close = hours.close
            e.early = hours.close.time() < clock(16)
            alert(f"the exchange closes at {hours.close:%H:%M} today: everything due leaves before that", critical=True)
        if why := e.rules.check(now()):
            e.say(why)
        if self.texts:
            self._texts("check")

    def _ready(self, e: Engine) -> None:
        """Once a day, from 09:10 on. If it does not come something is wrong with the PC."""
        at = now().astimezone(NY)
        if at.time() < READY or at - self.began < SETTLE or at >= e.close or self.j.did(self.today, "ready"):
            return
        self.j.do(self.today, "ready", at)
        missing = [*e.halts.values()]
        if not e.halts and e.trouble:
            missing.append(e.trouble)
        if e.odd:
            missing.append(f"positions differ in {', '.join(sorted(e.odd))}")
        if why := e.rules.check(now()):
            missing.append(why)
        if e.b.money is None:
            missing.append("the account does not answer")
        elif e.b.money.blocked:
            missing.append("the account is blocked")
        if KILL.exists():
            missing.append("the kill switch is on")
        try:
            remarks = self._remarks(e)
        except Exception as x:  # noqa: BLE001 - the message has to come
            log.exception("remarks")
            remarks = [*self.remarks, f"what changed since the last session cannot be said ({type(x).__name__})"]
        text = report.ready(self.today, self.shadow, missing, remarks)
        (alert if missing else tell)(text, critical=True)

    def _remarks(self, e: Engine) -> list[str]:
        remarks = list(self.remarks)
        if e.early:
            remarks.insert(0, f"The market closes at {e.close.astimezone(NY):%H:%M} today: "
                           + ("a practice, no order leaves this PC" if self.shadow else "nothing new is bought, what is due leaves before"))
        if "norms" not in e.halts:
            notes, days = norms.notes(self.today), sorted(self.cal)
            n = sum(x.member for x in e.norm.values())
            remarks.insert(0, report.norms_line(notes, n, self.fresh, self.today))
            remarks += report.changes(notes, norms.notes(days[days.index(self.today) - 1]))
        return remarks

    def _end(self, e: Engine) -> None:
        left, wrong = [x.id for x in self.j.lots() if x.left and x.exit_session <= self.today], []
        if left:
            wrong.append(f"STILL HELD, should have left: {left}")
        if e.odd:
            wrong.append(f"positions differ in {', '.join(sorted(e.odd))}")
        (alert if wrong else tell)(f"{self.today}: done. {'; '.join(wrong) or 'Nothing left over.'}", critical=True)
        try:
            log.info("report: %s", page(self.j, e.b, self.today, self.shadow))
        except Exception:  # noqa: BLE001 - a page about the day must not make it look failed
            log.exception("report")
            alert("the session's report could not be written")
        self.save()
        try:  # last, for it asks Massive for the closing auctions: they are there by now (``AFTER``)
            from . import compare

            tell(compare.summary(self.today, self.where, beat=self.beat))
        except Exception:  # noqa: BLE001 - the session is over and must end well all the same
            log.exception("comparison with our own system")


def run(shadow: bool) -> int:
    lock = hold(PORT)
    if lock is None:
        log.error("it is running already")
        return sessions.TWICE
    with lock:
        today = now().astimezone(NY).date()
        s = Session(shadow, today)
        if today not in s.cal:
            log.info("%s: not a session", today)
            return 0
        s.run()
    return 0


def page(j: Journal, b: Broker, session: date, shadow: bool) -> Path:
    """The session's report; without the broker's side if it does not answer."""
    held = acc = None
    try:
        held = {s: q.qty for s, q in b.positions().items()}
        acc = None if shadow else b.account()  # the practice has no account whose worth would move
    except BrokerError as e:
        log.error("the broker did not answer for the report: %s", e)
    return report.write(folder(shadow) / "reports", j, session, held, acc)


def again(session: date | None, shadow: bool) -> Path:
    """The page of an earlier session. A shadow session has no broker's side any more."""
    j = journal(shadow)
    b = Sim(lambda _: 0.0, {}, now, j) if shadow else Alpaca()
    return page(j, b, session or now().astimezone(NY).date(), shadow)
