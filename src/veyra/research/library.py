"""Run alphas through the evaluation harness and write the reports.

- ``run(names, window)`` evaluates alphas in parallel worker processes, records every
  evaluation in the trial registry and writes a tear sheet per alpha and window to
  ``reports/alphas/<window>/<alpha>.md`` (``tearsheet_path``; before 2026-12-17 the sheets
  were ``reports/alphas/<alpha>.md``, whatever the window, so a later window overwrote them).
  Each alpha's prepared (ranked, neutralised) score is saved to ``data/research/scores/`` so
  combinations can be built without recomputing (``save_score`` / ``load_score``: only the
  universe's names from the first warm-up row on, compressed, with a hash of the panel's
  securities that ``load_score`` checks). Each alpha is recorded as soon as it is evaluated;
  one that fails is logged and skipped.
- Before evaluating, ``leak_gate`` runs the leak and look-back checks (``veyra.research.leak``)
  on every alpha whose code has not passed them before (``leak_key``; passes are kept in
  ``registry/leak_checks.parquet``) and holds back those that fail.
- Shared arrays (fundamentals on the panel, style exposures, factor returns, cost model,
  forward rank indexes) are built once, by one process, before the workers start
  (``_prepare``), and workers take alphas in contiguous batches of ideas, dropping an idea's
  intermediates when its batch is done.
- ``report(window)`` writes ``reports/alpha_library.md`` (``alpha_library_ex.md`` for the
  exploration window ``ex``), from the evaluations on the current panel only
  (``evaluate.summary``; ``all_panels=True`` adds older ones, marked): every alpha side by
  side, deflated
  Sharpe against the number of trials, style attribution, P&L correlations, and equal-weight
  combinations (of P&L streams, and of the signals themselves so that trades net out).
- Alphas are style-neutral by default (beta, volatility and size regressed out, see
  ``veyra.research.risk``). ``variant`` evaluates and reports another version of every alpha
  instead: ``"plain"`` (named ``<alpha>.plain``, industry or market neutral only) or a factor
  set such as ``"barra"`` (``<alpha>.barra``, neutral to every style factor) or an explicit
  list such as ``"beta,size"``. Each variant gets its own ``reports/alpha_library_<v>.md``,
  comparing every alpha with its default version; the main report compares the default with
  the plain variant.
- Combinations leave out alphas listed in ``REDUNDANT_OF`` (near-copies of momentum).
- Two-way evaluation (``evaluate.neutral_pair``): ``run(two_way=...)`` also evaluates each
  alpha under its other neutralisation (industry-only beside style-neutral, or the reverse
  for a style thesis) and records both under the alpha's own name; by default only for
  ``r2_`` alphas and style theses. The report then lists them side by side
  (``evaluate.style_split``).

Alphas are evaluated in-sample only (``"ex"``, ``"cf"`` or ``"is"``); the holdout is for frozen
strategies (``veyra.research.strategies``). Every evaluation, and the report of ``is``, that
shows 2022-2023 results is logged as a confirmation view (``veyra.research.views``).
"""

from __future__ import annotations

import contextlib
import dataclasses
import faulthandler
import functools
import hashlib
import logging
import os
import sys
import threading
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import evaluate, ops, panel, risk, stats, views
from veyra.research.alphas import REDUNDANT_OF, REGISTRY, Alpha, Ctx, get
from veyra.research.not_tradable import READS_FUTURE, not_point_in_time

log = logging.getLogger(__name__)

SCORES_DIR = panel.research_dir() / "scores"
ALPHA_REPORTS = config.REPORTS_DIR / "alphas"
LIBRARY_REPORT = config.REPORTS_DIR / "alpha_library.md"
WARMUP = 300  # sessions of look-back computed before the first evaluated session
THREADS_ENV = "VEYRA_EVAL_THREADS"  # threads of the compiled loops in one worker
SKIP_LEAKS_ENV = "VEYRA_SKIP_LEAK_CHECK"  # 1: no synthetic leak check before the evaluation
MINUTES_ENV = "VEYRA_ALPHA_MINUTES"  # (``alpha_minutes``)
PLAIN = "plain"
VOL = "vol"  # variant: default neutralisation, volatility-scaled positions

_P: panel.Panel | None = None
_CTX: Ctx | None = None
_CM: dict | None = None
_ENGINE: dict = {}  # window -> fast_eval.Engine of this process


def _setup() -> tuple[panel.Panel, Ctx, dict]:
    global _P, _CTX, _CM
    if _P is None:
        from veyra.research import costs, shared_inputs, slots

        slots.acquire_slot()  # bounds the number of panel-holding processes on the machine

        _P = panel.cached()
        _CTX = Ctx(_P, start_row=max(_P.index(panel.IS_START) - WARMUP, 0), persist=True)
        _CTX.max_bytes = shared_inputs.CTX_BYTES
        shared_inputs.enable(_CTX)  # slow inputs from one store on disk, for all processes
        model: dict = {}

        def part(k):  # the cost model, built once and kept on disk with the other panels
            if not model:
                model.update(costs.model(_P))
            return model[k]

        _CM = {k: _CTX.get(f"cost_{k}", lambda k=k: part(k)) for k in ("spread", "impact")}
    return _P, _CTX, _CM


def suffix(v: str | None) -> str:
    """Name suffix of a variant: "" for the default, ".plain", ".barra", ".beta-size"."""
    return "." + v.replace(",", "-").replace(" ", "") if v else ""


def _neutral(base: str, v: str | None) -> str:
    if not v or v == VOL:
        return f"{base}+style"
    if v == PLAIN:
        return base
    risk.factor_set(v)  # validates
    return f"{base}+style:{v}"


def variant(a: Alpha, v: str | None) -> Alpha:
    """The alpha itself (``v`` None), its plain variant (``"plain"``) or its variant
    neutral to the factor set ``v``."""
    if not v:
        return a
    if v == VOL:
        return dataclasses.replace(a, name=a.name + suffix(v), scale="vol")
    base = a.neutral.partition("+")[0]
    # the variant forces its neutralisation, so it is the headline even for a style thesis
    return dataclasses.replace(
        a, name=a.name + suffix(v), neutral=_neutral(base, v), style_thesis=False
    )


# --------------------------------------------------------------------------- stored scores


def ids_hash(ids) -> str:
    """Short hash of a panel's securities, in order: stored with each score (``save_score``)
    so that ``load_score`` can refuse a score built on another panel."""
    return hashlib.blake2b("|".join(ids).encode(), digest_size=8).hexdigest()


def _write_score(name: str, scores_dir, start: int, shape, keep, values, ctx: Ctx) -> None:
    """One stored score, as ``load_score`` reads it: an ``.npz`` at the fastest compression
    level (ranks hardly compress: 5% more disk, a third of the time)."""
    d = SCORES_DIR if scores_dir is None else scores_dir
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / f"{name}.{os.getpid()}.tmp.npz"
    arrays = dict(
        start=np.int64(start), shape=np.array(shape, dtype=np.int64),
        mask=np.packbits(keep, axis=1), values=np.ascontiguousarray(values, dtype=np.float32),
        ids_hash=np.array(ids_hash(ctx.p.ids)), panel=np.array(evaluate.current_panel()),
    )  # fmt: skip
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as z:
        for k, a in arrays.items():
            with z.open(f"{k}.npy", "w", force_zip64=True) as f:
                np.lib.format.write_array(f, np.asanyarray(a), allow_pickle=False)
    os.replace(tmp, d / f"{name}.npz")
    (d / f"{name}.npy").unlink(missing_ok=True)


def save_packed_score(name: str, x: np.ndarray, lay, ctx: Ctx, scores_dir=None) -> None:
    """``save_score`` of a prepared score in the universe's packed layout ``lay``
    (``fast_eval.Engine.x``, every row of the panel)."""
    if x.shape[0] != ctx.p.T:
        raise ValueError("a stored score covers every session of the panel (Engine(whole=True))")
    r0 = ctx.start_row
    _write_score(name, scores_dir, r0, (ctx.p.T, ctx.p.N), ctx.univ[r0:],
                 x[r0:][lay.valid[r0:]], ctx)  # fmt: skip


def save_score(name: str, x: np.ndarray, ctx: Ctx, scores_dir=None) -> None:
    """Store a prepared score compactly: from ``ctx.start_row`` (the first row any window or
    the combiner reads) to the last row, only the universe's names (and any other finite
    value), as float32, compressed, with the hash of the panel's securities (``ids_hash``)
    and the current panel's stamp (``evaluate.current_panel``). ``load_score`` gives it
    back. Replaces a full ``.npy`` of the same name written before 2026-12-17."""
    r0 = ctx.start_row
    xs = x[r0:]
    keep = ctx.univ[r0:] | np.isfinite(xs)
    _write_score(name, scores_dir, r0, x.shape, keep, xs[keep], ctx)


class StaleScore(ValueError):
    """A stored score built on another panel than the one asked for (``load_score``)."""


def load_score(
    name: str, rows: slice | None = None, scores_dir=None, ids=None,
    shape: tuple[int, int] | None = None,
) -> np.ndarray:  # fmt: skip
    """(rows, N) float32 prepared score of ``name`` (all rows by default), NaN where none is
    stored. Reads the compact ``.npz`` of ``save_score`` or a full ``.npy`` (the format before
    2026-12-17, still written by ``exec1530``).

    ``ids`` (the panel's securities) and ``shape`` (its (T, N)) check that the score was built
    on that panel: ``StaleScore`` when the stored shape differs, or when the stored ids hash
    differs or is missing (scores saved before 2026-12-17 carry none; a ``.npy`` is checked
    on its shape only). Re-evaluate the alpha to rebuild it."""
    d = SCORES_DIR if scores_dir is None else scores_dir
    path = d / f"{name}.npz"
    if not path.exists():
        old = d / f"{name}.npy"
        if not old.exists():
            raise FileNotFoundError(f"no stored score for {name} in {d}")
        a = np.load(old, mmap_mode="r")
        if shape is not None and tuple(a.shape) != tuple(shape):
            raise StaleScore(f"stored score {old} is {a.shape}, the panel {tuple(shape)}: "
                             "built on another panel; re-run it")  # fmt: skip
        return np.array(a if rows is None else a[rows], dtype=np.float32)
    with np.load(path) as z:
        T, N = (int(v) for v in z["shape"])
        if shape is not None and tuple(shape) != (T, N):
            raise StaleScore(f"stored score {path} is {(T, N)}, the panel {tuple(shape)}: "
                             f"built on another panel; re-evaluate {name}")  # fmt: skip
        if ids is not None:
            got = str(z["ids_hash"]) if "ids_hash" in z.files else None
            if got != ids_hash(ids):
                why = "has no ids stamp (saved before 2026-12-17)" if got is None else (
                    "was built on other securities")  # fmt: skip
                raise StaleScore(f"stored score {path} {why}: re-evaluate {name}")
        r0 = int(z["start"])
        lo, hi, _ = (rows or slice(0, T)).indices(T)
        out = np.full((max(hi - lo, 0), N), np.nan, dtype=np.float32)
        keep = np.unpackbits(z["mask"], axis=1, count=N).astype(bool)
        vals = z["values"]
    # stored rows r0..T-1; the values of row r start after those of the rows before it
    ends = np.cumsum(keep.sum(axis=1))
    a, b = max(lo, r0), max(hi, r0)
    if b > a:
        v0 = ends[a - r0 - 1] if a > r0 else 0
        sub = out[a - lo : b - lo]
        sub[keep[a - r0 : b - r0]] = vals[v0 : ends[b - r0 - 1]]
    return out


# --------------------------------------------------------------------------- workers


def fast() -> bool:
    """Whether evaluations run on the compiled engine (``fast_eval``, equal to ``evaluate``
    within float32 rounding): yes, unless ``VEYRA_FAST_EVAL=0``."""
    return os.environ.get("VEYRA_FAST_EVAL", "1") != "0"


def _engine(window: str):
    """This process's engine for ``window``, built once. Its loops use this process's share
    of the cores (``VEYRA_EVAL_THREADS``, set for the workers by ``_run``)."""
    if window not in _ENGINE:
        from veyra.research import fast_eval

        p, ctx, cm = _setup()
        threads = int(os.environ.get(THREADS_ENV, 0)) or None
        _ENGINE.clear()  # one window at a time: an engine holds about 0.5 GB
        _ENGINE[window] = fast_eval.Engine(p, ctx, cm, window, threads, whole=True)
    return _ENGINE[window]


def _work(
    name: str, window: str, v: str | None = None, two_way: bool | None = None
) -> evaluate.Evaluation:
    """Evaluate one alpha and store its prepared (headline) score."""
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
    p, ctx, cm = _setup()
    a = variant(get(name), v)
    raw = a.fn(p, ctx)
    if fast() and evaluate.neutral_pair(a)[0] == a.neutral:
        eng = _engine(window)
        ev = eng.evaluate(a, raw, two_way=two_way)
        save_packed_score(a.name, eng.x, eng.lay, ctx)
        ev.meta.update(_marks(a))
        return ev
    t = evaluate.transformed(raw, ctx, a.transform)  # shared by both neutralisations
    x = evaluate.prepare(raw, ctx, a.neutral, a.transform, t, a.gated)
    save_score(a.name, x, ctx)
    ev = evaluate.evaluate(a, p, ctx, window, cost_model=cm, raw=raw, x=x, two_way=two_way, t=t)
    ev.meta.update(_marks(a))
    return ev


def module_of(a: Alpha) -> str:
    """The module that defines the alpha's function."""
    f = a.fn
    while isinstance(f, functools.partial):
        f = f.func
    return getattr(f, "__module__", "") or ""


def code_key(a: Alpha) -> str:
    """Hash of the code a result comes from: the alpha's module with what it imports, and the
    scoring. An edit of another idea's module leaves it as it is."""
    from veyra.research import sources

    judge = sources.own_code(("veyra.research.evaluate",))
    return sources.code((module_of(a), "veyra.research.fast_eval")) + judge


def _marks(a: Alpha) -> dict[str, str | None]:
    """What a summary row says of its run: the state of the input tables, the code, and
    whether the synthetic leak check was left out."""
    skipped = os.environ.get(SKIP_LEAKS_ENV) == "1"
    return {"tables": os.environ.get(TABLES_ENV), "code": code_key(a),
            "leak_check": "skipped" if skipped else "run"}  # fmt: skip


def _strip(ev: evaluate.Evaluation) -> evaluate.Evaluation:
    other = dataclasses.replace(ev.other, alpha=None) if ev.other is not None else None
    return dataclasses.replace(ev, alpha=None, other=other)


def _attach(ev: evaluate.Evaluation, a: Alpha) -> evaluate.Evaluation:
    other = ev.other
    if other is not None:
        other = dataclasses.replace(other, alpha=evaluate.other_alpha(a))
    return dataclasses.replace(ev, alpha=a, other=other)


def idea_of(name: str) -> str:
    """Batch key of an alpha: its catalogue idea, or its name before ``__`` (grid cells and
    variants of one expression share intermediates in the context cache)."""
    a = get(name)
    return a.idea if a.idea and a.idea != "-" else name.split("__")[0]


def batches(names: list[str], k: int) -> list[list[str]]:
    """``names`` in up to k contiguous batches of whole ideas (``idea_of``), of similar size:
    an idea's alphas share cached intermediates, so one worker evaluates all of them."""
    groups: dict[str, list[str]] = {}
    for n in names:
        groups.setdefault(idea_of(n), []).append(n)
    k = max(min(k, len(groups)), 1)
    out: list[list[str]] = [[] for _ in range(k)]
    done, size = 0, len(names) / k
    for g in groups.values():  # each idea to the batch its middle falls in: contiguous
        out[min(int((done + len(g) / 2) / size), k - 1)].extend(g)
        done += len(g)
    return [b for b in out if b]


class _Turns:
    """Evaluates alphas one after another in one process: records each as soon as it is done
    and writes its tear sheet, so that a failure or a killed run keeps every alpha finished
    before it. An alpha that fails is logged and skipped. When the idea changes, the context
    drops what the last idea's alphas cached for themselves."""

    def __init__(self):
        self.idea, self.keep = None, _setup()[1].cached_keys()

    def drop(self) -> None:
        _setup()[1].evict(self.keep)

    def one(self, n: str, window: str, v: str | None, two_way: bool | None):
        if idea_of(n) != self.idea:
            self.drop()
            self.idea, self.keep = idea_of(n), _setup()[1].cached_keys()
        try:
            ev = _work(n, window, v, two_way)
            evaluate.record(ev)
        except Exception as e:  # noqa: BLE001 - one alpha must not stop the run
            log.exception("%s failed; skipped", n)
            return n, None, f"{type(e).__name__}: {e}"
        try:
            write_tearsheet(ev)
        except Exception:  # noqa: BLE001 - the evaluation is recorded all the same
            log.exception("%s: evaluated and recorded, but its tear sheet failed", n)
        return n, ev, None


def _evaluate_batch(
    names: list[str], window: str, v: str | None, two_way: bool | None
) -> list[tuple[str, evaluate.Evaluation | None, str | None]]:
    """Evaluate ``names`` in this process (``_Turns``)."""
    turns = _Turns()
    out = [turns.one(n, window, v, two_way) for n in names]
    turns.drop()
    return out


_TURNS: _Turns | None = None  # of this worker process


def _work_one(
    n: str, window: str, v: str | None, two_way: bool | None, give: bool = True
) -> tuple[evaluate.Evaluation | None, str | None, float]:
    """One alpha in a worker process: its evaluation (when ``give``), why it failed, and the
    worker's private memory in GB. The evaluation goes back without its alpha, whose function
    may be a closure (the ix alphas) that cannot be pickled; the parent re-attaches it."""
    global _TURNS
    if _TURNS is None:
        _same_source()
        _TURNS = _Turns()  # (may wait for an evaluation slot: outside the time limit)
    with _limited(alpha_minutes()):
        _, ev, err = _TURNS.one(n, window, v, two_way)
    return (_strip(ev) if ev is not None and give else None), err, private_gb()


def alpha_minutes() -> float:
    """Minutes an alpha may take in a worker (``VEYRA_ALPHA_MINUTES``, 20; 0: no limit)."""
    return float(os.environ.get(MINUTES_ENV) or 20)


@contextlib.contextmanager
def _limited(minutes: float):
    """End this process when the block takes longer, with every thread's stack in the log. A
    thread of the interpreter would not do: a compiled loop that hangs keeps the others waiting."""
    if minutes <= 0:
        yield
        return
    try:
        faulthandler.dump_traceback_later(minutes * 60, exit=True, file=sys.__stderr__)
    except (AttributeError, ValueError, OSError):  # no console and no file
        log.warning("no time limit: this process has no error output")
        yield
        return
    try:
        yield
    finally:
        faulthandler.cancel_dump_traceback_later()


def _prepare(names: list[str], window: str, v: str | None, two_way: bool | None) -> None:
    """Build what every evaluation shares, once and alone: the fundamentals on the panel,
    then the derived disk cache (style exposures of the neutralisations in use, factor
    returns, cost model, liquidity ranks, the window's forward rank indexes)."""
    from veyra.research import fund, slots

    slots.acquire_slot()  # before the panel is loaded (idempotent: ``run`` may hold it already)
    fund.build(panel.cached())
    _, ctx, _ = _setup()  # also builds the cost model
    neutrals = set()
    for n in names:
        a = variant(get(n), v)
        tw = evaluate.two_way_default(a) if two_way is None else two_way
        neutrals |= set(evaluate.neutral_pair(a) if tw else (evaluate.neutral_pair(a)[0],))
    evaluate.warm(ctx, (window,), tuple(sorted(neutrals)))


# bump to check every alpha again (e.g. after the leak harness gains a check)
LEAK_CHECK_VERSION = 2  # 2 (2026-12-18): a score constant across names is untestable, not a pass


def leak_checks_path() -> Path:
    """``registry/leak_checks.parquet``: one row per alpha code that passed ``leak_gate``."""
    return evaluate.REGISTRY_DIR / "leak_checks.parquet"


def leak_key(a: Alpha) -> str:
    """What ``leak.check_alpha`` reads of an alpha: its name (the same-day check depends on
    its ``r2_`` prefix), the fingerprint of its function's code, closures and helpers
    (``evaluate.fn_fingerprint``), the code of its module and of all that imports, also inside
    functions, which the fingerprint does not see (``sources.code``), and
    ``LEAK_CHECK_VERSION``. An edited alpha, or a helper it calls, gets a new key and is
    checked again."""
    from veyra.research import sources

    code = sources.code((module_of(a),))
    blob = f"{LEAK_CHECK_VERSION}|{a.name}|{evaluate.fn_fingerprint(a.fn)}|{code}"
    return hashlib.sha1(blob.encode()).hexdigest()[:16]


def leak_gate(
    names: list[str], since: str | None = None
) -> tuple[list[str], list[tuple[str, str]]]:
    """Run ``leak.check_alpha`` on the names whose code has not passed it before and hold
    back those that fail a check: (names to evaluate, [(name, reason)]).

    "Passed before" is keyed on the alpha's code (``leak_key``), not its name: an alpha edited
    since, or evaluated before the gate existed, is checked. A pass (and an "untestable"
    result) is recorded in ``leak_checks_path()`` so it is not repeated on every run. An
    alpha the synthetic data cannot score ("untestable") or that raises there is evaluated
    with a warning (a raise is checked again next run, but not by a run that goes on, whose
    ``since`` lies before that check). Held-back alphas stay in the registry; fix them or set
    ``VEYRA_SKIP_LEAK_CHECK=1`` to evaluate anyway (e.g. a known, documented exception).
    Many alphas are checked in parallel, each result kept as it comes (``_Pool``)."""
    if os.environ.get(SKIP_LEAKS_ENV) == "1":
        return names, []
    from veyra.research import leak, slots

    path = leak_checks_path()
    seen: set[str] = set()
    if path.exists():
        old = pl.read_parquet(path, columns=["key", "result", "checked"])
        at = _time(since) if since else None
        seen = {
            k for k, res, c in old.iter_rows()
            if "error:" not in (res or "") or (at and c and _time(c) >= at)
        }  # fmt: skip
    keys = {n: leak_key(get(n)) for n in names}
    new = [n for n in names if keys[n] not in seen]
    held: dict[str, str] = {}

    def take(n: str, probs: list[str] | None, err: str | None) -> None:
        probs = [f"error: {err}"] if err else probs or []
        real = [m for m in probs if "untestable" not in m and "error:" not in m]
        if probs:
            log.warning("leak check %s: %s", n, "; ".join(probs))
        if real:
            held[n] = "leak check: " + "; ".join(real)
            return
        now = datetime.now(UTC).isoformat(timespec="seconds")
        row = {"key": keys[n], "alpha": n, "result": "; ".join(probs) or "pass", "checked": now}
        with slots.registry_lock():
            evaluate.append_rows(path, pl.DataFrame([row]))

    if len(new) > LEAK_POOL_MIN and slots.slots() > 1:
        log.info("leak check: %d alphas to check", len(new))
        _Pool(new, _leak_one, (), slots.slots(), take, LEAK_WORKER_GB, "leak checks").run()
    else:
        for n in new:
            take(n, leak.check_alpha(get(n)), None)
    return [n for n in names if n not in held], [(n, held[n]) for n in names if n in held]


LEAK_POOL_MIN, LEAK_WORKER_GB = 16, 4.0


def _leak_one(n: str) -> tuple[list[str], str | None, float]:
    """``leak.check_alpha`` of one alpha in a worker process, with its private memory in GB."""
    from veyra.research import leak

    _same_source()
    return leak.check_alpha(get(n)), None, private_gb()


def run(
    names: list[str] | None, window: str = "ex", workers: int | None = None,
    v: str | None = None, two_way: bool | None = None, *, since: str | None = None,
    results: bool = True, failed: dict[str, str] | None = None, open_steps: bool = False,
):  # fmt: skip
    """Evaluate ``names`` (all alphas when empty) on ``window`` (in-sample only: ``ex``, the
    default, ``cf`` or ``is``; the last two are logged as confirmation views) and record
    them, each as soon as it is done. ``two_way`` also evaluates the other neutralisation
    (``evaluate.neutral_pair``); None leaves it to ``evaluate.two_way_default`` (``r2_``
    alphas and style theses), so re-evaluating the old library costs one evaluation per
    alpha unless asked. ``workers`` (default: ``slots.slots()``) processes evaluate in
    parallel; an alpha that fails is logged and skipped.

    ``since`` (an ISO time, UTC) leaves out the alphas already evaluated on the window, the
    present panel and the present input tables at or after it, so a long run that was stopped
    goes on where it was. ``results=False`` returns an empty list instead of every evaluation
    (thousands of them fill the memory).

    ``failed`` gets the alphas that were not evaluated, with the reason; they are also in
    ``failed_path(window)``. In a run with worker processes one that ran out of memory is tried
    once more at the end, alone and in a new process, and one that takes longer than
    ``alpha_minutes()`` is given up. A run of more
    than ``MANY`` alphas does not start while steps of ``own_tables`` are open, unless
    ``open_steps``: its alphas would build those tables at the same time in several workers, or
    fail for want of them."""
    if window not in ("is", "ex", "cf"):
        raise PermissionError("alphas are evaluated in-sample only (is, ex or cf)")
    names = names if names else sorted(REGISTRY)
    for n in names:
        get(n)
    if since:
        names = _not_since(names, window, v, since)
        if not names:
            log.info("every alpha asked for was evaluated on %s since %s", window, since)
            return []
    if len(names) > MANY and not open_steps:
        from veyra.research import own_tables

        if left := own_tables.open_steps():
            raise TablesMissing(
                f"{len(left)} tables of the alphas are not built for the present data and code "
                f"({', '.join(left)}): run `python -m veyra.research.own_tables` first, or start "
                "with --open-steps"
            )
    failed = {} if failed is None else failed
    names, leaking = leak_gate(names, since) if since else leak_gate(names)
    if not names:  # every alpha asked for was held back: nothing to prepare or evaluate
        _write_failed(window, leaking, failed)
        log.warning("no alpha left to evaluate on %s: all %d held back", window, len(leaking))
        return []
    from veyra.research.alphas.ix import _ix_data

    # The ix cache key hashes the trade parts' modification times. Frozen once for the whole
    # run (workers inherit the environment), so a part rewritten while the run goes on
    # cannot give two workers two keys.
    frozen = os.environ.get(_ix_data.STAMP_ENV)
    os.environ[_ix_data.STAMP_ENV] = frozen or _ix_data.input_stamp()
    tables = os.environ.get(TABLES_ENV)
    os.environ[TABLES_ENV] = tables or table_stamp()
    try:
        out = _run(names, leaking, window, workers, v, two_way, results, failed)
        return out if results else []
    finally:
        if frozen is None:
            os.environ.pop(_ix_data.STAMP_ENV, None)
        if tables is None:
            os.environ.pop(TABLES_ENV, None)


# A run of more alphas than this is one of the library, not of somebody's new idea
MANY = 500


class TablesMissing(RuntimeError):
    """The alphas' own tables were not built before a run of the library."""


def failed_path(window: str) -> Path:
    """The alphas the last run on ``window`` did not evaluate, one a line with the reason."""
    return evaluate.REGISTRY_DIR / f"failed_{window}.txt"


def _write_failed(window: str, rows: list[tuple[str, str]], failed: dict[str, str]) -> None:
    for n, err in rows:
        failed[n] = err
        log.warning("not evaluated: %s (%s)", n, err)
    path = failed_path(window)
    if rows:
        path.parent.mkdir(parents=True, exist_ok=True)
        write_text_atomic(path, "".join(f"{n}\t{' '.join(e.split())}\n" for n, e in rows))
        log.warning("%d alphas not evaluated: names and reasons in %s", len(rows), path)
    else:
        path.unlink(missing_ok=True)


def _time(t: str) -> datetime:
    """An ISO time, UTC when it names no zone."""
    d = datetime.fromisoformat(t)
    return d if d.tzinfo else d.replace(tzinfo=UTC)


def _not_since(names: list[str], window: str, v: str | None, since: str) -> list[str]:
    """The names without a result from after ``since`` on this panel, these input tables and
    the code of now (``code_key``)."""
    path = evaluate.REGISTRY_DIR / f"summary_{window}.parquet"
    if not path.exists():
        return names
    if not {"tables", "code"} <= set(pl.read_parquet_schema(path)):  # older than these columns
        return names
    at, now = _time(since), (evaluate.current_panel(), table_stamp())
    rows = pl.read_parquet(path, columns=["alpha", "created", "panel", "tables", "code"])
    done = {(a, code) for a, c, *on, code in rows.iter_rows()
            if c and _time(c) >= at and tuple(on) == now}  # fmt: skip
    return [n for n in names if (n + suffix(v), code_key(get(n))) not in done]


# A worker process is replaced by a new one above MAX_WORKER_GB of private memory. Below
# LOW_GB of free memory on the machine a worker stops (the last one goes on); it starts again
# when START_GB are free.
MAX_WORKER_GB, LOW_GB, START_GB = 6.0, 2.0, 6.0


def private_gb() -> float:
    """Private memory of this process, GB (0 where it cannot be read)."""
    if os.name != "nt":
        return 0.0
    from veyra.lab import memory

    return memory.private_gb(os.getpid())


def free_gb() -> float:
    """Free memory of the machine, GB (unlimited where it cannot be read)."""
    if os.name != "nt":
        return float("inf")
    from veyra.lab import memory

    return memory.free_gb()


SOURCE_ENV = "VEYRA_SOURCE_STAMP"
TABLES_ENV = "VEYRA_TABLES_STAMP"  # state of the input tables at the start of a run


class SourceChanged(RuntimeError):
    """The code or an input table on disk changed while a run was going on."""


def table_stamp() -> str:
    """State of the alphas' input tables and the panel's file (``own_tables.tables``)."""
    from veyra.research import own_tables

    return own_tables.tables()


def source_stamp() -> str:
    """Hash of the names, sizes and times of the package's files (without the lab and the
    dashboard, which no evaluation reads)."""
    root = Path(evaluate.__file__).parents[1]
    h = hashlib.sha1()
    for f in sorted(root.rglob("*.py")):
        if f.relative_to(root).parts[0] not in ("lab", "dashboard"):
            st = f.stat()
            h.update(f"{f.relative_to(root)}|{st.st_size}|{st.st_mtime_ns};".encode())
    return h.hexdigest()[:16]


def _same_source() -> None:
    """Workers start all through a run: one that would import other code, or read other tables,
    than the first ones ends the run, whose rows would carry the hash of code or the stamp of
    tables that did not produce them."""
    want = os.environ.get(SOURCE_ENV)
    if want and want != source_stamp():
        raise SourceChanged("the code changed during the run; go on with `--since`, or run from "
                            "a working copy that nobody edits")  # fmt: skip
    want = os.environ.get(TABLES_ENV)
    if want and want != table_stamp():
        raise SourceChanged("an input table of the alphas changed during the run; go on with "
                            "`--since`: it does again what was done on the old ones")  # fmt: skip


class _Pool:
    """``workers`` threads, each with one worker process of its own and the ideas of a common
    queue. A thread gives its process one alpha at a time, all alphas of an idea in a row
    (they share intermediates): ``call(name, *args)`` returns (value, error, private GB), and
    ``take(name, value, error)`` gets the first two, one alpha at a time.

    A process that dies takes only its alpha with it: the alpha is tried once more in a new
    process, then reported as failed; ``DEATHS`` in a row end the run. Processes start one
    after another, the next when the last has finished its first alpha, so that each sees the
    memory the others really take. Ctrl-C ends the run after the alphas being computed."""

    DEATHS = 6

    def __init__(self, names, call, args, workers, take, max_gb, what="alphas", *,
                 start_gb=None, low_gb=None):  # fmt: skip
        self.start_gb = START_GB if start_gb is None else start_gb
        self.low_gb = LOW_GB if low_gb is None else low_gb
        groups: dict[str, list[str]] = {}
        for n in names:
            groups.setdefault(idea_of(n), []).append(n)
        self.todo = sorted(groups.values(), key=len, reverse=True)  # the long ones first
        self.call, self.args, self.take, self.max_gb, self.what = call, args, take, max_gb, what
        self.workers = min(workers, len(groups))
        self.lock, self.starting, self.stop = threading.Lock(), threading.Lock(), threading.Event()
        self.active, self.alive = 0, 0  # threads at work, worker processes
        self.done, self.failed, self.total = 0, 0, len(names)
        self.deaths, self.last_less = 0, float("-inf")
        self.error: BaseException | None = None

    def run(self) -> None:
        self.t0 = time.monotonic()
        os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
        os.environ.setdefault("POLARS_MAX_THREADS", "4")
        os.environ.setdefault(THREADS_ENV, str(max((os.cpu_count() or 4) // self.workers, 1)))
        before = os.environ.get(SOURCE_ENV)
        os.environ[SOURCE_ENV] = before or source_stamp()
        threads = [threading.Thread(target=self._thread, daemon=True) for _ in range(self.workers)]
        try:
            for t in threads:
                t.start()
            while any(t.is_alive() for t in threads):
                threads[0].join(0.5) if threads[0].is_alive() else time.sleep(0.5)
        except KeyboardInterrupt:
            self.stop.set()
            log.warning("stopping: %d of %d %s done", self.done, self.total, self.what)
            for t in threads:
                t.join()
            raise
        finally:
            if before is None:
                os.environ.pop(SOURCE_ENV, None)
        if self.error is not None:
            raise self.error

    def _thread(self) -> None:
        try:
            while self._wait():
                worker = _Worker(self)
                try:
                    less = False
                    while not less and (group := self._next()) is not None:
                        less = self._group(worker, group)
                finally:
                    worker.end()
                    if not less:
                        with self.lock:
                            self.active -= 1
        except BaseException as e:  # noqa: BLE001 - raised again by ``run``
            self.error = self.error or e
            self.stop.set()

    def _wait(self) -> bool:
        """Until there is room for one more worker; False when nothing is left to do."""
        while not self.stop.is_set():
            with self.lock:
                if not self.todo:
                    return False
                if not self.active or free_gb() > self.start_gb:
                    self.active += 1
                    return True
            time.sleep(2)
        return False

    def _next(self) -> list[str] | None:
        with self.lock:
            return self.todo.pop(0) if self.todo and not self.stop.is_set() else None

    def _group(self, worker, group: list[str]) -> bool:
        """An idea's alphas on ``worker``. True when it has to stop for lack of memory: the
        rest of the idea is then back in the queue and the worker no longer counted."""
        for k, n in enumerate(group):
            if self.stop.is_set():
                return False
            with self.lock:
                free, t = free_gb(), time.monotonic()
                # one at a time: the memory of the last one stopped needs a moment to come back
                if self.active > 1 and (free < self.low_gb / 2 or (free < self.low_gb and t - self.last_less > 10)):  # fmt: skip
                    self.todo.insert(0, group[k:])
                    self.active, self.last_less = self.active - 1, t
                    log.warning("little memory left (%.1f GB free): one worker less", free)
                    return True
            value, err, gb = self._one(worker, n)
            if self.stop.is_set() and err and err.startswith("worker: "):
                return False  # killed with the run: neither done nor failed
            with self.lock:
                self.take(n, value, err)
                self.done += 1
                self.failed += err is not None
                if self.done % 50 == 0 or self.done == self.total:
                    rate = self.done / (time.monotonic() - self.t0) * 60
                    log.info("%d of %d %s done, %d failed, %.1f a minute, %.1f GB free", self.done,
                             self.total, self.what, self.failed, rate, free_gb())  # fmt: skip
            if gb > self.max_gb:
                worker.end()
        return False

    def _one(self, worker, n: str):
        err = None
        for _ in range(2):
            try:
                out = worker.call(self.call, n, *self.args)
                self.deaths = 0
                return out
            except SourceChanged:
                raise
            except TooSlow as e:
                worker.end()
                log.error("%s given up: %s (the stacks are in the output of its process)", n, e)
                return None, f"TooSlow: {e}", 0.0
            except Exception as e:  # noqa: BLE001 - the process died, not the alpha's code
                worker.end()
                err = f"worker: {type(e).__name__}: {e}"
                if self.stop.wait(1):  # Ctrl-C reaches the workers first
                    break
                log.exception("the worker of %s failed", n)
                self.deaths += 1
                if self.deaths >= self.DEATHS:
                    raise RuntimeError(f"{self.deaths} workers died in a row, last on {n}") from e
        return None, err, 0.0


class TooSlow(RuntimeError):
    """An alpha took longer than ``alpha_minutes()``."""


class _Worker:
    """One worker process of a pool's thread, started when it is first needed."""

    def __init__(self, pool: _Pool):
        self.pool, self.ex, self.process = pool, None, None

    def call(self, fn, *args):
        t = time.monotonic()
        try:
            return self._call(fn, *args)
        except BrokenProcessPool as e:
            minutes = alpha_minutes()
            if fn is _work_one and 0 < minutes * 60 <= time.monotonic() - t and self._gave_up():
                raise TooSlow(f"more than {minutes:g} minutes") from e
            raise

    def _gave_up(self) -> bool:
        """Whether the process ended itself (``_limited``: exit code 1)."""
        if self.process is None:
            return False
        self.process.join(5)
        return self.process.exitcode == 1

    def _call(self, fn, *args):
        if self.ex is not None:
            return self.ex.submit(fn, *args).result()
        with self.pool.starting:
            while (
                self.pool.alive and free_gb() < self.pool.start_gb and not self.pool.stop.is_set()
            ):
                time.sleep(1)
            self.ex = ProcessPoolExecutor(max_workers=1)
            with self.pool.lock:
                self.pool.alive += 1
            job = self.ex.submit(fn, *args)
            self.process = next(iter((self.ex._processes or {}).values()), None)
            return job.result()

    def end(self) -> None:
        if self.ex is not None:
            self.ex.shutdown()
            self.ex = None
            with self.pool.lock:
                self.pool.alive -= 1


def _no_memory(err: str) -> bool:
    """Whether an alpha failed for want of memory (numpy's and polars' errors included)."""
    kind, _, text = err.partition(":")
    return "MemoryError" in kind or "memory allocation" in text or "out of memory" in text.lower()


def _run(names, leaking, window, workers, v, two_way, give=True, reasons=None):
    """``run`` once the leak gate has passed ``names`` (none of them empty)."""
    from veyra.research import slots

    # A worker holds its evaluation slot until it exits, and a thread of the pool ends its
    # worker when nothing is left for it, so no idle process keeps a slot from another run.
    workers = min(slots.slots() if workers is None else workers, slots.slots())
    in_process = workers <= 1 or len(names) == 1
    out, failed = [], []

    def take(n, ev, err):
        if err:
            failed.append((n, err))
        elif ev is not None:
            out.append(_attach(ev, variant(get(n), v)))

    if in_process:
        slots.acquire_slot()  # this process evaluates: hold a slot before loading the panel
        _prepare(names, window, v, two_way)
        for n, ev, err in _evaluate_batch(batches(names, 1)[0], window, v, two_way):
            (out.append(ev) if ev is not None else failed.append((n, err)))
    else:
        os.environ["OPENBLAS_NUM_THREADS"] = "2"
        # the shared arrays are built by one process, alone, which then exits
        with ProcessPoolExecutor(max_workers=1) as ex:
            ex.submit(_prepare, names, window, v, two_way).result()

        args = (window, v, two_way, give)
        _Pool(names, _work_one, args, workers, take, MAX_WORKER_GB).run()
        if again := {n for n, err in failed if _no_memory(err)}:
            log.warning("%d alphas ran out of memory: once more, each alone in a new process",
                        len(again))  # fmt: skip
            failed[:] = [x for x in failed if x[0] not in again]
            _Pool(sorted(again), _work_one, args, 1, take, 0.0, "alphas tried again").run()
    _write_failed(window, failed + leaking, {} if reasons is None else reasons)
    log.info("%s", evaluate.trial_line(window))
    return out


# --------------------------------------------------------------------------- tear sheet


def write_text_atomic(path, text: str) -> None:
    """Write ``text`` to ``path`` through a temporary file renamed over it, so a process
    killed mid-write leaves the old file whole."""
    path = Path(path)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    try:
        tmp.write_text(text, encoding="utf-8")
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def _f(x, nd=2, pct=False) -> str:
    if x is None or not np.isfinite(x):
        return "n/a"
    return f"{x * 100:.{nd}f}%" if pct else f"{x:.{nd}f}"


def tearsheet_path(name: str, window: str):
    """``reports/alphas/<window>/<name>.md``: one tear sheet per alpha and window."""
    return ALPHA_REPORTS / window / f"{name}.md"


def write_tearsheet(ev: evaluate.Evaluation) -> None:
    """The tear sheet of ``ev`` at ``tearsheet_path(alpha, window)``."""
    a, s = ev.alpha, ev.summary
    path = tearsheet_path(a.name, ev.window)
    path.parent.mkdir(parents=True, exist_ok=True)
    best = "best-net half-life"
    hg = s.get("halflife_gross", np.nan)
    L = [
        f"# {a.name}",
        "",
        f"{a.description}.",
        "",
        f"Family {a.family}, catalogue idea {a.idea}; neutralisation: {a.neutral}; "
        f"window {ev.window} ({ev.start} to {ev.end}); traded at the same close; "
        f"gross exposure 1 (half long, half short)"
        + ("; conditioned on a subset (`gated`: names outside hold no position)" if a.gated else "")
        + ".",
        "",
        "## Summary",
        "",
        "| metric | value |",
        "|---|---|",
        f"| **Sharpe, gross, best-gross half-life (h={_hl(hg)})** | "
        f"**{_f(s.get('sharpe_gross_best'))}** |",
        f"| Sharpe, gross, unsmoothed | {_f(s['sharpe_gross_h0'])} |",
        f"| Sharpe, gross, after momentum and reversal (h={_hl(hg)} / h0) | "
        f"{_f(s.get('mr_resid_sharpe'))} / {_f(s.get('mr_resid_sharpe_h0'))} |",
        f"| Sharpe, gross, returns clipped at ±30% (h={_hl(hg)} / h0) | "
        f"{_f(s.get('sharpe_gross_clip30'))} / {_f(s.get('sharpe_gross_clip30_h0'))} |",
        f"| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names "
        f"| {_f(s.get('top1pct_share'), 0, True)} / {_f(s.get('top1pct_abs_share'), 0, True)} / "
        f"{_f(s.get('top10_names_share'), 0, True)} |",
        f"| rank IC (1 session ahead), mean | {_f(s['ic_mean'], 4)} |",
        f"| IC information ratio, annualised | {_f(s['ic_ir_ann'])} |",
        f"| IC t-stat (Newey-West, 10 lags) | {_f(s['ic_t_nw'])} |",
        f"| years with positive IC | {_f(s['ic_pos_years'], 0, True)} |",
        f"| share of names scored exactly 0 (sparse above {evaluate.SPARSE:.0%}) | "
        f"{_f(s.get('sparsity'), 0, True)} |",
        f"| event IC (scored names only), mean / t-stat | {_f(s.get('ic_event_mean'), 4)} / "
        f"{_f(s.get('ic_event_t_nw'))} |",
        f"| P&L t-stat, gross, unsmoothed (Newey-West) | {_f(s.get('pnl_t_h0'))} |",
        f"| best-net smoothing half-life (sessions) | {s['halflife']:g} |",
        f"| Sharpe, gross, {best} | {_f(s['sharpe_gross'])} |",
        f"| Sharpe, net of 5 bps/side, {best} | {_f(s['sharpe_net'])} |",
        f"| Sharpe, net of 5 bps/side, best-gross half-life | {_f(s.get('sharpe_net_at_gross'))} |",
        f"| Sharpe, net, traded one session later | {_f(s['sharpe_net_lag1'])} |",
        f"| Sharpe, net of the cost model ($100M) | {_f(s['sharpe_net_model'])} |",
        f"| annual return, net of 5 bps | {_f(s['ann_ret_net'], 2, True)} |",
        f"| daily turnover | {_f(s['turnover'], 1, True)} |",
        f"| cost-model cost a year | {_f(s['cost_model_ann'], 2, True)} |",
        f"| long leg / short leg excess return a year ({best}; a leg is positive when it "
        f"made money against the market) | {_f(s['long_leg_ann'], 2, True)} / "
        f"{_f(s['short_leg_ann'], 2, True)} |",
        f"| beta to the equal-weighted market | {_f(s['beta'])} |",
        f"| universe coverage | {_f(s['coverage'], 0, True)} |",
        "",
        *_two_way_section(ev),
        *_mr_section(ev),
        f"## Style attribution (daily gross P&L of the {best})",
        "",
        "Correlation of the P&L with each factor's daily return (market = equal-weighted "
        "members; styles = within-industry cross-sectional regression returns), the share of "
        "P&L variance the factors explain, and the net Sharpe of what they do not explain.",
        "",
        "| " + " | ".join(risk.FACTORS) + " | R² | Sharpe net, residual |",
        "|---|" + "---|" * (len(risk.FACTORS) + 1),
        "| "
        + " | ".join(_f(s.get(f"corr_{k}")) for k in risk.FACTORS)
        + f" | {_f(s.get('style_r2'))} | {_f(s.get('sharpe_resid_net'))} |",
        "",
        "## Smoothing (EWMA half-life of the score)",
        "",
        "| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |",
        "|---|---|---|---|---|---|",
    ]
    for r in ev.by_halflife:
        L.append(
            f"| {r['halflife']:g} | {_f(r['sharpe_net'])} | {_f(r['sharpe_gross'])} | "
            f"{_f(r['ann_ret_net'], 2, True)} | {_f(r['cost_ann'], 2, True)} | {_f(r['turnover'], 1, True)} |"
        )
    L += [
        "",
        "## IC decay (rank IC against the return k sessions ahead)",
        "",
        "| k | " + " | ".join(str(k) for k in range(1, len(ev.decay) + 1)) + " |",
        "|---|" + "---|" * len(ev.decay),
        "| IC x 100 | " + " | ".join(f"{d * 100:.2f}" for d in ev.decay) + " |",
        "",
        "## By year",
        "",
        f"Sharpe gross / net at the best-gross half-life (h={_hl(hg)}), unsmoothed (h0) and at "
        f"the {best} (h={s['halflife']:g}).",
        "",
        "| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | "
        "gross, best net | net, best net |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in ev.by_year:
        L.append(
            f"| {r['year']} | {r['ic'] * 100:.2f} | {_f(r.get('sharpe_gross_bg'))} | "
            f"{_f(r.get('sharpe_net_bg'))} | {_f(r.get('sharpe_gross_h0'))} | "
            f"{_f(r.get('sharpe_net_h0'))} | {_f(r['sharpe_gross'])} | {_f(r['sharpe_net'])} |"
        )
    L += _attribution_section(ev)
    L += [
        "",
        "## IC by liquidity tercile (63-session dollar volume)",
        "",
        "| low | mid | high |",
        "|---|---|---|",
        "| " + " | ".join(f"{ev.by_size[k] * 100:.2f}" for k in ("low", "mid", "high")) + " |",
        "",
        "## Trials",
        "",
        evaluate.trial_line(ev.window),
        "",
    ]
    write_text_atomic(path, "\n".join(L))


def _hl(h) -> str:
    return "n/a" if h is None or not np.isfinite(h) else f"{h:g}"


def _mr_section(ev: evaluate.Evaluation) -> list[str]:
    """Residual Sharpe after the momentum and short-term reversal factors (decision 11)."""
    s = ev.summary
    if "mr_resid_sharpe" not in s:
        return []
    L = [
        "## After momentum and short-term reversal",
        "",
        "The daily gross P&L regressed on the gross returns of two rank long-short factor books "
        f"built like this alpha's unsmoothed book, under the same neutralisation ({ev.alpha.neutral}): "
        "12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return "
        "t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor "
        "part removed (the intercept kept). A beta of 1 means the alpha moves one for one with "
        "the factor book.",
        "",
        "| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |",
        "|---|---|---|---|---|---|",
        f"| best-gross half-life (h={_hl(s.get('halflife_gross'))}) | "
        f"{_f(s.get('sharpe_gross_best'))} | **{_f(s.get('mr_resid_sharpe'))}** | "
        f"{_f(s.get('mr_beta_mom'))} | {_f(s.get('mr_beta_rev'))} | {_f(s.get('mr_r2'))} |",
        f"| unsmoothed (h0) | {_f(s.get('sharpe_gross_h0'))} | "
        f"{_f(s.get('mr_resid_sharpe_h0'))} | {_f(s.get('mr_beta_mom_h0'))} | "
        f"{_f(s.get('mr_beta_rev_h0'))} | {_f(s.get('mr_r2_h0'))} |",
        "",
    ]
    return L


def _attribution_section(ev: evaluate.Evaluation) -> list[str]:
    """Tear-sheet tables of ``Evaluation.attribution`` (by name, name-day, side, size and
    the clipped check), for the best-gross book and the unsmoothed one."""
    if not ev.attribution:
        return []
    L = [
        "",
        "## Attribution of the gross P&L",
        "",
        "Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross "
        "P&L. Shares are of the total gross P&L of the window (signed: unstable when that "
        "total is near zero; the absolute share is not). Look at the largest "
        "name-days for bad bars (`suspect` marks flagged bars).",
    ]
    books = [("best_gross", "best-gross half-life")]
    if "h0" in ev.attribution and ev.attribution["h0"] is not ev.attribution["best_gross"]:
        books.append(("h0", "unsmoothed"))
    for key, label in books:
        b = ev.attribution[key]
        sd, cl = b["sides"], b["clipped"]
        L += [
            "",
            f"### Book at the {label} (h={_hl(b['halflife'])}), gross Sharpe {_f(b['sharpe_gross'])}",
            "",
            f"- Top 1% of name-days: {_f(b['top1pct_share'], 0, True)} of the gross P&L "
            f"({_f(b['top1pct_abs_share'], 0, True)} of the absolute contributions); top 10 "
            f"names: {_f(b['top10_names_share'], 0, True)}.",
            f"- Returns clipped at ±30%: gross Sharpe {_f(cl['sharpe_gross'])} (return a year "
            f"{_f(cl['ann_gross'], 2, True)} against {_f(cl['ann_gross_unclipped'], 2, True)}).",
            f"- Against the market: long side {_f(sd['long_ann'], 2, True)} a year (Sharpe "
            f"{_f(sd['sharpe_long'])}), short side {_f(sd['short_ann'], 2, True)} (Sharpe "
            f"{_f(sd['sharpe_short'])}; positive = its names lagged the market); long share "
            f"{_f(sd['long_share'], 0, True)}. Raw: long {_f(sd['long_raw_ann'], 2, True)}, "
            f"short {_f(sd['short_raw_ann'], 2, True)}.",
            "",
            "| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |",
            "|---|---|---|---|---|",
            *(f"| {z['bucket']} | {_f(z['share'], 0, True)} | {_f(z['ann'], 2, True)} | "
              f"{_f(z['sharpe'])} | {_f(z['gross_exposure'])} |" for z in b["size"]),
            "",
            "| top names | ticker | P&L a year | share | sessions held |",
            "|---|---|---|---|---|",
            *(f"| {n['id']} | {n['ticker'] or ''} | {_f(n['pnl_ann'], 3, True)} | "
              f"{_f(n['share'], 1, True)} | {n['days_held']} |" for n in b["names"]),
            "",
            "| largest name-days | id | ticker | weight | return | P&L | share | suspect |",
            "|---|---|---|---|---|---|---|---|",
            *(f"| {d['date']} | {d['id']} | {d['ticker'] or ''} | {d['weight']:.5f} | "
              f"{_f(d['ret'], 1, True)} | {_f(d['pnl'], 4, True)} | {_f(d['share'], 1, True)} | "
              f"{'yes' if d['suspect'] else ''} |" for d in b["name_days"]),
        ]  # fmt: skip
    return L


def _two_way_section(ev: evaluate.Evaluation) -> list[str]:
    """Tear-sheet table of a two-way evaluation: the headline and the other neutralisation
    side by side (empty for a one-way evaluation)."""
    if ev.other is None:
        return []
    head, oth = ev.summary, ev.other.summary
    why = (
        "a style thesis, judged without style neutralisation"
        if ev.alpha.style_thesis
        else "judged style-neutral; a much higher result without it means the edge is style "
        "exposure"
    )
    rows = [
        ("**Sharpe, gross, best-gross half-life**", "sharpe_gross_best", 2, 1),
        ("best-gross half-life", "halflife_gross", 0, 1),
        ("Sharpe, gross, unsmoothed", "sharpe_gross_h0", 2, 1),
        ("residual Sharpe after momentum and reversal", "mr_resid_sharpe", 2, 1),
        ("Sharpe, gross, returns clipped at ±30%", "sharpe_gross_clip30", 2, 1),
        ("rank IC x 100", "ic_mean", 2, 100),
        ("IC t-stat", "ic_t_nw", 2, 1),
        ("P&L t-stat, gross, unsmoothed", "pnl_t_h0", 2, 1),
        ("Sharpe, gross, best-net half-life", "sharpe_gross", 2, 1),
        ("Sharpe, net of 5 bps/side, best-net half-life", "sharpe_net", 2, 1),
        ("best-net half-life", "halflife", 0, 1),
        ("style R²", "style_r2", 2, 1),
    ]
    L = [
        "## Two neutralisations",
        "",
        f"Headline: **{ev.alpha.neutral}** ({why}); beside it: {ev.other.alpha.neutral}. "
        f"Correlation of their daily gross P&L: {_f(head.get('styled_plain_corr'))}.",
        "",
        f"| metric | **{ev.alpha.neutral}** (headline) | {ev.other.alpha.neutral} |",
        "|---|---|---|",
    ]
    for label, k, nd, mult in rows:
        a_, b_ = head.get(k, np.nan), oth.get(k, np.nan)
        L.append(f"| {label} | {_f(a_ * mult, nd)} | {_f(b_ * mult, nd)} |")
    return [*L, ""]


# --------------------------------------------------------------------------- library report


def _load_pnl(window: str, names: list[str], col: str) -> pl.DataFrame:
    """Column ``col`` of each alpha's recorded P&L on ``window``, one column per name, joined
    on date. ``FileNotFoundError`` naming the alphas whose P&L file is missing."""
    frames, missing = [], []
    for n in names:
        path = evaluate.REGISTRY_DIR / "pnl" / window / f"{n}.parquet"
        if path.exists():
            frames.append(pl.read_parquet(path).select("date", pl.col(col).alias(n)))
        else:
            missing.append(n)
    if missing or not frames:
        shown = ", ".join(missing[:10]) + (" ..." if len(missing) > 10 else "")
        raise FileNotFoundError(f"no recorded P&L on {window!r} for {len(missing)} of "
                                f"{len(names)} alphas: {shown or 'none named'}")  # fmt: skip
    out = frames[0]
    for f in frames[1:]:
        out = out.join(f, on="date", how="full", coalesce=True)
    return out.sort("date").fill_null(0.0)


def _combo_sharpe(M: np.ndarray) -> float:
    """Sharpe of an equal-risk average of the columns of M (each scaled to unit vol)."""
    sd = M.std(axis=0, ddof=1)
    Z = M / np.where(sd > 0, sd, 1.0)
    c = Z.mean(axis=1)
    return float(c.mean() / c.std(ddof=1) * np.sqrt(evaluate.ANN))


def signal_combo(
    names: list[str],
    window: str = "is",
    neutral: str = "industry+style",
    suffix: str = "",
    scale: str = "rank",
) -> evaluate.Evaluation:
    """Equal-weight combination of the prepared scores (z-scored per session), evaluated as
    one alpha: trades of different signals net out before costs."""
    p, ctx, cm = _setup()
    acc = np.zeros((p.T, p.N))
    n = np.zeros((p.T, p.N))
    for name in names:
        x = load_score(name, ids=p.ids, shape=(p.T, p.N)).astype(np.float64)
        z = ops.cs_zscore(x, ctx.univ)
        ok = np.isfinite(z)
        acc += np.where(ok, z, 0)
        n += ok
    raw = np.where(n > 0, acc / np.maximum(n, 1), np.nan)
    a = Alpha(
        name=f"combo_{len(names)}{suffix}", family="combo", idea="-",
        description="Equal-weight combination of: " + ", ".join(names),
        fn=lambda p_, c_: raw, neutral=neutral, scale=scale,
    )  # fmt: skip
    return evaluate.evaluate(a, p, ctx, window, cost_model=cm, raw=raw)


def report(window: str = "ex", v: str | None = None, all_panels: bool = False) -> str:
    """Write the library report of ``window`` (``ex``, the default, or ``is``) and return its
    path. The report of ``is`` shows 2022-2023: it is logged as a confirmation view.

    Only alphas evaluated on the current panel are reported (``evaluate.summary``); the
    report says how many older evaluations it leaves out. ``all_panels=True`` reports those
    too, marked "(old panel)": their P&L files may be on another panel's sessions."""
    if window not in ("ex", "is"):
        # the library report overwrites reports/alpha_library.md, selects combinations on
        # the window's IC and records new trials: none of that may happen out of sample,
        # nor on the confirmation window alone
        raise PermissionError("the library report is for the in-sample windows ex and is only")
    every = evaluate.summary(window, all_panels=True)
    all_summ = every if all_panels else evaluate.summary(window)
    if all_summ.is_empty():
        hint = " on the current panel" if not every.is_empty() else ""
        raise FileNotFoundError(f"no evaluations{hint} yet: run `veyra alpha eval` first")
    old = set(every.filter(pl.col("other_panel"))["alpha"]) if not every.is_empty() else set()
    sfx = suffix(v)
    # the daily-idea builds (dx_*, about 1,400 grid cells) have their own reports
    # (reports/daily_ideas/); this report covers the library proper
    wanted = {a + sfx for a in REGISTRY if not a.startswith("dx_")}
    summ = all_summ.filter(pl.col("alpha").is_in(list(wanted)))
    old &= wanted
    if summ.is_empty():
        raise FileNotFoundError(f"no evaluations of the {v or 'default'} variants yet")
    names = summ.sort("family", "alpha")["alpha"].to_list()

    tr = evaluate.trials(window)
    n_trials = tr.height
    sr_daily = (tr["sharpe_net"] / np.sqrt(evaluate.ANN)).to_numpy()
    sr_var = float(np.nanvar(sr_daily)) if n_trials > 1 else 0.0

    net = _load_pnl(window, names, "net_best")
    gross = _load_pnl(window, names, "gross_best")
    G = gross.select(names).to_numpy()
    N = net.select(names).to_numpy()
    dsr = {n: stats.deflated_sharpe(N[:, i], n_trials, sr_var) for i, n in enumerate(names)}

    if "sharpe_gross_best" not in summ.columns:  # records before 2026-12-17
        summ = summ.with_columns(pl.lit(None, pl.Float64).alias("sharpe_gross_best"),
                                 pl.lit(None, pl.Float64).alias("halflife_gross"))  # fmt: skip
    rows = summ.sort(pl.coalesce("sharpe_gross_best", "sharpe_gross_h0"), descending=True,
                     nulls_last=True)  # fmt: skip
    title = f"Alpha library, {v} variants" if v else "Alpha library"
    L = [
        f"# {title}",
        "",
        f"Window: **{window}** ({net['date'].min()} to {net['date'].max()}). Same-close "
        f"execution, gross exposure 1, ranked and neutralised within the top-{config.UNIVERSE_SIZE} "
        "universe "
        "(one line per company). Net Sharpe is at 5 bps per side plus 50 bps a year borrow on "
        "the short book, using the best of the EWMA smoothing half-lives "
        f"{', '.join(f'{h:g}' for h in evaluate.HALFLIVES)} (that choice is counted as trials). "
        "The cost-model column uses name-level spread and square-root impact at $100M "
        "(see `research/costs.py`; spreads are provisional until calibrated on quotes).",
        "",
    ]
    if v == PLAIN:
        L += [
            "Each alpha here is only industry- (or market-) neutral, without the style "
            "neutralisation the library uses by default.",
            "",
        ]
    elif v == VOL:
        L += [
            "Each alpha keeps its default neutralisation, but positions are the neutralised "
            "score divided by the name's 63-session volatility (floored at the 10th "
            "percentile), neutralised again: every name contributes similar risk.",
            "",
        ]
    elif v:
        L += [
            "Each alpha's score is industry- (or market-) neutral with these style factors "
            f"regressed out every session: {', '.join(risk.factor_set(v))} "
            "(`veyra.research.risk`).",
            "",
        ]
    else:
        L += [
            "Each alpha's score is industry- (or market-) neutral with beta, volatility and "
            "size (log market cap from EDGAR share counts) also regressed out every session "
            "(`veyra.research.risk`). Momentum and reversal are left in on purpose.",
            "",
        ]
    L += [
        f"Trials so far in this window: **{n_trials}** (alpha configurations x half-lives, "
        "every evaluation counted, re-runs included). For information, not added to it: the "
        f"top-1000 research before the reset ran {evaluate.PRIOR_U1000_IS_TRIALS:,} in-sample "
        "trials. DSR is the deflated Sharpe: the probability that the alpha's net Sharpe beats the "
        "best of that many zero-skill trials; the protocol asks for > 0.95. R² is the share "
        "of daily gross P&L variance explained by the market and all the style factors; SR "
        "resid is the net Sharpe of what they leave unexplained.",
        "",
        "SR gross (best h) is the gross Sharpe at the half-life with the best gross Sharpe "
        "(h gross), the headline the alphas are judged on; h, SR gross and SR net are at the "
        "half-life with the best net Sharpe.",
        "",
        *_panel_note(old, set(names), all_panels),
        "| alpha | idea | **SR gross (best h)** | h gross | IC x100 | IC t | IC+ yrs | h | turnover | SR gross h0 | SR gross | SR net | SR lag1 | SR model | R² | SR resid | DSR |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows.iter_rows(named=True):
        mark = " (old panel)" if all_panels and r["alpha"] in old else ""
        L.append(
            f"| [{r['alpha']}](alphas/{window}/{r['alpha']}.md){mark} | {r['idea']} | "
            f"**{_f(r.get('sharpe_gross_best'))}** | {_hl(r.get('halflife_gross'))} | "
            f"{r['ic_mean'] * 100:.2f} | "
            f"{_f(r['ic_t_nw'], 1)} | {_f(r['ic_pos_years'], 0, True)} | {r['halflife']:g} | "
            f"{_f(r['turnover'], 1, True)} | {_f(r['sharpe_gross_h0'])} | {_f(r['sharpe_gross'])} | "
            f"{_f(r['sharpe_net'])} | {_f(r['sharpe_net_lag1'])} | {_f(r['sharpe_net_model'])} | "
            f"{_f(r.get('style_r2'))} | {_f(r.get('sharpe_resid_net'))} | {_f(dsr[r['alpha']])} |"
        )

    # style attribution
    L += [
        "",
        "## Style attribution",
        "",
        "Correlation of each alpha's daily gross P&L with the factor returns.",
        "",
        "| alpha | " + " | ".join(risk.FACTORS) + " | R² |",
        "|---|" + "---|" * (len(risk.FACTORS) + 1),
    ]
    for r in summ.sort("family", "alpha").iter_rows(named=True):
        L.append(
            f"| {r['alpha']} | "
            + " | ".join(_f(r.get(f"corr_{k}")) for k in risk.FACTORS)
            + f" | {_f(r.get('style_r2'))} |"
        )

    # correlations of gross P&L
    C = np.corrcoef(G.T)
    L += [
        "",
        "## Correlation of daily gross P&L",
        "",
        "| | " + " | ".join(names) + " |",
        "|---|" + "---|" * len(names),
    ]
    for i, n in enumerate(names):
        L.append(f"| {n} | " + " | ".join(f"{C[i, j]:.2f}" for j in range(len(names))) + " |")
    off = C[np.triu_indices(len(names), 1)]
    L += [
        "",
        f"Mean pairwise correlation: {off.mean():.2f}; median |corr|: {np.median(np.abs(off)):.2f}.",
    ]

    split = evaluate.style_split(summ)
    if not split.is_empty():
        L += [
            "",
            "## Two neutralisations (two-way evaluations)",
            "",
            "Each alpha evaluated both style-neutral (styled) and industry- or market-only "
            "(plain). Style theses are judged on plain, the rest on styled. Style share is "
            "1 - styled / plain gross Sharpe: the part of the plain result that is style "
            "exposure.",
            "",
            "| alpha | headline | SR gross, styled | SR gross, plain | SR net, styled | "
            "SR net, plain | IC t, styled | IC t, plain | P&L corr | style share |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        for r in split.iter_rows(named=True):
            L.append(
                f"| {r['alpha']} | {r['headline_version']} | {_f(r['styled_sharpe_gross'])} | "
                f"{_f(r['plain_sharpe_gross'])} | {_f(r['styled_sharpe_net'])} | "
                f"{_f(r['plain_sharpe_net'])} | {_f(r['styled_ic_t_nw'], 1)} | "
                f"{_f(r['plain_ic_t_nw'], 1)} | {_f(r['styled_plain_corr'])} | "
                f"{_f(r['style_share'], 0, True)} |"
            )

    if not v:
        L += _comparison(all_summ, window, names, PLAIN, "plain", "default")
    else:
        default = [n.removesuffix(sfx) for n in names]
        L += _comparison(all_summ, window, default, v, "default", v, swap=True)

    early = {n: why for n in names if (why := not_point_in_time(n.removesuffix(sfx)))}
    if early:
        L += ["", "## Not point in time", ""]
        L += [f"- `{n}`: {why}." for n, why in sorted(early.items())]

    # combinations: one representative per redundant cluster, nothing that reads the future
    names = [n for n in names if n.removesuffix(sfx) not in {*REDUNDANT_OF, *READS_FUTURE}]
    keep = [i for i, n in enumerate(gross.select(pl.exclude("date")).columns) if n in names]
    G, N = G[:, keep], N[:, keep]
    pos = [n for n in names if summ.filter(pl.col("alpha") == n)["ic_t_nw"][0] > 2]
    L += [
        "",
        "## Combinations (equal weight, in-sample selection where noted)",
        "",
        f"Momentum near-copies are left out ({', '.join(sorted(REDUNDANT_OF))}); "
        f"{sorted(set(REDUNDANT_OF.values()))[0]} represents them.",
        "",
        "| combination | names | Sharpe gross | Sharpe net |",
        "|---|---|---|---|",
        f"| P&L streams, all alphas | {len(names)} | {_combo_sharpe(G):.2f} | {_combo_sharpe(N):.2f} |",
    ]
    if len(pos) >= 2:
        idx = [names.index(n) for n in pos]
        L.append(
            f"| P&L streams, IC t > 2 (selected in-sample) | {len(pos)} | "
            f"{_combo_sharpe(G[:, idx]):.2f} | {_combo_sharpe(N[:, idx]):.2f} |"
        )
    combos = {"all alphas": names}
    if len(pos) >= 2:
        combos["IC t > 2 (selected in-sample)"] = pos
    neutral = _neutral("industry", v)
    for label, members in combos.items():
        ev = signal_combo(members, window, neutral, sfx, "vol" if v == VOL else "rank")
        evaluate.record(ev)
        s = ev.summary
        L.append(
            f"| Signals averaged, {label} | {len(members)} | {_f(s['sharpe_gross'])} | "
            f"{_f(s['sharpe_net'])} (h={s['halflife']:g}, turnover {_f(s['turnover'], 1, True)}, "
            f"model {_f(s['sharpe_net_model'])}, R² {_f(s.get('style_r2'))}, "
            f"resid {_f(s.get('sharpe_resid_net'))}) |"
        )
    L += [
        "",
        "Signal combinations are where trades of different alphas net out, so they show what "
        "breadth buys after costs. Selection by in-sample IC t makes the second rows optimistic.",
        "",
    ]
    from veyra.research import real_leak_run

    L += real_leak_run.report_lines(sorted(REGISTRY))
    out = report_path(window, v)
    out.parent.mkdir(parents=True, exist_ok=True)
    write_text_atomic(out, "\n".join(L))
    views.log_view("library.report", out.name, window, net["date"].min(), net["date"].max())
    return str(out)


def _panel_note(old: set[str], shown: set[str], all_panels: bool) -> list[str]:
    """Report lines on evaluations from another panel (``evaluate.current_panel``)."""
    if all_panels:
        n = len(old & shown)
        return [f"{n} alphas below were last evaluated on another panel (before a data "
                "rebuild), marked (old panel): re-evaluate them.", ""] if n else []  # fmt: skip
    n = len(old - shown)
    return [f"{n} alphas evaluated only on another panel (before a data rebuild) are left out "
            "(`report(all_panels=True)` shows them).", ""] if n else []  # fmt: skip


def report_path(window: str = "ex", v: str | None = None):
    """``reports/alpha_library[_<variant>].md`` for ``is``; ``..._ex.md`` for ``ex``."""
    name = "alpha_library" + (f"_{suffix(v)[1:]}" if v else "") + ("" if window == "is" else
                                                                   f"_{window}")  # fmt: skip
    return LIBRARY_REPORT.with_name(name + ".md")


def _comparison(
    all_summ: pl.DataFrame,
    window: str,
    names: list[str],
    v: str,
    label_a: str,
    label_b: str,
    swap: bool = False,
) -> list[str]:
    """Each alpha in ``names`` against its variant ``v``. Columns show version a then b:
    the variant first (``swap=False``) or the alpha as named first (``swap=True``)."""
    rows = {r["alpha"]: r for r in all_summ.iter_rows(named=True)}
    pairs = [(n + suffix(v), n) for n in names if n + suffix(v) in rows and n in rows]
    if swap:
        pairs = [(n, w) for w, n in pairs]
    if not pairs:
        return []
    a_, b_ = label_a, label_b
    L = [
        "",
        f"## Each alpha: {a_} against {b_}",
        "",
        f"| alpha | IC t, {a_} | IC t, {b_} | SR gross, {a_} | SR gross, {b_} | SR net, {a_} | "
        f"SR net, {b_} | R², {a_} | R², {b_} | P&L corr |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    ga = _load_pnl(window, [a for a, _ in pairs], "gross_best")
    gb = _load_pnl(window, [b for _, b in pairs], "gross_best")
    both = ga.join(gb, on="date", how="inner")
    for a, b in sorted(pairs, key=lambda x: -(rows[x[1]]["sharpe_net"] or -9)):
        ra, rb = rows[a], rows[b]
        c = float(np.corrcoef(both[a].to_numpy(), both[b].to_numpy())[0, 1])
        L.append(
            f"| {b} | {_f(ra['ic_t_nw'], 1)} | {_f(rb['ic_t_nw'], 1)} | {_f(ra['sharpe_gross'])} | "
            f"{_f(rb['sharpe_gross'])} | {_f(ra['sharpe_net'])} | **{_f(rb['sharpe_net'])}** | "
            f"{_f(ra.get('style_r2'))} | {_f(rb.get('style_r2'))} | {c:.2f} |"
        )
    med = []
    for frame in (ga, gb):
        C = np.corrcoef(frame.select(pl.exclude("date")).to_numpy().T)
        med.append(np.median(np.abs(C[np.triu_indices(len(pairs), 1)])))
    L += [
        "",
        f"Median |correlation| between alphas' gross P&L: {med[0]:.2f} {a_}, {med[1]:.2f} {b_}.",
    ]
    return L
