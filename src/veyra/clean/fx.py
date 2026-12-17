"""USD value of cash amounts recorded in another currency, from FRED's daily H.10 rates.

Massive records many dividends of foreign ordinary shares listed in the US only in the home
currency: most Canadian large caps (RY, TD, ENB, CNI, ...) outside 2009-2015 have CAD records
and no USD record, and Ferrari, Stellantis, Alcon, Logitech and others have EUR or CHF ones.
These are amounts per share (an ordinary share, not an ADR with a ratio), so the USD
dividend is the amount times the rate on the ex-date (the last rate before it when the
ex-date has none, e.g. a US holiday).

Rates are the current vintage of the H.10 noon buying rates in the FRED raw cache
(``veyra.macro.fred``; the series are in ``veyra.macro.series``). FRED quotes some as USD per
unit (EUR, GBP, AUD) and the others as units per USD; ``FX_SERIES`` records which, checked
against each series' ``units`` on 2026-12-17. FRED has no daily ILS, PEN or LBP rate:
amounts in those currencies stay unconverted (null) and the caller counts them.
"""

from __future__ import annotations

import logging

import polars as pl

from veyra.macro import fred

log = logging.getLogger(__name__)

# currency -> (FRED series, True if the series is units of the currency per USD)
FX_SERIES: dict[str, tuple[str, bool]] = {
    "CAD": ("DEXCAUS", True),  # Canadian Dollars to One U.S. Dollar
    "EUR": ("DEXUSEU", False),  # U.S. Dollars to One Euro
    "GBP": ("DEXUSUK", False),  # U.S. Dollars to One U.K. Pound Sterling
    "JPY": ("DEXJPUS", True),  # Japanese Yen to One U.S. Dollar
    "CHF": ("DEXSZUS", True),  # Swiss Francs to One U.S. Dollar
    "AUD": ("DEXUSAL", False),  # U.S. Dollars to One Australian Dollar
    "NOK": ("DEXNOUS", True),  # Norwegian Kroner to One U.S. Dollar
    "SEK": ("DEXSDUS", True),  # Swedish Kronor to One U.S. Dollar
}
# Fixed by law, so no series is needed: the Bermuda dollar is pegged 1:1 (Butterfield, NTB).
PEGS: dict[str, float] = {"USD": 1.0, "BMD": 1.0}
# Use the last rate before a date at most this old: H.10 skips US holidays, and the cache
# ends a few days before the latest bars.
MAX_STALE_DAYS = 14


def latest_values(series_id: str) -> pl.DataFrame:
    """(date, value) of one cached FRED series, each observation at its latest vintage."""
    raw = fred._read_gz(fred.raw_path(series_id, "observations"))
    return (
        fred.parse_observations(raw["chunks"])
        .sort("date", "realtime_start")
        .group_by("date")
        .agg(pl.col("value").last())
        .sort("date")
    )


def usd_rates() -> pl.DataFrame:
    """(currency, date, usd_per_unit) for every currency of FX_SERIES in the raw cache."""
    parts = []
    for cur, (sid, per_usd) in FX_SERIES.items():
        if not fred.raw_path(sid, "observations").exists():
            log.warning("fx: %s not in the FRED cache; %s amounts stay unconverted", sid, cur)
            continue
        v = latest_values(sid).filter(pl.col("value") > 0)
        rate = 1.0 / pl.col("value") if per_usd else pl.col("value")
        parts.append(v.select(pl.lit(cur).alias("currency"), "date", rate.alias("usd_per_unit")))
    schema = {"currency": pl.String, "date": pl.Date, "usd_per_unit": pl.Float64}
    return pl.concat(parts) if parts else pl.DataFrame(schema=schema)


def to_usd(
    df: pl.DataFrame,
    rates: pl.DataFrame,
    *,
    date_col: str = "event_date",
    amount_col: str = "cash_amount",
) -> pl.DataFrame:
    """Add ``usd_per_unit`` and ``amount_usd`` (null where no rate) to rows with a
    ``currency``: USD and pegged currencies at their fixed rate, others at the rate on
    ``date_col`` or the last one before it (at most MAX_STALE_DAYS old)."""
    pegs = pl.DataFrame(
        {"currency": list(PEGS), "_peg": list(PEGS.values())},
        schema={"currency": pl.String, "_peg": pl.Float64},
    )
    out = (
        df.with_row_index("_fx_row")
        .sort(date_col)
        .join_asof(
            rates.select("currency", pl.col("date").alias("_fx_date"), "usd_per_unit").sort(
                "_fx_date"
            ),
            left_on=date_col,
            right_on="_fx_date",
            by="currency",
            strategy="backward",
            tolerance=f"{MAX_STALE_DAYS}d",
            check_sortedness=False,
        )
        .join(pegs, on="currency", how="left")
        .with_columns(pl.coalesce("_peg", "usd_per_unit").alias("usd_per_unit"))
        .with_columns((pl.col(amount_col) * pl.col("usd_per_unit")).alias("amount_usd"))
        .sort("_fx_row")
    )
    return out.drop("_fx_row", "_fx_date", "_peg")
