"""The round-2 alpha review (``#r2`` tab): every round-2 thesis and expression, as JSON.

Display only: everything comes from what the evaluations already wrote (the trial registry
``runs.parquet`` and the daily P&L files under ``registry/pnl/<window>``), the alpha registry
and the thesis reports in ``docs/alpha_research/reports``. Nothing is evaluated here.

Windows: ``ex`` (exploration, 2012-2021) and ``cf`` (confirmation, 2022-2023), the latter only
where a ``cf`` run already exists. Nothing from the holdout (2024 on) is read or shown:
``check_dates`` refuses any P&L row dated 2024-01-01 or later.

Per thesis (the ``idea`` column, e.g. FC12): its main expression, parsed from its report (the
first ``main ... `r2_...``` mention that belongs to the thesis itself; reports also name other
theses' mains), else inferred (the best styled ``ex`` h0 gross Sharpe among its expressions
with a ``cf`` run). Runners-up are its other expressions with a ``cf`` run. Alphas are judged
on gross Sharpe at h0 (decision 14); net and smoothed figures are shown beside it.

Correlations are of daily ``ex`` gross h0 styled P&L over the *correlation set*: every main and
runner-up, without controls and the two alphas that read the future (``NOT_TRADABLE``).
"""

from __future__ import annotations

import contextlib
import json
import logging
import math
import re
import time
from collections import defaultdict
from datetime import UTC, date, datetime
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config

log = logging.getLogger(__name__)

OUT_DIR = config.DATA_DIR / "dashboard"
SNAPSHOT = OUT_DIR / "r2_snapshot.json"
CORRSET = OUT_DIR / "r2_corrset.npz"  # the correlation set's daily ex gross h0, for lookups
DESCRIPTIONS = OUT_DIR / "r2_descriptions.json"  # name -> [description, horizon]
REPORTS = config.PROJECT_ROOT / "docs" / "alpha_research" / "reports"

WINDOWS = ("ex", "cf")
WINDOW_LABELS = {"ex": "exploration 2012-21", "cf": "confirmation 2022-23"}
HOLDOUT_START = date(2024, 1, 1)
# registered alphas that read the future: shown, never correlated or selected
NOT_TRADABLE = frozenset({
    "r2_ea24_surp_carry_next_window__act",
    "r2_ea24_surp_carry_next_window__act_rx",
})  # fmt: skip
MIN_OVERLAP = 250  # days both alphas have a non-zero P&L, for a correlation

# the recommendation line "- **Main (chosen on `ex`): `r2_...`**" first, then any "main ... `r2_...`"
BOLD_RX = re.compile(r"\*\*Main[^\n]{0,80}?`(r2_[a-z0-9_]+)`")
MAIN_RX = re.compile(r"[Mm]ain[^`]{0,80}`(r2_[a-z0-9_]+)`")
NO_MAIN_RX = re.compile(r"no main expression", re.I)
# fallbacks for reports that name the main another way
LOOSE_RX = re.compile(r"[Mm]ain[^\n]{0,80}?`(r2_[a-z0-9_]+)`")  # "Main (chosen on `ex`): `r2_..`"
SUFFIX_RX = re.compile(r"`(__[a-z0-9_]+)`\**\s*(?:\(main\)|\|[^|\n]*\(main\))")  # `__x` (main)
BASE_RX = re.compile(r"^\|\s*\(main\)\s*\|", re.M)  # a table row "| (main) | ..."
TITLE_RX = re.compile(r"^#\s+(.+)$", re.M)


def _num(x, nd: int = 3) -> float | None:
    if x is None:
        return None
    x = float(x)
    return None if math.isnan(x) or math.isinf(x) else round(x, nd)


def check_dates(dates, what: str) -> None:
    """Refuse anything from the holdout: every P&L date must be before 2024-01-01."""
    if len(dates) == 0:
        return
    last = max(dates)
    if isinstance(last, datetime):
        last = last.date()
    if last >= HOLDOUT_START:
        raise AssertionError(f"{what}: P&L dated {last} is in the holdout (>= {HOLDOUT_START})")


# --------------------------------------------------------------------------- registry rows


def latest_runs(runs: pl.DataFrame, panel: str | None) -> pl.DataFrame:
    """Round-2 rows of ``ex`` and ``cf`` on the current panel, the latest ``created`` per
    (alpha, window, neutral_role, halflife). ``created`` is an ISO string: compared as one."""
    df = runs.filter(pl.col("alpha").str.starts_with("r2_") & pl.col("window").is_in(WINDOWS))
    if panel:
        df = df.filter(pl.col("panel") == panel)
    keys = ["alpha", "window", "neutral_role", "halflife"]
    return (
        df.sort("created")
        .unique(subset=keys, keep="last", maintain_order=True)
        .with_columns(pl.col("sharpe_gross", "sharpe_net", "turnover").fill_nan(None))
    )


def metrics(runs: pl.DataFrame) -> dict[tuple[str, str], dict]:
    """(alpha, window) -> the measures shown: styled (headline) and plain (other) gross at h0,
    the styled best-gross and best-net half-lives with their Sharpes, styled net at h0,
    turnover at h0 and the rank-IC t-stat."""
    h0 = pl.col("halflife") == 0
    by = runs.group_by("alpha", "window", "neutral_role").agg(
        pl.col("sharpe_gross").filter(h0).first().alias("g0"),
        pl.col("sharpe_net").filter(h0).first().alias("n0"),
        pl.col("turnover").filter(h0).first().alias("to"),
        pl.col("sharpe_gross").max().alias("gb"),
        pl.col("halflife").filter(pl.col("sharpe_gross").is_not_null())
        .sort_by(pl.col("sharpe_gross").filter(pl.col("sharpe_gross").is_not_null()))
        .last().alias("gbh"),
        pl.col("sharpe_net").max().alias("nb"),
        pl.col("halflife").filter(pl.col("sharpe_net").is_not_null())
        .sort_by(pl.col("sharpe_net").filter(pl.col("sharpe_net").is_not_null()))
        .last().alias("nbh"),
        pl.col("ic_t_nw").first().alias("ict"),
        pl.col("ic_mean").first().alias("ic"),
        pl.col("neutral").first(),
        pl.col("family").first(),
        pl.col("idea").first(),
    )  # fmt: skip
    out: dict[tuple[str, str], dict] = {}
    for r in by.iter_rows(named=True):
        m = out.setdefault((r["alpha"], r["window"]), {"family": r["family"], "idea": r["idea"]})
        if r["neutral_role"] == "headline":  # styled for every r2 alpha (no style theses)
            m.update(
                g0s=_num(r["g0"]), n0=_num(r["n0"]), to=_num(r["to"], 4), gb=_num(r["gb"]),
                gbh=_num(r["gbh"], 0), nb=_num(r["nb"]), nbh=_num(r["nbh"], 0),
                ict=_num(r["ict"], 2), ic=_num(r["ic"], 5), neutral=r["neutral"],
            )  # fmt: skip
        else:
            m.update(g0p=_num(r["g0"]), nbhp=_num(r["nbh"], 0), neutral_p=r["neutral"])
    return out


# --------------------------------------------------------------------------- reports


def read_reports(root: Path = REPORTS) -> dict[str, dict]:
    """Thesis id -> its report: catalogue cluster (the folder), path, title and text."""
    out = {}
    for f in sorted(root.glob("*/*.md")):
        text = f.read_text(encoding="utf-8")
        m = TITLE_RX.search(text)
        title = m.group(1).strip() if m else ""
        # "AL1 · `fda_decision_reaction_drift`: the reaction ..." -> the part after the colon
        short = title.split(": ", 1)[1] if ": " in title else title
        out[f.stem] = {"cluster": f.parent.name, "path": f, "title": short.strip(), "text": text}
    return out


def parse_main(text: str, belongs) -> str | None:
    """The main expression a report names: the first ``**Main ... `r2_x``` recommendation line
    whose alpha ``belongs`` to the thesis; else the first ``main ... `r2_x``` mention that does;
    else ``Main ...: `r2_x``` past other backticks; else a table row marking `` `__suffix` `` or
    the base expression as "(main)". None when the report says it has no main expression yet. ``belongs(name)`` says whether
    an alpha is the thesis's own (and evaluated); suffix and base rows need its base name, the
    thesis's expression without ``__``, which ``belongs`` resolves through ``base``."""
    if NO_MAIN_RX.search(text):
        return None
    for rx in (BOLD_RX, MAIN_RX, LOOSE_RX):
        for m in rx.finditer(text):
            if belongs(m.group(1)):
                return m.group(1)
    base = getattr(belongs, "base", None)
    if base:
        for m in SUFFIX_RX.finditer(text):
            if belongs(base + m.group(1)):
                return base + m.group(1)
        if BASE_RX.search(text) and belongs(base):
            return base
    return None


def role_of(name: str, main: str | None, has_cf: bool) -> str:
    if name in NOT_TRADABLE:
        return "not tradable"
    if "ctrl" in name:
        return "control"
    if name == main:
        return "main"
    if has_cf:
        return "runner-up"
    return "other"


# --------------------------------------------------------------------------- P&L


def pnl_path(pnl_dir: Path, window: str, name: str) -> Path:
    return pnl_dir / window / f"{name}.parquet"


def read_pnl(path: Path, columns: list[str]) -> pl.DataFrame:
    """The requested columns of one P&L file (those present), float32, holdout refused."""
    schema = pl.read_parquet_schema(path)
    cols = ["date", *[c for c in columns if c in schema and c != "date"]]
    df = pl.read_parquet(path, columns=cols).sort("date")
    check_dates(df["date"].to_list()[-1:], path.name)
    return df.with_columns(pl.exclude("date").cast(pl.Float32))


def corr_matrix(X: np.ndarray, min_overlap: int = MIN_OVERLAP) -> np.ndarray:
    """Pairwise-complete correlation of the columns of ``X`` (T, N; NaN = no value), NaN where
    the two have fewer than ``min_overlap`` days on which both are non-zero."""
    X = np.asarray(X, dtype=np.float64)
    M = np.isfinite(X).astype(np.float64)
    X0 = np.where(M > 0, X, 0.0)
    n = M.T @ M
    sx = X0.T @ M  # [i, j]: sum of x_i over the days both i and j have a value
    sxx = (X0 * X0).T @ M
    sxy = X0.T @ X0
    with np.errstate(invalid="ignore", divide="ignore"):
        vi = n * sxx - sx * sx  # n times the variance of x_i over the shared days
        C = (n * sxy - sx * sx.T) / np.sqrt(vi * vi.T)
    NZ = (X0 != 0).astype(np.float64)
    active = NZ.T @ NZ
    C[(active < min_overlap) | ~np.isfinite(C)] = np.nan
    np.fill_diagonal(C, np.where(np.diag(active) >= min_overlap, 1.0, np.nan))
    return np.clip(C, -1.0, 1.0)


def corr_with(x: np.ndarray, X: np.ndarray, min_overlap: int = MIN_OVERLAP) -> np.ndarray:
    """Correlation of one series ``x`` (T,) with each column of ``X`` (T, N), like
    ``corr_matrix``."""
    x = np.asarray(x, np.float64)[:, None]
    X = np.asarray(X, np.float64)
    both = np.isfinite(x) & np.isfinite(X)
    a, b = np.where(both, x, 0.0), np.where(both, X, 0.0)
    n = both.sum(0)
    with np.errstate(invalid="ignore", divide="ignore"):
        ma, mb = a.sum(0) / n, b.sum(0) / n
        cov = (a * b).sum(0) / n - ma * mb
        va, vb = (a * a).sum(0) / n - ma**2, (b * b).sum(0) / n - mb**2
        c = cov / np.sqrt(va * vb)
    nz = ((a != 0) & (b != 0)).sum(0)
    c[(nz < min_overlap) | ~np.isfinite(c)] = np.nan
    return np.clip(c, -1.0, 1.0)


def cluster_order(C: np.ndarray) -> list[int]:
    """Leaf order of an average-linkage clustering on 1 - corr (a missing correlation counts
    as 0), so that alphas that move together sit together."""
    n = C.shape[0]
    if n < 3:
        return list(range(n))
    D = 1.0 - np.nan_to_num(C, nan=0.0)
    D = (D + D.T) / 2
    np.fill_diagonal(D, 0.0)
    D = np.clip(D, 0.0, 2.0)
    try:
        from scipy.cluster.hierarchy import leaves_list, linkage, optimal_leaf_ordering
        from scipy.spatial.distance import squareform

        y = squareform(D, checks=False)
        Z = linkage(y, method="average")
        with contextlib.suppress(Exception):  # the finer ordering is cosmetic
            Z = optimal_leaf_ordering(Z, y)
        return [int(i) for i in leaves_list(Z)]
    except ImportError:  # greedy: always step to the nearest unvisited alpha
        left, order = set(range(1, n)), [0]
        while left:
            nxt = min(left, key=lambda j: D[order[-1], j])
            order.append(nxt)
            left.remove(nxt)
        return order


def _monthly(df: pl.DataFrame, col: str, start: float) -> tuple[list[str], list[float], float]:
    """Month-end cumulative sums of ``col`` starting at ``start``."""
    d = df.select(
        "date", pl.col(col).fill_nan(0.0).fill_null(0.0).cast(pl.Float64).cum_sum().alias("c")
    )
    m = (
        d.group_by(pl.col("date").dt.strftime("%Y-%m").alias("m"), maintain_order=True)
        .agg(pl.col("c").last())
        .sort("m")
    )
    vals = (m["c"] + start).to_list()
    return m["m"].to_list(), vals, (vals[-1] if vals else start)


# --------------------------------------------------------------------------- registry


def _registry() -> tuple[dict, str | None]:
    """name -> {idea, family, description, horizon}, and an error if the library would not
    import (other modules may be half-edited); the page then lacks descriptions only."""
    try:
        import veyra.research.alphas  # noqa: F401 - registers the library
        from veyra.research.alphas.base import REGISTRY
    except Exception as e:  # noqa: BLE001 - shown on the page
        log.warning("r2 dashboard: alpha library did not import: %r", e)
        return {}, repr(e)[:300]
    return {
        n: {"idea": a.idea, "family": a.family, "description": a.description,
            "horizon": a.horizon}
        for n, a in REGISTRY.items() if n.startswith("r2_")
    }, None  # fmt: skip


# --------------------------------------------------------------------------- build


def build(
    runs_path: Path | None = None,
    pnl_dir: Path | None = None,
    reports_dir: Path = REPORTS,
    registry: dict | None = None,
    panel: str | None = None,
    out: Path | None = None,
    corrset_out: Path | None = None,
) -> dict:
    """Build the round-2 snapshot (and the correlation set's daily P&L for lookups) and write
    them. The arguments default to the real registry; tests pass small ones."""
    t0 = time.perf_counter()
    notes: list[str] = []
    if runs_path is None or pnl_dir is None or panel is None:
        from veyra.research import evaluate

        runs_path = runs_path or evaluate.RUNS_PATH
        pnl_dir = pnl_dir or evaluate.REGISTRY_DIR / "pnl"
        panel = panel if panel is not None else evaluate.current_panel()
    out = out or SNAPSHOT
    corrset_out = corrset_out or CORRSET
    if registry is None:
        registry, err = _registry()
        if err:
            notes.append(f"The alpha library did not import ({err}): descriptions missing.")

    runs = latest_runs(pl.read_parquet(runs_path), panel)
    met = metrics(runs)
    ex_names = sorted({a for a, w in met if w == "ex"})
    cf_names = {a for a, w in met if w == "cf"}
    idea_of = {a: met[(a, "ex")]["idea"] for a in ex_names}
    family_of = {a: met[(a, "ex")]["family"] for a in ex_names}
    for n, r in registry.items():
        idea_of.setdefault(n, r["idea"])

    reports = read_reports(reports_dir)
    by_thesis: dict[str, list[str]] = defaultdict(list)
    for a in ex_names:
        by_thesis[idea_of[a]].append(a)
    n_registered: dict[str, int] = defaultdict(int)
    for r in registry.values():
        n_registered[r["idea"]] += 1
    cluster_of_family = {}
    for t, rep in reports.items():
        for a in by_thesis.get(t, []):
            cluster_of_family.setdefault(family_of[a], rep["cluster"])

    # ---- mains and roles
    theses, role = [], {}
    for t in sorted(set(by_thesis) | set(reports), key=_thesis_key):
        names = by_thesis.get(t, [])
        exset = set(names)
        bases = [a for a in names if "__" not in a]

        def belongs(a: str, _t=t, _ex=exset) -> bool:
            return a in _ex and idea_of.get(a) == _t

        belongs.base = bases[0] if len(bases) == 1 else None
        rep = reports.get(t)
        main = parse_main(rep["text"], belongs) if rep else None
        if main and ("ctrl" in main or main in NOT_TRADABLE):
            main = None
        inferred = main is None
        if inferred and names:
            pool = [a for a in names if "ctrl" not in a and a not in NOT_TRADABLE]
            with_cf = [a for a in pool if a in cf_names]
            cand = with_cf or pool
            cand = [a for a in cand if met[(a, "ex")].get("g0s") is not None] or cand
            main = max(cand, key=lambda a: met[(a, "ex")].get("g0s") or -99) if cand else None
        if not names:
            notes.append(f"{t}: a report but no ex evaluation on the current panel.")
            continue
        for a in names:
            role[a] = role_of(a, main, a in cf_names)
        fam = family_of[names[0]]
        theses.append({
            "id": t, "family": fam,
            "cluster": rep["cluster"] if rep else cluster_of_family.get(fam, ""),
            "title": rep["title"] if rep else (registry.get(main, {}).get("description") or ""),
            "main": main, "inferred": inferred, "has_report": rep is not None,
            "report": str(rep["path"].relative_to(config.PROJECT_ROOT)).replace("\\", "/")
            if rep and rep["path"].is_relative_to(config.PROJECT_ROOT) else
            (rep["path"].name if rep else None),
            "n_registered": n_registered.get(t) or None, "n_ex": len(names),
            "n_cf": sum(a in cf_names for a in names),
            "main_description": registry.get(main, {}).get("description"),
            "horizon": registry.get(main, {}).get("horizon"),
        })  # fmt: skip

    # ---- alpha rows
    cols = ["name", "thesis", "family", "role", "g0s", "g0p", "gb", "gbh", "n0", "nb", "nbh",
            "to", "ict", "cf_g0s", "cf_g0p", "cf_n0", "cf_to", "cf_gb", "cf_gbh"]  # fmt: skip
    rows = []
    for a in ex_names:
        e, c = met[(a, "ex")], met.get((a, "cf"), {})
        rows.append([
            a, idea_of[a], family_of[a], role[a], e.get("g0s"), e.get("g0p"), e.get("gb"),
            e.get("gbh"), e.get("n0"), e.get("nb"), e.get("nbh"), e.get("to"), e.get("ict"),
            c.get("g0s"), c.get("g0p"), c.get("n0"), c.get("to"), c.get("gb"), c.get("gbh"),
        ])  # fmt: skip
    if not_reg := [a for a in ex_names if registry and a not in registry]:
        notes.append(f"{len(not_reg)} evaluated alphas are not registered (renamed or removed): "
                     + ", ".join(not_reg[:5]) + (" ..." if len(not_reg) > 5 else ""))  # fmt: skip

    # ---- the correlation set and sparklines
    cset = [a for a in ex_names if role[a] in ("main", "runner-up")]
    missing = {"ex": [], "cf": []}
    series, dates_all = {}, set()
    spark = {}
    for a in cset:
        p = pnl_path(pnl_dir, "ex", a)
        if not p.exists():
            missing["ex"].append(a)
            continue
        df = read_pnl(p, ["gross_h0"])
        series[a] = df
        dates_all.update(df["date"].to_list())
        if role[a] == "main":
            m, v, last = _monthly(df, "gross_h0", 0.0)
            cm, cv = [], []
            if a in cf_names:
                pc = pnl_path(pnl_dir, "cf", a)
                if pc.exists():
                    cm, cv, _ = _monthly(read_pnl(pc, ["gross_h0"]), "gross_h0", last)
                else:
                    missing["cf"].append(a)
            spark[a] = {"m": m + cm, "v": [round(x, 4) for x in v + cv], "n_ex": len(m)}
    dates = sorted(dates_all)
    check_dates(dates, "correlation set")
    names = [a for a in cset if a in series]
    pos = {d: i for i, d in enumerate(dates)}
    X = np.full((len(dates), len(names)), np.nan, dtype=np.float32)
    for j, a in enumerate(names):
        df = series.pop(a)
        X[[pos[d] for d in df["date"].to_list()], j] = df["gross_h0"].to_numpy()
    C = corr_matrix(X) if names else np.zeros((0, 0))
    order_all = cluster_order(C) if names else []
    main_idx = [i for i, a in enumerate(names) if role[a] == "main"]
    Cm = C[np.ix_(main_idx, main_idx)] if main_idx else np.zeros((0, 0))
    order_mains = [main_idx[i] for i in cluster_order(Cm)] if main_idx else []
    corrset_out.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        corrset_out, names=np.array(names), X=X,
        dates=np.array([d.isoformat() for d in dates]),
    )  # fmt: skip

    for t in theses:
        if t["main"] and not pnl_path(pnl_dir, "ex", t["main"]).exists():
            missing["ex"].append(t["main"])
    desc = {a: [registry[a]["description"], registry[a]["horizon"]] for a in ex_names
            if a in registry}  # fmt: skip
    (corrset_out.parent / DESCRIPTIONS.name).write_text(json.dumps(desc), encoding="utf-8")
    snap = {
        "built": datetime.now(UTC).isoformat(timespec="seconds"),
        "panel": panel,
        "windows": {"ex": ["2012-01-01", "2021-12-31"], "cf": ["2022-01-01", "2023-12-31"]},
        "window_labels": WINDOW_LABELS,
        "families": {f: cluster_of_family.get(f, "") for f in sorted(set(family_of.values()))},
        "theses": theses,
        "alphas": {"cols": cols, "rows": rows},
        "spark": spark,
        "corr": {
            "names": names,
            # correlation x 100, rounded; null where fewer than MIN_OVERLAP shared active days
            "values": [None if not np.isfinite(v) else int(round(100 * v)) for v in C.ravel()],
            "order_all": order_all,
            "order_mains": order_mains,
            "min_overlap": MIN_OVERLAP,
        },
        "not_tradable": sorted(NOT_TRADABLE),
        "settings": _settings(),
        "missing_pnl": {w: sorted(set(v)) for w, v in missing.items()},
        "notes": notes,
        "build_seconds": None,
    }
    snap["build_seconds"] = round(time.perf_counter() - t0, 1)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(json.dumps(snap, separators=(",", ":")), encoding="utf-8")
    tmp.replace(out)
    _cache.clear()
    return snap


def _settings() -> dict:
    """The cost settings behind the net Sharpes, for the page's notes."""
    try:
        from veyra.research import backtest, evaluate

        return {"cost_bps": evaluate.COST_BPS, "borrow_bps": backtest.BORROW_BPS}
    except Exception:  # noqa: BLE001 - the note falls back to a generic line
        return {}


def _thesis_key(t: str) -> tuple:
    m = re.match(r"([A-Z]+)(\d+)", t)
    return (m.group(1), int(m.group(2))) if m else (t, 0)


_cache: dict = {}


def load(rebuild: bool = False) -> dict:
    if rebuild or not SNAPSHOT.exists():
        return build()
    if "snap" not in _cache or _cache.get("mtime") != SNAPSHOT.stat().st_mtime_ns:
        _cache.clear()
        _cache["snap"] = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
        _cache["mtime"] = SNAPSHOT.stat().st_mtime_ns
    return _cache["snap"]


def raw_snapshot() -> bytes:
    """The snapshot file as written (the server sends it as is)."""
    if not SNAPSHOT.exists():
        build()
    return SNAPSHOT.read_bytes()


# --------------------------------------------------------------------------- on demand

NAME_RX = re.compile(r"^r2_[a-z0-9_]{1,160}$")


def _index() -> dict:
    """Name -> alpha row (as a dict) and thesis id -> thesis, from the snapshot."""
    snap = load()
    if _cache.get("index_of") is not snap:
        cols = snap["alphas"]["cols"]
        _cache["alphas"] = {r[0]: dict(zip(cols, r, strict=True)) for r in snap["alphas"]["rows"]}
        _cache["theses"] = {t["id"]: t for t in snap["theses"]}
        _cache["index_of"] = snap
    return _cache


def _descriptions() -> dict:
    if "desc" not in _cache:
        _cache["desc"] = (
            json.loads(DESCRIPTIONS.read_text(encoding="utf-8")) if DESCRIPTIONS.exists() else {}
        )
    return _cache["desc"]


def _corrset():
    if "corrset" not in _cache:
        z = np.load(CORRSET, allow_pickle=False)
        _cache["corrset"] = (list(z["names"]), z["dates"], z["X"])
    return _cache["corrset"]


def _weekly(df: pl.DataFrame, cols: list[str], start: dict[str, float]) -> dict:
    """Cumulative sums of ``cols`` (each from ``start[col]``), sampled at each week's last day,
    and the window's annualised Sharpe of each daily column."""
    cum = df.select(
        "date",
        *[(pl.col(c).fill_nan(0.0).fill_null(0.0).cast(pl.Float64).cum_sum()
           + start.get(c, 0.0)).alias(c) for c in cols],
    )  # fmt: skip
    wk = (
        cum.group_by(pl.col("date").dt.truncate("1w").alias("w"), maintain_order=True)
        .agg(pl.all().last())
        .sort("date")
    )
    sharpe = {}
    for c in cols:
        x = df[c].cast(pl.Float64).drop_nulls().drop_nans().to_numpy()
        sd = x.std(ddof=1) if x.size > 1 else 0.0
        sharpe[c] = _num(x.mean() / sd * math.sqrt(252)) if sd > 0 else None
    return {
        "dates": [d.isoformat() for d in wk["date"].to_list()],
        "series": {c: [round(v, 5) for v in wk[c].to_list()] for c in cols},
        "sharpe": sharpe,
    }


def pnl_payload(name: str, pnl_dir: Path | None = None) -> dict | None:
    """Weekly cumulative P&L of one alpha for both windows (cf continues from the end of ex):
    gross h0 styled, net h0 styled, styled net at the ex best-net half-life, and plain gross
    at plain's best-net half-life (the P&L files keep plain at that half-life only). Plus its
    10 most and least correlated alphas of the correlation set. None for an unknown name."""
    if not NAME_RX.match(name or ""):
        return None
    idx = _index()
    row = idx["alphas"].get(name)
    if row is None:
        return None
    if pnl_dir is None:
        from veyra.research import evaluate

        pnl_dir = evaluate.REGISTRY_DIR / "pnl"
    nbh = int(row["nbh"]) if row.get("nbh") is not None else 0
    # series -> P&L column (two series share net_h0 when the best net half-life is 0)
    keys = {"gross_h0": "gross_h0", "net_h0": "net_h0", "net_best_ex": f"net_h{nbh}",
            "plain_gross": "plain_gross_best"}  # fmt: skip
    out = {"name": name, "row": row, "nbh": nbh, "windows": {}}
    start: dict[str, float] = {}
    daily_ex = None
    for w in WINDOWS:
        p = pnl_path(pnl_dir, w, name)
        if not p.exists():
            continue
        df = read_pnl(p, list(dict.fromkeys(keys.values())))
        df = df.select("date", *[pl.col(c).alias(k) for k, c in keys.items() if c in df.columns])
        cols = [k for k in keys if k in df.columns]
        if w == "ex":
            daily_ex = df.select("date", "gross_h0") if "gross_h0" in df.columns else None
        wk = _weekly(df, cols, start)
        out["windows"][w] = wk
        start = {c: wk["series"][c][-1] for c in cols if wk["series"][c]}
    out["description"], out["horizon"] = _descriptions().get(name) or (None, None)
    out["related"] = related(name, daily_ex)
    return out


def related(name: str, daily: pl.DataFrame | None, k: int = 10) -> dict:
    """The ``k`` most and least correlated alphas of the correlation set with ``name``'s daily
    ex gross h0 P&L (itself left out)."""
    if daily is None or not CORRSET.exists():
        return {"top": [], "bottom": []}
    names, dates, X = _corrset()
    pos = {d: i for i, d in enumerate(dates.tolist())}
    x = np.full(X.shape[0], np.nan)
    for d, v in zip(daily["date"].to_list(), daily["gross_h0"].to_list(), strict=True):
        i = pos.get(d.isoformat())
        if i is not None:
            x[i] = v
    c = corr_with(x, X)
    idx = _index()
    items = [
        {"name": n, "thesis": idx["alphas"].get(n, {}).get("thesis"),
         "role": idx["alphas"].get(n, {}).get("role"), "corr": _num(v, 3)}
        for n, v in zip(names, c, strict=True) if n != name and np.isfinite(v)
    ]  # fmt: skip
    items.sort(key=lambda r: r["corr"], reverse=True)
    return {"top": items[:k], "bottom": items[::-1][:k]}


def report_text(thesis: str) -> str | None:
    """The markdown report of a thesis in the snapshot, or None."""
    t = _index()["theses"].get(thesis)
    if not t or not t.get("report"):
        return None
    p = (config.PROJECT_ROOT / t["report"]).resolve()
    if REPORTS.resolve() not in p.parents or p.suffix != ".md" or not p.is_file():
        return None
    return p.read_text(encoding="utf-8")
