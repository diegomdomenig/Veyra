"""The market before the open, one row per security-session: what is known at 09:25.

``data/clean/intraday/premarket/<year>.parquet`` (through 2023) and, in a folder of its own,
``data/clean/intraday/premarket_holdout/<year>.parquet`` (2024 on: ``scan`` reads it only with the
holdout open). Built from the same minute bars as ``features`` (``flat.month_bars``: for every
(security, session) that the REST files have, their bars, else the flat files', else those of
``gaps``, for stocks that joined the universe later), from the bars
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

``veyra.intraday.preclose`` makes the same table for the minutes of the session before 15:45.

Run ``python -m veyra.intraday.premarket --years 2012-2023``.
"""

from __future__ import annotations

import argparse
import logging
import time
from collections.abc import Callable, Iterable, Sequence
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


def schema(tag: str) -> dict[str, pl.DataType]:
    """The columns of a table whose fields end in ``_<tag>``."""
    out = {"security_id": pl.String, "session_date": pl.Date, "ticker": pl.String, "source": pl.String}
    numbers = {"last": pl.Float32, "high": pl.Float32, "low": pl.Float32, "vwap": pl.Float32,
               "volume": pl.Float64, "trades": pl.Int64, "n_minutes": pl.Int32,
               "minute": pl.Int32}  # fmt: skip
    return out | {f"{k}_{tag}": t for k, t in numbers.items()}


SCHEMA = schema("0925")
FIELDS = tuple(SCHEMA)[4:-1]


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


def minute_of_day() -> pl.Expr:
    ts = pl.col("ts")
    return ts.dt.hour().cast(pl.Int32) * 60 + ts.dt.minute().cast(pl.Int32)


def before_open(bars: pl.LazyFrame, source: str) -> pl.DataFrame:
    """One row per security-session with a bar between 04:00 and 09:25."""
    bars = bars.filter(~pl.col("regular")).with_columns(minute_of_day().alias("_m"))
    return summary(bars.filter(
        (pl.col("_m") >= FIRST_MIN) & (pl.col("_m") < CUTOFF_MIN)
        & (pl.col("ts").dt.date() == pl.col("session_date"))), source, "0925")  # fmt: skip


def summary(bars: pl.LazyFrame, source: str, tag: str) -> pl.DataFrame:
    """One row per security-session from its ``bars`` (``_m``: their minute of the day)."""
    f8 = lambda c: pl.col(c).cast(pl.Float64)  # noqa: E731
    v = pl.col("volume")
    price = pl.coalesce(f8("vwap"), (f8("high") + f8("low") + f8("close")) / 3)
    return (
        bars.group_by(KEYS)
        .agg(
            pl.col("ticker").sort_by("ts").last(),
            pl.lit(source).alias("source"),
            pl.col("close").sort_by("ts").last().alias(f"last_{tag}"),
            pl.col("high").max().alias(f"high_{tag}"),
            pl.col("low").min().alias(f"low_{tag}"),
            ((price * v).sum() / v.sum()).fill_nan(None).cast(pl.Float32).alias(f"vwap_{tag}"),
            v.sum().alias(f"volume_{tag}"),
            pl.col("trades").cast(pl.Int64).sum().alias(f"trades_{tag}"),
            pl.len().cast(pl.Int32).alias(f"n_minutes_{tag}"),
            pl.col("_m").max().alias(f"minute_{tag}"),
        )
        .collect()
    )


def build_year(
    year: int, out: Path, flat_root: Path = FL.FLAT_DIR, rest_root: Path = M.MINUTE_DIR,
    make: Callable[[pl.LazyFrame, str], pl.DataFrame] = before_open, tag: str = "0925",
    version: int = VERSION, parts: int = 1,
) -> bool:  # fmt: skip
    """Write ``year``'s table; False when it is up to date or has no minute files. ``make``: the
    rows of a table with the fields ``_<tag>`` from bars. ``parts``: a month is read in so many
    groups of securities. The files of ``rest_root / "gaps"`` (``gaps``) fill what both have not."""
    rest = sorted((rest_root / str(year)).glob("*.parquet"))
    flat = sorted((flat_root / str(year)).glob("*.parquet"))
    if not rest and not flat:
        return False
    gaps = list((rest_root / "gaps" / str(year)).glob("*.parquet"))
    newest = max(f.stat().st_mtime for f in rest + flat + gaps)
    if out.exists() and out.stat().st_mtime >= newest and _version(out) == version:
        return False
    t0 = time.time()
    got, have = [], []
    for i in range(0, len(rest), CHUNK):
        lf = pl.scan_parquet(rest[i : i + CHUNK])
        have.append(lf.select(KEYS).unique().collect())
        got.append(make(lf, "rest"))
    for f in flat:
        for lf in _groups(pl.scan_parquet(f), parts):
            df = make(lf, "flat")
            got.append(df.join(pl.concat(have), on=KEYS, how="anti") if have else df)
    new = gap_rows(rest_root / "gaps", year, make, pl.concat(df.select(KEYS) for df in got))
    df = pl.concat(got if new is None else [*got, new])
    df = df.select(pl.col(c).cast(t) for c, t in schema(tag).items())
    df = df.sort("session_date", "security_id")
    if df.select(KEYS).is_duplicated().any():
        raise ValueError(f"{year}: a security has two rows on one session")
    write_parquet_atomic(df, out, metadata={"veyra_premarket_version": str(version)})
    log.info("%s %d: %d rows, %.0f s", out.parent.name, year, df.height, time.time() - t0)
    return True


def gap_rows(
    root: Path, year: int, make: Callable[[pl.LazyFrame, str], pl.DataFrame], have: pl.DataFrame
) -> pl.DataFrame | None:
    """The rows of ``year``'s gap files (``veyra.intraday.gaps``) that ``have`` (``KEYS``) lacks; None
    without files."""
    files = sorted((root / str(year)).glob("*.parquet"))
    got = [make(pl.scan_parquet(files[i : i + CHUNK]), "gap") for i in range(0, len(files), CHUNK)]
    return pl.concat(got).join(have, on=KEYS, how="anti") if got else None


def _groups(lf: pl.LazyFrame, parts: int) -> list[pl.LazyFrame]:
    if parts == 1:
        return [lf]
    ids = lf.select(pl.col("security_id").unique()).collect()["security_id"].sort()
    step = max(-(-len(ids) // parts), 1)
    return [lf.filter(pl.col("security_id").is_in(ids[i : i + step].implode()))
            for i in range(0, len(ids), step)]  # fmt: skip


def _version(f: Path) -> int:
    try:
        return int(pl.read_parquet_metadata(f).get("veyra_premarket_version", 0))
    except (OSError, ValueError):
        return 0


def build(years: Iterable[int]) -> list[int]:
    """The years of ``years`` that were built (the others were up to date)."""
    return [y for y in years if build_year(y, path(y))]


def years(text: str | None) -> list[int]:
    """``"2012-2023"`` as a list; without a text every year with minute files."""
    if text:
        return M._years(text)
    found = (int(d.name) for d in FL.FLAT_DIR.glob("*") if d.name.isdigit())
    return sorted(y for y in found if y >= FIRST_YEAR)


def main(argv: Sequence[str] | None = None, build=build, name: str = "premarket") -> None:
    ap = argparse.ArgumentParser(prog=f"python -m veyra.intraday.{name}")
    ap.add_argument("--years", help="e.g. 2012-2023 (default: every year with minute files)")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    print("built:", build(years(args.years)))


if __name__ == "__main__":
    main()
