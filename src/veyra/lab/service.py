"""The supervisor of the alpha lab: keeps the workers running and the PC healthy.

``Service.run`` starts workers one after the other (the first may build shared caches, the
others then find them) and looks at them several times a second:

- a worker over the time limit of its stage is stopped and its idea marked failed;
- a worker that died is replaced, its idea marked failed with the exit code;
- under ``KEEP_FREE`` GB of free memory on the PC the largest worker is stopped and its job
  goes back to the queue; a new one starts only when there is room for it (``ROOM`` more), and
  with no room at all the queue waits.

A worker caps its own memory and ends itself when it has grown (``worker``). Evaluation slots
are not taken: see ``worker.real_engine`` for the reason. One supervisor runs at a time, held
by an OS lock like those of ``slots``, which a crash releases; jobs it left running go back to
the queue at the next start. Workers end by themselves when the supervisor is gone.
"""

from __future__ import annotations

import logging
import multiprocessing
import os
import sys
import time
from collections.abc import Callable
from pathlib import Path

from veyra import config
from veyra.lab import memory
from veyra.lab.store import Store
from veyra.research import slots

log = logging.getLogger("veyra.lab.service")

WORKERS = 3
THREADS = 4  # numba, BLAS and polars threads of a worker
KEEP_FREE = 2.0  # GB of the PC's memory that stay free, whatever waits
ROOM = 3.0  # GB a new worker needs beyond that
BIG = 4.0  # GB: a job whose worker held more when memory ran out may be the cause
PAUSE = 20.0  # seconds without a new worker after one was stopped for want of memory
POLL = 0.2
STOP_WAIT = 30.0  # seconds running jobs get to finish at a stop
LOCK_WAIT = 2.0  # a service that has just said it stopped lets go of the lock a moment later
LIMITS = {  # seconds a worker may stay in a stage
    "start": 900, "load": 30, "score": 180, "evaluate": 120, "compare": 120,
    "look-ahead, synthetic data": 300, "look-ahead, real data": 900,
}  # fmt: skip


class Busy(RuntimeError):
    """Another supervisor is running."""


def _worker(path: str, setup: str, threads: int) -> None:
    from veyra.lab import worker  # heavy: only in the new process

    worker.main(path, setup, threads)


def _exit(code: int) -> str:
    """An exit code in words. Native code that gets no memory ends the process at once."""
    hint = "; mostly a lack of memory in native code" if code in (0xC0000409, 0xC0000005) else ""
    return f"exit code {code:#x}{hint}"


class Service:
    def __init__(self, workers: int = WORKERS, path: Path | None = None, limits: dict | None = None,
                 setup: str = "veyra.lab.worker:real_engine",
                 free: Callable[[], float] = memory.free_gb):  # fmt: skip
        if config.HOLDOUT_OPEN:
            raise PermissionError("the lab never runs with the holdout open")
        self.target, self.setup, self.free = workers, setup, free
        self.limits = LIMITS | (limits or {})
        self.path = path
        self.procs: list[multiprocessing.process.BaseProcess] = []
        self.paused_until = 0.0
        self.failures = 0  # workers in a row that died before they were ready

    def run(self) -> None:
        """Supervise until told to stop (``veyra lab stop`` or Ctrl-C)."""
        lock = slots._open(slots.LOCK_DIR / "lab_service.lock")
        end = time.time() + LOCK_WAIT
        while not slots._try_lock(lock):
            if time.time() > end:
                lock.close()
                raise Busy("an alpha lab service is already running")
            time.sleep(POLL)
        self.store = Store(self.path)
        try:
            back = self.store.orphans()
            if back:
                log.info("%d jobs of the last service go back to the queue", back)
            t = time.time()
            with self.store.write():
                self.store.db.execute(
                    "INSERT OR REPLACE INTO service (id, pid, started, seen, target, state) "
                    "VALUES (1, ?, ?, ?, ?, 'running')", (os.getpid(), t, t, self.target),
                )  # fmt: skip
            self._loop()
        except KeyboardInterrupt:
            log.info("interrupted")
        finally:
            self._stop()
            lock.close()

    def _loop(self) -> None:
        said = 0.0
        while not self.store.row("SELECT stop FROM service")["stop"]:
            rows = {r["pid"]: r for r in self.store.rows("SELECT * FROM workers")}
            self._watch(rows)
            state = self._staff(rows)
            if time.time() - said > 2.0:
                said = time.time()
                self._report(state)
            time.sleep(POLL)

    def _report(self, state: str) -> None:
        with self.store.write():
            self.store.db.execute(
                "UPDATE service SET seen = ?, state = ?", (time.time(), state)
            )  # fmt: skip
            for p in self.procs:
                self.store.db.execute("UPDATE workers SET private_gb = ? WHERE pid = ?",
                                      (memory.private_gb(p.pid), p.pid))  # fmt: skip

    # ------------------------------------------------------------------- the workers

    def _watch(self, rows: dict[int, dict]) -> None:
        for p in list(self.procs):
            r = rows.get(p.pid)
            if not p.is_alive():
                self.failures += r is not None and r["stage"] == "start"
                self._remove(p)
                self._settle(p.pid, f"the worker died while testing it ({_exit(p.exitcode)})")
                continue
            limit = self.limits.get(r["stage"]) if r else None
            if limit and time.time() - r["since"] > limit:
                self._kill(p)
                why = f"over the time limit of {limit:g} s in stage '{r['stage']}'"
                self._settle(p.pid, why, only_if=r["since"])
            elif r and r["stage"] != "start":
                self.failures = 0
        if self.procs and (free := self.free()) < KEEP_FREE:
            p = max(self.procs, key=lambda p: memory.private_gb(p.pid))
            held = memory.private_gb(p.pid)
            log.warning("%.1f GB free: worker %d, which holds %.1f, is stopped", free, p.pid, held)
            self._kill(p)
            self._settle(p.pid, f"the PC ran short of memory; its worker held {held:.1f} GB",
                         only_if=-1, blame=held > BIG)  # fmt: skip
            self.paused_until = time.time() + PAUSE

    def _settle(
        self, pid: int, why: str, only_if: float | None = None, blame: bool = False
    ) -> None:
        """Close the books of a worker that is gone. Its job failed because of ``why``; but if
        it has moved on since the decision (``only_if``: the start of the stage judged; -1 for
        a stop that judges no job), the job goes back to the queue (``blame``: see there)."""
        r = self.store.row("SELECT * FROM workers WHERE pid = ?", pid)
        if r and r["job"]:
            if only_if is None or r["since"] == only_if:
                log.warning("job %s, %s: %s", r["job"], r["alpha"], why)
                self.store.lost(r["job"], r["alpha"], why, r["stage"])
            else:
                self.store.requeue(r["job"], why, blame)
        with self.store.write():
            self.store.db.execute("DELETE FROM workers WHERE pid = ?", (pid,))

    def _staff(self, rows: dict[int, dict]) -> str:
        """Start a worker when one is missing, the last one is ready and there is room."""
        if self.failures >= 3:
            raise RuntimeError("three workers in a row died while starting: see worker.log")
        missing = len(self.procs) < self.target
        starting = any(rows.get(p.pid, {"stage": "start"})["stage"] == "start" for p in self.procs)
        if missing and not starting:
            if time.time() < self.paused_until or self.free() < KEEP_FREE + ROOM:
                return "running, short of memory" if self.procs else "paused, short of memory"
            self._start()
        return "running"

    def _start(self) -> None:
        names = ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "POLARS_MAX_THREADS")
        old = {n: os.environ.get(n) for n in names}
        os.environ.update(dict.fromkeys(names, str(THREADS)))  # read when a library loads
        # compiled loops outside the data root: the look-ahead checks refuse every write into it
        os.environ.setdefault("NUMBA_CACHE_DIR", str(Path(sys.prefix) / "numba_cache"))
        try:
            p = multiprocessing.get_context("spawn").Process(
                target=_worker, args=(str(self.store.path), self.setup, THREADS), daemon=True
            )
            p.start()
        finally:
            for n, v in old.items():
                os.environ.pop(n) if v is None else os.environ.update({n: v})
        self.store.register(p.pid)
        self.procs.append(p)
        log.info("worker %d started", p.pid)

    def _kill(self, p) -> None:
        p.kill()
        p.join()
        self._remove(p)

    def _remove(self, p) -> None:
        p.join()
        self.procs.remove(p)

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
            self._kill(p)
            self._settle(p.pid, "the service was stopped", only_if=-1)
        with self.store.write():
            self.store.db.execute("UPDATE service SET state = 'stopped', seen = ?", (time.time(),))
        self.store.close()
        log.info("stopped")
