"""Round-3 rules, one module per thesis family (``docs/alpha_research/intraday3/merge/families.md``).

Each module has ``VARIANTS``, a list of :class:`Variant`. A variant's ``fn`` takes one year of
``r3_data.Data`` and returns the trades frame of ``r3.run``. ``veyra.research.intraday.r3_run`` runs them.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from functools import partial  # noqa: F401 - the rule modules take it from here

import numpy as np
import polars as pl

from veyra.research.intraday.r3 import Spec
from veyra.research.intraday.r3_data import MAD

__all__ = [
    "MAD",
    "Spec",
    "Variant",
    "at",
    "demean",
    "extremes",
    "hold",
    "ratio",
    "sector",
    "sector_rel",
    "sides",
    "to_sector",
]


@dataclass(frozen=True)
class Variant:
    thesis: str
    name: str
    fn: Callable
    spec: Spec
    note: str = ""
    minutes: bool = field(default=False)  # reads the regular-session minutes (``D.m``)


def demean(x: np.ndarray, group: np.ndarray, least: int = 5) -> np.ndarray:
    """``x`` (D, N) less its mean over the session's names of the same ``group`` (integers;
    negative: none). NaN where the group has fewer than ``least`` names."""
    D, N = x.shape
    ok = np.isfinite(x) & (group >= 0)
    g = int(group.max()) + 1
    key = (np.arange(D)[:, None] * g + group)[ok]
    n = np.bincount(key, minlength=D * g)
    s = np.bincount(key, x[ok], minlength=D * g)
    out = np.full(x.shape, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        out[ok] = x[ok] - np.where(n >= least, s / n, np.nan)[key]
    return out


def extremes(x: np.ndarray, q: float = 0.1, least: int = 20) -> np.ndarray:
    """(D, N) int8: +1 for the top ``q`` of the session's finite values, -1 for the bottom ``q``,
    else 0. Sessions with fewer than ``least`` values have none."""
    ok = np.isfinite(x)
    n = ok.sum(axis=1, keepdims=True)
    r = np.argsort(np.argsort(np.where(ok, x, np.inf), axis=1, kind="stable"), axis=1)
    k = np.floor(q * n)
    out = np.where(r < k, -1, np.where((r >= n - k) & ok, 1, 0)).astype(np.int8)
    return np.where(n >= least, out, 0).astype(np.int8)


def hold(m: int, **kw) -> Spec:
    """Out ``m`` minutes after the entry starts."""
    return Spec(exit="hold", hold=m, **kw)


def at(m: int, **kw) -> Spec:
    """Out from minute ``m`` after 09:30."""
    return Spec(exit="minute", at=m, **kw)


def ratio(a, b):
    with np.errstate(invalid="ignore", divide="ignore"):
        return a / b


def sector_rel(D, r, ok=None):
    """``r`` less the average of the names (``ok``) in the same sector ETF."""
    return demean(np.where(D.top(2000) if ok is None else ok, r, np.nan), D.sector)


def to_sector(D, x):
    """The trades frame ``x`` hedged with each name's sector ETF instead of SPY."""
    if not x.height:
        return x.with_columns(pl.lit(None, pl.String).alias("hedge"))
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()])
    return x.with_columns(pl.Series("hedge", D.sector_names(d, j)))


def sector(fn):
    """The rule ``fn`` with sector-ETF hedges."""
    return partial(_sector, fn=fn)


def _sector(D, fn):
    return to_sector(D, fn(D))


def sides(D, x, t, **cols):
    """Trades at minute ``t`` from a signed (D, N) array: its nonzero cells."""
    x = np.nan_to_num(x)
    d, j = np.nonzero(x)
    extra = {k: v[d, j] for k, v in cols.items()}
    return D.frame(d, j, t, np.sign(x[d, j]), **extra)
