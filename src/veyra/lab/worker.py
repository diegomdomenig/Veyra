"""A worker of the alpha lab: one process with the warmed evaluation engines, one job at a time.

There is one engine for each auction: ``close`` is made at the start, ``open`` when the first
idea asks for it. Both read the same panel and share one context (``Ctx.view``).

For each job: load the idea file (``guard``), then for each of its alphas compute the score,
evaluate it on ``is`` (2012-2023, both neutralisations), compare its P&L with everything
tested before and store the result. Those worth it (a Sharpe ratio above the luck bar, or on request)
then wait for their look-ahead checks, which take minutes where the numbers take seconds: one alpha
at a time, by one worker at a time, when no job wants numbers (``Store.claim``) and the memory is there
that such a check took before (``Worker.fits``). Until then the verdict says "pending".

One idea must not change what the next one reads:

- the panel is a read-only memory map with lists that refuse changes (``guard.Fixed``), and
  ``LabCtx`` makes every array read-only as it is cached, so writing into an input fails
  inside the idea that tried;
- the keys an idea gives to ``ctx.get`` are its own (prefix ``idea:``): they never reach the
  disk cache, cannot shadow a shared array and are dropped after the job;
- what it registers and imports goes with its private module (``guard.private``);
- the tables the library's helpers keep in memory are read-only, and forgotten after a job that
  used such helpers; when a function or constant of the library is not what it was, the worker
  ends after the job.

The worker tells the supervisor its stage through the database; time limits, crashes and the
PC's memory are the supervisor's business (``service``). It ends when told to stop, when it
holds more than ``RECYCLE`` GB after a job, when the tables behind the arrays it holds were
built again (``Worker.stale``), and when something failed that is not the idea's fault
(``innocent``): the job then goes back to the queue. Windows ends it with the supervisor.
"""

from __future__ import annotations

import contextlib
import difflib
import hashlib
import importlib
import json
import logging
import os
import re
import signal
import sqlite3
import sys
import time
from pathlib import Path

import numpy as np
import polars as pl

import veyra
from veyra import config
from veyra.lab import answer, guard, memory, service, trading
from veyra.lab.guard import freeze
from veyra.lab.store import Store
from veyra.research import (
    closing,
    evaluate,
    factors,
    fast_eval,
    figures,
    fund,
    fund_ontime,
    leak,
    ops,
    panel,
    real_leak,
    snapshot,
    sources,
    views,
)
from veyra.research.alphas.base import KINDS, REGISTRY, Alpha, Ctx

log = logging.getLogger("veyra.lab.worker")

WINDOW = "is"  # the only window the lab knows
WARMUP = 300  # sessions computed before the window, as in ``library``: the same disk cache
CAP = 10.0  # GB of private memory a worker can get (short-volume tables take 8); more fails
TRIM = 1.8  # GB above which the shared arrays in memory are dropped too
CHECK = 3.0  # GB a look-ahead check is taken to need when none like it was done before
MOST = 5.0  # GB with which a check is tried, whatever it needed before
BESIDE = 1.0  # GB left to another worker for its numbers while a check runs
RECYCLE = 3.0  # GB above which the worker ends after a job and a new one takes its place
REFRESH = 900.0  # seconds between two looks at the library's stored P&L
POLL = 0.1
LOOK = 10.0  # seconds between two looks at the tables behind the arrays the worker holds
# How an allocation that failed shows in a message: Python and numpy, Windows (no memory, no
# resources, page file too small; polars calls it "os error"), native code
NO_MEMORY = re.compile(
    r"MemoryError|Unable to allocate|memory allocation of|out of memory"
    r"|(WinError|os error) (8|14|1450|1455)\b", re.I,
)  # fmt: skip
UNITS = {"bytes": 0, "KiB": 1, "MiB": 2, "GiB": 3, "TiB": 4, "PiB": 5, "EiB": 6}


class Rebuilt(Exception):
    """Tables changed under the look-ahead check of ``test``."""

    def __init__(self, test: int, why: str):
        super().__init__(why)
        self.test = test


def innocent(e: BaseException, held: float) -> bool:
    """Whether the idea did nothing wrong when ``e`` came: the database did not answer, or an
    allocation failed although the worker, which holds ``held`` GB, may have it: the PC is
    short of memory."""
    if isinstance(e, sqlite3.OperationalError):
        return True
    return no_memory(e) and held + _asked(e) < CAP


def no_memory(e: BaseException | None) -> bool:
    """Whether an allocation failed, here or in what this error came from."""
    seen = set()
    while e is not None and id(e) not in seen:
        if isinstance(e, MemoryError) or NO_MEMORY.search(guard.said(e)):
            return True
        seen.add(id(e))
        e = e.__cause__ or e.__context__
    return False


def _asked(e: BaseException) -> float:
    """GB of the allocation that failed; 0 when the error doesn't say (numpy's does)."""
    m = re.search(rf"allocate ([\d.]+) ({'|'.join(UNITS)})", guard.said(e))
    return float(m[1]) * 1024 ** (UNITS[m[2]] - 3) if m else 0.0


def named(alpha: str) -> Alpha:
    """An alpha of the library, for a job that asks for it by name."""
    if alpha not in REGISTRY:
        near = difflib.get_close_matches(alpha, REGISTRY, 3)
        hint = f"; close to it: {', '.join(near)}" if near else ""
        raise guard.Refused(f"the library has no alpha {alpha!r}{hint} (veyra lab search finds "
                            "names)")  # fmt: skip
    return REGISTRY[alpha]


def library_tests(path: Path) -> int:
    """How many ideas of the library count for the luck bar: the distinct (alpha, neutralisation)
    among the headline rows of the registry in the lab's window. The same alpha evaluated
    again, on repaired tables or after an edit of a helper, is no new idea."""
    if not path.exists():
        return 0
    runs = pl.scan_parquet(path).filter(
        (pl.col("window") == WINDOW) & pl.col("headline").fill_null(True)
    )
    return runs.select(pl.struct("alpha", "neutral").n_unique()).collect().item()


def tables() -> tuple[list[str], list[str], list[str]]:
    """The files behind the arrays that come ready made, so that no read of an idea shows them:
    those of every answer (fundamentals, which the factor models take as well, and the snapshots of the
    two decisions; positions are neutral to size), those of what the library's helpers keep on the disk, and those of every
    idea at the open (the auction's prices)."""
    from veyra.intraday import preclose, premarket, trades
    from veyra.sec import filings, fundamentals

    built = panel.research_dir()  # (the panel's own file: ``evaluate.current_panel``)
    own = [f for f in fund._sources() if not f.is_relative_to(built)] + snapshot.features_paths()
    own += premarket.files() + preclose.files()
    own += [fundamentals.FACTS_PATH, filings.FILINGS_PATH, filings.FILING_CIKS_PATH]  # ``fund_ontime``
    own += [config.DATA_DIR / figures.EXT]
    helpers = [config.DATA_DIR / q for q in sources.research_inputs()]
    return tuple([str(f) for f in x] for x in (own, helpers, [trades.OUT_DIR / "parts*/*/*.parquet"]))


class LabCtx(Ctx):
    """The shared context, protected from the ideas that read it."""

    on_time = True  # closing alphas decide at 15:45, with all that was public by then

    # state of ``tables`` when the worker started, by file or pattern; none on made-up data
    stamps: tuple[dict[str, str], ...] = ({}, {}, {})

    def get(self, key, fn, double=False):
        if sys._getframe(1).f_globals.get("__name__") == guard.MODULE:  # an idea's own: memory only
            key = f"idea:{self.own_key(key)}"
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
            key = f"idea:{self.own_key(key)}"
        return super().group_mean(x, key)


def real_context() -> LabCtx:
    """The shared context on the real panel."""
    p = panel.cached()
    ctx = LabCtx(p, start_row=max(p.index(panel.IS_START) - WARMUP, 0), persist=True)
    with contextlib.suppress(ImportError):
        from veyra.research import shared_inputs

        shared_inputs.enable(ctx)  # slow inputs are computed once for all workers
    return ctx


def real_engine(threads: int) -> fast_eval.Engine:
    """The engine of the closing auction on the real panel.

    It takes no evaluation slot (``slots``): those bound processes that may grow to 4.5 GB
    unwatched. The lab watches the PC's free memory itself and gives way first: below 3 GB
    free the supervisor stops workers, so a library run beside it is never starved, and a
    service that runs for days would otherwise keep half of the two slots."""
    stamps = tuple({f: guard.stamp(f) for f in files} for files in tables())
    ctx = real_context()
    ctx.stamps = stamps
    from veyra.research import opening

    fund_ontime.build(ctx.p)  # (a few minutes after a change of the filings, else nothing)
    for hour in (closing, opening):  # the prices at 15:45 and 09:25, so that no idea has to write
        hour.snapshot_arrays(ctx.p)
    factors.build(ctx)  # (1.5 minutes after a change of the tables or the code, else nothing)
    return trading.prepare(fast_eval.Engine(ctx.p, ctx, None, WINDOW, threads), "close")


def open_engine(close: fast_eval.Engine, threads: int | None = None) -> fast_eval.Engine:
    """The engine of the opening auction beside that of the closing auction. They hold one copy of
    what both need; a worker uses one at a time."""
    from veyra.research import opening

    eng = opening.engine(close.p, close.ctx, None, close.window, threads, close=close)
    return trading.prepare(eng, "open")


class Worker:
    def __init__(self, store: Store, engine: fast_eval.Engine, threads: int | None = None):
        self.store, self.threads = store, threads
        self.engines = {"close": engine}
        self.p, self.ctx, self.dates = engine.p, engine.ctx, engine.dates
        self.pid = os.getpid()
        self.ending = ""  # why the worker ends after this job
        freeze(vars(self.p))
        self.lists = {k: tuple(v) for k, v in vars(self.p).items() if type(v) is list}
        for k, v in self.lists.items():  # ``ids`` and ``cik``
            setattr(self.p, k, guard.Fixed(v))
        keep = store.path.parent / "cache"
        guard.keep = str(keep)
        # scores of the tests whose look-ahead check is to come; with other code they might differ
        code = sorted(f"{f} {guard.stamp(f)}" for f in Path(veyra.__file__).parent.rglob("*.py"))
        code = hashlib.blake2b("".join([evaluate.current_panel(), *code]).encode(), digest_size=4)
        self.scores = keep / f"scores_{code.hexdigest()}"
        guard.sweep()
        # one worker makes what all of them need; what the fence lets through is part of it
        real_leak.SHARED = keep / f"worlds_{sources.own_code(('veyra.lab.guard',))}"
        views.recording = False
        self.keep: set[str] = set()
        self.warm("close")
        self.known = {at: answer.Known(evaluate.REGISTRY_DIR / "pnl" / WINDOW, store, self.dates, at)
                      for at in KINDS}  # fmt: skip
        self.looked = 0.0
        self.refresh()
        self.data, self.looked_at_data = None, 0.0
        guard.read_only_memos()
        self.library = guard.Library()

    def warm(self, at: str) -> None:
        """Compiled loops, styles, factors, tickers: what the first evaluation would wait for."""
        a = Alpha("lab_warm", "", "", "", lambda p, c: -ops.delay(c.lr, 1), at=at)
        self.engines[at].evaluate(a, two_way=True)
        self.keep |= {k for k in self.ctx.cached_keys() if not k.startswith("idea:")}
        self.trim()

    def engine(self, a: Alpha) -> fast_eval.Engine:
        """The engine of an alpha's auction; that of the opening auction is made the first time."""
        if a.at not in self.engines:
            self.store.stage(self.pid, "prepare the opening auction", a.name)
            self.engines[a.at] = open_engine(self.engines["close"], self.threads)
            self.warm(a.at)
        return self.engines[a.at]

    def unchanged(self) -> None:
        """Refuse an idea that changed the panel's lists: ``list.sort(p.ids)`` gets past ``Fixed``.
        They are put right again."""
        for k, was in self.lists.items():
            if tuple(getattr(self.p, k)) != was:
                setattr(self.p, k, guard.Fixed(was))
                raise guard.Refused(f"p.{k} is read-only: change a copy of it, list(p.{k})")

    def refresh(self) -> None:
        """Take in what the library recorded since the last look."""
        if time.monotonic() - self.looked < REFRESH and self.looked:
            return
        for known in self.known.values():
            known.refresh_library()
        self.store.set_counter("library", library_tests(evaluate.RUNS_PATH))
        self.store.set_counter("sessions", len(self.dates))
        got = {k: answer._sharpe(x) for known in self.known.values()
               for k, x in zip(known.names, known.pnl, strict=True)}  # fmt: skip
        self.store.set_library([(a.name, a.family, a.description, a.at, got.get(a.name))
                                for a in REGISTRY.values()])  # fmt: skip
        self.looked = time.monotonic()

    def run(self) -> None:
        self.store.stage(self.pid, "idle")
        while True:
            told = self.store.row("SELECT stop, hold FROM service") or {"stop": 0, "hold": 0}
            if told["stop"]:
                return
            if self.stale():
                log.info("worker %d ends: the data were built again", self.pid)
                return
            job = None if told["hold"] else self.store.claim(self.pid, self.fits)
            if job is None:
                time.sleep(POLL)
                continue
            self.job(job)
            with contextlib.suppress(guard.Refused):  # after an error, or in a check
                self.unchanged()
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

    def fits(self, test: int) -> bool:
        """Whether the memory is there that the look-ahead check of ``test`` is likely to take. To
        try without it costs minutes: it fails at the end, and the worker starts anew."""
        need = min(self.store.needs(test) or CHECK, MOST)
        alone = self.store.row("SELECT COUNT(*) n FROM workers")["n"] < 2
        room = memory.free_gb() - service.KEEP_FREE - service.MARGIN - (0 if alone else BESIDE)
        return memory.private_gb(self.pid) + room >= need

    def stale(self) -> bool:
        """Whether the panel, or a table behind the arrays held in memory, was built again since
        the worker started, and is finished: nothing changed between the last two looks."""
        stamps = self.ctx.stamps[0] | self.ctx.stamps[1] | self.ctx.stamps[2]
        if not stamps or time.monotonic() - self.looked_at_data < LOOK:
            return False
        self.looked_at_data = time.monotonic()
        before = self.data
        self.data = panel.cache_path().stem, {f: guard.stamp(f) for f in stamps}
        return self.data == before != (evaluate.current_panel(), stamps)

    def trim(self) -> None:
        """Forget the shared arrays when they have grown (or were built here, not mapped):
        they come back from the disk when an idea asks."""
        if memory.private_gb(self.pid) > TRIM:
            self.ctx._cache.clear()

    # ------------------------------------------------------------------- one job

    def job(self, job: dict) -> None:
        """The numbers of a job's alphas, or the check of one of them."""
        code, check = "", job["check"]
        do = self._check if check else self._alphas
        guard.reads.clear()
        try:
            if job["alpha"]:
                do(job, [named(job["alpha"])], "")
            else:
                code = self.store.row("SELECT code FROM ideas WHERE id = ?", job["idea"])["code"]
                with guard.private(code) as alphas:
                    do(job, alphas, code)
        except BaseException as e:  # noqa: BLE001 - the file's fault (Ctrl-C does not get here)
            why = guard.where(e, code)
            if isinstance(e, Rebuilt):  # (and what this worker holds in memory is as old)
                self.ending = why
                self.store.requeue(job["id"], why, wait=True, forget=e.test)
                return
            held = memory.private_gb(self.pid)  # (what the idea holds hangs on ``e``)
            if innocent(e, held):
                self.ending = why
                self.store.requeue(job["id"], f"the PC is short of memory: {why}",
                                   blame=held + _asked(e) > memory.BIG, wait=True)  # fmt: skip
                return
            self.store.lost(job["id"], check and check[0], why, "look-ahead" if check else "load")
            return
        self.store.finish(job["id"])

    def innocent(self, e: BaseException) -> bool:
        return innocent(e, memory.private_gb(self.pid))

    def _alphas(self, job: dict, alphas: list[Alpha], code: str) -> None:
        left = self.store.loaded(job["id"], {a.name: a.at for a in alphas})
        for a in alphas:
            if a.name not in left or left[a.name]:  # tested before the last worker on this job ended
                continue
            try:
                self.test(job, a, code)
            except BaseException as e:  # noqa: BLE001 - its variants still run
                if self.innocent(e):
                    raise
                log.info("%s failed", a.name, exc_info=True)
                self.store.failed(job, a.name, guard.where(e, code))

    def _check(self, job: dict, alphas: list[Alpha], code: str) -> None:
        name, i = job["check"]
        r = self.store.test(i)["result"]
        if not r["lookahead"].get("pending"):  # another job with this idea was first
            self.store.tested(job["id"], name, i)
            return
        t0 = time.monotonic()
        self.ctx.evict(self.keep)
        self.ctx._cache.clear()  # the worlds have their own
        try:
            with memory.Peak() as peak:
                self.look_ahead(job, i, next(a for a in alphas if a.name == name), r, code)
        except BaseException as e:
            if self.innocent(e) and no_memory(e):
                self.store.too_little(i, round(peak.gb + _asked(e) + 0.5, 1))
            raise
        with contextlib.suppress(OSError):  # (still mapped: ``guard.sweep`` takes it later)
            (self.scores / f"{i}.npy").unlink(missing_ok=True)
        r["check"] = {"gb": round(peak.gb, 1), "seconds": round(time.monotonic() - t0, 1)}
        self.store.update_result(i, r)

    def test(self, job: dict, a: Alpha, code: str) -> None:
        """Evaluate one alpha and store it. The same configuration is not computed twice: it gives
        the earlier test."""
        stamp = evaluate.current_panel()
        conf = guard.fingerprint(a, code)
        old = self.store.known(conf, stamp)
        r = self.store.test(old)["result"] if old else None
        checked = bool(r) and r["lookahead"]["synthetic"] != answer.UNCHECKED
        if old and any(guard.stamp(x) != was for x, was in (r.get("read") or {}).items()):
            log.info("%s: tested before (#%d), but its files changed since", a.name, old)
            old = None
        if old and not job["again"]:
            look = r["lookahead"]
            to_do = look["synthetic"] == answer.UNCHECKED and (job["leak"] or "stopped" not in look)
            to_do = to_do and (job["leak"] or self.worth_a_check(r))
            self.store.tested(job["id"], a.name, old, check=to_do)
            return
        eng = self.engine(a)
        t0 = time.monotonic()
        self.store.stage(self.pid, "score", a.name)
        raw = self.score(a)
        t1 = time.monotonic()
        self.store.stage(self.pid, "evaluate", a.name)
        view = eng.lay_w.gather(raw[eng.rows])
        names = float((np.isfinite(view) & (view != 0)).sum(axis=1).mean())
        if names == 0:
            raise guard.Refused("the score is empty: no value other than 0 or NaN from "
                                f"{eng.dates[0]} to {eng.dates[-1]}")  # fmt: skip
        with guard.quiet():
            ev, later = trading.evaluated(eng, a, raw)
        if not ev.pnl["gross_h0"].std():  # 0, or None without a row
            raise guard.Refused("the P&L never moves: on no day do the scores of two names differ. "
                                "An event score needs the others at 0, not NaN, or sizes that "
                                "differ and gated=True (docs/lab/README.md)")  # fmt: skip
        t2 = time.monotonic()
        self.store.stage(self.pid, "compare", a.name)
        library = bool(job["alpha"])
        g = ev.pnl["gross_h0"].to_numpy()
        near = self.known[a.at].nearest(g, a.name if library else "", conf, job["idea"])
        r = answer.result(ev, near, eng.factors, names, later)
        ready, helpers, auctions = self.ctx.stamps
        r["read"] = guard.reads | ready | (helpers if library or guard.uses_library(code) else {})
        r["read"] |= auctions if a.at == "open" else {}
        r["seconds"] = {"score": round(t1 - t0, 2), "evaluate": round(t2 - t1, 2),
                        "compare": round(time.monotonic() - t2, 2)}  # fmt: skip
        # (tested again, an idea that was checked keeps having its answer)
        check = bool(job["leak"]) or checked or self.worth_a_check(r)
        if check:
            r["lookahead"]["pending"] = True
        thesis, data = (a.description, "") if library else guard.describe(code)
        row = {
            "job": job["id"], "idea": job["idea"], "author": job["author"], "name": a.name, "at": a.at,
            "source": "library" if library else "lab", "family": a.family, "data": data,
            "thesis": thesis if library else f"{a.description}\n{thesis}",
            "status": "ok", "config": conf, "panel": stamp,
            "sharpe": r["sharpe"], "t": r["t"], "sharpe_best": r["sharpe_best"],
            "result": json.dumps(r),
        }  # fmt: skip
        best = ev.pnl[f"gross_h{r['halflife']:g}"].to_numpy()
        i = self.store.add_test(row, eng.dates, g, best, check)
        if check:  # it comes later, and needs not compute the score again
            with contextlib.suppress(OSError):
                self.scores.mkdir(parents=True, exist_ok=True)
                np.save(self.scores / f"{i}.npy", raw)

    def worth_a_check(self, r: dict) -> bool:
        """Whether the verdict would be "clear" but for the look-ahead: the bar only rises."""
        return (r["t"] or 0) >= answer.WEAK_T and (r["sharpe"] or 0) > self.store.luck()["bar"]

    def score(self, a: Alpha) -> np.ndarray:
        with guard.fence():
            raw = np.asarray(a.fn(self.p, self.ctx.view(a.at)))
        self.unchanged()
        if switched := self.library.switched():  # (the worker ends after this job)
            raise guard.Refused(f"the idea changed {', '.join(switched[:5])}, a setting of the lab")
        if raw.shape != self.p.ret.shape:
            raise guard.Refused(f"the score has shape {raw.shape}, the panel {self.p.ret.shape}")
        if raw.dtype.kind not in "fiub":
            raise guard.Refused(f"the score has type {raw.dtype}, not numbers")
        return raw if raw.dtype.kind == "f" else raw.astype(np.float32)

    def look_ahead(self, job: dict, i: int, a: Alpha, r: dict, code: str) -> None:
        """Both look-ahead checks. A look-back beyond four years is reported, but is no
        look-ahead (decision 16)."""
        look = r["lookahead"]
        self.same_tables(i, r)
        self.store.stage(self.pid, "look-ahead, synthetic data", a.name)
        library = not code
        run = a if library else guard.again(a, code)
        with guard.fence():
            # an idea never knows the day's close; an alpha of the library may trade at it
            found = self._ran(leak.check_alpha(run, same_day=None if library else True))
        long = [m for m in found if m.startswith("lookback:") and "untestable" not in m
                and "error:" not in m]  # fmt: skip
        look["synthetic"] = answer.judge_check([m for m in found if m not in long])
        look["note"] = "; ".join(long)[:300]
        self.store.stage(self.pid, "look-ahead, real data", a.name)
        raw = None  # (not there: computed again)
        with contextlib.suppress(OSError, ValueError):
            raw = np.load(self.scores / f"{i}.npy", mmap_mode="r")
        try:
            with guard.fence():
                found = self._ran(real_leak.check(run, self.p, self.ctx, raw=raw))
            look["real"] = answer.judge_check(found)
        except Exception as e:  # noqa: BLE001 - the check failed, which is not a pass
            if self.innocent(e):
                raise
            look["real"] = "error: " + guard.where(e, code)
        self.same_tables(i, r)
        for k in ("stopped", "pending"):
            look.pop(k, None)
        self.store.update_result(i, r)
        self.store.tested(job["id"], a.name, i)

    def same_tables(self, i: int, r: dict) -> None:
        """The check compares scores computed at different times: when a table was built again
        since the first of them, it says nothing, and the idea is to be tested anew."""
        moved = [Path(x).name for x, was in r["read"].items() if guard.stamp(x) != was]
        if moved:
            raise Rebuilt(i, f"built again while the idea was tested: {', '.join(moved[:3])}")

    def _ran(self, found: list[str]) -> list[str]:
        """What a check found; but a check that got no memory did not take place."""
        for m in found:
            if "error:" in m and NO_MEMORY.search(m) and self.innocent(short := MemoryError(m)):
                raise short
        return found


def main(path: str, setup: str, threads: int) -> None:
    """The process: ``setup`` ("module:function") builds the engine. Its log is set up by
    ``service._worker``, before the import of this module can fail."""
    signal.signal(signal.SIGINT, signal.SIG_IGN)  # Ctrl-C in the console: the supervisor stops us
    memory.cap(CAP)
    store = Store(path)
    if config.HOLDOUT_OPEN:
        raise PermissionError("the lab never runs with the holdout open")
    mod, fn = setup.split(":")
    try:
        Worker(store, getattr(importlib.import_module(mod), fn)(threads), threads).run()
    except Exception as e:
        log.exception("worker %d ended", os.getpid())
        sys.exit(memory.SHORT if innocent(e, memory.private_gb(os.getpid())) else 1)
