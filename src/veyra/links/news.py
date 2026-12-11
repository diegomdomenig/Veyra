"""News co-mention edges (research idea B8).

Two securities are linked by the articles that tag both. An article tagging n mapped
securities (2 <= n <= ``MAX_TICKERS``) adds 1 / (n - 1) to each of its pairs, so a two-stock
story counts fully and a five-stock round-up a quarter. Articles tagging more securities are
lists, not links, and are skipped. Pair weights are summed over rolling 12-month windows,
recomputed at every month end.

**Point in time.** An article counts in the window of the month containing its own
``known`` session (the first session a 15:30 decision could read it: Benzinga's publication
time, Massive's hourly batch time; see their modules). The window ending at month end M
holds the articles with ``known`` in the 12 months through M's last session, so all of them
were public by that session's 15:30; the edges are ``known`` from the next session. Caveat:
Benzinga's ticker lists are the current version of each article, not necessarily the one
first published (edits are rare after 2012).

Extra columns: ``n_articles`` (articles tagging both, unweighted), ``pmi`` (log of the pair
weight over what the two securities' total weights would give by chance, within the
window), ``share`` (the pair's weight over the source's total weight, all partners
including non-members).
"""

from __future__ import annotations

import logging
from datetime import date, timedelta

import polars as pl

from veyra import config
from veyra.links import common

log = logging.getLogger(__name__)

MAX_TICKERS = 5
WINDOW_MONTHS = 12
TOP_K = 100

SOURCES = {
    "news_bz": config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet",
    "news_massive": config.DATA_DIR / "clean" / "news" / "massive_article_tickers.parquet",
}
# first day of dense coverage: windows starting on or after it are ``full_window``
# (Benzinga from April 2009; Massive's archive has about 400 articles before April 2021)
DENSE_FROM = {"news_bz": date(2009, 4, 1), "news_massive": date(2021, 4, 1)}


def article_pairs(tickers: pl.LazyFrame | pl.DataFrame, max_tickers: int = MAX_TICKERS
                  ) -> pl.DataFrame:  # fmt: skip
    """One row per (article, unordered pair a < b): id, a, b, known, w = 1 / (n - 1).

    ``tickers`` needs id, security_id and known; unmapped rows (null security_id) do not
    count towards n. An article's ``known`` is its earliest over its rows."""
    t = (
        tickers.lazy()
        .filter(pl.col("security_id").is_not_null())
        .group_by("id", "security_id")
        .agg(pl.col("known").min())
    )
    n = t.group_by("id").agg(pl.len().alias("n"), pl.col("known").min().alias("art_known"))
    t = t.join(n.filter(pl.col("n").is_between(2, max_tickers)), on="id")
    p = (
        t.select("id", pl.col("security_id").alias("a"), "art_known", "n")
        .join(t.select("id", pl.col("security_id").alias("b")), on="id")
        .filter(pl.col("a") < pl.col("b"))
        .select(
            "id", "a", "b", pl.col("art_known").alias("known"), (1.0 / (pl.col("n") - 1)).alias("w")
        )  # fmt: skip
    )
    return p.collect()


def monthly(pairs: pl.DataFrame) -> pl.DataFrame:
    """Pair weights per calendar month of the articles' ``known`` session."""
    return (
        pairs.with_columns(pl.col("known").dt.month_end().alias("month"))
        .group_by("month", "a", "b")
        .agg(pl.col("w").sum(), pl.len().alias("n_articles"))
    )


def window_edges(mon: pl.DataFrame, end_month: date, nodes: set[str] | None,
                 months: int = WINDOW_MONTHS) -> pl.DataFrame:  # fmt: skip
    """Directed edges of the window of ``months`` months ending with ``end_month``."""
    lo = common.add_months(end_month, -months)
    w = (
        mon.filter((pl.col("month") > lo) & (pl.col("month") <= end_month))
        .group_by("a", "b")
        .agg(pl.col("w").sum().alias("weight"), pl.col("n_articles").sum())
    )
    if w.is_empty():
        return w
    e = common.symmetric(w)
    tot = e.group_by("src_id").agg(pl.col("weight").sum().alias("tot"))
    grand = float(w["weight"].sum()) * 2
    e = (
        e.join(tot, on="src_id")
        .join(tot.rename({"src_id": "dst_id", "tot": "tot_dst"}), on="dst_id")
        .with_columns(
            (pl.col("weight") * grand / (pl.col("tot") * pl.col("tot_dst"))).log().alias("pmi"),
            (pl.col("weight") / pl.col("tot")).alias("share"),
        )
        .drop("tot", "tot_dst")
    )
    if nodes is not None:
        e = e.filter(pl.col("src_id").is_in(nodes) & pl.col("dst_id").is_in(nodes))
    return e


def build(source: str = "news_bz", k: int | None = TOP_K, end: date | None = None) -> pl.DataFrame:
    """Write ``edges_<source>.parquet``: every month end from the first full month of
    articles to the last complete one (or ``end``)."""
    path = SOURCES[source]
    pairs = article_pairs(pl.scan_parquet(path).select("id", "security_id", "known"))
    log.info("%s: %d article pairs", source, pairs.height)
    mon = monthly(pairs)
    nodes = set(common.ever_members())
    first = pairs["known"].min()
    last = pairs["known"].max()
    # the last month counts only if its last session has passed in the data
    last_month = common.month_end(last)
    if last < common.last_session_of_month(last):
        last_month = common.add_months(last_month, -1)
    if end is not None:
        last_month = min(last_month, common.month_end(end))
    out = []
    m = common.month_end(first)
    while m <= last_month:
        e = window_edges(mon, m, nodes)
        if not e.is_empty():
            sess = common.last_session_of_month(m)
            out.append(e.with_columns(
                pl.lit(m).alias("period"),
                pl.lit(common.session_after(sess)).alias("known"),
                pl.lit(common.add_months(m, -WINDOW_MONTHS) + timedelta(days=1)).alias("window_start"),
                pl.lit(common.add_months(m, -WINDOW_MONTHS) + timedelta(days=1)
                       >= DENSE_FROM.get(source, first)).alias("full_window"),
            ))  # fmt: skip
        m = common.add_months(m, 1)
    edges = common.finish(pl.concat(out), k=k)
    edges = edges.with_columns(pl.col("n_articles").cast(pl.Int32),
                               pl.col("pmi", "share").cast(pl.Float32))  # fmt: skip
    common.write_edges(source, edges)
    return edges
