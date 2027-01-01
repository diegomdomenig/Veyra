"""The market before the open, one row per security-session: what is known at 09:25.

``data/clean/intraday/premarket/<year>.parquet`` (through 2023) and, in a folder of its own,
``data/clean/intraday/premarket_holdout/<year>.parquet`` (2024 on: ``scan`` reads it only with the
holdout open). Built from the same minute bars as ``features`` (``flat.month_bars``: for every
(security, session) that the REST files have, their bars, else the flat files'), from the bars
that start from 04:00 and before 09:25 New York on the session's own date, so the last one ends
when the decision for the opening auction is taken. The overnight session (20:00 to 04:00, which
Massive has from December 2026) is not in it.

Columns (prices unadjusted, as traded that day): ``last_0925`` (close of the last bar),
``high_0925``, ``low_0925``, ``vwap_0925`` (the bars' own VWAP in REST files, (high + low + close)
/ 3 in flat files, as in ``features``), ``volume_0925``, ``trades_0925``, ``n_minutes_0925`` (bars,
so minutes with a trade), ``minute_0925`` (minute of the day of the last bar: 560 is 09:20, how old
``last_0925`` is), ``ticker``, ``source``. A session without such a bar has no row.

Nothing is cleaned: before the open a single odd trade can be far off, and many stocks have one or
two bars. ``n_minutes_0925``, ``volume_0925`` and ``minute_0925`` tell which price to trust.

A year is written whole or not at all, and skipped when its file is newer than the minute files it
comes from, so a stopped build goes on where it was. A year takes seconds and about 2.5 GB with six
threads (``POLARS_MAX_THREADS=6``).

Run ``python -m veyra.intraday.premarket --years 2012-2023``.
"""

from __future__ import annotations

import argparse
import logging
import time
from collections.abc import Iterable, Sequence
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import flat as FL
from veyra.intraday import minute as M

log = logging.getLogger(__name__)

DIR = config.DATA_DIR / "clean" / "intraday" / "premarket"
DIR_HOLDOUT = DIR.with_name("premarket_holdout")
FIRST_MIN, CUTOFF_MIN = 4 * 60, 9 * 60 + 25
FIRST_YEAR = 2008  # the research panel's first year
VERSION = 1  # bump when the columns change: every year is rebuilt
CHUNK = 25  # REST files (one security-year each) read at a time
KEYS = ["security_id", "session_date"]
FIELDS = (
    "last_0925", "high_0925", "low_0925", "vwap_0925", "volume_0925", "trades_0925",
    "n_minutes_0925",
)  # fmt: skip

SCHEMA = {
    "security_id": pl.String, "session_date": pl.Date, "ticker": pl.String, "source": pl.String,
    "last_0925": pl.Float32, "high_0925": pl.Float32, "low_0925": pl.Float32,
    "vwap_0925": pl.Float32, "volume_0925": pl.Float64, "trades_0925": pl.Int64,
    "n_minutes_0925": pl.Int32, "minute_0925": pl.Int32,
}  # fmt: skip


def path(year: int, folder: Path | None = None) -> Path:
    if folder is None:
        folder = DIR if year < config.HOLDOUT_START.year else DIR_HOLDOUT
    return folder / f"{year}.parquet"


def scan() -> pl.LazyFrame:
    """Every year that research may read: through 2023, later ones with the holdout open."""
    return pl.scan_parquet(files()) if files() else pl.LazyFrame(schema=SCHEMA)


def files() -> list[Path]:
    dirs = (DIR, DIR_HOLDOUT) if config.HOLDOUT_OPEN else (DIR,)
    return sorted((f for d in dirs for f in d.glob("*.parquet")), key=lambda f: f.name)


def before_open(bars: pl.LazyFrame, source: str) -> pl.DataFrame:
    """One row per security-session with a bar between 04:00 and 09:25, from bars in time order
    within a security (as the files are)."""
    ts = pl.col("ts")
    m = ts.dt.hour().cast(pl.Int32) * 60 + ts.dt.minute().cast(pl.Int32)
    f8 = lambda c: pl.col(c).cast(pl.Float64)  # noqa: E731
    v = pl.col("volume")
    price = pl.coalesce(f8("vwap"), (f8("high") + f8("low") + f8("close")) / 3)
    return (
        bars.filter(~pl.col("regular"))
        .with_columns(m.alias("_m"))
        .filter(
            (pl.col("_m") >= FIRST_MIN)
            & (pl.col("_m") < CUTOFF_MIN)
            & (ts.dt.date() == pl.col("session_date"))
        )
        .group_by(KEYS)
        .agg(
            pl.col("ticker").last(),
            pl.lit(source).alias("source"),
            pl.col("close").sort_by("ts").last().alias("last_0925"),
            pl.col("high").max().alias("high_0925"),
            pl.col("low").min().alias("low_0925"),
            ((price * v).sum() / v.sum()).fill_nan(None).cast(pl.Float32).alias("vwap_0925"),
            v.sum().alias("volume_0925"),
            pl.col("trades").cast(pl.Int64).sum().alias("trades_0925"),
            pl.len().cast(pl.Int32).alias("n_minutes_0925"),
            pl.col("_m").max().alias("minute_0925"),
        )
        .collect()
    )


def build_year(
    year: int, out: Path, flat_root: Path = FL.FLAT_DIR, rest_root: Path = M.MINUTE_DIR
) -> bool:
    """Write ``year``'s table; False when it is up to date or has no minute files."""
    rest = sorted((rest_root / str(year)).glob("*.parquet"))
    flat = sorted((flat_root / str(year)).glob("*.parquet"))
    if not rest and not flat:
        return False
    newest = max(f.stat().st_mtime for f in rest + flat)
    if out.exists() and out.stat().st_mtime >= newest and _version(out) == VERSION:
        return False
    t0 = time.time()
    got, have = [], []
    for i in range(0, len(rest), CHUNK):
        lf = pl.scan_parquet(rest[i : i + CHUNK])
        have.append(lf.select(KEYS).unique().collect())
        got.append(before_open(lf, "rest"))
    for f in flat:
        df = before_open(pl.scan_parquet(f), "flat")
        got.append(df.join(pl.concat(have), on=KEYS, how="anti") if have else df)
    df = pl.concat(got).select(pl.col(c).cast(t) for c, t in SCHEMA.items())
    df = df.sort("session_date", "security_id")
    if df.select(KEYS).is_duplicated().any():
        raise ValueError(f"{year}: a security has two rows on one session")
    write_parquet_atomic(df, out, metadata={"veyra_premarket_version": str(VERSION)})
    log.info("premarket %d: %d rows, %.0f s", year, df.height, time.time() - t0)
    return True


def _version(f: Path) -> int:
    try:
        return int(pl.read_parquet_metadata(f).get("veyra_premarket_version", 0))
    except (OSError, ValueError):
        return 0


def build(years: Iterable[int]) -> list[int]:
    """The years of ``years`` that were built (the others were up to date)."""
    return [y for y in years if build_year(y, path(y))]


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.intraday.premarket")
    ap.add_argument("--years", help="e.g. 2012-2023 (default: every year with minute files)")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    years = M._years(args.years) if args.years else sorted(
        int(d.name) for d in FL.FLAT_DIR.glob("*") if d.name.isdigit() and int(d.name) >= FIRST_YEAR
    )  # fmt: skip
    print("built:", build(years))


if __name__ == "__main__":
    main()
