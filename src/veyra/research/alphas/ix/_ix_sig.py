"""Raw signal builders for the ``ix`` alphas: daily scores from intraday and tick data.

Every builder is ``f(p, ctx) -> (T, N)`` with larger = buy, using rows up to t only. Inputs
come from ``_ix_data`` (trade summary, minute-bar daily features, 5-minute bar statistics).
``SIGNALS`` maps a screen name to its builder; the alpha modules register the kept ones.

Naming: ``_1530`` = uses only data public by 15:30 (12:30 on early closes); otherwise the
whole session through 16:00 (and the closing auction where noted).
"""

from __future__ import annotations

import warnings
from collections.abc import Callable

import numpy as np

from veyra.research import ops
from veyra.research.alphas.ix import _ix_data as X

Sig = Callable[..., np.ndarray]
SIGNALS: dict[str, Sig] = {}


def sig(name: str):
    def deco(fn):
        SIGNALS[name] = fn
        return fn

    return deco


def _f64(a: np.ndarray) -> np.ndarray:
    return np.asarray(a, dtype=np.float64)


def _log(a: np.ndarray) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        a = _f64(a)
        return np.where(a > 0, np.log(np.where(a > 0, a, 1.0)), np.nan)


def tr(p, c, col: str) -> np.ndarray:
    return c.get(f"ix_tr_{col}", lambda: _f64(X.trades(p, col)))


def ft(p, c, col: str) -> np.ndarray:
    return c.get(f"ix_ft_{col}", lambda: _f64(X.feats(p, col)))


def bs(p, c, stat: str) -> np.ndarray:
    return c.get(f"ix_bs_{stat}", lambda: _f64(X.bars(p, stat)))


def mean(x: np.ndarray, w: int) -> np.ndarray:
    return x if w == 1 else ops.ts_mean(x, w, max(1, (2 * w) // 3))


def shock(x: np.ndarray, w: int = 63, short: int = 1) -> np.ndarray:
    """log of the short mean of x over its mean in the ``w`` sessions before (x > 0)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        base = ops.delay(ops.ts_mean(x, w, w // 2), short)
        return _log(mean(x, short)) - _log(base)


def change(x: np.ndarray, short: int = 5, w: int = 63) -> np.ndarray:
    """Short mean minus the mean of the ``w`` sessions before (levels that can be <= 0)."""
    return mean(x, short) - ops.delay(ops.ts_mean(x, w, w // 2), short)


def ratio_flow(buy: np.ndarray, sell: np.ndarray, w: int) -> np.ndarray:
    """(sum buy - sum sell) / (sum buy + sum sell) over w sessions (volume-weighted OIB)."""
    b, s = ops.ts_sum(buy, w, 1), ops.ts_sum(sell, w, 1)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(b + s > 0, (b - s) / (b + s), np.nan)


# --------------------------------------------------------------------------- retail (J13)

for _w in (1, 5, 10, 20):
    sig(f"retail_oib_{_w}")(lambda p, c, w=_w: mean(tr(p, c, "retail_oib"), w))
    sig(f"retail_oib_1530_{_w}")(lambda p, c, w=_w: mean(tr(p, c, "retail_oib_1530"), w))
    sig(f"retail_oibt_{_w}")(lambda p, c, w=_w: mean(tr(p, c, "retail_oib_trades"), w))
    sig(f"retail_oibv_{_w}")(lambda p, c, w=_w: ratio_flow(
        tr(p, c, "retail_buy_volume"), tr(p, c, "retail_sell_volume"), w))  # fmt: skip


@sig("retail_oibt_1530_20")
def _(p, c):
    b, s = tr(p, c, "retail_buy_trades_1530"), tr(p, c, "retail_sell_trades_1530")
    with np.errstate(divide="ignore", invalid="ignore"):
        x = np.where(b + s > 0, (b - s) / (b + s), np.nan)
    return mean(x, 20)


@sig("retail_share_shock")
def _(p, c):
    return shock(tr(p, c, "retail_volume_share"), 63, 5)


# --------------------------------------------------------------------------- tick-rule order flow

for _col, _tag in (("ofi_tick", ""), ("ofi_tick_1530", "_1530"), ("ofi_tick_first30", "_first30"),
                   ("ofi_tick_last30", "_last30"), ("ofi_tick_1500_1530", "_1500_1530")):  # fmt: skip
    for _w in (1, 5, 20):
        sig(f"ofi{_tag}_{_w}")(lambda p, c, col=_col, w=_w: mean(tr(p, c, col), w))


# --------------------------------------------------------------------------- trade-size mix


@sig("oddlot_lvl")
def _(p, c):
    return mean(tr(p, c, "odd_lot_volume_share"), 21)


@sig("oddlot_chg")
def _(p, c):
    return change(tr(p, c, "odd_lot_volume_share"), 5, 63)


@sig("block_lvl")
def _(p, c):
    return mean(tr(p, c, "block_volume_share"), 21)


@sig("block_chg")
def _(p, c):
    return change(tr(p, c, "block_volume_share"), 5, 63)


@sig("tsize_chg")
def _(p, c):
    return shock(tr(p, c, "mean_trade_size"), 63, 5)


@sig("trf_lvl")
def _(p, c):
    return mean(tr(p, c, "trf_volume_share"), 21)


@sig("trf_chg")
def _(p, c):
    return change(tr(p, c, "trf_volume_share"), 5, 63)


@sig("trf_chg1")
def _(p, c):
    return change(tr(p, c, "trf_volume_share"), 1, 63)


@sig("trf_chg_1530")
def _(p, c):
    return change(tr(p, c, "trf_volume_share_1530"), 5, 63)


@sig("trf_chg1_1530")
def _(p, c):
    return change(tr(p, c, "trf_volume_share_1530"), 1, 63)


# --------------------------------------------------------------------------- realised moments

for _tag in ("_f", "_e"):
    for _s in ("rskew", "rkurt", "rv", "rsneg", "sjv", "jump", "njump", "ac1"):
        for _w in (5, 21):
            sig(f"{_s}{_tag}_{_w}")(lambda p, c, s=_s + _tag, w=_w: mean(bs(p, c, s), w))


@sig("rvol_ratio_e")
def _(p, c):
    """5-session over 63-session realised variance (volatility shock)."""
    return shock(bs(p, c, "rv_e"), 63, 5)


# --------------------------------------------------------------------------- returns within the day


def r_on_auction(p, c) -> np.ndarray:
    """Previous close -> opening auction print (dividends and splits via ``r_on``)."""
    oa = tr(p, c, "open_auction_price")
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.log1p(p.r_on) + _log(oa) - _log(p.open)


def r_id_1530(p, c) -> np.ndarray:
    """Opening auction -> last trade at 15:30."""
    return _log(tr(p, c, "last_1530")) - _log(tr(p, c, "open_auction_price"))


def r_last30(p, c) -> np.ndarray:
    """Last trade at 15:30 -> official close (the last half hour plus the closing auction)."""
    return _log(p.close) - _log(tr(p, c, "last_1530"))


def r_cc_1530(p, c) -> np.ndarray:
    """Previous close -> last trade at 15:30."""
    return r_on_auction(p, c) + r_id_1530(p, c)


@sig("rev_last30")
def _(p, c):
    return -r_last30(p, c)


@sig("rev_last30_5")
def _(p, c):
    return -ops.ts_sum(r_last30(p, c), 5, 3)


@sig("rev_pre_cut")  # 15:00 -> 15:30
def _(p, c):
    return -bs(p, c, "r_pre_cut")


@sig("rev_first30")
def _(p, c):
    return -bs(p, c, "r_first30")


@sig("rev_on_1")
def _(p, c):
    return -r_on_auction(p, c)


@sig("rev_id_1530_1")
def _(p, c):
    return -r_id_1530(p, c)


@sig("rev_cc_1530_1")
def _(p, c):
    return -r_cc_1530(p, c)


@sig("id_minus_on_1530")
def _(p, c):
    """Overnight minus intraday-to-15:30: buy names that fell intraday after an overnight gain."""
    return r_on_auction(p, c) - r_id_1530(p, c)


@sig("id_minus_on_1530_5")
def _(p, c):
    return ops.ts_sum(r_on_auction(p, c) - r_id_1530(p, c), 5, 3)


@sig("rev_on_5")
def _(p, c):
    return -ops.ts_sum(r_on_auction(p, c), 5, 3)


# --------------------------------------------------------------------------- VWAP slippage


@sig("vwap_slip_1530")
def _(p, c):
    """Minus log(last / VWAP) at 15:30 (the 15:30 version of the library's rev_close_vwap);
    both from price-eligible trades only, so off-price prints do not enter the VWAP."""
    return -(_log(tr(p, c, "last_1530")) - _log(tr(p, c, "vwap_1530")))


@sig("vwap_slip_1530_5")
def _(p, c):
    x = -(_log(tr(p, c, "last_1530")) - _log(tr(p, c, "vwap_1530")))
    return ops.ts_sum(x, 5, 3)


@sig("vwap_slip_tr")
def _(p, c):
    """Minus log(closing auction / trade VWAP) (through 16:00 and the auction). The VWAP is
    over price-eligible trades only (``vwap``): ``vwap_all`` also weights trades that do not
    update the high/low (off-price prints), the bias found in Massive's bar VWAP."""
    return -(_log(tr(p, c, "close_auction_price")) - _log(tr(p, c, "vwap")))


@sig("vwap_slip_tr_all")
def _(p, c):
    """As ``vwap_slip_tr`` with the all-trades VWAP (Massive's bar definition): comparison."""
    return -(_log(tr(p, c, "close_auction_price")) - _log(tr(p, c, "vwap_all")))


@sig("vwap_slip_last30")
def _(p, c):
    """Minus log(close / last-30-minute VWAP): the closing auction against the last half hour."""
    return -(_log(p.close) - _log(tr(p, c, "vwap_last30")))


@sig("vwap_slip_last30_all")
def _(p, c):
    """As ``vwap_slip_last30`` with the all-trades last-30-minute VWAP: comparison."""
    return -(_log(p.close) - _log(tr(p, c, "vwap_last30_all")))


@sig("vwap_slip_reg")
def _(p, c):
    """The library's rev_close_vwap with the regular-session VWAP of price-eligible trades in
    place of the daily bar's VWAP (which includes after-hours trades, README "clean layer")."""
    return -(_log(p.close) - _log(tr(p, c, "vwap")))


@sig("vwap_slip_panel")
def _(p, c):
    """The library's rev_close_vwap (daily-bar VWAP), for reference."""
    return -(_log(p.close) - _log(p.vwap))


# --------------------------------------------------------------------------- volume profile


@sig("vs_first30_shock")
def _(p, c):
    return shock(bs(p, c, "vs_first30"), 63, 5)


@sig("vs_pre_cut_shock")
def _(p, c):
    return shock(bs(p, c, "vs_pre_cut"), 63, 5)


@sig("vhhi_shock")
def _(p, c):
    return shock(bs(p, c, "vhhi"), 63, 5)


@sig("share_last30_shock")
def _(p, c):
    return shock(ft(p, c, "share_last30"), 63, 5)


@sig("auction_share_shock")
def _(p, c):
    return shock(tr(p, c, "close_auction_share"), 63, 5)


@sig("auction_share_shock1")
def _(p, c):
    return shock(tr(p, c, "close_auction_share"), 63, 1)


@sig("pre_vol_shock")
def _(p, c):
    """Pre-market (04:00-09:30) volume over its 63-session mean, today."""
    return shock(ft(p, c, "pre_volume"), 63, 1)


@sig("pre_vol_shock5")
def _(p, c):
    return shock(ft(p, c, "pre_volume"), 63, 5)


@sig("pre_vol_rel")
def _(p, c):
    """Pre-market volume relative to regular-session volume, 5 over 63 sessions."""
    with np.errstate(divide="ignore", invalid="ignore"):
        x = ft(p, c, "pre_volume") / ft(p, c, "volume")
    return shock(x, 63, 5)


@sig("post_vol_shock")
def _(p, c):
    """After-hours volume of the previous session (known only after its close) over its mean."""
    return ops.delay(shock(ft(p, c, "post_volume"), 63, 1), 1)


@sig("post_vol_shock5")
def _(p, c):
    return ops.delay(shock(ft(p, c, "post_volume"), 63, 5), 1)


# --------------------------------------------------------------------------- range and location


@sig("range_cut_21")
def _(p, c):
    return mean(bs(p, c, "range_cut"), 21)


@sig("range_cut_shock")
def _(p, c):
    return shock(bs(p, c, "range_cut"), 63, 1)


@sig("range_cut_shock5")
def _(p, c):
    return shock(bs(p, c, "range_cut"), 63, 5)


@sig("range_full_shock")
def _(p, c):
    """Today's full-session (daily bar) log range over its 63-session mean."""
    return shock(_log(p.high) - _log(p.low), 63, 1)


@sig("clv_cut_1")
def _(p, c):
    return -bs(p, c, "clv_cut")


@sig("clv_cut_5")
def _(p, c):
    return -mean(bs(p, c, "clv_cut"), 5)


# --------------------------------------------------------------------------- registration


def register(name: str, signal: str, idea: str, description: str, horizon: str = "",
             sign: int = 1, neutral: str = "industry+style") -> None:  # fmt: skip
    """Register ``ix_<name>`` (family J) as ``sign`` times the screened signal ``signal``."""
    from veyra.research.alphas.base import alpha

    fn = SIGNALS[signal]

    def f(p, c):
        x = fn(p, c)
        return x if sign > 0 else -x

    alpha(f"ix_{name}", "J", idea, description, neutral=neutral, horizon=horizon)(f)
