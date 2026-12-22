"""F217b (round 4, CF17): a gain becomes long term after a year, so holders who bought in one crowded
session wait for day 366; losses are worth more before it. The crowd: a session of over 6 times the median
volume of 60 sessions, a year ago. The gain is measured from that session's close."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.clean import prices
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_flow

from . import Spec, Variant, partial, sector
from . import _calx as X
from . import _events as E
from . import _r4dated as R4


@lru_cache(maxsize=1)
def crowds() -> pl.DataFrame:
    """security, day, k: sessions of over 6 times the median volume (shares of the day) of the 60 before."""
    v = pl.col("volume").cast(pl.Float64) / pl.col("cum")
    return (
        prices.scan_research().filter(pl.col("date").dt.year().is_between(2010, 2021))
        .select("security_id", "date", "volume", "split_factor", "close").sort("security_id", "date")
        .with_columns(cum=pl.col("split_factor").fill_null(1.0).cum_prod().over("security_id"))
        .with_columns(k=v / v.rolling_median(60, min_samples=40).shift(1).over("security_id"))
        .filter(pl.col("k") > 6, pl.col("volume") * pl.col("close") > 5e6)
        .select("security_id", "date", "k").collect()
    )  # fmt: skip


def _retail(D, sec, day) -> np.ndarray:
    """Retail buys less sells over their sum on the days a year before (NaN unknown)."""
    out = np.full(len(day), np.nan)
    for y in np.unique(day.astype("datetime64[Y]").astype(int) + 1970):
        f = r3_flow.load(int(y))
        if not f:
            continue
        m = MP.load_year(int(y), ())
        pos = {s: i for i, s in enumerate(m.ids)}
        i = np.flatnonzero(day.astype("datetime64[Y]").astype(int) + 1970 == y)
        d = np.searchsorted(m.dates, day[i])
        j = np.array([pos.get(sec[q], -1) for q in i])
        k = j >= 0
        b, s = (np.nansum(np.asarray(f[c][d[k], :, j[k]], np.float64), axis=1) for c in ("rbuy", "rsell"))
        with np.errstate(invalid="ignore", divide="ignore"):
            out[i[k]] = (b - s) / (b + s)
    return out


def anniversary(D, months=12, shift=1, lo=0.30, hi=np.inf, side=-1, retail=None, t=-5, top=2000):
    """``shift`` sessions after the day ``months`` months after a crowd (negative: before), when the
    return since its close is in [lo, hi). ``retail``: retail bought net then (True) or sold."""
    c = crowds()
    due = R4.nth(c["date"].dt.offset_by(f"{months}mo")) + shift - (1 if shift > 0 else 0)
    if shift > 0:  # the first session on which a year and a day have passed
        due = R4.nth(c["date"].dt.offset_by(f"{months}mo"), "right") + shift - 1
    pos, a = X.ids(D), int(X.where(D)[0])
    j = np.array([pos.get(s, -1) for s in c["security_id"]], np.int64)
    k = (j >= 0) & (due >= a) & (due < a + D.D)
    j, d = j[k], due[k] - a
    base, sec, day = R4.nth(c["date"])[k], c["security_id"].to_numpy()[k], c["date"].to_numpy()[k].astype("datetime64[D]")
    g = np.full(d.size, np.nan)
    for q in np.unique(d):
        w = np.flatnonzero(d == q)
        for b in np.unique(base[w]):
            z = w[base[w] == b]
            g[z] = X.grown(D, int(q), int(b))[j[z]]
    with np.errstate(invalid="ignore"):
        ok = (g >= lo) & (g < hi) & D.top(top)[d, j] & ~E.mask(D, E.releases(D))[d, j]
        if retail is not None:
            r = _retail(D, sec, day)
            ok &= r > 0 if retail else r < 0
    x = np.zeros((D.D, D.N))
    x[d[ok], j[ok]] = side
    return X.place(D, x, t)


P = sector
S2 = Spec(entry="moo", exit="close", days=2)
W1 = Spec(entry="moo", exit="close", days=5)
LOSS = {"lo": -9.0, "hi": -0.20, "shift": -5}
VARIANTS = [
    Variant("CF17", "main: up 30% since, the day after the year, 3 sessions", P(anniversary), S2),
    Variant("CF17", "retail bought net a year ago", P(partial(anniversary, retail=True)), S2),
    Variant("CF17", "retail sold net a year ago", P(partial(anniversary, retail=False)), S2),
    Variant("CF17", "up over 60%", P(partial(anniversary, lo=0.6)), S2),
    Variant("CF17", "ranks 1-500", P(partial(anniversary, top=500)), S2),
    Variant("CF17", "9 months (control)", P(partial(anniversary, months=9)), S2),
    Variant("CF17", "15 months (control)", P(partial(anniversary, months=15)), S2),
    Variant("CF17", "down 20%: 5 sessions before the year, 6 sessions", P(partial(anniversary, **LOSS)), W1),
    Variant("CF17", "down 20%, 5 sessions before 9 months (control)", P(partial(anniversary, **LOSS, months=9)), W1),
    Variant("CF17", "down 20%, 5 sessions before 15 months (control)", P(partial(anniversary, **LOSS, months=15)), W1),
]  # fmt: skip
