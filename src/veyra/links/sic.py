"""SIC industry-peer edges: the baseline every other edge kind is compared with.

Each formation month, members sharing a 2-digit SIC code are linked; ``level`` is the
number of leading digits they share (2, 3 or 4) and ``weight`` = level / 4 (0.5, 0.75, 1).
Filter on ``level == 4`` for 4-digit peers. Equal weights rank by the peer's
60-session median dollar volume at the formation date (``tie``), so top-k lists hold the
largest peers rather than the alphabetically first.

**Point in time.** SIC codes are those of the universe table, taken from Massive's ticker
details as of the formation date (``veyra.universe``), so the edges of a formation month are
``known`` from its first session (``effective_start``) and ``period`` is the formation date.
About 8% of member-months have no SIC code there (mostly before 2016 and in 2022 on); they
take the security's latest earlier code (``sic_source = "carried"``), else its first later
one (``"backfilled"``: hindsight, but SIC codes rarely change; filter it out if needed).
"""

from __future__ import annotations

import polars as pl

from veyra.links import common


def member_sics() -> pl.DataFrame:
    """Members per formation date with a filled SIC code and its source."""
    m = common.members().select("formation_date", "effective_start", "security_id", "sic_code",
                                "adv")  # fmt: skip
    m = m.with_columns(
        pl.when(pl.col("sic_code").str.contains(r"^\d{4}$")).then(pl.col("sic_code")).alias("sic")
    ).sort("security_id", "formation_date")
    m = m.with_columns(
        pl.col("sic").forward_fill().over("security_id").alias("ff"),
        pl.col("sic").backward_fill().over("security_id").alias("bf"),
    )
    return m.select(
        "formation_date", "effective_start", "security_id", "adv",
        pl.coalesce("sic", "ff", "bf").alias("sic"),
        pl.when(pl.col("sic").is_not_null()).then(pl.lit("pit"))
        .when(pl.col("ff").is_not_null()).then(pl.lit("carried"))
        .when(pl.col("bf").is_not_null()).then(pl.lit("backfilled")).alias("sic_source"),
    ).filter(pl.col("sic").is_not_null() & (pl.col("sic") != "0000"))  # fmt: skip


def edges_from_sics(ms: pl.DataFrame) -> pl.DataFrame:
    """Directed edges between same-SIC2 members of each formation date."""
    x = ms.with_columns(pl.col("sic").str.slice(0, 2).alias("s2"))
    left = x.select("formation_date", "effective_start", "s2",
                    pl.col("security_id").alias("src_id"), pl.col("sic").alias("sic_src"),
                    pl.col("sic_source").alias("src_source"))  # fmt: skip
    right = x.select("formation_date", "s2", pl.col("security_id").alias("dst_id"),
                     pl.col("adv").alias("tie"),
                     pl.col("sic").alias("sic_dst"), pl.col("sic_source").alias("dst_source"))  # fmt: skip
    e = left.join(right, on=["formation_date", "s2"]).filter(pl.col("src_id") != pl.col("dst_id"))
    level = (
        pl.when(pl.col("sic_src") == pl.col("sic_dst")).then(4)
        .when(pl.col("sic_src").str.slice(0, 3) == pl.col("sic_dst").str.slice(0, 3)).then(3)
        .otherwise(2)
    )  # fmt: skip
    return e.with_columns(level.cast(pl.Int8).alias("level")).select(
        "src_id", "dst_id", (pl.col("level") / 4.0).alias("weight"),
        pl.col("formation_date").alias("period"), pl.col("effective_start").alias("known"),
        "level", "sic_src", "sic_dst", "tie",
        ((pl.col("src_source") == "pit") & (pl.col("dst_source") == "pit")).alias("pit"),
    )  # fmt: skip


def build() -> pl.DataFrame:
    """Write ``edges_sic.parquet`` (all same-SIC2 pairs, no top-k cut)."""
    e = common.finish(edges_from_sics(member_sics()), k=None)
    common.write_edges("sic", e)
    return e
