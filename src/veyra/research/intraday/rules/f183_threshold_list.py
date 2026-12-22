"""F183: names on the Reg SHO threshold list for 13 settlement days must be bought in by the open. The
list of a day is known the next session (``known``)."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config

from . import Spec, Variant, partial, sector
from . import _calx as X


@lru_cache(maxsize=1)
def _lists() -> pl.DataFrame:
    x = pl.read_parquet(config.DATA_DIR / "clean" / "finra" / "threshold.parquet").filter(
        pl.col("security_id").is_not_null(), pl.col("known").dt.year().is_between(2011, 2023))  # fmt: skip
    return (
        x.group_by("known", "security_id")
        .agg(pl.col("run_days").max())
        .sort("known", "security_id")
    )


def days_on(D) -> np.ndarray:
    """(D, N) days in a row on the list, by the list known that session (0: not on it)."""
    if "_threshold" not in D.__dict__:
        e, pos = _lists(), X.ids(D)
        e = e.filter(pl.col("security_id").is_in(list(pos)))
        q = e["known"].to_numpy().astype(D.dates.dtype)
        d = np.searchsorted(D.dates, q)
        j, n = np.array([pos[s] for s in e["security_id"]], np.int64), e["run_days"].to_numpy()
        ok = d < D.D
        ok[ok] = D.dates[d[ok]] == q[ok]
        out = np.zeros((D.D, D.N))
        out[d[ok], j[ok]] = n[ok]
        D.__dict__["_threshold"] = out
    return D.__dict__["_threshold"]


def listed(D, lo=10, hi=14):
    n = days_on(D)
    return X.place(D, D.top(2000) & (n >= lo) & (n <= hi))


def removed(D):
    """Gone from the list after 5 days or more on it: short."""
    n = days_on(D)
    old = np.vstack([np.zeros((1, D.N)), n[:-1]])
    any_list = (n > 0).any(axis=1, keepdims=True)
    return X.place(D, np.where(D.top(2000) & (old >= 5) & (n == 0) & any_list, -1, 0))


def M(m):
    return Spec(entry="moc", exit="minute", at=m, days=1, early=True)


O = Spec(entry="moc", exit="open", days=1, early=True)  # noqa: E741
P = sector
VARIANTS = [
    Variant("FL70", "main: days 10 to 14, close to 09:45", P(listed), M(15)),
    Variant("FL70", "to the open", P(listed), O),
    Variant("FL70", "to 10:00", P(listed), M(30)),
    Variant("FL70", "any day on the list", P(partial(listed, lo=1, hi=999)), M(15)),
    Variant("FL70", "day 1 and 2 (control)", P(partial(listed, lo=1, hi=2)), M(15)),
    Variant("FL70", "over 14 days", P(partial(listed, lo=15, hi=999)), M(15)),
    Variant("FL70", "off the list, short, 3 sessions", P(removed), Spec(entry="moc", exit="close", days=3, early=True)),
]  # fmt: skip
