"""F415 (PX-05): two look-alikes part because somebody trades one of them in size. Rest in the busy leg at the price
the quiet twin implies.

**Story.** The leg with abnormal volume comes back (LK64, the loud leg at the market: 13.4, t 6.3, cost 7.8). The payer is whoever
works an order in one of two near substitutes without looking at the other. A waiting order at the twin's price saves the spread; what it
costs is selection: it fills in the pairs that go on parting.

**Rule.** Pairs of LK64: tested pairs of the industry and text peers with daily correlation over 0.6, formed every 21 sessions
(``f63_stat_pairs.formed``). No story or 8-K on either leg since the previous close. Each minute from 10:30 to 14:30: a leg is *busy* if its dollar volume from the
open to five minutes ago (whole 5-minute buckets, so that the fill's own burst doesn't count) is over 1.5 times normal while its twin's is under 1.2. In the
busy leg rest an order where the spread's change since the previous close would be 2 of its daily deviations and its level 1.5 deviations from the
mean, given the twin's last price, which must be from the last two minutes. With several twins the tightest pair (smallest daily
deviation of the spread) sets the price. Out: a waiting order where half of that change has come back, at the prices of the fill; else the closing auction. Hedge: sector ETF at beta.
$25,000, one fill per name and session, at most 40 open. Fills and exits by the strict rule of ``_rest6``.

**Editing.** The practice critic counted 300-450 fills a year at the thesis's 2.5 deviations and asked for 2: taken. The truth critic asked for volume
before the last five minutes and for the mirrored order in the *quiet* leg as the control that decides: taken. LK64's control (news on
one leg) earned money too, so news can't refute the story and is not used.

**Controls.** (1) The mirrored order in the quiet leg, same distance, given the busy leg's price: it should earn clearly less.
(2) The same names, minutes and distances measured from the sector fund instead of the twin.

**Forecast**, before any pricing: 10 gross at 3 of cost, 500-1,000 fills a year. **Dead** if main is not 4 above control (2), or under 3 + cost.

**Result 2012-2017** (six variants priced, no repair): main 11.0 at 4.0 (t 3.7, 1,919 fills, all six years up, 8.6 without the six best days, but 1.4 and 4.3 in 2016 and
2017); quiet leg 5.8; sector as anchor 6.7; 2.5 deviations 17.6 (t 3.5, 1,003 fills). Main less sector 4.2 (t 1.3), less quiet leg 5.1 (t 1.4): on the forecast's
side, not proven. Only fills whose minute's average is through the limit, too harsh a rule since it asks the price to stay beyond: 5.6 (t 1.9).

No entry and no target of any variant but the sector control (3 trades) lies outside the clean tape. Doubts: 2012-2014 18.6 (t 5.5), 2015-2017 5.3 (t 1.2); ranks 1-200 2.3, 201-1000
13.3; every session weighted alike 7.9 (t 2.6). The fill loses 3-5 bp for the first quarter of an hour; the gain comes in the hours after.

**Bar for 2018-2021, set after 2012-2017 had been seen:** main at least 8 gross and 4 above its cost, t at least 2, at least three of four years up, *and* above
both controls by at least 2; 2.5 deviations not worse than main. Main under 7, or under the sector control: dead.
"""

import numpy as np

from . import Spec, Variant, partial
from . import _cross as X
from . import _rest6 as W
from .f223_pairs import pairs

L = Spec(entry="limit")


def legs(D, d, p, s, cum):
    """The pairs of ``p`` on session ``d`` seen from both legs: own column, twin's column, and the spread's change
    c = a * own + b * twin (own and twin log returns since the previous close)."""
    y, x, beta, alpha, sd, step, s0 = p
    e0 = (cum[s, y] - cum[s0, y]) - beta * (cum[s, x] - cum[s0, x]) - alpha
    one = np.ones(y.size)
    return (np.r_[y, x], np.r_[x, y], np.r_[one, -beta], np.r_[-beta, one], np.r_[step, step],
            np.r_[sd, sd], np.r_[e0, e0])  # fmt: skip


def twin(D, z=2.0, level=1.5, leg="busy", anchor="twin", lists=("sic", "text"), hot=1.5, cool=1.2,
         start=60, stop=301, back=0.5, top=1000, fill="strict", most=40):  # fmt: skip
    H = X.RD._history(D.year)
    cum = np.log1p(np.clip(np.nan_to_num(H["ret"].astype(np.float64)), -0.9, None))
    cum = np.vstack([np.zeros(cum.shape[1]), np.cumsum(cum, axis=0)])
    v, p = np.asarray(D.b.volume, np.float32), np.asarray(D.b.vwap, np.float32)
    out, book = [], None
    for d in range(D.D):
        if d % 21 == 0:
            book = pairs(D, d, lists, 5)
        if book is None or D.early[d]:
            continue
        s = int(np.searchsorted(H["dates"], D.dates[d]))
        j, i, a, b, step, sd, e0 = legs(D, d, book, s, cum)
        ok = D.top(top)[d] & (D.sector[d] >= 0)
        k = ok[j] & ok[i]
        j, i, a, b, step, sd, e0 = (q[k] for q in (j, i, a, b, step, sd, e0))
        if not j.size:
            continue
        # tightest pair last, so that it wins when several set a price for one name
        q = np.argsort(-step / np.abs(a), kind="stable")
        j, i, a, b, step, sd, e0 = (z_[q] for z_ in (j, i, a, b, step, sd, e0))
        cols = np.unique(np.r_[j, i])
        at = np.full(D.N, -1)
        at[cols] = np.arange(cols.size)
        tp, ts = W.tape(D, d, cols), np.arange(start, stop)
        pc = (D.pre["pc"][d, cols] + D.pre["dps"][d, cols])[:, None]
        dps = D.pre["dps"][d, cols][:, None]
        r = np.log(X.ratio(tp.last[:, ts] + dps, pc))
        dv = np.cumsum(np.nan_to_num(v[d][:, cols] * p[d][:, cols]), axis=0, dtype=np.float64)
        nv = np.cumsum(np.nan_to_num(np.asarray(D.dv20[d])[:, cols]), axis=0, dtype=np.float64)
        g = (ts - 5) // 5 - 1  # the last whole bucket that ended five minutes ago
        rv = X.ratio(dv[g], nv[g]).T
        live = np.isfinite(tp.px[:, ts - 1]) | np.isfinite(tp.px[:, ts - 2])
        quiet = ~W.news(D, d, ts, None)[cols]
        J, K = at[j], at[i]
        with np.errstate(invalid="ignore"):
            loud = (rv[J] >= hot) & (rv[K] <= cool)
            if leg == "quiet":
                loud = (rv[K] >= hot) & (rv[J] <= cool)
        use = loud & live[K] & quiet[J] & quiet[K]
        other = b[:, None] * r[K]
        size = np.sign(a)
        lim, tgt = {}, {}
        for sg in (1, -1):  # the spread's change is ``sg`` x far: own leg is dear when a * sg > 0
            far = np.maximum(z * step, level * sd - sg * e0)[:, None]
            half = sg * back * far
            own = (sg * far - other) / a[:, None]
            aim = (half - other) / a[:, None]
            if anchor == "sector":  # the same distance from the fund's move
                e = D.etf
                nm = np.array(sorted(e.values()), np.int64)
                if "f" not in lim:
                    ep = W.tape(D, d, nm)
                    w = np.full(D.N, -1)
                    w[nm] = np.arange(nm.size)
                    ref = (D.pre["pc"][d, nm] + D.pre["dps"][d, nm])[:, None]
                    er = np.log(X.ratio(ep.last[:, ts] + D.pre["dps"][d, nm][:, None], ref))
                    bs = np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0)[:, None]
                    lim["f"] = bs * er[w[D.sector[d, j]]]
                own, aim = lim["f"] + sg * far / a[:, None], lim["f"] + half / a[:, None]
            lim[sg], tgt[sg] = own, aim
        lim.pop("f", None)
        shape = (cols.size, ts.size)
        # a buy where the own leg is cheap: a * sg < 0
        P = {1: np.full(shape, np.nan), -1: np.full(shape, np.nan)}
        T = {1: np.full(shape, np.nan), -1: np.full(shape, np.nan)}
        for n in range(J.size):
            for sg in (1, -1):
                side = -int(size[n]) * sg
                m = use[n]
                P[side][J[n], m], T[side][J[n], m] = lim[sg][n, m], tgt[sg][n, m]
        with np.errstate(invalid="ignore"):
            buy, sell, tb, ts_ = (np.exp(q) * pc - dps for q in (P[1], P[-1], T[1], T[-1]))
            f = W.rest(D, d, tp, cols, ts, buy, sell, tb, ts_, np.ones(shape, bool), fill=fill,
                       most=most, one="name", busy=rv)  # fmt: skip
        out.append(f)
    return X.join(D, out)


VARIANTS = [
    Variant("PX-05", "main: busy leg at the twin's price, 2 deviations", twin, L, minutes=True),
    Variant("PX-05", "control: mirrored order in the quiet leg", partial(twin, leg="quiet"), L, minutes=True),
    Variant("PX-05", "control: the distance from the sector instead of the twin", partial(twin, anchor="sector"), L, minutes=True),
    Variant("PX-05", "2.5 deviations", partial(twin, z=2.5), L, minutes=True),
    Variant("PX-05", "minute average through the limit", partial(twin, fill="vwap"), L, minutes=True),
    Variant("PX-05", "to the closing auction, no target", partial(twin, back=-9.0), L, minutes=True),
]  # fmt: skip
DIFFS = [
    ("PX-05 main: busy leg at the twin's price, 2 deviations", "PX-05 control: mirrored order in the quiet leg"),
    ("PX-05 main: busy leg at the twin's price, 2 deviations", "PX-05 control: the distance from the sector instead of the twin"),
]  # fmt: skip
