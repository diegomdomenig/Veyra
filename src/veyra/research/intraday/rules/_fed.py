"""Scheduled FOMC days for F154-F156. ``_macro.fomc`` also has the unscheduled meeting of 3 March 2020 and its
minutes date, which nobody knew ahead: they are left out here."""

import numpy as np
import polars as pl

from ._macro import MACRO, fomc

UNPLANNED = np.datetime64("2020-03-03")


def statement(D):
    """(D,) minute after 09:30 of a scheduled statement, -1 on other days."""
    return np.where(D.dates == UNPLANNED, -1, fomc(D))


def minutes(D):
    return np.where(D.dates == UNPLANNED, -1, fomc(D, "minutes"))


def presser(D):
    """(D,) days with a press conference: meetings with projections, all from 2019."""
    f = pl.read_parquet(MACRO / "fomc.parquet").filter(
        pl.col("sep") & pl.col("statement_date").is_not_null()
    )
    days = f["statement_date"].to_numpy().astype(D.dates.dtype)
    return (statement(D) > 0) & (np.isin(D.dates, days) | (D.dates >= np.datetime64("2019-01-01")))


def ahead(x):
    """What tomorrow is: known from the calendar."""
    return np.append(x[1:], False if x.dtype == bool else -1)
