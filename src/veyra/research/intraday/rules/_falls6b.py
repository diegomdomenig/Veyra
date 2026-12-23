"""Round 6, family "falls", second wave: what the four ideas of f457 share. Nothing here has a table of its own.

- :func:`rows`: day and column of a trades frame; :func:`hedged`: a frame of falls under the sector ETF, the own industry fund (XBI,
  XOP, as in ``_falls6.cut``), or own fund and IWM fitted jointly;
- :func:`bids`: F404's resting bids with a ruler, a hedge and a depth of choice, and :func:`chase`: the same names bought at market once
  the bid has been filled;
- :func:`tickets`: the in-session trades on calls and insider forms as they stand at 15:40."""

import numpy as np

from . import _calls6 as K
from . import _events as E
from ._falls6 import DRUGS, OIL, _touch, own, pl, slope
from .f404_locked_bid import _average, _cum, _heat

T = 370  # 15:40


def rows(D, x):
    """(d, j) of the rows of a trades frame."""
    at = {s: i for i, s in enumerate(D.ids)}
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    return d.astype(np.int64), np.array([at[s] for s in x["security_id"].to_list()], np.int64)


def fund(D, d, j):
    """The own industry fund of rows, its beta, and which rows have one: XBI or XOP at the name's own 60-session beta; the
    others keep their sector ETF at the usual beta."""
    s = np.asarray(D.sector[d, j], np.int64).copy()
    beta = np.nan_to_num(np.asarray(D.pre["beta_sec"][d, j], np.float64), nan=1.0)
    sic, has = D.pre["sic"][d, j], np.zeros(d.size, bool)
    for codes, etf in ((DRUGS, "XBI"), (OIL, "XOP")):
        i = np.flatnonzero(np.isin(sic, codes))
        if i.size:
            b = slope(D, d[i], j[i], D.etf[etf])
            i, b = i[np.isfinite(b)], b[np.isfinite(b)]
            s[i], beta[i], has[i] = D.etf[etf], b, True
    return s, beta, has


def two(D, d, j, a, b, w=60):
    """Betas of daily returns to the ETFs ``a`` (per row) and ``b`` fitted jointly over the ``w`` sessions before,
    with a constant, cut to -3 to 3 (NaN under half of them)."""
    y, p, q = (D.history(d, c, w, "ret") for c in (j, a, np.full(d.size, b)))
    ok = np.isfinite(y) & np.isfinite(p) & np.isfinite(q)
    n = np.maximum(ok.sum(axis=1), 1)

    def off(x):
        x = np.where(ok, x, 0.0)
        return np.where(ok, x - (x.sum(axis=1) / n)[:, None], 0.0)

    y, p, q = off(y), off(p), off(q)
    pp, qq, pq, py, qy = ((u * v).sum(axis=1) for u, v in ((p, p), (q, q), (p, q), (p, y), (q, y)))
    det = pp * qq - pq * pq
    with np.errstate(invalid="ignore", divide="ignore"):
        good = (ok.sum(axis=1) >= w // 2) & (det > 1e-6 * pp * qq)
        return tuple(
            np.where(good, np.clip(v / det, -3, 3), np.nan)
            for v in (py * qq - qy * pq, qy * pp - py * pq)
        )


def hedged(D, x, how="sector"):
    """``sector``, ``fund``, or one leg of the joint fit: ``joint`` (the own fund at its beta beside IWM) and ``iwm``."""
    x = own(D, lambda _: x)
    if how == "sector" or not x.height:
        return x
    d, j = rows(D, x)
    s, beta, has = fund(D, d, j)
    names = {i: n for n, i in D.etf.items()}
    if how == "fund":
        k = has
    else:
        k = s >= 0
        a, b = two(D, d, j, np.maximum(s, 0), D.etf["IWM"])
        a, b = np.where(np.isfinite(a), a, beta), np.where(np.isfinite(a), b, 0.0)
        beta = a if how == "joint" else b
        if how == "iwm":
            s = np.full(d.size, D.etf["IWM"])
    name = [names[c] if q else h for c, q, h in zip(s, k, x["hedge"].to_list(), strict=True)]
    return x.with_columns(pl.Series("hedge", name),
                          pl.Series("beta", np.where(k, beta, x["beta"].to_numpy())))  # fmt: skip


# --------------------------------------------------------------------------- CH-01


def _bids(D, ruler, k, k_own, first=0.915, last=345):
    """Every bid of F404's repair until the first fill: rows, minute, limit, which one fills, labels."""
    d, j, k0, _ = _touch(D, first, 0.90, 5, 389, 0, 0.0, None)
    q = ~D.pre["ssr_prev"][d, j].astype(bool) & (D.sector[d, j] >= 0)
    d, j, k0 = d[q], j[q], k0[q]
    s0, ref = D.sector[d, j], D.pre["ref"][d, j][:, None]
    b0 = np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0)
    s1, b1, has = fund(D, d, j)
    s, beta = (s0, b0) if ruler == "sector" else (s1, b1)
    lows = np.asarray(D.m.low[d, j], np.float64)

    def average(c):
        return _average(
            np.asarray(D.m.px[d, c], np.float64), np.asarray(D.m.volume[d, c], np.float64)
        )

    (fair, price), (base, now) = average(j), average(s)
    t = np.arange(390)
    c = _cum(np.repeat(np.nan_to_num(np.asarray(D.rvr[d, :, j], np.float64)), 30, axis=1) / 5)
    # the unit stays the old one under both rulers: only the fair value moves with another fund
    unit = np.sqrt(c[:, t] - c[:, np.maximum(t - 30, 0)]) * _heat(D, d, j, s0, b0)
    so_far = np.fmin.accumulate(lows, axis=1)
    so_far = np.concatenate([np.full((d.size, 1), np.nan), so_far[:, :-1]], axis=1)
    depth = np.where(has, k if k_own is None else k_own, k)[:, None]
    with np.errstate(invalid="ignore", divide="ignore"):
        limit = fair * (1 + beta[:, None] * (now / base - 1)) * (1 - depth * unit)
        limit = np.floor(limit * 100 + 1e-6) / 100
        on = (t >= k0[:, None] + 3) & (t <= last) & (limit > 0) & (price > limit)
        on &= (so_far <= first * ref) & (unit > 0)
        nxt = np.concatenate([lows[:, 1:], np.full((d.size, 1), np.nan)], axis=1)
        i, m = np.nonzero(on)
        news = D.news_count(d[i], j[i], None, m, kinds=("story", "8-K")) > 0
        on[i[news], m[news]] = False
        hit = on & (nxt < limit * (1 - 1e-6))
        # share of the stock's fall of the last 15 minutes, down to our bid, that its own fund explains
        i, m = np.nonzero(on)
        e = _average(
            np.asarray(D.m.px[d, s1], np.float64), np.asarray(D.m.volume[d, s1], np.float64)
        )[1]
        m0 = np.maximum(m - 15, 0)
        part = np.full(on.shape, np.nan)
        part[i, m] = b1[i] * (e[i, m] / e[i, m0] - 1) / (limit[i, m] / price[i, m0] - 1)
    done = np.where(hit.any(axis=1), hit.argmax(axis=1), 390)
    return d, j, k0, t, on, hit, done, limit, part, has


def bids(D, ruler="sector", k=1.5, k_own=None):
    """The first filled bid of a session (in the look-ahead test: all up to it). ``k_own``: the depth in drugs and oil."""
    d, j, k0, t, on, hit, done, limit, part, has = _bids(D, ruler, k, k_own)
    on = on & (t <= done[:, None] + 1) if D.testing else hit & (t == done[:, None])
    i, m = np.nonzero(on)
    return D.frame(d[i], j[i], m, np.ones(i.size), limit=limit[i, m], expire=(m + 1).astype(np.int32),
                   k0=k0[i], drug_oil=has[i], part=part[i, m], rk=D.pre["rank"][d[i], j[i]])  # fmt: skip


def chase(D, ruler="fund", k=1.5):
    """The names of these fills, bought at market from the minute after the fill."""
    d, j, k0, t, _, hit, done, _, part, has = _bids(D, ruler, k, None)
    i, m = np.nonzero(hit & (t == done[:, None]))
    return D.frame(d[i], j[i], m + 2, np.ones(i.size), k0=k0[i], drug_oil=has[i], part=part[i, m],
                   rk=D.pre["rank"][d[i], j[i]])  # fmt: skip


# --------------------------------------------------------------------------- BL-02


def _stands(D, d, j, s, c, wait):
    """At 15:40 the move since the last close is over one daily deviation our way, and two thirds of the call's
    first ``wait`` minutes still stand."""
    day = E.move(D, d, j, np.full(d.size, -1), np.full(d.size, T), unit="day")[1]
    r = E.move(D, d, j, c, c + wait)[0]
    now = E.move(D, d, j, c, np.full(d.size, T))[0]
    with np.errstate(invalid="ignore"):
        return (s * day > 1) & (s * now >= 2 / 3 * np.abs(r))


def tickets(D, who="call"):
    """The trades of EA-01 (``a``), EA-07 with TR-04's exit (``b``) and NW-01 (``c``) that are open at 15:40: one row per name, session
    and side, with flags and ``stay``. ``who`` = "early": the same with calls that were over by the open."""
    from .f429_form_in_session import filed
    from .f435_before_the_call import rest

    out = []

    def add(x, kind, stay):
        out.append(x.select("security_id", "session", pl.col("side").cast(pl.Int64), kind=pl.lit(kind),
                            word=pl.col("t").cast(pl.Int64)).with_columns(stay=pl.Series(stay, dtype=pl.Boolean)))  # fmt: skip

    x = K.first45(D, who=who, wait=30, day="with")
    if x.height:
        d, j = rows(D, x)
        add(
            x, "a", _stands(D, d, j, x["side"].to_numpy(), x["k_c"].to_numpy().astype(np.int64), 30)
        )
    x = rest(D, who=who, leave="call").filter(pl.col("exit_t") == 390)
    if x.height:
        d, j = rows(D, x)
        s, lim = x["side"].to_numpy(), x["limit"].to_numpy()[:, None]
        m = np.arange(390)
        live = (m > x["t"].to_numpy()[:, None]) & (m <= x["expire"].to_numpy()[:, None])
        with np.errstate(invalid="ignore"):
            hit = np.where(s[:, None] > 0, np.asarray(D.m.low[d, j]) < lim * (1 - 1e-6),
                           np.asarray(D.m.high[d, j]) > lim * (1 + 1e-6))  # fmt: skip
        k = (hit & live).any(axis=1)
        x, d, j, s = x.filter(pl.Series(k)), d[k], j[k], s[k]
        add(x, "b", _stands(D, d, j, s, x["k_c"].to_numpy().astype(np.int64), 45))
    if who == "call":
        x = filed(D)
        add(x, "c", np.ones(x.height, bool))
    if not out:
        return None
    return pl.concat(out)
