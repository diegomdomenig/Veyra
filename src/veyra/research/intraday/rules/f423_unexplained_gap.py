"""F423 (LD-02): the opening gap that fund and neighbours don't explain, in a stock they usually do.

Story: a market-on-open order hits a thin opening auction overnight without a headline. If the fund and the neighbours open
elsewhere, the gap is the price of haste. LL58 found it with the sector fund as the ruler, in gaps of 2.5 *full* daily
deviations (52.5 at 13.1, 134 a year); light auctions gave nothing back (TS26 -0.2). A ruler of seven should find
more of them, smaller and cheaper.

Rule: names in the top fifth of explained share (SPY, sector fund, the five best correlated of the 20 closest text peers of our own
10-K lists; 30-minute returns, 60 sessions, renewed every 21), ranks 1-1200, price over $5; opening auction printed within
3 minutes of the bell, for the sector fund and at least four neighbours as well (a missing one is left out); no news since
the close, not ex-dividend. Unexplained gap = overnight return less the slopes x the yardsticks' overnight returns. It is at least
2.5 own overnight deviations (``sig_on`` x root of 1 less explained share) and, at 09:35, at least half of it and at
least 50 bp still stand. Main: opening auction at least 1.5 times normal. Against the gap from 09:36, out at 10:30.

Repairs taken over: heavy auctions are the main rule and light ones the control (truth), "half and 50 bp" instead of
"three quarters" (practice: three quarters keeps those that are not coming back). Control: light auctions; the same gaps
with news of their own; the middle and lower fifths of explained share. Forecast 11 / 8, about 250 a year. Kill: under 7
gross, or heavy not above light, or well explained not above the others.

**After 2012-2017 had been seen** (5 variants priced): failed. 9.7 at a cost of 12.5 (t 3.3); heavy auctions beat light ones as
foretold (3.2, difference 6.5, t 1.3), but the well-explained fifth is no better than the other four (11.9), so the
idea's own reason is refuted, and no version pays for its spread at 09:36 except the one held to the close (12.2 at 9.6, nothing
since 2015). No bar is set.
"""

import numpy as np

from . import Spec, Variant, at, partial, sector
from . import _twins6 as T


def gaps(D, z=2.5, heavy=True, news=False, well=True, src="tenk"):
    on = np.where(D.at_open["open_t"] <= 3, D.opening("r_on", 5), np.nan)
    now = D.ret(None, 5)
    with np.errstate(invalid="ignore", divide="ignore"):
        vol = D.opening("open_vol", 5) / D.pre["open_vol20"]
        far = np.abs(on) < 0.5
    d_, j_, s_ = [], [], []
    for d0 in range(0, D.D, 21):
        share, use, slope = T.explained(D, d0, src)
        ok = np.isfinite(share)
        if ok.sum() < 100:
            continue
        cut = np.nanquantile(share, 0.8)
        c = np.flatnonzero(share >= cut if well else ok & (share < cut))
        ds = np.arange(d0, min(d0 + 21, D.D))
        g, f = on[ds][:, use[c]], now[ds][:, use[c]]  # sessions x names x yardsticks
        have = np.isfinite(g) & np.isfinite(f)
        b = np.where(have, slope[c], 0)
        e = on[ds][:, c] - np.where(have, b * np.nan_to_num(g), 0).sum(axis=2)
        left = now[ds][:, c] - np.where(have, b * np.nan_to_num(f), 0).sum(axis=2)
        u = D.pre["sig_on"][ds][:, c] * np.sqrt(np.clip(1 - share[c], 0.05, 1))
        with np.errstate(invalid="ignore"):
            k = (
                (np.abs(e) >= z * u)
                & far[ds][:, c]
                & (left * np.sign(e) >= np.maximum(np.abs(e) / 2, 0.005))
            )
            k &= have[:, :, 1] & (have[:, :, 2:].sum(axis=2) >= 4) & D.top(1200)[ds][:, c]
            k &= (D.pre["pc"][ds][:, c] >= 5) & (D.pre["dps"][ds][:, c] == 0)
            k &= (vol[ds][:, c] >= 1.5) if heavy else (vol[ds][:, c] < 1.5)
        i, n = np.nonzero(k)
        d_.append(ds[i]), j_.append(c[n]), s_.append(-np.sign(e[i, n]))
    if not d_:
        return T.X.none(D)
    d, j, s = (np.concatenate(q) for q in (d_, j_, s_))
    k = T.X.quiet(D, d, j, 5) != news
    return D.frame(d[k], j[k], 5, s[k]).sort("session", "security_id")


def P(**kw):
    return sector(partial(gaps, **kw))


OUT = at(60, delay=1)
VARIANTS = [
    Variant("LD-02", "main: well explained, heavy auction, 10:30", P(), OUT),
    Variant("LD-02", "control: light auction, 10:30", P(heavy=False), OUT),
    Variant("LD-02", "control: news of its own, 10:30", P(news=True), OUT),
    Variant(
        "LD-02", "control: the other four fifths of explained share, 10:30", P(well=False), OUT
    ),
    Variant("LD-02", "main, to the close", P(), Spec(delay=1)),
]
DIFFS = [
    ("LD-02 main: well explained, heavy auction, 10:30", "LD-02 control: light auction, 10:30"),
    ("LD-02 main: well explained, heavy auction, 10:30", "LD-02 control: the other four fifths of explained share, 10:30"),
]  # fmt: skip
