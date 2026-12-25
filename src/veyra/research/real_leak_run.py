"""The look-ahead check on the real data (``real_leak.check``) over the whole library, one or two
alphas of every idea, with the results kept in ``registry/real_leak_checks.parquet``.

``run()`` checks what has no result for its present code yet, so a run that was stopped goes on
where it was, and an edited alpha is checked again (``key``: the alpha's function, the modules of
ours its module imports, ``VERSION``). ``table()`` gives the latest row of each alpha; the library's
report shows the failures (``report_lines``).

The check runs with the columns of the securities that join the universe after the cut emptied as
well (``future_members``). An alpha that changes only then sees nothing of later days but compares
its names with securities picked for what they became: the result is ``FUTURE_MEMBERS``.

An alpha that goes by the calendar (``real_leak.by_calendar``) gets the third cut, in January.

Workers are those of the library's pool: one process, a second when ``START_GB`` are free, none
starts an alpha with less than ``WAIT_GB`` free, and one above ``library.MAX_WORKER_GB`` is
replaced."""

from __future__ import annotations

import functools
import hashlib
import inspect
import json
import logging
import time
import types
from collections.abc import Iterable
from contextlib import suppress
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import polars as pl

from veyra.research import evaluate, library, real_leak, sources
from veyra.research.alphas import REGISTRY, get

log = logging.getLogger(__name__)

VERSION = 3  # bump to check every alpha again (the checker has learnt something)
START_GB, WAIT_GB, STOP_GB = 9.0, 4.2, 3.2
MAX_WAIT = 3600.0  # seconds an alpha waits for memory before it is tried all the same

PASS, FUTURE_MEMBERS = "pass", "future members"
# the worst first: what an alpha with several problems is listed under
KINDS = (real_leak.LOOK_AHEAD, FUTURE_MEMBERS, real_leak.STALE, real_leak.ERROR,
         real_leak.NOT_COVERED, real_leak.NOT_BUILT, real_leak.NO_SCORE)  # fmt: skip
BAD = (real_leak.LOOK_AHEAD, FUTURE_MEMBERS, real_leak.STALE)


def path() -> Path:
    return evaluate.REGISTRY_DIR / "real_leak_checks.parquet"


# --------------------------------------------------------------------------- which code


def key(name: str) -> str:
    """Hash of the alpha's function and of the code it depends on (``sources.code``)."""
    fn = get(name).fn
    f = fn
    while isinstance(f, functools.partial):
        f = f.func
    code = sources.code((getattr(f, "__module__", "") or "",))
    blob = f"{VERSION}|{name}|{evaluate.fn_fingerprint(fn)}|{code}"
    return hashlib.sha1(blob.encode()).hexdigest()[:16]


# --------------------------------------------------------------------------- which alphas


def parts(fn) -> frozenset[str]:
    """What an alpha's function is made of, as far as its code tells without running it: the
    functions of ours it calls (theirs too) and the words among its parameters and constants."""
    out: set[str] = set()
    seen: dict[int, object] = {}  # kept alive: a freed one could hand its id to the next

    def look(v, depth: int) -> None:
        if depth > 8 or id(v) in seen:
            return
        if isinstance(v, str):
            if 1 < len(v) < 60 and " " not in v:
                out.add(v)
            return
        seen[id(v)] = v
        if isinstance(v, functools.partial):
            look([v.func, v.args, v.keywords], depth + 1)
        elif isinstance(v, dict):
            for k, x in list(v.items())[:200]:
                look([k, x], depth + 1)
        elif isinstance(v, list | tuple | set | frozenset):
            for x in (v if isinstance(v, list | tuple) else sorted(v, key=repr))[:200]:
                look(x, depth + 1)
        elif isinstance(v, types.CodeType):
            look(v.co_consts, depth + 1)
        elif isinstance(v, types.FunctionType) and evaluate._ours(v.__module__):
            out.add(f"{v.__module__}.{v.__qualname__}")
            look([v.__code__, v.__defaults__, v.__kwdefaults__], depth + 1)
            for c in v.__closure__ or ():
                with suppress(ValueError):  # an empty cell
                    look(c.cell_contents, depth + 1)
            for k in sorted(real_leak._code_names(v.__code__)):
                g = v.__globals__.get(k)
                if inspect.isfunction(g):
                    look(g, depth + 1)

    look(fn, 0)
    return frozenset(out)


def choose(names: Iterable[str] | None = None, per_idea: int = 2) -> list[list[str]]:
    """The alphas to check, as rounds: first of every idea the one made of the most parts, then
    the one that adds the most parts to those taken (none when no other adds any)."""
    groups: dict[str, list[str]] = {}
    for n in sorted(REGISTRY) if names is None else names:
        groups.setdefault(library.idea_of(n), []).append(n)
    rounds: list[list[str]] = [[] for _ in range(per_idea)]
    for g in groups.values():
        made = {n: parts(get(n).fn) for n in g}
        have: set[str] = set()
        for r in rounds:
            best = max(made, key=lambda n: (len(made[n] - have), -len(n), n))
            if not made[best] - have and r is not rounds[0]:
                break
            r.append(best)
            have |= made.pop(best)
            if not made:
                break
    return rounds


# --------------------------------------------------------------------------- one alpha

_STATE: dict = {}


def _setup():
    if not _STATE:
        from veyra.research import panel, shared_inputs, slots
        from veyra.research.alphas.base import Ctx

        slots.acquire_slot()
        p = panel.cached()
        ctx = Ctx(p, start_row=max(p.index(panel.IS_START) - library.WARMUP, 0), persist=True)
        ctx.max_bytes = shared_inputs.CTX_BYTES
        shared_inputs.enable(ctx)
        _STATE.update(p=p, ctx=ctx, keep=ctx.cached_keys())
    return _STATE["p"], _STATE["ctx"]


def check(a, p, ctx) -> dict:
    """The row of one alpha."""
    info: dict = {}
    t = time.monotonic()
    try:
        with np.errstate(all="ignore"):
            raw = np.asarray(a.fn(p, ctx))
    except Exception as e:  # noqa: BLE001 - it may need a table nobody built: ``check`` says so
        log.info("%s: %s on the full data", a.name, type(e).__name__)
        raw = None
    if "keep" in _STATE:
        ctx.evict(_STATE["keep"])
    probs = real_leak.check(a, p, ctx, raw=raw, future_members=True, info=info,
                            new_year=real_leak.by_calendar(a.fn))  # fmt: skip
    kinds = [(m.kind, str(m)) for m in probs]
    if any(k == real_leak.LOOK_AHEAD for k, _ in kinds):
        days = [np.datetime64(d) for d in info["cuts"]]
        plain = real_leak.check(a, p, ctx, raw=raw, cuts=days, future_members=False)
        if not any(m.kind == real_leak.LOOK_AHEAD for m in plain):
            kinds = [(FUTURE_MEMBERS if k == real_leak.LOOK_AHEAD else k, m) for k, m in kinds]
        else:
            kinds = [(m.kind, str(m)) for m in plain]
    real_leak.forget()
    kind = min((k for k, _ in kinds), key=KINDS.index, default=PASS)
    return {
        "alpha": a.name, "idea": library.idea_of(a.name), "kind": kind,
        "message": "; ".join(m for _, m in kinds), "cuts": info.get("cuts") or [],
        "read": sorted(info.get("read") or {}), "compared": int(info.get("compared") or 0),
        "seconds": round(time.monotonic() - t, 1), "gb": round(library.private_gb(), 2),
    }  # fmt: skip


def _one(n: str) -> tuple[dict | None, str | None, float]:
    """One alpha in a worker process: its row, why there is none, the process's memory in GB."""
    if not _STATE:
        library._same_source()
    end = time.monotonic() + MAX_WAIT
    while library.free_gb() < WAIT_GB and time.monotonic() < end:
        time.sleep(5)
    p, ctx = _setup()
    try:
        row = check(get(n), p, ctx)
    except Exception as e:  # noqa: BLE001 - one alpha must not stop the run
        log.exception("%s failed", n)
        return None, f"{type(e).__name__}: {e}", library.private_gb()
    return row, None, library.private_gb()


# --------------------------------------------------------------------------- the run


def table() -> pl.DataFrame:
    """The latest row of each alpha checked, whatever its code was then (``current``)."""
    if not path().exists():
        return pl.DataFrame(schema={"alpha": pl.String, "idea": pl.String, "kind": pl.String,
                                    "message": pl.String, "key": pl.String, "checked": pl.String})  # fmt: skip
    return pl.read_parquet(path()).unique("alpha", keep="last", maintain_order=True)


def current(t: pl.DataFrame | None = None) -> pl.DataFrame:
    """The rows whose alpha still has the code that was checked."""
    t = table() if t is None else t
    same = [n in REGISTRY and key(n) == k for n, k in t.select("alpha", "key").iter_rows()]
    return t.filter(pl.Series(same, dtype=pl.Boolean))


def run(names: list[str] | None = None, workers: int = 2, again: tuple[str, ...] = ()) -> int:
    """Check ``names`` (default: ``choose()``) that have no result for their present code, and
    those whose result is of a kind in ``again``. Returns how many were checked."""
    from veyra.research import slots

    rounds = choose() if names is None else [list(names)]
    now = current()
    done = set(now.filter(~pl.col("kind").is_in(list(again)))["alpha"])
    count = 0

    def take(n: str, row: dict | None, err: str | None) -> None:
        nonlocal count
        if row is None:
            row = {"alpha": n, "idea": library.idea_of(n), "kind": real_leak.ERROR, "message": err,
                   "cuts": [], "read": [], "compared": 0, "seconds": 0.0, "gb": 0.0}  # fmt: skip
        count += 1
        if row["kind"] != PASS:
            log.warning("%s: %s", n, row["message"])
        row |= {"key": keys[n], "panel": evaluate.current_panel(),
                "checked": datetime.now(UTC).isoformat(timespec="seconds")}  # fmt: skip
        schema = {"cuts": pl.List(pl.String), "read": pl.List(pl.String)}
        with slots.registry_lock():
            path().parent.mkdir(parents=True, exist_ok=True)
            evaluate.append_rows(path(), pl.DataFrame([row], schema_overrides=schema))

    for todo in rounds:
        todo = [n for n in todo if n not in done]
        if not todo:
            continue
        keys = {n: key(n) for n in todo}
        log.info("%d alphas to check on the real data", len(todo))
        library._Pool(todo, _one, (), workers, take, library.MAX_WORKER_GB, "real-data checks",
                      start_gb=START_GB, low_gb=STOP_GB).run()  # fmt: skip
    return count


# --------------------------------------------------------------------------- the report


def report_lines(names: Iterable[str]) -> list[str]:
    """Lines of the library's report: how many ideas pass, and every check that failed."""
    t = table()
    ideas = {library.idea_of(n) for n in names if n in REGISTRY}
    t = t.filter(pl.col("idea").is_in(list(ideas))) if t.height else t
    if t.is_empty():
        return []
    n_ideas, now = t["idea"].n_unique(), set(current(t)["alpha"])
    L = [
        "",
        "## Look-ahead check on the real data",
        "",
        f"{t.height} alphas of {n_ideas} of the {len(ideas)} ideas were run again with nothing "
        "known after a day (`research/real_leak.py`, `veyra alpha leaks`); "
        f"{t.filter(pl.col('kind') == PASS).height} gave the same scores"
        + (f"; {t.height - len(now)} have changed code since and are due again" if t.height > len(now) else "")
        + ". The others:",
        "",
        "| alpha | idea | result | what was found |",
        "|---|---|---|---|",
    ]  # fmt: skip
    rest = sorted(t.filter(pl.col("kind") != PASS).iter_rows(named=True),
                  key=lambda r: (KINDS.index(r["kind"]), r["alpha"]))  # fmt: skip
    for r in rest:
        text = " ".join(str(r["message"]).split()).replace("|", "/")
        L.append(f"| {r['alpha']} | {r['idea']} | {r['kind']}"
                 f"{'' if r['alpha'] in now else ' (older code)'} | {text[:300]} |")  # fmt: skip
    return L + [""]


def summary() -> str:
    """Counts by result, as text."""
    t = table()
    return json.dumps(dict(sorted(t["kind"].value_counts().iter_rows()))) if t.height else "{}"
