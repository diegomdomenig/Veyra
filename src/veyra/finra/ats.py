"""FINRA OTC Transparency: weekly ATS (dark pool) and non-ATS OTC volume per symbol.

**Source.** ``api.finra.org`` dataset ``otcMarket/weeklySummary``, no key needed. Rows with
``summaryTypeCode`` ``ATS_W_SMBL`` (all ATSs together, per symbol and week) and
``OTC_W_SMBL`` (all non-ATS OTC trading: internalisers, wholesalers, per symbol and week).
Per-venue rows (``*_SMBL_FIRM``) are not fetched. Raw CSV pages are kept gzipped under
``data/raw/finra/ats/{type}/{week}_p{n}.csv.gz``.

**History** starts with the week of 2021-12-06: the API keeps a rolling window, and the
companion ``weeklySummaryHistoric`` dataset only serves 2021-12-10 to 2025-12-09. FINRA's
2014-2021 weekly files are not served without an account, so this is a recent-only dataset.

**Point in time.** Each row has FINRA's ``initialPublishedDate``: Tier 1 NMS stocks (S&P 500,
Russell 1000, some ETPs) are published on the Monday two weeks after the week ends (21 days
after the week start, checked for AAPL 2021-2026); Tier 2 and OTC two weeks later. ``known``
is the session after the initial publication date (publication time is not stated).

**Clean table** ``data/clean/finra/ats_weekly.parquet``: week_start, symbol, issue_name,
tier, venue (ATS/OTC), trades, shares, notional, initial_published, last_updated, known,
security_id, map_how.

**Caveats.** Values are FINRA's latest: a venue's late or corrected report updates a week
after its first publication (``last_updated`` > ``initial_published``), so a backtest sees
slightly revised numbers. Tier labels changed over time (``NMS`` for some weeks of 2023).
"""

from __future__ import annotations

import io
import logging
from datetime import date, timedelta
from pathlib import Path

import polars as pl

from veyra.finra import (
    CLEAN_DIR,
    RAW_DIR,
    FinraHttp,
    api_pages,
    map_security,
    next_session_expr,
    read_gz,
    touch,
    write_gz,
)
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

DATASET = "weeklySummary"
DIR = RAW_DIR / "ats"
CLEAN = CLEAN_DIR / "ats_weekly.parquet"
START = date(2021, 12, 6)
TYPES = {"ATS_W_SMBL": "ATS", "OTC_W_SMBL": "OTC"}
FIRST_PUBLISH_DAYS = 21  # Tier 1: week start + 21 days
REFRESH_DAYS = 56  # weeks this recent are re-fetched (Tier 2 arrives two weeks after Tier 1)


def weeks(start: date = START, end: date | None = None) -> list[date]:
    end = end or date.today()
    d = start - timedelta(days=start.weekday())
    out = []
    while d <= end:
        out.append(d)
        d += timedelta(days=7)
    return out


def _paths(kind: str, week: date) -> list[Path]:
    return sorted((DIR / kind).glob(f"{week}_p*.csv.gz"))


def download(end: date | None = None, workers: int = 4) -> dict[str, int]:
    """Fetch every week not on disk; weeks within ``REFRESH_DAYS`` are re-fetched."""
    from concurrent.futures import ThreadPoolExecutor

    today = end or date.today()
    todo = []
    for w in weeks(START, today - timedelta(days=FIRST_PUBLISH_DAYS)):
        for kind in TYPES:
            empty = DIR / kind / f"{w}.empty"
            recent = (today - w).days <= REFRESH_DAYS
            if recent or not (_paths(kind, w) or empty.exists()):
                todo.append((kind, w))
    log.info("ats: %d week-types to fetch", len(todo))

    def one(item: tuple[str, date]) -> int:
        kind, w = item
        pages = api_pages(http, DATASET, {"weekStartDate": f"{w}", "summaryTypeCode": kind})
        for p in _paths(kind, w):
            p.unlink()
        if not pages:
            touch(DIR / kind / f"{w}.empty")
            return 0
        for i, body in enumerate(pages):
            write_gz(DIR / kind / f"{w}_p{i:03d}.csv.gz", body)
        (DIR / kind / f"{w}.empty").unlink(missing_ok=True)
        return len(pages)

    stats = {"week_types": len(todo), "pages": 0}
    with FinraHttp(max_rps=5) as http, ThreadPoolExecutor(max_workers=workers) as ex:
        for n in ex.map(one, todo):
            stats["pages"] += n
    log.info("ats: %(week_types)d week-types, %(pages)d pages", stats)
    return stats


def parse(body: bytes) -> pl.DataFrame:
    return pl.read_csv(io.BytesIO(body), infer_schema_length=0)


def build(ticker_map: pl.DataFrame | None = None) -> pl.DataFrame:
    files = sorted(DIR.glob("*/*.csv.gz"))
    raw = pl.concat([parse(read_gz(p)) for p in files], how="diagonal_relaxed")
    num = lambda c: pl.col(c).cast(pl.Float64, strict=False)  # noqa: E731
    df = raw.select(
        pl.col("weekStartDate").str.to_date().alias("week_start"),
        pl.col("issueSymbolIdentifier").str.strip_chars().alias("symbol"),
        pl.col("issueName").alias("issue_name"),
        pl.col("tierIdentifier").alias("tier"),
        pl.col("summaryTypeCode").replace_strict(TYPES, default=None).alias("venue"),
        num("totalWeeklyTradeCount").cast(pl.Int64).alias("trades"),
        num("totalWeeklyShareQuantity").alias("shares"),
        num("totalNotionalSum").alias("notional")
        if "totalNotionalSum" in raw.columns
        else pl.lit(None, pl.Float64).alias("notional"),  # fmt: skip
        pl.col("initialPublishedDate").str.to_date(strict=False).alias("initial_published"),
        pl.col("lastUpdateDate").str.to_date(strict=False).alias("last_updated"),
    )
    df = df.unique(["week_start", "symbol", "venue"], keep="last")
    # a missing initial date falls back to the Tier-2 schedule (week start + 35 days)
    pub = pl.coalesce("initial_published", pl.col("week_start") + pl.duration(days=35))
    pubs = df.select(pub.alias("p")).unique()
    pubs = pubs.with_columns(next_session_expr("p").alias("known"))
    df = df.with_columns(pub.alias("p")).join(pubs, on="p", how="left").drop("p")
    df = map_security(df, "week_start", "symbol", ticker_map)
    df = df.sort("week_start", "symbol", "venue")
    write_parquet_atomic(df, CLEAN)
    log.info(
        "ats: %d rows, %s..%s, %.1f%% mapped",
        df.height,
        df["week_start"].min(),
        df["week_start"].max(),
        100 * df["security_id"].is_not_null().mean(),
    )
    return df


def load() -> pl.DataFrame:
    return pl.read_parquet(CLEAN)
