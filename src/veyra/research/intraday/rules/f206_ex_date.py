"""F206a (round 4: PF42, CF33, CF2, CF4): the night before the ex-date and the ex-day itself.

The engine books a position turned at the open as two trades; an order of double size pays the auction
twice, so the two legs cost what they show here. The same nights and days without a dividend are in F186
(ordinary nights +1.6, ordinary days -0.2). Dividend dates come from the declaration, public before the
session traded; split and spin-off dates are assumed known the session before."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.clean import prices

from . import Spec, Variant, partial, sector
from . import _calx as X
from . import _events as E
from . import _levels as L
from . import _r4dated as R4
from .f178_ex_dividend import _ex, around
from .f182_split_day import ASSUME, _splits
from .f186_dividend_control import _marks, dated, ordinary


def by_yield(D, before=0, side=-1, t=-5, cap=0.05):
    """Every regular dividend declared in time, weighted by its yield (cut at ``cap``)."""
    e = _ex().filter(~pl.col("special"), pl.col("k") <= pl.col("x") - max(before, 1))
    y = R4.mark(D, e["security_id"], e["x"].to_numpy() - before, e["y"].to_numpy())
    y = np.where(D.top(2000), y, np.nan)
    return X.place(D, np.where(y > 0, side, 0), t, weight=np.clip(np.nan_to_num(y), 0, cap) * 100)


def seen(D, up=True, on="ex", lo=0.01):
    """At 09:25: names on their ex-date (``ordinary``: on ordinary days) whose last pre-market price is above
    (below) the last close less the dividend, more than the sector is: short to the close."""
    x = dated(D, "ex", lo) if on == "ex" else ordinary(D, lo)
    g = E.gap_seen(D)[0]
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = X.ids(D)
    j = np.array([pos[s] for s in x["security_id"].to_list()], np.int64)
    with np.errstate(invalid="ignore"):
        k = g[d, j] > 0 if up else g[d, j] < 0
    return x.filter(pl.Series(k, dtype=pl.Boolean))


@lru_cache(maxsize=1)
def _spun() -> pl.DataFrame:
    """Spin-offs and stock dividends: factors of 0.5% to 99% that aren't whole splits."""
    f = pl.col("split_factor")
    x = (prices.scan_research()
         .filter(pl.col("date").dt.year().is_between(2011, 2021), f.is_between(1.005, 1.9))
         .select("security_id", "date", cut=1 - 1 / f).collect())  # fmt: skip
    return x


def lowered(D, kinds=("special", "spun", "split"), up=False, scale=False, after=0, side=-1, t=-5):
    """Sessions whose displayed price starts at least 3% lower for a mechanical reason: dividends over 3%,
    spin-offs and stock dividends, forward splits. ``up``: only if the last pre-market price is above
    the adjusted close, sector removed; ``scale``: weighted by the cut (to 50%); ``after``: that many
    sessions later (control)."""
    cut = np.zeros((D.D, D.N))
    if "special" in kinds:
        e = _ex().filter(pl.col("y") >= 0.03, pl.col("k") < pl.col("x"))
        cut = np.fmax(cut, R4.mark(D, e["security_id"], e["x"].to_numpy() + after, e["y"].to_numpy()))
    if "spun" in kinds:
        e = _spun()
        cut = np.fmax(cut, R4.mark(D, e["security_id"], R4.nth(e["date"]) + after, e["cut"].to_numpy()))
    if "split" in kinds:
        e = _splits().filter(pl.col("side") == 1)
        c = 1 - 1 / e["f"].to_numpy()
        cut = np.fmax(cut, R4.mark(D, e["security_id"], R4.nth(e["date"]) + after, c))
    x = (cut >= 0.03) & D.top(2000)
    if up:
        with np.errstate(invalid="ignore"):
            x &= E.gap_seen(D)[0] > 0
    w = np.minimum(cut, 0.5) * 10 if scale else np.ones_like(cut)
    return X.place(D, np.where(x, side, 0), t, weight=w)


def shorted(D, third=1, on="ex", lo=0.005, how="either"):
    """Dividend dates of the third of the day's members most (``third`` 1) or least (-1) sold short: by
    short interest where published (2018 on), else by the short share of off-exchange volume.
    ``how``: ``volume``: the short share against its own 60 sessions."""
    x = dated(D, on, lo)
    c = L.crowding(D) if how == "either" else L.pct_rank(np.where(D.top(2000), L.short_volume(D, 5)[1], np.nan))
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = X.ids(D)
    j = np.array([pos[s] for s in x["security_id"].to_list()], np.int64)
    with np.errstate(invalid="ignore"):
        k = c[d, j] > 2 / 3 if third > 0 else c[d, j] < 1 / 3
    return x.filter(pl.Series(k, dtype=pl.Boolean))


def month_before(D, lo=0.01):
    """The nights 21 sessions before an ex-date to come: here 42 sessions after the last one."""
    y, ago, pay = _marks(D)
    ok = (y >= lo) & (ago == 41) & ~pay & D.top(2000)
    return X.place(D, np.where(ok, 1, 0))


P, N = sector, R4.night
OC, NIGHT = Spec(entry="moo"), Spec(entry="moc", exit="open", days=1)
eve = partial(around, lo=0.01)
VARIANTS = [
    Variant("PF42", "main: last close with the dividend to the ex-day open, yield over 1%", N(eve), NIGHT),
    Variant("PF42", "from the close before that", N(partial(eve, before=2)), Spec(entry="moc", exit="open", days=2)),
    Variant("PF42", "ranks 1-500", N(partial(eve, top=500)), NIGHT),
    Variant("PF42", "the same names a month earlier (control)", N(month_before), NIGHT),
    Variant("CF33", "night before, weighted by yield", N(partial(by_yield, before=1, side=1, t=None)), NIGHT),
    Variant("CF33", "ex-day short, weighted by yield", P(by_yield), OC),
    Variant("CF33", "ex-day short, seen above fair at 09:25, over 1%", P(seen), OC),
    Variant("CF33", "ex-day short, seen below fair at 09:25, over 1%", P(partial(seen, up=False)), OC),
    Variant("CF33", "ordinary day, seen above fair, over 1% (control)", P(partial(seen, on="ordinary")), OC),
    Variant("CF2", "main: every mechanical cut over 3%, short open to close", P(lowered), OC, ASSUME),
    Variant("CF2", "seen above the adjusted close", P(partial(lowered, up=True)), OC, ASSUME),
    Variant("CF2", "weighted by the cut", P(partial(lowered, scale=True)), OC, ASSUME),
    Variant("CF2", "spin-offs and stock dividends alone", P(partial(lowered, kinds=("spun",))), OC, ASSUME),
    Variant("CF2", "from that close, 2 sessions", P(partial(lowered, t=None)), Spec(entry="moc", exit="close", days=2), ASSUME),
    Variant("CF2", "the same names 5 sessions later (control)", P(partial(lowered, after=5)), OC, ASSUME),
    Variant("CF2", "5 sessions later, seen above (control)", P(partial(lowered, after=5, up=True)), OC, ASSUME),
    Variant("CF4", "main: ex-date, most shorted third, over 0.5%", P(shorted), OC),
    Variant("CF4", "ex-date, least shorted third", P(partial(shorted, third=-1)), OC),
    Variant("CF4", "ex-date, short volume high for the name", P(partial(shorted, how="volume")), OC),
    Variant("CF4", "ex-date, short volume low for the name", P(partial(shorted, how="volume", third=-1)), OC),
    Variant("CF4", "pay date, most shorted third (control)", P(partial(shorted, on="pay")), OC),
    Variant("CF4", "pay date, least shorted third (control)", P(partial(shorted, on="pay", third=-1)), OC),
]  # fmt: skip
