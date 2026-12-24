"""A worker of the alpha lab: one process with the warmed evaluation engine, one job at a time.

For each job: load the idea file (``guard``), then for each of its alphas compute the score,
evaluate it on ``ex`` (2012-2021, both neutralisations), compare its P&L with everything
tested before and store the result; at last the look-ahead checks of those worth it (a t of
the P&L of ``answer.WEAK_T`` or more, or on request). The result is stored before the checks,
so an idea whose check runs out of time keeps its numbers.

One idea must not change what the next one reads:

- the panel is a read-only memory map, and ``LabCtx`` makes every array read-only as it is
  cached, so writing into an input fails inside the idea that tried;
- the keys an idea gives to ``ctx.get`` are its own (prefix ``idea:``): they never reach the
  disk cache, cannot shadow a shared array and are dropped after the job;
- what it registers and imports goes with its private module (``guard.private``);
- the tables the library's helpers keep in memory are read-only, and forgotten after a job that
  used such helpers; when a function or constant of the library is not what it was, the worker
  ends after the job.

The worker tells the supervisor its stage through the database; time limits, crashes and the
PC's memory are the supervisor's business (``service``). It ends when told to stop, when it
holds more than ``RECYCLE`` GB after a job, and when something failed that is not the idea's
fault (``innocent``): the job then goes back to the queue. Windows ends it with the supervisor.
"""

from __future__ import annotations

import contextlib
import importlib
import json
import logging
import math
import os
import signal
import sqlite3
import sys
import time

import numpy as np
import polars as pl

from veyra import config
from veyra.lab import answer, guard, memory
from veyra.lab.guard import freeze
from veyra.lab.store import Store
from veyra.research import costs, evaluate, fast_eval, leak, ops, panel, real_leak
from veyra.research.alphas.base import REGISTRY, Alpha, Ctx, get

log = logging.getLogger("veyra.lab.worker")

WINDOW = "ex"  # the only window the lab knows
WARMUP = 300  # sessions computed before the window, as in ``library``: the same disk cache
CAP = 10.0  # GB of private memory a worker can get (short-volume tables take 8); more fails
TRIM = 1.8  # GB above which the shared arrays in memory are dropped too
RECYCLE = 3.0  # GB above which the worker ends after a job and a new one takes its place
REFRESH = 900.0  # seconds between two looks at the library's stored P&L
POLL = 0.1
NO_MEMORY = (8, 14, 1450, 1455)  # Windows errors: no memory, no resources, page file too small


def innocent(e: BaseException, held: float) -> bool:
    """Whether the idea did nothing wrong when ``e`` came: the database did not answer, or an
    allocation failed although the worker, which holds ``held`` GB, may have it: the PC is
    short of memory."""
    if isinstance(e, sqlite3.OperationalError):
        return True
    if isinstance(e, OSError):
        return getattr(e, "winerror", None) in NO_MEMORY
    return isinstance(e, MemoryError) and held + _asked(e) < CAP


def _asked(e: BaseException) -> float:
    """GB of the allocation that failed; 0 when the error doesn't say (numpy's does)."""
    dtype = getattr(e, "dtype", None)
    return math.prod(e.shape) * dtype.itemsize / memory.GB if dtype is not None else 0.0


class LabCtx(Ctx):
    """The shared context, protected from the ideas that read it."""

    def get(self, key, fn, double=False):
        if sys._getframe(1).f_globals.get("__name__") == guard.MODULE:  # an idea's own: memory only
            key = f"idea:{key}"
            if key not in self._cache:
                self._cache[key] = fn() if double else self._single(fn())
                freeze(self._cache[key])
            return self._cache[key]
        new = key not in self._cache
        value = super().get(key, fn, double)
        if new:
            freeze(value)
        return value

    def group_mean(self, x, key=None):
        if key and sys._getframe(1).f_globals.get("__name__") == guard.MODULE:
            key = f"idea:{key}"
        return super().group_mean(x, key)


def real_engine(threads: int) -> fast_eval.Engine:
    """The engine on the real panel.

    It takes no evaluation slot (``slots``): those bound processes that may grow to 4.5 GB
    unwatched. The lab watches the PC's free memory itself and gives way first: below 2 GB
    free the supervisor stops workers, so a library run beside it is never starved, and a
    service that runs for days would otherwise keep half of the two slots."""
    p = panel.cached()
    ctx = LabCtx(p, start_row=max(p.index(panel.IS_START) - WARMUP, 0), persist=True)
    with contextlib.suppress(ImportError):
        from veyra.research import shared_inputs

        shared_inputs.enable(ctx)  # slow inputs are computed once for all workers
    model: dict = {}

    def part(k):
        if not model:
            model.update(costs.model(p))
        return model[k]

    cm = {k: ctx.get(f"cost_{k}", lambda k=k: part(k)) for k in ("spread", "impact")}
    return fast_eval.Engine(p, ctx, cm, WINDOW, threads)


class Worker:
    def __init__(self, store: Store, engine: fast_eval.Engine):
        self.store, self.engine = store, engine
        self.p, self.ctx = engine.p, engine.ctx
        self.pid = os.getpid()
        self.ending = ""  # why the worker ends after this job
        freeze(vars(self.p))
        warm = Alpha("lab_warm", "", "", "", lambda p, c: -ops.delay(c.lr, 1))
        engine.evaluate(warm, two_way=True)  # compiled loops, styles, factors, tickers
        self.keep = self.ctx.cached_keys()
        self.trim()
        self.known = answer.Known(evaluate.REGISTRY_DIR / "pnl" / WINDOW, store, engine.dates)
        self.looked = 0.0
        self.refresh()
        guard.read_only_memos()
        self.library = guard.Library()

    def refresh(self) -> None:
        """Take in what the library recorded since the last look."""
        if time.monotonic() - self.looked < REFRESH and self.looked:
            return
        self.known.refresh_library()
        n = 0
        if evaluate.RUNS_PATH.exists():
            runs = pl.scan_parquet(evaluate.RUNS_PATH).filter(
                (pl.col("window") == WINDOW) & pl.col("headline").fill_null(True)
            )
            n = runs.select(pl.col("config").n_unique()).collect().item()
        self.store.set_counter("library", n)
        self.store.set_counter("sessions", len(self.engine.dates))
        got = {k: answer._sharpe(x) for k, x in zip(self.known.names, self.known.pnl, strict=True)}
        self.store.set_library([(a.name, a.family, a.description, got.get(a.name))
                                for a in REGISTRY.values()])  # fmt: skip
        self.looked = time.monotonic()

    def run(self) -> None:
        self.store.stage(self.pid, "idle")
        while True:
            service = self.store.row("SELECT stop, hold FROM service") or {"stop": 0, "hold": 0}
            if service["stop"]:
                return
            job = None if service["hold"] else self.store.claim(self.pid)
            if job is None:
                time.sleep(POLL)
                continue
            self.job(job)
            self.ctx.evict(self.keep)
            self.trim()
            if changed := self.library.changed():
                self.ending = f"{', '.join(changed[:5])} changed by job {job['id']}"
            elif (held := memory.private_gb(self.pid)) > RECYCLE:
                self.ending = f"holds {held:.1f} GB"
            if self.ending:
                log.info("worker %d ends: %s", self.pid, self.ending)
                return
            self.refresh()

    def trim(self) -> None:
        """Forget the shared arrays when they have grown (or were built here, not mapped):
        they come back from the disk when an idea asks."""
        if memory.private_gb(self.pid) > TRIM:
            self.ctx._cache.clear()

    # ------------------------------------------------------------------- one job

    def job(self, job: dict) -> None:
        code = ""
        guard.reads.clear()
        try:
            if job["alpha"]:
                self._alphas(job, [get(job["alpha"])], "")
            else:
                code = self.store.row("SELECT code FROM ideas WHERE id = ?", job["idea"])["code"]
                with guard.private(code) as alphas:
                    self._alphas(job, alphas, code)
        except (Exception, SystemExit) as e:  # noqa: BLE001 - the file's fault, not the worker's
            why = guard.where(e, code)
            held = memory.private_gb(self.pid)  # (what the idea holds hangs on ``e``)
            if innocent(e, held):
                self.ending = why
                self.store.requeue(job["id"], f"the PC is short of memory: {why}",
                                   blame=held + _asked(e) > memory.BIG, wait=True)  # fmt: skip
                return
            self.store.failed(job, None, why)
            self.store.finish(job["id"], why)
            return
        self.store.finish(job["id"])

    def innocent(self, e: BaseException) -> bool:
        return innocent(e, memory.private_gb(self.pid))

    def _alphas(self, job: dict, alphas: list[Alpha], code: str) -> None:
        left = self.store.loaded(job["id"], [a.name for a in alphas])
        check = []
        for a in alphas:
            if a.name not in left:
                continue
            if i := left[a.name]:  # tested before the last worker on this job ended
                check.append((i, a, self.store.test(i)["result"]))
                continue
            try:
                i, result = self.test(job, a, code)
            except (Exception, SystemExit) as e:  # noqa: BLE001 - its variants still run
                if self.innocent(e):
                    raise
                log.info("%s failed", a.name, exc_info=True)
                self.store.failed(job, a.name, guard.where(e, code))
                continue
            if result is not None:
                check.append((i, a, result))
        for i, a, result in check:
            self.look_ahead(job, i, a, result, code)

    def test(self, job: dict, a: Alpha, code: str) -> tuple[int, dict | None]:
        """Evaluate one alpha and store it: (test, result when its look-ahead checks are to be
        done, else None). The same configuration is not computed twice: it gives the earlier
        test."""
        stamp = evaluate.current_panel()
        conf = guard.fingerprint(a, code)
        old = self.store.known(conf, stamp)
        if old and any(
            guard.stamp(x) != was
            for x, was in (self.store.test(old)["result"].get("read") or {}).items()
        ):
            log.info("%s: tested before (#%d), but its files changed since", a.name, old)
            old = None
        if old and not job["again"]:
            r = self.store.test(old)["result"]
            look = r["lookahead"]
            to_do = look["synthetic"] == answer.UNCHECKED and (job["leak"] or "stopped" not in look)
            to_do = to_do and (job["leak"] or abs(r["t"] or 0) >= answer.WEAK_T)
            self.store.tested(job["id"], a.name, old, check=to_do)
            return old, r if to_do else None
        t0 = time.monotonic()
        self.store.stage(self.pid, "score", a.name)
        raw = self.score(a)
        t1 = time.monotonic()
        self.store.stage(self.pid, "evaluate", a.name)
        eng = self.engine
        view = eng.lay_w.gather(raw[eng.rows])
        names = float((np.isfinite(view) & (view != 0)).sum(axis=1).mean())
        if names == 0:
            raise guard.Refused("the score is empty: no value other than 0 or NaN from "
                                f"{eng.dates[0]} to {eng.dates[-1]}")  # fmt: skip
        with guard.quiet():
            ev = eng.evaluate(a, raw, two_way=True)
        if not ev.pnl["gross_h0"].std():  # 0, or None without a row
            raise guard.Refused("the P&L never moves: on no day do the scores of two names differ. "
                                "An event score needs the others at 0, not NaN, or sizes that "
                                "differ and gated=True (docs/lab/README.md)")  # fmt: skip
        t2 = time.monotonic()
        self.store.stage(self.pid, "compare", a.name)
        library = bool(job["alpha"])
        g = ev.pnl["gross_h0"].to_numpy()
        near = self.known.nearest(g, a.name if library else "", conf, job["id"])
        count = {
            k: v for k, v in self.store.count().items() if k in ("ideas", "library", "sessions")
        }
        count["ideas"] += not library and not self._counted(conf)
        r = answer.result(ev, near, count, eng.factors, names)
        r["read"] = dict(guard.reads)
        r["seconds"] = {"score": round(t1 - t0, 2), "evaluate": round(t2 - t1, 2),
                        "compare": round(time.monotonic() - t2, 2)}  # fmt: skip
        thesis, data = (a.description, "") if library else guard.describe(code)
        row = {
            "job": job["id"], "idea": job["idea"], "author": job["author"], "name": a.name,
            "source": "library" if library else "lab", "family": a.family, "data": data,
            "thesis": thesis if library else f"{a.description}\n{thesis}",
            "status": "ok", "config": conf, "panel": stamp, "verdict": r["verdict"],
            "sharpe": r["sharpe"], "t": r["t"], "sharpe_best": r["sharpe_best"],
            "result": json.dumps(r),
        }  # fmt: skip
        check = bool(job["leak"]) or abs(r["t"] or 0) >= answer.WEAK_T
        best = ev.pnl[f"gross_h{r['halflife']:g}"].to_numpy()
        return self.store.add_test(row, eng.dates, g, best, check), r if check else None

    def _counted(self, conf: str) -> bool:
        return (
            self.store.row("SELECT 1 FROM tests WHERE config = ? AND status = 'ok'", conf)
            is not None
        )

    def score(self, a: Alpha) -> np.ndarray:
        with guard.fence():
            raw = np.asarray(a.fn(self.p, self.ctx))
        if raw.shape != self.p.ret.shape:
            raise guard.Refused(f"the score has shape {raw.shape}, the panel {self.p.ret.shape}")
        if raw.dtype.kind not in "fiub":
            raise guard.Refused(f"the score has type {raw.dtype}, not numbers")
        return raw if raw.dtype.kind == "f" else raw.astype(np.float32)

    def look_ahead(self, job: dict, i: int, a: Alpha, r: dict, code: str) -> None:
        """Both look-ahead checks. A look-back beyond four years is reported, but is no
        look-ahead (decision 16)."""
        look = r["lookahead"]
        self.store.stage(self.pid, "look-ahead, synthetic data", a.name)
        library = not code
        run = a if library else guard.again(a, code)
        with guard.fence():
            # an idea of the lab always decides at 15:30; the older library alphas do not
            found = self._ran(leak.check_alpha(run, same_day=None if library else True))
        long = [m for m in found if m.startswith("lookback:") and "untestable" not in m
                and "error:" not in m]  # fmt: skip
        look["synthetic"] = answer.judge_check([m for m in found if m not in long])
        look["note"] = "; ".join(long)[:300]
        self.store.stage(self.pid, "look-ahead, real data", a.name)
        try:
            with guard.fence():
                found = self._ran(real_leak.check(run, self.p, self.ctx))
            look["real"] = answer.judge_check(found)
        except Exception as e:  # noqa: BLE001 - the check failed, which is not a pass
            if self.innocent(e):
                raise
            look["real"] = "error: " + guard.where(e, code)
        look.pop("stopped", None)
        r["verdict"] = answer.verdict(r)
        self.store.update_result(i, r)
        self.store.tested(job["id"], a.name, i)

    def _ran(self, found: list[str]) -> list[str]:
        """What a check found; but a check that got no memory did not take place."""
        short = MemoryError(next((m for m in found if "error: MemoryError" in m), ""))
        if short.args[0] and self.innocent(short):
            raise short
        return found


def main(path: str, setup: str, threads: int) -> None:
    """The process: ``setup`` ("module:function") builds the engine."""
    signal.signal(signal.SIGINT, signal.SIG_IGN)  # Ctrl-C in the console: the supervisor stops us
    memory.cap(CAP)
    store = Store(path)
    logging.basicConfig(filename=store.path.parent / "worker.log", level=logging.INFO,
                        format="%(asctime)s %(process)d %(name)s %(message)s")  # fmt: skip
    if config.HOLDOUT_OPEN:
        raise PermissionError("the lab never runs with the holdout open")
    mod, fn = setup.split(":")
    try:
        Worker(store, getattr(importlib.import_module(mod), fn)(threads)).run()
    except Exception as e:
        log.exception("worker %d ended", os.getpid())
        sys.exit(memory.SHORT if innocent(e, memory.private_gb(os.getpid())) else 1)
