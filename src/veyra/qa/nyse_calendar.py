"""Rule-based NYSE calendar (2004 onward): full-day holidays, used to tell a market closure
from a day with missing data, and the 13:00 early closes (half days), which are sessions.

**The decision cutoff** (round-2 decision 1): a strategy decides ``DECISION_LEAD_MIN`` minutes
before the close, at 15:30 New York time, or 12:30 on an early close. Anything public strictly
before the cutoff of a session can be used that session; later, from the next session. Every
``known`` rule built from a timestamp goes through :func:`cutoff_minute` (scalar),
:func:`cutoff_minutes` (numpy) or :func:`before_cutoff_expr` / :func:`known_date_expr`
(polars), so the early closes are handled in one place.
"""

from __future__ import annotations

from datetime import date, datetime, time, timedelta
from functools import lru_cache

import numpy as np
import polars as pl

# One-off closures.
SPECIAL_CLOSURES = {
    date(2004, 6, 11): "Reagan national day of mourning",
    date(2007, 1, 2): "Ford national day of mourning",
    date(2012, 10, 29): "Hurricane Sandy",
    date(2012, 10, 30): "Hurricane Sandy",
    date(2018, 12, 5): "G.H.W. Bush national day of mourning",
    date(2025, 1, 9): "Carter national day of mourning",
}


def _nth_weekday(year: int, month: int, weekday: int, n: int) -> date:
    d = date(year, month, 1)
    d += timedelta(days=(weekday - d.weekday()) % 7)
    return d + timedelta(weeks=n - 1)


def _last_weekday(year: int, month: int, weekday: int) -> date:
    d = date(year, month + 1, 1) - timedelta(days=1)
    return d - timedelta(days=(d.weekday() - weekday) % 7)


def _easter(year: int) -> date:
    # Anonymous Gregorian algorithm.
    a, b, c = year % 19, year // 100, year % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    month = (h + l_ - 7 * m + 114) // 31
    day = (h + l_ - 7 * m + 114) % 31 + 1
    return date(year, month, day)


def _observed(d: date) -> date | None:
    """Saturday holidays move to Friday, Sunday holidays to Monday."""
    if d.weekday() == 5:
        return d - timedelta(days=1)
    if d.weekday() == 6:
        return d + timedelta(days=1)
    return d


def holidays(year: int) -> dict[date, str]:
    out: dict[date, str] = {}
    # New Year's Day: NYSE does not close the preceding Friday when Jan 1 is a Saturday.
    ny = date(year, 1, 1)
    if ny.weekday() != 5:
        out[_observed(ny)] = "New Year's Day"
    out[_nth_weekday(year, 1, 0, 3)] = "Martin Luther King Jr. Day"
    out[_nth_weekday(year, 2, 0, 3)] = "Presidents' Day"
    out[_easter(year) - timedelta(days=2)] = "Good Friday"
    out[_last_weekday(year, 5, 0)] = "Memorial Day"
    if year >= 2022:
        out[_observed(date(year, 6, 19))] = "Juneteenth"
    out[_observed(date(year, 7, 4))] = "Independence Day"
    out[_nth_weekday(year, 9, 0, 1)] = "Labor Day"
    out[_nth_weekday(year, 11, 3, 4)] = "Thanksgiving"
    out[_observed(date(year, 12, 25))] = "Christmas"
    out.update({d: n for d, n in SPECIAL_CLOSURES.items() if d.year == year})
    return out


def holidays_between(start: date, end: date) -> dict[date, str]:
    out: dict[date, str] = {}
    for y in range(start.year, end.year + 1):
        out.update({d: n for d, n in holidays(y).items() if start <= d <= end})
    return out


def is_session(d: date) -> bool:
    return d.weekday() < 5 and d not in holidays(d.year)


def last_session_of_month(year: int, month: int) -> date:
    d = date(year + month // 12, month % 12 + 1, 1) - timedelta(days=1)
    while not is_session(d):
        d -= timedelta(days=1)
    return d


def next_session(d: date) -> date:
    d += timedelta(days=1)
    while not is_session(d):
        d += timedelta(days=1)
    return d


# --------------------------------------------------------------------------- early closes

CLOSE_MIN = 16 * 60  # regular close, minutes after midnight New York time
EARLY_CLOSE_MIN = 13 * 60
DECISION_LEAD_MIN = 30  # the decision is this many minutes before the close
CUTOFF_MIN = CLOSE_MIN - DECISION_LEAD_MIN  # 15:30
EARLY_CUTOFF_MIN = EARLY_CLOSE_MIN - DECISION_LEAD_MIN  # 12:30
_EARLY_SPAN = (1990, 2045)  # years the vectorised helpers know early closes for


def early_closes(start_year: int, end_year: int) -> set[date]:
    """NYSE 13:00 closes: the day after Thanksgiving, and July 3 / December 24 when they fall
    on a Monday-Thursday that is not itself a holiday (2004-2026 follow this rule)."""
    out: set[date] = set()
    for y in range(start_year, end_year + 1):
        hol = holidays(y)
        thanksgiving = next(d for d, name in hol.items() if "hanksgiving" in name)
        out.add(thanksgiving + timedelta(days=1))
        for d in (date(y, 7, 3), date(y, 12, 24)):
            if d.weekday() <= 3 and d not in hol:
                out.add(d)
    return out


@lru_cache(maxsize=1)
def _early_array() -> np.ndarray:
    return np.array(sorted(early_closes(*_EARLY_SPAN)), dtype="datetime64[D]")


@lru_cache(maxsize=1)
def _early_series() -> pl.Series:
    return pl.Series("early", sorted(early_closes(*_EARLY_SPAN)), dtype=pl.Date)


def is_early_close(d: date) -> bool:
    return d in early_closes(d.year, d.year)


def cutoff_minute(d: date) -> int:
    """Minute of day (New York) of the decision cutoff on day ``d``: 15:30, or 12:30 on an
    early close."""
    return EARLY_CUTOFF_MIN if is_early_close(d) else CUTOFF_MIN


def cutoff_time(d: date) -> time:
    m = cutoff_minute(d)
    return time(m // 60, m % 60)


def before_cutoff(ts_ny: datetime) -> bool:
    """Whether New York wall-clock time ``ts_ny`` is strictly before its day's cutoff (the
    day need not be a session)."""
    return ts_ny.time() < cutoff_time(ts_ny.date())


def known_session(ts_ny: datetime) -> date:
    """First session a decision at the cutoff can use something public at New York
    wall-clock time ``ts_ny``: that day if it is a session and ``ts_ny`` is before its
    cutoff, else the next session."""
    d = ts_ny.date()
    if is_session(d) and before_cutoff(ts_ny):
        return d
    return next_session(d)


def cutoff_minutes(days: np.ndarray) -> np.ndarray:
    """:func:`cutoff_minute` per element of a ``datetime64[D]`` array (int64)."""
    d = np.asarray(days).astype("datetime64[D]")
    return np.where(np.isin(d, _early_array()), EARLY_CUTOFF_MIN, CUTOFF_MIN).astype(np.int64)


def cutoff_minute_expr(day: pl.Expr) -> pl.Expr:
    """:func:`cutoff_minute` of a polars Date expression."""
    return (
        pl.when(day.is_in(_early_series().implode()))
        .then(pl.lit(EARLY_CUTOFF_MIN))
        .otherwise(pl.lit(CUTOFF_MIN))
    )


def before_cutoff_expr(ts_ny: pl.Expr) -> pl.Expr:
    """Whether a New York datetime expression (naive wall clock or tz-aware New York) is
    strictly before its day's cutoff (seconds count: 15:29:59 is before, 15:30:00 is not)."""
    mins = ts_ny.dt.hour().cast(pl.Int32) * 60 + ts_ny.dt.minute().cast(pl.Int32)
    return mins < cutoff_minute_expr(ts_ny.dt.date())


def known_date_expr(ts_ny: pl.Expr) -> pl.Expr:
    """The New York date of ``ts_ny`` if before its cutoff, else the next calendar day (not
    rolled to a session: callers roll it)."""
    d = ts_ny.dt.date()
    return pl.when(before_cutoff_expr(ts_ny)).then(d).otherwise(d + pl.duration(days=1))
