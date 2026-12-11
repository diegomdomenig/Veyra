"""Checks on the macro layer, as markdown: per-series coverage and vintage depth, revision
examples, release-date agreement, and the other tables' coverage.

``write(path)`` defaults to ``data/clean/macro/report.md``.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

import polars as pl

from veyra.macro import calendar, cboe, fred, surveys

DEFAULT_PATH = fred.CLEAN_DIR / "report.md"
BACKTEST_START = date(2004, 1, 1)


def _md(df: pl.DataFrame) -> str:
    cols = df.columns
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in df.iter_rows():
        lines.append("| " + " | ".join("" if v is None else str(v) for v in r) + " |")
    return "\n".join(lines)


def series_table(v: pl.DataFrame, meta: pl.DataFrame) -> pl.DataFrame:
    per = v.group_by("series_id").agg(
        pl.len().alias("rows"),
        pl.col("date").n_unique().alias("obs"),
        pl.col("known").min().alias("first_known"),
        pl.col("known_est").min().alias("first_known_est"),
    )
    return (
        meta.join(per, on="series_id", how="left")
        .select(
            "theme",
            "series_id",
            "kind",
            "frequency",
            "observation_start",
            "observation_end",
            "obs",
            "n_vintages",
            "first_vintage",
            "rows",
            "median_lag_days",
            "n_backfill_obs",
            "first_known",
            "first_known_est",
            "release_et",
            "note",
        )  # fmt: skip
        .with_columns(pl.col("median_lag_days").round(1))
        .sort("theme", "series_id")
    )


def revision_example(v: pl.DataFrame, sid: str, obs: date) -> pl.DataFrame:
    return (
        v.filter((pl.col("series_id") == sid) & (pl.col("date") == obs))
        .sort("realtime_start")
        .select("series_id", "date", "value", "realtime_start", "realtime_end", "known")
    )


def release_agreement(v: pl.DataFrame, meta: pl.DataFrame, rel: pl.DataFrame) -> pl.DataFrame:
    """Share of first prints (since 2005, after each series' first vintage) whose
    ``realtime_start`` is a FRED release date of the series' release."""
    firsts = (
        v.sort("realtime_start")
        .group_by("series_id", "date")
        .agg(pl.col("realtime_start").first(), pl.col("backfill").first())
        .filter(~pl.col("backfill") & (pl.col("realtime_start") >= date(2005, 1, 1)))
        .join(meta.select("series_id", "release_id", "kind"), on="series_id")
        .filter(pl.col("kind") == "release")
    )
    rd = rel.drop_nulls("release_id").select(
        "release_id", pl.col("date").alias("realtime_start"), pl.lit(True).alias("hit")
    )
    return (
        firsts.join(rd, on=["release_id", "realtime_start"], how="left")
        .group_by("series_id")
        .agg(pl.len().alias("first_prints"), pl.col("hit").fill_null(False).mean().alias("share"))
        .with_columns(pl.col("share").round(3))
        .sort("share")
    )


def build_report() -> str:
    v = pl.read_parquet(fred.VINTAGES_PATH)
    meta = pl.read_parquet(fred.SERIES_PATH)
    out = ["# Macro layer checks", ""]
    out += [
        f"{meta.height} FRED series, {v.height:,} vintage rows. `first_known` is the first "
        "session a strict as-of can use (ALFRED's first vintage for backfilled history); "
        "`first_known_est` uses the estimated dates of backfilled observations.",
        "",
    ]
    tbl = series_table(v, meta)
    late = tbl.filter(pl.col("first_known") > BACKTEST_START)
    out += ["## Series", "", _md(tbl), ""]
    out += [
        f"## Strictly usable only after {BACKTEST_START} ({late.height} series)",
        "",
        _md(late.select("series_id", "first_vintage", "first_known", "first_known_est", "note")),
        "",
    ]
    out += ["## Revision examples", ""]
    for sid, d in [
        ("PAYEMS", date(2020, 4, 1)),
        ("PAYEMS", date(2023, 3, 1)),
        ("GDPC1", date(2008, 10, 1)),
        ("INDPRO", date(2008, 9, 1)),
        ("ICSA", date(2020, 3, 28)),
        ("CPIAUCSL", date(2021, 6, 1)),
    ]:
        ex = revision_example(v, sid, d)
        if ex.height:
            out += [f"**{sid} {d}**", "", _md(ex), ""]
    if calendar.RELEASES_PATH.exists():
        rel = pl.read_parquet(calendar.RELEASES_PATH)
        agree = release_agreement(v, meta, rel)
        out += [
            "## First prints dated on a FRED release date (since 2005)",
            "",
            "A share below 1 means FRED loaded some releases a day or more late (the known "
            "date is then conservative) or the release calendar is incomplete.",
            "",
            _md(agree),
            "",
        ]
        fo = pl.read_parquet(calendar.FOMC_PATH)
        out += [
            "## FOMC",
            "",
            f"{fo.height} meetings/calls {fo['meeting_start'].min()} to "
            f"{fo['meeting_end'].max()}; {fo['statement_date'].drop_nulls().len()} statements "
            f"({fo.filter(pl.col('statement_date').is_not_null() & pl.col('statement_et').is_null()).height} "
            "with unknown time, counted from the next session).",
            "",
        ]
    if cboe.CBOE_PATH.exists():
        c = pl.read_parquet(cboe.CBOE_PATH)
        cov = c.group_by("index").agg(
            pl.col("date").min().alias("first"), pl.col("date").max().alias("last"), pl.len()
        )
        out += ["## Cboe", "", _md(cov.sort("index")), ""]
    if surveys.SURVEYS_PATH.exists():
        s = pl.read_parquet(surveys.SURVEYS_PATH)
        cov = s.group_by("source").agg(
            pl.col("series").n_unique().alias("series"),
            pl.col("period").min().alias("first_period"),
            pl.col("released").max().alias("last_release"),
            pl.col("release_estimated").mean().round(3).alias("share_estimated"),
            pl.len().alias("rows"),
        )
        out += ["## Surveys", "", _md(cov.sort("source")), ""]
    return "\n".join(out)


def write(path: Path = DEFAULT_PATH) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_report(), encoding="utf-8")
    return path
