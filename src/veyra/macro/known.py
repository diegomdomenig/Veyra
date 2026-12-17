"""When a macro value becomes usable: the known-date rules.

A strategy decides at the decision cutoff (15:30 New York time, 12:30 on an early close:
``veyra.qa.nyse_calendar.cutoff_minute``) and trades the close. A value is *known* on the
first NYSE session at whose cutoff it had been published:

- **Releases** (CPI 08:30, industrial production 09:15, UMich 10:00, Freddie Mac 12:00, FOMC
  statements 14:00/14:15, ...): published before 15:30, so known on the publication date if it
  is a session, else the next session. ALFRED's ``realtime_start`` is the publication date (the
  day the value entered FRED; when FRED loads a release a day late this is conservative).
- **Releases at or after 15:30, or at an unknown time** (H.4.1 at 16:30, H.10 FX at 16:15,
  H.8 at 16:15, St. Louis stress index, ...): known on the first session *after* the
  publication date.
- **Daily market observations** (``kind == "close"``: Treasury yields, VIX, oil, FX fixings):
  an observation describes day *d*'s close or end-of-day fixing, so it is never known before
  the first session after *d*, even when ALFRED dates it *d*. FRED usually loads these the
  next morning (``realtime_start`` = *d* + 1), from data public the evening of *d*, so their
  ``realtime_start`` counts as a before-cutoff publication. The exception is a source whose
  publication day FRED records and which publishes after 15:30: the H.10 FX rates and dollar
  indexes come out weekly, Mondays 16:15 ET, for the previous week, so they are known the
  Tuesday (``calendar.LATE_CLOSE_RELEASES``).

Every value is also floored at the first session after its observation date: nothing about a
period is known before the period's first day has ended.

Observations ALFRED backfilled when it started tracking a series (or history added later)
carry that vintage date as ``realtime_start``, often years after their true publication. They stay as they are in
``known`` (strict, no look-ahead) and get an estimated ``known_est`` (observation date + the
series' median publication lag), flagged ``backfill``. Their values are revised ones.
"""

from __future__ import annotations

from datetime import date, time, timedelta

import numpy as np
import polars as pl

from veyra.qa import nyse_calendar
from veyra.qa.nyse_calendar import holidays

CUTOFF = time(15, 30)  # the regular-day cutoff; early closes: nyse_calendar.cutoff_minute

# NYSE closures before 2004 that the rule-based calendar (2004 onward) does not know.
EXTRA_CLOSURES = {
    date(1994, 4, 27),  # Nixon funeral
    date(2001, 9, 11),
    date(2001, 9, 12),
    date(2001, 9, 13),
    date(2001, 9, 14),
}

_SESSIONS: np.ndarray | None = None


def sessions(start: date = date(1900, 1, 1), end: date = date(2040, 12, 31)) -> np.ndarray:
    """NYSE sessions (weekdays less holidays) as datetime64[D], from the rule-based calendar.

    Before 1952 Saturday sessions and many one-off closures are not modelled; that history
    is far outside any backtest and only matters for the date arithmetic of old vintages.
    """
    global _SESSIONS
    if _SESSIONS is None:
        hol = set(EXTRA_CLOSURES)
        for y in range(1900, 2041):
            hol.update(holidays(y))
        days = np.arange(np.datetime64("1900-01-01"), np.datetime64("2041-01-01"))
        wd = (days.astype("int64") - 4) % 7  # 1970-01-01 was a Thursday: Monday == 0
        mask = wd < 5
        hol_arr = np.array(sorted(hol), dtype="datetime64[D]")
        mask &= ~np.isin(days, hol_arr)
        _SESSIONS = days[mask]
    s = _SESSIONS
    return s[(s >= np.datetime64(start)) & (s <= np.datetime64(end))]


def session_on_or_after(d: pl.Series, strict: bool = False) -> pl.Series:
    """First session ``>= d`` (``> d`` when ``strict``), elementwise on a Date series."""
    s = sessions()
    arr = d.cast(pl.Date).to_numpy().astype("datetime64[D]")
    nat = np.isnat(arr)
    idx = np.searchsorted(s, np.where(nat, s[0], arr), side="right" if strict else "left")
    out = pl.Series(d.name, s[np.minimum(idx, len(s) - 1)], dtype=pl.Date)
    return out.scatter(np.flatnonzero(nat), None) if nat.any() else out


def after_cutoff(release_et: str | None, on: date | None = None) -> bool:
    """Whether a release at ``release_et`` ('HH:MM' Eastern, or None if unknown) comes too
    late for the same day's decision: at or after 15:30, or after 12:30 when ``on`` (the
    release day) is an early close. Unknown times are treated as late."""
    if not release_et:
        return True
    h, m = (int(x) for x in release_et.split(":"))
    cut = nyse_calendar.cutoff_minute(on) if on is not None else nyse_calendar.CUTOFF_MIN
    return h * 60 + m >= cut


def late_rows(published: pl.Series, *, late: bool, release_et: str | None = None) -> pl.Series:
    """Per row: whether a publication on that date counts from the next session. Every row
    when ``late``; else (with a known ``release_et``) the rows whose date is an early close
    on which the release comes after the 12:30 cutoff."""
    if late or not release_et:
        return pl.Series("late", [late] * len(published), dtype=pl.Boolean)
    h, m = (int(x) for x in release_et.split(":"))
    days = published.cast(pl.Date).to_numpy().astype("datetime64[D]")
    cut = nyse_calendar.cutoff_minutes(days)
    return pl.Series("late", (h * 60 + m) >= cut, dtype=pl.Boolean)


def session_from(published: pl.Series, late: pl.Series) -> pl.Series:
    """The session of each publication date, or the next one where ``late``."""
    on = session_on_or_after(published, strict=False)
    after = session_on_or_after(published, strict=True)
    out = pl.DataFrame({"on": on, "after": after, "late": late}).select(
        pl.when(pl.col("late")).then(pl.col("after")).otherwise(pl.col("on"))
    )
    return out.to_series().alias(published.name)


def known_dates(
    obs_date: pl.Series,
    published: pl.Series,
    *,
    late: bool,
    close: bool = False,
    release_et: str | None = None,
) -> pl.Series:
    """Known date per row: the publication date's session (the next one when the publication
    comes after the cutoff: ``late``, or ``release_et`` after 12:30 on an early close). Never
    before the observation date's own session; for ``close`` observations never before the
    session after it."""
    pub = session_from(published, late_rows(published, late=late, release_et=release_et))
    floor = session_on_or_after(obs_date, strict=close)
    out = pl.DataFrame({"a": pub, "b": floor}).select(pl.max_horizontal("a", "b")).to_series()
    return out.alias("known")


def median_lag_days(first_pub: pl.DataFrame, first_vintage: date) -> float | None:
    """Median days from observation date to first publication, over observations dated on or
    after the series' first ALFRED vintage (new data published while ALFRED was tracking)."""
    lag = first_pub.filter(pl.col("date") >= first_vintage).select(
        (pl.col("realtime_start") - pl.col("date")).dt.total_days()
    )
    if lag.height == 0:
        return None
    return float(lag.to_series().median())


DEFAULT_LAG = {"D": 1, "W": 6, "BW": 10, "M": 30, "Q": 60, "SA": 90, "A": 90}


def backfill_mask(
    obs_date: pl.Series,
    realtime_start: pl.Series,
    first_pub: pl.Series,
    first_vintage: date,
    lag: float,
) -> pl.Series:
    """First rows of observations dated before the series' first ALFRED vintage that first
    appear much later than the usual publication lag (history loaded when ALFRED began
    tracking the series, or added later): their ``realtime_start`` is not a publication date.

    Observations dated after the first vintage are never flagged, so a release genuinely
    delayed (e.g. by the 2013 or 2025 government shutdowns) keeps its real date.
    """
    days = (realtime_start - obs_date).dt.total_days()
    return (obs_date < first_vintage) & (realtime_start == first_pub) & (days > 2 * lag + 7)


def shift_days(d: pl.Series, days: float) -> pl.Series:
    return d + timedelta(days=round(days))
