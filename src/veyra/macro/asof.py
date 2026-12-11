"""The value of a macro series as known at each decision date: what alphas call.

A row of ``vintages.parquet`` (one observation's value during one real-time period) may be
used by a decision on session *t* when ``known <= t < known_end``: it had been published by
15:30 on *t* and not yet replaced. The rows usable at *t* form the vintage of *t*; ``asof``
returns its latest observation (or the one ``lag`` observations earlier), so a revision
published after *t* can never leak into *t*.

Backfilled rows (observations ALFRED loaded with its first vintage, long after their real
publication; see ``veyra.macro.known``) are only usable from ``known`` in strict mode. With
``backfill=True`` they count from ``known_est`` (observation date + the usual publication
lag): right timing, but a revised value. The default is ``True`` for ``close`` series, whose
values are not revised (so VIX before FRED's 2010 vintages is usable), and ``False`` for
releases.

``lag`` counts observations in the series' own frequency: ``asof("CPIAUCSL", d, lag=12)`` is
the CPI of twelve months before the latest one known on *d*, as known on *d* (same vintage).
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from datetime import date

import polars as pl

from veyra.macro.fred import VINTAGES_PATH
from veyra.macro.series import BY_ID

_CACHE: dict[str, pl.DataFrame] = {}


def load(series_id: str) -> pl.DataFrame:
    """All vintages of one series (cached per process)."""
    if series_id not in _CACHE:
        df = pl.scan_parquet(VINTAGES_PATH).filter(pl.col("series_id") == series_id).collect()
        if df.height == 0:
            raise KeyError(f"{series_id} not in {VINTAGES_PATH}")
        _CACHE[series_id] = df
    return _CACHE[series_id]


def _rows(series_id: str, vintages: pl.DataFrame | None, backfill: bool | None) -> pl.DataFrame:
    v = load(series_id) if vintages is None else vintages
    if "series_id" in v.columns:
        v = v.filter(pl.col("series_id") == series_id)
    if backfill is None:
        s = BY_ID.get(series_id)
        backfill = s is not None and s.kind == "close"
    k = "known_est" if backfill and "known_est" in v.columns else "known"
    return (
        v.select(
            pl.col("date").alias("obs_date"),
            "value",
            "realtime_start",
            pl.col(k).alias("k"),
            "known_end",
            (pl.col("backfill") if "backfill" in v.columns else pl.lit(False)).alias("backfill"),
        )
        .filter(pl.col("known_end").is_null() | (pl.col("k") < pl.col("known_end")))
        .drop_nulls("k")
    )


def _dates_frame(dates: Iterable[date] | pl.Series) -> pl.DataFrame:
    s = dates if isinstance(dates, pl.Series) else pl.Series(list(dates), dtype=pl.Date)
    return pl.DataFrame({"date": s.cast(pl.Date)}).with_row_index("_i")


def asof(
    series_id: str,
    dates: Iterable[date] | pl.Series,
    *,
    lag: int = 0,
    backfill: bool | None = None,
    vintages: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """Per decision date: (date, obs_date, value, realtime_start, known, backfill) of the latest
    observation known by 15:30 that day (``lag`` observations earlier when ``lag > 0``), in
    the vintage of that day. Null where nothing was known yet. Order of ``dates`` is kept.

    ``vintages``: a frame like vintages.parquet (for tests); default reads the file.
    """
    rows = _rows(series_id, vintages, backfill)
    d = _dates_frame(dates)
    # Latest observation known at each date: running max of obs_date over first-known dates.
    first = (
        rows.group_by("obs_date")
        .agg(pl.col("k").min())
        .sort("k", "obs_date")
        .with_columns(pl.col("obs_date").cum_max().alias("latest"))
        .group_by("k", maintain_order=True)
        .agg(pl.col("latest").last())
    )
    obs_list = rows["obs_date"].unique().sort()
    pos = pl.DataFrame({"latest": obs_list, "_p": pl.Series(range(len(obs_list)), dtype=pl.Int64)})
    target = (
        d.sort("date")
        .join_asof(first, left_on="date", right_on="k", strategy="backward")
        .join(pos, on="latest", how="left")
        .with_columns((pl.col("_p") - lag).alias("_p"))
        .join(pos.rename({"latest": "obs_date"}), on="_p", how="left")
        .select("_i", "date", "obs_date")
    )
    hit = (
        target.drop_nulls("obs_date")
        .sort("date")
        .join_asof(
            rows.sort("k"),
            left_on="date",
            right_on="k",
            by="obs_date",
            strategy="backward",
            check_sortedness=False,  # sorted on the key; polars cannot check within groups
        )
        .filter(pl.col("known_end").is_null() | (pl.col("date") < pl.col("known_end")))
        .select("_i", "value", "realtime_start", pl.col("k").alias("known"), "backfill")
    )
    return (
        target.join(hit, on="_i", how="left")
        .with_columns(
            pl.when(pl.col("value").is_null())
            .then(None)
            .otherwise(pl.col("obs_date"))
            .alias("obs_date")
        )  # fmt: skip
        .sort("_i")
        .select("date", "obs_date", "value", "realtime_start", "known", "backfill")
    )


def asof_change(
    series_id: str,
    dates: Iterable[date] | pl.Series,
    periods: int = 1,
    how: str = "pct",
    **kw,
) -> pl.DataFrame:
    """Change of the latest known observation over ``periods`` observations, both values
    from the vintage of each date: ``pct`` (x/y - 1), ``log``, or ``diff``."""
    a = asof(series_id, dates, lag=0, **kw)
    b = asof(series_id, dates, lag=periods, **kw)
    x, y = a["value"], b["value"]
    if how == "pct":
        ch = x / y - 1
    elif how == "log":
        ch = (x / y).log()
    elif how == "diff":
        ch = x - y
    else:
        raise ValueError(how)
    return a.select("date", "obs_date").with_columns(ch.alias("change"))


def vintage(
    series_id: str,
    at: date,
    *,
    backfill: bool | None = None,
    vintages: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """The whole series as known by 15:30 on ``at``: (obs_date, value, realtime_start, known)."""
    rows = _rows(series_id, vintages, backfill)
    return (
        rows.filter(
            (pl.col("k") <= at) & (pl.col("known_end").is_null() | (pl.col("known_end") > at))
        )
        .sort("obs_date", "k")
        .group_by("obs_date", maintain_order=True)
        .last()
        .select("obs_date", "value", "realtime_start", pl.col("k").alias("known"))
    )


def panel(
    series_ids: Sequence[str],
    dates: Iterable[date] | pl.Series,
    *,
    backfill: bool | None = None,
) -> pl.DataFrame:
    """Wide frame: ``date`` plus one column per series, the latest value known that day."""
    d = _dates_frame(dates)
    out = d.select("date")
    for sid in series_ids:
        out = out.with_columns(asof(sid, d["date"], backfill=backfill)["value"].alias(sid))
    return out
