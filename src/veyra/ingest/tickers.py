"""Ticker reference data.

1. Point-in-time snapshots: ``/v3/reference/tickers?date=D`` for the last trading day of every
   month. This returns the tickers that were listed on D, including names delisted since, and
   resolves reused symbols (e.g. WM = Washington Mutual in 2008). All security types are kept;
   filtering to common stock happens later.
   Layout: ``data/raw/tickers_snapshots/YYYY-MM-DD.parquet``.

2. Current master: every ticker today, active and inactive (with ``delisted_utc``).
   Layout: ``data/raw/tickers_master/<fetch-date>/{active,inactive}.parquet``.
"""

from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

import polars as pl
from tqdm import tqdm

from veyra import config
from veyra.ingest import grouped_daily
from veyra.ingest.storage import rows_to_frame, with_fetch_time, write_parquet_atomic
from veyra.massive import MassiveClient

log = logging.getLogger(__name__)

SNAP_DIR = config.RAW_DIR / "tickers_snapshots"
MASTER_DIR = config.RAW_DIR / "tickers_master"


def month_end_trading_days(days: list[date], include_partial_month: bool = False) -> list[date]:
    """Last trading day of each month. The current, unfinished month is dropped by default."""
    last: dict[tuple[int, int], date] = {}
    for d in days:
        last[(d.year, d.month)] = max(d, last.get((d.year, d.month), d))
    out = sorted(last.values())
    if not include_partial_month and out:
        latest_complete = config.last_complete_session()
        if (out[-1].year, out[-1].month) == (latest_complete.year, latest_complete.month):
            out = out[:-1]
    return out


def snapshot_path(d: date) -> Path:
    return SNAP_DIR / f"{d.isoformat()}.parquet"


def fetch_snapshot(client: MassiveClient, d: date) -> pl.DataFrame:
    rows = client.fetch_all(
        "/v3/reference/tickers",
        {"market": "stocks", "date": d.isoformat(), "limit": 1000},
    )
    if not rows:
        raise RuntimeError(f"ticker snapshot {d}: the API served no rows")
    df = rows_to_frame(rows)
    return with_fetch_time(df.with_columns(pl.lit(d).alias("snapshot_date")))


def ingest_snapshots(workers: int = 8, force: bool = False) -> dict[str, int]:
    dates = month_end_trading_days(grouped_daily.trading_days())
    todo = [d for d in dates if force or not snapshot_path(d).exists()]
    log.info("ticker snapshots: %d of %d month-ends to fetch", len(todo), len(dates))
    stats = {"snapshots": 0, "rows": 0}

    def fetch_and_store(client: MassiveClient, d: date) -> int:
        df = fetch_snapshot(client, d)
        write_parquet_atomic(df, snapshot_path(d))
        return df.height

    with MassiveClient(max_connections=workers) as client, ThreadPoolExecutor(workers) as pool:
        futures = [pool.submit(fetch_and_store, client, d) for d in todo]
        for fut in tqdm(as_completed(futures), total=len(futures), desc="ticker snapshots"):
            stats["snapshots"] += 1
            stats["rows"] += fut.result()
    return stats


def ingest_master() -> dict[str, int]:
    out_dir = MASTER_DIR / date.today().isoformat()
    frames = {}
    with MassiveClient() as client:
        for label, active in (("active", "true"), ("inactive", "false")):
            rows = client.fetch_all(
                "/v3/reference/tickers", {"market": "stocks", "active": active, "limit": 1000}
            )
            if not rows:
                raise RuntimeError(f"ticker master {label}: the API served no rows")
            frames[label] = with_fetch_time(rows_to_frame(rows))
            log.info("ticker master %s: %d rows", label, len(rows))
    # written once both are in: ``latest_master_dir`` reads the newest folder, complete or not
    for label, df in frames.items():
        write_parquet_atomic(df, out_dir / f"{label}.parquet")
    return {label: df.height for label, df in frames.items()}


def latest_master_dir() -> Path:
    dirs = sorted(p for p in MASTER_DIR.glob("*") if p.is_dir())
    if not dirs:
        raise RuntimeError("no ticker master on disk; run `veyra ingest tickers-master` first")
    return dirs[-1]
