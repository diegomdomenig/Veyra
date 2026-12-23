"""F441: a block of a bond fund printed through the quote is followed for an hour (ET-01).

*Story:* a client wants to be rid of a bond fund by telephone, now. The dealer prints below the bid and must sweep the bid as he does, so his
report carries the sweep condition. The bonds inside trade by telephone too, so his unwinding falls into the next hour.

*Event:* a five-minute bucket from 09:45 to 15:00 with off-exchange blocks over 5% of the fund's 20-day volume, over 80% of the block
volume on one side by the tick rule, contingent trades under 20% of it, sweep volume at least 80% of it (``swept``: in truth the flag sits on the
block print itself). *Sign, repaired:* not by the tick rule but by the print's price: the VWAP of the bucket's heaviest minute against the
VWAP of the last minute that traded before it (``through``); a print at the old price has no side and is left out.
*Rule:* HYG (against SPY) and LQD (against TLT, both at the 60-session slope of 5-minute moves), with the side, one minute after the bucket, out after
60 minutes. First event per fund and side in 60 minutes; no doubling, no restart (both critics).
*Controls:* (1) the main one: buckets of the same funds without a block (off-exchange blocks under 1% of the day), volume over twice
the bucket's normal, and the heaviest minute's price as far from the minute before (over ``STEP``): what a price step on volume does without
a dealer; (2) blocks without the flag, same sign rule; (3) swept blocks in equity funds with SPY, IWM or sector baskets behind them,
*with* the block: the story says they come back (negative). *Variants:* steps over ``STEP`` only (the dose); out after 120 minutes.
*Forecast:* 1.0-1.5 at 1.4-1.9. *Dead* if under 1.5 above control (1), or if the equity funds go on as well (then it is information).

**First pass 2012-2017** (6 variants). As written it **stays below cost**: 1.2 / t 5.0 / 1.9 on 558 days. But a step over 3 bp makes 1.9 against -0.1 without a
block (2.1 apart, t 4.2), blocks without the flag 0.1, and all of it is HYG (2.4; LQD 0.3).
**The one repair**, from the story: the dealer in LQD sells Treasuries in seconds and is done, the dealer in high-yield bonds has nothing to
hedge with but the bonds themselves. So HYG alone, step over 3 bp, and no hedge for us (SPY takes 0.3 of cost and none of the noise). That LQD is out was
*seen* in these years, so their t of 4.9 flatters. *Its controls:* HYG with such a step and no block; the same trade entered five minutes later, because
the VWAP right after a block may hold late prints at the old price, which would be a gain nobody can have.

**Result of the repair** (9 variants priced in all): 3.6 / t 4.9 / 1.7 on 210 days, 2.8 without the six best, every year from 2.0 to 6.6; five minutes later 3.1; no
block 0.3 (3.2 apart, t 3.6).

**Bar for 2018-2021, set after 2012-2017 had been seen**, for the repair: at least 2.0 gross at t 2 and above its cost; at least 1.5 above HYG without a block;
entered five minutes later at least half as much. The pooled main (HYG and LQD) has failed and isn't judged.
"""

import numpy as np

from . import (
    Variant,
    _flow_more,  # noqa: F401 - blocks and sweeps in ``D.flow``
    hold,
    partial,
    ratio,
)
from . import _cross as X

BONDS = (("HYG", "SPY"), ("LQD", "TLT"))
EQUITY = tuple((q, "SPY") for q in ("IWM", "QQQ", "DIA", "XLE", "XLF", "XLV", "XLI", "XLP", "XLU", "XLY", "XLK", "IYR", "KRE", "SMH"))  # fmt: skip
STEP = 3e-4  # the median step of the swept bond blocks (counted before any return was looked at)


def step(D, c):
    """(D, 78) the heaviest minute's price in each bucket over that of the last minute traded before it, less 1."""
    p = np.asarray(D.m.px[:, c], np.float64)
    v = np.where(np.isfinite(p), np.asarray(D.m.volume[:, c], np.float64), 0.0)
    i = np.maximum.accumulate(np.where(v > 0, np.arange(390), -1), axis=1)
    before = np.concatenate([np.full((D.D, 1), -1), i[:, :-1]], axis=1)
    k = v.reshape(D.D, 78, 5).argmax(axis=2) + 5 * np.arange(78)
    a = np.take_along_axis(before, k, axis=1)
    old = np.where(a >= 0, np.take_along_axis(p, np.maximum(a, 0), axis=1), np.nan)
    return ratio(np.take_along_axis(p, k, axis=1), old) - 1


def events(D, name, kind="swept"):
    """(D, 78) buckets with a block event (``swept``, ``plain``), or with a move on volume and no block (``none``)."""
    c = D.etf[name]
    f = {k: np.asarray(D.flow[k][:, :, c], np.float64) for k in ("blk_t", "blk_b", "blk_s", "iso_b", "iso_s", "qct")}  # fmt: skip
    pre = ratio(D.pre["adv"][:, c], D.pre["pc"][:, c])  # shares of a normal day
    t = f["blk_t"]
    with np.errstate(invalid="ignore"):
        if kind == "none":
            dv = np.asarray(D.b.volume[:, :, c], np.float64) * np.asarray(
                D.b.vwap[:, :, c], np.float64
            )
            return (t < 0.01 * pre[:, None]) & (dv > 2 * np.asarray(D.dv20[:, :, c]))
        on = (t > 0.05 * pre[:, None]) & (
            np.abs(f["blk_b"] - f["blk_s"]) > 0.8 * (f["blk_b"] + f["blk_s"])
        )
        on &= f["qct"] < 0.2 * t
        swept = f["iso_b"] + f["iso_s"] >= 0.8 * t
        return on & (swept if kind == "swept" else ~swept)


def through(D, funds=BONDS, kind="swept", least=1e-6, side=1):
    """The first event per fund and side in 60 minutes, 09:45-15:00, with the step's sign."""
    out = []
    for q, h in funds:
        if q not in D.etf:
            continue
        s, on = step(D, D.etf[q]), events(D, q, kind)
        b = X.fit(D, q, (h,), h=1).b[:, 0]
        for sg in (1, -1):
            with np.errstate(invalid="ignore"):
                e = X.spaced(on & (sg * s > least) & np.isfinite(b)[:, None], 60, lo=20, hi=330)
            d, k = np.nonzero(e)
            out.append(X.etf(D, q, d, 5 * (k + 1), np.full(d.size, sg * side), hedge=X.tag(d.size, h), beta=b[d],
                             step=np.abs(s[d, k]) * 1e4))  # fmt: skip
    return X.join(D, out)


def alone(D, kind="swept", least=STEP):
    """The repair: HYG without a hedge."""
    x = through(D, funds=BONDS[:1], kind=kind, least=least)
    return x.drop("hedge", "beta") if "hedge" in x.columns else x


H60 = hold(60, delay=1, width=2)
FREE = hold(60, delay=1, width=2, hedge=None)
VARIANTS = [
    Variant("ET-01", "main: HYG LQD, swept blocks, 60 minutes", through, H60, minutes=True),
    Variant("ET-01", "step over 3 bp", partial(through, least=STEP), H60, minutes=True),
    Variant("ET-01", "120 minutes", through, hold(120, delay=1, width=2), minutes=True),
    Variant("ET-01", "repair: HYG alone, step over 3 bp, no hedge", alone, FREE, minutes=True),
    Variant("ET-01", "repair, entered 5 minutes later", alone, hold(60, delay=6, width=2, hedge=None), minutes=True),
    Variant("ET-01", "control: HYG, a step on volume, no block, no hedge", partial(alone, kind="none"), FREE, minutes=True),
    Variant("ET-01", "control: a step over 3 bp on volume, no block", partial(through, kind="none", least=STEP), H60, minutes=True),
    Variant("ET-01", "control: blocks without the flag", partial(through, kind="plain"), H60, minutes=True),
    Variant("ET-01", "control: swept blocks in equity funds", partial(through, funds=EQUITY), H60, minutes=True),
]  # fmt: skip
DIFFS = [
    (
        "ET-01 repair: HYG alone, step over 3 bp, no hedge",
        "ET-01 control: HYG, a step on volume, no block, no hedge",
    ),
    ("ET-01 step over 3 bp", "ET-01 control: a step over 3 bp on volume, no block"),
    ("ET-01 main: HYG LQD, swept blocks, 60 minutes", "ET-01 control: blocks without the flag"),
    (
        "ET-01 main: HYG LQD, swept blocks, 60 minutes",
        "ET-01 control: swept blocks in equity funds",
    ),
]
