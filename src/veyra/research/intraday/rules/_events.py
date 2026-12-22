"""What the event families share: when an event can be acted on, and how the name moved around it."""

import numpy as np
import polars as pl

PRE, NIGHT = -600, -810  # from 23:30: before the open; from 20:00 the evening before


def once(e: pl.DataFrame) -> pl.DataFrame:
    """The first event of a name in the session."""
    return e.sort("d", "t").unique(["d", "j"], keep="first", maintain_order=True)


def cols(e: pl.DataFrame, *names):
    return tuple(e[c].to_numpy() for c in names)


def session(e: pl.DataFrame, wait: int = 5, lo: int = 10, hi: int = 330) -> pl.DataFrame:
    """Events of the session with ``t0``, the last bucket end before them (0: the open), and
    ``t1``, the first at least ``wait`` minutes after: the moment to decide."""
    return e.filter(pl.col("t").is_between(lo, hi)).with_columns(
        t0=(pl.col("t") - 1) // 5 * 5, t1=-(-(pl.col("t") + wait) // 5) * 5
    )


def move(D, d, j, t0, t1, to="sector", unit="time"):
    """Residual return of rows (d, j) from ``t0`` (negative: the previous close) to ``t1``, the same
    over its normal volatility (``unit``: ``time`` of that stretch, ``day`` of a session), and
    volume over normal of the regular minutes in it."""
    d, j = np.asarray(d, np.int64), np.asarray(j, np.int64)
    t0, t1 = (np.broadcast_to(np.asarray(x, np.int64), d.shape) for x in (t0, t1))
    if d.size and ((t0 % 5 * (t0 >= 0)).any() or (t1 % 5).any() or t1.min() < 5):
        raise ValueError("t0 and t1 must be multiples of 5")
    night, k0, k1 = t0 < 0, np.maximum(t0, 0) // 5, t1 // 5

    def ret(c):
        p = D.px[d, k1 - 1, c].astype(np.float64)
        first = np.where(D.at_open["open_t"][d, c] <= t1, D.at_open["open"][d, c], np.nan)
        base = np.where(k0 > 0, D.px[d, np.maximum(k0, 1) - 1, c].astype(np.float64), first)
        dps = D.pre["dps"][d, c]
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(night, (p + dps) / (D.pre["pc"][d, c] + dps), p / base) - 1

    r, spy, s = ret(j), np.full(d.shape, D.etf["SPY"]), D.sector[d, j]
    e = r - np.nan_to_num(D.pre["beta"][d, j], nan=1.0) * ret(spy)
    if to == "sector":
        y = r - np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0) * ret(np.maximum(s, 0))
        e = np.where((s >= 0) & np.isfinite(y), y, e)
    if unit == "day":
        u = D.pre["sigma"][d, j]
    else:
        h = 6 * np.arange(13)
        n = np.clip(np.minimum(k1[:, None], h + 6) - np.maximum(k0[:, None], h), 0, None)
        u = np.where(n > 0, n * np.asarray(D.rvr[d, :, j], np.float64), 0).sum(axis=1)
        u = np.sqrt(u + np.where(night, D.pre["sig_on"][d, j] ** 2, 0))
    b = np.arange(78)
    use = (b >= k0[:, None]) & (b < k1[:, None])
    v, p, m = (np.asarray(x[d, :, j]) for x in (D.b.volume, D.b.vwap, D.dv20))
    with np.errstate(invalid="ignore", divide="ignore"):
        rv = np.nansum(np.where(use, v * p, 0), axis=1) / np.nansum(np.where(use, m, 0), axis=1)
        return e, e / u, rv


def premarket(D, frm=0):
    """(D, N) last price between 04:00 (5-minute bucket ``frm`` from there) and 09:25."""
    key = f"_pm_{frm}"
    if key not in D.__dict__:
        x = D.m.ext_close[:, :, :65]
        last = np.full(x.shape[:2], np.nan)
        for k in range(frm, 65):
            a = np.asarray(x[:, :, k])
            last = np.where(np.isfinite(a), a, last)
        D.__dict__[key] = last
    return D.__dict__[key]


def gap_seen(D, to="sector", frm=0):
    """(D, N) the residual gap to expect at 09:25, from the last pre-market price; and over its
    normal night."""
    with np.errstate(invalid="ignore", divide="ignore"):
        g = D.resid(premarket(D, frm) / D.pre["pc"] - 1, to)
        return g, g / D.pre["sig_on"]


def member(D, d, j, top=2000, lo=0):
    return D.top(top, lo)[d, j]


def mask(D, e: pl.DataFrame):
    """(D, N) which name-sessions have an event."""
    x = np.zeros((D.D, D.N), bool)
    x[e["d"].to_numpy(), e["j"].to_numpy()] = True
    return x


def releases(D, when="any"):
    """Results out before 09:25: ``pre`` (the same morning), ``post`` (after the last close)."""
    e = once(D.events("release")).filter(pl.col("t") <= -5)
    if when != "any":
        e = e.filter(pl.col("t") >= PRE if when == "pre" else pl.col("t") < PRE)
    return e


def lately(x: np.ndarray, k: int) -> np.ndarray:
    """(D, N) an event in the previous ``k`` sessions (not this one)."""
    c = np.concatenate([np.zeros((1, x.shape[1])), np.cumsum(x, axis=0)])
    i = np.arange(x.shape[0])
    return c[i] - c[np.maximum(i - k, 0)] > 0


def spill(D, d, j, react, kind="tnic3", k=10):
    """Moves ``react`` of names (d, j) carried to their neighbours: d, neighbour, the average over
    the sources of beta x move (sources with a negative beta left out)."""
    r, o, _ = D.linked(d, j, kind, k)
    if not r.size:
        return r, r, np.zeros(0)
    want = D.pair_beta(d[r], o, j[r]) * react[r]
    ok = np.isfinite(want) & (want * react[r] > 0)
    x = pl.DataFrame({"d": d[r][ok], "j": o[ok], "w": want[ok]})
    x = x.group_by("d", "j").agg(pl.col("w").mean()).sort("d", "j")
    return cols(x, "d", "j", "w")


def own_news(D, d, j, t, kinds=("story", "8-K", "release", "rating", "offering", "13D")):
    """Rows (d, j) with an event of their own since the previous close, up to ``t``. Unlike
    ``D.news_count``, which counts every article, a mention in a movers list is none."""
    key = f"_own_{kinds}"
    if key not in D.__dict__:
        e = D.events(*kinds)
        k = (e["d"].to_numpy() * D.N + e["j"].to_numpy()) * 10_000 + 8_000 + e["t"].to_numpy()
        D.__dict__[key] = np.sort(k)
    k = D.__dict__[key]
    cell = (np.asarray(d, np.int64) * D.N + np.asarray(j)) * 10_000
    return np.searchsorted(k, cell + 8_000 + np.asarray(t) + 1) > np.searchsorted(k, cell)
