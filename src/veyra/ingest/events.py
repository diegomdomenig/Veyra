"""Ticker-change events (e.g. FB -> META), used to stitch one security's history across
symbol changes.

The endpoint is keyed by composite FIGI (CIK returns 404). Older ticker records often have no
FIGI, so this covers part of history; Phase 2 falls back to CIK-based stitching for the rest.

Layout: ``data/raw/ticker_events.parquet``, one row per (figi, event). A FIGI with no events is
stored as one row with null event fields, so reruns can skip FIGIs already queried.
"""

from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any

import polars as pl
from tqdm import tqdm

from veyra import config
from veyra.ingest import tickers
from veyra.ingest.storage import read_columns, write_parquet_atomic
from veyra.massive import MassiveClient, NotFound

log = logging.getLogger(__name__)

PATH = config.RAW_DIR / "ticker_events.parquet"
STOCK_TYPES = ["CS", "ADRC", "OS"]
SCHEMA = {
    "composite_figi": pl.String,
    "name": pl.String,
    "cik": pl.String,
    "event_type": pl.String,
    "event_date": pl.String,
    "ticker": pl.String,
}


def candidate_figis() -> list[str]:
    """Every composite FIGI of a stock-type security seen in any snapshot or the master."""
    files = sorted(tickers.SNAP_DIR.glob("*.parquet")) + sorted(
        tickers.latest_master_dir().glob("*.parquet")
    )
    df = read_columns(files, ["type", "composite_figi"])
    return sorted(
        df.filter(pl.col("type").is_in(STOCK_TYPES) & pl.col("composite_figi").is_not_null())
        .get_column("composite_figi")
        .unique()
        .to_list()
    )


def fetch_events(client: MassiveClient, figi: str) -> list[dict[str, Any]]:
    try:
        res = client.get(f"/vX/reference/tickers/{figi}/events").get("results") or {}
    except NotFound:
        res = {}
    base = {"composite_figi": figi, "name": res.get("name"), "cik": res.get("cik")}
    events = res.get("events") or []
    if not events:
        return [{**base, "event_type": None, "event_date": None, "ticker": None}]
    out = []
    for ev in events:
        # Each event carries its details under a key named after its type,
        # e.g. {"type": "ticker_change", "ticker_change": {"ticker": "META"}}.
        payload = ev.get(ev.get("type") or "") or {}
        if not isinstance(payload, dict):
            payload = {}
        out.append(
            {
                **base,
                "event_type": ev.get("type"),
                "event_date": ev.get("date"),
                "ticker": payload.get("ticker"),
            }
        )
    return out


def ingest(workers: int = 16, force: bool = False, checkpoint_every: int = 2000) -> dict[str, int]:
    existing = pl.DataFrame(schema=SCHEMA)
    if PATH.exists() and not force:
        existing = pl.read_parquet(PATH)
    done = set(existing.get_column("composite_figi").to_list())
    todo = [f for f in candidate_figis() if f not in done]
    log.info("ticker events: %d FIGIs to query (%d already on disk)", len(todo), len(done))

    new_rows: list[dict[str, Any]] = []

    def flush() -> None:
        nonlocal existing, new_rows
        if new_rows:
            existing = pl.concat([existing, pl.DataFrame(new_rows, schema=SCHEMA)])
            write_parquet_atomic(existing, PATH)
            new_rows = []

    with MassiveClient(max_connections=workers) as client, ThreadPoolExecutor(workers) as pool:
        futures = [pool.submit(fetch_events, client, f) for f in todo]
        for i, fut in enumerate(tqdm(as_completed(futures), total=len(futures), desc="events"), 1):
            new_rows.extend(fut.result())
            if i % checkpoint_every == 0:
                flush()
    flush()
    with_events = existing.filter(pl.col("event_type").is_not_null())
    return {
        "figis": existing.get_column("composite_figi").n_unique(),
        "events": with_events.height,
    }
