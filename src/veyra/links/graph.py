"""Point-in-time neighbour lists over the firm graph.

``neighbors(asof, kind, k)`` gives, for a decision at 15:30 on session ``asof``, every
member's top-``k`` neighbours of one edge kind: the edges of the latest period whose
``known`` session is on or before ``asof`` (each supplier's own latest fiscal year for
``customer`` and ``supplier``, whose periods are not shared), restricted to the members of that
session (both ends), re-ranked by weight. ``combined`` blends kinds after normalising each one's weights
per source. ``adjacency`` lays a kind on a panel's (N, N) grid for "graph x returns"
signals.

Kinds (files ``data/clean/links/edges_<kind>.parquet``):
- ``sic``: same SIC2 members, weight 0.5 / 0.75 / 1 for 2 / 3 / 4 shared digits, monthly.
- ``news_bz``, ``news_massive``: news co-mentions, 12-month windows, monthly.
- ``own13f``: common 13F ownership (Antón-Polk fcap), quarterly.
- ``tnic3``: Hoberg-Phillips TNIC-3 text similarity, yearly.
- ``tenk``: our own 10-K text similarity (``links.tenk``), monthly; the one to use live.
- ``fic``: Hoberg-Phillips FIC-300 industries, yearly to 2015.
- ``customer``: supplier -> major customer from 10-K disclosures (``supplier`` reads the
  same file the other way round).
"""

from __future__ import annotations

from datetime import date
from functools import cache

import numpy as np
import polars as pl

from veyra.links import common

KINDS = ("sic", "news_bz", "news_massive", "own13f", "tnic3", "tenk", "fic", "customer", "supplier")

# a period older than this (days from its ``known`` to ``asof``) is stale: no neighbours
MAX_AGE_DAYS = {
    "sic": 45, "news_bz": 45, "news_massive": 45, "tenk": 45, "own13f": 190, "tnic3": 550, "fic": 550,
    "customer": 550, "supplier": 550,
}  # fmt: skip


# kinds with a period of its own per filing firm (the supplier), and that firm's column
FILER = {"customer": "src_id", "supplier": "dst_id"}


@cache
def _edges(kind: str) -> pl.DataFrame:
    """A kind's edge file (empty when it has not been built)."""
    base = "customer" if kind == "supplier" else kind
    if not common.edges_path(base).exists():
        return pl.DataFrame(schema={**common.EDGE_SCHEMA, "rank": pl.Int32})
    e = common.load_edges(base)
    if kind == "supplier":
        e = e.rename({"src_id": "dst_id", "dst_id": "src_id"})
    return e


def clear_cache() -> None:
    _edges.cache_clear()
    _member_sets.cache_clear()


@cache
def _member_sets() -> dict[date, frozenset[str]]:
    m = common.members()
    return {f: frozenset(g["security_id"].to_list()) for (f,), g in m.group_by("formation_date")}


def members_on(asof: date) -> frozenset[str]:
    """Security ids tradable on session ``asof`` (latest formation strictly before it)."""
    sets = _member_sets()
    past = [f for f in sets if f < asof]
    return sets[max(past)] if past else frozenset()


def current_period(kind: str, asof: date) -> date | None:
    """Latest period of ``kind`` known on or before ``asof`` and not stale (for the kinds with
    one period for every source, not those in ``FILER``)."""
    e = _edges(kind)
    ok = e.filter(pl.col("known") <= asof)
    if ok.is_empty():
        return None
    p = ok["period"].max()
    known = ok.filter(pl.col("period") == p)["known"].max()
    if (asof - known).days > MAX_AGE_DAYS.get(kind, 550):
        return None
    return p


def _current(kind: str, asof: date) -> pl.DataFrame:
    """The edges of ``kind`` in force on ``asof``."""
    e = _edges(kind)
    if kind not in FILER:
        p = current_period(kind, asof)
        return e.clear() if p is None else e.filter(
            (pl.col("period") == p) & (pl.col("known") <= asof))  # fmt: skip
    firm = FILER[kind]
    return (
        e.filter(pl.col("known") <= asof)
        .filter(pl.col("period") == pl.col("period").max().over(firm))
        .filter((pl.lit(asof) - pl.col("known").max().over(firm)).dt.total_days()
                <= MAX_AGE_DAYS[kind])
    )  # fmt: skip


def neighbors(asof: date, kind: str, k: int | None = 10, members_only: bool = True,
              ids: list[str] | None = None) -> pl.DataFrame:  # fmt: skip
    """Top-``k`` neighbours per source of ``kind`` usable at 15:30 on ``asof``.

    Columns: src_id, dst_id, weight, rank (1 = strongest, recomputed after the membership
    filter), period, known, and the kind's extras. ``ids`` restricts the sources."""
    e = _current(kind, asof)
    if e.is_empty():
        return e.with_columns(pl.lit(None, pl.Int32).alias("rank"))
    if members_only:
        mem = list(members_on(asof))
        e = e.filter(pl.col("src_id").is_in(mem) & pl.col("dst_id").is_in(mem))
    if ids is not None:
        e = e.filter(pl.col("src_id").is_in(ids))
    return common.top_k(e.drop("rank", strict=False), k)


def combined(asof: date, kinds: list[str] | tuple[str, ...] = ("sic", "news_bz", "own13f",
             "tnic3"), k: int | None = 10, mix: dict[str, float] | None = None,
             per_kind_k: int | None = 50) -> pl.DataFrame:  # fmt: skip
    """Blend of several kinds: each kind's weights are divided by their sum per source (over
    its top ``per_kind_k`` member neighbours), multiplied by ``mix[kind]`` (default equal),
    and summed. Columns: src_id, dst_id, weight, n_kinds, kinds (list), rank."""
    parts = []
    for kd in kinds:
        e = neighbors(asof, kd, k=per_kind_k)
        if e.is_empty():
            continue
        w = 1.0 if mix is None else mix.get(kd, 0.0)
        parts.append(
            e.select("src_id", "dst_id", "weight").with_columns(
                (pl.col("weight") / pl.col("weight").sum().over("src_id") * w).alias("weight"),
                pl.lit(kd).alias("kind"),
            )  # fmt: skip
        )
    if not parts:
        return pl.DataFrame(schema={"src_id": pl.String, "dst_id": pl.String,
                                    "weight": pl.Float64})  # fmt: skip
    e = (
        pl.concat(parts)
        .group_by("src_id", "dst_id")
        .agg(pl.col("weight").sum(), pl.len().alias("n_kinds"), pl.col("kind").alias("kinds"))
        .with_columns(pl.lit(asof).alias("period"))
    )
    return common.top_k(e, k).drop("period")


def adjacency(asof: date, kind: str, ids: list[str], k: int | None = 10,
              normalize: bool = True) -> np.ndarray:  # fmt: skip
    """(N, N) float32 matrix W with W[i, j] the weight of i's neighbour j (row ``i`` follows
    ``ids``), rows summing to 1 when ``normalize``. Use ``W @ r`` for peer returns. ``kind``
    may be ``"combined"``."""
    e = combined(asof, k=k) if kind == "combined" else neighbors(asof, kind, k=k)
    pos = {s: i for i, s in enumerate(ids)}
    w = np.zeros((len(ids), len(ids)), dtype=np.float32)
    src = e["src_id"].to_list()
    dst = e["dst_id"].to_list()
    wt = e["weight"].to_numpy()
    for s, d, x in zip(src, dst, wt, strict=True):
        i, j = pos.get(s), pos.get(d)
        if i is not None and j is not None:
            w[i, j] = x
    if normalize:
        tot = w.sum(axis=1, keepdims=True)
        np.divide(w, tot, out=w, where=tot > 0)
    return w


def with_tickers(e: pl.DataFrame) -> pl.DataFrame:
    """Add src / dst tickers (the security's current ticker) for reading."""
    from veyra.clean import identity

    m = identity.load_master().select("security_id", "ticker")
    return e.join(m.rename({"security_id": "src_id", "ticker": "src"}), on="src_id",
                  how="left").join(m.rename({"security_id": "dst_id", "ticker": "dst"}),
                                   on="dst_id", how="left")  # fmt: skip
