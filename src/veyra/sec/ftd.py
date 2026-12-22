"""SEC fails-to-deliver data, point in time.

**Source.** The SEC's fails-to-deliver page
(``https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data``) links one zip per
period, each holding pipe-delimited text: settlement date, CUSIP, symbol, quantity (fails),
description, price (previous close; "." when unknown or under a penny), then two trailer
lines. Periods: quarterly archives of monthly files ``cnsp_sec_fails_{YYYY}q{N}.zip`` for
2004Q1-2009Q2, then half-months ``cnsfails{YYYYMM}a.zip`` (1st-15th) and ``...b.zip``
(16th-month end; in practice second halves often start on the 15th) from July 2009. Zips are kept untouched under ``data/raw/sec/ftd/`` with a
``.meta.json`` beside each (URL, HTTP Last-Modified, fetch time). Fetched through
``SecClient(max_rps=4)``. -> ``data/clean/sec/ftd.parquet``

**Point in time.** A row is usable from its file's publication, never from its settlement
date. ``publication_basis`` says how the publication date was set:

- ``last_modified``: the zip's HTTP Last-Modified, when it falls within ``LM_WINDOW`` days
  after the period's end (true of almost every file from 2021). A Last-Modified can only be
  the first posting or a later re-upload, so it never dates a file too early. ``known`` is
  that day if it was before 15:30 ET on a session, else the next session.
- ``lag_rule`` (half-month files without a usable Last-Modified: 2009-07 to 2020-11, whose
  timestamps read 2020-12-19, the SEC's site migration, never trusted): the period end plus
  ``HALF_MONTH_LAG`` = 24 days, ``known`` the next session. The SEC says first halves are
  posted "at the end of the month" and second halves "at about the 15th of the next month".
  Evidence: in the Last-Modified era (143 files, 2020-12 to 2026-11) the median lag is 15
  days and 75% are within 17; archived copies of the SEC page (Internet Archive, 2009-2016)
  show files listed 15-19 days after their period at the tightest, and one (2012-03 second
  half) not yet listed 19 days after. Late postings do happen, mostly around federal funding
  lapses (2023-10 first half on 2023-11-21; 2025-10 first half on 2025-11-13; 2025-11
  second half and 2026-01 first half on 2026-02-05; 2026-09 both halves and 2026-10 first
  half on 2026-11-09: 6 of 143 beyond 24 days), so a rule date that falls inside a known
  lapse (Oct 2013, Dec 2018-Jan 2019) moves to 14 days after it ends. Some rule-dated files
  of 2009-2020 may still have come out later than their ``known``.
- ``quarterly`` (2007Q3-2009Q2 archives): the quarter end plus ``QUARTER_LAG`` = 4 months.
  The 2008 page said a quarter is "available at least two months after the last settlement
  date of the quarter"; archived copies of the page show 2007Q3 posted by 2008-01-21, 2007Q4
  by 2008-04-14, 2008Q1 by 2008-06-13, 2008Q2 by 2008-09-18, 2008Q3 by 2008-12-19, 2008Q4
  by 2009-05-07 (upper bounds).
- ``backfill`` (2004Q1-2007Q2): not public at the time. The page said "the first month
  available is August 2007" through 2008-2009; the Internet Archive first holds these zips on
  2010-02-24. ``known`` is the session after ``BACKFILL_SEEN`` (2010-02-24), so these rows
  sit unused until then: do not backtest FTD signals before 2007-08.

**Clean table**: settlement_date, cusip, symbol, quantity, price, description, file,
period_start, period_end, published, publication_basis, known, security_id, map_how.

**Caveats.**
- Before 2008-09-16 only balances of at least 10,000 shares are listed; after, every
  non-zero balance. Counts are not comparable across that date.
- A value is the outstanding balance of fails at NSCC on that settlement date (new plus
  old, less settled), not a daily flow; fails arise on long and short sales alike.
- Equity securities only (ETFs included); a row exists only when the balance is non-zero,
  so a missing row means "no fails", not "no data".
- Symbols drop share-class separators (``BRKB``); CUSIPs are kept for an exact join should a
  CUSIP map become available.
"""

from __future__ import annotations

import io
import json
import logging
import re
import zipfile
from datetime import UTC, date, datetime, time, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)

PAGE_URL = "https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data"
SITE = "https://www.sec.gov"
RAW = config.RAW_DIR / "sec" / "ftd"
PATH = config.DATA_DIR / "clean" / "sec" / "ftd.parquet"

LM_WINDOW = 120  # days after the period end within which a Last-Modified is believed
HALF_MONTH_LAG = 24  # calendar days after a half-month's end
MIGRATION = date(2020, 12, 19)  # sec.gov migration: Last-Modified of every older file
# federal funding lapses: a rule date inside one moves to LAPSE_GRACE days after it ends
LAPSES = ((date(2013, 10, 1), date(2013, 10, 16)), (date(2018, 12, 22), date(2019, 1, 25)))
LAPSE_GRACE = 14
QUARTER_LAG_MONTHS = 4
BACKFILL_BEFORE = date(2007, 7, 1)  # quarters ending before this were posted retroactively
BACKFILL_SEEN = date(2010, 2, 24)  # first Internet Archive capture of those zips
REFRESH_LAST = 3  # re-check the newest files' Last-Modified for re-uploads

_HALF = re.compile(r"cnsfails(\d{4})(\d{2})([ab])\.zip$", re.I)
_QUARTER = re.compile(r"cnsp_sec_fails_(\d{4})q([1-4])\.zip$", re.I)


# --------------------------------------------------------------------------- periods


def _month_end(y: int, m: int) -> date:
    return date(y + m // 12, m % 12 + 1, 1) - timedelta(days=1)


def period(name: str) -> tuple[date, date, str] | None:
    """(period_start, period_end, kind) from a file name; kind is ``half`` or ``quarter``."""
    if m := _HALF.search(name):
        y, mo, half = int(m[1]), int(m[2]), m[3].lower()
        if half == "a":
            return date(y, mo, 1), date(y, mo, 15), "half"
        return date(y, mo, 16), _month_end(y, mo), "half"
    if m := _QUARTER.search(name):
        y, q = int(m[1]), int(m[2])
        return date(y, 3 * q - 2, 1), _month_end(y, 3 * q), "quarter"
    return None


def publication(
    name: str, last_modified: datetime | None
) -> tuple[datetime | None, str, date] | None:
    """(published, basis, known) for a file. ``published`` is a UTC datetime for
    ``last_modified``, else midnight UTC of the rule's date."""
    p = period(name)
    if p is None:
        return None
    start, end, kind = p
    if last_modified is not None:
        lm = last_modified.astimezone(UTC)
        if end < lm.date() <= end + timedelta(days=LM_WINDOW) and lm.date() != MIGRATION:
            # the session itself before its cutoff (15:30, 12:30 on early closes), else the next
            et = lm.astimezone(config.NY).replace(tzinfo=None)
            return lm, "last_modified", nyse_calendar.known_session(et)
    if kind == "half":
        pub, basis = end + timedelta(days=HALF_MONTH_LAG), "lag_rule"
        for lo, hi in LAPSES:
            if lo <= pub <= hi:
                pub = hi + timedelta(days=LAPSE_GRACE)
    elif end < BACKFILL_BEFORE:
        pub, basis = BACKFILL_SEEN, "backfill"
    else:
        q = end.month + QUARTER_LAG_MONTHS
        pub, basis = _month_end(end.year + (q - 1) // 12, (q - 1) % 12 + 1), "quarterly"
    published = datetime.combine(pub, time(0), tzinfo=UTC)
    return published, basis, nyse_calendar.next_session(pub)


# --------------------------------------------------------------------------- download


def list_files(client) -> list[tuple[str, str]]:
    """(file name, absolute URL) of every zip linked from the SEC page."""
    html = client.get_bytes(PAGE_URL).decode("utf-8", "replace")
    out = {}
    for href in re.findall(r'href="([^"]+\.zip)"', html, flags=re.I):
        url = href if href.startswith("http") else SITE + href
        name = url.rsplit("/", 1)[-1]
        if period(name) is not None:
            out[name] = url
        else:
            log.warning("ftd: unrecognised file name %s", name)
    return sorted(out.items(), key=lambda kv: period(kv[0])[1])


def _meta_path(name: str) -> Path:
    return RAW / f"{name}.meta.json"


def _write_meta(name: str, url: str, last_modified: str | None, size: int) -> None:
    meta = {
        "url": url,
        "last_modified": last_modified,
        "fetched_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "bytes": size,
    }
    path = _meta_path(name)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(meta, indent=1))
    tmp.replace(path)


def _head_last_modified(client, url: str) -> str | None:
    """The file's Last-Modified header (None only when the server sends none). A failed
    request raises rather than returning None: a missing date would silently fall back to
    the lag rule, which is too early for files posted late."""
    return client.head(url).get("last-modified")


def download(client=None) -> int:
    """Fetch every zip not on disk (and re-check the newest ``REFRESH_LAST``); returns the
    number fetched."""
    from veyra.sec.client import SecClient, check_zip

    own = client is None
    client = client or SecClient(max_rps=4)
    try:
        files = list_files(client)
        RAW.mkdir(parents=True, exist_ok=True)
        fetched = 0
        for i, (name, url) in enumerate(files):
            path = RAW / name
            if path.exists() and _meta_path(name).exists():
                if i < len(files) - REFRESH_LAST:
                    continue
                old = json.loads(_meta_path(name).read_text()).get("last_modified")
                if _head_last_modified(client, url) == old:
                    continue
            body = client.get_bytes(url)
            last_modified = _head_last_modified(client, url)
            check_zip(io.BytesIO(body), url)
            tmp = path.with_suffix(".tmp")
            tmp.write_bytes(body)
            tmp.replace(path)
            _write_meta(name, url, last_modified, len(body))
            fetched += 1
            if fetched % 50 == 0:
                log.info("ftd: %d files fetched", fetched)
    finally:
        if own:
            client.close()
    log.info("ftd: %d listed, %d fetched", len(files), fetched)
    return fetched


# --------------------------------------------------------------------------- parse


def parse_text(text: str) -> pl.DataFrame:
    """One pipe-delimited file -> typed rows. The description may itself hold a pipe, so
    fields are taken four from the left and the price from the right."""
    lines = [ln.rstrip("\r") for ln in text.split("\n")]
    rows = [ln for ln in lines if ln[:8].isdigit() and ln.count("|") >= 5]
    parts = pl.Series("l", rows, dtype=pl.String).str.split("|")
    df = pl.DataFrame({"p": parts})
    return df.select(
        pl.col("p").list.get(0).str.to_date("%Y%m%d", strict=False).alias("settlement_date"),
        pl.col("p").list.get(1).str.strip_chars().alias("cusip"),
        pl.col("p").list.get(2).str.strip_chars().replace("", None).alias("symbol"),
        pl.col("p").list.get(3).str.strip_chars().cast(pl.Int64, strict=False).alias("quantity"),
        pl.col("p")
        .list.slice(4, pl.col("p").list.len() - 5)
        .list.join("|")
        .str.strip_chars()
        .alias("description"),  # fmt: skip
        pl.col("p").list.last().str.strip_chars().cast(pl.Float64, strict=False).alias("price"),
    )


def parse_zip(body: bytes) -> pl.DataFrame:
    z = zipfile.ZipFile(io.BytesIO(body))
    frames = [
        parse_text(z.read(n).decode("latin-1")) for n in sorted(z.namelist()) if not n.endswith("/")
    ]
    return pl.concat(frames) if frames else parse_text("")


def _last_modified(name: str) -> datetime | None:
    mp = _meta_path(name)
    if not mp.exists():
        return None
    lm = json.loads(mp.read_text()).get("last_modified")
    return parsedate_to_datetime(lm) if lm else None


def build(ticker_map: pl.DataFrame | None = None) -> pl.DataFrame:
    """Parse every zip on disk into the clean table."""
    from veyra.finra import map_security

    frames = []
    for path in sorted(RAW.glob("*.zip"), key=lambda p: period(p.name)[1]):
        name = path.name
        start, end, _ = period(name)
        published, basis, known = publication(name, _last_modified(name))
        df = parse_zip(path.read_bytes())
        frames.append(
            df.with_columns(
                pl.lit(name).alias("file"),
                pl.lit(start).alias("period_start"),
                pl.lit(end).alias("period_end"),
                pl.lit(published).alias("published"),
                pl.lit(basis).alias("publication_basis"),
                pl.lit(known).alias("known"),
            )
        )
    df = pl.concat(frames, rechunk=False).drop_nulls("settlement_date")
    del frames
    # a second-half file often starts on the 15th, and the 2004Q1 archive holds 2004-04-01:
    # harmless, since a row is known from its own file. Only rows after the period end
    # would make the publication rule too early.
    late = df.filter(pl.col("settlement_date") > pl.col("period_end")).height
    if late:
        log.warning("ftd: %d rows dated after their file's period end", late)
    df = df.with_columns(
        pl.min_horizontal("period_start", pl.col("settlement_date").min().over("file"))
    )
    # a (settlement date, CUSIP) in two files: keep the earliest-known copy. The key and the
    # security mapping (by symbol and date) never cross a settlement year, so both run one year
    # at a time: the same table, at a fraction of the peak memory of one pass.
    n = df.height
    year = df["settlement_date"].dt.year()
    parts = []
    for y in year.unique().sort().to_list():
        part = df.filter(year == y).sort("known")
        part = part.unique(["settlement_date", "cusip", "symbol"], keep="first")
        parts.append(map_security(part, "settlement_date", "symbol", ticker_map))
    del df, year
    df = pl.concat(parts).sort("settlement_date", "symbol")
    del parts
    if df.height < n:
        log.info("ftd: %d duplicate rows dropped", n - df.height)
    write_parquet_atomic(df, PATH)
    log.info(
        "ftd: %d rows, %s..%s, %.1f%% mapped",
        df.height,
        df["settlement_date"].min(),
        df["settlement_date"].max(),
        100 * df["security_id"].is_not_null().mean(),
    )
    return df
