"""Shared pieces of the firm graph: paths, the edge schema, universe nodes and dates."""

from __future__ import annotations

import logging
from datetime import date, timedelta
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)

RAW = config.RAW_DIR / "links"
CLEAN = config.DATA_DIR / "clean" / "links"
UNIVERSE_PATH = config.DATA_DIR / "universe" / "top1000.parquet"
SECURITY_CIKS_PATH = config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet"
USER_AGENT = "Veyra-research/0.1"

EDGE_COLS = ("src_id", "dst_id", "weight", "period", "known")
EDGE_SCHEMA = {
    "src_id": pl.String,
    "dst_id": pl.String,
    "weight": pl.Float64,
    "period": pl.Date,
    "known": pl.Date,
}


def edges_path(kind: str) -> Path:
    return CLEAN / f"edges_{kind}.parquet"


# --------------------------------------------------------------------------------------------
# Dates
# --------------------------------------------------------------------------------------------


def on_or_after(d: date) -> date:
    """First NYSE session on or after ``d``."""
    return d if nyse_calendar.is_session(d) else nyse_calendar.next_session(d)


def session_after(d: date) -> date:
    """First NYSE session strictly after ``d``."""
    return nyse_calendar.next_session(d)


def month_end(d: date) -> date:
    return date(d.year + d.month // 12, d.month % 12 + 1, 1) - timedelta(days=1)


def add_months(d: date, n: int) -> date:
    """Last day of the month ``n`` months after ``d``'s month (month-end arithmetic)."""
    y, m = divmod(d.year * 12 + d.month - 1 + n, 12)
    return month_end(date(y, m + 1, 1))


def last_session_of_month(d: date) -> date:
    return nyse_calendar.last_session_of_month(d.year, d.month)


def roll_expr(col: str, strict: bool) -> pl.Expr:
    """Map a date column to the first session after (``strict``) or on-or-after it."""
    f = session_after if strict else on_or_after
    return pl.col(col).map_elements(f, return_dtype=pl.Date)


# --------------------------------------------------------------------------------------------
# Universe nodes
# --------------------------------------------------------------------------------------------


def members() -> pl.DataFrame:
    """Every (formation month, member): formation_date, effective_start / end, security_id,
    cik, sic_code, ticker, name and adv (60-session median dollar volume), as of the
    formation date."""
    return (
        pl.read_parquet(UNIVERSE_PATH)
        .filter(pl.col("member"))
        .select(
            "formation_date",
            "effective_start",
            "effective_end",
            "security_id",
            "cik",
            "sic_code",
            "ticker",
            "name",
            "adv",
        )
    )


def ever_members() -> list[str]:
    """Securities that were universe members at some formation date: the graph's nodes.

    Edges are stored among all of them; ``graph.neighbors`` keeps only the members of the
    query session, so who joins the universe later never shapes a neighbour list."""
    return sorted(members()["security_id"].unique().to_list())


def members_on(asof: date) -> pl.DataFrame:
    """Members tradable on session ``asof`` (latest formation date strictly before it)."""
    m = members()
    f = m.filter(pl.col("formation_date") < asof)["formation_date"].max()
    if f is None:
        return m.clear()
    return m.filter(pl.col("formation_date") == f)


def security_ciks() -> pl.DataFrame:
    """Validated CIK history: security_id, cik (10-digit string), cik_int, first, last."""
    return pl.read_parquet(SECURITY_CIKS_PATH).with_columns(
        pl.col("cik").cast(pl.Int64).alias("cik_int")
    )


def company_pairs(ids: list[str] | None = None) -> pl.DataFrame:
    """(a, b) pairs of distinct securities that share a validated CIK at any time: two
    lines of one company (GOOG/GOOGL, BRK.A/BRK.B) or a company and its predecessor shell.
    Edges between them are dropped everywhere."""
    sc = security_ciks().select("security_id", "cik")
    if ids is not None:
        sc = sc.filter(pl.col("security_id").is_in(ids))
    p = sc.join(sc, on="cik", suffix="_b").filter(pl.col("security_id") != pl.col("security_id_b"))
    return p.select(pl.col("security_id").alias("a"), pl.col("security_id_b").alias("b")).unique()


def drop_same_company(edges: pl.DataFrame) -> pl.DataFrame:
    pairs = company_pairs()
    return edges.filter(pl.col("src_id") != pl.col("dst_id")).join(
        pairs, left_on=["src_id", "dst_id"], right_on=["a", "b"], how="anti"
    )


# --------------------------------------------------------------------------------------------
# Edge tables
# --------------------------------------------------------------------------------------------


def symmetric(pairs: pl.DataFrame, a: str = "a", b: str = "b") -> pl.DataFrame:
    """Both directions of undirected pairs listed once (columns renamed to src_id / dst_id)."""
    one = pairs.rename({a: "src_id", b: "dst_id"})
    two = pairs.rename({a: "dst_id", b: "src_id"}).select(one.columns)
    return pl.concat([one, two])


def top_k(edges: pl.DataFrame, k: int | None, by: str = "weight") -> pl.DataFrame:
    """The ``k`` heaviest edges per (period, src_id), with their ``rank`` (1 = heaviest).
    Ties break on a ``tie`` column when there is one (larger first: SIC peers by dollar
    volume), then on dst_id, so the result is deterministic."""
    keys, desc = ["period", "src_id", by], [False, False, True]
    if "tie" in edges.columns:
        keys, desc = keys + ["tie"], desc + [True]
    e = edges.sort([*keys, "dst_id"], descending=[*desc, False], nulls_last=True)
    e = e.with_columns(pl.int_range(1, pl.len() + 1).over("period", "src_id").cast(pl.Int32)
                       .alias("rank"))  # fmt: skip
    return e if k is None else e.filter(pl.col("rank") <= k)


def finish(edges: pl.DataFrame, k: int | None = None, by: str = "weight") -> pl.DataFrame:
    """Drop self and same-company edges, keep the top ``k`` per source and period, cast the
    common columns and put them first."""
    e = drop_same_company(edges)
    e = top_k(e, k, by=by)
    e = e.with_columns([pl.col(c).cast(t) for c, t in EDGE_SCHEMA.items()])
    extra = [c for c in e.columns if c not in EDGE_SCHEMA]
    return e.select(*EDGE_COLS, *extra).sort("period", "src_id", "rank")


def write_edges(kind: str, edges: pl.DataFrame) -> Path:
    for c in EDGE_COLS:
        if c not in edges.columns:
            raise ValueError(f"edges_{kind}: missing column {c}")
    bad = edges.filter(pl.col("known") <= pl.col("period")).height
    if bad:  # every period (window, quarter, year, formation date) ends before it is known
        raise ValueError(f"edges_{kind}: {bad} rows known on or before their period end")
    path = edges_path(kind)
    write_parquet_atomic(edges, path)
    log.info("links: %s -> %d edges, %d periods", path.name, edges.height,
             edges["period"].n_unique())  # fmt: skip
    return path


def load_edges(kind: str) -> pl.DataFrame:
    return pl.read_parquet(edges_path(kind))
