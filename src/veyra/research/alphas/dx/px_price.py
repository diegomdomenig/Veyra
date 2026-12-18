"""PX group, price paths and tails from daily data (docs/daily_ideas/market_relations.md,
sections P and V).

- V1 ``left_tail_mom``: the expected shortfall of the stock's daily log returns, the mean of
  the worst 5% over the last W sessions (more negative = fatter left tail = sell);
  Atilgan, Bali, Demirtas & Gunaydin (2020). Volatility is neutralised by the evaluator.
  Grid: W in {126, 252, 504}.
- P2 ``vshape_overhang``: An (2016). Holders' cost basis from turnover-decayed weights: the
  share of today's holders who bought at session s is V_s prod_{s<u<=t}(1 - V_u), V = daily
  share turnover (dollar volume / point-in-time market cap, clipped to [0, 0.5]; a missing
  value takes the session's cross-sectional median), normalised over the window. Purchase
  price = that session's VWAP (total-return adjusted). Gain overhang = sum w (P - R)/P over
  lots with R <= P, loss overhang the same over R > P (negative). Score = gain - 0.2 x loss
  (both large gains and large losses predict higher returns). Computed every 5 sessions and
  carried forward. Grid: window in {252, 630, 935} sessions (1, 2.5 and 3.7 years). The
  paper's 5-year window (the old w1260 cell) does not fit the 4-year look-back cap (decision
  12): a score carried 4 sessions reads its window, and the turnover of the window's first
  lot reads a market cap carried up to 70 sessions, so the window is at most
  1,008 - 4 - 70 + 1 = 935 sessions.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _px_util as U

# --------------------------------------------------------------------------- V1

V1_GRID = {"w126": 126, "w252": 252, "w504": 504}


def rolling_low_mean(x: np.ndarray, w: int, q: float, start: int = 0,
                     block: int = 16) -> np.ndarray:  # fmt: skip
    """Mean of the worst ceil(q w) finite values among the last w rows (at least w/2 finite),
    rows from ``start`` on. Row blocks bound memory."""
    k = max(1, int(np.ceil(q * w)))
    T, N = x.shape
    out = np.full((T, N), np.nan)
    xx = np.where(np.isfinite(x), x, np.inf)
    cnt = ops.ts_sum(np.isfinite(x).astype(np.float64), w, 1)
    for a in range(max(start, w - 1), T, block):
        b = min(a + block, T)
        lo = a - w + 1
        v = np.lib.stride_tricks.sliding_window_view(xx[lo:b], w, axis=0)  # (b-a, N, w)
        part = np.partition(v, k - 1, axis=2)[:, :, :k]
        with np.errstate(invalid="ignore"):
            out[a:b] = np.where(np.isfinite(part), part, np.nan).mean(axis=2)
    out[cnt < w // 2] = np.nan
    return out


def left_tail_mom(p, c, w: int) -> np.ndarray:
    return rolling_low_mean(c.lr, w, 0.05, start=max(c.start_row - 5, 0))


U.grid("left_tail_mom", "V1",
       "Expected shortfall (mean of the worst 5% daily log returns) over the last W sessions "
       "(left-tail momentum)", left_tail_mom, V1_GRID, "w252", horizon="1m",
       param="W")  # fmt: skip

# --------------------------------------------------------------------------- P2

# at most 935: the window, the 4-session carry and the 70-session market-cap fill fit in the
# 1,008 sessions of decision 12 (was w1260)
P2_GRID = {"w252": 252, "w630": 630, "w935": 935}
P2_LOSS_WEIGHT = 0.2
P2_EVERY = 5


def turnover(p, c) -> np.ndarray:
    def f():
        mc = ops.ffill(np.asarray(c.fund("mcap"), dtype=np.float64), 70)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(mc > 0, p.dv / mc, np.nan)
        v = np.clip(v, 0.0, 0.5)
        with np.errstate(invalid="ignore"):
            import warnings

            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                med = np.nanmedian(np.where(p.member, v, np.nan), axis=1)
        has_bar = np.isfinite(p.ret)
        v = np.where(np.isfinite(v), v, med[:, None])
        return np.where(has_bar, v, 0.0)  # no bar: no trading that session

    return c.get("px_turnover", f)


def overhang(logp: np.ndarray, logr: np.ndarray, V: np.ndarray, w: int,
             rows: np.ndarray) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(gain, loss) overhang at the given rows. logp (T, N) log total-return index, logr (T, N)
    log purchase price on the same scale, V (T, N) turnover in [0, 0.5]."""
    cl = np.cumsum(np.log1p(-V), axis=0)  # log prod_{u<=t} (1 - V_u)
    gain = np.full((len(rows), V.shape[1]), np.nan)
    loss = np.full_like(gain, np.nan)
    for i, t in enumerate(rows):
        lo = max(t - w + 1, 0)
        surv = np.exp(cl[t] - cl[lo : t + 1])  # prod_{s<u<=t} (1 - V_u)
        wt = V[lo : t + 1] * surv
        g = 1.0 - np.exp(logr[lo : t + 1] - logp[t])  # (P_t - R_s) / P_t
        ok = np.isfinite(g) & np.isfinite(wt)
        wt = np.where(ok, wt, 0.0)
        tot = wt.sum(axis=0)
        g = np.where(ok, g, 0.0)
        with np.errstate(invalid="ignore", divide="ignore"):
            gain[i] = (wt * np.maximum(g, 0)).sum(axis=0) / tot
            loss[i] = (wt * np.minimum(g, 0)).sum(axis=0) / tot
        bad = (ok.sum(axis=0) < w // 2) | ~np.isfinite(logp[t]) | (tot <= 0)
        gain[i, bad] = np.nan
        loss[i, bad] = np.nan
    return gain, loss


def vshape_overhang(p, c, w: int) -> np.ndarray:
    V = turnover(p, c)
    logp = np.asarray(p.logp, dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        adj = np.log(np.asarray(p.vwap, np.float64) / np.asarray(p.close, np.float64))
    adj = np.where(np.isfinite(adj) & (np.abs(adj) < 0.2), adj, 0.0)
    logr = logp + adj
    start = max(c.start_row - P2_EVERY, w)
    rows = np.arange(start, p.T, P2_EVERY)
    gain, loss = overhang(logp, logr, V, w, rows)
    out = np.full((p.T, p.N), np.nan)
    out[rows] = gain - P2_LOSS_WEIGHT * loss
    return ops.ffill(out, P2_EVERY - 1)


U.grid("vshape_overhang", "P2",
       "V-shaped disposition: turnover-weighted unrealised gain overhang minus 0.2 x loss "
       "overhang (cost basis at past VWAPs)", vshape_overhang, P2_GRID, "w630",
       horizon="1m", param="window")  # fmt: skip

# --------------------------------------------------------------------------- P1

P1_GRID = {"l100": 100, "l200": 200, "l400": 400}  # long average; the short one is L / 10


def ma_distance(p, c, long: int) -> np.ndarray:
    """log(MA_{L/10} / MA_L) of the total-return price index over 252-session volatility
    (Avramov, Kaplanski & Subrahmanyam 2021)."""
    lp = np.asarray(p.logp, dtype=np.float64)
    # divide each column by its first value (a constant: the ratio of averages is unchanged)
    first = lp[np.argmax(np.isfinite(lp), axis=0), np.arange(lp.shape[1])]
    P = np.exp(lp - np.nan_to_num(first)[None, :])
    ms = ops.ts_mean(P, long // 10, max(2, int(0.8 * long // 10)))
    ml = ops.ts_mean(P, long, int(0.8 * long))
    with np.errstate(invalid="ignore", divide="ignore"):
        d = np.log(ms / ml)
    return d / ops.ts_std(c.lr, 252, 200)


U.grid("ma_distance", "P1",
       "log(short / long moving average of the total-return index), short = long / 10, over "
       "252-session volatility", ma_distance, P1_GRID, "l200", horizon="1-3m",
       param="long MA")  # fmt: skip

# --------------------------------------------------------------------------- P3

P3_GRID = {"l126": 126, "l252": 252, "l504": 504}
P3_Z = 0.43  # top third of a normal: log dollar volume above its trailing mean + 0.43 SD


def info_day_momentum(p, c, length: int) -> np.ndarray:
    """Sum of log returns on high-volume days minus the sum on the other days, over sessions
    t-length+1 .. t-21, over 252-session volatility. A high-volume day: log dollar volume
    above its own previous-252-session mean by more than 0.43 SD (about the top third)."""
    with np.errstate(invalid="ignore", divide="ignore"):
        ldv = np.where(p.dv > 0, np.log(p.dv), np.nan)
    mu = ops.delay(ops.ts_mean(ldv, 252, 120), 1)
    sd = ops.delay(ops.ts_std(ldv, 252, 120), 1)
    hi = ldv > mu + P3_Z * sd
    ok = np.isfinite(mu) & np.isfinite(sd) & np.isfinite(c.lr)
    info = np.where(ok, np.where(hi, c.lr, 0.0), np.nan)
    quiet = np.where(ok, np.where(hi, 0.0, c.lr), np.nan)
    w = length - 21
    s = ops.delay(ops.ts_sum(info, w, int(0.8 * w)) - ops.ts_sum(quiet, w, int(0.8 * w)), 21)
    return s / ops.ts_std(c.lr, 252, 200)


U.grid("info_day_momentum", "P3",
       "Momentum of high-volume days minus momentum of the other days (L-1 months, skip 1), "
       "over volatility", info_day_momentum, P3_GRID, "l252", horizon="1-3m",
       param="L")  # fmt: skip

# --------------------------------------------------------------------------- P4

P4_GRID = {"h5": 5, "h10": 10, "h21": 21}


def _trailing_ext(x: np.ndarray, w: int, fn: str) -> np.ndarray:
    """Rolling max/min over the last w rows (NaN skipped; NaN if none), low memory."""
    from scipy.ndimage import maximum_filter1d, minimum_filter1d

    if fn == "max":
        v = np.where(np.isfinite(x), x, -np.inf)
        out = maximum_filter1d(v, w, axis=0, origin=(w - 1) // 2, mode="nearest")
    else:
        v = np.where(np.isfinite(x), x, np.inf)
        out = minimum_filter1d(v, w, axis=0, origin=(w - 1) // 2, mode="nearest")
    out = np.where(np.isfinite(out), out, np.nan)
    out[: w - 1] = np.nan
    return out


def hi52_events(p, c) -> np.ndarray:
    """(T, N) count of first crosses of the prior 252-session high or low on volume above
    1.5x its 63-session mean, after at least 21 sessions without a cross of that side."""

    def f():
        lp = np.asarray(p.logp, dtype=np.float64)
        hi = ops.delay(_trailing_ext(lp, 252, "max"), 1)
        lo = ops.delay(_trailing_ext(lp, 252, "min"), 1)
        nh = (lp > hi).astype(np.float64)
        nl = (lp < lo).astype(np.float64)
        vol_ok = p.dv > 1.5 * ops.delay(ops.ts_mean(p.dv, 63, 40), 1)
        fh = (nh > 0) & (ops.delay(ops.ts_sum(nh, 21, 1), 1) == 0) & vol_ok
        fl = (nl > 0) & (ops.delay(ops.ts_sum(nl, 21, 1), 1) == 0) & vol_ok
        ev = fh.astype(np.float64) + fl.astype(np.float64)
        return np.where(np.isfinite(hi) & np.isfinite(lp), ev, np.nan)

    return c.get("px_hi52_events", f)


def hi52_cross_event(p, c, h: int) -> np.ndarray:
    return ops.ts_sum(hi52_events(p, c), h, 1)


U.grid("hi52_cross_event", "P4",
       "Held H sessions after a first cross of the 52-week high or low on 1.5x volume (both "
       "long; Huddart, Lang & Yetman 2009)", hi52_cross_event, P4_GRID, "h10",
       horizon="1-4w", param="H")  # fmt: skip

# --------------------------------------------------------------------------- P5

P5_GRID = {"h10": 10, "h21": 21, "h42": 42}


def gap_events(p, c) -> np.ndarray:
    """Per session: z(overnight gap to the opening auction) x share of the gap not filled by
    the close x dollar volume over its 63-session mean."""

    def f():
        from veyra.research.alphas.dx.px_intraday import _is_only, _ix_tr, _log

        oa = _ix_tr(p, c, "open_auction_price")
        oa = np.where(np.isfinite(oa) & (oa > 0), oa, _is_only(p, p.open))
        gap = c.lr_on + _log(oa) - _log(p.open)
        rid = _log(p.close) - _log(oa)
        sd = ops.delay(ops.ts_std(gap, 63, 40), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            z = np.clip(gap / sd, -10, 10)
            fill = np.clip(-rid / gap, 0.0, 1.0)
            ab = np.clip(p.dv / ops.delay(ops.ts_mean(p.dv, 63, 40), 1), 0, 10)
        fill = np.where(gap != 0, fill, 1.0)
        return z * (1.0 - fill) * ab

    return c.get("px_gap_events", f)


def unfilled_gap_drift(p, c, h: int) -> np.ndarray:
    return ops.decay_linear(gap_events(p, c), h)


U.grid("unfilled_gap_drift", "P5",
       "Linearly decayed H-session mean of z(overnight gap) x unfilled share x abnormal dollar "
       "volume", unfilled_gap_drift, P5_GRID, "h21", horizon="1-4w", param="H")  # fmt: skip

# --------------------------------------------------------------------------- P8

P8_GRID = {"w10": 10, "w21": 21, "w42": 42}
P8_THETA, P8_DELTA = 0.1, 0.7


def salience(r: np.ndarray, m: np.ndarray, w: int, start: int = 0,
             block: int = 128) -> np.ndarray:  # fmt: skip
    """Cosemans & Frehen (2021) salience-theory value over the last w rows: the covariance
    across days of the salience weights with the stock's returns. Salience of day s:
    |r_s - m_s| / (|r_s| + |m_s| + theta); weight delta^rank (rank 1 = most salient day),
    normalised to mean 1 over the window. r (T, N) simple returns, m (T,) market. NaN when a
    day in the window is missing."""
    T, N = r.shape
    out = np.full((T, N), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        sal = np.abs(r - m[:, None]) / (np.abs(r) + np.abs(m)[:, None] + P8_THETA)
    for a in range(max(start, w - 1), T, block):
        b = min(a + block, T)
        lo = a - w + 1
        sv = np.lib.stride_tricks.sliding_window_view(sal[lo:b], w, axis=0)  # (B, N, w)
        rv = np.lib.stride_tricks.sliding_window_view(r[lo:b], w, axis=0)
        order = np.argsort(-np.where(np.isfinite(sv), sv, -np.inf), axis=2, kind="stable")
        rank = np.empty_like(order)
        np.put_along_axis(rank, order, np.arange(1, w + 1)[None, None, :], axis=2)
        wt = P8_DELTA**rank
        wt = wt / wt.mean(axis=2, keepdims=True)
        st = (wt * rv).mean(axis=2) - rv.mean(axis=2)
        out[a:b] = np.where(np.isfinite(sv).all(axis=2), st, np.nan)
    return out


def salience_tk(p, c, w: int) -> np.ndarray:
    return -salience(np.asarray(p.ret, dtype=np.float64), np.asarray(c.mkt, float), w,
                     start=max(c.start_row - 5, 0))  # fmt: skip


U.grid("salience_tk", "P8",
       "Minus the salience-theory value (covariance of salience weights with daily returns) "
       "over W sessions", salience_tk, P8_GRID, "w21", horizon="1m", param="W")  # fmt: skip
