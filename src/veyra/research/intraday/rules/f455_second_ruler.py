"""F455 (round 6, family "twins", second batch): is it the second ruler that says who was pushed?

F419's repair: a name that has parted the same way from two of its twins, sold or bought against them, made 14.5 at 5.4, couples
that have parted from nobody else 8.0 (2012-2017). Claim: a pair can't say who was pushed, a second ruler can. If so
it must show as a dose, and in two other places. One pricing run; the cuts below were fixed before it.

**1. Dose** (``dose``). At 11:00, 12:30 and 14:00, not at the first touch: every quiet name of ranks 1-1000 with twins
(F419's pairs, both names without news), ``n`` twins from which it stands parted now (2 daily deviations of the pair, 1.5 of
the level), all the same way, out of ``m``. One unit of the name against its sector fund whatever ``n`` is, to the
closing auction, so no group has a better hedge than another. ``n`` = 0: names that moved as far by themselves (own move net of
the fund over 1 daily deviation, ``own``) without parting from any twin: the reversal without a second ruler.
Forecast by n = 0 / 1 / 2 / 3+: 4 / 7 / 11 / 14 at 7.7; by share n/m under a third / to two thirds / over: 7 / 10 / 13.
**Kill:** no rise from 1 to 2 to 3+ inside equal ``own`` (under 1, 1-2, over 2), or the rise gone once industry days (3 or more
other names of the two-digit industry with twins parted the same way) and index days (SPY over 1 deviation from its close) are cut out.
``basket``: the same names against the equal-weighted sum of *all* their twins, parted or not: the position that could be traded.

**2. LD-09** (``auction``). At 15:40 limits for the closing auction in names of ranks 1-1000 whose explained share is over 0.4. Fair price: own
price at 15:15 x the return that SPY, fund and five neighbours explain since. One order at the looser of two limits,
1.25 usual print gaps from the fair and from the own 15:40 price; it fills at the auction price either way, so every rule "fair, k
gaps" and "own, k gaps" is a cut of the fills. Forced volume: CF38's expected auction over twice normal; plain days: under 1.1 times, every
fourth session. Announced index changes left out. To the next open and the next close.
Forecast at 1.5 gaps from fair, forced: 9.5 at 3.5. **Kill:** not 2 bp above the own-price limit that fills equally often.

**3. BG-01** (``giants``). 11:30-14:30 each half hour, ranks 1-200 over $20, no news. Jury: the two most correlated giants (hourly returns less
beta x SPY, 63 sessions; correlations over 0.5, over 0.35 between the two). ``zj``: the last hour's residual move less the
jury's, joint regression weights, in deviations; ``zf``: the same with the sector fund as the only ruler. All cases where
either is over 2, once a name, session and kind: A jury only (fund under 1), B fund only (jury under 1), C both.
Against the gap, SPY as hedge, closing auction. Forecast A 4.5, B 2, C 5 at 3.3; with 1.5 times normal volume 6. **Kill:** A
under 4 or not 2 above B. BG-06, its resting version, is only written if this lives.

**4. MX-03** (``round_trip``). SPY goes at least 0.7 of its daily deviation one way within three hours and is back within a tenth of that leg;
ranks 1-500, no news, that went along by half the leg, have made good under half of their own move and are over 0.25
daily deviations away. ``hole``: the displacement arose on the way out, not on the way back. ``home`` 0: SPY has made good under
half, 30 minutes after its extreme (the control). Sector fund as hedge, five furthest a fund and kind, closing auction. Known before:
SH-04 (F450) 20.5 at 8.1 with a tape that sold, 14.1 without: names behind come back anyway; the overlap is counted first.
Forecast 6 at 4 against 3. **Kill:** hole at home not 3 above the hole while SPY is away, or not above "not hole".

**5. LD-13** (``habit``), first as a cut of F419's priced couples. Habit: over the 120 sessions before the pair was formed, on half
hours from 10:00, each first gap of 1.5 deviations; which leg gave way more by 15:30. Its own precondition fails: from 60 sessions to the
next 60 the habit has a rank correlation of 0.045 (asked: 0.3). Yet in the cut (raw legs) the loud leg earned 18.8 where habit names the same
leg and 6.2 where it names the other (t 3.8, five years of six). A trait so weak shouldn't sort so well, so this may be luck; it is
priced as a proper rule (after that cut had been seen) because only later years can tell.
**6. UD-04 and LL29**, a cut of F422's trades: 393 of 1,271 are LL29's (same session, supplier and side at 09:45, 12:00 or
the close) and earn 58.7; the other 878 earn 7.1 at 10.0 (t 0.5). LL29's trade at the close is known only later that day, so this split is partly
hindsight; the clean one is the entry in the auction: 417 shared make 56.5, the other 921 -0.4 at 5.3. Nothing is shown beyond LL29.

**Results 2012-2017** (10 variants priced in one run, then the three rows of ``KEPT`` as rules of their own; the cuts are of priced trades).
1. The dose holds, and it is a step rather than a line. By n = 0 / 1 / 2 / 3+: 2.8 / 3.9 / 16.2 / 22.2 (two or more less one: 14.1, t 3.3). At an own move
of 1-2 deviations 2.7 / 9.7 / 19.7 / 25.0, over 2: 3.6 / 2.7 / 22.5 / 32.1. Without industry and index days 2.4 / 4.2 / 17.3 / 25.6. By share: up to a third
3.7, to two thirds 18.5, over it 18.4 (three twins or more): the count matters, or the first third, not the share. Against all twins
alike 5.5 / 10.5 / 14.7 at 5.3. As a trade, two or more, first clock of the session: 19.9 at 7.2 (priced alone; inside the grid its
hedges net against other names and it looks like 6.1), 1,907 trades, t 4.5, 13.3 without the six best days, worst year 5.7; one twin, matched on the own move, 5.9 (difference 14.0, t 3.3). Bought 29.3, sold 8.9. Oil and gas (SIC 13) is a fifth of
the trades and makes 41; the others 14.9, t 4.1.
2. LD-09 dead: fair price 5.0 on forced closes, own price at equal fills 4.4 (difference 0.6, t 0.8; asked: 2); next close 5.9 against 5.6; plain days 0.8.
3. BG-01 dead: jury only -0.8, fund only 0.0, both 1.8 (t 1.4), at 4.9. BG-06 isn't written.
4. MX-03 dead: hole at home -0.2, not hole 3.7, hole while SPY is away 0.9, at 6.7. Only 119 of its 1,840 hole-only trades (6%) are names of SH-04 that
day, but 86 of its 143 days are SH-04's.
5. LD-13 as a rule: 16.4 at 7.9 (t 9.2, 5,124 trades, no year under 10) against 8.5 (t 4.4); difference 7.9, t 3.5.

**Fixed for 2018-2021, after 2012-2017 had been seen.** Dose: two or more twins at least 12 bp gross, at least 6 more than one twin and
more than the names that moved alone, and above its cost without the six best days. LD-13: at least 10 bp gross and 4 above its control; because its
precondition failed, falling short of either ends it. No bar for LD-09, BG-01, MX-03 and the baskets.
"""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, partial, ratio, sector
from . import _twins6 as T
from .f63_stat_pairs import same_company
from .f158_sp500_changes import _rows
from .f218_expected import TWO, expected
from .f419_which_leg import loud_legs

C = pl.col
CLOCKS = (90, 180, 270)


# ---------------------------------------------------------------------------------- 1. the dose


def standing(D):
    """Couples that stand parted (``on``) or not at each clock, both names quiet: d, t, y, x, beta, g, on."""
    return T.kept(D, ("standing",), lambda: _standing(D))


def _standing(D):
    H, P = RD._history(D.year), T.Peers(D, "tenk")
    cum = np.log1p(np.clip(np.nan_to_num(H["ret"].astype(np.float64)), -0.9, None))
    cum = np.vstack([np.zeros(cum.shape[1]), np.cumsum(cum, axis=0)])
    out = []
    for d0 in range(0, D.D, 21):
        p = T.pairs(P, d0, T.BASE, 5)
        if p is None:
            continue
        y, x, beta, alpha, sd, step, s0 = p
        ds = np.arange(d0, min(d0 + 21, D.D))
        s = np.searchsorted(H["dates"], D.dates[ds])
        e0 = (cum[s][:, y] - cum[s0, y]) - beta * (cum[s][:, x] - cum[s0, x]) - alpha
        top = D.top(1000)[ds]
        for t in CLOCKS:
            r = T.moves(D, t)[ds]
            c = r[:, y] - beta * r[:, x]
            i, n = np.nonzero(top[:, y] & top[:, x] & np.isfinite(c))
            k = T.X.quiet(D, ds[i], y[n], t) & T.X.quiet(D, ds[i], x[n], t)
            i, n = i[k], n[k]
            v = c[i, n]
            on = (np.abs(v) >= 2 * step[n]) & (np.sign(v) * (e0[i, n] + v) >= 1.5 * sd[n])
            out.append(pl.DataFrame({"d": ds[i], "t": np.full(i.size, t), "y": y[n], "x": x[n], "beta": beta[n],
                                     "g": np.sign(v), "on": on}))  # fmt: skip
    return pl.concat(out).sort("d", "t", "y", "x")


def names(D):
    """One row a name and clock: ``n`` twins it stands parted from, of ``m``; ``away`` (the way), ``own`` (its move net of the
    fund in daily deviations, the way of ``away``), ``crowd`` (others of the industry parted the same way), ``index``."""

    def make():
        e = standing(D)
        a = e.select("d", "t", "on", j=C("y"), g=C("g"))
        b = e.select("d", "t", "on", j=C("x"), g=-C("g"))
        x = (
            pl.concat([a, b])
            .group_by("d", "t", "j")
            .agg(m=pl.len(), n=C("on").sum(), s=(C("g") * C("on")).sum())
        )
        x = x.filter((C("n") == 0) | (C("s").abs() == C("n"))).sort("d", "t", "j")
        d, t, j = (x[k].to_numpy() for k in ("d", "t", "j"))
        own, idx = np.empty(d.size), np.empty(d.size)
        spy = D.etf["SPY"]
        for q in CLOCKS:
            i = t == q
            r = D.ret(None, q)
            own[i] = ratio(D.resid(r)[d[i], j[i]], D.pre["sigma"][d[i], j[i]])
            idx[i] = np.abs(r[d[i], spy]) / D.vol(None, q)[d[i], spy]
        x = x.with_columns(
            own=pl.Series(own), index=pl.Series(idx), sic=pl.Series(D.pre["sic2"][d, j])
        )
        x = x.with_columns(away=pl.when(C("n") > 0).then(C("s").sign()).otherwise(C("own").sign()))
        x = x.with_columns(own=C("own") * C("away")).filter(C("own").is_finite() & (C("away") != 0))
        x = x.with_columns(crowd=(C("n") > 0).sum().over("d", "t", "sic", "away") - (C("n") > 0))
        return x.filter((C("n") > 0) | (C("own") >= 1)).sort("d", "t", "j")

    return T.kept(D, ("names",), make)


def dose(D, lo=0, hi=99, once=False):
    """The names parted from ``lo`` to ``hi`` twins; ``once``: only the first clock of a session that finds them so."""
    x = names(D).filter(C("n").is_between(lo, hi))
    if once:
        x = (
            x.sort("d", "j", "t")
            .unique(["d", "j"], keep="first", maintain_order=True)
            .sort("d", "t", "j")
        )
    d, t, j, a = (x[k].to_numpy() for k in ("d", "t", "j", "away"))
    more = {k: x[k].to_numpy().astype(float) for k in ("n", "m", "own", "crowd", "index", "sic")}
    return D.frame(d, j, t, -a, **more)


def basket(D, lo=1, hi=1):
    """Names parted from ``lo`` to ``hi`` twins against all their twins alike; positions of one minute added up."""
    e = standing(D)
    a = e.select("d", "t", j=C("y"), o=C("x"), h=C("beta"))
    b = e.select("d", "t", j=C("x"), o=C("y"), h=1 / C("beta"))
    k = names(D).filter(C("n").is_between(lo, hi)).select("d", "t", "j", "away", "m")
    e = pl.concat([a, b]).join(k, on=["d", "t", "j"], how="inner").sort("d", "t", "j", "o")
    d, t, j, w = (np.concatenate([k[u].to_numpy(), e[v].to_numpy()]) for u, v in (
        ("d", "d"), ("t", "t"), ("j", "o"), ("away", "away")))  # fmt: skip
    return T.X.net(D, d, j, t, w * np.r_[-np.ones(k.height), (e["h"] / e["m"]).to_numpy()])


# ------------------------------------------------------------------------------ 2. closing auction


def auction(D, near=1.25):
    """Orders at the looser of the two limits. Columns: both reference prices, the usual print gap ``v``, ``forced``."""
    p, q = D.price(370), D.price(345)
    v = np.sqrt(
        RD._roll(ratio(D.after["close"], p) ** 2 - 2 * ratio(D.after["close"], p) + 1, 60, 20)
    )
    r, e = ratio(p, q) - 1, expected(D)
    _, b, _, c, _ = _rows(D)
    k = (b >= 0) & (b < D.D)
    change = np.zeros(p.shape, bool)
    change[b[k], c[k]] = True
    out = []
    for d in np.flatnonzero(~D.early):
        share, use, slope = T.explained(D, int(d - d % 21))
        with np.errstate(invalid="ignore"):
            ok = (
                (share > 0.4)
                & D.top(1000)[d]
                & (v[d] > 0)
                & np.isfinite(p[d])
                & np.isfinite(q[d])
                & ~change[d]
            )
            forced = e[d] >= TWO
            ok &= forced | ((e[d] < np.log(1.1)) & (d % 4 == 0))
        j = np.flatnonzero(ok)
        j = j[D.news_count(np.full(j.size, d), j, 330, 370) == 0]
        x = r[d][use[j]]
        j, x = j[np.isfinite(x).all(axis=1)], x[np.isfinite(x).all(axis=1)]
        fair, own = q[d, j] * (1 + (x * slope[j]).sum(axis=1)), p[d, j]
        for s in (1, -1):
            lim = np.maximum(s * fair, s * own) * s * 1.0 - s * near * v[d, j] * own
            out.append(D.frame(np.full(j.size, d), j, 370, np.full(j.size, s), limit=lim, fair=fair, now=own,
                               v=v[d, j], forced=forced[j].astype(float), row=np.full(j.size, float(d))))  # fmt: skip
    return T.X.join(D, out)


# ------------------------------------------------------------------------------------ 3. giants


def hours(D, w=63):
    """(w + D, 5, N) returns of the hours that end at 11:30 to 15:30, less beta x SPY."""

    def make():
        c = D.back("close", w)[:, 11:72:12].astype(np.float64)
        r = np.nan_to_num(np.clip(ratio(c[:, 1:], c[:, :-1]) - 1, -0.1, 0.1))
        b = np.nan_to_num(D.pre["beta"], nan=1.0)
        b = np.concatenate([np.repeat(b[:1], w, axis=0), b])
        return r - b[:, None] * r[:, :, [D.etf["SPY"]]]

    return T.kept(D, ("hours", w), make)


def giants(D):
    """BG-01's grid: ``kind`` 0 jury only, 1 fund only, 2 both; ``zj``, ``zf``, ``vol`` (the hour's volume over normal), ``loud``
    (own move over twice the fair one)."""
    H, out, seen = hours(D), [], set()
    same = same_company()
    for d0 in range(0, D.D, 21):
        g = np.flatnonzero(D.top(200)[d0] & (D.pre["pc"][d0] >= 20))
        x = H[d0 : d0 + 63]
        x = x.reshape(-1, D.N)
        x = x[:, g]
        x = np.where((x != 0).mean(axis=0) > 0.8, x, np.nan)
        q = np.corrcoef(x, rowvar=False)
        np.fill_diagonal(q, np.nan)
        for a in range(g.size):
            for b in range(g.size):
                if q[a, b] > 0.5 and (D.ids[g[a]], D.ids[g[b]]) in same:
                    q[a, b] = q[b, a] = np.nan
        o = np.argsort(-np.nan_to_num(q, nan=-9), axis=1, kind="stable")[:, :2]
        i = np.arange(g.size)
        r1, r2, r3 = q[i, o[:, 0]], q[i, o[:, 1]], q[o[:, 0], o[:, 1]]
        with np.errstate(invalid="ignore"):
            k = np.flatnonzero((r1 > 0.5) & (r2 > 0.5) & (r3 > 0.35) & (D.sector[d0, g] >= 0))
        if not k.size:
            continue
        s, r1, r2, r3 = np.nanstd(x, axis=0), r1[k], r2[k], r3[k]
        w1, w2 = (r1 - r2 * r3) / (1 - r3 * r3), (r2 - r1 * r3) / (1 - r3 * r3)
        left = np.sqrt(np.clip(1 - (w1 * r1 + w2 * r2), 0.05, 1))
        j, p1, p2 = g[k], g[o[k, 0]], g[o[k, 1]]
        w1, w2 = w1 * s[k] / s[o[k, 0]], w2 * s[k] / s[o[k, 1]]
        f = D.sector[d0, j]
        y = H[d0 : d0 + 63].reshape(-1, D.N)[:, f]
        z = np.nan_to_num(x[:, k])
        bf = ratio((z * y).mean(axis=0), (y * y).mean(axis=0))
        rf = np.sqrt(np.clip(1 - bf**2 * (y * y).mean(axis=0) / (z * z).mean(axis=0), 0.05, 1))
        for t in range(120, 301, 30):
            r = D.resid(D.ret(t - 60, t), "SPY")
            u, vol, ok = D.vol(t - 60, t, resid=True), D.rvol(t - 60, t), D.top(200)
            for d in range(d0, min(d0 + 21, D.D)):
                fair, unit = w1 * r[d, p1] + w2 * r[d, p2], u[d, j]
                zj = ratio(r[d, j] - fair, unit * left)
                zf = ratio(r[d, j] - np.nan_to_num(bf) * r[d, f], unit * rf)
                with np.errstate(invalid="ignore"):
                    a, b = np.abs(zj), np.abs(zf)
                    kind = np.where((a >= 2) & (b >= 2) & (zj * zf > 0), 2, np.where((a >= 2) & (b < 1), 0,
                                    np.where((b >= 2) & (a < 1), 1, -1)))  # fmt: skip
                m = np.flatnonzero((kind >= 0) & ok[d, j])
                m = m[T.X.quiet(D, np.full(m.size, d), j[m], t)]
                m = np.array([v for v in m if (d, j[v], kind[v]) not in seen], np.int64)
                seen |= {(d, j[v], kind[v]) for v in m}
                side = -np.sign(np.where(kind == 1, zf, zj))[m]
                out.append(D.frame(np.full(m.size, d), j[m], t, side, kind=kind[m].astype(float), zj=zj[m], zf=zf[m],
                                   vol=vol[d, j[m]], loud=(np.abs(r[d, j[m]]) > 2 * np.abs(fair[m])).astype(float),
                                   beta=np.nan_to_num(D.pre["beta"][d, j[m]], nan=1.0)))  # fmt: skip
    return T.X.join(D, out)


# -------------------------------------------------------------------------------- 4. round trips


def trips(D, d):
    """(k, start, extreme, way, home) of SPY's legs in session ``d``; an hour's rest after each of a kind."""
    p = D.px[d, :, D.etf["SPY"]].astype(np.float64)
    need, out, free = 0.7 * D.pre["sigma"][d, D.etf["SPY"]], [], {1: 0, 0: 0}
    for k in range(8, 68):
        a = max(0, k - 35)
        x = np.log(p[a : k + 1])
        for way in (-1, 1):
            u = int(np.argmax(way * x))
            s = int(np.argmin(way * x[: u + 1]))
            leg = way * (x[u] - x[s])
            if s == u or not leg >= need:
                continue
            back = way * (x[u] - x[-1]) / leg
            home = 1 if back >= 0.9 else 0 if back < 0.5 and k - a - u >= 6 else -1
            if home >= 0 and free[home] <= k:
                free[home] = k + 12
                out.append((k, a + s, a + u, way, home))
    return out


def round_trip(D, each=5):
    p, spy, out = D.px, D.etf["SPY"], []
    sig, beta = D.pre["sigma"], np.nan_to_num(D.pre["beta"], nan=1.0)
    for d in np.flatnonzero(~D.early):
        for k, a, b, way, home in trips(D, d):
            t = 5 * (k + 1)
            with np.errstate(invalid="ignore", divide="ignore"):
                x = np.log(p[d, [a, b, k]].astype(np.float64)) * way
            go, back, off = x[1] - x[0], x[1] - x[2], x[2] - x[0]
            f = np.maximum(D.sector[d], 0)
            with np.errstate(invalid="ignore"):
                q = (
                    D.top(500)[d]
                    & (D.sector[d] >= 0)
                    & (go >= 0.5 * go[spy])
                    & (back < 0.5 * go)
                    & (off > 0.25 * sig[d])
                )
                hole = (go - beta[d] * go[spy] > 0.25 * sig[d]) & (
                    back >= beta[d] * back[spy] - 0.1 * sig[d]
                )
                fund = off[f] <= 0.25 * np.abs(go[f])
            j = np.flatnonzero(q)
            j = j[T.X.quiet(D, np.full(j.size, d), j, t)]
            j = j[np.lexsort((j, -(off / sig[d])[j]))]
            key = [(int(f[i]), bool(hole[i])) for i in j]
            j = j[np.array([key[:i].count(key[i]) < each for i in range(j.size)], bool)]
            j = np.sort(j)
            out.append(D.frame(np.full(j.size, d), j, t, np.full(j.size, -way), home=np.full(j.size, float(home)),
                               hole=hole[j].astype(float), fund=fund[j].astype(float), off=off[j] / sig[d, j]))  # fmt: skip
    x = T.X.join(D, out)
    return x.unique(["session", "security_id", "t"], keep="first", maintain_order=True)


# ------------------------------------------------------------------------------------- 5. habit


def gave_way(D, e, w=120):
    """Per couple: the way back that y covered less the one x covered (beta x its move), summed over the first gaps of 1.5
    deviations of each of the ``w`` sessions before the pair was formed, half hours from 10:00 to 15:30."""
    r, out = T.half_hours(D, w), np.full(e.height, np.nan)
    d0, y, x, beta = (e[k].to_numpy() for k in ("d0", "y", "x", "beta"))
    late = np.arange(11)
    for q in np.unique(d0):
        i = np.flatnonzero(d0 == q)
        h = r[q : q + w]
        a, b = h[:, :, y[i]].astype(np.float64), h[:, :, x[i]] * beta[i]
        g = np.cumsum(a - b, axis=1)
        hit = np.abs(g) >= 1.5 * g.std(axis=0)
        hit[:, 8:] = False
        k = hit.argmax(axis=1)
        side = np.where(hit.any(axis=1), np.sign(np.take_along_axis(g, k[:, None], 1)[:, 0]), 0)
        after = late[None, :, None] > k[:, None]
        out[i] = (-side * np.where(after, a + b, 0).sum(axis=1)).sum(axis=0)
    return out


def habit(D, agree=True):
    """The loud leg of LK64's couples, where the leg that usually gives way is the same one (``agree``) or the other."""
    e, loud = loud_legs(D)
    if not e.height:
        return T.X.none(D)
    v = gave_way(D, e)
    mine = np.where(e["j"].to_numpy() == e["y"].to_numpy(), v > 0, v <= 0)
    ok = loud & np.isfinite(v) & (mine == agree)
    d, j, t, a = (e[k].to_numpy()[ok] for k in ("d", "j", "t", "away"))
    return T.one_leg(D, d, j, t, -a)


LEG, PAIR = Spec(delay=1), Spec(delay=1, hedge=None)
PRICED = [
    Variant("DOSE", "one unit against the fund, by twins parted", sector(dose), LEG),
    Variant("DOSE", "parted from one twin, against all twins", basket, PAIR),
    Variant("DOSE", "parted from two twins, against all twins", partial(basket, lo=2, hi=2), PAIR),
    Variant(
        "DOSE", "parted from three or more, against all twins", partial(basket, lo=3, hi=99), PAIR
    ),
    Variant(
        "LD-09", "fair and own limits, next open", auction, Spec(entry="loc", exit="open", days=1)
    ),
    Variant(
        "LD-09", "fair and own limits, next close", auction, Spec(entry="loc", exit="close", days=1)
    ),
    Variant("BG-01", "jury and fund as rulers", giants, LEG),
    Variant(
        "MX-03",
        "names left behind by a round trip, and before SPY is home",
        sector(round_trip),
        LEG,
    ),
    Variant("LD-13", "loud leg, and it is the one that usually gives way", habit, LEG),
    Variant(
        "LD-13", "control: loud leg, the other usually gives way", partial(habit, agree=False), LEG
    ),
]
# only these go on to 2018-2021: the rest failed or was a grid to cut
KEPT = [
    Variant(
        "DOSE", "main: parted from two twins or more", sector(partial(dose, lo=2, once=True)), LEG
    ),
    Variant("DOSE", "control: parted from one", sector(partial(dose, lo=1, hi=1, once=True)), LEG),
    Variant(
        "DOSE",
        "control: moved as far, parted from none",
        sector(partial(dose, hi=0, once=True)),
        LEG,
    ),
]
VARIANTS = KEPT + PRICED[-2:]
DIFFS = [
    ("DOSE main: parted from two twins or more", "DOSE control: parted from one"),
    ("DOSE main: parted from two twins or more", "DOSE control: moved as far, parted from none"),
    (
        "LD-13 loud leg, and it is the one that usually gives way",
        "LD-13 control: loud leg, the other usually gives way",
    ),
]
