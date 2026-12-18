"""Point-in-time ticker details: SIC code, list date, name, shares outstanding.

``/v3/reference/tickers/{ticker}?date=`` answers as of that date (Equinix is SIC 4813,
telecom, in 2013 and 6798, REIT, from 2015). Two request sets:

- **monthly**: every liquid ticker on each month's last session (close >= $3, 60-session
  median dollar volume >= $2M). The universe uses SIC and name to drop REITs and
  partnerships as of each formation date; research can use SIC industries and shares
  outstanding.
- **candidates**: universe candidates the monthly set misses, on the same month-ends. The
  top-N's floor falls far below ``MIN_ADV`` ($0.29M ADV in 2009), and a candidate without
  details has no point-in-time name, type or SIC. Needs the clean layer (identity, prices),
  so it runs after the monthly set, as a top-up (``ingest_candidates``).
- **listings**: the first bar of every segment that price continuity could link into (see
  ``identity.find_links``). A ``list_date`` on that bar marks a new listing, not a rename.

Layout: ``data/raw/ticker_details/monthly/YYYY-MM-DD.parquet`` (a file per month-end; it
exists = done), ``monthly/YYYY-MM-DD.cN.parquet`` (candidate top-ups, added beside it; done =
the (ticker, date) is in any file; ``scan_monthly`` keeps one row per pair) and
``data/raw/ticker_details/listings.parquet`` (incremental). A ticker Massive does not know on
that date is stored with ``found = false``.
"""

from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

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
# Candidates are covered down to this eligible rank: the selection buffer (1.2 x size) plus
# room for the names the new details exclude, which pull lower-ranked names up.
CANDIDATE_RANK = round(1.3 * config.UNIVERSE_SIZE)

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


def on_disk() -> pl.DataFrame:
    """(ticker, date) of every month-end detail already fetched, found or not."""
    if not MONTHLY_DIR.exists():
        return pl.DataFrame(schema={"ticker": pl.String, "date": pl.Date})
    return pl.scan_parquet(MONTHLY_DIR / "*.parquet").select("ticker", "date").unique().collect()


def sample_candidates(scope: pl.DataFrame, done: pl.DataFrame, every: int = 1) -> pl.DataFrame:
    """(ticker, date) to fetch: rows of ``scope`` (formation_date, security_id, ticker) not in
    ``done`` (ticker, date). ``every`` > 1 keeps only months divisible by it (3: quarter-ends)
    plus each (security, ticker)'s first month in scope; the universe carries a security's
    last earlier name over the months between."""
    if 12 % every:
        raise ValueError(f"every must divide 12, got {every}")
    first = pl.col("formation_date").min().over("security_id", "ticker")
    keep = (pl.col("formation_date").dt.month() % every == 0) | (pl.col("formation_date") == first)
    return (
        scope.filter(keep)
        .select("ticker", pl.col("formation_date").alias("date"))
        .unique()
        .join(done, on=["ticker", "date"], how="anti")
        .sort("date", "ticker")
    )


def candidate_requests(every: int = 1, limit: int = CANDIDATE_RANK) -> pl.DataFrame:
    """Universe candidates (``universe.details_scope`` down to eligible rank ``limit``, ranked
    with the details on disk) without details on disk, on months whose monthly file exists
    (``ingest_monthly`` first, so the two never fetch the same pair)."""
    from veyra import universe
    from veyra.clean import identity

    cal = identity.load_calendar()
    ranked = universe.candidates(cal, universe.formation_dates(cal), identity.load_master())
    scope = universe.details_scope(ranked, limit)
    reqs = sample_candidates(scope, on_disk(), every)
    months = {d for d in reqs["date"].unique().to_list() if (MONTHLY_DIR / f"{d}.parquet").exists()}
    skipped = reqs.filter(~pl.col("date").is_in(months))
    if skipped.height:
        log.warning(
            "ticker details: %d candidate requests on %d month-ends without a monthly file "
            "skipped; run ingest_monthly first",
            skipped.height,
            skipped["date"].n_unique(),
        )
    return reqs.filter(pl.col("date").is_in(months))


def _top_up_path(d: date) -> Path:
    n = 1
    while (MONTHLY_DIR / f"{d}.c{n}.parquet").exists():
        n += 1
    return MONTHLY_DIR / f"{d}.c{n}.parquet"


def ingest_candidates(
    workers: int = 4, every: int = 1, limit: int = CANDIDATE_RANK, dry_run: bool = False
) -> dict[str, int]:
    """Fetch ``candidate_requests`` into new top-up files beside the month-end files. Adds
    only: existing files are never rewritten. Run it again after new details move the
    ranks (the newly excluded names pull lower names into scope) until nothing is left."""
    reqs = candidate_requests(every, limit)
    by_month = {d: g["ticker"].to_list() for (d,), g in reqs.group_by("date", maintain_order=True)}
    log.info("ticker details: %d candidate requests on %d month-ends", reqs.height, len(by_month))
    if dry_run:
        return {"requests": reqs.height, "month_ends": len(by_month), "fetched": 0}
    n = found = 0
    with MassiveClient(max_connections=workers) as client, ThreadPoolExecutor(workers) as pool:
        for i, (d, tickers) in enumerate(by_month.items(), 1):
            df = _fetch_all(client, pool, [(t, d) for t in tickers])
            write_parquet_atomic(df, _top_up_path(d))
            n += df.height
            found += int(df["found"].sum())
            log.info("ticker details: %s +%d (%d/%d month-ends, %d requests, %d found)",
                     d, df.height, i, len(by_month), n, found)  # fmt: skip
    return {"requests": reqs.height, "month_ends": len(by_month), "fetched": n, "found": found}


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


def _source_rank() -> pl.Expr:
    """0 for a month-end file (``YYYY-MM-DD.parquet``), N for top-up ``YYYY-MM-DD.cN``."""
    return (
        pl.col("_file")
        .str.extract(r"\.c(\d+)\.parquet$", 1)
        .cast(pl.Int64, strict=False)
        .fill_null(0)
    )


def scan_monthly() -> pl.LazyFrame:
    """Month-end details of liquid tickers and universe candidates: (ticker, date, sic_code,
    name, ...), one row per (ticker, date). A pair is in two files only when a forced monthly
    re-fetch repeats one a top-up file holds; the row kept does not depend on file order: a
    found record over a not-found one, then the month-end file (the latest fetch: a top-up
    only asks for pairs no file has, so a month-end file holding the pair was written after
    it), then the earliest top-up."""
    return (
        _typed(pl.scan_parquet(MONTHLY_DIR / "*.parquet", include_file_paths="_file"))
        .with_columns(_source_rank().alias("_src"))
        .sort("ticker", "date", pl.col("found").not_(), "_src", nulls_last=True)
        .unique(["ticker", "date"], keep="first", maintain_order=True)
        .drop("_file", "_src")
    )


def load_listings() -> pl.DataFrame | None:
    if not LISTINGS_PATH.exists():
        return None
    return _typed(pl.read_parquet(LISTINGS_PATH))
