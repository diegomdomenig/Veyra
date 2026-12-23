"""F417 (LD-01): rest far from fair value only in stocks that their neighbours explain.

**Story.** An impatient order pushes one stock away from everything that normally moves with it. Where the fund and five neighbours explain most of a
stock's movement, little is left for private news, so a departure is probably just a push. The impatient trader pays.

**Rule.** Every 21 sessions, from the 60 sessions before: 30-minute returns (10:00-15:30) of each name on SPY, its sector fund and its *five neighbours* (of
its 20 closest text peers the five with the highest correlation of those returns, no second class of the same company, at least three), least squares with
a ridge of 1% of the mean variance. *Explained share* = 1 - residual / total variance. Names of ranks 1-1200, top fifth of the share. Fair value =
own average price of the last 60 minutes x (1 + explained return since that average: each regressor's last price over its own average of the same minutes).
Each minute from 11:00 to 15:00: a buy 3 residual deviations below, a sell above (60 minutes, scaled to the hour's usual volatility), sent only when the
last price is within one deviation of it. No story or 8-K since the previous close; none for 30 minutes after a 5-minute jump of SPY. One fill per name and
session, at most 40 open. Out: resting at the fair value of the fill, else the closing auction.

**Editing.** Taken from the critics: start at 11:00 (the 60-minute average contained the opening), orders only near the price (buying power), target fixed at the fill,
no floor of 45 bp in the main rule (it picks the volatile end of the calm fifth), a depth report by rank. The brake per sector is left out: the 40 positions do its work.

**Controls.** (1) The bottom fifth of the explained share, same rule. (2) The same names with the fund alone as anchor: what do neighbours add?
**Forecast**, before pricing: 6 gross at 2.4, 2,500 a year. **Dead** if the share of the depth that comes back isn't 1.5 times that of the
bottom fifth, or net under 2, or no better than control (2).

**Result 2012-2017** (six variants, no repair): **dead, with the wrong sign.** Main -3.1 at 3.8 (t -1.9, 4,111 fills); bottom fifth 5.3 (t 1.5), main less bottom -8.4 (t -2.2); the fund alone
-2.0. A departure of a well-explained stock goes on. Part of it may be the rule "only when the price is near", which selects slow walks (F414, PX-15b), but it holds
for both fifths. No bar: not for 2018-2021.
"""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _rest6 as W
from .f63_stat_pairs import same_company

L = Spec(entry="limit")
STEP, WIN = 21, 60
GRID = np.arange(5, 72, 6)  # buckets that end at 10:00 ... 15:30


def halves(D):
    """(WIN + D, 11, N) 30-minute returns 10:00-15:30, the previous year's last sessions in front; cut at 5%."""
    key = "_rest6_halves"
    if key not in D.__dict__:
        c = D.back("close", WIN)
        p = np.array(c[:, GRID], np.float32)
        for b in (1, 2):  # no trade in that bucket: the one before
            q = c[:, GRID - b]
            p = np.where(np.isfinite(p), p, q)
        with np.errstate(invalid="ignore", divide="ignore"):
            D.__dict__[key] = np.clip(p[:, 1:] / p[:, :-1] - 1, -0.05, 0.05)
    return D.__dict__[key]


def explained(D, d0, top=1200):
    """As of session ``d0``: names, their regressors (n, 7; -1: none), slopes, explained share, residual deviation of 30 minutes."""
    R = halves(D)[d0 : d0 + WIN].reshape(-1, D.N).astype(np.float64)
    c = np.flatnonzero(D.top(top)[d0] & (D.sector[d0] >= 0) & (np.isfinite(R).mean(axis=0) > 0.8))
    if c.size < 50:
        return None
    X0 = np.nan_to_num(R - np.nanmean(np.where(np.isfinite(R), R, np.nan), axis=0))
    sd = np.sqrt((X0**2).mean(axis=0))
    i, o, _ = D.linked(np.full(c.size, d0), c, "tnic3", 20)
    k = (sd[o] > 0) & (np.isfinite(R[:, o]).mean(axis=0) > 0.8)
    same = same_company()
    k &= np.array([(D.ids[c[a]], D.ids[b]) not in same and (D.ids[b], D.ids[c[a]]) not in same for a, b in zip(i, o, strict=True)], bool)  # fmt: skip # noqa: E501
    i, o = i[k], o[k]
    q = (X0[:, c[i]] * X0[:, o]).mean(axis=0) / (sd[c[i]] * sd[o])
    reg = np.full((c.size, 7), -1)
    reg[:, 0], reg[:, 1] = D.etf["SPY"], D.sector[d0, c]
    B, share, rs = np.zeros((c.size, 7)), np.full(c.size, np.nan), np.full(c.size, np.nan)
    for a in range(c.size):
        m = np.flatnonzero(i == a)
        if m.size < 3:
            continue
        near = o[m[np.argsort(-q[m])[:5]]]
        reg[a, 2 : 2 + near.size] = near
        x = X0[:, reg[a, : 2 + near.size]]
        if reg[a, 1] == reg[a, 0]:
            continue
        xx = x.T @ x
        b = np.linalg.solve(xx + np.eye(len(xx)) * 0.01 * np.trace(xx) / len(xx), x.T @ X0[:, c[a]])
        e = X0[:, c[a]] - x @ b
        B[a, : b.size] = b
        share[a], rs[a] = 1 - (e**2).mean() / (X0[:, c[a]] ** 2).mean(), e.std()
    k = np.isfinite(share)
    return c[k], reg[k], B[k], share[k], rs[k]


def bands(D, part="top", k=3.0, anchor="neighbours", floor=0.0, near=1.0, fill="strict", most=40):
    out, book = [], None
    ts = np.arange(90, 331)
    for d in range(D.D):
        if d % STEP == 0:
            book = explained(D, d)
        if book is None or D.early[d]:
            continue
        c, reg, B, share, rs = book
        lo, hi = np.nanquantile(share, (0.2, 0.8))
        use = (share >= hi if part == "top" else share <= lo) & D.pre["member"][d, c]
        c, reg, B, sh, rs = c[use], reg[use], B[use], share[use], rs[use]
        every = np.unique(
            np.r_[c, reg[reg >= 0], D.etf["SPY"], D.sector[d, c][D.sector[d, c] >= 0]]
        )
        at = np.full(D.N + 1, -1)
        at[every] = np.arange(every.size)
        full = W.tape(D, d, every)
        avg = W.back(full.px, full.volume, 60)[:, ts]
        go = ratio(full.last[:, ts], avg) - 1
        own = at[c]
        if anchor == "fund":
            move = (
                np.nan_to_num(D.pre["beta_sec"][d, c], nan=1.0)[:, None]
                * go[at[np.maximum(D.sector[d, c], 0)]]
            )
        else:
            move = sum(
                B[:, [n]] * np.where(reg[:, [n]] >= 0, go[at[reg[:, n]]], 0.0) for n in range(7)
            )
        fair = avg[own] * (1 + move)
        cv = W.var(D, d, c)
        day = (cv[:, 360] - cv[:, 30]) / 11
        unit = rs[:, None] * np.sqrt(ratio(cv[:, ts] - cv[:, ts - 60], day[:, None]))
        w = np.maximum(k * unit, floor)
        tp = W.SimpleNamespace(
            **{
                f: getattr(full, f)[own]
                for f in ("px", "low", "high", "volume", "last", "rlow", "rhigh")
            }
        )
        spy = at[D.etf["SPY"]]
        cs = W.var(D, d, np.array([D.etf["SPY"]]), resid=False)
        on = (
            ~W.news(D, d, ts, None)[c]
            & ~W.jumps(full.last[spy], cs[0])[ts]
            & (D.sector[d, c] >= 0)[:, None]
        )
        last = tp.last[:, ts]
        lim = fair * (1 - w), fair * (1 + w)
        with np.errstate(invalid="ignore"):
            sel = last / fair - 1 <= -w + near * unit, last / fair - 1 >= w - near * unit
        out.append(W.rest(D, d, tp, c, ts, *lim, fair, fair, on, sel=sel, fill=fill, most=most, one="name",
                          depth=w * 1e4, share=sh))  # fmt: skip
    return W.X.join(D, out)


VARIANTS = [
    Variant("LD-01", "main: top fifth, 3 deviations from the neighbours' price", bands, L, minutes=True),
    Variant("LD-01", "control: bottom fifth", partial(bands, part="bottom"), L, minutes=True),
    Variant("LD-01", "control: top fifth, the fund alone as anchor", partial(bands, anchor="fund"), L, minutes=True),
    Variant("LD-01", "2.5 deviations", partial(bands, k=2.5), L, minutes=True),
    Variant("LD-01", "at least 45 bp", partial(bands, floor=0.0045), L, minutes=True),
    Variant("LD-01", "minute average through the limit", partial(bands, fill="vwap"), L, minutes=True),
]  # fmt: skip
DIFFS = [
    ("LD-01 main: top fifth, 3 deviations from the neighbours' price", "LD-01 control: bottom fifth"),
    ("LD-01 main: top fifth, 3 deviations from the neighbours' price", "LD-01 control: top fifth, the fund alone as anchor"),
]  # fmt: skip
