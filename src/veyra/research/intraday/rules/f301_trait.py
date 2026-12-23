"""F301, L-02 and L-03: how far news travels in a cluster, and which names in it are not read.

L-02. For tonight's source the cluster is the source and its quiet linked names of tonight. Trait: the slope of past
opening prints on implied moves in the events, 40 to 250 sessions ago, whose source was one of these names
(at least five). Prints only; no day's return enters. The sources are cut into fifths at the quantiles of the
250 sessions before, and L-04 is traded in every fifth.
Forecast, written before any return was seen: 8, 13, 17, 23, 35 bp (B) or 12, 15, 18, 21, 26 (A) by fifth. **Top less
bottom of 10 or more confirms it, under 5 refutes it, between them nothing is decided.** To be compared at equal
implied move too: ``EVEN`` weights the bands of the implied move alike in both fifths (shares counted on
2012-2017, before any return by fifth was seen).

L-03. Unread = 1 - the name's own slope (5 to 250 sessions ago, at least 8 mornings) over its cluster's trait, cut to
0-1. Forecast for the four cells: cluster passes news on and the name lags 30, passes on and the name keeps up 12,
does not pass on 5 and 5. Refuted if lagging names of dead clusters earn as much, or names that keep up more.
The halves are cut at the medians of the 250 sessions before: the trait among all candidate trades; unread among those of
the upper half; in the lower half, where unread has no meaning (a trait near zero), the name's own slope.

Fixed for 2018-2021, after 2012-2017 had been seen: L-02, top less bottom fifth of 10 or more confirms, under 5
refutes (2012-2017: 5.1, t 1.1, undecided). L-03, live cluster, lags less keeps up of 10 or more (2012-2017: 0.5,
t 0.2, refuted)."""

import numpy as np
import polars as pl

from . import Variant, partial, sector
from . import _events as E
from . import _links5 as K
from .f301_limit import LOO

C = pl.col
DIRT = (
    "10",
    "12",
    "13",
    "14",
    "29",
    "46",
    "49",
)  # mining, oil, gas, refining, pipelines, utilities
BANDS = (0.25, 0.4, 0.6, 0.9, 1.4, 2.5)
# weight of a band of the implied move in the bottom and top fifth: its share among both over its share here
EVEN = {
    1: (0.97, 0.95, 0.96, 1.01, 1.08, 0.93),
    5: (1.03, 1.05, 1.04, 0.99, 0.93, 1.08),
    "keep": (1.13, 1.12, 1.06, 1.01, 0.94, 0.94),
    "lag": (0.90, 0.90, 0.95, 0.99, 1.07, 1.07),
}


def even(D, x, key):
    w = np.asarray(EVEN[key])
    b = np.searchsorted(BANDS, np.abs(x["want"].to_numpy()), side="right") - 1
    return x.with_columns(weight=pl.Series(w[b]))


def trait(D, fifth, only=None, clean=False, flat=False):
    """L-04 of the sources of one ``fifth`` (a tuple: of several)."""
    x = K.fifths(D, K.linked(D, only=only))
    x = x.filter(C("fifth").is_in(list(fifth) if isinstance(fifth, tuple) else [fifth]))
    if clean:
        d, i = E.cols(x, "d", "src")
        s = D.pre["sic2"][d, i].astype(int)
        x = x.filter(pl.Series(~np.isin(s, [int(v) for v in DIRT])))
    if not x.height:
        return K.none(D)
    y = K.order(D, K.N.total(x, C("n")))
    return even(D, y, fifth) if flat else y


def dose(D):
    """L-04 with the trait over the past year's 80% quantile as size (0 to 1.5)."""
    x = K.graded(D, K.linked(D)).filter(C("trait").is_not_null())
    if not x.height:
        return K.none(D)
    g = K.per_trade(x)
    t = K.table(K.SOURCES)
    top = K.cuts(D, t["date"].to_numpy(), t["trait"].to_numpy(), (0.8,))[g["d"].to_numpy(), 0]
    w = np.clip(g["trait"].to_numpy() / top, 0, 1.5)
    ok = np.isfinite(w) & (w > 0)
    return K.order(D, g.filter(pl.Series(ok)), weight=w[ok])


def cells(D, x):
    """The candidate trades with ``live`` (their trait in its upper half) and ``lag`` (unread in its upper half; in
    dead clusters the own slope in its lower half), and ``lag3``, the same with halves within the size group."""
    x = K.graded(D, x).filter(C("trait").is_not_null())
    g = K.per_trade(x)
    d, j = E.cols(g, "d", "j")
    own, T = K.own_slope(D)[d, j], g["trait"].to_numpy()
    size = K.group(D.pre["rank"][d, j])
    t = K.table(K.TRADES)
    day, q, o, s = (t[c].to_numpy() for c in ("date", "trait", "own", "size"))
    mid = K.cuts(D, day, q, (0.5,))[:, 0]
    # was each past trade in the upper half on its own morning?
    cal, first = K.sessions(), D.dates[0].astype("datetime64[D]")
    k = (day >= cal[max(np.searchsorted(cal, first) - 260, 0)]) & (
        day <= D.dates[-1].astype("datetime64[D]")
    )
    day, q, o, s = day[k], q[k], o[k], s[k]
    hot = q >= _past(day, t)
    with np.errstate(invalid="ignore", divide="ignore"):
        u_then, u_now = np.clip(1 - o / q, 0, 1), np.clip(1 - own / T, 0, 1)
        known, live = np.isfinite(o), mid[d] <= T

        def lag(pick, sel):
            hi = K.cuts(D, day[known & hot & pick], u_then[known & hot & pick], (0.5,), 60)[:, 0]
            lo = K.cuts(D, day[known & ~hot & pick], o[known & ~hot & pick], (0.5,), 60)[:, 0]
            ok = (
                sel
                & np.isfinite(own)
                & np.isfinite(mid[d])
                & np.isfinite(np.where(live, hi[d], lo[d]))
            )
            return ok, np.where(live, u_now > hi[d], own < lo[d])

        ok, a = lag(np.ones(day.size, bool), np.ones(d.size, bool))
        ok3, a3 = np.zeros(d.size, bool), np.zeros(d.size, bool)
        for z in range(3):
            v, b = lag(s == z, size == z)
            ok3 |= v
            a3 = np.where(v, b, a3)
    g = g.with_columns(
        live=pl.Series(live),
        lag=pl.Series(a),
        ok=pl.Series(ok),
        lag3=pl.Series(a3),
        ok3=pl.Series(ok3),
    )
    return g


def _past(day, t):
    """The median trait of the 250 sessions before, for each past trade."""
    u, inv = np.unique(day, return_inverse=True)

    class Days:  # what ``cuts`` reads of ``Data``
        dates, D = u.astype("datetime64[D]"), u.size

    return K.cuts(Days, t["date"].to_numpy(), t["trait"].to_numpy(), (0.5,))[inv, 0]


def cell(D, live, lag, by_size=False, flat=False):
    x = K.linked(D)
    if not x.height:
        return K.none(D)
    g = cells(D, x)
    ok, a = ("ok3", "lag3") if by_size else ("ok", "lag")
    g = g.filter(C(ok) & (C("live") == live) & (C(a) == lag))
    y = K.order(D, g)
    return even(D, y, "lag" if lag else "keep") if flat else y


def P(fn=trait, **kw):
    return sector(partial(fn, **kw))


RES = C("ev").is_in(["E", "M"])
HOT, COLD = "news travels", "it does not"
VARIANTS = [
    Variant("L-02", "main: top fifth", P(fifth=5), LOO),
    Variant("L-02", "fourth fifth", P(fifth=4), LOO),
    Variant("L-02", "third fifth", P(fifth=3), LOO),
    Variant("L-02", "second fifth", P(fifth=2), LOO),
    Variant("L-02", "control: bottom fifth", P(fifth=1), LOO),
    Variant("L-02", "top fifth, even implied move", P(fifth=5, flat=True), LOO),
    Variant("L-02", "control: bottom fifth, even implied move", P(fifth=1, flat=True), LOO),
    Variant("L-02", "no trait known", P(fifth=0), LOO),
    Variant("L-02", "every source, size by the trait", P(dose), LOO),
    Variant("L-02", "results only, top fifth", P(fifth=5, only=RES), LOO),
    Variant("L-02", "control: results only, bottom fifth", P(fifth=1, only=RES), LOO),
    Variant("L-02", "no commodities or utilities, top fifth", P(fifth=5, clean=True), LOO),
    Variant("L-02", "control: no commodities or utilities, bottom fifth", P(fifth=1, clean=True), LOO),
    Variant("L-03", f"main: {HOT}, the name lags", P(cell, live=True, lag=True), LOO),
    Variant("L-03", f"control: {HOT}, the name keeps up", P(cell, live=True, lag=False), LOO),
    Variant("L-03", f"control: {COLD}, the name lags", P(cell, live=False, lag=True), LOO),
    Variant("L-03", f"control: {COLD}, the name keeps up", P(cell, live=False, lag=False), LOO),
    Variant("L-03", f"halves within size, {HOT}, lags", P(cell, live=True, lag=True, by_size=True), LOO),
    Variant("L-03", f"control: halves within size, {HOT}, keeps up", P(cell, live=True, lag=False, by_size=True), LOO),
    Variant("L-03", f"even implied move, {HOT}, lags", P(cell, live=True, lag=True, flat=True), LOO),
    Variant("L-03", f"control: even implied move, {HOT}, keeps up", P(cell, live=True, lag=False, flat=True), LOO),
]  # fmt: skip
DIFFS = [
    ("L-02 main: top fifth", "L-02 control: bottom fifth"),
    ("L-02 top fifth, even implied move", "L-02 control: bottom fifth, even implied move"),
    ("L-02 results only, top fifth", "L-02 control: results only, bottom fifth"),
    ("L-02 no commodities or utilities, top fifth", "L-02 control: no commodities or utilities, bottom fifth"),
    (f"L-03 main: {HOT}, the name lags", f"L-03 control: {HOT}, the name keeps up"),
    (f"L-03 main: {HOT}, the name lags", f"L-03 control: {COLD}, the name lags"),
    (f"L-03 control: {COLD}, the name lags", f"L-03 control: {COLD}, the name keeps up"),
    (f"L-03 halves within size, {HOT}, lags", f"L-03 control: halves within size, {HOT}, keeps up"),
    (f"L-03 even implied move, {HOT}, lags", f"L-03 control: even implied move, {HOT}, keeps up"),
]  # fmt: skip
