"""Panel rows of dates that may lie after the panel's last session (expected releases, scheduled
events): they get the row they will have on the NYSE calendar. A plain ``searchsorted`` gives
them all row T, as if they fell on the next session; in live use the last row is the one that
matters."""

from __future__ import annotations

from datetime import timedelta
from functools import lru_cache

import numpy as np

DAYS = 430  # calendar days ahead: a year-ahead date plus some room


@lru_cache(maxsize=8)
def _after(last) -> np.ndarray:
    from veyra.research.panel import nyse_sessions

    return nyse_sessions(last + timedelta(days=1), last + timedelta(days=DAYS))


def sessions(p) -> np.ndarray:
    """The panel's sessions followed by the NYSE sessions of the next ``DAYS`` days."""
    s = p.dates.astype("datetime64[D]")
    return np.concatenate([s, _after(s[-1].item())])


def rows(p, dates) -> np.ndarray:
    """Row of the first session on or after each date; rows from T on lie after the panel."""
    return np.searchsorted(sessions(p), np.asarray(dates).astype("datetime64[D]"))


def rows_of_days(p, days: np.ndarray) -> np.ndarray:
    """``rows`` for day numbers (days since 1970, as floats); a missing one gets the last row."""
    s = sessions(p).astype(np.int64).astype(np.float64)
    return np.searchsorted(s, np.where(np.isfinite(days), days, np.inf))
