"""Shared pieces of the cross-asset, pair, style and analyst rules (F52-F78, F144-F156): rolling
fits on 5-minute ETF returns, scores against a series' own past, point-in-time statements, style
baskets, and trades with two legs."""

from __future__ import annotations

from datetime import date
from functools import lru_cache
from types import SimpleNamespace

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_data as RD

from . import demean, ratio

SEC = config.DATA_DIR / "clean" / "sec"
END = date(config.RESEARCH_END.year + 1, 1, 1)  # nothing from here on is read
NB = 78


def none(D):
    return D.frame([], [], 0, [])


def join(D, parts):
    parts = [p for p in parts if p.height]
    return pl.concat(parts, how="diagonal_relaxed") if parts else none(D)


def zpast(x, w=60, least=20):
    """``x`` (D, ...) less its mean over the previous ``w`` sessions, in their standard deviations."""
    y = np.asarray(x, np.float64).reshape(len(x), -1)
    m = RD._roll(y, w, least)
    v = RD._roll(y * y, w, least) - m * m
    with np.errstate(invalid="ignore", divide="ignore"):
        return ((y - m) / np.sqrt(np.maximum(v, 0))).reshape(np.shape(x))


def fwd(c):
    """Carry the last value of (S, 78, K) forward within the session."""
    c = np.array(c, np.float64)
    for k in range(1, c.shape[1]):
        c[:, k] = np.where(np.isfinite(c[:, k]), c[:, k], c[:, k - 1])
    return c


def roll_fit(y, X, w=60, off=0, least=20):
    """Least squares of ``y`` (S, K) on ``X`` (S, K, p) over the ``w`` sessions before each session
    from ``off`` on: coefficients (S - off, p) and the residual's standard deviation."""
    S, _, p = X.shape
    ok = np.isfinite(y) & np.isfinite(X).all(axis=2)
    a, b = np.where(ok[:, :, None], X, 0.0), np.where(ok, y, 0.0)
    i = np.arange(off, S)
    lo = np.maximum(i - w, 0)

    def span(v):
        c = np.concatenate([np.zeros((1, *v.shape[1:])), np.cumsum(v, axis=0)])
        return c[i] - c[lo]

    xx, xy = span(np.einsum("ski,skj->sij", a, a)), span(np.einsum("ski,sk->si", a, b))
    yy, n = span((b * b).sum(axis=1)), span(ok.sum(axis=1).astype(float))
    good = span(ok.any(axis=1).astype(float)) >= least
    tr = np.trace(xx, axis1=1, axis2=2)[:, None, None]
    m = xx + np.eye(p) * (1e-9 * tr + 1e-18)
    m[~good] = np.eye(p)
    beta = np.linalg.solve(m, xy[:, :, None])[:, :, 0]
    with np.errstate(invalid="ignore", divide="ignore"):
        sd = np.sqrt(np.maximum(yy - (beta * xy).sum(axis=1), 0) / n)
    beta[~good], sd[~good] = np.nan, np.nan
    return beta, sd


def fit(D, y, xs, w=60, h=6):
    """ETF ``y``'s return over ``h`` 5-minute buckets against those of ``xs``, coefficients from the
    previous ``w`` sessions. ``e`` (D, 78): the residual of the ``h`` buckets ending with each,
    ``sd`` its usual size, ``s`` their ratio, ``b`` the slopes, ``r`` (D, 78, 1 + p) the returns,
    ``z`` those over their own usual size, ``p`` prices. None when an ETF did not trade yet."""
    if any(q not in D.etf for q in (y, *xs)):
        return None
    c = [D.etf[q] for q in (y, *xs)]
    p = fwd(np.concatenate([RD._tail(D.year, "close", w)[:, :, c], np.asarray(D.b.close[:, :, c])]))
    r = np.full(p.shape, np.nan)
    r[:, h:] = p[:, h:] / p[:, :-h] - 1
    b, sd = roll_fit(r[:, :, 0], r[:, :, 1:], w, w)
    n = np.isfinite(r).sum(axis=1)
    own = np.sqrt(RD._roll(ratio(np.nansum(r**2, axis=1), n), w, 20)[w:])
    r = r[w:]
    e = r[:, :, 0] - (r[:, :, 1:] * b[:, None]).sum(axis=2)
    return SimpleNamespace(e=e, sd=sd, s=ratio(e, sd[:, None]), b=b, r=r,
                           z=ratio(r, own[:, None]), p=p[w:], h=h)  # fmt: skip


def spaced(on, rest, lo=30, hi=345):
    """The first of ``on`` (D, 78) between minutes ``lo`` and ``hi``, then none for ``rest`` minutes."""
    out, free = np.zeros(on.shape, bool), np.zeros(on.shape[0], np.int64)
    for k in range(on.shape[1]):
        t = 5 * (k + 1)
        if lo <= t <= hi:
            q = on[:, k] & (free <= t)
            out[q, k], free[q] = True, t + rest
    return out


def halved(f, d, k, cap=390):
    """Minute at which the residual of the window that ended with bucket ``k`` has come back by
    half, at most ``cap`` minutes after it (390: the close)."""
    a = f.p[d] / f.p[d, k - f.h][:, None] - 1
    e = a[:, :, 0] - (a[:, :, 1:] * f.b[d][:, None]).sum(axis=2)
    e0 = f.e[d, k]
    with np.errstate(invalid="ignore"):
        hit = (np.sign(e0)[:, None] * e <= np.abs(e0)[:, None] / 2) & (np.arange(NB) > k[:, None])
    t = np.where(hit.any(axis=1), 5 * (hit.argmax(axis=1) + 1), 390)
    return np.minimum(t, 5 * (k + 1) + cap).astype(float)


def etf(D, name, d, t, side, **cols):
    """Trades of one ETF."""
    d = np.asarray(d, np.int64)
    return D.frame(d, np.full(d.size, D.etf[name]), t, side, **cols)


def tag(n, name):
    return np.full(n, name, dtype="U5")


def signal(D, name, x, t, hedge=None, beta=None):
    """One trade a session of ETF ``name`` at minute ``t``, the sign of ``x`` (D,)."""
    if name not in D.etf:
        return none(D)
    x = np.nan_to_num(x)
    d = np.flatnonzero(x)
    c = {} if hedge is None else {"hedge": tag(d.size, hedge)}
    if beta is not None:
        c["beta"] = np.broadcast_to(np.asarray(beta, float), x.shape)[d]
    return etf(D, name, d, t if np.ndim(t) == 0 else np.asarray(t)[d], np.sign(x[d]), **c)


def group(D, x, t, plus, minus):
    """The ETFs ``plus`` against ``minus``, equal weights a side, the sign of ``x`` (D,)."""
    out = []
    for names, sg in ((plus, 1), (minus, -1)):
        have = [q for q in names if q in D.etf]
        for q in have:
            f = signal(D, q, sg * np.asarray(x), t)
            out.append(f.with_columns(weight=pl.lit(1.0 / len(have))))
    return join(D, out)


def net(D, d, j, t, w):
    """Trades from signed weights, those of one name and minute added up."""
    x = pl.DataFrame({"d": np.asarray(d, np.int64), "j": np.asarray(j, np.int64),
                      "t": np.broadcast_to(np.asarray(t, np.int64), np.shape(d)),
                      "w": np.asarray(w, float)})  # fmt: skip
    x = x.group_by("d", "j", "t").agg(pl.col("w").sort().sum()).filter(pl.col("w").abs() > 1e-9)
    x = x.sort("d", "t", "j")
    w = x["w"].to_numpy()
    return D.frame(x["d"].to_numpy(), x["j"].to_numpy(), x["t"].to_numpy(), np.sign(w),
                   weight=np.abs(w))  # fmt: skip


def quiet(D, d, j, t):
    return D.news_count(d, j, None, t) == 0


def spread(x, r):
    """(D,) mean of ``r`` (D, N) where ``x`` is 1 less where it is -1."""
    r = np.clip(r, -0.3, 0.3)
    ok = np.isfinite(r)

    def mean(m):
        m = m & ok
        n = m.sum(axis=1)
        return np.where(n >= 5, np.where(m, r, 0).sum(axis=1) / np.maximum(n, 1), np.nan)

    return mean(x == 1) - mean(x == -1)


# --------------------------------------------------------------------------- slow inputs


def past_sum(D, lo, hi, name="ret"):
    """(D, N) log return over the sessions ``hi`` to ``lo`` + 1 before each (at least two thirds)."""
    H = RD._history(D.year)
    y = np.log1p(np.clip(H[name].astype(np.float64), -0.95, None))
    s = np.searchsorted(H["dates"], D.dates)
    a, b = np.maximum(s - hi, 0), np.maximum(s - lo, 0)
    ok = np.isfinite(y)
    c = np.concatenate([np.zeros((1, y.shape[1])), np.cumsum(np.where(ok, y, 0), axis=0)])
    n = np.concatenate([np.zeros((1, y.shape[1])), np.cumsum(ok, axis=0)])
    return np.where(n[b] - n[a] >= (hi - lo) * 2 / 3, c[b] - c[a], np.nan)


@lru_cache(maxsize=1)
def ciks() -> pl.DataFrame:
    return pl.read_parquet(SEC / "security_ciks.parquet").select(
        "security_id", "cik", "first", "last"
    )


@lru_cache(maxsize=16)
def _statement(item: str) -> pl.DataFrame:
    for f in ("fundamentals", "fundamentals_ext"):
        x = pl.scan_parquet(SEC / f"{f}.parquet").filter(
            (pl.col("item") == item) & (pl.col("avail") < END)).select(
            "cik", "end", "value", "avail").collect()  # fmt: skip
        if x.height:
            break
    x = x.join(ciks(), on="cik").filter(
        pl.col("avail").is_between(pl.col("first") - pl.duration(days=400),
                                   pl.col("last") + pl.duration(days=100)))  # fmt: skip
    x = x.sort("security_id", "avail", "end")
    return x.filter(pl.col("end") >= pl.col("end").cum_max().over("security_id"))


def statement(D, item, stale=550):
    """(D, N) the latest reported value of ``item``, public the day before the session or earlier."""
    x = _statement(item).join(pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}),
                              on="security_id").sort("avail", "end")  # fmt: skip
    s = np.searchsorted(D.dates, x["avail"].to_numpy().astype(D.dates.dtype), side="right")
    k = s < D.D
    v, e = np.full((D.D, D.N), np.nan), np.full((D.D, D.N), np.nan)
    s, j = s[k], x["j"].to_numpy()[k]
    v[s, j] = x["value"].to_numpy()[k]
    e[s, j] = x["end"].to_numpy().astype("datetime64[D]").astype(float)[k]
    for d in range(1, D.D):
        m = ~np.isfinite(e[d])
        v[d, m], e[d, m] = v[d - 1, m], e[d - 1, m]
    today = D.dates.astype("datetime64[D]").astype(float)[:, None]
    with np.errstate(invalid="ignore"):
        return np.where(today - e <= stale, v, np.nan)


def styles(D, top=1000):
    """The style characteristics known before the session, less their sector's average: high is the
    side a long-short book buys."""
    key = f"_styles_{top}"
    if key not in D.__dict__:
        ok, cap = D.top(top), D.pre["mcap"]
        with np.errstate(invalid="ignore", divide="ignore"):
            x = {"momentum": past_sum(D, 21, 252), "value": statement(D, "equity") / cap,
                 "size": -np.log(cap), "beta": D.pre["beta"], "calm": -D.pre["sigma"],
                 "reversal": -past_sum(D, 0, 21), "week": -past_sum(D, 0, 5),
                 "quality": statement(D, "gross_profit_ttm") / statement(D, "assets")}  # fmt: skip
            op = statement(D, "op_income_ttm") / statement(D, "assets")
        x["quality"] = np.where(np.isfinite(x["quality"]), x["quality"], op)
        D.__dict__[key] = {k: demean(np.where(ok, v, np.nan), D.sector) for k, v in x.items()}
    return D.__dict__[key]


def daily_beta(D, y, w=120):
    """(D, N) slope of each name's daily residual returns on a daily series over the previous ``w``
    sessions; ``y`` maps ``ret`` of the history (dates, names) to the series (dates,)."""
    H = RD._history(D.year)
    e, f = H["resid"].astype(np.float64), y(H["ret"].astype(np.float64))[:, None]
    ok = np.isfinite(e) & np.isfinite(f)
    a = np.cumsum(np.where(ok, e * f, 0), axis=0)
    b = np.cumsum(np.where(ok, np.broadcast_to(f * f, e.shape), 0), axis=0)
    n = np.cumsum(ok, axis=0)
    s = np.searchsorted(H["dates"], D.dates) - 1
    lo = s - w

    def span(q):
        return q[s] - np.where(lo[:, None] >= 0, q[np.maximum(lo, 0)], 0)

    return np.where(span(n) >= w // 2, ratio(span(a), span(b)), np.nan)


def sic_in(D, *codes):
    """(D, N) names whose 4-digit SIC code is one of, or in the (first, last) ranges of, ``codes``."""
    s = D.pre["sic"]
    out = np.zeros(s.shape, bool)
    for c in codes:
        out |= (s >= c[0]) & (s <= c[1]) if isinstance(c, tuple) else s == c
    return out
