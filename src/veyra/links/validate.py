"""Checks on the firm graph: example neighbour lists, coverage, overlap between kinds, and
the return correlation of linked against unlinked pairs (in-sample years 2012-2019 only).

``report()`` writes ``data/clean/links/report.md``.
"""

from __future__ import annotations

import logging
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.links import common, graph

log = logging.getLogger(__name__)

REPORT_PATH = common.CLEAN / "report.md"
EXAMPLES = ("AAPL", "JPM", "XOM", "ZION", "VRTX", "HD")
IS_YEARS = tuple(range(2012, 2020))


def _sid(ticker: str, asof: date) -> str | None:
    m = graph.members_on(asof)
    tm = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    hit = tm.filter(
        (pl.col("ticker") == ticker) & (pl.col("start_date") <= asof) & (pl.col("end_date") >= asof)
    )["security_id"].to_list()
    hit = [h for h in hit if h in m] or hit
    return hit[0] if hit else None


def examples(asof: date, tickers=EXAMPLES, kinds=None, k: int = 8) -> pl.DataFrame:
    """One row per (ticker, kind): the top-k neighbour tickers on ``asof``."""
    kinds = kinds or [kd for kd in graph.KINDS if common.edges_path(_base(kd)).exists()]
    rows = []
    for t in tickers:
        sid = _sid(t, asof)
        if sid is None:
            continue
        for kd in kinds:
            e = graph.with_tickers(graph.neighbors(asof, kd, k=k, ids=[sid])).sort("rank")
            rows.append({"ticker": t, "kind": kd, "neighbours": ", ".join(e["dst"].to_list())})
        c = graph.with_tickers(graph.combined(asof, k=k).filter(pl.col("src_id") == sid))
        rows.append({"ticker": t, "kind": "combined",
                     "neighbours": ", ".join(c.sort("rank")["dst"].to_list())})  # fmt: skip
    return pl.DataFrame(rows)


def _base(kind: str) -> str:
    return "customer" if kind == "supplier" else kind


def coverage(kinds=None, month: int = 12) -> pl.DataFrame:
    """Share of members with at least one member neighbour, at the first session after each
    year's ``month`` formation, per kind."""
    kinds = kinds or [kd for kd in graph.KINDS if kd != "supplier"
                      and common.edges_path(kd).exists()]  # fmt: skip
    m = common.members()
    rows = []
    for f in sorted(m.filter(pl.col("formation_date").dt.month() == month)["formation_date"]
                    .unique()):  # fmt: skip
        asof = common.session_after(f)
        mem = graph.members_on(asof)
        row = {"year": f.year + (1 if month == 12 else 0), "asof": asof, "members": len(mem)}
        for kd in kinds:
            e = graph.neighbors(asof, kd, k=None)
            row[kd] = round(e["src_id"].n_unique() / max(len(mem), 1), 3)
        rows.append(row)
    return pl.DataFrame(rows)


def _pairs(e: pl.DataFrame) -> pl.DataFrame:
    return e.select(
        pl.min_horizontal("src_id", "dst_id").alias("a"),
        pl.max_horizontal("src_id", "dst_id").alias("b"),
    ).unique()  # fmt: skip


def overlap(asof: date, kinds=None, k: int = 10) -> pl.DataFrame:
    """Mean Jaccard overlap of top-k neighbour sets between kinds (sources present in
    both), and each kind's share of top-k neighbours in the same SIC2 / SIC4."""
    kinds = kinds or ["sic", "news_bz", "own13f", "tnic3", "fic", "customer"]
    kinds = [kd for kd in kinds if common.edges_path(kd).exists()]
    nb = {kd: graph.neighbors(asof, kd, k=k) for kd in kinds}
    sic = graph.neighbors(asof, "sic", k=None)
    rows = []
    for a in kinds:
        sa = nb[a].group_by("src_id").agg(pl.col("dst_id").alias("A"))
        row = {"kind": a, "sources": sa.height}
        for lvl, name in ((2, "same_sic2"), (4, "same_sic4")):
            lk = sic.filter(pl.col("level") >= lvl).select("src_id", "dst_id")
            hit = nb[a].join(lk, on=["src_id", "dst_id"], how="semi").height
            row[name] = round(hit / max(nb[a].height, 1), 3)
        for b in kinds:
            sb = nb[b].group_by("src_id").agg(pl.col("dst_id").alias("B"))
            j = sa.join(sb, on="src_id")
            if j.is_empty():
                row[f"j_{b}"] = None
                continue
            jac = [len(set(x) & set(y)) / len(set(x) | set(y)) for x, y in
                   zip(j["A"].to_list(), j["B"].to_list(), strict=True)]  # fmt: skip
            row[f"j_{b}"] = round(float(np.mean(jac)), 3)
        rows.append(row)
    return pl.DataFrame(rows)


def _returns(years) -> tuple[np.ndarray, list[str], np.ndarray, np.ndarray]:
    """Daily total returns (T, N), ids, dates and member mask from the development panel."""
    # The top-1000 v6 panel of the links study, pinned when the panel cache moved to v7.
    path = config.DATA_DIR / "research" / "panel_v6_2021-12-31.npz"
    z = np.load(path, allow_pickle=False)
    dates = z["dates"]
    lo = np.datetime64(date(min(years), 1, 1))
    hi = np.datetime64(date(max(years), 12, 31))
    sel = (dates >= lo) & (dates <= hi)
    return z["ret"][sel], [str(i) for i in z["ids"]], dates[sel], z["member"][sel]


def _corr(z: np.ndarray, ok: np.ndarray, pairs: np.ndarray) -> np.ndarray:
    """Pairwise correlations from standardised returns ``z`` (NaN filled with 0) and
    observation mask ``ok``; pairs with under 120 common days are NaN."""
    a, b = pairs[:, 0], pairs[:, 1]
    out = np.full(len(a), np.nan)
    for s in range(0, len(a), 20000):
        ia, ib = a[s : s + 20000], b[s : s + 20000]
        both = ok[:, ia] & ok[:, ib]
        n = both.sum(axis=0)
        za = np.where(both, z[:, ia], 0.0)
        zb = np.where(both, z[:, ib], 0.0)
        ma, mb = za.sum(0) / np.maximum(n, 1), zb.sum(0) / np.maximum(n, 1)
        cov = (za * zb).sum(0) / np.maximum(n, 1) - ma * mb
        va = (za**2).sum(0) / np.maximum(n, 1) - ma**2
        vb = (zb**2).sum(0) / np.maximum(n, 1) - mb**2
        with np.errstate(invalid="ignore", divide="ignore"):
            c = cov / np.sqrt(va * vb)
        out[s : s + 20000] = np.where(n >= 120, c, np.nan)
    return out


def _mean_corr(p: pl.DataFrame, pos: dict[str, int], z: np.ndarray, ok: np.ndarray) -> float:
    if p.is_empty():
        return float("nan")
    arr = np.array([[pos[a], pos[b]] for a, b in p.iter_rows() if a in pos and b in pos])
    return float(np.nanmean(_corr(z, ok, arr))) if len(arr) else float("nan")


def return_correlation(kinds=None, years=IS_YEARS, k: int = 10, n_random: int = 20000,
                       seed: int = 0) -> pl.DataFrame:  # fmt: skip
    """Mean correlation of daily returns over each year Y of pairs linked at the first
    session of Y (top-k neighbours, both members) against random member pairs not linked by
    that kind, raw and after removing the equal-weighted member mean (``*_mkt``).
    ``linked_x_sic2`` keeps the linked pairs outside a common SIC2."""
    kinds = kinds or ["sic", "news_bz", "own13f", "tnic3", "fic", "customer", "combined"]
    kinds = [kd for kd in kinds if kd == "combined" or common.edges_path(kd).exists()]
    ret, ids, dates, member = _returns(years)
    pos = {s: i for i, s in enumerate(ids)}
    rng = np.random.default_rng(seed)
    rows = []
    for y in years:
        asof = common.on_or_after(date(y, 1, 1))
        in_y = (dates >= np.datetime64(date(y, 1, 1))) & (dates <= np.datetime64(date(y, 12, 31)))
        r = ret[in_y]
        ok = np.isfinite(r)
        mkt = np.nanmean(np.where(member[in_y], r, np.nan), axis=1, keepdims=True)
        mem = [pos[s] for s in graph.members_on(asof) if s in pos]
        sic2 = _pairs(graph.neighbors(asof, "sic", k=None))
        for adj, rr in (("raw", r), ("mkt", r - mkt)):
            mu, sd = np.nanmean(rr, 0), np.nanstd(rr, 0)
            with np.errstate(invalid="ignore", divide="ignore"):
                z = np.nan_to_num((rr - mu) / sd)
            for kd in kinds:
                e = (
                    graph.combined(asof, k=k)
                    if kd == "combined"
                    else graph.neighbors(asof, kd, k=k)
                )
                if e.is_empty():
                    continue
                lp = _pairs(e)
                lx = lp.join(sic2, on=["a", "b"], how="anti")
                ra = rng.choice(mem, size=(n_random, 2))
                ra = ra[ra[:, 0] != ra[:, 1]]
                rnd = pl.DataFrame(
                    {"a": [ids[i] for i in ra.min(1)], "b": [ids[i] for i in ra.max(1)]}
                )
                rnd = rnd.join(lp, on=["a", "b"], how="anti")

                def mc(p: pl.DataFrame) -> float:
                    return _mean_corr(p, pos, z, ok)  # noqa: B023 (called at once)

                rows.append({"year": y, "kind": kd, "adj": adj, "n_linked": lp.height,
                             "linked": mc(lp), "linked_x_sic2": mc(lx),
                             "n_x_sic2": lx.height, "unlinked": mc(rnd)})  # fmt: skip
    return pl.DataFrame(rows)


def _md(df: pl.DataFrame) -> str:
    cols = df.columns
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in df.iter_rows():
        lines.append("| " + " | ".join("" if v is None else (f"{v:.3f}" if isinstance(v, float)
                                       else str(v)) for v in r) + " |")  # fmt: skip
    return "\n".join(lines)


def report(asofs=(date(2014, 1, 2), date(2019, 7, 1))) -> str:
    """Write ``report.md``: sizes, coverage, examples, overlap and return correlations."""
    parts = ["# Firm graph checks\n"]
    sizes = []
    for kd in graph.KINDS:
        p = common.edges_path(kd)
        if kd == "supplier" or not p.exists():
            continue
        e = pl.scan_parquet(p)
        s = e.select(pl.len().alias("edges"), pl.col("period").min().alias("first"),
                     pl.col("period").max().alias("last"),
                     pl.col("period").n_unique().alias("periods")).collect()  # fmt: skip
        sizes.append({"kind": kd, **s.row(0, named=True), "MB": round(p.stat().st_size / 1e6, 1)})
    parts += ["## Edge files\n", _md(pl.DataFrame(sizes)), ""]
    parts += ["## Coverage: share of members with a member neighbour (first session of year)\n",
              _md(coverage()), ""]  # fmt: skip
    for a in asofs:
        parts += [f"## Example neighbours on {a}\n", _md(examples(a)), ""]
        parts += [f"## Overlap of top-10 neighbour sets on {a} (Jaccard)\n", _md(overlap(a)), ""]
    rc = return_correlation()
    summ = (
        rc.group_by("kind", "adj")
        .agg(
            pl.col("n_linked").mean().round(0),
            pl.col("linked").mean(),
            pl.col("linked_x_sic2").mean(),
            pl.col("n_x_sic2").mean().round(0),
            pl.col("unlinked").mean(),
        )  # fmt: skip
        .sort("adj", "kind")
    )
    parts += ["## Daily return correlation, linked vs unlinked pairs (top-10, 2012-2019 mean)\n",
              _md(summ), ""]  # fmt: skip
    text = "\n".join(parts)
    common.CLEAN.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(text, encoding="utf-8")
    return text
