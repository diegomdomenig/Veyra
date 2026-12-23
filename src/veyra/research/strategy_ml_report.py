"""Report of the strategy-1 settings search (``strategy_ml``):
``reports/strategies/strategy1_search.md``, from the results parquet alone.

Every number is over the in-sample walk-forward test years (2016-2023 by default) unless a
table is by year. "best h" is the half-life of the library book with the best Sharpe over
those years (gross or net, as named). The grid tables show each XGBoost grid point's value
and, in brackets, its **neighbourhood average**: the mean over the point and the grid points
one step away along one setting, so a lone peak stands out against a plateau. Which region
to take is a judgement for the reader: no rule picks it here.
"""

from __future__ import annotations

import json
import re
from itertools import product
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import evaluate
from veyra.research import panel as P
from veyra.research import strategy_ml as sm

REPORT = config.REPORTS_DIR / "strategies" / "strategy1_search.md"
METRICS = {"sr_net_best": "SR net (best h)", "sr_gross_h0": "SR gross h0",
           "ic_t": "IC t-stat"}  # fmt: skip
TOP = 3


def _f(x, nd: int = 2) -> str:
    return "-" if x is None or not np.isfinite(x) else f"{x:.{nd}f}"


def _best(lib: pl.DataFrame, col: str, prefix: str, extra: tuple[str, ...] = ()) -> pl.DataFrame:
    """Per label, the library book with the best ``col``: its half-life and values."""
    return (lib.with_columns(pl.col(col).fill_nan(None)).sort(col, descending=True, nulls_last=True)
            .group_by("label", maintain_order=True).first()
            .select("label", pl.col("halflife").alias(f"h_{prefix}"),
                    pl.col(col).alias(f"{col}_best"), *extra))  # fmt: skip


def _search(s: sm.Spec) -> str:
    """What a grid of settings is searched on: points are compared within one search only."""
    return (f"target {s.target_neutral}, features {s.features_tag()}, sample {s.sample:g}, "
            f"tested from {s.first_test_year}")  # fmt: skip


def summary(df: pl.DataFrame) -> pl.DataFrame:
    """One row per setting over the in-sample test years, with its settings as columns."""
    is_ = df.filter(pl.col("period") == "is")
    lib = is_.filter(pl.col("book").str.starts_with("lib_h"))
    ic = is_.filter(pl.col("book") == "ic").select("label", "ic_mean", "ic_t")
    h0 = lib.filter(pl.col("book") == "lib_h0").select(
        "label", pl.col("sr_gross").alias("sr_gross_h0"), pl.col("sr_net").alias("sr_net_h0")
    )
    meta = df.unique("label", keep="first").select("label", "model", "horizon", "seed", "spec")
    out = (meta.join(ic, on="label", how="left").join(h0, on="label", how="left")
           .join(_best(lib, "sr_gross", "gross"), on="label", how="left")
           .join(_best(lib, "sr_net", "net", ("turnover", "cost_ann", "names")), on="label",
                 how="left"))  # fmt: skip
    specs = [sm.Spec.from_json(s) for s in out["spec"]]
    params = [s.settings for s in specs]
    keys = sorted({k for p in params for k in p})
    return out.with_columns(
        [pl.Series(k, [p.get(k) for p in params], dtype=pl.Float64) for k in keys]
        + [pl.col("label").str.replace(r"_s\d+$", "").alias("setting"),
           pl.Series("search", [_search(s) for s in specs], dtype=pl.String)]
    )  # fmt: skip


def neighbourhood(grid: pl.DataFrame, axes: list[str], col: str) -> np.ndarray:
    """Mean of ``col`` over each row's point and its grid neighbours (one step along one of
    ``axes``, the others equal)."""
    levels = {a: sorted(set(grid[a].to_list())) for a in axes}
    idx = {tuple(levels[a].index(v) for a, v in zip(axes, r, strict=True)): i
           for i, r in enumerate(grid.select(axes).iter_rows())}  # fmt: skip
    if len(idx) != grid.height:
        raise ValueError(f"{grid.height - len(idx)} grid points occur twice: several searches")
    vals = grid[col].to_numpy()
    out = np.full(len(vals), np.nan)
    for pos, i in idx.items():
        near = [i]
        for j in range(len(axes)):
            for step in (-1, 1):
                q = list(pos)
                q[j] += step
                if tuple(q) in idx:
                    near.append(idx[tuple(q)])
        out[i] = np.nanmean(vals[near])
    return out


def _grid(summ: pl.DataFrame, horizon: int) -> pl.DataFrame:
    """Seed-0 XGBoost points of the coarse grid at ``horizon`` (other settings at the
    centre), with the neighbourhood average of every metric. ``summ``: one search only."""
    axes = list(sm.XGB_COARSE)
    others = {k: v for k, v in sm.XGB_CENTRE.items() if k not in axes}
    g = summ.filter((pl.col("model") == "xgb") & (pl.col("horizon") == horizon)
                    & (pl.col("seed") == 0))  # fmt: skip
    for k, v in others.items():
        g = g.filter(pl.col(k) == v)
    if g.is_empty():
        return g
    return g.with_columns([pl.Series(f"{m}_nb", neighbourhood(g, axes, m)) for m in METRICS])


def _grid_table(g: pl.DataFrame, metric: str) -> list[str]:
    a, b, c = sm.XGB_COARSE
    cs = sorted(set(g[c].to_list()))
    L = [f"| {a} / {b} | " + " | ".join(f"{c} {v:g}" for v in cs) + " |",
         "|---" * (len(cs) + 1) + "|"]  # fmt: skip
    for (va, vb), part in g.sort(a, b).group_by([a, b], maintain_order=True):
        cells = []
        for v in cs:
            r = part.filter(pl.col(c) == v)
            cells.append("-" if r.is_empty() else
                         f"{_f(r[metric][0])} ({_f(r[f'{metric}_nb'][0])})")  # fmt: skip
        L.append(f"| {va:g} / {vb:g} | " + " | ".join(cells) + " |")
    return L


def _summary_table(rows: pl.DataFrame) -> list[str]:
    L = ["| setting | IC mean | IC t | SR gross h0 | SR gross best (h) | SR net best (h) | "
         "turnover | cost/yr | names |", "|---|---|---|---|---|---|---|---|---|"]  # fmt: skip
    for r in rows.iter_rows(named=True):
        L.append(f"| {r['label']} | {_f(100 * r['ic_mean'], 2)}% | {_f(r['ic_t'])} | "
                 f"{_f(r['sr_gross_h0'])} | {_f(r['sr_gross_best'])} ({_f(r['h_gross'], 0)}) | "
                 f"**{_f(r['sr_net_best'])}** ({_f(r['h_net'], 0)}) | "
                 f"{_f(100 * r['turnover'], 1)}% | {_f(100 * r['cost_ann'], 1)}% | "
                 f"{_f(r['names'], 0)} |")  # fmt: skip
    return L


def _by_year(df: pl.DataFrame, summ: pl.DataFrame, labels: list[str]) -> list[str]:
    """Per year: IC mean, SR gross h0 and SR net at the in-sample best-net half-life."""
    L = ["| year | " + " | ".join(f"{lab}: IC / gross h0 / net" for lab in labels) + " |",
         "|---" * (len(labels) + 1) + "|"]  # fmt: skip
    yrs = df.filter(pl.col("period").str.contains(r"^\d{4}$"))
    cells: dict[str, dict[str, str]] = {}
    for lab in labels:
        hn = summ.filter(pl.col("label") == lab)["h_net"][0]
        part = yrs.filter(pl.col("label") == lab)
        for y in sorted(set(part["period"].to_list())):
            p = part.filter(pl.col("period") == y)
            ic = p.filter(pl.col("book") == "ic")["ic_mean"]
            g0 = p.filter(pl.col("book") == "lib_h0")["sr_gross"]
            nb = p.filter(pl.col("book") == f"lib_h{hn:g}")["sr_net"]
            cells.setdefault(y, {})[lab] = (
                f"{_f(100 * ic[0]) if len(ic) else '-'}% / {_f(g0[0]) if len(g0) else '-'} / "
                f"{_f(nb[0]) if len(nb) else '-'}")  # fmt: skip
    for y in sorted(cells):
        L.append(f"| {y} | " + " | ".join(cells[y].get(lab, "-") for lab in labels) + " |")
    return L


def _smoothing(df: pl.DataFrame, labels: list[str]) -> list[str]:
    L = ["| setting | h | SR gross | SR net | turnover | cost/yr | borrow/yr | names |",
         "|---|---|---|---|---|---|---|---|"]  # fmt: skip
    rows = df.filter((pl.col("period") == "is") & pl.col("book").str.starts_with("lib_h")
                     & pl.col("label").is_in(labels)).sort("label", "halflife")  # fmt: skip
    for r in rows.iter_rows(named=True):
        L.append(f"| {r['label']} | {r['halflife']:g} | {_f(r['sr_gross'])} | {_f(r['sr_net'])} | "
                 f"{100 * r['turnover']:.1f}% | {100 * r['cost_ann']:.1f}% | "
                 f"{100 * r['borrow_ann']:.2f}% | {r['names']:.0f} |")  # fmt: skip
    return L


def _optimiser(df: pl.DataFrame) -> list[str]:
    rows = df.filter((pl.col("period") == "is") & pl.col("book").str.starts_with("opt_k"))
    if rows.is_empty():
        return ["No optimiser runs yet (`strategy_ml optimise --labels ...`)."]
    L = ["| setting | kappa | SR gross | **SR net** | turnover | holding days | cost/yr | "
         "borrow/yr | names |", "|---|---|---|---|---|---|---|---|---|"]  # fmt: skip
    for r in rows.sort("label", "kappa").iter_rows(named=True):
        hold = 2.0 / r["turnover"] if r["turnover"] > 0 else float("nan")
        L.append(f"| {r['label']} | {r['kappa']:g} | {_f(r['sr_gross'])} | **{_f(r['sr_net'])}** "
                 f"| {100 * r['turnover']:.1f}% | {_f(hold, 0)} | {100 * r['cost_ann']:.1f}% | "
                 f"{100 * r['borrow_ann']:.2f}% | {r['names']:.0f} |")  # fmt: skip
    return L


def _seeds(summ: pl.DataFrame) -> list[str]:
    g = (summ.group_by("setting").agg(pl.len().alias("n"),
                                      *[pl.col(m).mean().alias(f"{m}_mean") for m in METRICS],
                                      *[pl.col(m).std().alias(f"{m}_sd") for m in METRICS],
                                      pl.col("sr_net_best").min().alias("net_min"),
                                      pl.col("sr_net_best").max().alias("net_max"))
         .filter(pl.col("n") > 1).sort("setting"))  # fmt: skip
    if g.is_empty():
        return ["No setting run with more than one seed yet (`strategy_ml seeds --labels ...`)."]
    L = ["| setting | seeds | " + " | ".join(f"{v} mean (sd)" for v in METRICS.values())
         + " | SR net min / max |", "|---" * (len(METRICS) + 3) + "|"]  # fmt: skip
    for r in g.iter_rows(named=True):
        L.append(f"| {r['setting']} | {r['n']} | " + " | ".join(
            f"{_f(r[f'{m}_mean'])} ({_f(r[f'{m}_sd'])})" for m in METRICS)
            + f" | {_f(r['net_min'])} / {_f(r['net_max'])} |")  # fmt: skip
    return L


def _trials() -> list[str]:
    tr = evaluate.trials("is")
    n = 0 if tr.is_empty() else tr.filter(pl.col("alpha").str.starts_with("strategy1_")).height
    return [f"Strategy-1 trials recorded in the registry (window `is`): **{n}**. "
            + evaluate.trial_line("is")]  # fmt: skip


def write(results: Path | None = None, out: Path | None = None) -> Path:
    df = sm.load_results(results)
    if df.is_empty():
        raise FileNotFoundError("no strategy-1 results on the current panel and scores")
    summ = summary(df)
    out = out or REPORT
    first = sorted({json.loads(s)["first_test_year"] for s in summ["spec"]})
    L = [
        "# Strategy 1: settings search (in-sample walk-forward)",
        "",
        f"Features: the owner's alphas (`strategy1_features.md`). Walk-forward from 2012, refit "
        f"each January, test years {first[0]}-{P.IS_END.year}; method and timing in "
        "`veyra/research/strategy_ml.py`. Library books: ranked, industry and style neutral, "
        f"EWMA half-life h, gross 1; net under the cost model at ${sm.AUM / 1e6:.0f}M with "
        "per-name borrow and no new shorts on threshold-list names. "
        + (__doc__ or "").split("\n\n", 1)[1].replace("\n", " ").strip(),
        "",
        *_trials(),
        "",
        "## Baselines and the XGBoost centre",
        "",
    ]
    base = summ.filter(pl.col("model").is_in(["ew", "linear", "lgbm"]) | (
        (pl.col("model") == "xgb") & pl.all_horizontal(
            [pl.col(k) == v for k, v in sm.XGB_CENTRE.items() if k in summ.columns]))
    ).sort("horizon", "model", "seed")  # fmt: skip
    L += _summary_table(base)
    tops: list[str] = []
    searches = sorted(set(summ["search"].to_list()))
    for H, search in product(sorted(set(summ["horizon"].to_list())), searches):
        one = summ.filter(pl.col("search") == search)
        g = _grid(one, H)
        if g.is_empty():
            continue
        which = f": {search}" if len(searches) > 1 else ""
        L += ["", f"## XGBoost coarse grid, horizon {H} (seed 0){which}", ""]
        for m, name in METRICS.items():
            L += [f"**{name}**: value (neighbourhood average)", "", *_grid_table(g, m), ""]
        oat = one.filter((pl.col("model") == "xgb") & (pl.col("horizon") == H)
                         & (pl.col("seed") == 0) & ~pl.col("label").is_in(g["label"].to_list()))  # fmt: skip
        L += ["### One-at-a-time moves from the centre", "", *_summary_table(oat)]
        top = g.sort("sr_net_best_nb", descending=True, nulls_last=True).head(TOP)["label"]
        tops += top.to_list()
        L += ["", f"### Top {TOP} grid points by neighbourhood SR net, by year", "",
              *_by_year(df, summ, top.to_list())]  # fmt: skip
    L += ["", "## Seed spread", "", *_seeds(summ)]
    shown = base["label"].to_list() + tops
    L += ["", "## Smoothing against cost (library books)", "", *_smoothing(df, shown)]
    L += ["", "## Cost-aware optimiser", "", *_optimiser(df)]
    L += ["", f"## Every setting ({summ.height})", "",
          *_summary_table(summ.sort("model", "horizon", "label"))]  # fmt: skip
    L += ["", f"Results: `{sm.RESULTS}` (one row per setting, book and period); daily P&L: "
          f"`{sm.OUT_DIR / 'pnl'}`."]  # fmt: skip
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(L)) + "\n", encoding="utf-8")
    return out
