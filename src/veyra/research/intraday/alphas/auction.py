"""Auction family: strategies that trade only at the opening and closing auctions (idea J1 and
relatives), evaluated on auction-to-auction returns.

**Legs.** A trade is one security over one leg, ``CostModel.notional`` dollars a side:

- ``"on"``: market-on-close at session d-1, market-on-open at session d (``r_on_a``: previous
  close to the opening auction print, with splits and dividends). The decision may use 5-minute
  bars to the last bucket that ends strictly before the name's MOC cut-off on d-1
  (``calendar.safe_bucket``: 15:40 for NYSE listings before 2019-04-01, when NYSE's cut-off was
  15:45; 15:45 otherwise), the 15:30 trade snapshot of d-1, and anything known before d-1. Until
  2026-12-13 every name used 15:45 (``cut="1545"`` reproduces that).
- ``"id"``: market-on-open at d, market-on-close at d (``r_id_a``). The decision may use data
  through d-1's close, d-1's full tick summary (``known`` = d) and pre-market bars to 09:25 of d
  (before the 09:28 MOO cut-off). It may **not** use d's opening print.
- ``"cc"``: close d-1 to close d (``ret``), for comparison.

Signals are (T, N) int8 arrays aligned to the trade's session d (row d = the leg that ends in
session d). Every signal function below documents what it reads; ``_lag`` shifts rows down.

**Costs.** Both sides at an auction: ``auction_bps`` each (1 bp), no spread or impact. With
``hedge=True`` each trade is paired with SPY over the same leg (SPY's opening auction print and
closing price; dividends ignored), traded once per session for the batch's net exposure and
charged ``auction_bps`` a side; a balanced long-short book needs no hedge. ``capped`` flags a
trade larger than ``max_participation`` of the smaller of its two auctions' dollar volume.

**Summary.** ``events.summarise`` on the trade log (the same metrics as the event backtester:
trades per day, gross / cost / net bp per trade, the day-clustered t, hit rate, gross and net
Sharpe of the daily sum, top-5%-days share, capped share, by-year table). Every evaluation is
logged with ``events.log_run`` under ``family`` (default ``"auction"``).

**Longer holds** (:func:`hold_log`): auction-to-auction holds of any length, entering at the
closing or opening auction of session d0 and exiting at the closing or opening auction of
d1 (e.g. MOO d -> MOC d+1), with the same costs, a SPY hedge per (d0, d1) batch and a filter
for unrecorded corporate actions.

The data come from ``_auction_data`` (built once, memory-mapped; sessions from 2010 to the end
of the in-sample window only).
"""

from __future__ import annotations

import warnings
from dataclasses import dataclass

import numpy as np
import polars as pl

from veyra.research import panel as P
from veyra.research import ph
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import _auction_data as AD

FAMILY = "auction"


@dataclass(frozen=True)
class AuctionSpec(E.Spec):
    leg: str = "on"

    def describe(self) -> str:
        what = {"on": "MOC d-1 -> MOO d", "id": "MOO d -> MOC d", "cc": "MOC d-1 -> MOC d"}
        return (f"auction leg {self.leg} ({what[self.leg]}); hedge: {self.hedge or 'none'}; "
                f"costs: {self.cost.auction_bps:g} bp per auction side")  # fmt: skip


# --------------------------------------------------------------------------- helpers


def _lag(x: np.ndarray, k: int = 1) -> np.ndarray:
    """Row d holds x[d - k] (NaN / zero for the first k rows)."""
    out = np.full_like(x, np.nan if np.issubdtype(x.dtype, np.floating) else 0)
    out[k:] = x[:-k]
    return out


def ts_mean(x: np.ndarray, w: int, min_obs: int | None = None, std: bool = False) -> np.ndarray:
    """Trailing mean (or std) over rows d-w+1 .. d (inclusive, NaNs skipped)."""
    x = np.asarray(x, dtype=np.float64)
    ok = np.isfinite(x)
    v = np.where(ok, x, 0.0)

    def roll(a):
        c = np.cumsum(a, axis=0)
        c[w:] = c[w:] - c[:-w].copy()
        return c

    n = roll(ok.astype(np.float64))
    s = roll(v)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = s / n
        if std:
            m = np.sqrt(np.maximum(roll(v * v) / n - m * m, 0) * n / np.maximum(n - 1, 1))
    return np.where(n >= (min_obs or max(2, w // 2)), m, np.nan)


def tails(score: np.ndarray, ok: np.ndarray, q: float, side: int = 1,
          min_names: int = 50) -> np.ndarray:  # fmt: skip
    """+side for the top ``q`` fraction of each row's valid scores, -side for the bottom
    (at least one name each when the row has ``min_names`` valid scores)."""
    s = np.where(ok & np.isfinite(score), score, np.nan)
    n = np.isfinite(s).sum(axis=1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        r = _rank_rows(s)  # 0..n-1, NaN invalid
    k = np.maximum(np.floor(q * n), 1)[:, None]
    out = np.zeros(s.shape, np.int8)
    good = (n >= min_names)[:, None]
    out[good & (r >= n[:, None] - k)] = side
    out[good & (r < k)] = -side
    return out


def thresh(score: np.ndarray, ok: np.ndarray, z: float, side: int = 1) -> np.ndarray:
    """+side where score > z, -side where score < -z."""
    s = np.where(ok, score, np.nan)
    out = np.zeros(s.shape, np.int8)
    with np.errstate(invalid="ignore"):
        out[s > z] = side
        out[s < -z] = -side
    return out


def _rank_rows(s: np.ndarray) -> np.ndarray:
    order = np.argsort(np.where(np.isfinite(s), s, np.inf), axis=1, kind="stable")
    r = np.empty_like(order, dtype=np.float64)
    np.put_along_axis(r, order, np.arange(s.shape[1], dtype=np.float64)[None, :], axis=1)
    return np.where(np.isfinite(s), r, np.nan)


def xs_demean(x: np.ndarray, ok: np.ndarray) -> np.ndarray:
    """Subtract each row's median over ``ok`` names."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(np.where(ok, x, np.nan), axis=1, keepdims=True)
    return x - med


# --------------------------------------------------------------------------- data views


class View:
    """Derived (T, N) float64 arrays of the dataset, computed once."""

    def __init__(self, ad: AD.AData | None = None, window: str = "is", allow_ph: bool = False):
        ph.require(window, allow_ph)
        self.window = window  # the window the dataset is evaluated on
        if ad is None and window != "is":
            raise ValueError(f"only the in-sample dataset is built here: pass the {window!r} one")
        self.ad = ad or AD.load()
        a = self.ad
        self.dates = a.dates
        self.member = np.asarray(a.member) > 0
        self.suspect = np.asarray(a.suspect) > 0
        f64 = lambda x: np.asarray(x, dtype=np.float64)  # noqa: E731
        self.r_on, self.r_id, self.ret = f64(a.r_on_a), f64(a.r_id_a), f64(a.ret)
        self.close, self.oa = f64(a.close), f64(a.oa)
        sp = a.spy
        with np.errstate(invalid="ignore", divide="ignore"):
            self.spy_on = sp["oa"] / _lag(sp["close"]) - 1
            self.spy_id = sp["close"] / sp["oa"] - 1
            self.spy_cc = sp["close"] / _lag(sp["close"]) - 1
        self._cache: dict = {}

    def leg_ret(self, leg: str) -> tuple[np.ndarray, np.ndarray]:
        return {"on": (self.r_on, self.spy_on), "id": (self.r_id, self.spy_id),
                "cc": (self.ret, self.spy_cc)}[leg]  # fmt: skip

    def get(self, key: str, fn):
        if key not in self._cache:
            self._cache[key] = fn()
        return self._cache[key]

    @property
    def sig_on(self) -> np.ndarray:
        """(T, N) trailing 63-session std of the overnight auction return, through d-1."""
        return self.get("sig_on", lambda: _lag(ts_mean(self.r_on, 63, 20, std=True)))

    @property
    def sig_id(self) -> np.ndarray:
        return self.get("sig_id", lambda: _lag(ts_mean(self.r_id, 63, 20, std=True)))

    @property
    def sig_cc(self) -> np.ndarray:
        return self.get("sig_cc", lambda: _lag(ts_mean(self.ret, 63, 20, std=True)))

    @property
    def dv_rank(self) -> np.ndarray:
        """(T, N) rank (0 = most liquid) of the 21-day mean dollar volume through d-1 among
        d-1's members."""

        def f():
            adv = _lag(ts_mean(np.asarray(self.ad.dv, dtype=np.float64), 21, 5))
            m = _lag(self.member.astype(np.float64)) > 0
            s = np.where(m & np.isfinite(adv), -adv, np.nan)
            return _rank_rows(s)

        return self.get("dv_rank", f)

    @property
    def cut1540(self) -> np.ndarray:
        """(T, N) bool: an MOC / LOC decision for this name on session d must use bars to 15:40
        (``calendar.safe_bucket`` is the 15:40 bucket: NYSE and NYSE American listings, and
        unknown ones, before 2019-04-01, when NYSE's cut-off was 15:45). Elsewhere 15:45 is
        strictly before the cut-off. Early closes have no 15:xx bars either way."""

        def f():
            from veyra.research.intraday import calendar as CAL

            k = CAL.safe_bucket(self.dates, np.asarray(self.ad.lx))
            return k <= B.bucket_of("15:40")

        return self.get("cut1540", f)

    @property
    def beta(self) -> np.ndarray:
        """(T, N) 252-session beta of close-to-close returns on SPY, through d-1."""

        def f():
            m = self.spy_cc[:, None]
            r = self.ret
            ok = np.isfinite(r) & np.isfinite(m)
            mm = np.where(ok, m, np.nan)
            cov = ts_mean(r * mm, 252, 120) - ts_mean(r, 252, 120) * ts_mean(mm, 252, 120)
            var = ts_mean(mm * mm, 252, 120) - ts_mean(mm, 252, 120) ** 2
            with np.errstate(invalid="ignore", divide="ignore"):
                return _lag(cov / var)

        return self.get("beta", f)


# --------------------------------------------------------------------------- evaluator


def trade_log(v: View, sig: np.ndarray, leg: str, hedge: bool = True,
              cm: C.CostModel | None = None, window: str = "is") -> pl.DataFrame:  # fmt: skip
    """One row per nonzero ``sig[d, j]`` in the window's sessions."""
    cm = cm or C.CostModel()
    a0, a1 = P.WINDOWS[window]
    inwin = (v.dates >= np.datetime64(a0)) & (v.dates <= np.datetime64(a1))
    r, rspy = v.leg_ret(leg)
    mem = _lag(v.member.astype(np.float64)) > 0 if leg in ("on", "cc") else v.member
    ok = (sig != 0) & inwin[:, None] & mem & ~v.suspect & np.isfinite(r)
    ok &= np.isfinite(rspy)[:, None]
    d, j = np.nonzero(ok)
    side = sig[d, j].astype(np.float64)
    ret = r[d, j]
    rh = rspy[d] if hedge else np.zeros(d.size)
    a = v.ad
    with np.errstate(invalid="ignore"):
        o_dv = np.asarray(a.oa_vol)[d, j] * v.oa[d, j]
        c_now = np.asarray(a.ca_vol)[d, j] * v.close[d, j]
        dprev = np.maximum(d - 1, 0)
        c_prev = np.asarray(a.ca_vol)[dprev, j] * v.close[dprev, j]
    if leg == "on":
        cap_dv = np.fmin(c_prev, o_dv)
    elif leg == "id":
        cap_dv = np.fmin(o_dv, c_now)
    else:
        cap_dv = np.fmin(c_prev, c_now)
    capped = ~(cm.notional <= cm.max_participation * np.nan_to_num(cap_dv))
    cost = np.full(d.size, 2 * cm.auction_bps / 1e4)
    cost_h = np.zeros(d.size)
    if hedge and d.size:
        _, inv, cnt = np.unique(d, return_inverse=True, return_counts=True)
        net = np.bincount(inv, weights=side)
        cost_h = np.abs(net)[inv] / cnt[inv] * 2 * cm.auction_bps / 1e4
    gross = side * (ret - rh)
    tot = cost + cost_h
    return pl.DataFrame({
        "session": v.dates[d], "col": j.astype(np.int32), "side": side.astype(np.int8),
        "ret": ret, "hedge_ret": rh, "gross": gross, "cost": tot, "cost_hedge": cost_h,
        "net": gross - tot, "capped": capped,
        "dv_rank": v.dv_rank[d, j],
    })  # fmt: skip


def evaluate(v: View, sig: np.ndarray, leg: str, name: str, idea: str = "",
             params: dict | None = None, hedge: bool = True, log: bool = True,
             window: str = "is", cm: C.CostModel | None = None,
             family: str = FAMILY, allow_ph: bool = False) -> E.Result:  # fmt: skip
    """Trade log -> ``events.Result`` (and one ``log_run`` entry under ``family``). A window
    other than ``"is"`` needs a view of a dataset that covers it (the holdout: ``allow_ph``)."""
    _check_window(v, window, allow_ph)
    cm = cm or C.CostModel()
    spec = AuctionSpec(exit="next_open" if leg == "on" else "close", entry="auction",
                       hedge="SPY" if hedge else None, cost=cm, leg=leg)  # fmt: skip
    tl = trade_log(v, sig, leg, hedge, cm, window)
    a0, a1 = P.WINDOWS[window]
    sess = v.dates[(v.dates >= np.datetime64(a0)) & (v.dates <= np.datetime64(a1))]
    res = E.summarise(name, spec, tl, sess, 0)
    if log:
        E.log_run(res, family, idea or name, {"leg": leg, "hedge": hedge, **(params or {})},
                  window=window)  # fmt: skip
    return res


def _check_window(v: View, window: str, allow_ph: bool = False) -> None:
    """``window`` is allowed (the holdout needs ``allow_ph``) and matches ``v``'s dataset: the
    in-sample window only on a dataset that ends with it (the in-sample build), another window
    only on a view of that window whose dataset covers it with earlier history. The exploration
    and confirmation windows (``"ex"``; ``"cf"``, which needs ``allow_ph``) are parts of the
    in-sample window and are evaluated on its view."""
    if window in ("ex", "cf"):
        E.open_window(window, allow_ph)
        return _check_window(v, "is")
    a0, a1 = ph.require(window, allow_ph)
    if getattr(v, "window", "is") != window:
        raise ValueError(f"a {getattr(v, 'window', 'is')!r} view evaluated on {window!r}")
    if window == "is" and v.dates[-1] > np.datetime64(a1):
        raise ValueError(f"the in-sample window on a dataset reaching {v.dates[-1]}")
    if window != "is" and not (v.dates[0] < np.datetime64(a0) and v.dates[-1] >= np.datetime64(a1)):
        raise ValueError(f"the view's dataset ({v.dates[0]} .. {v.dates[-1]}) does not cover "
                         f"the {window!r} window")  # fmt: skip


def _cum(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Cumulative sums of log(1 + x) and of missing values down the rows, each with a leading
    zero row: the log return over rows (a, b] is ``c[b + 1] - c[a + 1]``, valid where the
    missing count does not change."""
    lx = np.log1p(np.asarray(x, dtype=np.float64))
    bad = ~np.isfinite(lx)
    c = np.cumsum(np.where(bad, 0.0, lx), axis=0)
    n = np.cumsum(bad, axis=0)
    z = np.zeros((1,) + c.shape[1:])
    return np.concatenate([z, c]), np.concatenate([z, n])


def hold_returns(v: View, d0: np.ndarray, d1: np.ndarray, j: np.ndarray, entry: str,
                 exit: str) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(stock, SPY) returns from ``entry`` ("close" / "open") at session row d0 to ``exit``
    ("close" / "open") at row d1 >= d0, auction prices, with splits and dividends."""
    if entry not in ("close", "open") or exit not in ("close", "open"):
        raise ValueError("entry and exit are 'close' or 'open'")
    lr = getattr(v, "_cum_ret", None)
    if lr is None:
        v._cum_ret = lr = (_cum(v.ret), _cum(v.spy_cc[:, None]))
    (cr, nr), (scr, snr) = lr
    lo, hi = d0 + 1, d1 + 1  # close d0 -> close d1
    s = cr[hi, j] - cr[lo, j]
    s = np.where(nr[hi, j] == nr[lo, j], s, np.nan)
    h = scr[hi, 0] - scr[lo, 0]
    h = np.where(snr[hi, 0] == snr[lo, 0], h, np.nan)
    if entry == "open":  # add the intraday part of d0: close(d0) / open(d0)
        s = s + np.log1p(v.r_id[d0, j])
        h = h + np.log1p(v.spy_id[d0])
    if exit == "open":  # remove the intraday part of d1
        s = s - np.log1p(v.r_id[d1, j])
        h = h - np.log1p(v.spy_id[d1])
    return np.expm1(s), np.expm1(h)


def hold_log(v: View, d0, d1, j, side, entry: str = "close", exit: str = "open",
             hedge: bool = True, cm: C.CostModel | None = None, tag=None,
             max_abs: float = 0.25, window: str = "is",
             allow_ph: bool = False) -> pl.DataFrame:  # fmt: skip
    """Trade log of auction-to-auction holds: enter at the ``entry`` auction ("close" /
    "open") of session row ``d0``, exit at the ``exit`` auction of row ``d1`` (``d1 >= d0``;
    ``d1 > d0`` unless open -> close), one row per (d0, d1, j, side). Returns are with splits and
    dividends; the SPY hedge is SPY's auction prices over the same interval. Costs: two auction
    sides (``auction_bps``) plus the hedge's share of one SPY order per (d0, d1) batch.
    ``capped``: the notional above ``max_participation`` of the smaller of the two auctions'
    dollar volume. Rows outside the in-sample window (by entry and exit session) or without
    returns are dropped, and so are holds whose stock return exceeds ``max_abs`` (x sqrt(sessions
    held) for longer holds) in absolute value: unrecorded corporate actions (merger exchanges,
    spin-offs; README "Limitations"). Summarise with ``events.summarise`` (one row per entry
    session in ``session``, the exit in ``exit_session``)."""
    cm = cm or C.CostModel()
    d0, d1, j = (np.asarray(x, dtype=np.int64) for x in (d0, d1, j))
    side = np.asarray(side, dtype=np.float64)
    if window != "is":
        _check_window(v, window, allow_ph)
    a0, a1 = P.WINDOWS[window]
    ok = (d0 >= 0) & (d1 >= d0) & (d1 < len(v.dates)) & (j >= 0)
    ok &= (v.dates[np.clip(d0, 0, len(v.dates) - 1)] >= np.datetime64(a0)) & (
        v.dates[np.clip(d1, 0, len(v.dates) - 1)] <= np.datetime64(a1)
    )
    ok &= (d1 >= d0) if (entry == "open" and exit == "close") else (d1 > d0)
    d0, d1, j, side = d0[ok], d1[ok], j[ok], side[ok]
    tg = None if tag is None else np.asarray(tag)[ok]
    r, rh = hold_returns(v, d0, d1, j, entry, exit)
    if not hedge:
        rh = np.zeros(d0.size)
    lim = max_abs * np.sqrt(np.maximum(d1 - d0, 1))
    keep = np.isfinite(r) & np.isfinite(rh) & ~v.suspect[d1, j] & (np.abs(r) <= lim)
    d0, d1, j, side, r, rh = d0[keep], d1[keep], j[keep], side[keep], r[keep], rh[keep]
    tg = None if tg is None else tg[keep]
    ad = v.ad
    with np.errstate(invalid="ignore"):

        def adv(kind, d):
            if kind == "close":
                return np.asarray(ad.ca_vol)[d, j] * v.close[d, j]
            return np.asarray(ad.oa_vol)[d, j] * v.oa[d, j]

        cap_dv = np.fmin(adv(entry, d0), adv(exit, d1))
    capped = ~(cm.notional <= cm.max_participation * np.nan_to_num(cap_dv))
    cost_h = np.zeros(d0.size)
    if hedge and d0.size:
        key = d0 * 100_000 + d1
        _, inv, cnt = np.unique(key, return_inverse=True, return_counts=True)
        net = np.bincount(inv, weights=side)
        cost_h = np.abs(net)[inv] / cnt[inv] * 2 * cm.auction_bps / 1e4
    gross = side * (r - rh)
    cost = 2 * cm.auction_bps / 1e4 + cost_h
    out = pl.DataFrame({
        "session": v.dates[d0], "exit_session": v.dates[d1], "col": j.astype(np.int32),
        "side": side.astype(np.int8), "ret": r, "hedge_ret": rh, "gross": gross, "cost": cost,
        "cost_hedge": cost_h, "net": gross - cost, "capped": capped, "dv_rank": v.dv_rank[d0, j],
    })  # fmt: skip
    if tg is not None:
        out = out.with_columns(pl.Series("tag", tg))
    return out


def by_liquidity(res: E.Result) -> pl.DataFrame:
    g = pl.when(pl.col("dv_rank") < 100).then(pl.lit("1-100"))
    g = g.when(pl.col("dv_rank") < 300).then(pl.lit("101-300"))
    g = g.when(pl.col("dv_rank") < 600).then(pl.lit("301-600")).otherwise(pl.lit("601+"))
    return (
        res.trades.with_columns(g.alias("liq"))
        .group_by("liq")
        .agg(pl.len().alias("n"), (pl.col("gross").mean() * 1e4).alias("gross_bps"),
             (pl.col("net").mean() * 1e4).alias("net_bps"))
        .sort("liq")
    )  # fmt: skip


def years_positive(res: E.Result) -> int:
    return int((res.by_year["gross_bps"] > 0).sum())


# --------------------------------------------------------------------------- signals
#
# Each returns a (T, N) float score aligned to the trade session d of its leg, built only
# from data that leg's decision may use (see the module docstring).


def at_cut(v: View, x1545: np.ndarray, x1540: np.ndarray, cut: str = "safe") -> np.ndarray:
    """Pick, per (session, name), the value measured at the MOC decision time: ``x1540``
    where the name's decision must be at 15:40 (``View.cut1540``), else ``x1545``.
    ``cut="1545"`` returns ``x1545`` everywhere (the family's convention until 2026-12-13,
    which sat *at* NYSE's 15:45 cut-off before April 2019)."""
    if cut == "1545":
        return x1545
    if cut != "safe":
        raise ValueError("cut is 'safe' or '1545'")
    return np.where(v.cut1540, x1540, x1545)


def trailing(v: View, leg_src: str, w: int, scale: bool = False) -> np.ndarray:
    """Mean of the ``leg_src`` auction return over sessions d-w .. d-1 (optionally over its
    63-session std): the overnight / intraday persistence signal. With ``leg_src="on"`` it is
    usable by both legs at d (d-1's overnight return is known from d-1's open, before an "on"
    decision before d-1's MOC cut-off). Intraday and close-to-close returns of d-1 are not complete at
    that decision: use ``trailing_on_safe`` for "on" trades."""
    x = {"on": v.r_on, "id": v.r_id, "cc": v.ret}[leg_src]
    m = _lag(ts_mean(x, w, max(2, w // 2) if w > 1 else 1))
    if scale:
        s = {"on": v.sig_on, "id": v.sig_id, "cc": v.sig_cc}[leg_src]
        m = m / s * np.sqrt(w)
    return m


def trailing_on_safe(v: View, leg_src: str, w: int, scale: bool = False) -> np.ndarray:
    """``trailing`` for an "on" trade at d (decided before d-1's MOC cut-off): intraday and
    close-to-close returns of d-1 are not complete yet, so their window ends at d-2."""
    if leg_src == "on":
        return trailing(v, leg_src, w, scale)
    return _lag(trailing(v, leg_src, w, scale))


def premarket_gap(v: View) -> np.ndarray:
    """(T, N) pre-market gap at 09:25 of d (previous close -> last pre-market trade, with
    splits and dividends) minus the median of the names that have one, over the overnight
    volatility through d-1. NaN without a pre-market trade."""

    def f():
        g = np.asarray(v.ad.pm_gap, dtype=np.float64)
        ok = v.member & np.isfinite(g)
        return xs_demean(g, ok) / v.sig_on

    return v.get("pm_gap_z", f)


def open_gap(v: View) -> np.ndarray:
    """(T, N) the *opening-auction* gap of d over the overnight volatility, minus SPY's. Known
    only after 09:30 of d: never use it for an "id" trade entered at the opening auction."""
    return v.get("open_gap_z", lambda: (v.r_on - v.spy_on[:, None]) / v.sig_on)


def day_so_far(v: View, since: str = "open", cut: str = "1545") -> np.ndarray:
    """(T, N) return to 15:45 of d (from d's opening auction, or from d-1's close), minus
    SPY's, over the volatility. For an "on" trade at d+1: lag it by one row. ``cut="safe"``
    measures both to 15:40 where the name's MOC decision must be at 15:40 (``at_cut``); the
    default keeps 15:45 for every name (as ``r2_earnings`` used it)."""
    a = v.ad
    with np.errstate(invalid="ignore", divide="ignore"):
        spy_on = v.spy_on[:, None]

        def one(c, spy_c):
            r = np.asarray(c, dtype=np.float64) / v.oa - 1
            rs = (spy_c / a.spy["oa"] - 1)[:, None]
            if since == "close":
                r = (1 + v.r_on) * (1 + r) - 1
                rs = (1 + spy_on) * (1 + rs) - 1
            return (r - rs) / v.sig_cc

        x45 = one(a.c1545, a.spy["c1545"])
        return x45 if cut == "1545" else at_cut(v, x45, one(a.c1540, a.spy["c1540"]), cut)


def abn_volume(v: View, cut: str = "1545") -> np.ndarray:
    """(T, N) log volume to 15:45 of d over its trailing 21-session mean (d-21 .. d-1);
    ``cut="safe"``: volume to 15:40 (against its own trailing mean) where the name's MOC
    decision must be at 15:40."""

    def one(vol):
        x = np.log(np.maximum(np.asarray(vol, dtype=np.float64), 1.0))
        x = np.where(np.asarray(vol) > 0, x, np.nan)
        return x - _lag(ts_mean(x, 21, 10))

    x45 = one(v.ad.vol1545)
    return x45 if cut == "1545" else at_cut(v, x45, one(v.ad.vol1540), cut)


def combine(v: View, results: list[E.Result], name: str, idea: str = "",
            params: dict | None = None, log: bool = True,
            family: str = FAMILY, window: str = "is",
            allow_ph: bool = False) -> E.Result:  # fmt: skip
    """One book from several legs' trade logs (e.g. long overnight + short intraday)."""
    tl = pl.concat([r.trades for r in results])
    if window != "is":
        _check_window(v, window, allow_ph)
    a0, a1 = P.WINDOWS[window]
    sess = v.dates[(v.dates >= np.datetime64(a0)) & (v.dates <= np.datetime64(a1))]
    spec = AuctionSpec(exit="close", entry="auction", hedge=results[0].spec.hedge,
                       cost=results[0].spec.cost, leg="cc")  # fmt: skip
    res = E.summarise(name, spec, tl, sess, 0)
    if log:
        E.log_run(res, family, idea or name, {"combined": [r.name for r in results],
                                              **(params or {})}, window=window)  # fmt: skip
    return res


def pct_rank(score: np.ndarray, ok: np.ndarray) -> np.ndarray:
    """Cross-sectional percentile in [-0.5, 0.5] over ``ok`` names (NaN elsewhere)."""
    s = np.where(ok & np.isfinite(score), score, np.nan)
    n = np.isfinite(s).sum(axis=1, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (_rank_rows(s) + 0.5) / n - 0.5


def composite(parts: list[tuple[np.ndarray, float]], ok: np.ndarray,
              min_parts: int = 1) -> np.ndarray:  # fmt: skip
    """Weighted mean of the parts' percentile ranks (sign = weight sign), over the parts a
    name has."""
    num = np.zeros(ok.shape)
    den = np.zeros(ok.shape)
    cnt = np.zeros(ok.shape)
    for s, wt in parts:
        r = pct_rank(s, ok)
        f = np.isfinite(r)
        num += np.where(f, wt * r, 0.0)
        den += np.where(f, abs(wt), 0.0)
        cnt += f
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(cnt >= min_parts, num / den, np.nan)


# --------------------------------------------------------------------------- post-open gaps


def gap_signal(v: View, cond: str, z: float, mode: str):
    """Event-backtester signal (``events.run``): at the end of bucket 0 (09:35) trade the names
    whose opening-auction gap (minus SPY's, over the overnight volatility; known at 09:30)
    exceeds ``z``, given ``cond`` ("nonews": no Benzinga article since the previous close and
    no earnings, "news": an article but no earnings, "earn": an earnings release).
    ``mode`` "fade" or "follow"."""
    g = open_gap(v)
    news = np.asarray(v.ad.nw_on) > 0
    earn = np.asarray(v.ad.earn) > 0
    mask = {"nonews": ~news & ~earn, "news": news & ~earn, "earn": earn}[cond] & v.member
    s = thresh(g, mask, z, side=-1 if mode == "fade" else 1)
    pos = {sid: i for i, sid in enumerate(v.ad.ids)}

    def fn(b, p):
        out = np.zeros((b.D, 78, b.N), np.int8)
        rr = np.searchsorted(v.dates, b.dates)
        # by security id: the bars and the dataset may come from different panel builds
        cc = np.array(
            [pos.get(sid, -1) if c >= 0 else -1 for sid, c in zip(b.ids, b.col, strict=True)]
        )
        m = cc >= 0
        out[:, 0, m] = s[rr][:, cc[m]]
        return out

    return fn


# --------------------------------------------------------------------------- candidates
#
# The definitions behind the report's candidate table (``reports/intraday/auction.md``).
# Each returns ``[(leg, signal)]``; evaluate with ``evaluate`` (and ``combine`` for two legs).


def cand_tug_of_war(v: View, q: float = 0.01) -> list[tuple[str, np.ndarray]]:
    """Mean opening-auction overnight return over the last 252 sessions (through d-1): buy the
    top ``q`` / sell the bottom ``q`` overnight (MOC d-1 -> MOO d), and the reverse intraday
    (sell the top, buy the bottom MOO d -> MOC d)."""
    s = trailing(v, "on", 252)
    memp = _lag(v.member.astype(np.float64)) > 0
    return [("on", tails(s, memp, q, 1)), ("id", tails(s, v.member, q, -1))]


def _parts(v: View, cut: str = "safe") -> dict[str, np.ndarray]:
    """The composite's parts, aligned to the trade session. ``cut``: the last-15-minute flow
    and return of d-1 end at the MOC decision time (``"safe"``: 15:25-15:40 where the name's
    decision must be at 15:40, else 15:30-15:45; ``"1545"``: 15:30-15:45 for every name)."""
    a = v.ad
    f = lambda x: np.asarray(x, dtype=np.float64)  # noqa: E731
    with np.errstate(invalid="ignore", divide="ignore"):
        lr = np.log1p(v.ret)
        bvc = f(a.bvc_l15) / f(a.vol1545)
        l15 = f(a.c1545) / f(a.c1530) - 1
        if cut != "1545":
            bvc = at_cut(v, bvc, f(a.bvc_l15_1540) / f(a.vol1540), cut)
            l15 = at_cut(v, l15, f(a.c1540) / f(a.c1525) - 1, cut)
        return {
            "t_on": trailing(v, "on", 252),
            "mom": _lag(ts_mean(lr, 231, 150), 22),  # months 12..2 (to d-23)
            "rofi": _lag(f(a.rofi_1530)),  # BJZZ retail imbalance to 15:30 of d-1
            "bvc": _lag(bvc),  # signed flow over the 15 minutes to d-1's decision
            "l15": _lag(l15 / v.sig_cc),  # return over the 15 minutes to d-1's decision
            "dev_last": _lag((f(a.ca) / f(a.last_reg) - 1) / v.sig_cc),  # d-1 close dislocation
            "ivol": v.sig_cc,
        }


def cand_composite(v: View, q: float = 0.01, cut: str = "safe") -> list[tuple[str, np.ndarray]]:
    """Overnight leg: tails of the mean percentile rank of [252-session overnight return,
    12-2 month momentum, d-1's retail imbalance to 15:30, minus d-1's signed flow and minus its
    return over the 15 minutes to the MOC decision (15:30-15:45, or 15:25-15:40 for NYSE
    listings before April 2019; ``cut="1545"``: 15:30-15:45 for all, the original version)] (at
    least 3 present). Intraday leg: tails of minus the mean rank of [252-session overnight
    return, d-1's closing-auction dislocation (close print over the last continuous trade),
    63-session volatility] (at least 2 present)."""
    p = _parts(v, cut)
    memp = _lag(v.member.astype(np.float64)) > 0
    on_c = composite([(p["t_on"], 1), (p["rofi"], 1), (p["mom"], 1), (p["bvc"], -1),
                      (p["l15"], -1)], memp, 3)  # fmt: skip
    id_c = composite([(p["t_on"], -1), (p["dev_last"], -1), (p["ivol"], -1)], v.member, 2)
    return [("on", tails(on_c, memp, q)), ("id", tails(id_c, v.member, q))]


def cand_earnings_gap(v: View, z: float = 4.0) -> list[tuple[str, np.ndarray]]:
    """Names with an earnings release since the previous close whose pre-market gap at 09:25
    (``premarket_gap``) exceeds ``z`` overnight volatilities: follow it MOO -> MOC."""
    earn = np.asarray(v.ad.earn) > 0
    return [("id", thresh(premarket_gap(v), v.member & earn, z, 1))]


def cand_close_dislocation(v: View, q: float = 0.01) -> list[tuple[str, np.ndarray]]:
    """d-1's closing-auction print over its last continuous trade (over the volatility): fade
    the tails the next session, MOO d -> MOC d."""
    return [("id", tails(_parts(v, "1545")["dev_last"], v.member, q, -1))]


CANDIDATES = {
    "tug_of_war_1pct": (cand_tug_of_war, {"q": 0.01}),
    "tug_of_war_2pct": (cand_tug_of_war, {"q": 0.02}),
    "composite_1pct": (cand_composite, {"q": 0.01}),
    "composite_2pct": (cand_composite, {"q": 0.02}),
    "earnings_gap_z4": (cand_earnings_gap, {"z": 4.0}),
    "earnings_gap_z6": (cand_earnings_gap, {"z": 6.0}),
    "close_dislocation_1pct": (cand_close_dislocation, {"q": 0.01}),
}


def run_candidate(v: View, key: str, log: bool = False, window: str = "is",
                  allow_ph: bool = False, **overrides) -> E.Result:  # fmt: skip
    """Re-run a report candidate (``log=False`` by default: these configurations were logged
    when first run). ``overrides`` replace the candidate's keyword arguments (e.g.
    ``cut="1545"`` for the composite as first run). Another ``window`` needs a view of a
    dataset that covers it (``_check_window``)."""
    fn, kw = CANDIDATES[key]
    kw = {**kw, **overrides}
    legs = fn(v, **kw)
    w = {"window": window, "allow_ph": allow_ph}
    res = [evaluate(v, s, leg, f"{key} {leg}", key, kw, log=log, **w) for leg, s in legs]
    return res[0] if len(res) == 1 else combine(v, res, key, key, kw, log=log, **w)
