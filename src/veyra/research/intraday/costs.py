"""Trading-cost model for intraday trades: half-spread from the bars, square-root impact, fees.

**Half-spread.** The Abdi-Ranaldo (2017) estimator on consecutive minute bars (the products
stored by ``bars``), per name: pooled over the previous ``window`` sessions (sessions d-21 ..
d-1, so it is known before session d), times a time-of-day profile (the cross-sectional median
of each half hour's estimate over the name's daily level, pooled over the previous 63
sessions), floored at half a tick (half a cent over the previous close). It is in return units
(0.0002 = 2 bps). ``CostModel.spread_mult`` rescales it.

**Quote calibration** (``CostModel.spread_model="quote"``, the default; ``spread_table``). NBBO effective
half-spreads measured on 120 sampled sessions (``reports/intraday_spreads.md``) show the bar
estimate about right for the median name but about 21% low on average cost (2012-2019), mostly
through price (too high under $20, about 45% too low above $100) and the morning. The
log-linear fit on 2012-2019 (cost ratio 0.95 on 2020-21): ``log hs_bps = a[group] + b[half
hour] + 0.908 log est_bps - 0.216 log half_tick_bps + log 1.077``, with ``est`` the floored,
filled bar estimate and ``group`` the member's rank by ADV through the previous session. ETFs
keep the bar estimate, except SPY, QQQ, IWM and DIA at their measured values.

**Version 2** (``spread_model="quote2"``, 2026-12-20; intraday round 3). The same form refitted
on 144 sampled sessions of 2012-2023 measured for the whole top 2,000
(``reports/intraday_spreads_u2000.md``), with six liquidity groups (ranks 0-100, 100-300,
300-600, 600-1,000, 1,000-1,500, 1,500+) in place of four. Version 1 charges ranks 1,000-1,500
about 20% and ranks 1,500+ about 40% less than measured (cost ratio, mean predicted over mean
measured, 0.80 and 0.60 on 2012-2019). Version 2's cost ratio is 1.02-1.08 by group on
2012-2019 and 0.92-1.13 on 2020-2023 (0.94 overall); by year it runs from 0.90 (2022, 2023)
to 1.21 (2013). It matches the mean, so on 2012-2019 the median half hour is charged about 20%
more than measured. ``"quote"`` stays the default, so earlier results reproduce; round-3 tests
use ``"quote2"``.

**Impact.** ``impact_coef * sigma * sqrt(notional / ADV)``, the square-root law, with sigma the
daily return volatility (63 sessions) and ADV the average daily dollar volume (21 sessions),
both through the previous session.

**Auctions.** Trades at the opening or closing auction price pay ``auction_bps`` instead of
the half-spread and impact.

All costs are one-way; a round trip pays entry plus exit.
"""

from __future__ import annotations

import warnings
from dataclasses import dataclass

import numpy as np

from veyra.research import ops
from veyra.research import panel as P
from veyra.research.intraday import bars as B

HALF_TICK = 0.005


@dataclass(frozen=True)
class CostModel:
    spread_mult: float = 1.0
    spread_model: str = "quote"  # "quote" (NBBO-calibrated, default since 2026-12-13), "quote2"
    # (refitted on the top 2,000, 2026-12-20) or "bar"
    impact_coef: float = 0.5
    fee_bps: float = 0.2
    auction_bps: float = 1.0
    notional: float = 25_000.0  # dollars per trade (one side)
    max_participation: float = 0.1  # of the entry bucket's dollar volume

    def describe(self) -> str:
        src = {
            "bar": "bar estimate",
            "quote": "quote-calibrated",
            "quote2": "quote-calibrated v2",
        }.get(self.spread_model, self.spread_model)
        return (f"half-spread x{self.spread_mult:g} ({src}), impact {self.impact_coef:g}"
                f" sigma sqrt(${self.notional:,.0f} / ADV), fees {self.fee_bps:g} bp, auctions "
                f"{self.auction_bps:g} bp")  # fmt: skip


def _pooled(x: np.ndarray, window: int) -> np.ndarray:
    """Sum over the previous ``window`` sessions (rows d-window .. d-1) along axis 0."""
    c = np.cumsum(np.nan_to_num(x, nan=0.0), axis=0, dtype=np.float64)
    c = np.concatenate([np.zeros_like(c[:1]), c])
    D = x.shape[0]
    hi = np.arange(D)
    lo = np.maximum(hi - window, 0)
    return c[hi] - c[lo]


def half_spread(b: B.Bars, prev: B.Bars | None = None, window: int = 21,
                profile_window: int = 63) -> np.ndarray:  # fmt: skip
    """(D, 13, N) half-spread estimate per session, half hour and name, from sessions before
    d only. ``prev`` (the previous year, same or other columns) supplies the look-back for
    the first sessions of the year."""
    num = np.asarray(b.ar_num, dtype=np.float64)
    n = np.asarray(b.ar_n, dtype=np.float64)
    lead = 0
    if prev is not None:
        pos = {s: i for i, s in enumerate(prev.ids)}
        take = np.array([pos.get(s, -1) for s in b.ids])
        k = min(max(window, profile_window), prev.D)
        pn = np.zeros((k, B.NH, b.N))
        pc = np.zeros((k, B.NH, b.N))
        ok = take >= 0
        pn[:, :, ok] = np.asarray(prev.ar_num[-k:])[:, :, take[ok]]
        pc[:, :, ok] = np.asarray(prev.ar_n[-k:])[:, :, take[ok]]
        num, n, lead = np.concatenate([pn, num]), np.concatenate([pc, n]), k
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        # name level: all half hours pooled over the window
        lvl = np.sqrt(np.clip(_pooled(num.sum(1), window) / _pooled(n.sum(1), window), 0, None))
        # profile: per half hour over level, cross-sectional median, pooled longer
        hh = np.sqrt(np.clip(_pooled(num, profile_window) / _pooled(n, profile_window), 0, None))
        lvl_p = np.sqrt(np.clip(_pooled(num.sum(1), profile_window)
                                / _pooled(n.sum(1), profile_window), 0, None))  # fmt: skip
        prof = np.nanmedian(hh / lvl_p[:, None, :], axis=2)  # (D, 13)
        prof = np.where(np.isfinite(prof), prof, 1.0)
        out = lvl[:, None, :] * prof[:, :, None] / 2  # AR estimates the full spread
    return out[lead:].astype(np.float32)


def tick_floor(b: B.Bars) -> np.ndarray:
    """(D, N) half a tick over the previous session's last 5-minute close."""
    last = np.asarray(b.close[:, -1, :], dtype=np.float64)
    last = np.where(b.early[:, None], np.asarray(b.close[:, B.NB_EARLY - 1, :]), last)
    prev = np.vstack([np.full((1, b.N), np.nan), last[:-1]])
    with np.errstate(invalid="ignore", divide="ignore"):
        return HALF_TICK / prev


def daily_risk(p: P.Panel) -> tuple[np.ndarray, np.ndarray]:
    """(T, N_panel) daily volatility (63 sessions) and ADV in dollars (21 sessions), both
    through the previous session."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        sig = ops.delay(ops.ts_std(p.ret, 63, 20), 1)
    return sig, trailing_adv(p)


def trailing_adv(p: P.Panel) -> np.ndarray:
    """(T, N_panel) average daily dollar volume of the previous 21 sessions."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return ops.delay(ops.ts_mean(p.dv, 21, 5), 1)


def impact(sigma: np.ndarray, adv: np.ndarray, cm: CostModel) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        return cm.impact_coef * sigma * np.sqrt(cm.notional / adv)


# ---- quote calibration (reports/intraday_spreads.md; fitted on 2012-2019 effective spreads)
Q_GROUP_EDGES = np.array([100, 300, 600])  # liquidity rank among members (ADV through d-1)
Q_GROUP = np.array([-0.064, 0.105, 0.232, 0.402])
Q_HH = np.array([0, 0.129, 0.124, 0.081, 0.059, 0.041, 0.027, 0.020, 0.008, -0.034, -0.050,
                 -0.113, -0.264])  # fmt: skip
Q_EST, Q_TICK, Q_SMEAR = 0.908, -0.216, 1.077
Q_ETF_FIXED = {"SPY": 0.26e-4, "QQQ": 0.44e-4, "IWM": 0.44e-4, "DIA": 0.35e-4}


@dataclass(frozen=True)
class QuoteFit:
    """Coefficients of ``log hs_bps = group[g] + hh[h] + est log est_bps + tick log
    half_tick_bps + log smear`` (``hh[0]`` = 0)."""

    edges: np.ndarray
    group: np.ndarray
    hh: np.ndarray
    est: float
    tick: float
    smear: float


QUOTE_FITS = {
    "quote": QuoteFit(Q_GROUP_EDGES, Q_GROUP, Q_HH, Q_EST, Q_TICK, Q_SMEAR),
    # reports/intraday_spreads_u2000.md: fitted on members' half hours of 2012-2023
    "quote2": QuoteFit(
        np.array([100, 300, 600, 1000, 1500]),
        np.array([-0.012, 0.237, 0.402, 0.606, 0.846, 1.148]),
        np.array(
            [
                0,
                0.066,
                0.042,
                -0.010,
                -0.033,
                -0.038,
                -0.066,
                -0.077,
                -0.095,
                -0.116,
                -0.132,
                -0.194,
                -0.398,
            ]
        ),  # fmt: skip
        0.811,
        -0.253,
        1.121,
    ),
}
QUOTE_MODELS = tuple(QUOTE_FITS)


def calibrated(est: np.ndarray, floor: np.ndarray, rank: np.ndarray, hh: np.ndarray,
               model: str = "quote") -> np.ndarray:  # fmt: skip
    """Effective half-spread (return units) from the floored bar estimate ``est`` and half tick
    ``floor`` (return units), the liquidity rank (0 = most liquid) and the half hour, under the
    calibration ``model`` (``"quote"`` or ``"quote2"``)."""
    f = QUOTE_FITS[model]
    g = np.searchsorted(f.edges, rank, side="right")
    with np.errstate(invalid="ignore", divide="ignore"):
        log_bps = (f.group[g] + f.hh[hh] + f.est * np.log(est * 1e4)
                   + f.tick * np.log(floor * 1e4))  # fmt: skip
    return np.exp(log_bps) * f.smear / 1e4


def liquidity_rank(b: B.Bars, p: P.Panel, adv: np.ndarray | None = None) -> np.ndarray:
    """(D, N) rank of ADV (21 sessions through d-1) among that session's members, 0 = most
    liquid; non-members and names without ADV get a rank in the least liquid group. ``adv``:
    the panel's (T, N) ADV when already computed (``daily_risk(p)[1]``)."""
    if adv is None:
        adv = trailing_adv(p)
    mem = b.daily(p, p.member, False)
    return rank_of(mem, np.where(mem, b.daily(p, adv), np.nan))


def rank_of(member: np.ndarray, adv: np.ndarray) -> np.ndarray:
    """(D, N) liquidity rank from a (D, N) member mask and ADV in dollars (any trailing
    window known before the session), on the bars' grid: 0 = most liquid; non-members and
    names without ADV get 10**6. ``liquidity_rank`` without the daily panel."""
    a = np.where(member, adv, np.nan)
    order = np.argsort(np.argsort(-np.nan_to_num(a, nan=-np.inf), axis=1), axis=1)
    return np.where(member & np.isfinite(a), order, 10**6)


def spread_table(b: B.Bars, prev: B.Bars | None, p: P.Panel | None = None, model: str = "bar",
                 rank: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """(D, 13, N) half-spread table for the backtesters. ``bar``: the raw estimate (callers fill
    and floor it). ``quote`` / ``quote2``: filled, floored and calibrated (stocks, version 1 or
    2), ETFs as described above.
    The quote model needs the liquidity rank (D, N) on ``b``'s grid: ``rank`` (e.g. from
    :func:`rank_of`), else :func:`liquidity_rank` from the daily panel ``p``. Neither is needed
    for ``bar``."""
    if model != "bar" and model not in QUOTE_FITS:
        raise ValueError(f"spread_model must be 'bar' or one of {QUOTE_MODELS}, not {model!r}")
    hs = half_spread(b, prev)
    if model == "bar":
        return hs
    if rank is None:
        if p is None:
            raise ValueError("the quote model needs the liquidity rank or the daily panel")
        rank = liquidity_rank(b, p)
    elif rank.shape != (b.D, b.N):
        raise ValueError(f"rank shape {rank.shape} != {(b.D, b.N)}")
    hs = hs.astype(np.float64)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        fb = np.nanmedian(np.where(hs > 0, hs, np.nan), axis=2)
    fb = np.where(np.isfinite(fb), fb, 5e-4)
    floor = tick_floor(b)
    floor = np.where(np.isfinite(floor) & (floor > 0), floor, np.nanmedian(floor))
    est = np.where(np.isfinite(hs) & (hs > 0), hs, fb[:, :, None])
    est = np.fmax(est, floor[:, None, :])
    out = calibrated(est, floor[:, None, :], rank[:, None, :], np.arange(B.NH)[None, :, None],
                     model)  # fmt: skip
    for t, j in b.etf.items():
        out[:, :, j] = Q_ETF_FIXED.get(t, np.nan)
        if t not in Q_ETF_FIXED:
            out[:, :, j] = est[:, :, j]
    return out.astype(np.float32)
