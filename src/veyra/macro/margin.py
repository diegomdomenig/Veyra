"""FINRA margin statistics: customer margin debt and free credit balances, monthly.

**Source.** FINRA's margin-statistics page links one Excel file
(``/sites/default/files/2021-03/margin-statistics.xlsx``, sheet ``Customer Margin
Balances``; FINRA offers no feed or archive). Monthly from 1997-01, $ millions: debit
balances in customers' securities margin accounts, free credit balances in customers' cash
accounts and in margin accounts (the last from 2010; the 1997-2009 history is the NYSE
series FINRA took over). Each run stores the file under
``data/raw/macro/finra_margin/margin-statistics_<Last-Modified>.xlsx`` if its
``Last-Modified`` is new, so vintages accumulate from the first download on.

**Point in time.** FINRA "generally publishes updates on the third week of the month
following the reference month"; release days are not archived. A month is therefore
``known`` on the first session after the 21st of the following month (the last day of any
third week), estimated (``release_estimated``). For months before 2011 (NYSE era, released
late in the following month) it is the first session of the second following month. In
the first stored vintage every value is as of that download (later revisions included).

-> ``data/clean/macro/finra_margin.parquet`` in the layout of ``vintages.parquet``
(series_id, date, value, realtime_start, known, known_end, backfill, release_estimated,
vintage), so ``veyra.macro.asof.asof(series_id, dates, vintages=margin.load())`` works.
Series ids: ``FINRA_MARGIN_DEBIT``, ``FINRA_FREE_CREDIT_CASH``, ``FINRA_FREE_CREDIT_MARGIN``.
"""

from __future__ import annotations

import logging
import re
from datetime import date, datetime
from email.utils import parsedate_to_datetime
from pathlib import Path

import httpx
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.macro import known as K
from veyra.macro.xlsx import read_sheets

log = logging.getLogger(__name__)

RAW_DIR = config.RAW_DIR / "macro" / "finra_margin"
PATH = config.DATA_DIR / "clean" / "macro" / "finra_margin.parquet"
PAGE = "https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics"
UA = "Veyra-research/0.1"
FINRA_ERA = date(2011, 1, 1)
SERIES = {
    "debit balances in customers' securities margin accounts": "FINRA_MARGIN_DEBIT",
    "free credit balances in customers' cash accounts": "FINRA_FREE_CREDIT_CASH",
    "free credit balances in customers' securities margin accounts": "FINRA_FREE_CREDIT_MARGIN",
}


def download() -> Path | None:
    """Store the current file if its Last-Modified is new; returns its path."""
    with httpx.Client(headers={"User-Agent": UA}, timeout=120, follow_redirects=True) as c:
        page = c.get(PAGE)
        page.raise_for_status()
        m = re.search(r'href="([^"]*margin-statistics[^"]*\.xlsx)"', page.text)
        if not m:
            raise RuntimeError("margin statistics: no xlsx link on the FINRA page")
        url = m.group(1) if m.group(1).startswith("http") else "https://www.finra.org" + m.group(1)
        r = c.get(url)
        r.raise_for_status()
    if not r.content.startswith(b"PK"):
        raise RuntimeError("margin statistics: not an xlsx")
    lm = r.headers.get("last-modified")
    stamp = parsedate_to_datetime(lm) if lm else datetime.now()
    dest = RAW_DIR / f"margin-statistics_{stamp:%Y%m%dT%H%M%S}.xlsx"
    if dest.exists():
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(f".{dest.name}.tmp")
    tmp.write_bytes(r.content)
    tmp.replace(dest)
    return dest


def parse(path: Path) -> pl.DataFrame:
    """(series_id, date, value) from one file; month 'YYYY-MM' -> first of month."""
    rows = []
    for data in read_sheets(path).values():
        if not data or not data[0] or str(data[0][0]).strip().lower() != "year-month":
            continue
        ids = [SERIES.get(str(h).strip().lower()) for h in data[0]]
        for r in data[1:]:
            if not r or not isinstance(r[0], str) or not re.fullmatch(r"\d{4}-\d{2}", r[0]):
                continue
            d = date(int(r[0][:4]), int(r[0][5:]), 1)
            for i, sid in enumerate(ids):
                if sid and i < len(r) and isinstance(r[i], float):
                    rows.append((sid, d, r[i]))
    return pl.DataFrame(
        rows, schema={"series_id": pl.String, "date": pl.Date, "value": pl.Float64}, orient="row"
    )


def release_estimate(obs: date) -> date:
    """Estimated publication date of month ``obs`` (see module docstring)."""
    y, m = obs.year + obs.month // 12, obs.month % 12 + 1  # following month
    if obs < FINRA_ERA:
        y2, m2 = y + m // 12, m % 12 + 1
        return date(y2, m2, 1)
    return date(y, m, 21)


def build() -> pl.DataFrame:
    files = sorted(RAW_DIR.glob("margin-statistics_*.xlsx"))
    frames = []
    for p in files:
        stamp = datetime.strptime(p.stem.split("_")[1], "%Y%m%dT%H%M%S").date()
        frames.append(parse(p).with_columns(pl.lit(stamp).alias("vintage")))
    df = pl.concat(frames)
    # one row per value change: first vintage that shows each (series, date, value)
    df = df.sort("vintage").unique(["series_id", "date", "value"], keep="first")
    rel = {d: release_estimate(d) for d in df["date"].unique().to_list()}
    df = df.with_columns(
        pl.col("date").replace_strict(rel, return_dtype=pl.Date).alias("_rel")
    ).with_columns(
        # the first vintage stands for the original release; later ones count from download
        pl.when(pl.col("vintage") == pl.col("vintage").min().over("series_id"))
        .then(pl.col("_rel"))
        .otherwise(pl.max_horizontal("_rel", "vintage"))
        .alias("realtime_start")
    )
    df = df.with_columns(
        K.session_on_or_after(df["realtime_start"], strict=True).alias("known"),
    ).sort("series_id", "date", "known")
    df = df.with_columns(
        pl.col("known").shift(-1).over("series_id", "date").alias("known_end"),
        pl.lit(False).alias("backfill"),
        pl.lit(True).alias("release_estimated"),
    ).select("series_id", "date", "value", "realtime_start", "known", "known_end", "backfill",
             "release_estimated", "vintage")  # fmt: skip
    write_parquet_atomic(df, PATH)
    log.info("finra margin: %d rows, %d vintages", df.height, len(files))
    return df


def load() -> pl.DataFrame:
    return pl.read_parquet(PATH)
