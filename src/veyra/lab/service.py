"""The supervisor of the alpha lab: keeps the workers running and the PC healthy.

``Service.run`` starts workers one after the other (the first may build shared caches, the
others then find them) and looks at them several times a second:

- a worker over the time limit of its stage is stopped and the alpha it was on marked failed;
- a worker that died is replaced, its alpha marked failed with the exit code;
- a new worker starts only when there is room for it (``KEEP_FREE`` + ``ROOM`` GB) beside what
  those at work may still take (``GROW``), else they take it from each other and none gets a job
  done; with no room at all the queue waits. After a worker ran out of memory there is one only for
  ``ALONE`` seconds.

A thread of its own, which never waits for the database, keeps ``KEEP_FREE`` GB of the PC's
memory free (``_guard``): it tells Windows every ``TICK`` seconds how much the workers may hold
together, so an allocation that would go over the line fails in the worker; the job goes back
to the queue and comes again later, and nobody begins another one. When others take the
memory, the largest worker is stopped; while there is too little for a job, idle workers are
ended one after the other, all but the last, so that this one gets the room it needs.

Live trading comes first: at the times of ``hours`` no worker is there at all, so their memory is
free (``_rest``). What runs when such a time begins gets ``REST_WAIT`` seconds to finish, then it
goes back to the queue and on from there later. ``always`` (``serve --always``) works through.
Supervisor and workers run below the normal priority at any time.

What goes wrong with one job, one start of a worker or a blocked database is logged, and the
service goes on. A worker caps its own memory and ends itself when it has grown (``worker``).
Evaluation slots are not taken: see ``worker.real_engine`` for the reason. One supervisor runs
at a time, held by an OS lock like those of ``slots``, which a crash releases; its workers end
with it (``memory.Pen``), and jobs it left running go back to the queue at the next start.
"""

from __future__ import annotations

import contextlib
import logging
import multiprocessing
import os
import sqlite3
import sys
import threading
import time
from collections.abc import Callable
from pathlib import Path

from veyra import config
from veyra.lab import guard, hours, memory
from veyra.lab.store import LOCK, Store
from veyra.research import slots

log = logging.getLogger("veyra.lab.service")

WORKERS = 3
THREADS = 4  # numba, BLAS and polars threads of a worker
KEEP_FREE = 2.0  # GB of the PC's memory that stay free, whatever waits
MARGIN = 0.5  # GB more that the workers may not take: others' memory may grow within a tick
SLACK = 0.5  # GB of a worker's memory that is reserved but never used (0.2 to 0.4 measured)
TICK = 0.05  # seconds between two looks at the memory
ROOM = 3.0  # GB a new worker needs beyond KEEP_FREE (2.7 when fundamentals are laid anew)
GROW = 3.0  # GB a worker comes to hold for the numbers (a check looks for its memory: ``Worker.fits``)
HOLD = 1.0  # GB below which, beyond KEEP_FREE + MARGIN, the workers begin no job
IDLE = 60.0  # seconds without room for a job after which a worker that has none is ended
PAUSE = 20.0  # seconds without a new worker after one was stopped for want of memory
ALONE = 300.0  # seconds without a second worker after one ran out of memory
NO_START = 60.0  # the same after a start that Windows refused, or three workers that died in it
POLL = 0.2
GAP = 5.0  # seconds the loop stood still (the PC slept) that do not count against a time limit
REST_WAIT = 60.0  # seconds running jobs get to finish when the lab begins to rest
STOP_WAIT = 30.0  # seconds running jobs get to finish at a stop
LOCK_WAIT = 2.0  # a service that has just said it stopped lets go of the lock a moment later
LIMITS = {  # seconds a worker may stay in a stage
    "start": 1800, "load": 30, "prepare the opening auction": 900, "score": 180, "evaluate": 120, "compare": 120,
    "look-ahead, synthetic data": 300, "look-ahead, real data": 900,
}  # fmt: skip


class Busy(RuntimeError):
    """Another supervisor is running."""


class Log(logging.Handler):
    """A log that several processes write and that stays small: an entry has at most ``ENTRY``
    characters (an error can be 5 MB long), and a file above ``SIZE`` bytes makes room for a new
    one; the last of them is kept as ``.old``. It is open only while an entry is written, or Windows
    would not let another process rename it."""

    ENTRY, SIZE = 4000, 5 << 20

    def __init__(self, path: Path):
        super().__init__()
        self.path = path
        self.setFormatter(logging.Formatter("%(asctime)s %(process)d %(name)s %(message)s"))

    def emit(self, record: logging.LogRecord) -> None:
        try:
            text = self.format(record)
            if len(text) > self.ENTRY:
                text = f"{text[: self.ENTRY // 2]}\n ... \n{text[-self.ENTRY // 2 :]}"
            with contextlib.suppress(OSError):  # not there yet, or another process is writing
                if self.path.stat().st_size > self.SIZE:
                    os.replace(self.path, self.path.with_suffix(".old"))
            with open(self.path, "a", encoding="utf-8", errors="replace") as f:
                f.write(text + "\n")
        except Exception:  # noqa: BLE001 - as every handler: a log must not stop the work
            self.handleError(record)


def silence() -> None:
    """Nothing this process or its compiled code prints is shown or kept: an idea can print a
    gigabyte, or a number that nobody may see."""
    nowhere = os.open(os.devnull, os.O_WRONLY)
    for fd in (1, 2):
        os.dup2(nowhere, fd)
    os.close(nowhere)
    sys.stdout = sys.stderr = open(os.devnull, "w", encoding="utf-8")  # noqa: SIM115 - for good


def _worker(path: str, setup: str, threads: int) -> None:
    logging.basicConfig(level=logging.INFO, handlers=[Log(Path(path).parent / "worker.log")])
    memory.give_way()
    silence()
    guard.no_keys()
    try:
        from veyra.lab import worker  # heavy: only in the new process
    except Exception:  # nobody reads what a worker prints
        log.exception("worker %d cannot load its code", os.getpid())
        sys.exit(1)
    worker.main(path, setup, threads)


CRASH = 0xC0000005  # access violation: a fault in compiled code, or memory it did not get
# exit codes for want of memory: our own, and those of native code, which ends the process
SHORT = (memory.SHORT, 0xC0000409, 0xC0000017, 0xC000012D)


class Service:
    def __init__(self, workers: int = WORKERS, path: Path | None = None, limits: dict | None = None,
                 setup: str = "veyra.lab.worker:real_engine",
                 free: Callable[[], float] = memory.free_gb, always: bool = False,
                 pause: Callable[[], tuple[float, str] | None] = hours.pause):  # fmt: skip
        if config.HOLDOUT_OPEN:
            raise PermissionError("the lab never runs with the holdout open")
        self.target, self.setup, self.free = workers, setup, free
        self.limits = LIMITS | (limits or {})
        self.path = path
        self.pause = (lambda: None) if always else pause
        self.resting = 0.0  # since when the lab rests, or 0
        self.procs: list[multiprocessing.process.BaseProcess] = []
        self.paused_until, self.paused_for = 0.0, ""
        self.alone_until = 0.0  # one worker only until then: memory ran out
        self.failures = 0  # workers in a row that died before they were ready
        self.held_back = 0.0  # since when the workers begin no job for want of memory, or 0
        self.short: dict[int, float] = {}  # stopped by ``_guard``: process, GB it held
        self.tight: dict[int, bool] = {}  # process: it could not have had BIG GB
        self.open: list[dict] = []  # workers that are gone and whose job is not settled yet

    def run(self) -> None:
        """Supervise until told to stop (``veyra lab stop`` or Ctrl-C)."""
        lock = slots._open(slots.LOCK_DIR / LOCK)
        end = time.time() + LOCK_WAIT
        while not slots._try_lock(lock):
            if time.time() > end:
                lock.close()
                raise Busy("an alpha lab service is already running")
            time.sleep(POLL)
        self.pen, self.over = memory.Pen(), threading.Event()
        guard = threading.Thread(target=self._guard, daemon=True)
        try:
            self.store = Store(self.path)
            back = self.store.orphans()
            if back:
                log.info("%d jobs of the last service go back to the queue", back)
            t = time.time()
            with self.store.write():
                self.store.db.execute(
                    "INSERT OR REPLACE INTO service (id, pid, started, seen, target, state) "
                    "VALUES (1, ?, ?, ?, ?, 'running')", (os.getpid(), t, t, self.target),
                )  # fmt: skip
            guard.start()
            try:
                self._loop()
            except KeyboardInterrupt:
                log.info("interrupted")
            finally:
                self._stop()
        finally:
            self.over.set()
            if guard.is_alive():
                guard.join()
            self.pen.close()
            lock.close()

    def _loop(self) -> None:
        said, last = 0.0, time.time()
        while True:
            try:
                now = time.time()
                if (gap := now - last - POLL) > GAP:
                    log.info("nothing ran for %.0f s: running tests get this time back", gap)
                    with self.store.write():
                        self.store.db.execute(
                            "UPDATE workers SET since = min(?, since + ?)", (now, gap)
                        )
                last = now
                if self.store.row("SELECT stop FROM service")["stop"]:
                    return
                rows = {r["pid"]: r for r in self.store.rows("SELECT * FROM workers")}
                self._watch(rows, now)
                self._settle()
                state = self._rest(now) or self._staff(rows)
                if now - said > 2.0:
                    said = now
                    self._report(state)
            except sqlite3.OperationalError as e:
                log.warning("the database does not answer (%s): trying again", e)
            time.sleep(POLL)

    def _report(self, state: str) -> None:
        short = self.free() < KEEP_FREE + MARGIN + HOLD
        self.held_back = (self.held_back or time.monotonic()) if short else 0.0
        hold = short or bool(self.resting)
        with self.store.write():
            self.store.db.execute("UPDATE service SET seen = ?, state = ?, hold = ?",
                                  (time.time(), state, hold))  # fmt: skip
            for p in self.procs:
                self.store.db.execute("UPDATE workers SET private_gb = ? WHERE pid = ?",
                                      (memory.private_gb(p.pid), p.pid))  # fmt: skip

    # ------------------------------------------------------------------- the PC's memory

    def _guard(self) -> None:
        """Keep the PC's memory free (see the top); runs in its own thread."""
        next_stop = 0.0
        while not self.over.wait(TICK):
            try:
                # first what they hold, then what is free: growth in between makes it less
                use = {p: memory.usage_gb(p.pid) for p in list(self.procs)}
                free = self.free()
                held = sum(private for private, _ in use.values())
                # promised to a worker and not used yet: still counted as free
                due = sum(max(private - used - SLACK, 0) for private, used in use.values())
                more = max(free - due - KEEP_FREE - MARGIN, 0)
                self.pen.limit(held + more)
                for p, (private, _) in use.items():
                    if private:  # a dead one holds nothing: what it was before counts
                        self.tight[p.pid] = private + more < memory.BIG
                if free >= KEEP_FREE or held == 0 or time.monotonic() < next_stop:
                    continue
                p = max(use, key=lambda p: use[p][0])
                log.warning("%.1f GB free: worker %d, which holds %.1f, is stopped",
                            free, p.pid, use[p][0])  # fmt: skip
                self.short[p.pid] = use[p][0]
                self._pause(PAUSE, "short of memory")
                p.kill()
                next_stop = time.monotonic() + 1  # its memory comes back within this time
            except Exception:  # without this thread nobody would watch the memory
                log.exception("the look at the memory failed")
                self.over.wait(1)

    def _pause(self, seconds: float, why: str) -> None:
        self.paused_until, self.paused_for = time.time() + seconds, why

    # ------------------------------------------------------------------- the workers

    def _watch(self, rows: dict[int, dict], now: float) -> None:
        """Find the workers that are gone, and end those over their time limit."""
        for p in list(self.procs):
            r = rows.get(p.pid)
            if p.is_alive():
                if r is None:
                    self.store.register(p.pid)
                    continue
                self.failures *= r["stage"] == "start"
                limit = self.limits.get(r["stage"])
                if limit and now - r["since"] > limit:
                    self._bury(p, f"over the time limit of {limit:g} s in stage '{r['stage']}'",
                               only_if=r["since"])  # fmt: skip
                continue
            code, held = p.exitcode, self.short.get(p.pid)
            if held is not None or code in SHORT:
                self.alone_until = time.time() + ALONE
            if held is not None:
                self._bury(p, f"the PC ran short of memory; its worker held {held:.1f} GB",
                           only_if=-1, blame=held > memory.BIG, wait=True)  # fmt: skip
                continue
            self.failures += r is None or r["stage"] == "start"
            why = f"the worker died while testing it (exit code {code:#x})"
            if code in (*SHORT, CRASH):  # tried again a few times, more often when memory was short
                crash = code == CRASH
                why += ", a crash in native code" if crash else ", mostly for want of memory"
                self._bury(p, why, only_if=-1, blame=crash or not self.tight.get(p.pid),
                           wait=not crash)  # fmt: skip
            else:
                self._bury(p, why)

    def _bury(self, p, why: str, only_if: float | None = None, blame: bool = False,
              wait: bool = False) -> None:  # fmt: skip
        """End a worker and note what its job is to be told (``_settle``)."""
        if p.is_alive():
            p.kill()
        p.join()
        self.procs.remove(p)
        self.short.pop(p.pid, None)
        self.tight.pop(p.pid, None)
        log.info("worker %d ended (exit code %#x)", p.pid, p.exitcode)
        self.open.append({"pid": p.pid, "why": why, "only_if": only_if, "blame": blame,
                          "wait": wait})  # fmt: skip

    def _settle(self) -> None:
        """Close the books of the workers that are gone. A worker's job failed because of
        ``why``; but if it has moved on since the decision (``only_if``: the start of the stage
        judged; -1 for an end that judges no job), the job goes back to the queue (``blame``,
        ``wait``: ``Store.requeue``). A database that does not answer is asked again later."""
        while self.open:
            x = self.open[0]
            r = self.store.row("SELECT * FROM workers WHERE pid = ?", x["pid"])
            if r and r["job"]:
                log.warning("job %s, %s: %s", r["job"], r["alpha"], x["why"])
                try:
                    if x["only_if"] in (None, r["since"]):
                        self.store.lost(r["job"], r["alpha"], x["why"], r["stage"])
                    else:
                        self.store.requeue(r["job"], x["why"], x["blame"], x["wait"])
                except sqlite3.OperationalError:
                    raise
                except Exception:  # one bad job must not end the service
                    log.exception("job %s is given up", r["job"])
                    self.store.abandon(r["job"], x["why"])
            with self.store.write():
                self.store.db.execute("DELETE FROM workers WHERE pid = ?", (x["pid"],))
            del self.open[0]

    def _rest(self, now: float) -> str:
        """While the lab rests: no worker, and the state that says until when; else ""."""
        rest = self.pause()
        if rest is None:
            self.resting = 0.0
            return ""
        until, why = rest
        state = f"paused until {hours.clock(until)}: {why}"
        if not self.resting:
            self.resting = now
            log.info(state)
            self._report(state)  # from here on nobody begins another job
        late = now - self.resting > REST_WAIT
        busy = {r["pid"] for r in self.store.rows("SELECT pid FROM workers WHERE job > 0")}
        for p in [p for p in self.procs if late or p.pid not in busy]:
            self._bury(p, "the lab rests", only_if=-1)
        return state

    def _staff(self, rows: dict[int, dict]) -> str:
        """Start a worker when one is missing, the last one is ready and there is room."""
        if self.failures >= 3:
            log.error("three workers in a row died while starting: see worker.log")
            self.failures = 0
            self._pause(NO_START, "workers die while starting: see worker.log")
        idle = [p for p in self.procs if rows.get(p.pid, {"stage": ""})["stage"] == "idle"]
        if (self.held_back and time.monotonic() - self.held_back > IDLE
                and len(self.procs) > 1 and idle):  # fmt: skip
            log.info("too little memory for a job for %.0f s: an idle worker is ended", IDLE)
            self._bury(idle[0], "the PC is short of memory", only_if=-1)
            self.held_back = time.monotonic()  # its memory may be enough for the others
        missing = len(self.procs) < (1 if time.time() < self.alone_until else self.target)
        starting = any(rows.get(p.pid, {"stage": "start"})["stage"] == "start" for p in self.procs)
        if missing and not starting:
            paused = time.time() < self.paused_until
            growth = sum(max(GROW - memory.private_gb(p.pid), 0) for p in self.procs)
            if not paused and self.free() >= KEEP_FREE + ROOM + growth:
                self._start()
            else:
                why = self.paused_for if paused else "short of memory"
                return f"{'running' if self.procs else 'paused'}, {why}"
        return "running" if self.free() >= KEEP_FREE + MARGIN + HOLD else "running, short of memory"

    def _start(self) -> None:
        names = ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "POLARS_MAX_THREADS")
        old = {n: os.environ.get(n) for n in names}
        os.environ.update(dict.fromkeys(names, str(THREADS)))  # read when a library loads
        # compiled loops outside the data root: the look-ahead checks refuse every write into it
        os.environ.setdefault("NUMBA_CACHE_DIR", str(Path(sys.prefix) / "numba_cache"))
        p = multiprocessing.get_context("spawn").Process(
            target=_worker, args=(str(self.store.path), self.setup, THREADS), daemon=True
        )
        try:
            p.start()
        except (OSError, MemoryError) as e:  # no memory for a process: it will pass
            log.warning("no worker could be started: %s", e)
            self._pause(NO_START, "no worker could be started")
            return
        finally:
            for n, v in old.items():
                os.environ.pop(n) if v is None else os.environ.update({n: v})
        try:
            self.pen.add(p.pid)
        except OSError:  # dead already, or not to be trusted without a limit
            log.exception("worker %d", p.pid)
            p.kill()
        self.procs.append(p)
        log.info("worker %d started", p.pid)

    def _stop(self) -> None:
        """Let running jobs finish, then end what is left and put its jobs back."""
        with self.store.write():
            self.store.db.execute("UPDATE service SET stop = 1")
        end = time.time() + STOP_WAIT
        while any(p.is_alive() for p in self.procs) and time.time() < end:
            self._report("stopping")
            busy = {r["pid"] for r in self.store.rows("SELECT pid FROM workers WHERE job > 0")}
            for p in self.procs:
                if p.is_alive() and p.pid not in busy:
                    p.join(0.5)
                    if p.is_alive():  # still starting: nothing to lose
                        p.kill()
            time.sleep(POLL)
        for p in list(self.procs):
            self._bury(p, "the service was stopped", only_if=-1)
        self._settle()
        with self.store.write():
            self.store.db.execute("UPDATE service SET state = 'stopped', seen = ?", (time.time(),))
        self.store.close()
        log.info("stopped")
