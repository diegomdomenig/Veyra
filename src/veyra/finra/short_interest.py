"""Equity short interest (FINRA), point in time.

**Source.** FINRA's twice-monthly short interest file,
``https://cdn.finra.org/equity/otcmarket/biweekly/shrt{YYYYMMDD}.csv`` (pipe-delimited, one
per settlement date), covering every exchange-listed and OTC equity from settlement date
2017-12-29 (no earlier file exists on the CDN; FINRA's API dataset ``consolidatedShortInterest``
and Massive's ``/stocks/v1/short-interest`` start on the same date and carry the same
figures). When a published file is not on the CDN yet (the 2026-11-30 file was missing a day
after publication) the same data is pulled from ``api.finra.org`` (CSV pages, kept under
``raw/finra/short_interest/api/``). Raw files are kept byte for byte, gzipped.

Settlement dates are the reporting dates FINRA designates: the 15th of the month and the
month end, moved back to the previous business day (2024-03-28 for March 2024, Good Friday
being the 29th). Each target date is probed backwards over the sessions of the week before
it.

**Point in time.** Short interest is collected for a settlement date, due from brokers on
the 2nd business day after it, and published on the **7th business day** after it.
FINRA's schedule page (finra.org short-interest reporting due dates, 2026 and 2027 tables)
lists every publication date as exactly seven business days after settlement (2026-11-30 ->
2026-12-09; 2027-06-15 -> 2027-06-25 across Juneteenth; 2027-12-15 -> 2027-12-27 across
Christmas), and Nasdaq's releases of 2018-2019 match the same rule (settlement 2018-11-15
-> 2018-11-27, 2018-12-14 -> 2018-12-26, 2019-01-15 -> 2019-01-25). Publication comes after
the close, so a record is ``known`` from the session after its publication date, roughly
eight sessions after settlement. Business days are NYSE sessions; where FINRA counted a
special NYSE closure as a business day (2018-12-05), ``known`` is one day late, never early.

**Clean table** ``data/clean/finra/short_interest.parquet``: settlement_date,
publication_date, known, symbol, issue_name, market (listing market class: NYSE, NNM, ARCA,
AMEX, BZX, OTC...), short_interest, prev_short_interest, avg_daily_volume, days_to_cover,
split_flag, revision_flag, source (cdn/api), security_id, map_how.

**Caveats.**
- Files are FINRA's current versions; a later revision (``revision_flag``) replaces the
  original values in place, so revised rows are not strictly as first published.
- ``avg_daily_volume`` is FINRA's average daily consolidated volume over the reporting
  period and ``days_to_cover`` = short interest / that volume, capped at 999.99 and floored
  at 1.00 in the source: recompute both from our own volumes when precision matters.
- No free history before 2017-12-29 for exchange-listed stocks (exchanges sold it).
- From 2026 FINRA has proposed weekly reporting (SR-FINRA-2026-012); if adopted, more
  settlement dates appear and ``settlement_dates`` must be extended.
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
    add_sessions,
    api_pages,
    map_security,
    read_gz,
    write_gz,
)
from veyra.ingest.storage import write_parquet_atomic
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)

CDN_URL = "https://cdn.finra.org/equity/otcmarket/biweekly/shrt{d:%Y%m%d}.csv"
API_DATASET = "consolidatedShortInterest"
DIR = RAW_DIR / "short_interest"
CLEAN = CLEAN_DIR / "short_interest.parquet"

START = date(2017, 12, 29)
PUBLICATION_LAG = 7  # business days after settlement
REFRESH_LAST = 2  # re-download the latest settlement dates (revisions)

COLUMNS = {
    "settlementDate": "settlement_date",
    "symbolCode": "symbol",
    "issueName": "issue_name",
    "marketClassCode": "market",
    "currentShortPositionQuantity": "short_interest",
    "previousShortPositionQuantity": "prev_short_interest",
    "averageDailyVolumeQuantity": "avg_daily_volume",
    "daysToCoverQuantity": "days_to_cover",
    "stockSplitFlag": "split_flag",
    "revisionFlag": "revision_flag",
}


def publication_date(settlement: date) -> date:
    return add_sessions(settlement, PUBLICATION_LAG)


def known_date(settlement: date) -> date:
    return add_sessions(publication_date(settlement), 1)


def targets(start: date = START, end: date | None = None) -> list[date]:
    """Nominal reporting dates (the 15th and the month end) from ``start`` to ``end``."""
    end = end or date.today()
    out = []
    y, m = start.year, start.month
    while date(y, m, 1) <= end:
        month_end = date(y + m // 12, m % 12 + 1, 1) - timedelta(days=1)
        out += [d for d in (date(y, m, 15), month_end) if start <= d <= end]
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def candidates(target: date) -> list[date]:
    """Sessions on or before ``target``, nearest first, within a week."""
    return [
        target - timedelta(days=k)
        for k in range(7)
        if nyse_calendar.is_session(target - timedelta(days=k))
    ]


def cdn_path(d: date) -> Path:
    return DIR / f"shrt{d:%Y%m%d}.csv.gz"


def api_paths(d: date) -> list[Path]:
    return sorted((DIR / "api").glob(f"shrt{d:%Y%m%d}_p*.csv.gz"))


def _have(d: date) -> bool:
    return cdn_path(d).exists() or bool(api_paths(d))


def _fetch_api(http: FinraHttp, d: date) -> bool:
    """All rows of settlement date ``d`` from the FINRA API, page by page; False if none."""
    pages = api_pages(http, API_DATASET, {"settlementDate": f"{d}"})
    for i, body in enumerate(pages):
        write_gz(DIR / "api" / f"shrt{d:%Y%m%d}_p{i:03d}.csv.gz", body)
    return bool(pages)


def download(end: date | None = None) -> list[date]:
    """Fetch every published settlement date not on disk; returns the settlement dates held."""
    today = end or date.today()
    held: list[date] = []
    tg = targets(START, today)
    with FinraHttp(max_rps=5) as http:
        for i, t in enumerate(tg):
            cands = candidates(t)
            refresh = i >= len(tg) - REFRESH_LAST
            found = next((d for d in cands if _have(d)), None)
            if found and not refresh:
                held.append(found)
                continue
            if publication_date(cands[-1]) > today:
                continue  # not published yet
            got = None
            for d in cands:
                body = http.get(CDN_URL.format(d=d))
                if body is not None:
                    write_gz(cdn_path(d), body)
                    got = d
                    break
            if got is None:
                for d in cands:
                    if _fetch_api(http, d):
                        got = d
                        break
            if got is None:
                got = found
            if got is None:
                if add_sessions(publication_date(cands[0]), 3) <= today:
                    log.warning("short interest: no file for the %s reporting date", t)
                continue
            held.append(got)
    log.info("short interest: %d settlement dates on disk", len(held))
    return held


def parse_cdn(body: bytes) -> pl.DataFrame:
    text = body.decode("latin-1")
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines:
        return pl.DataFrame()
    return pl.read_csv(
        io.StringIO("\n".join(lines)),
        separator="|",
        infer_schema_length=0,
        # unquoted until 2026-08; every field double-quoted from the 2026-09-15 file on
        quote_char='"' if lines[0].startswith('"') else None,
        truncate_ragged_lines=True,
    )


def parse_api(body: bytes) -> pl.DataFrame:
    return pl.read_csv(io.BytesIO(body), infer_schema_length=0)


def _tidy(df: pl.DataFrame, source: str) -> pl.DataFrame:
    num = lambda c, t: pl.col(c).str.strip_chars().replace("", None).cast(t, strict=False)  # noqa: E731
    return df.select(
        pl.col("settlementDate").str.strip_chars().str.to_date("%Y-%m-%d").alias("settlement_date"),
        pl.col("symbolCode").str.strip_chars().alias("symbol"),
        pl.col("issueName").str.strip_chars().alias("issue_name"),
        pl.col("marketClassCode").str.strip_chars().alias("market"),
        num("currentShortPositionQuantity", pl.Int64).alias("short_interest"),
        num("previousShortPositionQuantity", pl.Int64).alias("prev_short_interest"),
        num("averageDailyVolumeQuantity", pl.Int64).alias("avg_daily_volume"),
        num("daysToCoverQuantity", pl.Float64).alias("days_to_cover"),
        pl.col("stockSplitFlag").str.strip_chars().replace("", None).alias("split_flag"),
        pl.col("revisionFlag").str.strip_chars().replace("", None).alias("revision_flag"),
        pl.lit(source).alias("source"),
    )


def read_raw() -> pl.DataFrame:
    """Every settlement date on disk, CDN file preferred over API pages."""
    frames, seen = [], set()
    for p in sorted(DIR.glob("shrt*.csv.gz")):
        df = _tidy(parse_cdn(read_gz(p)), "cdn")
        frames.append(df)
        seen.update(df["settlement_date"].unique().to_list())
    api = sorted((DIR / "api").glob("shrt*_p*.csv.gz"))
    if api:
        df = _tidy(pl.concat([parse_api(read_gz(p)) for p in api]), "api")
        frames.append(df.filter(~pl.col("settlement_date").is_in(list(seen))))
    return pl.concat(frames)


def build(ticker_map: pl.DataFrame | None = None) -> pl.DataFrame:
    df = read_raw().drop_nulls(["settlement_date", "symbol"])
    dups = df.height - df.unique(["settlement_date", "symbol"]).height
    if dups:
        log.warning("short interest: %d duplicate (settlement_date, symbol) rows dropped", dups)
        df = df.unique(["settlement_date", "symbol"], keep="first")
    dates = df["settlement_date"].unique().to_list()
    pub = {d: publication_date(d) for d in dates}
    kn = {d: known_date(d) for d in dates}
    df = df.with_columns(
        pl.col("settlement_date")
        .replace_strict(pub, return_dtype=pl.Date)
        .alias("publication_date"),
        pl.col("settlement_date").replace_strict(kn, return_dtype=pl.Date).alias("known"),
    )
    df = map_security(df, "settlement_date", "symbol", ticker_map)
    cols = ["settlement_date", "publication_date", "known", "symbol", "issue_name", "market"]
    df = df.select(cols + [c for c in df.columns if c not in cols]).sort(
        "settlement_date", "symbol"
    )
    write_parquet_atomic(df, CLEAN)
    log.info(
        "short interest: %d rows, %d settlement dates, %.1f%% mapped",
        df.height,
        len(dates),
        100 * df["security_id"].is_not_null().mean(),
    )
    return df


def load() -> pl.DataFrame:
    return pl.read_parquet(CLEAN)
