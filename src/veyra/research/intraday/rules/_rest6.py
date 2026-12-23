"""Resting orders, minute by minute (round 6, family "resting", F414-F418).

**The order.** Decided at minute t from the bars before t, it is live in minute t + 1 only and is then replaced. Minute t is
our reaction time: a fair value is one minute old when it can be hit. Whole cents, rounded away from the market. An
order whose limit the last price has already passed, at t or when it arrives, is never sent or is refused (post-only): no
fill at the market.

**The fill, stricter than the engine's.** The engine fills a limit when a minute's low goes through it by anything. Here the
minute must trade through it by a full cent *and* by 2 bp (``THROUGH``), and so must the *price-eligible* trades of its 5-minute bucket
(``trade_buckets``: no cancelled, out-of-sequence, average-price or contingent prints; the table ``real``). The minute bars hold stray prints at which nobody could
have traded: 7% of LL77's fills in ranks 1-200 rest on them and earn 72 bp each, which is most of what LL77 earns. The fill is at the limit.
``bars``: without the second condition. ``vwap``: with it, and the minute's average price must be through the limit too. ``touch``: the engine's rule. The exit at the target
needs the same as the entry, else the closing auction. Orders that the rule does not fill are left out of the frame; the engine
then fills the others in the same minute at the same price. This looks at the minute of the fill, as the engine would; it decides nothing.
In the look-ahead test every order is kept instead, whether filled or not (a fixed one in ``THIN``, to save memory).

**Positions.** One fill per name, side and session; at most ``most`` positions open at a time (fills in order of
time, in a minute by liquidity rank).
"""

from __future__ import annotations

import sys
import warnings
from functools import lru_cache
from types import SimpleNamespace

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3
from veyra.research.intraday import r3_data as RD

from . import _cross as X
from . import ratio

NM = 390
THROUGH = 2e-4
THIN = 97
TABLES = config.DATA_DIR / "research" / "intraday" / "r6" / "tables"


def build(years=range(2012, 2022)):
    """``rest6_real_<year>_{low,high}.npy`` (D, 78, N) on the grid of the minute panel: lowest and highest price-eligible
    trade of each 5-minute bucket. Bucket k is known at 5(k + 1). Prices only, no returns."""
    TABLES.mkdir(parents=True, exist_ok=True)
    for y in years:
        if y > 2021:
            raise PermissionError("2012-2021 only")
        m = RD.MP.load_year(y, ())
        di = pl.DataFrame(
            {"session_date": m.dates.astype("datetime64[D]"), "d": np.arange(len(m.dates))}
        )
        ji = pl.DataFrame({"security_id": list(m.ids), "j": np.arange(len(m.ids))})
        out = {
            k: np.full((len(m.dates), 78, len(m.ids)), np.nan, np.float32) for k in ("low", "high")
        }
        for f in sorted(
            (config.DATA_DIR / "clean" / "intraday" / "trade_buckets" / "parts" / str(y)).glob(
                "*.parquet"
            )
        ):
            x = pl.scan_parquet(f).select("security_id", "session_date", "bucket", "low", "high")
            x = (
                x.filter(pl.col("bucket").is_between(0, 77))
                .collect()
                .join(di, on="session_date")
                .join(ji, on="security_id")
            )
            i = tuple(x[c].to_numpy() for c in ("d", "bucket", "j"))
            for k, v in out.items():
                v[i] = x[k].to_numpy()
        for k, v in out.items():
            np.save(TABLES / f"rest6_real_{y}_{k}.npy", v)
        print(y, "real prints:", round(float(np.isfinite(out["low"]).mean()), 3), flush=True)


@lru_cache(maxsize=2)
def _real(year):
    dates = np.asarray(RD.MP.load_year(year, ()).dates).astype("datetime64[D]")
    return dates, {
        k: np.load(TABLES / f"rest6_real_{year}_{k}.npy", mmap_mode="r") for k in ("low", "high")
    }


def real(D, d):
    """(78, N) lowest and highest price-eligible trade per bucket of session ``d``: bucket k is known at 5(k + 1)."""
    dates, x = _real(D.year)
    i = int(np.searchsorted(dates, D.dates[d].astype("datetime64[D]")))
    return np.asarray(x["low"][i], np.float64), np.asarray(x["high"][i], np.float64)


def back(px, vol, w):
    """(J, 391) volume-weighted price of the ``w`` minutes before each minute."""
    v = np.where(np.isfinite(px), vol, 0.0)
    z = np.zeros((len(px), 1))
    cv = np.hstack([z, np.cumsum(v, axis=1)])
    cp = np.hstack([z, np.cumsum(np.nan_to_num(px) * v, axis=1)])
    out = np.full(cv.shape, np.nan)
    out[:, w:] = ratio(cp[:, w:] - cp[:, :-w], cv[:, w:] - cv[:, :-w])
    return out


def last(px):
    """(J, 391) price of the last minute that traded before each minute."""
    i = np.maximum.accumulate(np.where(np.isfinite(px), np.arange(NM), -1), axis=1)
    out = np.full((len(px), NM + 1), np.nan)
    out[:, 1:] = np.where(i >= 0, np.take_along_axis(px, np.maximum(i, 0), axis=1), np.nan)
    return out


def tape(D, d, cols):
    """The minutes of session ``d``: columns ``cols`` (J, 390), and what is known before each minute (J, 391)."""
    m = D.m
    f = {k: np.asarray(m.data[k][d], np.float64)[cols] for k in ("px", "low", "high", "volume")}
    f["px"] = np.where(f["volume"] > 0, f["px"], np.nan)
    lo, hi = real(D, d)
    return SimpleNamespace(**f, last=last(f["px"]), rlow=lo[:, cols].T, rhigh=hi[:, cols].T)


def var(D, d, cols, resid=True):
    """(J, 391) running sum over the session of the normal variance per minute."""
    v = np.asarray((D.rvr if resid else D.rv)[d], np.float64)[:, cols].T / 5
    return np.hstack([np.zeros((len(cols), 1)), np.cumsum(np.repeat(v, 30, axis=1), axis=1)])


def quietly(f, *a, **kw):
    """``f`` without numpy's warnings about rows that are all NaN."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return f(*a, **kw)


def moved(p, ts, w):
    """Return of the ``w`` minutes before each of ``ts`` from last prices ``p``."""
    return ratio(p[:, ts], p[:, ts - w]) - 1


def sig(cv, ts, w):
    return np.sqrt(cv[:, ts] - cv[:, ts - w])


def news(D, d, ts, minutes=60, kinds=("story", "8-K")):
    """(N, T) a story or 8-K in the ``minutes`` up to each of ``ts`` (None: since the previous close)."""
    out = np.zeros((D.N, ts.size), bool)
    for k in kinds:
        q = D.news_keys[k]
        a, z = np.searchsorted(q, [d * D.N * RD.T_MUL, (d + 1) * D.N * RD.T_MUL])
        j, t = (q[a:z] // RD.T_MUL) - d * D.N, q[a:z] % RD.T_MUL - RD.T_OFF
        if minutes is not None:
            keep = t > ts[0] - minutes
            j, t = j[keep], t[keep]
        for a, b in zip(j, t, strict=True):
            out[a] |= (ts >= b) & (True if minutes is None else ts - minutes < b)
    return out


def jumps(p, cv, z=3.0, rest=30):
    """(391,) within ``rest`` minutes after a 5-minute move (on the 5-minute clock) of the fund with last prices
    ``p`` over ``z`` normal units: LL77's cancel."""
    out = np.zeros(NM + 1, bool)
    for g in range(10, NM, 5):
        a = p[g] / p[g - 5] - 1
        if np.isfinite(a) and abs(a) >= z * np.sqrt(cv[g] - cv[g - 5]):
            out[g : g + rest] = True
    return out


def cents(x, side):
    """Whole cents, away from the market: a buy down, a sell up."""
    return np.floor(x * 100 + 1e-6) / 100 if side > 0 else np.ceil(x * 100 - 1e-6) / 100


def tick_ok(D, d, cols, ts, price):
    """(J, T) one cent is less than the cost model's half-spread of the name in that half hour."""
    full = np.asarray(RD.MP.load_year(D.year, ()).dates).astype("datetime64[D]")
    hs = np.asarray(r3._hs(D.year)[int(np.searchsorted(full, D.dates[d].astype("datetime64[D]")))])
    with np.errstate(invalid="ignore", divide="ignore"):
        return 0.01 / price < hs[:, cols][np.minimum(ts // 30, 12)].T


def through(tp, i, m, side, lim, fill):
    """Whether an order of ``side`` at ``lim`` fills in minutes ``m`` of rows ``i``."""
    ext = np.where(side > 0, tp.low[i, m], tp.high[i, m])
    true = np.where(side > 0, tp.rlow[i, m // 5], tp.rhigh[i, m // 5])
    with np.errstate(invalid="ignore"):
        if fill == "touch":
            return (side * (lim - ext) > 1e-6 * lim) & (tp.volume[i, m] > 0)
        by = np.maximum(0.01, THROUGH * lim) - 1e-4
        ok = (side * (lim - ext) >= by) & (tp.volume[i, m] > 0)
        if fill == "bars":
            return ok
        ok &= side * (lim - true) >= by
        return ok & (side * (lim - tp.px[i, m]) > 0) if fill == "vwap" else ok


def exits(tp, i, m, side, target, fill="strict"):
    """Minute in which a resting exit at ``target`` fills after minute ``m`` (390: not)."""
    out = np.full(i.size, NM)
    k = np.arange(NM)
    for a in range(0, i.size, 20_000):
        q = slice(a, a + 20_000)
        up = side[q, None] > 0
        f = np.where(up, tp.high[i[q]], tp.low[i[q]])
        g = np.where(up, tp.rhigh[i[q]], tp.rlow[i[q]])[:, k // 5]
        s, tg = side[q, None], target[q, None]
        with np.errstate(invalid="ignore"):
            by = np.maximum(0.01, THROUGH * tg) - 1e-4 if fill != "touch" else 1e-6 * tg
            hit = (s * (f - tg) >= by) & (k > m[q, None])
            if fill not in ("touch", "bars"):
                hit &= s * (g - tg) >= by
        out[q] = np.where(hit.any(axis=1), hit.argmax(axis=1), NM)
    return out


def rest(D, d, tp, cols, ts, buy, sell, tbuy, tsell, on, sel=None, fill="strict", most=None,
         one="side", late=None, spy=False, **extra):  # fmt: skip
    """The day's trades from limits ``buy`` / ``sell`` and targets (J, T) at decision minutes ``ts``, where
    ``on`` (J, T), and per side ``sel`` = (buy, sell) masks. ``extra``: (J, T) or (J,) columns to carry; a pair of
    them is one for each side. ``late(i, n, side)``: a last condition on orders (i, n), costly, asked only where
    it matters. ``spy``: hedged with SPY at beta, 1.5 bp cheaper than the sector fund."""
    J, T = buy.shape
    rows = []
    for sd, lim, tgt, k in ((1, buy, tbuy, 0), (-1, sell, tsell, 1)):
        lim = cents(lim, sd)
        with np.errstate(invalid="ignore"):
            ok = on & (sd * (tp.last[:, ts] - lim) > 0) & (sd * (tgt - lim) > 0)
        if sel is not None:
            ok &= sel[k]
        with np.errstate(invalid="ignore"):  # only a minute that reached the limit can fill
            i, n = np.nonzero(ok & (sd * (lim - (tp.low if sd > 0 else tp.high)[:, ts + 1]) > 0))
        hit = through(tp, i, ts[n] + 1, sd, lim[i, n], fill)
        with np.errstate(invalid="ignore"):  # refused on arrival: the price has passed it
            hit &= sd * (tp.last[i, ts[n] + 1] - lim[i, n]) > 0
        i, n = i[hit], n[hit]
        if late is not None:
            q = late(i, n, sd)
            i, n = i[q], n[q]
        when = np.full(J, NM)
        np.minimum.at(when, i, ts[n] + 1)
        rows.append([sd, i, n, lim, tgt, ok, when])
    if one == "name":  # a fill on either side ends the name's day
        w = np.minimum(rows[0][6], rows[1][6])
        rows[0][6], rows[1][6] = w, w
    got = []
    for sd, i, n, lim, tgt, _, when in rows:
        f = ts[n] + 1 == when[i]
        got.append([np.full(f.sum(), sd), i[f], n[f], lim[i[f], n[f]], tgt[i[f], n[f]]])
    s, i, n, lim, tgt = (np.concatenate(q) for q in zip(*got, strict=True))
    x = exits(tp, i, ts[n] + 1, s, tgt, fill) if i.size else np.zeros(0, np.int64)
    if most is not None and i.size:
        keep, open_ = np.zeros(i.size, bool), []
        for q in np.lexsort((D.pre["rank"][d, cols[i]], ts[n])):
            m = ts[n[q]] + 1
            open_ = [e for e in open_ if e >= m]
            if len(open_) < most:
                keep[q] = True
                open_.append(x[q])
        s, i, n, lim, tgt, x = (q[keep] for q in (s, i, n, lim, tgt, x))
    if D.testing:  # every order that was sent, filled or not
        fm, fx = ts[n] + 1, x
        got = []
        for sd, _, _, lim, tgt, ok, when in rows:
            i, n = np.nonzero(ok & ((cols[:, None] * 7 + ts * 13 + d * 5 + sd) % THIN == 0))
            k = ts[n] <= when[i]
            if late is not None:
                k &= late(i, n, sd)
            if most is not None:
                busy = ((fm[:, None] < ts) & (fx[:, None] >= ts)).sum(axis=0)
                k &= busy[n] < most
            got.append([np.full(k.sum(), sd), i[k], n[k], lim[i[k], n[k]], tgt[i[k], n[k]]])
        s, i, n, lim, tgt = (np.concatenate(q) for q in zip(*got, strict=True))
    elif i.size:
        tgt = np.where(x < NM, tgt, np.nan)  # never traded through: the closing auction
    more = {}
    for k, v in extra.items():
        if isinstance(v, tuple):
            v = (
                np.where((s > 0)[:, None], v[0][i], v[1][i])
                if v[0].ndim > 1
                else np.where(s > 0, v[0][i], v[1][i])
            )
            more[k] = v[np.arange(i.size), n] if v.ndim > 1 else v
        else:
            more[k] = v[i, n] if v.ndim > 1 else v[i]
    j = cols[i]
    dd = np.full(i.size, d)
    beta = (
        np.nan_to_num(D.pre["beta" if spy else "beta_sec"][dd, j], nan=1.0)
        if i.size
        else np.zeros(0)
    )
    fund = np.full(i.size, "SPY", "U5") if spy else np.array(D.sector_names(dd, j), dtype="U5")
    return D.frame(dd, j, ts[n], s, limit=lim, target=tgt, expire=(ts[n] + 1).astype(float),
                   hedge=fund, beta=beta, **more)  # fmt: skip


def view(D, d, lo, top, start, stop, base=30):
    """What the standard order reads on session ``d`` at the decision minutes [start, stop): prices, fair
    value from the sector, unit. ``None`` on an early close."""
    if D.early[d]:
        return None
    cols = np.flatnonzero(D.top(top, lo)[d] & (D.sector[d] >= 0))
    if not cols.size:
        return None
    tp = tape(D, d, cols)
    names = np.array(sorted(D.etf.values()), np.int64)
    ep = tape(D, d, names)
    at = np.full(D.N, -1)
    at[names] = np.arange(names.size)
    ts = np.arange(start, stop)
    sec = at[D.sector[d, cols]]
    b = np.nan_to_num(D.pre["beta_sec"][d, cols], nan=1.0)[:, None]
    avg = back(tp.px, tp.volume, base)[:, ts]
    fund = ratio(ep.last[:, ts], back(ep.px, ep.volume, base)[:, ts]) - 1
    fair = avg * (1 + b * fund[sec])
    cv = var(D, d, cols)
    spy = at[D.etf["SPY"]]
    cs = var(D, d, names[[spy]], resid=False)
    return SimpleNamespace(D=D, d=d, cols=cols, tp=tp, ep=ep, at=at, ts=ts, sec=sec, beta=b, avg=avg, fund=fund,
                           fair=fair, cv=cv, unit=sig(cv, ts, base), spy=spy, cs=cs, sp=ep.last[[spy]],
                           stop=jumps(ep.last[spy], cs[0]), last=tp.last[:, ts])  # fmt: skip


def calm(v, minutes=60):
    """LL77's cancels: no story or 8-K on the name for an hour, no jump of SPY for 30 minutes."""
    return ~news(v.D, v.d, v.ts, minutes)[v.cols] & ~v.stop[v.ts]


def bands(D, make, lo=0, top=1000, start=30, stop=345, base=30):
    """``make(view)`` of every session, joined."""
    out = []
    for d in range(D.D):
        v = view(D, d, lo, top, start, stop, base)
        if v is not None:
            out.append(make(v))
    return X.join(D, [o for o in out if o is not None])


def fives(v):
    """5-minute buckets of the view's names: (78, J) start, low, high, end, normal deviation of the residual return,
    the residual return and the sector's part of it; bucket k is known at 5(k + 1)."""
    D, d, c = v.D, v.d, v.cols
    px, s = np.asarray(D.px[d], np.float64), D.sector[d, v.cols]
    lo, hi = (x[:, c] for x in real(D, d))  # the bars' own lows and highs hold stray prints
    start = np.vstack([np.full(c.size, np.nan), px[:-1, c]])
    e = np.vstack([np.full(c.size, np.nan), ratio(px[1:, s], px[:-1, s]) - 1])
    part = v.beta.T * e
    sd = np.sqrt(np.repeat(np.asarray(D.rvr[d], np.float64)[:, c], 6, axis=0))
    return SimpleNamespace(start=start, low=lo, high=hi, end=px[:, c], sd=sd, part=part,
                           res=ratio(px[:, c], start) - 1 - part)  # fmt: skip


def known(a, ts):
    """(J, T) the value of the bucket array ``a`` (78, J) last known at each of ``ts``."""
    return a[ts // 5 - 1].T


if __name__ == "__main__":
    build(range(int(sys.argv[1]), int(sys.argv[2]) + 1) if len(sys.argv) > 2 else range(2012, 2022))
