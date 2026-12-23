"""F461 (round 6; ST-03, ST-04, ST-01, BL-01): is it the law, the bid or the owner that moves the price?

Rules, controls and kill lines written before any price was looked at. ST-03 and ST-04 take M-01 (F305) apart, whose 2012-2017
numbers were known: these years can explain it, they can't confirm it.

**ST-03, how many gates open.** Story: shorts who were locked out come back in the first free opening auction; their money is
finite, so each freed name gets more of it on a morning with three names than on one with eighty. Rule: M-01 as it is (low of the
day before yesterday 10-60% down, no new touch yesterday, short share at or over norm), sold in the opening auction, out in the closing one,
own industry fund; the engine cuts orders to 5% of the auction. Control: lows of -8 to -10% that never locked, same mornings. Four
cells by the names of ranks 1-2000 freed that morning, whatever their short share: 1-3, 4-8, 9-15, over 15. Both causes predict weaker
crowded mornings, so only *locked less never locked* speaks: the law needs it 15 larger on mornings with one to eight names than
on mornings with nine or more. Forecast: 35 against 10. Killed as a proof under 15.

**ST-04, the lock without a reason.** Story: a stock touches -10% and comes back the same day. No short may hit its bid until the
evening of the next session, though nothing is wrong with it. Rule: lows of -7 to -13% on T, not locked before, opened above -10%, closed
less than 5% down. One-point bins; the step at -10% is read from a line on each side of it with the rebound (close over low,
in daily deviations) as a third regressor, errors by session. Signs fixed now: on T+1 (open to close, later touches in) locked names do *better*
than the line says; on T+2 (names without a touch on T+1) they do *worse*. Forecast 0. Killed if the step on T+2 isn't 15 or more in favour
of the short, or if both days have the same sign.

**ST-01, the morning after the bid.** Story: a holder of a target reads of the bid in the evening and sells at the open at any price;
the merger funds aren't in the auction of the second day. Rule: UD-03 (F426) exactly, on the first three sessions after a quiet deal
morning (``_filings6``'s tape rule): limit-on-open buy 12 bp under the mean of the last close and yesterday's last-half-hour average, out in
the closing auction, no hedge. An article is no veto; a last pre-market price over 1% under the close is one, and an 8-K on the end of an
agreement (item 1.02). Controls: the same order at age 11 and more; offers 12 bp over the same price on sessions 1-3. Forecast
15 at 2.4. Killed if not 7 above age 11, or with a median under 5.

**BL-01, one gap, two kinds of owner.** Story: two names of one three-digit industry open 1.5% or more away the same way, within 1.5
points, without an item; only the owner differs. The household name (top third of retail's share of volume) sinks to the close against the institutions'
name (bottom third). It is a *measurement* on opening prints (``_states6b.measure``), not tradable: the pair's return less its mean over
the ten nearest mornings without a gap or an item, one vote per industry and morning. Forecast 8; dead under 8, or if only one of
gaps up and down pays. The 09:25 rule stands beside it, without a kill line of its own.

Seen in 2012-2017 (five variants and one measurement; no repair, no rule changed): nothing goes on, so there is no bar.

- ST-03: dead as a proof. Locked less never locked is 27.5 on mornings with one to eight names and 33.4 (t 3.4) with nine or more:
  -5.9 (t -0.3) where the law wanted +15; against over 15 names +3.1. By year from -60 to +61: the error is about 20, so 15 could
  only have shown by luck. M-01 itself stands (42.9, t 5.2, at 5.2; 31.7 over the control, t 3.8). One to three names earn -7.9 (264 trades), 4-8
  46.9, 9-15 72.2, over 15 35.2: the count is no filter for M-01 either.
- ST-04: dead. The step at -10% is -7.2 (error 21) for the short on T+2 and -36.4 (error 27) for the locked names on T+1, where the law
  wanted at least 15 and a plus. With equal weights 12.1 and -26.2. No sign of a law without a fall; an effect of 30 isn't ruled out.
- ST-01: counted, not priced: 568 orders, 136 fills (63, 36 and 37 on sessions 1, 2 and 3), under the limit of 150; 61 of
  them already stood under the limit price before 09:25. Age 11 and later has 784 fills.
- BL-01: dead. 2,943 votes: 3.5 (t 0.8), gaps up 2.2, down 4.6, without oil 6.7 (t 1.3), both gaps over 2% 11.4 (t 1.4);
  -1.2 without the six best days. The 09:25 rule makes -0.1 a pair at 4.7 (795 votes)."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _events as E
from . import _filings6 as F  # age6: sessions since a quiet deal morning
from . import _jumps6 as J
from . import _levels as L
from . import _more as M
from . import _moves5 as W
from . import _open6 as O
from . import _states6b as P
from .f305_locked_and_household import back2, gate
from .f407_jumps_sold import own_fund

# ``_filings6`` adds two columns of its own to ``Data.ev``; the other adders want the plain ones, so it goes last
M.RD.MORE.remove(F._add)
M.RD.MORE.append(F._add)

# --------------------------------------------------------------------------- ST-03


def freed(D):
    """(D,) names of ranks 1-2000 whose lock ended last night: known since the last close."""
    low = back2(D, W.lows(D, 2))
    with np.errstate(invalid="ignore"):
        return (D.top(2000) & (low <= -0.10) & ~(D.pre["ssr_prev"] > 0)).sum(axis=1)


def _put(D, x, name, v):
    """The frame ``x`` with a column from a (D,) array."""
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    return x.with_columns(E.pl.Series(name, v[d]))


def gates(D, never=False, lo=0, hi=10**6):
    """M-01's names, or lows of -8 to -10% that never locked, on mornings with ``lo`` to ``hi`` freed names."""
    x = gate(D, lo=-0.10, hi=-0.08, never=True) if never else gate(D)
    n = freed(D)
    x = _put(D, x, "k_n", n)
    return x.filter(E.pl.col("k_n").is_between(lo, hi))


# --------------------------------------------------------------------------- ST-04


def line(D, day=2, lo=-0.13, hi=-0.07):
    """Names that touched ``lo`` to ``hi`` on T and came back, on T+``day``: bought on T+1, sold on T+2."""
    w = day
    low, cl, op, ref = (L.hist(D, k, w)[: D.D] for k in ("low", "close", "open", "ref"))
    was, sg = L.hist(D, "ssr_prev", w)[: D.D], L.hist(D, "sigma", w)[: D.D]
    down = W.lows(D, w)[: D.D]
    with np.errstate(invalid="ignore"):
        ok = D.top(2000) & (D.pre["pc"] > 5) & (down > lo) & (down <= hi) & ~(was > 0)
        ok &= (ratio(op, ref) > 0.90) & (ratio(cl, ref) > 0.95)
        if day == 2:
            ok &= (W.lows(D, 2)[1:-1] > -0.10) & ~(D.pre["ssr_prev"] > 0)
    d, j = np.nonzero(ok)
    up = ratio(ratio(cl, low) - 1, sg)
    return D.frame(
        d, j, -5, np.full(d.size, 1 if day == 1 else -1), k_low=down[d, j] * 100, k_up=up[d, j]
    )


# --------------------------------------------------------------------------- ST-01


def after_bid(D, lo=1, hi=3, side=1, bps=12.0):
    """UD-03's order on sessions ``lo`` to ``hi`` after a quiet deal morning; ``side`` -1: an offer as far above."""
    pc, close, age = D.pre["pc"], D.after["close"], D.pre["age6"]
    v, p = (np.asarray(x[:, 72:78], np.float64) for x in (D.b.volume, D.b.vwap))
    half = ratio(np.nansum(v * p, axis=1), np.nansum(np.where(np.isfinite(p), v, 0), axis=1))
    lean = np.full(pc.shape, np.nan)
    lean[1:] = ratio(half, close)[:-1]
    lim = pc * (1 + lean) / 2 * (1 - side * bps / 1e4)
    pre = O.last_ext(D, 0, 65)
    over = E.mask(
        D,
        M.ev(
            D, "8-K", q=E.pl.col("tag").str.contains("1.02", literal=True) & (E.pl.col("t") <= -5)
        ),
    )
    with np.errstate(invalid="ignore"):
        ok = D.top(2000) & (pc > 5) & (D.pre["adv"] > 1e6) & (age >= lo) & (age <= hi)
        ok &= np.isfinite(lim) & ~(pre < 0.99 * pc) & ~over
        under = (pre < lim).astype(int)
    d, j = np.nonzero(ok)
    return D.frame(
        d, j, -5, np.full(d.size, side), limit=lim[d, j], k_age=age[d, j], k_under=under[d, j]
    )


# --------------------------------------------------------------------------- BL-01


def pairs(D):
    """At 09:25: the household name sold, the institutions' name bought; one vote per industry and morning."""
    d, h, i, sic, up = P.matched(D, J.gap(D))
    if not d.size:
        return D.frame([], [], 0, [])
    vote = d * 1000 + sic
    _, inv, n = np.unique(vote, return_inverse=True, return_counts=True)
    w, two = 1 / n[inv], lambda x: np.concatenate([x, x])
    return D.frame(two(d), np.concatenate([h, i]), -5, np.repeat([-1, 1], d.size), weight=two(w), k_up=two(up),
                   k_vote=two(vote), k_oil=two(np.isin(sic, (131, 138))).astype(int))  # fmt: skip


def _own(D, fn):
    return own_fund(D, fn(D))


def V(thesis, name, fn, spec, own=True, **kw):
    fn = partial(fn, **kw)
    return Variant(thesis, name, partial(_own, fn=fn) if own else fn, spec)


MOO, LOO, PAIR = Spec(entry="moo"), Spec(entry="loo", hedge=None), Spec(entry="moo", hedge=None)
PRICED = [
    V("ST-03", "main: locked, sold on the first free morning", gates, MOO),
    V("ST-03", "control: 8-10% down, never locked", gates, MOO, never=True),
    V("ST-04", "touched and came back, T+1, bought", line, MOO, day=1),
    V("ST-04", "touched and came back, T+2, sold", line, MOO, day=2),
    V(
        "BL-01",
        "the 09:25 rule: household name sold, institutions' name bought",
        pairs,
        PAIR,
        own=False,
    ),
]
# counted, never priced: 136 fills in six years, under the limit of 150
COUNTED = [
    V("ST-01", "main: sessions 1-3 after a quiet deal morning", after_bid, LOO, own=False),
    V("ST-01", "control: session 11 and later", after_bid, LOO, own=False, lo=11, hi=999),
    V("ST-01", "control: offers over the price, sessions 1-3", after_bid, LOO, own=False, side=-1),
]
VARIANTS = []  # nothing is alive
DIFFS = []
