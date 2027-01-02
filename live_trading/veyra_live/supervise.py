"""Keeps the session alive: ``start`` (every few minutes, by Windows), ``watch`` (all day), ``prepare`` (in the evening).

Nothing here needs the engine, the feeds or the norms to load: a mistake there must still reach the owner's phone. All
state is in the journal, so ``watch`` and what it watches may be stopped and started at any moment.

Two scheduled tasks, registered on 23 December 2026 on the owner's word, "Veyra start" with its first run on 28 December. This is
how to make them again, in a PowerShell window of the user who trades (no administrator).
The times are this PC's: they take it to be on New York time. ``start`` and ``prepare`` look at New York's clock
themselves and do nothing at a wrong hour, so on another time zone only the hours below have to move::

    $py  = "C:\\Users\\diego\\Documents\\Dev\\Veyra\\.venv-live\\Scripts\\pythonw.exe"
    $dir = "C:\\Users\\diego\\Documents\\Dev\\Veyra\\live_trading"
    $set = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -AllowStartIfOnBatteries `
           -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 4)
    $day = New-ScheduledTaskTrigger -Daily -At 07:00
    $day.Repetition = (New-ScheduledTaskTrigger -Once -At 07:00 -RepetitionInterval (New-TimeSpan -Minutes 5) `
           -RepetitionDuration (New-TimeSpan -Hours 13)).Repetition
    $on  = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
    Register-ScheduledTask -TaskName "Veyra start" -Trigger $day,$on -Settings $set -Action `
           (New-ScheduledTaskAction -Execute $py -Argument "-m veyra_live start --orders" -WorkingDirectory $dir)
    Register-ScheduledTask -TaskName "Veyra prepare" -Trigger (New-ScheduledTaskTrigger -Daily -At 20:35) `
           -Settings $set -Action `
           (New-ScheduledTaskAction -Execute $py -Argument "-m veyra_live prepare" -WorkingDirectory $dir)

Without ``--orders`` it is the shadow day. ``Disable-ScheduledTask -TaskName "Veyra start"`` before the program is
stopped by hand, else it is back within five minutes; ``Enable-ScheduledTask`` afterwards. The tasks run only while the
user is logged on (a locked screen is fine); after a restart of the PC somebody has to log on.
"""

from __future__ import annotations

import ctypes
import logging
import os
import shutil
import socket
import subprocess
import sys
import threading
import time
from collections.abc import Iterator
from contextlib import contextmanager, suppress
from datetime import date, datetime, timedelta
from datetime import time as clock
from pathlib import Path
from typing import IO

from . import backup, freeze, sessions
from .alerts import alert
from .model import now
from .sessions import NOT_READY, SHUT, TWICE
from .settings import LIVE, NY

log = logging.getLogger("veyra_live")

PORT = 47_821  # held by the session's program while it runs, so that it cannot run twice
WATCH = 47_822  # held by ``watch``
LINKS, TABLES, FLOW = 47_823, 47_824, 47_825  # held by the programs of ``EXTRAS``
FROM, UNTIL = clock(4), clock(20)  # New York time in which ``start`` starts something; news of the night are read from then on
UP = 20  # seconds that ``watch`` may take to be there

BUSY = (clock(9, 24), clock(9, 32)), (clock(15, 39), clock(16))  # around the auctions, and the last orders at the market
HUNG_BUSY, HUNG = 45, 120  # seconds without a sign of life, then and otherwise
FIRST_SIGN = 75  # seconds a new program may take on top until its first one
STEP = 5  # seconds between two looks

NORMS_BY = clock(9, 5)  # the session starts by then, with or without today's norms
BUILD_UNTIL = clock(9, 20)  # a build that begins later would take the opening's time
WARN = clock(9, 10)  # the second message, when there is still time to do something
NO_BUILD_UNTIL = clock(9, 40)  # without any norms it goes on after the opening
GIVE_UP = clock(15)  # norms that come later are of no use
RETRY, RETRY_LATE = 240, 300  # seconds between two tries
TOOK = 900  # seconds after which a build is stopped

EVENING, NIGHT = clock(20, 30), clock(4)  # the time of ``prepare``
RETRY_EVENING, EVENING_FOR = 600, timedelta(hours=3)

# What is built after the norms of a session, each by a program of its own, and a file it leaves: that one is there as soon as
# something can be used, ``whole`` says that nothing failed. Without one only some trades are off, and the message at 09:10 says
# which. EDGAR's index of a day is there at about 22:10.
# Massive's file with the trades of a day comes in the night after it, so its table is made in the morning only.
EXTRAS = (("links", "veyra_live.build_links", "links/{}.parquet", clock(20, 30)),
          ("tables of the event trades", "veyra_live.build_facts", "facts/papers/{}.json", clock(22, 20)),
          ("table of private investors", "veyra_live.build_flow", "flow/share/{}.parquet", clock(5, 30)))  # fmt: skip
SAYS = {TWICE: "another program is building it", NOT_READY: "something in it is lacking"}  # what an exit code means
TOOK_EXTRA = 3600  # seconds after which such a program is stopped; one that waits for the night's files has until the opening
TOOK_TEXTS = 900  # seconds that the evening waits at its end for the catch-up of the news texts
BESIDE = "3"  # requests a second to the SEC that it may send beside a session, which sends up to five


def awake(on: bool) -> None:
    """Keep Windows from sleeping while the program runs."""
    if sys.platform == "win32":
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | (0x1 if on else 0))


def ny() -> datetime:
    return now().astimezone(NY)


def _at(day: date, t: clock) -> datetime:
    return datetime.combine(day, t, tzinfo=NY)


def folder(shadow: bool) -> Path:
    return LIVE / ("shadow" if shadow else "paper")


def hold(port: int) -> socket.socket | None:
    """The port, to be kept for as long as nobody else may do the same; None if somebody has it."""
    s = socket.socket()
    try:
        s.bind(("127.0.0.1", port))
    except OSError:
        s.close()
        return None
    return s


def alone(port: int) -> None:
    """For a program of ``EXTRAS``: a second one of the same kind ends at once. Both would fetch and write the same files."""
    if (s := hold(port)) is None:
        raise SystemExit(TWICE)
    _held.append(s)


_held: list[socket.socket] = []  # for as long as the program runs


def held(port: int) -> bool:
    if (s := hold(port)) is None:
        return True
    s.close()
    return False


@contextmanager
def _log(where: Path, name: str = "watch.log") -> Iterator[IO[str]]:
    """The log of the programs we start; none on a disk that is full. One file for each program that opens it: Windows lets two write
    over each other."""
    try:
        where.mkdir(parents=True, exist_ok=True)
        f = (where / name).open("a", encoding="utf8")
    except OSError as e:
        alert(f"the disk takes no log: {type(e).__name__}")
        f = open(os.devnull, "w")  # noqa: SIM115
    with f:
        yield f


# ---- the code of the day


def _loads(cwd: Path, out: IO[str], what: str) -> bool:
    return not subprocess.run([sys.executable, "-c", f"import {what}"], cwd=cwd,
                              env=freeze.env(None), stdout=out, stderr=out).returncode  # fmt: skip


def frozen(out: IO[str]) -> Path:
    """A copy of this program to run the day from: others work in the folder it lives in, and a restart must not load a
    half-edited file. A copy that does not load is not used, but the last one that does; if none does with its strategy, one
    that can at least sell what is held."""
    code, here = LIVE / "code", Path(__file__).resolve().parent
    new = code / f"{ny():%Y%m%d-%H%M%S}"
    try:
        shutil.copytree(here, new / "veyra_live", ignore=shutil.ignore_patterns("__pycache__"))
    except OSError as e:  # a full disk
        shutil.rmtree(new, ignore_errors=True)
        alert(f"the program could not be copied ({type(e).__name__}): running an earlier copy", critical=True)
    copies = sorted((p for p in code.glob("*") if backup.NAME.fullmatch(p.name)), reverse=True)
    for what in ("veyra_live.run, veyra_live.norms, veyra_live.strategy", "veyra_live.run"):
        for x in (*copies, here.parent):
            if _loads(x, out, what):
                if x != new and new.exists():
                    alert(f"the program does not load as it is now: running the copy of {x.name}", critical=True)
                return x
    alert("the program does not load, and no copy of it does", critical=True)
    raise SystemExit("the program does not load")


# ---- the norms


def whole(session: date) -> set[str]:
    """The names in ``EXTRAS`` whose program has ended well for the session, and after the newest list of the month: what was built
    before it lacks the new members. (2026-12-31: the event trades' tables were ready on the evening before the January list.)"""
    lists = [f.stat().st_mtime for f in (LIVE / "norms" / "universe").glob("*.parquet")]
    return {name for name, *_ in EXTRAS if (m := _mark(session, name)).exists() and m.stat().st_mtime >= max(lists, default=0)}


def _mark(session: date, name: str) -> Path:
    return LIVE / "built" / f"{session} {name}"


def norms_from(session: date) -> str:
    """Whose norms there are for the session: "morning", "evening", or "" for none. By the file's time alone, for the
    module that can read it need not load."""
    try:
        at = datetime.fromtimestamp((LIVE / "norms" / f"{session}.parquet").stat().st_mtime, NY)
    except OSError:
        return ""
    return "morning" if at >= _at(session, NIGHT) else "evening"


def _build(session: date, version: Path | None, cwd: Path, out: IO[str], running: list, most: float) -> str:
    """One try. Returns what went wrong, "" if there are norms now or the exchange is closed."""
    try:
        p = subprocess.Popen([sys.executable, "-m", "veyra_live.norms", "--session", f"{session}"], cwd=cwd,
                             env=freeze.env(version), stdout=out, stderr=out)  # fmt: skip
    except OSError as e:
        return f"it did not start: {type(e).__name__}"
    running[:] = [p]
    try:
        code = p.wait(most)
    except subprocess.TimeoutExpired:
        p.kill()
        return "it took too long"
    return "" if code in (0, SHUT) else "the data are not complete" if code == NOT_READY else f"it failed with code {code}"


class Builder:
    """Tries to build the norms of a session, and chooses the version of research to do it with."""

    def __init__(self, session: date, cwd: Path, out: IO[str], running: list) -> None:
        self.session, self.cwd, self.out, self.running = session, cwd, out, running
        self.version, why = freeze.usable(cwd)
        if why:
            alert(why)

    def one(self, most: float = TOOK) -> str:
        why = _build(self.session, self.version, self.cwd, self.out, self.running, most)
        log.info("norms of %s: %s", self.session, why or "built")
        if why.startswith("it failed") and self.version:  # the frozen version met something it cannot do
            alert(f"the norms of {self.session} cannot be built with the frozen research ({why}): trying the code others work on")
            self.version = None
        return why


def build(session: date, cwd: Path, out: IO[str], running: list) -> None:
    """The morning's norms, beside the session if they take long: ``run`` takes them up when they come. What Massive
    announced overnight, a split above all, is only in these; last evening's are there in case it does not work."""
    b, told, warned = Builder(session, cwd, out, running), False, False
    while True:
        there = norms_from(session)
        left = (_at(session, clock(9, 24)) - ny()).total_seconds()
        why = b.one(min(TOOK, max(left, 60)) if there else TOOK)
        if not why:
            return
        at = ny().time()
        if not told or (not warned and at >= WARN):
            warned, told = warned or at >= WARN, True
            until, rest = (BUILD_UNTIL, "Those of last evening are used until then") if there else (
                GIVE_UP, "There are none from last evening: no new trades until then")  # fmt: skip
            alert(f"no new norms for {session} yet ({why}): trying again until {until:%H:%M}. {rest}", critical=True)
        if at >= BUILD_UNTIL and norms_from(session) or at >= GIVE_UP:
            return
        time.sleep(RETRY if at < BUILD_UNTIL else RETRY_LATE)
        if BUILD_UNTIL <= ny().time() < NO_BUILD_UNTIL:
            if norms_from(session):
                return
            time.sleep((_at(session, NO_BUILD_UNTIL) - ny()).total_seconds())


def extras(session: date, cwd: Path, out: IO[str], running: list, evening: bool = False) -> list[str]:
    """Build what is not whole yet of ``EXTRAS``, with the research of ``freeze.extras_env``; what a program has fetched before, it keeps.
    Returns what failed."""
    failed, env = [], freeze.extras_env() | ({"VEYRA_SEC_RPS": BESIDE} if ny().date() == session else {})
    done = whole(session)
    for name, module, _, at in EXTRAS:
        if name in done or (evening and at < EVENING):
            continue
        if BUILD_UNTIL <= ny().time() < NO_BUILD_UNTIL and ny().date() == session:  # the opening needs the PC and the feeds
            time.sleep((_at(session, NO_BUILD_UNTIL) - ny()).total_seconds())
        try:
            p = subprocess.Popen([sys.executable, "-m", module, "--session", f"{session}"], cwd=cwd,
                                 env=env, stdout=out, stderr=out)  # fmt: skip
        except OSError as e:
            failed.append(f"{name}: {type(e).__name__}")
            continue
        running[:] = [p]
        try:
            left = (_at(session, BUILD_UNTIL) - ny()).total_seconds()
            code = p.wait(left if left > 0 and not evening else TOOK_EXTRA)
        except subprocess.TimeoutExpired:
            p.kill()
            code = "it took too long"
        if not code:
            _mark(session, name).parent.mkdir(parents=True, exist_ok=True)
            _mark(session, name).touch()
        log.info("%s of %s: %s", name, session, code or "built")
        if code and not (evening and code == NOT_READY):  # at a month's end the new members are not known in the evening
            failed.append(f"{name}: {SAYS.get(code, code)}")
    return failed


def morning(session: date, cwd: Path, out: IO[str], running: list) -> None:
    """The norms, then the rest. It is a thread: nobody else would hear of what ends it."""
    try:
        _morning(session, cwd, out, running)
    except Exception as e:  # noqa: BLE001
        log.exception("builds")
        alert(f"the builds of {session} stop: {type(e).__name__}: {e}", critical=True)


def _morning(session: date, cwd: Path, out: IO[str], running: list) -> None:
    if norms_from(session) != "morning":
        build(session, cwd, out, running)
    if not norms_from(session):
        return
    failed = extras(session, cwd, out, running)
    if failed:
        rest = f" Trying again until {BUILD_UNTIL:%H:%M}" if ny() < _at(session, BUILD_UNTIL) else ""
        alert(f"not built for {session}: {', '.join(failed)}.{rest}")
    while failed and ny() + timedelta(seconds=2 * RETRY) < _at(session, BUILD_UNTIL):
        time.sleep(RETRY)
        failed = extras(session, cwd, out, running)


def _texts(cwd: Path) -> subprocess.Popen | None:
    """What was written in the news since the session, beside the builds. None of them needs it or waits for it."""
    try:
        with _log(LIVE / "news", "text.log") as out:
            return subprocess.Popen([sys.executable, "-m", "veyra_live.newstext"], cwd=cwd, env=freeze.env(None), stdout=out, stderr=out)
    except Exception as e:  # noqa: BLE001 - the norms must be built all the same
        log.exception("news texts")
        alert(f"the catch-up of the news texts did not start: {type(e).__name__}", critical=False)
        return None


def _texts_done(p: subprocess.Popen | None) -> None:
    if p is None:
        return
    try:
        try:
            code = p.wait(TOOK_TEXTS)
        except subprocess.TimeoutExpired:
            p.kill()
            code = "it took too long"
        log.info("news texts: %s", code or "caught up")
    except Exception as e:  # noqa: BLE001 - what the evening has built counts
        log.exception("news texts")
        code = type(e).__name__
    if code:
        alert(f"the news texts of this evening are not saved ({code}): the next session and the next evening try again", critical=False)


def _borrow(day: date) -> None:
    """The broker's list of what can be shorted, for later backtests. Nothing waits for it or needs it."""
    try:
        from . import borrow_list

        borrow_list.keep(day)
    except Exception as e:  # noqa: BLE001 - the norms must be built all the same
        log.exception("the broker's list")
        alert(f"the broker's list of what can be shorted is not saved today: {type(e).__name__}", critical=False)


def prepare() -> int:
    """The norms of the next session and what is built from them, on the evening before, and the texts of the news that no session
    saw. Returns the exit code."""
    began = ny()
    if not (began.time() >= EVENING or began.time() < NIGHT):
        log.info("the norms of the next session are built from %s New York time on", f"{EVENING:%H:%M}")
        return 0
    today = began.date()
    session = today if began.time() < NIGHT and sessions.close(today) else sessions.following(today)
    awake(True)
    texts = None
    try:
        texts = _texts(Path(__file__).resolve().parents[1])
        _borrow(today)
        with _log(LIVE / "norms") as out:
            b, told = Builder(session, Path(__file__).resolve().parents[1], out, []), False
            while why := b.one():
                if not told:
                    alert(f"the norms of {session} were not built this evening ({why}): trying again")
                told = True
                if ny() - began > EVENING_FOR or NIGHT <= ny().time() < EVENING:
                    alert(f"no norms for {session} this evening ({why}). The morning's build has to work", critical=True)
                    return 1
                time.sleep(RETRY_EVENING)
            late = max(at for *_, at in EXTRAS)
            if EVENING <= ny().time() < late:
                time.sleep((_at(ny().date(), late) - ny()).total_seconds())
            if failed := extras(session, b.cwd, out, [], evening=True):
                alert(f"not built for {session} this evening: {', '.join(failed)}. The morning tries again")
    finally:
        _texts_done(texts)
        awake(False)
    return 0


# ---- the session


def patience(at: clock) -> float:
    """Seconds without a sign of life after which the program counts as hanging."""
    return HUNG_BUSY if any(a <= at < b for a, b in BUSY) else HUNG


def _follow(p: subprocess.Popen, beat: Path) -> int:
    """Wait until the program ends, and end it if it hangs."""
    began = last = time.time()
    while p.poll() is None:
        time.sleep(STEP)
        t = time.time()
        if t - last > 6 * STEP:  # the PC slept: the program could not give a sign either
            began = t
        last = t
        try:
            sign = beat.stat().st_mtime
        except OSError:
            sign = 0.0
        if t - max(began + FIRST_SIGN, sign) > patience(ny().time()):
            alert("the program hangs: stopping it", critical=True)
            p.kill()
            p.wait(30)
    return p.returncode


def watch(shadow: bool) -> int:
    """Keeps the session's program alive until the day is over."""
    lock = hold(WATCH)
    if lock is None:
        log.error("it is watched already")
        return TWICE
    at, where = ny(), folder(shadow)
    today = at.date()
    awake(True)
    if why := backup.room():
        alert(why, critical=True)
    backup.tidy()
    with lock, _log(where) as out:
        beat = where / "heartbeat"
        with suppress(OSError):
            beat.touch()  # so that ``start`` waits for the session's own
        cwd = frozen(out)
        building: list[subprocess.Popen] = []
        if at.time() < (BUILD_UNTIL if norms_from(today) == "evening" else GIVE_UP) and sessions.close(today):
            t = threading.Thread(target=morning, args=(today, cwd, out, building), name="norms", daemon=True)
            t.start()
            t.join(max((_at(today, NORMS_BY) - at).total_seconds(), 0))
        me = [sys.executable, "-m", "veyra_live", "run", *([] if shadow else ["--orders"])]
        ended, fails, told = 0.0, 0, False
        while True:
            began = time.time()
            try:
                code = _follow(subprocess.Popen(me, cwd=cwd, env=freeze.env(None), stdout=out, stderr=out), beat)
            except OSError as e:  # Windows has no memory for it, for example
                code = type(e).__name__
            t = time.time()
            if code == 0:
                for b in building:
                    if b.poll() is None:
                        b.kill()
                _over(where, today)
                log.info("%s is over", today)  # the session itself has told the owner
                return 0
            if code == TWICE:  # one without a watch may be running: be there when it ends
                if ended and began - ended < 30:  # or the one before has not let go of the port yet
                    time.sleep(2)
                    continue
                if not told:
                    alert("the program runs already, or something else holds its port: trying again every minute", critical=True)
                told = True
                time.sleep(60)
                continue
            if ny().date() != today or ny().time() >= UNTIL:  # another day needs a watch of its own
                alert(f"{today} ends without an end: the program failed to the last (code {code})", critical=True)
                return 1
            fails = 1 if t - began > 300 else fails + 1
            alert(f"the program ended with code {code}: starting it again", critical=True)
            time.sleep(min(5 * 2 ** (fails - 1), 60))
            ended = time.time()


def _over(where: Path, today: date) -> None:
    """Written down, for ``start`` must not begin a finished day again."""
    try:
        (where / "over").write_text(f"{today}", encoding="utf8")
    except OSError as e:
        log.warning("not written that the day is over: %s", type(e).__name__)


def is_over(where: Path, today: date) -> bool:
    try:
        return (where / "over").read_text(encoding="utf8").strip() == f"{today}"
    except OSError:
        return False


def start(shadow: bool) -> int:
    """Start ``watch``, on its own and without a window, if it should be running and is not. To be called as often as one
    likes. Returns the exit code."""
    at, where = ny(), folder(shadow)
    today = at.date()
    if sessions.known(today) and not sessions.close(today):
        return _said("the exchange is closed today")
    if not FROM <= at.time() < UNTIL:
        return _said(f"nothing starts between {UNTIL:%H:%M} and {FROM:%H:%M} New York time")
    if is_over(where, today):
        return _said("today's session is over")
    if held(WATCH):
        _alive(where, at)
        return _said("it is running already")
    cmd = [sys.executable, "-m", "veyra_live", "watch", *([] if shadow else ["--orders"])]
    with _log(where, "start.log") as out:
        p = _detached(cmd, Path(__file__).resolve().parents[1], out)
        for _ in range(UP * 2):
            time.sleep(0.5)
            if held(WATCH):
                return _said("started")
            if p.poll() is not None:
                break
    alert("the program did not start", critical=True)
    return 1


def _said(what: str) -> int:
    """For somebody who calls ``start`` by hand. The scheduler's windowless Python has nowhere to print."""
    if sys.stdout:
        print(what, flush=True)
    return 0


def _alive(where: Path, at: datetime) -> None:
    """``watch`` is there. Is it doing its work?"""
    end = sessions.close(at.date())
    if not end or not _at(at.date(), WARN) <= at < end:
        return
    try:
        quiet = time.time() - (where / "heartbeat").stat().st_mtime
    except OSError:
        quiet = float("inf")
    if quiet > 5 * HUNG:
        alert("the program hangs, and its watch does nothing about it", critical=True)


def _detached(cmd: list[str], cwd: Path, out: IO[str]) -> subprocess.Popen:
    """A program that outlives the one that started it, its window and, where Windows lets it, its job."""
    if sys.platform != "win32":
        return subprocess.Popen(cmd, cwd=cwd, env=freeze.env(None), stdin=subprocess.DEVNULL, stdout=out, stderr=out, start_new_session=True)
    flags = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP
    for more in (subprocess.CREATE_BREAKAWAY_FROM_JOB, 0):
        try:
            return subprocess.Popen(cmd, cwd=cwd, env=freeze.env(None), stdin=subprocess.DEVNULL, stdout=out, stderr=out, creationflags=flags | more)
        except OSError as e:  # the job does not let anybody go
            error = e
    raise error

