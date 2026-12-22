"""F46: near a limit-up limit-down band a fast move snaps back or is pulled to it.

The band: 5% (ranks 1-500, in place of the index lists) or 10% around the average price of the last 5
minutes, doubled before 09:45 and from 15:35. From April 2013."""

import numpy as np

from . import Variant, hold, partial, ratio
from . import _levels as L
from .f45_pauses import START


def near(D, within=0.01, move=0.03, side=-1, t0=5, t1=375, news=False):
    """The first minute of a name (30 minutes between two) whose price is within 1% of a band after
    a move of 3% in 5 minutes: against it."""
    ok = D.top(1000) & ~D.early[:, None] & (D.dates >= START)[:, None]
    with np.errstate(invalid="ignore", divide="ignore"):
        rng = np.asarray(D.b.high) / np.asarray(D.b.low) - 1
        step = np.abs(D.px[:, 1:] / D.px[:, :-1] - 1)
    d, j = np.nonzero(
        ok & ((np.nan_to_num(rng) > 0.02).any(axis=1) | (np.nan_to_num(step) > 0.02).any(axis=1))
    )
    i = np.arange(390)
    wide = np.where((i < 15) | (i >= 365), 2, 1)
    out = []
    for a in range(0, d.size, 20_000):
        dd, jj = d[a : a + 20_000], j[a : a + 20_000]
        p = np.asarray(D.m.px[dd, jj], np.float64)
        q, n = np.nan_to_num(p), np.isfinite(p)
        c, m = (
            np.cumsum(np.pad(q, ((0, 0), (6, 0))), axis=1),
            np.cumsum(np.pad(n, ((0, 0), (6, 0))), axis=1),
        )
        ref = ratio(c[:, 5:-1] - c[:, :-6], m[:, 5:-1] - m[:, :-6])  # the 5 minutes before each
        full = m[:, 5:-1] - m[:, :-6] >= 4
        g = ratio(p, ref) - 1
        r5 = np.full(p.shape, np.nan)
        r5[:, 5:] = ratio(p[:, 5:], p[:, :-5]) - 1
        band = np.where(D.pre["rank"][dd, jj] < 500, 0.05, 0.10)[:, None] * wide
        with np.errstate(invalid="ignore"):
            hit = (
                full & (np.abs(g) >= band - within) & (np.abs(g) < band) & (r5 * np.sign(g) >= move)
            )
        hit[:, : t0 - 1] = hit[:, t1:] = False
        last = np.full(dd.size, -99)
        for k in np.flatnonzero(hit.any(axis=0)):
            r = np.flatnonzero(hit[:, k] & (k - last >= 30))
            last[r] = k
            x, y, t = dd[r], jj[r], np.full(r.size, k + 1)
            w = L.split_news(D, x, y, t, news)
            out.append(D.frame(x[w], y[w], t[w], side * np.sign(g[r, k])[w]))
    return L.concat(D, out)


def W1(m):
    return hold(m, width=1)


M = {"minutes": True}
VARIANTS = [
    Variant("FL69", "main: within 1%, no news, faded 10 minutes", near, W1(10), **M),
    Variant("FL69", "5 minutes", near, W1(5), **M),
    Variant("FL69", "30 minutes", near, W1(30), **M),
    Variant("FL69", "within 2%", partial(near, within=0.02), W1(10), **M),
    Variant("FL69", "within 0.5%", partial(near, within=0.005), W1(10), **M),
    Variant("FL69", "09:45-09:50, the bands just halved", partial(near, t0=16, t1=20), W1(10), **M),
    Variant("FL69", "with news, faded (control)", partial(near, news=True), W1(10), **M),
]  # fmt: skip
