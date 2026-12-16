"""Verdicts for the daily-idea grids (``reports/daily_ideas/verdicts.md``).

Each idea is a base alpha ``dx_<idea>`` plus grid cells ``dx_<idea>__<cell>``: about 0.5x,
1x and 2x its key parameter, each with the rank and the z transform. An idea is judged on
its cells' **unsmoothed gross** Sharpe (half-life 0). Smoothing and trading costs belong
to the strategy that combines alphas, not to the alpha, and choosing the best smoothing
per alpha would be one more in-sample choice.

Verdicts, in this order (the Sharpe thresholds were fixed before the 2026-12-13 build;
the significance test for sparse alphas and the unsmoothed basis were set on 2026-12-14,
before re-scoring):

- dead: median <= 0;
- promising: median >= 0.5, min > 0 and significance t >= 2;
- robust: median >= 0.5 and min > 0, but t < 2;
- spiky: max >= 0.5;
- weak: anything else (0 < median < 0.5).

Significance is the base alpha's rank-IC t (Newey-West). For a sparse alpha (more than
``evaluate.SPARSE`` of its names scored exactly 0) the all-names IC mostly ranks
neutralisation leftovers on unscored names, so the t-stat of its unsmoothed gross daily
P&L is used instead.

Flags, not verdicts: ``redundant`` when R² of the base alpha's daily gross P&L on the
library's (every non-dx alpha) is >= 0.5; ``net_ok`` when the base alpha's net Sharpe at
its best smoothing is > 0, i.e. it could pay for its own trading if traded alone.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research import evaluate, panel, stats

REPORT = config.REPORTS_DIR / "daily_ideas" / "verdicts.md"
PROMISING, ROBUST, SPIKY, WEAK, DEAD = "promising", "robust", "spiky", "weak", "dead"
ORDER = (PROMISING, ROBUST, SPIKY, WEAK, DEAD)
REDUNDANT_R2 = 0.5


def verdict(med: float, lo: float, hi: float, t: float) -> str:
    if not np.isfinite(med) or med <= 0:
        return DEAD
    if med >= 0.5 and lo > 0:
        return PROMISING if np.isfinite(t) and t >= 2 else ROBUST
    if hi >= 0.5:
        return SPIKY
    return WEAK


def idea_of(name: str) -> str:
    return name.split("__", 1)[0]


def _summary(window: str) -> pl.DataFrame:
    return pl.read_parquet(evaluate.REGISTRY_DIR / f"summary_{window}.parquet")


def _pnl(window: str, name: str, col: str = "gross_h0") -> pl.DataFrame | None:
    path = evaluate.REGISTRY_DIR / "pnl" / window / f"{name}.parquet"
    if not path.exists():
        return None
    return pl.read_parquet(path).select("date", pl.col(col).alias(name))


def library_names(summ: pl.DataFrame) -> list[str]:
    """Default variants of every non-dx alpha (no combinations, no ``.variant`` suffix)."""
    return sorted(
        n
        for n in summ["alpha"].to_list()
        if not n.startswith(("dx_", "combo", "combiner")) and "." not in n
    )


class Library:
    """The library's daily unsmoothed gross P&L, to regress an idea's P&L on."""

    def __init__(self, window: str, names: list[str]):
        frames = [f for n in names if (f := _pnl(window, n)) is not None]
        out = frames[0]
        for f in frames[1:]:
            out = out.join(f, on="date", how="full", coalesce=True)
        self.df = out.sort("date").fill_null(0.0)
        self.names = [c for c in self.df.columns if c != "date"]

    def fit(self, y: pl.DataFrame) -> dict:
        """R² of ``y`` (date + one column) on every library P&L, and its closest alpha."""
        both = self.df.join(y, on="date", how="inner")
        v = both[y.columns[1]].to_numpy()
        X = both.select(self.names).to_numpy()
        ok = np.isfinite(v)
        v, X = v[ok], X[ok]
        if len(v) < 50 or v.std() == 0:
            return {"r2_lib": float("nan"), "top_corr": float("nan"), "top_alpha": ""}
        A = np.column_stack([np.ones(len(v)), X])
        beta, *_ = np.linalg.lstsq(A, v, rcond=None)
        r = v - A @ beta
        r2 = 1 - (r @ r) / ((v - v.mean()) @ (v - v.mean()))
        sd = X.std(axis=0)
        with np.errstate(invalid="ignore", divide="ignore"):
            c = ((X - X.mean(0)) * (v - v.mean())[:, None]).mean(0) / (sd * v.std())
        c = np.where(sd > 0, c, 0.0)
        j = int(np.argmax(np.abs(c)))
        return {"r2_lib": float(r2), "top_corr": float(c[j]), "top_alpha": self.names[j]}


def table(window: str = "is", sparsity: dict[str, float] | None = None) -> pl.DataFrame:
    """One row per dx idea with its grid statistics, significance, flags and verdict.
    ``sparsity`` (base alpha -> share of zero scores) fills in for base alphas evaluated
    before the summary carried it."""
    summ = _summary(window)
    dx = summ.filter(pl.col("alpha").str.starts_with("dx_"))
    lib = Library(window, library_names(summ))
    rows = []
    for idea, g in dx.with_columns(idea=pl.col("alpha").map_elements(idea_of, pl.String)).group_by(
        "idea", maintain_order=True
    ):
        idea = idea[0]
        sr = g["sharpe_gross_h0"].to_numpy().astype(float)
        sr = np.where(np.isfinite(sr), sr, 0.0)  # a cell with no positions earns nothing
        base = g.filter(pl.col("alpha") == idea)
        if base.is_empty():
            continue
        b = base.row(0, named=True)
        sp = b.get("sparsity")
        if sp is None or not np.isfinite(sp):
            sp = (sparsity or {}).get(idea, float("nan"))
        pnl = _pnl(window, idea)
        pnl_t = b.get("pnl_t_h0")
        if (pnl_t is None or not np.isfinite(pnl_t)) and pnl is not None:
            pnl_t = stats.newey_west_t(pnl[idea].to_numpy(), 10)
        sparse = bool(np.isfinite(sp) and sp > evaluate.SPARSE)
        t = pnl_t if sparse else b["ic_t_nw"]
        med, lo, hi = float(np.median(sr)), float(sr.min()), float(sr.max())
        fit = lib.fit(pnl) if pnl is not None else {"r2_lib": float("nan"), "top_corr":
                                                    float("nan"), "top_alpha": ""}  # fmt: skip
        rows.append(
            {
                "idea": idea,
                "cells": g.height,
                "sr_med": med,
                "sr_min": lo,
                "sr_max": hi,
                "sr_base": float(b["sharpe_gross_h0"]),
                "sparsity": sp,
                "sparse": sparse,
                "ic_t": float(b["ic_t_nw"]),
                "pnl_t": float(pnl_t),
                "sig_t": float(t),
                "net_best": float(b["sharpe_net"]),
                "h_best": float(b["halflife"]),
                "net_ok": bool(b["sharpe_net"] > 0),
                **fit,
                "redundant": bool(np.isfinite(fit["r2_lib"]) and fit["r2_lib"] >= REDUNDANT_R2),
                "verdict": verdict(med, lo, hi, t),
            }  # fmt: skip
        )
    df = pl.DataFrame(rows)
    rank = {v: i for i, v in enumerate(ORDER)}
    return (
        df.with_columns(_o=pl.col("verdict").replace_strict(rank))
        .sort(["_o", "sr_med"], descending=[False, True])
        .drop("_o")
    )


def _f(x, nd=2) -> str:
    return "n/a" if x is None or not np.isfinite(x) else f"{x:.{nd}f}"


def write_report(df: pl.DataFrame, path=REPORT, before: pl.DataFrame | None = None) -> str:
    """Markdown table of ``table()``; with ``before`` (an earlier table), a column with the
    earlier verdict."""
    prev = dict(zip(before["idea"], before["verdict"], strict=True)) if before is not None else {}
    counts = df.group_by("verdict").len()
    n = dict(zip(counts["verdict"], counts["len"], strict=True))
    L = [
        "# Daily ideas: verdicts on unsmoothed gross Sharpe",
        "",
        "Rule and definitions: `veyra.research.grid` (module docstring). Sharpe is gross, "
        f"unsmoothed (half-life 0), in-sample {panel.IS_START.year}-{panel.IS_END.year}, over "
        "the idea's grid cells. sig t is "
        "the base alpha's IC t, or its P&L t when it is sparse. net (h) is the base alpha's "
        "net Sharpe at its best smoothing, a standalone tradability check only.",
        "",
        " · ".join(f"{v}: {n.get(v, 0)}" for v in ORDER) + f" · ideas: {df.height}",
        "",
        "| idea | verdict | SR med / min / max | sparse | sig t | IC t | P&L t | net (h) | R² lib "
        "| closest library alpha | flags |" + (" earlier |" if prev else ""),
        "|---|---|---|---|---|---|---|---|---|---|---|" + ("---|" if prev else ""),
    ]
    for r in df.iter_rows(named=True):
        flags = ", ".join(
            f
            for f, on in (
                ("redundant", r["redundant"]),
                ("net ≤ 0", not r["net_ok"]),
                (f"{r['cells']} cell(s), not a full grid", r["cells"] < 6),
            )
            if on
        )
        sp = "yes" if r["sparse"] else ("no" if np.isfinite(r["sparsity"]) else "?")
        line = (
            f"| [{r['idea']}](../alphas/{r['idea']}.md) | {r['verdict']} | {_f(r['sr_med'])} / "
            f"{_f(r['sr_min'])} / {_f(r['sr_max'])} | {sp} | {_f(r['sig_t'], 1)} | "
            f"{_f(r['ic_t'], 1)} | {_f(r['pnl_t'], 1)} | {_f(r['net_best'])} ({r['h_best']:g}) | "
            f"{_f(r['r2_lib'])} | {r['top_alpha']} ({_f(r['top_corr'])}) | {flags} |"
        )
        if prev:
            line += f" {prev.get(r['idea'], '')} |"
        L.append(line)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(L) + "\n", encoding="utf-8")
    return str(path)
