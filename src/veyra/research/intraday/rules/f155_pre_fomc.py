"""F155: stocks have risen in the 24 hours before scheduled FOMC statements. Three theses from three lenses are the
same trade; each keeps its own legs. About 80 meetings in 2012-2021."""

import numpy as np
import polars as pl

from . import Spec, Variant, extremes, partial, sides
from . import _cross as X
from ._fed import ahead, presser, statement
from ._macro import vix_rank


def eve(D, name="SPY", t=270, conf=False, vix=None, rising=False, hedge=None):
    """The session before a scheduled statement at ``t``: long ``name``, out five minutes before the statement. ``conf``: meetings with
    a press conference. ``vix``: VIX over (True) or under its one-year median. ``rising``: VIX up over the last 5 sessions."""
    s = ahead(statement(D))
    on = s > 0
    if conf:
        on &= ahead(presser(D))
    if vix is not None:
        on &= (vix_rank(D) > 0.5) == vix
    if rising:
        from veyra.research.intraday.r3_data import _vix

        v = _vix()
        i = np.searchsorted(v["date"].to_numpy().astype("datetime64[D]"), D.dates) - 1
        c = v["close"].to_numpy()
        on &= c[i] > c[i - 5]
    f = X.signal(D, name, on.astype(int), t, hedge)
    d = np.flatnonzero(on)
    return f.with_columns(exit_t=pl.Series((s[d] - 5).astype(float)))


def morning(D, name="SPY", t=-5):
    """The statement day itself from the open to five minutes before the statement."""
    s = statement(D)
    f = X.signal(D, name, (s > 0).astype(int), t)
    return f.with_columns(exit_t=pl.Series((s[s > 0] - 5).astype(float)))


def betas(D, t=370):
    """The day before: the highest against the lowest fifth of beta (ranks 1-1,000)."""
    s = ahead(statement(D))
    x = extremes(np.where(D.top(1000), D.pre["beta"], np.nan), 0.2) * (s > 0)[:, None]
    f = sides(D, x, t)
    d = np.searchsorted(D.dates, f["session"].to_numpy().astype(D.dates.dtype))
    return f.with_columns(exit_t=pl.Series((s[d] - 5).astype(float)))


N = {"hedge": None}
day = Spec(exit="minute", days=1, **N)
close = Spec(entry="moc", exit="minute", days=1, **N)
VARIANTS = [
    Variant("FL87", "main: SPY, 14:00 the day before to 5 minutes before", eve, day),
    Variant("FL87", "the afternoon before", eve, Spec(**N)),
    Variant("FL87", "VIX rose over the last week", partial(eve, rising=True), day),
    Variant("FL87", "high against low beta, from the close before", betas, close),
    Variant("EV135", "main: SPY, the close before to 5 minutes before", partial(eve, t=370), close),
    Variant("EV135", "QQQ", partial(eve, name="QQQ", t=370), close),
    Variant("EV135", "IWM", partial(eve, name="IWM", t=370), close),
    Variant("EV135", "press conference meetings only", partial(eve, t=370, conf=True), close),
    Variant("EV135", "VIX over its one-year median", partial(eve, t=370, vix=True), close),
    Variant(
        "TS19",
        "main: the night before (close to open)",
        partial(eve, t=370),
        Spec(entry="moc", exit="open", days=1, **N),
    ),
    Variant(
        "TS19",
        "the morning (open to 5 minutes before)",
        morning,
        Spec(entry="moo", exit="minute", **N),
    ),
    Variant("TS19", "TLT, 14:00 the day before (contrast)", partial(eve, name="TLT"), day),
]
