"""Builders for the news co-mention alphas (``rx/news.py``): co-mention edge tables from the
Benzinga article-ticker table, graph filters (same-SIC exclusion, intersection), and the
per-session news-count panel.

Point in time: an article belongs to its ``known`` session (the first session a 15:30
decision can use it). Monthly edge tables cover articles known up to a month end and are
usable from the first day after that month end (the next session). The Massive news archive
is not used: it has fewer than 50 articles a year before 2020, so it is empty in-sample.
"""

from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import polars as pl

from veyra import config
from veyra.links import news as links_news
from veyra.research.relations import Graph, Segment

BZ_TICKERS = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"

_CACHE: dict = {}


def _add_months(d: date, n: int) -> date:
    y, m = divmod(d.year * 12 + d.month - 1 + n, 12)
    m += 1
    nxt = date(y + (m == 12), m % 12 + 1, 1)
    return nxt - timedelta(days=1)


def article_tickers() -> pl.DataFrame:
    """(id, security_id, known), one row per article and mapped security."""
    if "art" not in _CACHE:
        _CACHE["art"] = (
            pl.scan_parquet(BZ_TICKERS)
            .filter(pl.col("security_id").is_not_null())
            .group_by("id", "security_id")
            .agg(pl.col("known").min())
            .collect()
        )
    return _CACHE["art"]


def monthly_pairs(max_tickers: int) -> pl.DataFrame:
    """Co-mention pairs per calendar month of ``known``: month, a, b, w (sum of 1/(n-1)),
    n (articles)."""
    key = ("mon", max_tickers)
    if key not in _CACHE:
        pairs = links_news.article_pairs(article_tickers(), max_tickers=max_tickers)
        _CACHE[key] = links_news.monthly(pairs).rename({"n_articles": "n"})
    return _CACHE[key]


def monthly_firm() -> pl.DataFrame:
    """Articles per firm and calendar month (any number of tickers): month, sid, n_firm."""
    if "firm" not in _CACHE:
        _CACHE["firm"] = (
            article_tickers()
            .with_columns(pl.col("known").dt.month_end().alias("month"))
            .group_by("month", "security_id")
            .agg(pl.len().alias("n_firm"))
            .rename({"security_id": "sid"})
        )
    return _CACHE["firm"]


def edges(months: int = 12, measure: str = "w", max_tickers: int = 5,
          halflife: float | None = None, min_n: int = 1, first: date = date(2010, 1, 31),
          last: date = date(2021, 11, 30), nodes: set[str] | None = None,
          keep: int = 25) -> pl.DataFrame:  # fmt: skip
    """Edge table (src_id, dst_id, weight, period, known) at every month end from ``first`` to
    ``last``: co-mentions over the trailing ``months`` months.

    measure: ``w`` (articles weighted 1/(n-1)), ``n`` (article count), ``pmi`` (log of
    observed over expected co-mention weight), ``jacc`` (co-mention articles over articles
    mentioning either firm), ``share`` (w over the source's total: directed). ``halflife``
    (months) down-weights older months. Pairs with fewer than ``min_n`` articles are dropped;
    each source keeps its ``keep`` heaviest peers among ``nodes``."""
    key = ("edges", months, measure, max_tickers, halflife, min_n, first, last, keep)
    if key in _CACHE:
        return _CACHE[key]
    mon = monthly_pairs(max_tickers)
    firm = monthly_firm() if measure == "jacc" else None
    out = []
    m = first
    while m <= last:
        lo = _add_months(m, -months)
        g = mon.filter((pl.col("month") > lo) & (pl.col("month") <= m))
        if halflife:
            age = ((m.year * 12 + m.month) - (pl.col("month").dt.year() * 12
                                              + pl.col("month").dt.month())).cast(pl.Float64)  # fmt: skip
            g = g.with_columns((pl.col("w") * 0.5 ** (age / halflife)).alias("w"),
                               (pl.col("n") * 0.5 ** (age / halflife)).alias("nd"))  # fmt: skip
        else:
            g = g.with_columns(pl.col("n").cast(pl.Float64).alias("nd"))
        g = g.group_by("a", "b").agg(pl.col("w").sum(), pl.col("n").sum(), pl.col("nd").sum())
        if g.is_empty():
            m = _add_months(m, 1)
            continue
        e = pl.concat([
            g.rename({"a": "src_id", "b": "dst_id"}),
            g.rename({"a": "dst_id", "b": "src_id"}).select("src_id", "dst_id", "w", "n", "nd"),
        ])  # fmt: skip
        tot = e.group_by("src_id").agg(pl.col("w").sum().alias("tot"))
        grand = float(g["w"].sum()) * 2
        e = e.join(tot, on="src_id").join(
            tot.rename({"src_id": "dst_id", "tot": "tot_dst"}), on="dst_id"
        )
        if measure == "w":
            wexpr = pl.col("w")
        elif measure == "n":
            wexpr = pl.col("nd")
        elif measure == "share":
            wexpr = pl.col("w") / pl.col("tot")
        elif measure == "pmi":
            wexpr = (pl.col("w") * grand / (pl.col("tot") * pl.col("tot_dst"))).log()
        elif measure == "jacc":
            f = (
                firm.filter((pl.col("month") > lo) & (pl.col("month") <= m))
                .group_by("sid")
                .agg(pl.col("n_firm").sum())
            )
            e = e.join(f.rename({"sid": "src_id", "n_firm": "na"}), on="src_id", how="left").join(
                f.rename({"sid": "dst_id", "n_firm": "nb"}), on="dst_id", how="left"
            )
            wexpr = pl.col("n") / (pl.col("na") + pl.col("nb") - pl.col("n"))
        else:
            raise ValueError(measure)
        e = e.filter(pl.col("n") >= min_n).with_columns(wexpr.alias("weight"))
        if nodes is not None:
            e = e.filter(pl.col("src_id").is_in(nodes) & pl.col("dst_id").is_in(nodes))
        e = e.sort(["src_id", "weight", "dst_id"], descending=[False, True, False]).filter(
            pl.int_range(pl.len()).over("src_id") < keep
        )
        out.append(e.select("src_id", "dst_id", "weight", pl.col("n").alias("n_articles"))
                   .with_columns(pl.lit(m).alias("period"),
                                 pl.lit(m + timedelta(days=1)).alias("known")))  # fmt: skip
        m = _add_months(m, 1)
    res = pl.concat(out)
    _CACHE[key] = res
    return res


# --------------------------------------------------------------------------- graph filters


def filter_graph(G: Graph, keep, name: str | None = None) -> Graph:
    """Keep the edges where ``keep(row0, src, dst)`` (boolean array) is true."""
    segs = []
    for s in G.segments:
        k = keep(s.row0, s.src, s.dst) if s.src.size else np.zeros(0, bool)
        segs.append(Segment(s.row0, s.row1, s.src[k], s.dst[k], s.w[k]))
    return Graph(name or G.name, G.N, segs)


def topk_graph(G: Graph, k: int, name: str | None = None) -> Graph:
    """Keep each source's ``k`` heaviest edges."""
    segs = []
    for s in G.segments:
        if s.src.size == 0:
            segs.append(s)
            continue
        o = np.lexsort((-s.w, s.src))
        src, dst, w = s.src[o], s.dst[o], s.w[o]
        first = np.searchsorted(src, src, side="left")
        keep = (np.arange(src.size) - first) < k
        segs.append(Segment(s.row0, s.row1, src[keep], dst[keep], w[keep]))
    return Graph(name or G.name, G.N, segs)


def drop_same_sic(G: Graph, sic: np.ndarray, name: str | None = None) -> Graph:
    """Drop edges whose ends share a 2-digit SIC (``sic`` is ctx.sic, (T, N))."""
    return filter_graph(G, lambda t, a, b: sic[t, a] != sic[t, b], name or G.name + "_xsic")


def keep_same_sic(G: Graph, sic: np.ndarray, name: str | None = None) -> Graph:
    return filter_graph(G, lambda t, a, b: sic[t, a] == sic[t, b], name or G.name + "_isic")


def intersect(G: Graph, H: Graph, name: str | None = None) -> Graph:
    """Edges of G that are also edges of H at the same session (G's weights)."""
    bounds = sorted({s.row0 for s in G.segments} | {s.row1 for s in G.segments}
                    | {s.row0 for s in H.segments} | {s.row1 for s in H.segments})  # fmt: skip
    gi = _seg_index(G)
    hi = _seg_index(H)
    segs = []
    for r0, r1 in zip(bounds[:-1], bounds[1:], strict=False):
        g = gi(r0)
        h = hi(r0)
        if g is None or h is None or g.src.size == 0 or h.src.size == 0:
            continue
        kg = g.src.astype(np.int64) * G.N + g.dst
        kh = h.src.astype(np.int64) * G.N + h.dst
        k = np.isin(kg, kh)
        segs.append(Segment(r0, r1, g.src[k], g.dst[k], g.w[k]))
    return Graph(name or f"{G.name}&{H.name}", G.N, segs)


def _seg_index(G: Graph):
    starts = np.array([s.row0 for s in G.segments])
    ends = np.array([s.row1 for s in G.segments])

    def f(r):
        i = np.searchsorted(starts, r, side="right") - 1
        if i < 0 or ends[i] <= r:
            return None
        return G.segments[i]

    return f


# --------------------------------------------------------------------------- news panel


def news_counts(p, max_tickers: int | None = None) -> np.ndarray:
    """(T, N) number of Benzinga articles naming each security, by ``known`` session
    (articles with at most ``max_tickers`` mapped tickers if given)."""
    key = ("cnt", max_tickers)
    if key in _CACHE:
        return _CACHE[key]
    a = article_tickers()
    if max_tickers is not None:
        n = a.group_by("id").agg(pl.len().alias("n"))
        a = a.join(n.filter(pl.col("n") <= max_tickers), on="id")
    c = a.group_by("security_id", "known").agg(pl.len().alias("c"))
    pos = {s: i for i, s in enumerate(p.ids)}
    c = c.filter(pl.col("security_id").is_in(list(pos)))
    col = np.array([pos[s] for s in c["security_id"].to_list()], dtype=np.int64)
    d = c["known"].to_numpy().astype("datetime64[D]")
    row = np.searchsorted(p.dates.astype("datetime64[D]"), d, side="left")
    ok = row < p.T
    out = np.zeros((p.T, p.N), dtype=np.float32)
    np.add.at(out, (row[ok], col[ok]), c["c"].to_numpy()[ok].astype(np.float32))
    _CACHE[key] = out
    return out
