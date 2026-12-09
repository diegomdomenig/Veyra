"""Point-in-time ticker details: SIC code, list date, name, shares outstanding.

``/v3/reference/tickers/{ticker}?date=`` answers as of that date (Equinix is SIC 4813,
telecom, in 2013 and 6798, REIT, from 2015). Two request sets:

- **monthly**: every liquid ticker on each month's last session (close >= $3, 60-session
  median dollar volume >= $2M). The universe uses SIC and name to drop REITs and
  partnerships as of each formation date; research can use SIC industries and shares
  outstanding.
- **listings**: the first bar of every segment that price continuity could link into (see
  ``identity.find_links``). A ``list_date`` on that bar marks a new listing, not a rename.

Layout: ``data/raw/ticker_details/monthly/YYYY-MM-DD.parquet`` (a file per month-end; it
exists = done) and ``data/raw/ticker_details/listings.parquet`` (incremental). A ticker Massive
does not know on that date is stored with ``found = false``.
"""

from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import date

import polars as pl
from tqdm import tqdm

from veyra import config
from veyra.ingest import grouped_daily
from veyra.ingest.storage import write_parquet_atomic
from veyra.massive import MassiveClient, NotFound
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)

DIR = config.RAW_DIR / "ticker_details"
MONTHLY_DIR = DIR / "monthly"
LISTINGS_PATH = DIR / "listings.parquet"

MIN_CLOSE = 3.0
MIN_ADV = 2e6
ADV_WINDOW = 60

TEXT_FIELDS = [
    "name",
    "type",
    "cik",
    "composite_figi",
    "share_class_figi",
    "primary_exchange",
    "sic_code",
    "sic_description",
    "list_date",
    "delisted_utc",
]
NUM_FIELDS = ["share_class_shares_outstanding", "weighted_shares_outstanding"]
SCHEMA = {
    "ticker": pl.String,
    "date": pl.Date,
    "found": pl.Boolean,
    **{f: pl.String for f in TEXT_FIELDS},
    **{f: pl.Float64 for f in NUM_FIELDS},
}


def fetch(client: MassiveClient, ticker: str, d: date) -> dict:
    row: dict = {"ticker": ticker, "date": d, "found": True}
    try:
        res = client.get(f"/v3/reference/tickers/{ticker}", params={"date": d.isoformat()})
        res = res.get("results") or {}
    except NotFound:
        row["found"] = False
        res = {}
    for f in TEXT_FIELDS:
        v = res.get(f)
        row[f] = None if v is None else str(v)
    for f in NUM_FIELDS:
        v = res.get(f)
        row[f] = float(v) if isinstance(v, int | float) else None
    return row


def _fetch_all(
    client: MassiveClient, pool: ThreadPoolExecutor, reqs: list[tuple[str, date]]
) -> pl.DataFrame:
    rows = list(pool.map(lambda r: fetch(client, *r), reqs))
    return pl.DataFrame(rows, schema=SCHEMA, orient="row")


def month_end_requests() -> dict[date, list[str]]:
    """Liquid tickers on the last session of every complete month, from the raw bars."""
    days = grouped_daily.trading_days()
    cal = pl.DataFrame({"date": days}).with_row_index("di")
    data_end = days[-1]
    ends = (
        cal.group_by(pl.col("date").dt.strftime("%Y-%m").alias("ym"))
        .agg(pl.col("date").max(), pl.col("di").max())
        .filter(
            (pl.col("date") < data_end)
            | (pl.col("date") == nyse_calendar.last_session_of_month(data_end.year, data_end.month))
        )
    )
    liquid = (
        pl.scan_parquet(grouped_daily.DIR / "*" / "*.parquet")
        .select(
            "ticker", "date", "close", (pl.coalesce("vwap", "close") * pl.col("volume")).alias("dv")
        )
        .join(cal.lazy(), on="date")
        .sort("ticker", "di")
        .with_columns(
            pl.col("dv")
            .rolling_median_by("di", window_size=f"{ADV_WINDOW}i")
            .over("ticker")
            .alias("adv")
        )
        .join(ends.lazy().select("di"), on="di")
        .filter((pl.col("close") >= MIN_CLOSE) & (pl.col("adv") >= MIN_ADV))
        .select("date", "ticker")
        .collect()
    )
    return {
        d: sorted(g["ticker"].to_list())
        for (d,), g in liquid.sort("date").group_by("date", maintain_order=True)
    }


def ingest_monthly(workers: int = 32, force: bool = False) -> dict[str, int]:
    reqs = month_end_requests()
    todo = {d: t for d, t in reqs.items() if force or not (MONTHLY_DIR / f"{d}.parquet").exists()}
    log.info("ticker details: %d of %d month-ends to fetch", len(todo), len(reqs))
    n = 0
    with MassiveClient(max_connections=workers) as client, ThreadPoolExecutor(workers) as pool:
        for d, tickers in tqdm(todo.items(), desc="details (monthly)"):
            df = _fetch_all(client, pool, [(t, d) for t in tickers])
            write_parquet_atomic(df, MONTHLY_DIR / f"{d}.parquet")
            n += df.height
    return {"month_ends": len(reqs), "fetched_month_ends": len(todo), "requests": n}


def ingest_listings(workers: int = 32, force: bool = False) -> dict[str, int]:
    from veyra.clean import identity

    reqs = identity.listing_requests()
    existing = pl.DataFrame(schema=SCHEMA)
    if LISTINGS_PATH.exists() and not force:
        existing = pl.read_parquet(LISTINGS_PATH)
    todo = reqs.join(existing.select("ticker", "date"), on=["ticker", "date"], how="anti")
    log.info(
        "ticker details: %d listing starts to fetch (%d on disk)", todo.height, existing.height
    )
    if todo.height:
        with MassiveClient(max_connections=workers) as client, ThreadPoolExecutor(workers) as pool:
            new = _fetch_all(client, pool, todo.rows())
        existing = pl.concat([existing, new]).sort("ticker", "date")
        write_parquet_atomic(existing, LISTINGS_PATH)
    return {"listing_requests": reqs.height, "fetched": todo.height}


def ingest(workers: int = 32, force: bool = False) -> dict[str, dict[str, int]]:
    return {
        "monthly": ingest_monthly(workers, force),
        "listings": ingest_listings(workers, force),
    }


def _typed(df: pl.DataFrame | pl.LazyFrame):
    return df.with_columns(pl.col("list_date").str.to_date(strict=False))


def scan_monthly() -> pl.LazyFrame:
    """Month-end details of liquid tickers: (ticker, date, sic_code, name, ...)."""
    return _typed(pl.scan_parquet(MONTHLY_DIR / "*.parquet"))


def load_listings() -> pl.DataFrame | None:
    if not LISTINGS_PATH.exists():
        return None
    return _typed(pl.read_parquet(LISTINGS_PATH))
