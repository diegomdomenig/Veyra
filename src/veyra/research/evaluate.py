"""Alpha evaluation harness: one standard tear sheet per alpha, every run logged.

Pipeline for an alpha's raw score (T, N):
1. restrict to the tradable universe (members, one line per company) and rank each session;
2. neutralise: demean within 2-digit SIC (``industry``) or overall (``market``); with
   ``+style`` also regress out beta, volatility and size, or with ``+style:<set>`` another
   factor set (``veyra.research.risk``);
3. smooth with an EWMA of half-life h (h = 0 means none), re-neutralise, scale to gross 1
   (half long, half short): these are the target weights, traded at the same close;
4. backtest at the headline 5 bps per side (and with the name-level cost model, and with a
   one-session lag), and measure the rank IC of the unsmoothed score against returns 1..20
   sessions ahead;
5. attribute the daily P&L to the market and style factor returns (R², correlations, and the
   Sharpe of what the factors do not explain).

Only the window being evaluated is reported, and forward returns past its end are not used,
so an in-sample run never sees pseudo-holdout returns. Every evaluation is appended to the
trial registry (``data/research/registry``), which the deflated Sharpe uses to count trials.
"""

from __future__ import annotations

import hashlib
import json
import logging
import subprocess
import time
import warnings
from dataclasses import dataclass, field
from datetime import UTC, datetime

import numpy as np
import polars as pl

from veyra import config
from veyra.research import backtest, ops, ph, risk, stats
from veyra.research.alphas import Alpha, Ctx
from veyra.research.panel import WINDOWS, Panel  # noqa: F401 (WINDOWS kept for callers)

log = logging.getLogger(__name__)

HALFLIVES = (0, 2, 5, 10, 20)
COST_BPS = 5.0
DECAY_MAX = 20
MIN_NAMES_IC = 50
MIN_NAMES_EVENT_IC = 10  # event IC (sparse alphas): sessions with fewer scored names skipped
SPARSE = 0.5  # an alpha is sparse when on average more than half its names score exactly 0
REGISTRY_DIR = config.DATA_DIR / "research" / "registry"
RUNS_PATH = REGISTRY_DIR / "runs.parquet"
ANN = backtest.TRADING_DAYS


@dataclass
class Evaluation:
    alpha: Alpha
    window: str
    start: str
    end: str
    summary: dict
    by_halflife: list[dict]
    decay: list[float]
    by_year: list[dict]
    by_size: dict
    pnl: pl.DataFrame  # date + net/gross per half-life, window rows only
    meta: dict = field(default_factory=dict)


# --------------------------------------------------------------------------- building blocks


def parse_neutral(neutral: str) -> tuple[str, tuple[str, ...]]:
    """``"industry"``, ``"market"``, or either followed by ``+style`` (the default factor
    set), ``+style:<set>`` or ``+style:<style>,<style>`` -> (base, styles)."""
    base, plus, rest = neutral.partition("+")
    if base not in ("industry", "market"):
        raise ValueError(f"unknown neutralisation {neutral!r}")
    if not plus:
        return base, ()
    kind, _, spec = rest.partition(":")
    if kind != "style":
        raise ValueError(f"unknown neutralisation {neutral!r}")
    return base, risk.factor_set(spec)


def neutralise(x: np.ndarray, ctx: Ctx, neutral: str, first_row: int = 0) -> np.ndarray:
    """Neutralised x; with styles, rows before ``first_row`` (and ``ctx.start_row``) are
    left NaN, since each row is neutralised on its own."""
    base, styles = parse_neutral(neutral)
    if styles:
        return risk.neutralise(x, ctx, base, styles, first_row)
    m = ctx.univ & np.isfinite(x)
    return ops.cs_demean(x, m, ctx.sic) if base == "industry" else ops.cs_demean(x, m)


def prepare(raw: np.ndarray, ctx: Ctx, neutral: str, transform: str = "rank") -> np.ndarray:
    """Universe-restricted, transformed and neutralised score; NaN outside the universe.
    ``transform`` "rank" ranks the score; "z" winsorises its non-zero values at their
    1st/99th percentiles (so a sparse score keeps its events) and takes a z-score clipped
    at +-3 (see ``Alpha.transform``)."""
    m = ctx.univ & np.isfinite(raw)
    if transform == "rank":
        t = ops.cs_rank(raw, m)
    elif transform == "z":
        t = ops.cs_zscore(ops.cs_winsorize(raw, 0.01, m, nonzero=True), m, clip=3.0)
    else:
        raise ValueError(f"unknown transform {transform!r}")
    return neutralise(t, ctx, neutral)


VOL_FLOOR_Q = 0.10  # vol scaling: volatilities below this cross-sectional quantile are raised


def inverse_vol(ctx: Ctx) -> np.ndarray:
    """1 / 63-session volatility, the volatility floored at the session's ``VOL_FLOOR_Q``
    quantile across the universe so quiet names do not take outsized positions."""

    def f():
        v = np.where(ctx.univ, ctx.vol63, np.nan)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            floor = np.nanquantile(v, VOL_FLOOR_Q, axis=1, keepdims=True)
        v = np.maximum(v, floor)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(v > 0, 1.0 / v, np.nan)

    return ctx.get("inverse_vol", f)


def weights(
    x: np.ndarray, ctx: Ctx, neutral: str, halflife: float, scale: str = "rank",
    first_row: int = 0,
) -> np.ndarray:  # fmt: skip
    """Positions from a prepared score: smoothed, optionally divided by volatility,
    neutralised again (so the scaling does not reintroduce industry or style exposure),
    gross 1. The smoothing uses the whole history; with ``first_row`` only later rows are
    neutralised (earlier ones may be left empty)."""
    s = ops.ewm(x, halflife) if halflife else x
    s = np.where(ctx.univ, s, np.nan)
    if scale == "vol":
        s = s * inverse_vol(ctx)
    return ops.cs_scale(neutralise(s, ctx, neutral, first_row), 1.0)


def rank_ic(
    x: np.ndarray,
    fwd: np.ndarray | None,
    mask: np.ndarray | None = None,
    *,
    x_index: ops.RankIndex | None = None,
    fwd_index: ops.RankIndex | None = None,
    min_names: int = MIN_NAMES_IC,
) -> np.ndarray:
    """Per-row Spearman correlation of x and fwd over names where both are finite (NaN on
    rows with fewer than ``min_names`` of them). ``x_index`` / ``fwd_index``
    (``ops.RankIndex`` of the same arrays) avoid re-sorting when the same signal or forward
    return is ranked over many sets of names; with ``fwd_index`` given, ``fwd`` may be None."""
    m = np.isfinite(x) & (fwd_index.ok if fwd is None else np.isfinite(fwd))
    if mask is not None:
        m &= mask
    # Spearman = Pearson on ranks; centred integer ranks (0 off the mask) give it directly
    cx, n = (x_index or ops.RankIndex(x)).centred(m)
    cf, _ = (fwd_index or ops.RankIndex(fwd)).centred(m)
    cx, cf = cx.astype(np.float64), cf.astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        ic = np.einsum("ij,ij->i", cx, cf) / np.sqrt(
            np.einsum("ij,ij->i", cx, cx) * np.einsum("ij,ij->i", cf, cf)
        )
    ic[n < min_names] = np.nan
    return ic


def sparse_stats(
    raw: np.ndarray, xw: np.ndarray, x_index: ops.RankIndex, ctx: Ctx, rows: slice, fwd1
) -> dict:
    """How sparse the raw score is on the window (mean share of universe names scored
    exactly 0) and the rank IC computed over the scored (non-zero) names only. For a sparse
    alpha the all-names IC mostly ranks the leftovers of neutralisation on unscored names,
    so this event IC, and the t-stat of the P&L itself, are the ones to read."""
    ru = np.where(ctx.univ[rows] & np.isfinite(raw[rows]), raw[rows], np.nan)
    n_ok = np.isfinite(ru).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        share0 = np.where(n_ok > 0, (ru == 0).sum(axis=1) / n_ok, np.nan)
    ic = rank_ic(xw, None, np.isfinite(ru) & (ru != 0), x_index=x_index, fwd_index=fwd1,
                 min_names=MIN_NAMES_EVENT_IC)  # fmt: skip
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return {
            "sparsity": float(np.nanmean(share0)),
            "ic_event_mean": float(np.nanmean(ic)),
            "ic_event_t_nw": stats.newey_west_t(ic, 10),
            "ic_event_days": float(np.isfinite(ic).mean()),
        }


def _forward(ret: np.ndarray, k: int, last_row: int) -> np.ndarray:
    """fwd[t] = ret[t + k], NaN where t + k is past ``last_row``."""
    f = np.full(ret.shape, np.nan)
    f[: ret.shape[0] - k] = ret[k:]
    f[max(last_row - k + 1, 0) :] = np.nan
    return f


def _forward_ranked(ctx: Ctx, k: int, rows: slice, last_row: int):
    """``RankIndex`` of the window rows of the k-session forward return (cut at
    ``last_row``): the same for every alpha, so built once per process."""

    def f():
        return ops.RankIndex(_forward(ctx.p.ret, k, last_row)[rows])

    return ctx.get(f"fwd_ranked_{k}_{rows.start}_{rows.stop}_{last_row}", f)


BACKTEST_MARGIN = 5  # rows before the window a backtest needs (held, drifted, lag 1)


def _sharpe(r: np.ndarray) -> float:
    sd = r.std(ddof=1)
    return float(r.mean() / sd * np.sqrt(ANN)) if sd > 0 else float("nan")


def _git_rev() -> str:
    try:
        return subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
            cwd=config.PROJECT_ROOT, timeout=5,
        ).stdout.strip()  # fmt: skip
    except Exception:
        return ""


# --------------------------------------------------------------------------- evaluation


def evaluate(
    a: Alpha,
    p: Panel,
    ctx: Ctx,
    window: str = "is",
    *,
    halflives: tuple[float, ...] = HALFLIVES,
    cost_model: dict[str, np.ndarray] | None = None,
    raw: np.ndarray | None = None,
    x: np.ndarray | None = None,
    headline: float | None = None,
) -> Evaluation:
    """Evaluate ``a`` on ``window``. ``raw`` (the alpha's score) and ``x`` (its prepared
    score, ``prepare(raw, ...)``) are computed when not given.

    The headline half-life is the one with the best net Sharpe among ``halflives``, unless
    ``headline`` fixes it (a pseudo-holdout run reuses the in-sample choice: nothing is
    chosen on the PH). Nothing dated on or after ``ph.HARD_STOP`` is read."""
    t0 = time.time()
    start, end = ph.window(window)
    lo, hi = p.index(start), p.index(end)
    if p.dates[lo] < np.datetime64(start, "D"):
        lo += 1
    ph.guard(p.dates[hi], "last session evaluated")  # forward returns are cut at row hi
    rows = slice(lo, hi + 1)
    dates = p.dates[rows]

    if x is None:
        raw = a.fn(p, ctx) if raw is None else raw
        x = prepare(raw, ctx, a.neutral, a.transform)
    # backtests only need the window and a few rows before it
    bt = slice(max(lo - BACKTEST_MARGIN, 0), hi + 1)
    coverage = float(np.nanmean(np.isfinite(x[rows]).sum(axis=1) / ctx.univ[rows].sum(axis=1)))

    # --- information coefficient (unsmoothed score)
    decay = []
    ic1 = None
    xw = x[rows]
    x_index = ops.RankIndex(xw)
    for k in range(1, DECAY_MAX + 1):
        ic = rank_ic(xw, None, x_index=x_index, fwd_index=_forward_ranked(ctx, k, rows, hi))
        decay.append(float(np.nanmean(ic)))
        if k == 1:
            ic1 = ic
    ic_mean = float(np.nanmean(ic1))
    ic_sd = float(np.nanstd(ic1))
    ic_t = stats.newey_west_t(ic1, 10)
    sparse = (
        sparse_stats(raw, xw, x_index, ctx, rows, _forward_ranked(ctx, 1, rows, hi))
        if raw is not None
        else dict.fromkeys(
            ("sparsity", "ic_event_mean", "ic_event_t_nw", "ic_event_days"), float("nan")
        )  # fmt: skip
    )

    # --- portfolios
    mkt = ctx.mkt
    by_h = []
    pnl_cols = {"date": dates}
    results = {}
    for h in halflives:
        w = weights(x, ctx, a.neutral, h, a.scale, first_row=bt.start)[bt]
        res = backtest.run(w, p.ret[bt], p.dates[bt], cost_bps=COST_BPS, suspect=p.suspect[bt])
        wr = res.window(dates[0], dates[-1])
        results[h] = (w, wr)
        st = backtest.stats(wr, mkt[rows])
        by_h.append(
            {
                "halflife": h,
                "sharpe_net": st["sharpe"],
                "sharpe_gross": _sharpe(wr.gross),
                "ann_ret_net": st["ann_return"],
                "ann_ret_gross": st["gross_ann_return"],
                "cost_ann": st["cost_ann"],
                "turnover": st["turnover_daily"],
                "beta": st.get("beta", float("nan")),
            }
        )
        pnl_cols[f"net_h{h:g}"] = wr.net
        pnl_cols[f"gross_h{h:g}"] = wr.gross
    if headline is None:
        best = max(by_h, key=lambda r: np.nan_to_num(r["sharpe_net"], nan=-9))
    else:
        best = next((r for r in by_h if r["halflife"] == headline), None)
        if best is None:
            raise ValueError(f"headline half-life {headline:g} is not among {halflives}")
    h_best = best["halflife"]
    w_best, wr_best = results[h_best]

    # --- sensitivities of the headline configuration
    lag1 = backtest.run(w_best, p.ret[bt], p.dates[bt], cost_bps=COST_BPS, lag=1,
                        suspect=p.suspect[bt])  # fmt: skip
    lag1 = lag1.window(dates[0], dates[-1])
    model = None
    if cost_model is not None:
        model = backtest.run(w_best, p.ret[bt], p.dates[bt], suspect=p.suspect[bt],
                             **{k: v[bt] for k, v in cost_model.items()})  # fmt: skip
        model = model.window(dates[0], dates[-1])

    # legs: excess return over the equal-weighted market of each side
    held_prev = np.zeros_like(w_best)
    held_prev[1:] = w_best[:-1]
    ex = np.nan_to_num(p.ret[bt] - mkt[bt, None])
    in_window = slice(lo - bt.start, hi + 1 - bt.start)
    long_leg = (np.clip(held_prev, 0, None) * ex).sum(axis=1)[in_window]
    short_leg = (np.clip(held_prev, None, 0) * ex).sum(axis=1)[in_window]

    # --- by year and by liquidity tercile
    years = dates.astype("datetime64[Y]").astype(int) + 1970
    by_year = []
    for y in np.unique(years):
        sel = years == y
        by_year.append(
            {
                "year": int(y),
                "ic": float(np.nanmean(ic1[sel])),
                "sharpe_net": _sharpe(wr_best.net[sel]),
                "sharpe_gross": _sharpe(wr_best.gross[sel]),
            }
        )
    liq = ctx.get("liq_rank63", lambda: ctx.rank(ctx.dv_mean(63)))[rows]
    fwd1_index = _forward_ranked(ctx, 1, rows, hi)
    by_size = {}
    for name, (a_, b_) in {
        "low": (-0.51, -1 / 6),
        "mid": (-1 / 6, 1 / 6),
        "high": (1 / 6, 0.51),
    }.items():
        ic = rank_ic(xw, None, (liq >= a_) & (liq < b_), x_index=x_index, fwd_index=fwd1_index)
        by_size[name] = float(np.nanmean(ic))

    attribution = risk.attribute(wr_best.gross, wr_best.net, risk.factor_returns(ctx)[rows])

    pos_years = float(np.mean([r["ic"] > 0 for r in by_year])) if by_year else float("nan")
    summary = {
        "ic_mean": ic_mean,
        "ic_ir_ann": ic_mean / ic_sd * np.sqrt(ANN) if ic_sd > 0 else float("nan"),
        "ic_t_nw": ic_t,
        "ic_pos_years": pos_years,
        "coverage": coverage,
        "halflife": h_best,
        "sharpe_net": best["sharpe_net"],
        "sharpe_gross": best["sharpe_gross"],
        "sharpe_gross_h0": by_h[0]["sharpe_gross"],
        # t-stat of the mean unsmoothed gross daily P&L: the significance test for sparse
        # alphas, whose all-names IC is mostly noise (see ``sparse_stats``)
        "pnl_t_h0": stats.newey_west_t(results[0][1].gross, 10) if 0 in results else float("nan"),
        **sparse,
        "ann_ret_net": best["ann_ret_net"],
        "turnover": best["turnover"],
        "sharpe_net_lag1": _sharpe(lag1.net),
        "sharpe_net_model": _sharpe(model.net) if model is not None else float("nan"),
        "cost_model_ann": float(model.cost.mean() * ANN) if model is not None else float("nan"),
        "long_leg_ann": float(long_leg.mean() * ANN),
        "short_leg_ann": float(short_leg.mean() * ANN),
        "beta": best["beta"],
        **attribution,
    }
    pnl = pl.DataFrame(pnl_cols).with_columns(pl.col("date").cast(pl.Date))
    pnl = pnl.with_columns(
        pl.Series("net_best", wr_best.net), pl.Series("gross_best", wr_best.gross)
    )
    log.info("%s %s: net Sharpe %.2f (h=%g) in %.0fs", a.name, window, best["sharpe_net"],
             h_best, time.time() - t0)  # fmt: skip
    return Evaluation(
        alpha=a, window=window, start=str(dates[0]), end=str(dates[-1]), summary=summary,
        by_halflife=by_h, decay=decay, by_year=by_year, by_size=by_size, pnl=pnl,
        meta={"seconds": round(time.time() - t0, 1)},
    )  # fmt: skip


# --------------------------------------------------------------------------- registry


def config_hash(a: Alpha, halflives) -> str:
    src = a.fn.__code__.co_code + repr(a.fn.__code__.co_consts).encode()
    cfg = {"neutral": a.neutral, "halflives": list(halflives)}
    if a.scale != "rank":  # keeps the hashes of earlier rank-scaled trials
        cfg["scale"] = a.scale
    if a.transform != "rank":  # likewise for the rank transform
        cfg["transform"] = a.transform
    if a.transform == "z":  # z trials before 2026-12-14 winsorised zeros too
        cfg["winsor"] = "nonzero"
    blob = json.dumps(cfg).encode() + src
    return hashlib.sha1(blob).hexdigest()[:12]


def record(ev: Evaluation, halflives=HALFLIVES) -> str:
    """Append the evaluation to the trial registry and store its daily P&L. Safe to call
    from several processes at once (``slots.registry_lock``)."""
    from veyra.research import slots

    with slots.registry_lock():
        return _record(ev, halflives)


def _record(ev: Evaluation, halflives=HALFLIVES) -> str:
    REGISTRY_DIR.mkdir(parents=True, exist_ok=True)
    h = config_hash(ev.alpha, halflives)
    now = datetime.now(UTC).isoformat(timespec="seconds")
    rev = _git_rev()
    rows = [
        {
            "created": now,
            "git": rev,
            "alpha": ev.alpha.name,
            "family": ev.alpha.family,
            "idea": ev.alpha.idea,
            "window": ev.window,
            "config": h,
            "neutral": ev.alpha.neutral,
            "halflife": float(r["halflife"]),
            "headline": r["halflife"] == ev.summary["halflife"],
            "sharpe_net": float(r["sharpe_net"]),
            "sharpe_gross": float(r["sharpe_gross"]),
            "turnover": float(r["turnover"]),
            "ic_mean": ev.summary["ic_mean"],
            "ic_t_nw": ev.summary["ic_t_nw"],
        }  # fmt: skip
        for r in ev.by_halflife
    ]
    new = pl.DataFrame(rows)
    if RUNS_PATH.exists():
        new = pl.concat([pl.read_parquet(RUNS_PATH), new], how="diagonal_relaxed")
    new.write_parquet(RUNS_PATH)
    pdir = REGISTRY_DIR / "pnl" / ev.window
    pdir.mkdir(parents=True, exist_ok=True)
    ev.pnl.write_parquet(pdir / f"{ev.alpha.name}.parquet")
    summ = REGISTRY_DIR / f"summary_{ev.window}.parquet"
    row = pl.DataFrame(
        [{"alpha": ev.alpha.name, "family": ev.alpha.family, "idea": ev.alpha.idea,
          "neutral": ev.alpha.neutral, "config": h, "created": now, "git": rev,
          **{k: float(v) for k, v in ev.summary.items()},
          "decay": json.dumps([round(d, 5) for d in ev.decay]),
          "by_size": json.dumps(ev.by_size), "by_year": json.dumps(ev.by_year)}]
    )  # fmt: skip
    if summ.exists():
        old = pl.read_parquet(summ).filter(pl.col("alpha") != ev.alpha.name)
        row = pl.concat([old, row], how="diagonal_relaxed")
    row.write_parquet(summ)
    return h


def trials(window: str = "is") -> pl.DataFrame:
    """Every configuration ever evaluated in the window (one row per alpha config and
    half-life, latest run kept)."""
    if not RUNS_PATH.exists():
        return pl.DataFrame()
    return (
        pl.read_parquet(RUNS_PATH)
        .filter(pl.col("window") == window)
        .sort("created")
        .unique(["alpha", "config", "halflife"], keep="last")
    )
