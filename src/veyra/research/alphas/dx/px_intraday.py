"""PX group, daily signals from intraday data (docs/daily_ideas/market_relations.md, section
M). Inputs: the ix caches of the tick-trade summary and 5-minute bar statistics (read only,
``alphas/ix/_ix_data``) and the PX bar pass (``_px_bars``, years 2011 to the panel's last
year). Every intraday-derived input is set to NaN after ``panel.DEV_END`` (``_is_only``), so
on a panel loaded past it (``panel.load(None)``) no sealed intraday value enters a signal.

- M1 ``slot_momentum``: the day split into five slots - overnight (previous close -> official
  open), 09:30-10:00, 10:00-15:30, 15:30-16:00 continuous (last trade at 15:30 -> last regular
  trade) and the closing auction (last regular trade -> official close). For each slot the
  t-statistic of its daily returns over the formation window (L-21 sessions, skipping the
  last 21). Score = mid-session (10:00-15:30) minus the late slots (15:30 -> close). Grid:
  L in {126, 252, 504}. The five single-slot signals at L = 252 are registered as
  diagnostics (``dx_slot_momentum_d_<slot>``), outside the grid.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research import panel as P
from veyra.research.alphas.base import alpha
from veyra.research.alphas.dx import _px_util as U


def _is_only(p, x: np.ndarray) -> np.ndarray:
    """x as float64 with every row after ``panel.DEV_END`` (the development end) set to NaN."""
    x = np.array(x, dtype=np.float64)
    x[p.dates > np.datetime64(P.DEV_END)] = np.nan
    return x


def _log(a) -> np.ndarray:
    a = np.asarray(a, dtype=np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(a > 0, np.log(np.where(a > 0, a, 1.0)), np.nan)


def _ix_tr(p, c, col: str) -> np.ndarray:
    from veyra.research.alphas.ix import _ix_data as X

    return c.get(f"px_ixtr_{col}", lambda: _is_only(p, X.trades(p, col)))


def _ix_bs(p, c, stat: str) -> np.ndarray:
    from veyra.research.alphas.ix import _ix_data as X

    return c.get(f"px_ixbs_{stat}", lambda: _is_only(p, X.bars(p, stat)))


# --------------------------------------------------------------------------- M1

M1_GRID = {"l126": 126, "l252": 252, "l504": 504}
SLOTS = ("on", "open", "mid", "late30", "auct")


def slot_returns(p, c) -> dict[str, np.ndarray]:
    def f(s):
        last1530 = _log(_ix_tr(p, c, "last_1530"))
        lastreg = _log(_ix_tr(p, c, "last_regular"))
        r30 = _ix_bs(p, c, "r_first30")
        lo = _log(p.open)
        out = {
            "on": _is_only(p, np.where(np.isfinite(r30), c.lr_on, np.nan)),
            "open": r30,
            "mid": last1530 - lo - r30,
            "late30": lastreg - last1530,
            "auct": _log(p.close) - lastreg,
        }
        return out[s]

    return {s: c.get(f"px_slot_{s}", lambda s=s: f(s)) for s in SLOTS}


def _tstat(x: np.ndarray, length: int, skip: int = 21) -> np.ndarray:
    w = length - skip
    mp = int(0.6 * w)
    m = ops.ts_mean(x, w, mp)
    sd = ops.ts_std(x, w, mp)
    n = ops.ts_sum(np.isfinite(x).astype(np.float64), w, 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        t = np.where(sd > 0, m / sd * np.sqrt(n), np.nan)
    return ops.delay(t, skip)


def slot_momentum(p, c, length: int) -> np.ndarray:
    s = slot_returns(p, c)
    late = s["late30"] + s["auct"]
    return _tstat(s["mid"], length) - _tstat(late, length)


U.grid("slot_momentum", "M1",
       "t-stat of 10:00-15:30 returns minus t-stat of 15:30->close returns over L-21 sessions, "
       "skipping 21 (slot momentum)", slot_momentum, M1_GRID, "l252", horizon="1-3m",
       param="L")  # fmt: skip

for _s in SLOTS:
    alpha(f"dx_slot_momentum_d_{_s}", "D", "M1",
          f"Diagnostic: t-stat of the {_s} slot's returns over 231 sessions, skipping 21",
          horizon="1-3m")(lambda p, c, s=_s: _tstat(slot_returns(p, c)[s], 252))  # fmt: skip


# --------------------------------------------------------------------------- bar-pass inputs


def _bar(p, c, name: str) -> np.ndarray:
    from veyra.research.alphas.dx import _px_bars as PB

    return PB.stat(p, c, name)


def _ratio(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(b > 0, a / b, np.nan)


# --------------------------------------------------------------------------- M2

M2_GRID = {"w32": 32, "w63": 63, "w126": 126}


def semibetas(p, c, w: int) -> tuple[np.ndarray, np.ndarray]:
    """(beta_N, beta_M-) over the last w sessions of 5-minute returns against SPY (to 15:30)."""
    mp = int(0.7 * w)
    mm = ops.ts_sum(_bar(p, c, "mm"), w, mp)
    bn = _ratio(ops.ts_sum(_bar(p, c, "nn"), w, mp), mm)
    bmm = _ratio(-ops.ts_sum(_bar(p, c, "pn"), w, mp), mm)
    return bn, bmm


def semibeta_spread(p, c, w: int) -> np.ndarray:
    bn, bmm = semibetas(p, c, w)
    return ops.cs_zscore(bn, c.univ) - ops.cs_zscore(bmm, c.univ)


U.grid("semibeta_spread", "M2",
       "z(beta_N) - z(beta_M-): realised semibetas of 5-minute returns on SPY (to 15:30) over "
       "W sessions (Bollerslev, Patton & Quaedvlieg 2022)", semibeta_spread, M2_GRID, "w63",
       horizon="1m", param="W")  # fmt: skip

# --------------------------------------------------------------------------- M4

M4_GRID = {"b21": 21, "b63": 63, "b126": 126}


def basket_excess(p, c, w: int) -> np.ndarray:
    """Today's excess basket component (beta_today - trailing beta) x the sector ETF's
    return, 5-minute buckets 1-71 (to 15:30); trailing beta over the w sessions before."""
    sxy, sxx, re = _bar(p, c, "sxy"), _bar(p, c, "sxx"), _bar(p, c, "re")
    mp = int(0.7 * w)
    b_tr = ops.delay(_ratio(ops.ts_sum(sxy, w, mp), ops.ts_sum(sxx, w, mp)), 1)
    b_d = _ratio(sxy, sxx)
    return (b_d - b_tr) * re


def basket_footprint_rev(p, c, w: int) -> np.ndarray:
    return -basket_excess(p, c, w)


U.grid("basket_footprint_rev", "M4",
       "Minus today's excess basket component: (today's 5-minute beta on the sector ETF - its "
       "trailing W-session beta) x the ETF's return to 15:30", basket_footprint_rev, M4_GRID,
       "b63", horizon="1-5d", param="beta window")  # fmt: skip

# --------------------------------------------------------------------------- M7

M7_GRID = {"w21": 21, "w63": 63, "w126": 126}


def jump_returns(p, c) -> dict[str, np.ndarray]:
    """Daily signed jump returns: intraday (5-minute buckets to 15:30, local bipower test)
    and overnight (previous close -> open beyond 4 SD of the previous 63 overnight returns)."""

    def f():
        jid = _bar(p, c, "jsum")
        on = c.lr_on
        sd = ops.delay(ops.ts_std(on, 63, 40), 1)
        jon = np.where(np.abs(on) > 4 * sd, on, 0.0)
        jon = np.where(np.isfinite(jid) & np.isfinite(sd), jon, np.nan)
        return {"id": jid, "on": jon}

    if "px_jumps" not in c._cache:
        c._cache["px_jumps"] = f()
    return c._cache["px_jumps"]


def _jump_drift(p, c, w: int, parts=("id", "on")) -> np.ndarray:
    j = jump_returns(p, c)
    x = sum(np.where(np.isfinite(j[k]), j[k], np.nan) for k in parts)
    s = ops.ts_sum(x, w, int(0.7 * w))
    return _ratio(s, c.vol63)


def jump_drift(p, c, w: int) -> np.ndarray:
    return _jump_drift(p, c, w)


U.grid("jump_drift", "M7",
       "Sum of signed jump returns (5-minute to 15:30 and overnight) over W sessions, over "
       "63-session volatility", jump_drift, M7_GRID, "w63", horizon="1-3m",
       param="W")  # fmt: skip

for _k in ("id", "on"):
    alpha(f"dx_jump_drift_d_{_k}", "D", "M7",
          f"Diagnostic: jump_drift with {_k} jumps only (W=63)",
          horizon="1-3m")(lambda p, c, k=_k: _jump_drift(p, c, 63, (k,)))  # fmt: skip

# --------------------------------------------------------------------------- M8

M8_GRID = {"l1": 1, "l3": 3, "l6": 6}


def auction_dislocation(p, c) -> np.ndarray:
    """Minus log(closing auction / 15:30-16:00 VWAP) times the auction's share of volume over
    its mean of the previous 63 sessions. Known after the close of t (use from t+1)."""

    def f():
        cap = _ix_tr(p, c, "close_auction_price")
        cap = np.where(np.isfinite(cap), cap, _is_only(p, p.close))
        d = -(_log(cap) - _log(_ix_tr(p, c, "vwap_last30")))
        sh = _ix_tr(p, c, "close_auction_share")
        norm = ops.delay(ops.ts_mean(sh, 63, 40), 1)
        wt = np.clip(_ratio(sh, norm), 0, 5)
        return np.where(np.abs(d) < 0.2, d, np.nan) * wt

    return c.get("px_auction_disl", f)


def auction_dislocation_lag(p, c, lags: int) -> np.ndarray:
    d = ops.delay(auction_dislocation(p, c), 1)
    return d if lags == 1 else ops.decay_linear(d, lags)


U.grid("auction_dislocation_lag", "M8",
       "Minus the closing-auction dislocation log(auction / last-30-minute VWAP) x relative "
       "auction share, sessions t-1..t-L linearly decayed (lagged one session)",
       auction_dislocation_lag, M8_GRID, "l3", horizon="2-5d", param="L")  # fmt: skip

# --------------------------------------------------------------------------- M3

M3_GRID = {"w126": 126, "w252": 252, "w504": 504}


def jump_beta(p, c, w: int) -> np.ndarray:
    """Beta of the stock's 5-minute returns on SPY's over SPY jump buckets (|r_m| > 2.5 local
    SD, to 15:30) in the last w sessions; Bollerslev, Li & Todorov (2016). The ordinary beta
    is neutralised by the evaluator."""
    sxy = ops.ts_sum(_bar(p, c, "sjxy"), w, int(0.7 * w))
    sxx = ops.ts_sum(_bar(p, c, "sjxx"), w, int(0.7 * w))
    b = _ratio(sxy, sxx)
    # too few SPY jump sessions in the window (fewer than 3) gives no estimate
    njd = ops.ts_sum((_bar(p, c, "sjxx") > 0).astype(np.float64), w, int(0.7 * w))
    return np.where(njd >= 3, b, np.nan)


U.grid("jump_overnight_beta", "M3",
       "Jump beta: 5-minute beta on SPY over SPY jump buckets (to 15:30) in the last W "
       "sessions", jump_beta, M3_GRID, "w252", horizon="1-3m", param="W")  # fmt: skip

# --------------------------------------------------------------------------- M5

M5_GRID = {"w3": 3, "w5": 5, "w10": 10}


def _retail_share_1530(p, c) -> np.ndarray:
    b = _ix_tr(p, c, "retail_buy_volume_1530")
    s = _ix_tr(p, c, "retail_sell_volume_1530")
    return _ratio(b + s, _ix_tr(p, c, "volume_1530"))


def _r_cc_1530(p, c) -> np.ndarray:
    """Previous close -> last trade before 15:30 (splits and dividends via r_on)."""
    return c.lr_on + _log(_ix_tr(p, c, "last_1530")) - _log(p.open)


def herding(p, c) -> np.ndarray:
    def f():
        sh = _retail_share_1530(p, c)
        mu = ops.delay(ops.ts_mean(sh, 63, 40), 1)
        sd = ops.delay(ops.ts_std(sh, 63, 40), 1)
        z = _ratio(sh - mu, sd)
        oib = _ix_tr(p, c, "retail_oib_1530")
        up = _r_cc_1530(p, c) > 0
        h = np.clip(z, -5, 5) * np.maximum(oib, 0) * up
        return np.where(np.isfinite(z) & np.isfinite(oib), h, np.nan)

    return c.get("px_herding", f)


def retail_herding_split(p, c, w: int) -> np.ndarray:
    return -ops.ts_sum(herding(p, c), w, max(1, (2 * w) // 3))


U.grid("retail_herding_split", "M5",
       "Minus the W-session sum of retail herding: z(retail share of volume vs 63-session "
       "norm) x positive retail imbalance x up day, all to 15:30", retail_herding_split,
       M5_GRID, "w5", horizon="1-4w", param="W")  # fmt: skip

# --------------------------------------------------------------------------- M6

M6_GRID = {"w32": 32, "w63": 63, "w126": 126}


def abs_retail_imbalance(p, c, w: int) -> np.ndarray:
    """Mean |retail order imbalance| (full session, known the next session) over w sessions
    ending at t-1; Barardehi, Bernhardt, Da & Warachka (2025)."""
    x = np.abs(_ix_tr(p, c, "retail_oib"))
    return ops.delay(ops.ts_mean(x, w, int(0.7 * w)), 1)


U.grid("abs_retail_imbalance", "M6",
       "Mean absolute retail order imbalance over W sessions (lagged a session): the "
       "institutional liquidity-cost premium", abs_retail_imbalance, M6_GRID, "w63",
       horizon="3-12m", param="W")  # fmt: skip

# --------------------------------------------------------------------------- M9

M9_GRID = {"s10": 10, "s21": 21, "s42": 42}


def hf_liquidity_shock(p, c, s: int) -> np.ndarray:
    """Minus (mean 5-minute price impact over the last s sessions / its mean over the 252
    before - 1); Bali, Peng, Shen & Tang (2014) with an intraday impact measure."""
    imp = _bar(p, c, "imp")
    short = ops.ts_mean(imp, s, int(0.7 * s))
    base = ops.delay(ops.ts_mean(imp, 252, 150), s)
    return -(_ratio(short, base) - 1.0)


U.grid("hf_liquidity_shock", "M9",
       "Minus the rise of 5-minute price impact (|r| on sqrt dollar volume, to 15:30): mean "
       "over S sessions / mean of the 252 before", hf_liquidity_shock, M9_GRID, "s21",
       horizon="1-6m", param="S")  # fmt: skip

# --------------------------------------------------------------------------- M11

M11_GRID = {"w5": 5, "w10": 10, "w20": 20}


def vwap_twap_accum(p, c, w: int) -> np.ndarray:
    return ops.ts_mean(_bar(p, c, "vtw"), w, max(2, int(0.7 * w)))


U.grid("vwap_twap_accum", "M11",
       "Mean of (VWAP - TWAP) / (high - low) to 15:30 over W sessions (volume concentrated at "
       "high prices = accumulation)", vwap_twap_accum, M11_GRID, "w10", horizon="1-2w",
       param="W")  # fmt: skip

# --------------------------------------------------------------------------- M12

M12_GRID = {"s1": 1, "s2": 2, "s4": 4}


def dark_inst_shock(p, c, s: int) -> np.ndarray:
    """Non-retail off-exchange share (TRF share minus sub-penny retail share, to 15:30): mean
    of the last s sessions minus the mean of the 63 before."""
    nr = _ix_tr(p, c, "trf_volume_share_1530") - _retail_share_1530(p, c)
    short = nr if s == 1 else ops.ts_mean(nr, s, max(1, (2 * s) // 3))
    return short - ops.delay(ops.ts_mean(nr, 63, 40), s)


U.grid("dark_inst_shock", "M12",
       "Jump in the non-retail TRF share of volume (to 15:30): S-session mean minus the "
       "63-session mean before", dark_inst_shock, M12_GRID, "s2", horizon="1-3d",
       param="S")  # fmt: skip

# --------------------------------------------------------------------------- M13

M13_GRID = {"k2": 2, "k4": 4, "k8": 8}


def quiet_range_run(p, c, k: int) -> np.ndarray:
    rng = _ix_bs(p, c, "range_cut")
    short = ops.ts_mean(rng, k, max(1, (2 * k) // 3))
    base = ops.delay(ops.ts_mean(rng, 63, 40), k)
    return -(_log(short) - _log(base))


U.grid("quiet_range_run", "M13",
       "Minus log of the mean 09:30-15:30 range over the last K sessions over its 63-session "
       "mean before (runs of compressed range)", quiet_range_run, M13_GRID, "k4",
       horizon="2-5d", param="K")  # fmt: skip
