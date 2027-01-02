"""The session up to 15:45, one row per security-session: what is known when a daily idea of the
closing auction decides.

Orders for the closing auction must be in before 15:50, so the decision is at 15:45 (12:45 on an
early close). The older alphas decide at 15:30 and have their numbers in ``features``
(``last_1530`` ...); these are the same numbers with 15 minutes more, from the same bars: the
regular ones, from 09:30 on, that start before 15:45.

``data/clean/intraday/preclose/<year>.parquet`` (through 2023) and, in a folder of its own,
``data/clean/intraday/preclose_holdout/<year>.parquet`` (2024 on: ``scan`` reads it only with the
holdout open). Columns as in ``premarket``, which builds it, with ``_1545`` for ``_0925``:
``last_1545``, ``high_1545``, ``low_1545``, ``vwap_1545``, ``volume_1545``, ``trades_1545``,
``n_minutes_1545``, and ``minute_1545`` (minute of the day of the last bar: 944 is 15:44). Prices
as traded that day. A session without such a bar has no row. Stocks and the ETFs of
``minute.ETF_TICKERS``.

``veyra.research.closing`` puts them on the panel. Run
``python -m veyra.intraday.preclose --years 2012-2023``.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from pathlib import Path

import polars as pl

from veyra import config
from veyra.intraday import premarket as PM
from veyra.qa import nyse_calendar as N

DIR = config.DATA_DIR / "clean" / "intraday" / "preclose"
DIR_HOLDOUT = DIR.with_name("preclose_holdout")
BEFORE_CLOSE = 15  # minutes from the decision to the close: 15:45, 12:45 on an early close
VERSION = 1  # bump when the columns change: every year is rebuilt
PARTS = 4  # groups of securities a month is read in: a month of whole sessions is large
SCHEMA = PM.schema("1545")
FIELDS = tuple(SCHEMA)[4:-1]


def path(year: int) -> Path:
    return PM.path(year, DIR if year < config.HOLDOUT_START.year else DIR_HOLDOUT)


def files() -> list[Path]:
    """Every year that research may read: through 2023, later ones with the holdout open."""
    dirs = (DIR, DIR_HOLDOUT) if config.HOLDOUT_OPEN else (DIR,)
    return sorted((f for d in dirs for f in d.glob("*.parquet")), key=lambda f: f.name)


def scan() -> pl.LazyFrame:
    return pl.scan_parquet(files()) if files() else pl.LazyFrame(schema=SCHEMA)


def before_close(bars: pl.LazyFrame, source: str) -> pl.DataFrame:
    """One row per security-session with a regular bar that starts before 15:45."""
    end = N.cutoff_minute_expr(pl.col("session_date")) + N.DECISION_LEAD_MIN - BEFORE_CLOSE
    bars = bars.filter(pl.col("regular")).with_columns(PM.minute_of_day().alias("_m"))
    return PM.summary(bars.filter(pl.col("_m") < end), source, "1545")


def build(years: Iterable[int]) -> list[int]:
    """The years of ``years`` that were built (the others were up to date)."""
    return [y for y in years
            if PM.build_year(y, path(y), make=before_close, tag="1545", version=VERSION, parts=PARTS)]  # fmt: skip


def main(argv: Sequence[str] | None = None) -> None:
    PM.main(argv, build, "preclose")


if __name__ == "__main__":
    main()
