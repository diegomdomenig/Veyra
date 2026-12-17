"""Shared pieces of the Benzinga datasets: raw JSONL storage, the known-date rule and
point-in-time ticker mapping."""

from __future__ import annotations

import gzip
import json
import os
import uuid
from collections.abc import Iterable
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.sec.filings import known_from

RAW_DIR = config.RAW_DIR / "benzinga"
CLEAN_DIR = config.DATA_DIR / "clean" / "benzinga"
TICKER_MAP_PATH = config.DATA_DIR / "clean" / "ticker_map.parquet"
TICKER_GRACE_DAYS = 3  # a date this close outside a ticker segment still maps to it


def write_jsonl_gz(rows: Iterable[dict], path: Path) -> int:
    """Write rows as gzipped JSON lines, atomically (temp file then rename)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    n = 0
    try:
        with gzip.open(tmp, "wt", encoding="utf-8", compresslevel=6) as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")))
                fh.write("\n")
                n += 1
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()
    return n


def read_jsonl_gz(path: Path) -> list[dict]:
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def sessions() -> pl.Series:
    """NYSE sessions with bars (``veyra.clean.identity.load_calendar``)."""
    from veyra.clean import identity

    return identity.load_calendar()["date"]


def known_session(ts_utc: pl.Expr, cal: pl.Series) -> pl.Expr:
    """First session a strategy deciding at 15:30 New York time (12:30 on an early close) can
    use something public at ``ts_utc``: the New York date if before that day's cutoff, else
    the next day (the SEC rule, ``veyra.sec.filings.known_from``), then rolled forward to a
    session of ``cal``. Dates past the end of ``cal`` roll to the next weekday."""
    d = known_from(ts_utc)
    return roll_to_session(d, cal)


def roll_to_session(d: pl.Expr, cal: pl.Series) -> pl.Expr:
    """The first session of ``cal`` on or after date ``d`` (next weekday past its end)."""
    cal = cal.drop_nulls().unique().sort()
    last = cal[-1] if len(cal) else date(1900, 1, 1)
    rolled = d.map_batches(lambda s: _roll(s, cal), return_dtype=pl.Date)
    return (
        pl.when(d > pl.lit(last)).then(d.dt.add_business_days(0, roll="forward")).otherwise(rolled)
    )


def _roll(s: pl.Series, cal: pl.Series) -> pl.Series:
    if len(cal) == 0:
        return s.dt.add_business_days(0, roll="forward")
    i = cal.search_sorted(s.fill_null(cal[0]), side="left").clip(0, len(cal) - 1)
    out = cal.gather(i)
    return pl.Series(s.name, out, dtype=pl.Date).set(s.is_null(), None)


def norm_ticker(t: pl.Expr) -> pl.Expr:
    """Benzinga writes share classes as ``BRK-B`` or ``BRK.B``; ours are ``BRK.B``."""
    return t.str.strip_chars().str.to_uppercase().str.replace_all("-", ".", literal=True)


def ticker_map() -> pl.DataFrame:
    return pl.read_parquet(
        TICKER_MAP_PATH, columns=["security_id", "ticker", "start_date", "end_date", "name"]
    )


def map_pit(keys: pl.DataFrame, tmap: pl.DataFrame, grace: int = TICKER_GRACE_DAYS) -> pl.DataFrame:
    """Point-in-time ticker mapping.

    ``keys`` has columns ``ticker`` and ``date``; returns them with ``security_id`` (null if
    unmapped): the security that traded under ``ticker`` on ``date``. A date up to ``grace``
    days outside a segment (weekend news before a listing, a release the day after the last
    bar) still maps; a segment containing the date wins over a nearby one."""
    k = keys.select("ticker", "date").unique()
    j = (
        k.join(tmap.select("ticker", "security_id", "start_date", "end_date"), on="ticker")
        .with_columns(
            pl.max_horizontal(
                (pl.col("start_date") - pl.col("date")).dt.total_days(),
                (pl.col("date") - pl.col("end_date")).dt.total_days(),
                pl.lit(0),
            ).alias("_dist")
        )
        .filter(pl.col("_dist") <= grace)
        .sort("_dist", pl.col("start_date"), descending=[False, True])
        .unique(["ticker", "date"], keep="first", maintain_order=True)
        .select("ticker", "date", "security_id")
    )
    return k.join(j, on=["ticker", "date"], how="left")
