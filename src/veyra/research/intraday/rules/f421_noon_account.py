"""F421 (LD-03): at noon, who still owes something for this morning's reports?

Story: a report must be translated into what it means for another company; a person does it and then works an order
through the day. How much is due differs by pair and can be read from the pair's past. Whoever trades the peer without having
read the neighbour's report pays. At 09:45 the known versions pay 8-11 bp at a cost of 11-12; at noon the spread is
less than half.

Rule: sources are the results since the last close whose move since that close, net of the sector fund, is at least 2 daily
deviations at 12:00. Peers: their ten closest by our own 10-K lists (TNIC is a variant), ranks 1-1200, no story, 8-K or
results of their own since the close. **Slope** of source i for peer j: over the last 1,250 sessions, days with source |z|
of 3 or more, at least 6: mean of (peer's residual x sign of the source) over the source's mean |residual|, shrunk to the
source's average slope over its peers with the weight of 6 events, never below zero. Both residuals are net of SPY and of the sector fund's
own residual (the truth critic: otherwise the slope is partly "same sector"). **Debt** = sum over sources of slope x move,
less the peer's own move. Trade where |debt| is at least 4 half-spreads (a fixed table by rank) and the peer is flat (own
move within a quarter of a daily deviation); the 20 largest by debt over half-spread. Marketable at 12:01, closing
auction, sector fund as hedge.

Controls: (1) the same candidates ranked by a debt with one slope for all pairs (the day's mean slope), as many a day as
the main rule trades; (2) peers that went the wrong way by over half a deviation. Variants: 10:30; pairs whose slope has a t of 2;
TNIC links. The gain by thirds of the debt is reported: if it doesn't rise, the slope measures nothing.

Forecast 7 / 4.7. Kill on 2012-2017: under the cost, or learned slope not above the fixed one.
History starts in 2011, so 2012 has few slopes.

**One repair, written after the six variants had been seen on 2012-2017.** The debt works only where the pair's past is sure
(t of 2 or more: 6.6, t 3.7, six years of six; all: 2.4). That version becomes the candidate, with the missing control
(peers none of whose slopes has a t of 2) and one longer exit, the third close: a report's translation is said to take
long, and the cost is paid once.

**Fixed for 2018-2021, after 2012-2017 had been seen** (9 variants priced). The main rule failed (2.4 at 7.3; one slope for all
0.8; peers gone the wrong way 3.4). True but under its cost: pairs with a t of 2, same close, 6.6 at 7.8 (t 3.7), against 1.2 for peers
without such a pair (difference 5.4, t 2.4). It must earn at least 5 bp gross and 3 more than that control. The three
sessions failed (2.5). Even if it holds it is a part of a score, not a trade.
"""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _twins6 as T

C = pl.col
RANKS, HALF = (
    (0, 50, 150, 350, 750, 1250, 1750),
    (1.0, 1.1, 1.5, 1.9, 2.9, 5.0, 8.0),
)  # bp, midday, 2017


def slopes(D, d, i, j, w=1250, least=6):
    """Learned response of names ``j`` to shocks of names ``i``: slope, its t and the number of shocks."""
    H = T.RD._history(D.year)
    s = np.searchsorted(H["dates"], D.dates[d])
    out = np.full((3, d.size), np.nan)
    for lo in range(0, d.size, 4000):
        q = slice(lo, lo + 4000)
        row = s[q][:, None] + np.arange(-w, 0)
        at = np.maximum(row, 0)

        def net(
            c, q=q, at=at
        ):  # daily residual less that of the name's present sector fund, cut at 20%
            f = D.sector[d[q], c]
            m = np.where(
                f[:, None] >= 0, np.nan_to_num(H["resid"][at, np.maximum(f, 0)[:, None]]), 0
            )
            return np.clip(H["resid"][at, c[:, None]] - m, -0.2, 0.2)

        z, e, o = H["z"][at, i[q][:, None]], net(i[q]), net(j[q])
        with np.errstate(invalid="ignore", divide="ignore"):
            ok = (row >= 0) & (np.abs(z) >= 3) & np.isfinite(o) & np.isfinite(e)
            n = ok.sum(axis=1)
            y = np.where(ok, np.sign(e) * o, 0).astype(np.float64)
            mu = y.sum(axis=1) / n
            sd = np.sqrt(np.maximum((y * y).sum(axis=1) / n - mu * mu, 0))
            base = np.where(ok, np.abs(e), 0).sum(axis=1) / n
            good = n >= least
            out[0, q] = np.where(good, mu / base, np.nan)
            out[1, q] = np.where(good, mu / (sd / np.sqrt(n)), np.nan)
            out[2, q] = n
    return out


def account(D, t, src, z=2.0):
    """Per name ``d``, ``j``: debt by learned slopes (``due``), by one slope (``same``), by pairs with t over 2 (``sure``) or without one (``unsure``),
    all before the own move ``own``; the own daily deviation ``u``."""

    def make():
        d, i = E.cols(E.releases(D), "d", "j")
        none = pl.DataFrame(schema={"d": pl.Int64, "j": pl.Int64} | {k: pl.Float64 for k in (
            "due", "same", "sure", "unsure", "own", "u", "h")})  # fmt: skip
        if not d.size:
            return none
        m, s, _ = E.move(D, d, i, -1, t, "sector", unit="day")
        k = (np.abs(s) >= z) & E.member(D, d, i)
        d, i, m = d[k], i[k], np.clip(m[k], -0.3, 0.3)
        r, o, _ = D.linked(d, i, src, 10)
        if not r.size:
            return none
        b, ts, n = slopes(D, d[r], i[r], o)
        x = pl.DataFrame({"r": r, "d": d[r], "j": o, "m": m[r], "b": b, "ts": ts, "n": n})
        x = x.filter(C("b").is_finite())
        if not x.height:
            return none
        x = x.with_columns(mine=C("b").mean().over("r"), day=C("b").mean().over("d")).with_columns(
            shrunk=((C("n") * C("b") + 6 * C("mine")) / (C("n") + 6)).clip(0, None))  # fmt: skip
        x = x.group_by("d", "j").agg(
            due=(C("shrunk") * C("m")).sort().sum(), same=(C("day").clip(0, None) * C("m")).sort().sum(),
            sure=(C("shrunk") * C("m") * (C("ts") >= 2)).sort().sum(),
            unsure=(C("shrunk") * C("m")).sort().sum() * (C("ts") < 2).all()).sort("d", "j")  # fmt: skip
        d, j = E.cols(x, "d", "j")
        k = (
            E.member(D, d, j, 1200)
            & ~E.mask(D, E.releases(D))[d, j]
            & (D.news_count(d, j, None, t) == 0)
        )
        x, d, j = x.filter(pl.Series(k)), d[k], j[k]
        if not x.height:
            return none
        own, _, _ = E.move(D, d, j, -1, t, "sector", unit="day")
        return x.with_columns(own=pl.Series(own), u=pl.Series(D.pre["sigma"][d, j]),
                              h=pl.Series(np.interp(D.pre["rank"][d, j], RANKS, HALF))).filter(
            C("own").is_finite() & C("u").is_finite())  # fmt: skip

    return T.kept(D, ("account", t, src, z), make)


def owing(D, t=150, src="tenk", by="due", wrong=False, most=20):
    """The largest debts of flat peers (``wrong``: of peers over half a deviation the wrong way)."""
    x = account(D, t, src)
    if not x.height:
        return D.frame([], [], 0, [])
    sg = lambda k: C(k).sign()  # noqa: E731
    away = C("own") * sg("due") < -0.5 * C("u") if wrong else C("own").abs() <= 0.25 * C("u")
    x = x.filter(away)

    def largest(k):
        y = x.with_columns(debt=(C(k) - C("own")) * 1e4).filter((C(k) != 0) & (sg("debt") == sg(k)))
        y = y.with_columns(size=C("debt").abs() / C("h"))
        return y.sort(["d", "size", "j"], descending=[False, True, False]).with_columns(
            nth=pl.int_range(pl.len()).over("d"))  # fmt: skip

    main = largest("due" if by == "same" else by).filter((C("size") >= 4) & (C("nth") < most))
    if by == "same":
        main = (
            largest("same")
            .join(main.group_by("d").agg(n=pl.len()), on="d")
            .filter(C("nth") < C("n"))
        )
    main = main.sort("d", "j")
    d, j, v = E.cols(main, "d", "j", "debt")
    return D.frame(d, j, t, np.sign(v), debt=v, size=main["size"].to_numpy())


def P(**kw):
    return sector(partial(owing, **kw))


LEG = Spec(delay=1)
VARIANTS = [
    Variant("LD-03", "main: noon, flat peers, learned slope", P(), LEG),
    Variant("LD-03", "control: one slope for all, same peers, as many", P(by="same"), LEG),
    Variant("LD-03", "control: peers that went the wrong way", P(wrong=True), LEG),
    Variant("LD-03", "at 10:30", P(t=60), LEG),
    Variant("LD-03", "only pairs whose slope has a t of 2", P(by="sure"), LEG),
    Variant("LD-03", "TNIC links", P(src="tnic3"), LEG),
    Variant("LD-03", "control: no slope with a t of 2", P(by="unsure"), LEG),
    Variant("LD-03", "slope with a t of 2, three sessions", P(by="sure"), Spec(delay=1, days=3)),
    Variant(
        "LD-03",
        "control: no slope with a t of 2, three sessions",
        P(by="unsure"),
        Spec(delay=1, days=3),
    ),
]
DIFFS = [
    (
        "LD-03 main: noon, flat peers, learned slope",
        "LD-03 control: one slope for all, same peers, as many",
    ),
    ("LD-03 main: noon, flat peers, learned slope", "LD-03 control: peers that went the wrong way"),
    ("LD-03 main: noon, flat peers, learned slope", "LD-03 TNIC links"),
    ("LD-03 only pairs whose slope has a t of 2", "LD-03 control: no slope with a t of 2"),
    (
        "LD-03 slope with a t of 2, three sessions",
        "LD-03 control: no slope with a t of 2, three sessions",
    ),
]
