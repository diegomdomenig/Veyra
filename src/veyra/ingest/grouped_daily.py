"""Grouped daily bars: one API call returns every US stock's daily bar for one date.

Stored unadjusted (``adjusted=false``); split/dividend adjustment happens in a later layer.

Layout: ``data/raw/grouped_daily/YYYY/YYYY-MM-DD.parquet``. A weekday with no data (a market
holiday) is stored as a zero-row file, so "file exists" means "date fetched"; an empty answer
for a NYSE session is not stored, so the next run asks again. The trading calendar is the set of
dates whose file has rows.

Note: from 2026-12-07 onward Massive defines a daily bar as 21:00 ET the previous evening to
20:00 ET (overnight session included). Bars before that date cover the regular calendar day.
"""

from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, timedelta
from pathlib import Path

import polars as pl
from tqdm import tqdm

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.massive import MassiveClient
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)


DIR = config.RAW_DIR / "grouped_daily"

SCHEMA = {
    "date": pl.Date,
    "ticker": pl.String,
    "open": pl.Float64,
    "high": pl.Float64,
    "low": pl.Float64,
    "close": pl.Float64,
    "volume": pl.Float64,
    "vwap": pl.Float64,
    "transactions": pl.Int64,
    "timestamp_ms": pl.Int64,
}
RENAME = {
    "T": "ticker",
    "o": "open",
    "h": "high",
    "l": "low",
    "c": "close",
    "v": "volume",
    "vw": "vwap",
    "n": "transactions",
    "t": "timestamp_ms",
}


def path_for(d: date) -> Path:
    return DIR / f"{d.year}" / f"{d.isoformat()}.parquet"


def weekdays(start: date, end: date) -> list[date]:
    out, d = [], start
    while d <= end:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def fetch_day(client: MassiveClient, d: date) -> pl.DataFrame:
    doc = client.get(
        f"/v2/aggs/grouped/locale/us/market/stocks/{d.isoformat()}",
        {"adjusted": "false", "include_otc": "false"},
    )
    rows = doc.get("results") or []
    if not rows:
        return pl.DataFrame(schema=SCHEMA)
    df = pl.DataFrame(rows, infer_schema_length=None).rename(RENAME, strict=False)
    for col in SCHEMA:
        if col not in df.columns:
            df = df.with_columns(pl.lit(None).alias(col))
    df = df.with_columns(pl.lit(d).alias("date"))
    return df.select([pl.col(c).cast(t) for c, t in SCHEMA.items()]).sort("ticker")


def ingest(
    start: date = config.HISTORY_START,
    end: date | None = None,
    workers: int = 16,
    force: bool = False,
    refresh_days: int = 5,
) -> dict[str, int]:
    """Download every weekday in [start, end] that is not already on disk.

    The most recent ``refresh_days`` calendar days are always re-fetched, because late
    corrections can land after the first download.
    """
    end = end or config.last_complete_session()
    refresh_from = end - timedelta(days=refresh_days)
    todo = [
        d for d in weekdays(start, end) if force or d >= refresh_from or not path_for(d).exists()
    ]
    log.info("grouped daily: %d dates to fetch (%s .. %s)", len(todo), start, end)
    stats = {"fetched": 0, "empty": 0, "rows": 0}
    if not todo:
        return stats

    def fetch_and_store(client: MassiveClient, d: date) -> int:
        df = fetch_day(client, d)
        if df.is_empty() and nyse_calendar.is_session(d):
            log.warning("grouped daily: no bars served for the session %s; not stored", d)
            return 0
        write_parquet_atomic(df, path_for(d))
        return df.height

    with MassiveClient(max_connections=workers) as client, ThreadPoolExecutor(workers) as pool:
        futures = [pool.submit(fetch_and_store, client, d) for d in todo]
        for fut in tqdm(as_completed(futures), total=len(futures), desc="grouped daily"):
            n = fut.result()
            stats["fetched"] += 1
            stats["rows"] += n
            stats["empty"] += n == 0
    return stats


def trading_days() -> list[date]:
    """Dates with at least one bar on disk (the trading calendar)."""
    files = sorted(DIR.glob("*/*.parquet"))
    if not files:
        raise RuntimeError("no grouped daily data on disk; run `veyra ingest grouped-daily` first")
    days = (
        pl.scan_parquet(DIR / "*" / "*.parquet")
        .select("date")
        .unique()
        .collect()
        .get_column("date")
        .sort()
    )
    return days.to_list()
