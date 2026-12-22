"""Cboe volatility index histories and (archived) put/call ratios.

**Indexes** (``cdn.cboe.com/api/global/us_indices/daily_prices/<NAME>_History.csv``; the CDN
redirects to ``cdn-api.cboe.com``): daily open/high/low/close of VIX and its term structure
(VIX1D, VIX9D, VIX3M, VIX6M, VIX1Y), VVIX, SKEW and the other Cboe vol indexes. Single-value
files (VVIX, SKEW, OVX, GVZ) have the value as ``close``. Early VIX history has
open = high = low = close. Each fetch is kept raw under ``data/raw/macro/cboe/<fetch-date>/``
and the build reads the latest one of each index.

The files are updated during the day, so a fetch made while the market is open can carry a
partial row for today: rows dated on or after the fetch date are dropped unless the fetch was
made after 17:00 ET. The VIX file itself lags the others by a day (fetched 18:23 ET on
2026-12-10, it ended on 12-09 while VIX3M, VVIX, ... had 12-10).

**Put/call ratios**: Cboe stopped updating its free daily put/call files on 2019-10-04; the
archive (2003-10-17 to 2012-06-07) and the later files (2006-11-01 to 2019-10-04) are joined,
preferring the later files where both exist. They are a history only, not a live feed.

Known date: values describe day *d*'s close (VIX settles around 16:15 ET), so they are known
the first session after *d*. -> ``data/clean/macro/cboe.parquet`` and ``cboe_putcall.parquet``.
"""

from __future__ import annotations

import io
import logging
from datetime import date, datetime
from pathlib import Path

import httpx
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.macro import known as K

log = logging.getLogger(__name__)

RAW_DIR = config.RAW_DIR / "macro" / "cboe"
CLEAN_DIR = config.DATA_DIR / "clean" / "macro"
CBOE_PATH = CLEAN_DIR / "cboe.parquet"
PUTCALL_PATH = CLEAN_DIR / "cboe_putcall.parquet"

INDEX_URL = "https://cdn.cboe.com/api/global/us_indices/daily_prices/{}_History.csv"
PC_URL = "https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/{}.csv"
INDEXES = ["VIX", "VIX1D", "VIX9D", "VIX3M", "VIX6M", "VIX1Y", "VVIX", "SKEW", "VXN",
           "RVX", "VXD", "OVX", "GVZ"]  # fmt: skip
PUTCALL = {
    "total": ["totalpcarchive", "totalpc"],
    "equity": ["equitypcarchive", "equitypc"],
    "index": ["indexpcarchive", "indexpc"],
}
UA = "Mozilla/5.0 (compatible; veyra-research)"
COMPLETE_AFTER = 17  # ET hour after which today's row is final


def _get(url: str) -> bytes:
    r = httpx.get(url, headers={"User-Agent": UA}, timeout=60, follow_redirects=True)
    r.raise_for_status()
    return r.content


def download(refresh: bool = False) -> str:
    """Fetch every index file into today's raw folder (skipped if already there unless
    ``refresh``), and the put/call files once."""
    now = datetime.now(config.NY)
    day_dir = RAW_DIR / now.date().isoformat()
    kept = False
    for name in INDEXES:
        path = day_dir / f"{name}_History.csv"
        if path.exists() and not refresh:
            kept = True
            continue
        try:
            body = _get(INDEX_URL.format(name))
        except httpx.HTTPError as e:
            log.warning("Cboe %s: %s", name, e)
            kept |= path.exists()
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(f".{path.name}.tmp")
        tmp.write_bytes(body)
        tmp.replace(path)
    # the stamp is that of the oldest file: a rerun after 17:00 that kept a morning's files
    # must not make their partial row for today look final
    stamp = day_dir / "_fetched_at.txt"
    if day_dir.exists() and not (kept and stamp.exists()):
        stamp.write_text(now.isoformat())
    for files in PUTCALL.values():
        for f in files:
            path = RAW_DIR / "putcall" / f"{f}.csv"
            if path.exists():
                continue
            try:
                body = _get(PC_URL.format(f))
            except httpx.HTTPError as e:
                log.warning("Cboe %s: %s", f, e)
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_name(f".{path.name}.tmp")
            tmp.write_bytes(body)
            tmp.replace(path)
    return day_dir.name


def parse_index(text: str, name: str) -> pl.DataFrame:
    """One ``<NAME>_History.csv`` -> (index, date, open, high, low, close)."""
    df = pl.read_csv(io.StringIO(text), infer_schema_length=0)
    df = df.rename({c: c.strip().upper() for c in df.columns})
    value_cols = [c for c in df.columns if c != "DATE"]
    close = "CLOSE" if "CLOSE" in df.columns else value_cols[-1]
    get = {c: (pl.col(c.upper()) if c.upper() in df.columns else pl.col(close))
           for c in ("open", "high", "low")}  # fmt: skip
    return df.select(
        pl.lit(name).alias("index"),
        pl.col("DATE").str.strip_chars().str.to_date("%m/%d/%Y", strict=False).alias("date"),
        *[e.cast(pl.Float64, strict=False).alias(c) for c, e in get.items()],
        pl.col(close).cast(pl.Float64, strict=False).alias("close"),
    ).drop_nulls(["date", "close"])


def parse_putcall(text: str, product: str) -> pl.DataFrame:
    """A put/call CSV: disclaimer lines, then a header starting with a date column."""
    lines = text.splitlines()
    start = next(i for i, ln in enumerate(lines) if ln.lower().startswith(("date", "trade_date")))
    df = pl.read_csv(io.StringIO("\n".join(lines[start:])), infer_schema_length=0)
    cols = df.columns
    out = df.select(
        pl.col(cols[0]).str.strip_chars().str.to_date("%m/%d/%Y", strict=False).alias("date"),
        *[
            pl.col(c).str.strip_chars().str.replace_all(",", "").cast(pl.Float64, strict=False)
            .alias(n)
            for c, n in zip(cols[1:5], ["calls", "puts", "total", "pc_ratio"], strict=True)
        ],
    ).drop_nulls("date")  # fmt: skip
    return out.with_columns(pl.lit(product).alias("product"))


def _fetched_at(day_dir: Path) -> datetime:
    stamp = day_dir / "_fetched_at.txt"
    if stamp.exists():
        return datetime.fromisoformat(stamp.read_text())
    return datetime.fromisoformat(f"{day_dir.name}T00:00:00-05:00")


def latest_files() -> dict[str, Path]:
    """Index name -> its file in the latest fetch that has one (a failed download leaves an
    index out of that day's folder)."""
    out = {}
    for p in sorted(RAW_DIR.glob("????-??-??/*_History.csv")):  # by day, then by name
        out[p.name.removesuffix("_History.csv")] = p
    if not out:
        raise RuntimeError("no Cboe download; run cboe.download() first")
    return out


def build() -> pl.DataFrame:
    files = latest_files()
    name = max(p.parent.name for p in files.values())
    parts = []
    for idx, p in files.items():
        if p.parent.name != name:
            log.warning("Cboe %s: not in fetch %s, using %s", idx, name, p.parent.name)
        fetched = _fetched_at(p.parent)
        cutoff = fetched.date() if fetched.hour < COMPLETE_AFTER else date(9999, 1, 1)
        t = p.read_text(encoding="utf-8", errors="replace")
        parts.append(parse_index(t, idx).filter(pl.col("date") < cutoff))
    df = pl.concat(parts).unique(["index", "date"], keep="last").sort("index", "date")
    df = df.with_columns(K.session_on_or_after(df["date"], strict=True).alias("known"))
    write_parquet_atomic(df, CBOE_PATH)

    pcs = []
    for product, files in PUTCALL.items():
        got = []
        for rank, f in enumerate(files):
            p = RAW_DIR / "putcall" / f"{f}.csv"
            if p.exists():
                t = p.read_text(encoding="utf-8", errors="replace")
                got.append(parse_putcall(t, product).with_columns(pl.lit(rank).alias("_r")))
        if got:
            pcs.append(pl.concat(got).sort("date", "_r").unique("date", keep="last").drop("_r"))
    if pcs:
        pc = pl.concat(pcs).sort("product", "date")
        pc = pc.with_columns(K.session_on_or_after(pc["date"], strict=True).alias("known"))
        write_parquet_atomic(pc.select("product", "date", "calls", "puts", "total", "pc_ratio",
                                       "known"), PUTCALL_PATH)  # fmt: skip
    log.info("cboe: %d rows, %d indexes (fetch %s)", df.height, df["index"].n_unique(), name)
    return df
