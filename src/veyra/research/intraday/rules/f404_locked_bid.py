"""F404 (round 6; PX-06): bids that rest in a stock from the minute it is locked.

Story: once a stock has touched -10%, nobody may sell short at the bid. Every sale into our bid is by an
owner: the law screens our counterparty, and we don't pay the spread that makes TS60 dear (18).

Rule: TS60's touch (ranks 1-2000, opened above -10%, not locked since yesterday, no news up to the order). From
two minutes after it to 15:15, every minute, a buy order good for the next minute at fair value x (1 - 1.5
units): fair value = the average price of the last 30 minutes, moved by beta x the sector ETF's last price
over its own average of the same minutes; unit = the residual volatility normal for these 30 minutes, times today's
residual volatility over its norm (at least 1). Whole cents, rounded down; none when the last price is at or
under it already. The first fill of the session, closing auction, sector ETF at beta from the next minute.

Control: the thesis's proof looks ahead (names chosen because they later touched -10%, or didn't). Instead the same
bids sorted by the session's low **when the order is posted**: from -10 to -11.5% (locked) against -8.5 to -10%
(not yet). The ban predicts a step there, a mere bounce none.

Forecast, fixed before pricing: 25 at 4, 215 fills a year (31% of the touches). The story is dead if locked less
not locked is under 10 over 60 minutes; the trade if it earns under 15, or less per *wanted* dollar than
buying all touches at the market net of costs (the 69% without a fill are the ones that went up without us).

Repair (one round, after a first pricing of 2012-2017): there was no step at -10%, the bids filled before the lock did
better than those after it. What is left of the story is the saved spread. So the same bids from the first
touch of -8.5% on, lock or no lock, to the close, against buying every such touch at the market.

**Result on 2012-2017.** The story failed: locked less not locked -15.4 over 60 minutes. The locked bid earns 36.1 at
6.1 (13.6 without its six best days, 1,181 fills, 32%). Repair: 47.2 at 5.9 (t 3.7; 29.7 without six days), 2,689 fills,
39% of the touches; all touches at the market 37.9 at 18.3. The bids pay for it by being filled in the wrong names: bought at the market, the
filled ones earn -23, the unfilled 82. Net a year at $25,000: bids $28,800 on $7.0m traded, market $38,200 on
$19.5m (some $30,000 with 4 bp more for the spreads of fallers). So by the line above (per wanted dollar) the
bid does **not** beat the market order; per dollar used it earns twice as much.

**Bar for 2018-2021, set after 2012-2017 had been seen:** the repair at least 25 gross and 12 without its six best
days, and net per dollar traded over the market control's."""

import numpy as np

from . import Spec, Variant, hold, partial
from . import _events as E
from ._falls6 import P, _touch, own, pl

KINDS = ("8-K", "release", "rating", "offering", "13D")


def _cum(x):
    return np.concatenate([np.zeros((len(x), 1)), np.cumsum(x, axis=1)], axis=1)


def _average(p, v):
    """(n, 390) average price of the 30 minutes before each minute, and the last price before it."""
    v = np.where(np.isfinite(p), v, 0.0)
    a, b = _cum(np.nan_to_num(p) * v), _cum(v)
    i = np.arange(390)
    lo = np.maximum(i - 30, 0)
    seen = np.maximum.accumulate(np.where(np.isfinite(p) & (v > 0), i, -1), axis=1)
    before = np.concatenate([np.full((len(p), 1), -1), seen[:, :-1]], axis=1)
    last = np.where(before >= 0, np.take_along_axis(p, np.maximum(before, 0), axis=1), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (a[:, i] - a[:, lo]) / (b[:, i] - b[:, lo]), last


def _heat(D, d, j, s, beta):
    """(n, 390) today's residual volatility from 09:45 to the last full bucket over its norm, at least 1."""

    def step(c):
        p = D.px[d, :, c].astype(np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.concatenate([np.full((d.size, 1), np.nan), p[:, 1:] / p[:, :-1] - 1], axis=1)

    r = step(j) - beta[:, None] * np.nan_to_num(step(s))
    r2 = np.where(np.isfinite(r), r * r, 0.0)
    norm = np.repeat(np.nan_to_num(np.asarray(D.rvr[d, :, j], np.float64)), 6, axis=1)
    r2[:, :3] = norm[:, :3] = 0
    k = np.arange(390) // 5
    with np.errstate(invalid="ignore", divide="ignore"):
        q = np.sqrt(_cum(r2)[:, k] / _cum(norm)[:, k])
    return np.where(np.isfinite(q), np.maximum(q, 1.0), 1.0)


def bids(D, k=1.5, first=0.90, low=(0.0, 0.90), strict=True, last=345):
    """The first filled bid of a session (in the look-ahead test: all up to it), posted while the session's low
    lies in ``low`` (shares of the previous close), from two minutes after the touch of ``first``."""
    d, j, k0, _ = _touch(D, first, 0.90, 5, 389, 0, 0.0, None)
    q = ~D.pre["ssr_prev"][d, j].astype(bool) & (D.sector[d, j] >= 0)
    d, j, k0 = d[q], j[q], k0[q]
    s, ref = D.sector[d, j], D.pre["ref"][d, j][:, None]
    beta = np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0)
    lows = np.asarray(D.m.low[d, j], np.float64)
    fair, price = _average(
        np.asarray(D.m.px[d, j], np.float64), np.asarray(D.m.volume[d, j], np.float64)
    )
    base, fund = _average(
        np.asarray(D.m.px[d, s], np.float64), np.asarray(D.m.volume[d, s], np.float64)
    )
    t = np.arange(390)
    # variance of a normal half hour ending at t, from the half hours it overlaps
    c = _cum(np.repeat(np.nan_to_num(np.asarray(D.rvr[d, :, j], np.float64)), 30, axis=1) / 5)
    unit = np.sqrt(c[:, t] - c[:, np.maximum(t - 30, 0)]) * _heat(D, d, j, s, beta)
    so_far = np.fmin.accumulate(lows, axis=1)
    so_far = np.concatenate([np.full((d.size, 1), np.nan), so_far[:, :-1]], axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        limit = (
            np.floor(fair * (1 + beta[:, None] * (fund / base - 1)) * (1 - k * unit) * 100 + 1e-6)
            / 100
        )
        on = (t >= k0[:, None] + 3) & (t <= last) & (limit > 0) & (price > limit)
        on &= (so_far > low[0] * ref) & (so_far <= low[1] * ref) & (unit > 0)
        nxt = np.concatenate([lows[:, 1:], np.full((d.size, 1), np.nan)], axis=1)
        i, m = np.nonzero(on)
        kinds = ("story", "8-K") if strict else ("6hard",)
        news = D.news_count(d[i], j[i], None, m, kinds=kinds) > 0
        if not strict:
            news |= E.own_news(D, d[i], j[i], m, KINDS)
        on[i[news], m[news]] = False
        hit = on & (nxt < limit * (1 - 1e-6))
    done = np.where(hit.any(axis=1), hit.argmax(axis=1), 390)
    # the order of the next minute goes out before we know of the fill, and is then cancelled
    on &= t <= done[:, None] + 1
    if not D.testing:  # the others can't fill: the engine would only count them
        on = hit & (t == done[:, None])
    i, m = np.nonzero(on)
    return D.frame(d[i], j[i], m, np.ones(i.size), limit=limit[i, m], expire=(m + 1).astype(np.int32),
                   waited=m - k0[i], deep=so_far[i, m] / ref[i, 0] - 1)  # fmt: skip


def F(**kw):
    return partial(own, fn=partial(bids, **kw))


L, L60, M = Spec(entry="limit"), hold(60, entry="limit"), {"minutes": True}
LOCK, NOT = {"low": (0.885, 0.90)}, {"first": 0.915, "low": (0.90, 0.915)}
PRICED = [
    Variant("PX-06", "main: locked, no news, 1.5 units, to the close", F(), L, **M),
    Variant("PX-06", "locked, 60 minutes", F(), L60, **M),
    Variant("PX-06", "low of -10 to -11.5%, 60 minutes", F(**LOCK), L60, **M),
    Variant("PX-06", "control: low of -8.5 to -10%, 60 minutes", F(**NOT), L60, **M),
    Variant("PX-06", "2.5 units, to the close", F(k=2.5), L, **M),
    Variant("PX-06", "no reason in the news, to the close", F(strict=False), L, **M),
    Variant(
        "PX-06",
        "repair: from the touch of -8.5%, lock or not, to the close",
        F(first=0.915, low=(0.0, 0.915)),
        L,
        **M,
    ),
    Variant(
        "PX-06",
        "control: every touch of -8.5% at the market, to the close",
        P(
            q=~pl.col("held") & ~pl.col("any_news"),
            lvl=0.915,
            above=0.90,
            start=5,
            last=343,
            wait=2,
            price=0.0,
        ),
        Spec(),
        **M,
    ),
]
# only these go on to 2018-2021: the rest failed
JUDGED = ("PX-06 repair", "PX-06 control: every touch")
VARIANTS = [v for v in PRICED if f"{v.thesis} {v.name}".startswith(JUDGED)]
DIFFS = (
    ("PX-06 low of -10 to -11.5%, 60 minutes", "PX-06 control: low of -8.5 to -10%, 60 minutes"),
)
