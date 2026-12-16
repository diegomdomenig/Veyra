"""FINRA Reg SHO daily short-sale volume, point in time.

**Source.** ``https://cdn.finra.org/equity/regsho/daily/{PREFIX}shvol{YYYYMMDD}.txt``,
pipe-delimited, one file per facility and trade date:

- ``CNMS`` consolidated NMS (all TRFs and the ADF), from 2018-08-01;
- ``FNSQ`` FINRA/Nasdaq TRF Carteret, ``FNYX`` FINRA/NYSE TRF, ``FNRA`` ADF, from 2009-08-03;
  ``FNQC`` FINRA/Nasdaq TRF Chicago from 2018-09-10; ``FORF`` the ORF (OTC equities only).

The consolidated file is the exact sum of the four NMS facility files (checked on 2022-01-03:
every symbol's short and total volume equal), so history is ``CNMS`` from 2018-08-01 and,
before that (and on any later session whose CNMS file is missing), the sum of the facility
files per symbol. ``FORF`` (non-NMS OTC
names) and the facility files after 2018-07 are not downloaded. Raw files are kept byte for
byte, gzipped, under ``data/raw/finra/short_volume/{PREFIX}/{YYYY}/``; a date with no file
(the CDN answers 403) leaves an empty ``.missing`` marker so reruns skip it.

**Clean table** ``data/clean/finra/short_volume/{YYYY}.parquet``: date, symbol, short_volume,
short_exempt_volume, total_volume, markets (facility codes: Q Carteret, B Chicago, N NYSE
TRF, D ADF), source (``CNMS`` or ``FAC``), known, security_id, map_how.

**Point in time.** FINRA posts each day's files "no later than 6:00:00pm ET of the same day
on the relevant trade date", so a trade date's volume is ``known`` from the next session.

**Caveats.**
- Off-exchange only: trades reported to a FINRA TRF/ADF during regular hours. Exchange short
  volume is not here, so ``total_volume`` is FINRA-reported volume (roughly 30-50% of
  consolidated volume), and the short ratio mixes in market makers' hedging short sales:
  use it in changes and cross-sectional ranks, not as "share of volume sold short".
- Short volume is not short interest: most of it is intraday market-making.
- ``short_exempt_volume`` is absent from the first files (null) and volumes are fractional
  in recent files (fractional-share trades): volumes are Float64.
- FINRA may re-post a file on a later day ("Updated"); the last ``REFRESH_SESSIONS`` sessions
  are re-downloaded on every run, older files are not revisited.
"""

from __future__ import annotations

import io
import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from pathlib import Path

import polars as pl

from veyra import config
from veyra.finra import (
    CLEAN_DIR,
    RAW_DIR,
    FinraHttp,
    add_sessions,
    map_security,
    read_gz,
    sessions,
    touch,
    write_gz,
)
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

BASE_URL = "https://cdn.finra.org/equity/regsho/daily"
DIR = RAW_DIR / "short_volume"
CLEAN = CLEAN_DIR / "short_volume"

START = date(2009, 8, 3)
CNMS_START = date(2018, 8, 1)
FACILITIES = ("FNSQ", "FNYX", "FNRA")  # NMS facilities before CNMS (FNQC began after it)
FALLBACK = ("FNSQ", "FNQC", "FNYX", "FNRA")  # for a later session whose CNMS file is missing
PUBLISH_HOUR = 18  # ET, same day
REFRESH_SESSIONS = 5
RETRY_MISSING_DAYS = 30

SCHEMA = {
    "date": pl.Date,
    "symbol": pl.String,
    "short_volume": pl.Float64,
    "short_exempt_volume": pl.Float64,
    "total_volume": pl.Float64,
    "markets": pl.String,
    "source": pl.String,
}


def url(prefix: str, d: date) -> str:
    return f"{BASE_URL}/{prefix}shvol{d:%Y%m%d}.txt"


def raw_path(prefix: str, d: date) -> Path:
    return DIR / prefix / f"{d.year}" / f"{prefix}shvol{d:%Y%m%d}.txt.gz"


def prefixes_for(d: date) -> tuple[str, ...]:
    return ("CNMS",) if d >= CNMS_START else FACILITIES


def last_published() -> date:
    """Latest trade date whose file should be out (posted by 18:00 ET that day)."""
    now = datetime.now(config.NY)
    return now.date() if now.hour >= PUBLISH_HOUR else now.date() - timedelta(days=1)


def download(start: date = START, end: date | None = None, workers: int = 8) -> dict[str, int]:
    """Fetch every missing file in [start, end]; resumable and idempotent."""
    end = end or last_published()
    days = sessions(max(start, START), end)
    refresh_from = days[-REFRESH_SESSIONS] if len(days) >= REFRESH_SESSIONS else start
    retry_from = end - timedelta(days=RETRY_MISSING_DAYS)
    todo = []
    for d in days:
        for p in prefixes_for(d):
            path = raw_path(p, d)
            marker = path.with_suffix(".missing")
            settled = path.exists() or (marker.exists() and d < retry_from)
            if d >= refresh_from or not settled:
                todo.append((p, d))
    log.info("short volume: %d files to fetch (%s..%s)", len(todo), days[0], days[-1])
    stats = {"fetched": 0, "missing": 0}

    def one(item: tuple[str, date]) -> str:
        p, d = item
        body = http.get(url(p, d))
        path = raw_path(p, d)
        if body is None:
            touch(path.with_suffix(".missing"))
            return "missing"
        write_gz(path, body)
        path.with_suffix(".missing").unlink(missing_ok=True)
        return "fetched"

    with FinraHttp() as http, ThreadPoolExecutor(max_workers=workers) as ex:
        for i, outcome in enumerate(ex.map(one, todo), 1):
            stats[outcome] += 1
            if i % 1000 == 0:
                log.info("  %d/%d", i, len(todo))
    # a session without a CNMS file falls back to the facility files
    holes = [
        d for d in days if d >= CNMS_START and raw_path("CNMS", d).with_suffix(".missing").exists()
    ]
    if holes:
        log.info("short volume: %d sessions without CNMS, fetching facility files", len(holes))
        with FinraHttp() as http:
            for d in holes:
                for p in FALLBACK:
                    if not raw_path(p, d).exists():
                        body = http.get(url(p, d))
                        if body is not None:
                            write_gz(raw_path(p, d), body)
    log.info("short volume: fetched %(fetched)d, missing %(missing)d", stats)
    return stats


def parse(body: bytes) -> pl.DataFrame:
    """One daily file -> (date, symbol, short_volume, short_exempt_volume, total_volume,
    markets). Skips the header, the trailer (a bare record count) and blank lines; early
    files lack ShortExemptVolume."""
    text = body.decode("latin-1")
    lines = [ln for ln in text.splitlines() if ln.strip()]
    empty = pl.DataFrame(schema={k: v for k, v in SCHEMA.items() if k != "source"})
    if not lines or not lines[0].startswith("Date|"):
        return empty
    header = lines[0].strip().split("|")
    rows = [ln for ln in lines[1:] if ln[:8].isdigit() and "|" in ln]
    if not rows:
        return empty
    df = pl.read_csv(
        io.StringIO("\n".join(rows)),
        separator="|",
        has_header=False,
        new_columns=header,
        schema_overrides={h: pl.String for h in header},
        quote_char=None,
    )
    vol = {
        "ShortVolume": "short_volume",
        "ShortExemptVolume": "short_exempt_volume",
        "TotalVolume": "total_volume",
    }
    return df.select(
        pl.col("Date").str.to_date("%Y%m%d").alias("date"),
        pl.col("Symbol").str.strip_chars().alias("symbol"),
        *[
            (pl.col(c).str.strip_chars().cast(pl.Float64) if c in df.columns else pl.lit(None))
            .cast(pl.Float64)
            .alias(n)
            for c, n in vol.items()
        ],
        pl.col("Market").str.strip_chars().alias("markets"),
    )


def _read_files(paths: list[Path]) -> pl.DataFrame:
    frames = [parse(read_gz(p)) for p in paths]
    frames = [f for f in frames if f.height]
    if not frames:
        return pl.DataFrame(schema={k: v for k, v in SCHEMA.items() if k != "source"})
    return pl.concat(frames)


def consolidate(cnms: pl.DataFrame, facilities: pl.DataFrame) -> pl.DataFrame:
    """CNMS rows where a date has a CNMS file; else facility rows summed per (date, symbol)."""
    fac = facilities.join(cnms.select("date").unique(), on="date", how="anti")
    summed = fac.group_by("date", "symbol").agg(
        pl.col("short_volume").sum(),
        pl.when(pl.col("short_exempt_volume").is_null().all())
        .then(None)
        .otherwise(pl.col("short_exempt_volume").sum())
        .alias("short_exempt_volume"),
        pl.col("total_volume").sum(),
        pl.col("markets").unique().sort().str.join(","),
    )
    return pl.concat(
        [
            cnms.with_columns(pl.lit("CNMS").alias("source")),
            summed.with_columns(pl.lit("FAC").alias("source")),
        ],
        how="diagonal_relaxed",
    ).select(list(SCHEMA))


def build_year(year: int, ticker_map: pl.DataFrame | None = None) -> pl.DataFrame:
    cnms = _read_files(sorted((DIR / "CNMS" / f"{year}").glob("*.txt.gz")))
    # FALLBACK covers FACILITIES plus Chicago (FNQC), fetched for later sessions without CNMS
    fac = _read_files(sorted(p for f in FALLBACK for p in (DIR / f / f"{year}").glob("*.txt.gz")))
    df = consolidate(cnms, fac)
    days = df["date"].unique().sort().to_list()
    known = {d: add_sessions(d, 1) for d in days}
    df = df.with_columns(pl.col("date").replace_strict(known, return_dtype=pl.Date).alias("known"))
    df = map_security(df, "date", "symbol", ticker_map)
    df = df.sort("date", "symbol")
    write_parquet_atomic(df, CLEAN / f"{year}.parquet")
    return df


def build(years: list[int] | None = None) -> None:
    """Rebuild the clean yearly files (default: every year with raw files)."""
    from veyra.finra import load_ticker_map

    if years is None:
        years = sorted({int(p.name) for p in DIR.glob("*/*") if p.is_dir()})
    tm = load_ticker_map()
    for y in years:
        df = build_year(y, tm)
        log.info(
            "short volume %d: %d rows, %d days, %.1f%% of rows mapped",
            y,
            df.height,
            df["date"].n_unique(),
            100 * df["security_id"].is_not_null().mean(),
        )


def load(start: date | None = None, end: date | None = None) -> pl.LazyFrame:
    """The clean table as a LazyFrame, optionally restricted to trade dates [start, end]."""
    lf = pl.scan_parquet(CLEAN / "*.parquet")
    if start is not None:
        lf = lf.filter(pl.col("date") >= start)
    if end is not None:
        lf = lf.filter(pl.col("date") <= end)
    return lf
