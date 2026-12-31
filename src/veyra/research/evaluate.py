"""Alpha evaluation harness: one standard tear sheet per alpha, every run logged.

Pipeline for an alpha's raw score (T, N):
1. restrict to the tradable universe (members, one line per company) and rank each session;
2. neutralise: demean within 2-digit SIC (``industry``) or overall (``market``); with
   ``+style`` also regress out beta, volatility and size, or with ``+style:<set>`` another
   factor set (``veyra.research.risk``);
3. smooth with an EWMA of half-life h (h = 0 means none; a name's smoothed score expires
   after ``MAX_GAP_HALFLIVES`` half-lives without a score), re-neutralise, scale to gross 1
   (half long, half short): these are the target weights, traded at the same close. The
   style exposures and volatilities the weights of session t are built from are those of
   session t - ``ctx.style_lag`` (t - 1 on the close panel: a weight is decided at 15:30, before
   the close of t, decision 1);
4. backtest at the headline 5 bps per side (and with the name-level cost model, and with a
   one-session lag), and measure the rank IC of the unsmoothed score against returns 1..20
   sessions ahead;
5. attribute the daily P&L to the market and style factor returns (R², correlations, and the
   Sharpe of what the factors do not explain), and separately to a momentum and a short-term
   reversal factor (``veyra.research.mrfactors``: the residual Sharpe of decision 11);
6. attribute the gross P&L by name, by side, by liquidity tercile and by year, at h0 and at
   the best-gross half-life, and recompute it with returns clipped at +-30% (``ATTRIBUTION``
   ``attribute_pnl``: how a few names or bad bars can carry a result).

Two headline half-lives: the best-gross one (``halflife_gross``, ``sharpe_gross_best``: the
user judges alphas on gross) and the best-net one (``halflife``, ``sharpe_gross``,
``sharpe_net`` and the columns derived from that book, kept as they were).

Two-way evaluation (decision 5 of docs/alpha_research/decisions.md): an alpha can also be
evaluated under its other neutralisation, style-neutral ("industry+style") against
industry-only ("industry"; "market" for market-neutral alphas). The headline is the
industry-only version for a ``style_thesis`` alpha and the style-neutral one for every other
(``neutral_pair``); the other version is reported beside it (``Evaluation.other``). It is on
by default for new-round alphas (``r2_`` names) and style theses, opt-in for the rest
(``two_way_default``). ``style_split`` puts the two side by side for a summary table: a
much higher industry-only result means the edge is a style exposure.

Precision (decision 12): on a float32 panel the prepared score, the weights, the backtest's
scratch arrays and the attribution's working arrays are float32 (a float64 alpha score is
ranked in float64 and stored as float32 ranks); regressions (the style neutralisation, the
factor attributions), P&L sums, Sharpe ratios and ICs are in float64.

Only the window being evaluated is reported, and forward returns past its end are not used,
so an in-sample run never sees holdout returns. Every evaluation is appended to the trial
registry (``registry`` under ``panel.research_dir()``, one per universe), which the deflated
Sharpe uses to count trials: every row counts, re-runs included (``trials``); nothing is
overwritten. Every row carries the stamp of the panel it was computed on (``panel``,
``current_panel``); ``summary(window)`` gives the latest summary row of each alpha evaluated on
the current panel (``all_panels=True``: every panel, flagged).
"""

from __future__ import annotations

import dataclasses
import hashlib
import inspect
import json
import logging
import math
import os
import re
import subprocess
import sys
import time
import warnings
from dataclasses import dataclass, field, replace
from datetime import UTC, datetime
from functools import cache as functools_cache
from functools import partial as functools_partial

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research import backtest, mrfactors, ops, ph, risk, sources, stats, views
from veyra.research.alphas import Alpha, Ctx
from veyra.research.panel import WINDOWS, Panel, research_dir  # noqa: F401 (tests patch WINDOWS)

log = logging.getLogger(__name__)

HALFLIVES = (0, 2, 5, 10, 20, 40, 60)  # 40 and 60 added 2026-12-17 (decision 11)
COST_BPS = 5.0
DECAY_MAX = 20
MIN_NAMES_IC = 50
MIN_NAMES_EVENT_IC = 10  # event IC (sparse alphas): sessions with fewer scored names skipped
SPARSE = 0.5  # an alpha is sparse when on average more than half its names score exactly 0
REGISTRY_DIR = research_dir() / "registry"
RUNS_PATH = REGISTRY_DIR / "runs.parquet"
ANN = backtest.TRADING_DAYS
# EWMA smoothing: a name's smoothed score is dropped after this many half-lives without a new
# score (``ops.ewm(max_gap=...)``), and a later score starts a new mean. At two half-lives a
# mean that kept decaying through the gap would hold a quarter of its last value; carrying it
# at full strength any longer (before 2026-12-17: for ever) holds a stale position.
MAX_GAP_HALFLIVES = 2.0
# In-sample trials of the top-1000 research (registry under data/research, git tag
# u1000-final): distinct alpha configurations x half-lives, as that registry counted them
# (13,946 evaluation rows). Shown beside this universe's count for information; not added to it.
PRIOR_U1000_IS_TRIALS = 11_336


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
    # the same alpha under its other neutralisation (two-way evaluation), or None
    other: Evaluation | None = None
    # gross P&L attribution ({"best_gross": ..., "h0": ...}, see ``attribute_pnl``)
    attribution: dict = field(default_factory=dict)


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


STYLED, PLAIN = "styled", "plain"  # the two versions of a two-way evaluation


def version(neutral: str) -> str:
    """``"styled"`` when ``neutral`` regresses out styles, else ``"plain"`` (industry or
    market only)."""
    return STYLED if parse_neutral(neutral)[1] else PLAIN


def neutral_pair(a: Alpha) -> tuple[str, str]:
    """(headline, other) neutralisations of ``a``. A ``style_thesis`` alpha is judged on its
    plain version (its base, "industry" or "market"), with the styled one beside it; any
    other alpha on its own ``neutral``, with the opposite version beside it ("industry" for
    "industry+style" or "industry+style:<set>", "industry+style" for "industry")."""
    base, styles = parse_neutral(a.neutral)
    styled = a.neutral if styles else f"{base}+style"
    if a.style_thesis:
        return base, styled
    return a.neutral, (base if styles else styled)


def two_way_default(a: Alpha) -> bool:
    """Whether ``evaluate`` runs both neutralisations when not told: yes for new-round
    alphas (``r2_`` names, decision 7) and style theses, except library variants
    (``<alpha>.<variant>``), which exist to force one neutralisation."""
    return (a.name.startswith("r2_") or a.style_thesis) and "." not in a.name


def other_alpha(a: Alpha) -> Alpha:
    """``a`` under its other neutralisation, evaluated as a plain (non-thesis) alpha."""
    return replace(a, neutral=neutral_pair(a)[1], style_thesis=False)


def neutralise(
    x: np.ndarray, ctx: Ctx, neutral: str, first_row: int = 0, rows: slice | None = None
) -> np.ndarray:
    """Neutralised x; rows before ``first_row`` (and, with styles, ``ctx.start_row``) may be
    left NaN, since each row is neutralised on its own. With ``rows`` (a slice of the panel's
    rows), ``x`` holds only those rows, and so does the result."""
    base, styles = parse_neutral(neutral)
    if styles:
        return risk.neutralise(x, ctx, base, styles, first_row, rows=rows)
    sl = slice(0, x.shape[0]) if rows is None else rows
    m = risk.by_rows(ctx, "univ")[sl] & np.isfinite(x)
    if base == "industry":
        out = ops.cs_demean(x, m, risk.by_rows(ctx, "sic")[sl],
                            first_row=max(first_row - sl.start, 0))  # fmt: skip
    else:
        out = ops.cs_demean(x, m)
    # what is left of equal scores is rounding noise: no view (``risk.NOISE``)
    tiny = risk.NOISE * np.max(np.abs(x), axis=1, keepdims=True, where=m, initial=0.0)
    out[np.abs(out) <= tiny] = 0.0
    return out


def transformed(raw: np.ndarray, ctx: Ctx, transform: str = "rank") -> np.ndarray:
    """The universe-restricted cross-sectional transform of ``raw`` that ``prepare``
    neutralises (computed once for both versions of a two-way evaluation). The rank is
    taken on each session's universe names only (``ops.Packed``): the same ranks as over the
    full row, on about 2,000 columns instead of N. The result is in the context's float type
    (``Ctx.float_dtype``) whatever the raw score's: a float64 score is ranked in float64."""
    m = ctx.univ & np.isfinite(raw)
    dt = ctx.float_dtype
    if transform == "rank":
        lay = univ_packed(ctx)
        return lay.scatter(
            ops.cs_rank(lay.gather(raw), lay.gather(m, False)).astype(dt, copy=False)
        )
    if transform == "z":
        z = ops.cs_zscore(ops.cs_winsorize(raw, 0.01, m, nonzero=True), m, clip=3.0)
        return z.astype(dt, copy=False)
    raise ValueError(f"unknown transform {transform!r}")


def prepare(
    raw: np.ndarray, ctx: Ctx, neutral: str, transform: str = "rank",
    t: np.ndarray | None = None, gated: bool = False,
) -> np.ndarray:  # fmt: skip
    """Universe-restricted, transformed and neutralised score; NaN outside the universe.
    ``transform`` "rank" ranks the score; "z" winsorises its non-zero values at their
    1st/99th percentiles (so a sparse score keeps its events) and takes a z-score clipped
    at +-3 (see ``Alpha.transform``). ``t``: ``transformed(raw, ctx, transform)`` when
    already computed. ``gated`` (``Alpha.gated``): the scored names are neutralised among
    themselves as usual, and the universe names without a score get 0 (no view) instead of
    NaN, on every row that was neutralised."""
    if t is None:
        t = transformed(raw, ctx, transform)
    out = neutralise(t, ctx, neutral)
    if gated:
        done = np.isfinite(out).any(axis=1, keepdims=True)
        out[done & risk.by_rows(ctx, "univ") & ~np.isfinite(out)] = 0.0
    return out


def neutralise_gated(
    x: np.ndarray, ctx: Ctx, neutral: str, first_row: int = 0, rows: slice | None = None
) -> np.ndarray:
    """``neutralise`` over the names whose value is not exactly 0; universe names at 0 stay
    0 (no position), on every row that was neutralised. For the weights of conditioned
    alphas (``Alpha.gated``): the names outside the subset (0 after ``prepare``, and while
    their smoothed score has not moved off 0) neither take weight nor move the industry and
    style means of the names that do."""
    sl = slice(0, x.shape[0]) if rows is None else rows
    out = neutralise(np.where(x != 0, x, np.nan), ctx, neutral, first_row, rows=rows)
    done = np.isfinite(out).any(axis=1, keepdims=True)
    out[done & (x == 0) & risk.by_rows(ctx, "univ")[sl]] = 0.0
    return out


def univ_packed(ctx: Ctx) -> ops.Packed:
    """The universe's columns of every session, packed (``ops.Packed``)."""
    return ctx.get("univ_packed", lambda: ops.Packed(ctx.univ))


VOL_FLOOR_Q = 0.10  # vol scaling: volatilities below this cross-sectional quantile are raised


def inverse_vol(ctx: Ctx) -> np.ndarray:
    """1 / 63-session volatility as of ``ctx.style_lag`` sessions before (the close of t-1 on
    the close panel), floored at the session's ``VOL_FLOOR_Q`` quantile across the universe so
    quiet names do not take outsized positions."""

    lag = ctx.style_lag

    def f():
        vol = ops.delay(ctx.vol63, lag) if lag else ctx.vol63  # known at the decision
        v = np.where(ctx.univ, vol, np.nan)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            floor = np.nanquantile(v, VOL_FLOOR_Q, axis=1, keepdims=True)
        v = np.maximum(v, floor)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(v > 0, 1.0 / v, np.nan)

    return ctx.get(f"inverse_vol_lag{lag}", f)


def weights(
    x: np.ndarray, ctx: Ctx, neutral: str, halflife: float, scale: str = "rank",
    first_row: int = 0, rows: slice | None = None, gated: bool = False,
) -> np.ndarray:  # fmt: skip
    """Positions from a prepared score: smoothed, optionally divided by volatility,
    neutralised again (so the scaling does not reintroduce industry or style exposure),
    gross 1. The smoothing uses the whole history, and a name's smoothed score expires after
    ``max_gap(halflife)`` sessions without a score; with ``first_row`` only later rows are
    neutralised (earlier ones may be left empty). With ``rows`` (a slice of the panel's rows)
    only those rows are returned, and only they are neutralised and scaled. ``gated``
    (``Alpha.gated``): names whose smoothed score is exactly 0 hold no position."""
    neut = neutralise_gated if gated else neutralise
    gap = max_gap(halflife)
    if rows is None:
        s = ops.ewm(x, halflife, max_gap=gap) if halflife else x
        s = np.where(ctx.univ, s, np.nan)
        if scale == "vol":
            s = s * inverse_vol(ctx)
        return ops.cs_scale(neut(s, ctx, neutral, first_row), 1.0)
    s = ops.ewm(x, halflife, max_gap=gap, rows=rows) if halflife else x[rows]
    s = np.where(risk.by_rows(ctx, "univ")[rows], s, np.nan)
    if scale == "vol":
        s *= inverse_vol(ctx)[rows]
    return ops.cs_scale(neut(s, ctx, neutral, first_row, rows=rows), 1.0)


def max_gap(halflife: float) -> int:
    """Sessions an EWMA-smoothed score is carried without a new score: ``MAX_GAP_HALFLIVES``
    half-lives, rounded up (at least 1)."""
    return max(1, math.ceil(MAX_GAP_HALFLIVES * halflife))


IC_BLOCK = 16  # rows per block in ``rank_ic`` (small temporaries; the result does not depend on it)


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
    return is ranked over many sets of names; with ``fwd_index`` given, ``fwd`` may be None.
    Any column layout works (e.g. ``ops.Packed``) as long as x, fwd and mask share it."""
    m = np.isfinite(x) & (fwd_index.ok if fwd is None else np.isfinite(fwd))
    if mask is not None:
        m &= mask
    xi, fi = x_index or ops.RankIndex(x), fwd_index or ops.RankIndex(fwd)
    T = m.shape[0]
    ic = np.empty(T)
    n = np.empty(T, dtype=np.int32)
    for lo in range(0, T, IC_BLOCK):
        sl = slice(lo, min(lo + IC_BLOCK, T))
        # Spearman = Pearson on ranks; centred integer ranks (0 off the mask) give it directly.
        # Their products and sums are exact in float64, so blocks change nothing.
        cx, n[sl] = xi.centred(m[sl], rows=sl)
        cf, _ = fi.centred(m[sl], rows=sl)
        cx, cf = cx.astype(np.float64), cf.astype(np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            ic[sl] = np.einsum("ij,ij->i", cx, cf) / np.sqrt(
                np.einsum("ij,ij->i", cx, cx) * np.einsum("ij,ij->i", cf, cf)
            )
    ic[n < min_names] = np.nan
    return ic


def sparse_stats(
    raw: np.ndarray, xw: np.ndarray, x_index: ops.RankIndex, ctx: Ctx, rows: slice, fwd1,
    packed: ops.Packed | None = None,
) -> dict:  # fmt: skip
    """How sparse the raw score is on the window (mean share of universe names scored
    exactly 0) and the rank IC computed over the scored (non-zero) names only. For a sparse
    alpha the all-names IC mostly ranks the leftovers of neutralisation on unscored names,
    so this event IC, and the t-stat of the P&L itself, are the ones to read. With
    ``packed`` (the universe layout of ``rows``), ``xw``, ``x_index`` and ``fwd1`` are in that
    layout."""
    if packed is None:
        ru = np.where(ctx.univ[rows] & np.isfinite(raw[rows]), raw[rows], np.nan)
    else:  # the universe's names only: the same values, packed
        ru = packed.gather(raw[rows])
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
    f = np.full(ret.shape, np.nan, dtype=ops.out_dtype(ret))
    f[: ret.shape[0] - k] = ret[k:]
    f[max(last_row - k + 1, 0) :] = np.nan
    return f


def _forward_ranked(ctx: Ctx, k: int, rows: slice, last_row: int, packed: bool = True):
    """``RankIndex`` of the window rows of the k-session forward return (cut at
    ``last_row``): the same for every alpha, so built once per process, and kept in the
    derived disk cache (``veyra.research.derived``, keys ``fwdrank_*``) so that evaluation
    processes share one copy. ``packed``: in the universe layout of the rows
    (``univ_packed``), else on all N columns (not kept on disk)."""
    tag = f"{k}_{rows.start}_{rows.stop}_{last_row}"
    if not packed:
        return ctx.get(f"fwd_ranked_{tag}",
                       lambda: ops.RankIndex(_forward(ctx.p.ret, k, last_row)[rows]))  # fmt: skip

    def f():
        built = {}

        def part(name):
            if not built:
                lay = univ_packed(ctx).rows(rows)
                built["r"] = ops.forward_rank_index(ctx.p.ret, lay, rows, k, last_row)
            r = built["r"]
            return r.ok if name == "ok" else r.packed()

        ok = ctx.get(f"fwdrank_{tag}_ok", lambda: part("ok"))
        idx = ctx.get(f"fwdrank_{tag}_idx", lambda: part("idx"))
        return ops.RankIndex.from_arrays(ok, idx)

    return ctx.get(f"fwd_index_{tag}", f)


def window_rows(p: Panel, window: str) -> tuple[int, int]:
    """First and last panel rows of ``window``."""
    start, end = ph.window(window)
    lo, hi = p.index(start), p.index(end)
    if p.dates[lo] < np.datetime64(start, "D"):
        lo += 1
    return lo, hi


def warm(ctx: Ctx, windows: tuple[str, ...] = ("is",), neutrals: tuple[str, ...] = ()) -> None:
    """Build the shared arrays every evaluation reads, so that parallel evaluation processes
    find them in the derived disk cache instead of each building them: the style exposures
    of ``neutrals`` (default: the core set) at the weights' lag, the factor returns, the
    momentum and reversal factor returns of each neutralisation (default: industry+style and
    industry), the liquidity ranks and each window's forward rank indexes."""
    styles = set(risk.NEUTRAL_STYLES)
    for n in neutrals:
        styles |= set(parse_neutral(n)[1])
    for s in sorted(styles):
        risk.exposure(ctx, s, ctx.style_lag)
    risk.factor_returns(ctx)
    for n in neutrals or ("industry+style", "industry"):
        mrfactors.returns(ctx, n)
    ctx.liq_rank(63)
    for w in windows:
        lo, hi = window_rows(ctx.p, w)
        for k in range(1, DECAY_MAX + 1):
            _forward_ranked(ctx, k, slice(lo, hi + 1), hi)


BACKTEST_MARGIN = 5  # rows before the window a backtest needs (held, drifted, lag 1)


def _git_rev() -> str:
    try:
        return subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
            cwd=config.PROJECT_ROOT, timeout=5,
        ).stdout.strip()  # fmt: skip
    except Exception:
        return ""


# --------------------------------------------------------------------------- attribution

ATTR_TOP = 10  # names and name-days listed
ATTR_TOP_Q = 0.01  # share of P&L from the top 1% of name-days by size of contribution
CLIP_RET = 0.30  # clipped check: daily returns winsorised at +-30% per name-day
SIZE_BUCKETS = {"low": (-0.51, -1 / 6), "mid": (-1 / 6, 1 / 6), "high": (1 / 6, 0.51)}
_TICKERS: dict = {}


def _share(part: float, total: float) -> float:
    return float(part / total) if total != 0 and np.isfinite(total) else float("nan")


def tickers(ids: list[str], on: list) -> list[str | None]:
    """Ticker of each security id on each date (``clean/ticker_map.parquet``), for reading
    attribution tables; None where unknown or when the map is unavailable."""
    if "map" not in _TICKERS:
        try:
            from veyra.clean import identity

            _TICKERS["map"] = identity.load_ticker_map().select(
                "security_id", "ticker", "start_date", "end_date")  # fmt: skip
        except Exception:  # noqa: BLE001 - a lookup for display only
            _TICKERS["map"] = None
    tm = _TICKERS["map"]
    if tm is None or not ids:
        return [None] * len(ids)
    sub = tm.filter(pl.col("security_id").is_in(list(set(ids))))
    out = []
    for sid, d in zip(ids, on, strict=True):
        d = np.datetime64(d, "D").astype(object)
        m = sub.filter(
            (pl.col("security_id") == sid) & (pl.col("start_date") <= d)
            & (pl.col("end_date").is_null() | (pl.col("end_date") >= d))
        )  # fmt: skip
        out.append(m["ticker"][-1] if m.height else None)
    return out


def _legs(w: np.ndarray, ex: np.ndarray, lo: int, hi: int) -> tuple[np.ndarray, np.ndarray]:
    """Per row lo..hi-1: the P&L on ``ex`` (returns in excess of the market) of the names
    held long and of those held short in the book ``w`` of the previous close (none before
    row 0)."""
    long, short = np.empty(hi - lo), np.empty(hi - lo)
    for a in range(lo, hi, backtest.BLOCK):
        b = min(a + backtest.BLOCK, hi)
        wp, e = backtest._held_rows(w, a - 1, b - 1), ex[a:b]
        long[a - lo : b - lo] = (np.maximum(wp, 0) * e).sum(axis=1, dtype=np.float64)
        short[a - lo : b - lo] = (np.minimum(wp, 0) * e).sum(axis=1, dtype=np.float64)
    return long, short


def attribute_pnl(
    w: np.ndarray, halflife: float, shared: dict, ctx: Ctx, p: Panel, bt: slice, rows: slice
) -> dict:
    """Gross P&L of the book ``w`` (weights on rows ``bt``) attributed on the window ``rows``.

    A name-day's contribution is ``w[t-1] * ret[t]``, the backtest's own gross accounting, so
    the contributions of a session sum to its gross P&L.

    - ``names``: the ``ATTR_TOP`` names with the largest total contribution in absolute value
      (``pnl_ann``: their contribution a year; ``share``: of the total gross P&L, signed);
      ``top10_names_share`` sums those shares.
    - ``name_days``: the ``ATTR_TOP`` largest single name-day contributions, with the weight
      held, the return earned and the ``suspect`` flag: bad bars show up here.
      ``top1pct_share``: the part of the total gross P&L earned on the top 1% of name-days by
      absolute contribution (``top1pct_abs_share``: of the sum of absolute contributions).
    - ``sides``: ``long_ann`` / ``short_ann``, the P&L a year of the names held long and of
      those held short, each measured against the equal-weighted market (the convention of
      the summary's ``long_leg_ann`` / ``short_leg_ann``: a side is positive when it made
      money, the long side when its names beat the market, the short side when its names
      lagged it). The book is dollar-neutral, so the two add up to the gross P&L;
      ``long_share`` is the long side's part of it. ``long_raw_ann`` / ``short_raw_ann`` are
      the same without the market taken out (they carry the market's drift).
    - ``size``: the P&L of the names in each liquidity tercile (63-session dollar volume as of
      the session the weight was decided), its share, return a year and Sharpe.
    - ``clipped``: the gross Sharpe with every daily return winsorised at +-``CLIP_RET``."""
    r = shared["returns"].r
    lo, hi = rows.start - bt.start, rows.stop - bt.start
    f8 = np.float64  # P&L sums in double precision (the arrays may be float32)
    dates = p.dates[rows]
    n, N = hi - lo, w.shape[1]
    liq = ctx.liq_rank(63)
    g, gc, long_d, short_d = np.empty(n), np.empty(n), np.empty(n), np.empty(n)
    by_size = {name: (np.empty(n), np.empty(n)) for name in SIZE_BUCKETS}
    tot, held = np.zeros(N), np.zeros(N, dtype=np.int64)
    nz, vals = [], []  # position on the window (row * N + column) and value of each non-zero
    for a in range(lo, hi, backtest.BLOCK):  # blocks of rows: small temporaries, same sums
        b = min(a + backtest.BLOCK, hi)
        k = slice(a - lo, b - lo)
        wp = backtest._held_rows(w, a - 1, b - 1)  # the book held over each row
        c = wp * r[a:b]
        g[k] = c.sum(axis=1, dtype=f8)
        c8 = c.astype(f8)
        c8[0] += tot  # one running sum down the window, whatever the blocks
        tot = c8.sum(axis=0)
        held += np.count_nonzero(wp, axis=0)
        flat = np.flatnonzero(c)
        nz.append(flat + (a - lo) * N)
        vals.append(c.reshape(-1)[flat].astype(f8))
        long_d[k] = (c * (wp > 0)).sum(axis=1, dtype=f8)
        short_d[k] = (c * (wp < 0)).sum(axis=1, dtype=f8)
        # liquidity as of the session the weight was decided (none before the panel starts)
        first = bt.start + a - 1
        lq = liq[max(first, 0) : first + b - a]
        if first < 0:
            lq = np.concatenate([np.full((1, N), np.nan, dtype=liq.dtype), lq])
        for name, (a_, b_) in SIZE_BUCKETS.items():
            m = (lq >= a_) & (lq < b_)
            by_size[name][0][k] = (c * m).sum(axis=1, dtype=f8)
            by_size[name][1][k] = np.abs(wp * m).sum(axis=1, dtype=f8)
        gc[k] = (wp * np.clip(r[a:b], -CLIP_RET, CLIP_RET)).sum(axis=1, dtype=f8)
    total = float(g.sum())
    nz, vals = np.concatenate(nz), np.concatenate(vals)

    # by name
    order = [i for i in np.argsort(-np.abs(tot), kind="stable")[:ATTR_TOP] if tot[i] != 0]
    s0 = max(lo - 1, 0)  # first row of ``w`` held on the window, over row s0 + 1
    last_held = [int(np.flatnonzero(w[s0 : hi - 1, i])[-1]) + s0 + 1 - lo for i in order]
    tick = tickers([p.ids[i] for i in order], [dates[j] for j in last_held])
    names = [
        {"id": p.ids[i], "ticker": tk, "pnl_ann": float(tot[i] / n * ANN),
         "share": _share(tot[i], total), "days_held": int(held[i])}
        for i, tk in zip(order, tick, strict=True)
    ]  # fmt: skip

    # by name-day
    absv = np.abs(vals)
    k = max(1, math.ceil(ATTR_TOP_Q * len(vals))) if len(vals) else 0
    top = np.argpartition(-absv, k - 1)[:k] if 0 < k < len(vals) else np.arange(len(vals))
    top1 = _share(vals[top].sum(), vals.sum()) if len(vals) else float("nan")
    top1_abs = _share(absv[top].sum(), absv.sum()) if len(vals) else float("nan")
    big = top[np.argsort(-absv[top], kind="stable")][:ATTR_TOP]
    tt, ii = np.divmod(nz[big], N)
    sus = p.suspect[rows]
    tick = tickers([p.ids[i] for i in ii], [dates[t] for t in tt])
    name_days = [
        {"date": str(dates[t]), "id": p.ids[i], "ticker": tk,
         "weight": float(w[lo + t - 1, i]), "ret": float(r[lo + t, i]),
         "pnl": float(w[lo + t - 1, i] * r[lo + t, i]),
         "share": _share(w[lo + t - 1, i] * r[lo + t, i], total), "suspect": bool(sus[t, i])}
        for t, i, tk in zip(tt, ii, tick, strict=True)
    ]  # fmt: skip
    del nz, vals, absv

    # by side
    long_ex, short_ex = _legs(w, shared["ex"], lo, hi)
    sides = {
        "long_ann": float(long_ex.mean() * ANN), "short_ann": float(short_ex.mean() * ANN),
        "long_share": _share(long_ex.sum(), long_ex.sum() + short_ex.sum()),
        "sharpe_long": backtest.sharpe(long_ex), "sharpe_short": backtest.sharpe(short_ex),
        "long_raw_ann": float(long_d.mean() * ANN), "short_raw_ann": float(short_d.mean() * ANN),
    }  # fmt: skip

    size = [
        {"bucket": name, "share": _share(d.sum(), total), "ann": float(d.mean() * ANN),
         "sharpe": backtest.sharpe(d), "gross_exposure": float(e.mean())}
        for name, (d, e) in by_size.items()
    ]  # fmt: skip

    clipped = {"sharpe_gross": backtest.sharpe(gc), "ann_gross": float(gc.mean() * ANN),
               "ann_gross_unclipped": float(g.mean() * ANN)}  # fmt: skip
    return {
        "halflife": halflife, "sharpe_gross": backtest.sharpe(g), "names": names,
        "top10_names_share": float(sum(x["share"] for x in names)) if names else float("nan"),
        "name_days": name_days, "top1pct_share": top1, "top1pct_abs_share": top1_abs,
        "sides": sides, "size": size, "clipped": clipped,
    }  # fmt: skip


# --------------------------------------------------------------------------- evaluation


def evaluate(
    a: Alpha,
    p: Panel,
    ctx: Ctx,
    window: str = "ex",
    *,
    halflives: tuple[float, ...] = HALFLIVES,
    cost_model: dict[str, np.ndarray] | None = None,
    raw: np.ndarray | None = None,
    x: np.ndarray | None = None,
    two_way: bool | None = None,
    t: np.ndarray | None = None,
) -> Evaluation:
    """Evaluate ``a`` on ``window``. ``raw`` (the alpha's score) and ``x`` (its prepared
    score, ``prepare(raw, ...)``) are computed when not given; ``t``
    (``transformed(raw, ...)``) is shared by both versions of a two-way evaluation.

    The headline half-life is the one with the best net Sharpe among ``halflives``. Nothing
    dated on or after ``ph.HARD_STOP`` is read.

    The headline neutralisation is ``neutral_pair(a)[0]`` (``a.neutral`` for a registered
    alpha). With ``two_way`` (None: ``two_way_default(a)``) the alpha is evaluated under the
    other one too, returned as ``.other``.

    ``p`` gives the returns the books earn (P&L, Sharpe ratios, turnover, costs, attribution
    by name, side and size). The ICs and their decay, the market, and the momentum, reversal
    and style factor returns come from the context's own panel (``ctx.p``). They are one
    panel in the library, but not in ``exec1530`` and the 15:30 strategies, where ``p`` holds
    the fill returns and ``ctx.p`` runs 15:30 to 15:30: there the ICs do not depend on the
    fill."""
    headline, _ = neutral_pair(a)
    if headline != a.neutral:  # a style thesis built with a styled neutral by hand
        a, x = replace(a, neutral=headline), None
    if two_way is None:
        two_way = two_way_default(a)
    # A result covering 2022-2023 (an "is" or "cf" window) is a confirmation view (decision
    # 9). Logged before anything is computed: ``_evaluate`` logs each version's net Sharpe as
    # soon as it has it, and a run that fails half-way has still looked.
    lo, hi = window_rows(p, window)
    views.log_view("evaluate", a.name, window, p.dates[lo], p.dates[hi], two_way=bool(two_way))
    if two_way and raw is None:  # computed once for both versions
        raw = a.fn(p, ctx)
    if two_way and t is None:
        t = transformed(raw, ctx, a.transform)
    ev = _evaluate(a, p, ctx, window, halflives, cost_model, raw, x, t)
    if two_way:
        x = None  # the headline's prepared score is not needed any more
        other = _evaluate(other_alpha(a), p, ctx, window, halflives, cost_model, raw, None, t)
        ev.other = other
        ev.summary.update(_split(ev))
        ev.meta["seconds"] = round(ev.meta["seconds"] + other.meta["seconds"], 1)
    return ev


_BT: dict = {}  # backtest inputs of the last panel and rows evaluated (``_bt_inputs``)


def _bt_inputs(p: Panel, mkt: np.ndarray, bt: slice) -> dict:
    """Arrays every backtest of an evaluation on rows ``bt`` shares, built once per process:
    the prepared returns (``backtest.prepare_returns``), the returns in excess of the market
    (for the legs) and the suspect flags, all in C order (the panel is column-ordered)."""
    key = (bt.start, bt.stop)
    hit = _BT.get("key") == key and _BT.get("ret") is p.ret and _BT.get("mkt") is mkt
    if not hit:
        _BT.clear()
        ret = p.ret[bt]
        dt = ops.out_dtype(ret)  # float32 on a float32 panel (decision 12)
        _BT.update(
            key=key, ret=p.ret, mkt=mkt, returns=backtest.prepare_returns(ret),
            ex=np.ascontiguousarray(np.nan_to_num(ret - mkt[bt, None].astype(dt))),
            suspect=np.ascontiguousarray(p.suspect[bt]),
        )  # fmt: skip
    return _BT


def _evaluate(
    a: Alpha,
    p: Panel,
    ctx: Ctx,
    window: str,
    halflives: tuple[float, ...],
    cost_model: dict[str, np.ndarray] | None,
    raw: np.ndarray | None,
    x: np.ndarray | None,
    t: np.ndarray | None = None,
) -> Evaluation:
    t0 = time.time()
    lo, hi = window_rows(p, window)
    ph.guard(p.dates[hi], "last session evaluated")  # forward returns are cut at row hi
    rows = slice(lo, hi + 1)
    dates = p.dates[rows]

    if x is None:
        raw = a.fn(p, ctx) if raw is None else raw
        x = prepare(raw, ctx, a.neutral, a.transform, t, a.gated)
    # backtests only need the window and a few rows before it
    bt = slice(max(lo - BACKTEST_MARGIN, 0), hi + 1)
    coverage = float(np.nanmean(np.isfinite(x[rows]).sum(axis=1) / ctx.univ[rows].sum(axis=1)))

    # --- information coefficient (unsmoothed score)
    # A prepared score is NaN outside the universe, so the IC needs only each session's
    # universe names: ranks and correlations run on them, packed (``ops.Packed``), giving the
    # same numbers on about 2,000 columns instead of N. A score with values outside the
    # universe (one given by hand) is ranked on all N columns.
    xw = x[rows]
    univ_w = ctx.univ[rows]
    packed = None if (np.isfinite(xw) & ~univ_w).any() else univ_packed(ctx).rows(rows)
    if packed is not None:
        xw = packed.gather(xw)
    x_index = ops.RankIndex(xw)
    fwd = functools_partial(_forward_ranked, ctx, rows=rows, last_row=hi,
                            packed=packed is not None)  # fmt: skip
    decay = []
    ic1 = None
    for k in range(1, DECAY_MAX + 1):
        ic = rank_ic(xw, None, x_index=x_index, fwd_index=fwd(k))
        decay.append(float(np.nanmean(ic)))
        if k == 1:
            ic1 = ic
    ic_mean = float(np.nanmean(ic1))
    ic_sd = float(np.nanstd(ic1))
    ic_t = stats.newey_west_t(ic1, 10)
    sparse = (
        sparse_stats(raw, xw, x_index, ctx, rows, fwd(1), packed)
        if raw is not None
        else dict.fromkeys(
            ("sparsity", "ic_event_mean", "ic_event_t_nw", "ic_event_days"), float("nan")
        )  # fmt: skip
    )
    liq = ctx.liq_rank(63)[rows]
    if packed is not None:
        liq = packed.gather(liq)
    by_size = {}
    for name, (a_, b_) in SIZE_BUCKETS.items():
        ic = rank_ic(xw, None, (liq >= a_) & (liq < b_), x_index=x_index, fwd_index=fwd(1))
        by_size[name] = float(np.nanmean(ic))
    del xw, x_index, liq

    # --- portfolios
    mkt = ctx.mkt
    shared = _bt_inputs(p, mkt, bt)
    bt_kw = {"returns": shared["returns"], "suspect": shared["suspect"]}
    by_h = []
    pnl_cols = {"date": dates}
    results = {}
    w_best, best_score = None, None
    w_bg, bg_score, w_h0 = None, None, None  # best-gross and unsmoothed books (attribution)
    for h in halflives:
        w = weights(x, ctx, a.neutral, h, a.scale, first_row=bt.start, rows=bt, gated=a.gated)
        res = backtest.run(w, p.ret[bt], p.dates[bt], cost_bps=COST_BPS, **bt_kw)
        wr = res.window(dates[0], dates[-1])
        results[h] = wr
        st = backtest.stats(wr, mkt[rows])
        by_h.append(
            {
                "halflife": h,
                "sharpe_net": st["sharpe"],
                "sharpe_gross": backtest.sharpe(wr.gross),
                "ann_ret_net": st["ann_return"],
                "ann_ret_gross": st["gross_ann_return"],
                "cost_ann": st["cost_ann"],
                "turnover": st["turnover_daily"],
                "beta": st.get("beta", float("nan")),
            }
        )
        # keep only the weights of the best half-life so far (the first of equal ones, as max)
        score = np.nan_to_num(st["sharpe"], nan=-9)
        if best_score is None or score > best_score:
            w_best, best_score = w, score
        g_score = np.nan_to_num(by_h[-1]["sharpe_gross"], nan=-9)
        if bg_score is None or g_score > bg_score:
            w_bg, bg_score = w, g_score
        if h == 0:
            w_h0 = w
        del w
        pnl_cols[f"net_h{h:g}"] = wr.net
        pnl_cols[f"gross_h{h:g}"] = wr.gross
    best = max(by_h, key=lambda r: np.nan_to_num(r["sharpe_net"], nan=-9))
    h_best = best["halflife"]
    wr_best = results[h_best]
    best_g = max(by_h, key=lambda r: np.nan_to_num(r["sharpe_gross"], nan=-9))
    h_bg = best_g["halflife"]

    # --- sensitivities of the headline configuration
    lag1 = backtest.run(w_best, p.ret[bt], p.dates[bt], cost_bps=COST_BPS, lag=1, **bt_kw)
    lag1 = lag1.window(dates[0], dates[-1])
    model = None
    if cost_model is not None:
        model = backtest.run(w_best, p.ret[bt], p.dates[bt], **bt_kw,
                             **{k: v[bt] for k, v in cost_model.items()})  # fmt: skip
        model = model.window(dates[0], dates[-1])

    # legs: excess return over the equal-weighted market of each side, earned by the book
    # held at the previous close (none before the first row)
    long_leg, short_leg = _legs(w_best, shared["ex"], lo - bt.start, hi + 1 - bt.start)
    del w_best

    # --- attribution of the gross P&L (best-gross half-life and unsmoothed)
    attrib = {"best_gross": attribute_pnl(w_bg, h_bg, shared, ctx, p, bt, rows)}
    if w_h0 is not None:
        attrib["h0"] = attrib["best_gross"] if h_bg == 0 else attribute_pnl(
            w_h0, 0, shared, ctx, p, bt, rows)  # fmt: skip
    del w_bg, w_h0
    F_mr = mrfactors.returns(ctx, a.neutral)[rows]
    mr = mrfactors.resid(results[h_bg].gross, F_mr)
    mr_h0 = mrfactors.resid(results[0].gross, F_mr) if 0 in results else {}

    # --- by year
    years = dates.astype("datetime64[Y]").astype(int) + 1970
    by_year = []
    for y in np.unique(years):
        sel = years == y
        row = {
            "year": int(y),
            "ic": float(np.nanmean(ic1[sel])),
            "sharpe_net": backtest.sharpe(wr_best.net[sel]),
            "sharpe_gross": backtest.sharpe(wr_best.gross[sel]),
            # at the best-gross half-life and unsmoothed (added 2026-12-17)
            "sharpe_gross_bg": backtest.sharpe(results[h_bg].gross[sel]),
            "sharpe_net_bg": backtest.sharpe(results[h_bg].net[sel]),
        }
        if 0 in results:
            row["sharpe_gross_h0"] = backtest.sharpe(results[0].gross[sel])
            row["sharpe_net_h0"] = backtest.sharpe(results[0].net[sel])
        by_year.append(row)

    attribution = risk.attribute(wr_best.gross, wr_best.net, risk.factor_returns(ctx)[rows])

    pos_years = float(np.mean([r["ic"] > 0 for r in by_year])) if by_year else float("nan")
    ab, a0 = attrib["best_gross"], attrib.get("h0", {})
    summary = {
        # the gross headline: best-gross half-life (the user judges alphas on gross)
        "sharpe_gross_best": best_g["sharpe_gross"],
        "halflife_gross": h_bg,
        "sharpe_gross_h0": next(
            (r["sharpe_gross"] for r in by_h if r["halflife"] == 0), float("nan")
        ),
        # residual Sharpe after momentum and short-term reversal (decision 11)
        "mr_resid_sharpe": mr["mr_resid_sharpe"],
        "mr_resid_sharpe_h0": mr_h0.get("mr_resid_sharpe", float("nan")),
        "mr_beta_mom": mr["mr_beta_mom"],
        "mr_beta_rev": mr["mr_beta_rev"],
        "mr_r2": mr["mr_r2"],
        "mr_beta_mom_h0": mr_h0.get("mr_beta_mom", float("nan")),
        "mr_beta_rev_h0": mr_h0.get("mr_beta_rev", float("nan")),
        "mr_r2_h0": mr_h0.get("mr_r2", float("nan")),
        "sharpe_net_at_gross": best_g["sharpe_net"],
        "turnover_at_gross": best_g["turnover"],
        # attribution at the best-gross half-life (details in ``Evaluation.attribution``)
        "top1pct_share": ab["top1pct_share"],
        "top1pct_abs_share": ab["top1pct_abs_share"],
        "top10_names_share": ab["top10_names_share"],
        "long_share": ab["sides"]["long_share"],
        "sharpe_gross_clip30": ab["clipped"]["sharpe_gross"],
        "sharpe_gross_clip30_h0": a0.get("clipped", {}).get("sharpe_gross", float("nan")),
        "ic_mean": ic_mean,
        "ic_ir_ann": ic_mean / ic_sd * np.sqrt(ANN) if ic_sd > 0 else float("nan"),
        "ic_t_nw": ic_t,
        "ic_pos_years": pos_years,
        "coverage": coverage,
        "halflife": h_best,
        "sharpe_net": best["sharpe_net"],
        "sharpe_gross": best["sharpe_gross"],
        # t-stat of the mean unsmoothed gross daily P&L: the significance test for sparse
        # alphas, whose all-names IC is mostly noise (see ``sparse_stats``)
        "pnl_t_h0": stats.newey_west_t(results[0].gross, 10) if 0 in results else float("nan"),
        **sparse,
        "ann_ret_net": best["ann_ret_net"],
        "turnover": best["turnover"],
        "sharpe_net_lag1": backtest.sharpe(lag1.net),
        "sharpe_net_model": backtest.sharpe(model.net) if model is not None else float("nan"),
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
        meta={"seconds": round(time.time() - t0, 1)}, attribution=attrib,
    )  # fmt: skip


# --------------------------------------------------------------------------- two-way results

# metrics kept for each version of a two-way evaluation (``<version>_<metric>`` columns)
TWO_WAY_METRICS = (
    "ic_mean", "ic_t_nw", "pnl_t_h0", "ic_event_t_nw", "halflife", "sharpe_gross_h0",
    "sharpe_gross", "sharpe_net", "turnover", "style_r2", "sharpe_resid_net",
    # added 2026-12-17 (decision 11)
    "sharpe_gross_best", "halflife_gross", "mr_resid_sharpe", "mr_resid_sharpe_h0", "mr_r2",
    "mr_beta_mom", "mr_beta_rev", "sharpe_gross_clip30", "top1pct_share", "top1pct_abs_share",
)  # fmt: skip


def _split(ev: Evaluation) -> dict:
    """Correlation of the two versions' daily gross P&L (at each one's best half-life)."""
    g1, g2 = ev.pnl["gross_best"].to_numpy(), ev.other.pnl["gross_best"].to_numpy()
    ok = np.isfinite(g1) & np.isfinite(g2)
    ok_sd = ok.sum() > 2 and g1[ok].std() > 0 and g2[ok].std() > 0
    return {"styled_plain_corr": float(np.corrcoef(g1[ok], g2[ok])[0, 1]) if ok_sd else np.nan}


def versions(ev: Evaluation) -> dict[str, Evaluation]:
    """The evaluations by version, ``{"styled": ..., "plain": ...}`` (one entry when the
    evaluation was one-way)."""
    out = {version(ev.alpha.neutral): ev}
    if ev.other is not None:
        out[version(ev.other.alpha.neutral)] = ev.other
    return out


def two_way_columns(ev: Evaluation) -> dict:
    """Labelled summary columns: ``style_thesis``, ``headline_version`` ("styled" or
    "plain"), and for each version evaluated its ``neutral_<version>`` string and
    ``<version>_<metric>`` for ``TWO_WAY_METRICS``."""
    out: dict = {
        "style_thesis": bool(ev.alpha.style_thesis),
        "headline_version": version(ev.alpha.neutral),
    }
    for v, e in versions(ev).items():
        out[f"neutral_{v}"] = e.alpha.neutral
        for m in TWO_WAY_METRICS:
            out[f"{v}_{m}"] = float(e.summary.get(m, np.nan))
    return out


def style_split(summ: pl.DataFrame) -> pl.DataFrame:
    """Side-by-side view of two-way results from a summary table (``summary_<window>``):
    per alpha, the headline version, the styled and plain gross and net Sharpe and IC t, the
    P&L correlation of the two, and ``style_share``, the part of the plain gross Sharpe that
    neutralising styles removes (1 - styled / plain; near 0 when the edge is not style
    exposure, near 1 or above when it is; NaN unless the plain Sharpe is positive). Alphas
    evaluated one way only are left out; an empty frame if there are none."""
    need = ("styled_sharpe_gross", "plain_sharpe_gross")
    if summ.is_empty() or any(c not in summ.columns for c in need):
        return pl.DataFrame()
    cols = [
        "alpha", "style_thesis", "headline_version", "neutral_styled", "neutral_plain",
        "styled_sharpe_gross", "plain_sharpe_gross", "styled_sharpe_net", "plain_sharpe_net",
        "styled_ic_t_nw", "plain_ic_t_nw", "styled_plain_corr",
    ]  # fmt: skip
    df = summ.filter(pl.col(need[0]).is_not_null() & pl.col(need[1]).is_not_null())
    sg, pg = pl.col("styled_sharpe_gross"), pl.col("plain_sharpe_gross")
    return (
        df.select([c for c in cols if c in df.columns])
        .with_columns(
            (pg - sg).alias("style_gain_gross"),
            pl.when(pg > 0).then(1 - sg / pg).otherwise(None).alias("style_share"),
        )
        .sort("style_gain_gross", descending=True, nulls_last=True)
    )


# --------------------------------------------------------------------------- registry


_ADDR = re.compile(r" at 0x[0-9A-Fa-f]+")
_BIG = 1 << 26  # arrays above 64 MB are fingerprinted from a strided sample
_MODULE_SRC: dict[str, str] = {}


def _module_source(name: str) -> str:
    """Hash of a loaded module's source ("" when it has none)."""
    if name not in _MODULE_SRC:
        mod = sys.modules.get(name)
        try:
            src = inspect.getsource(mod) if mod is not None else ""
        except (OSError, TypeError):
            src = ""
        for m in sources.WITH.get(name, ()):  # the compiled loops behind ``ops``
            src += sources.module_file(m).read_text(encoding="utf-8")
        _MODULE_SRC[name] = hashlib.sha1(src.encode()).hexdigest()
    return _MODULE_SRC[name]


def _ours(module: str | None) -> bool:
    return bool(module) and (module == "__main__" or module.split(".")[0] in ("veyra", "tests"))


def _fingerprint(v, h, seen: dict[int, object], depth: int = 0) -> None:
    """Feed a stable description of ``v`` into the hash ``h``: functions by their code,
    defaults, closure values, the source of their module and the functions and modules of
    ours they reference; arrays by content; containers and dataclasses recursively; other
    objects by type and repr (memory addresses removed). ``seen``: the objects met so far by
    id, kept alive for the whole walk: a temporary one freed early could hand its id to the
    next, which would then be skipped as seen."""
    if depth > 12:
        h.update(b"<deep>")
        return
    if isinstance(v, (str, bytes, int, float, complex, bool, type(None))):
        h.update(f"{type(v).__name__}:{v!r};".encode())
        return
    if id(v) in seen:
        h.update(b"<seen>")
        return
    seen[id(v)] = v
    d = depth + 1
    if inspect.ismodule(v):
        h.update(f"module:{v.__name__}:".encode())
        if _ours(v.__name__):
            h.update(_module_source(v.__name__).encode())
        return
    if isinstance(v, (staticmethod, classmethod)):
        v = v.__func__
    if inspect.isfunction(v):
        code = v.__code__
        h.update(f"fn:{v.__module__}.{v.__qualname__}:".encode())
        _fingerprint(code, h, seen, d)
        _fingerprint(v.__defaults__, h, seen, d)
        _fingerprint(v.__kwdefaults__, h, seen, d)
        for cell in v.__closure__ or ():
            try:
                _fingerprint(cell.cell_contents, h, seen, d)
            except ValueError:  # an empty cell
                h.update(b"<empty>")
        if _ours(v.__module__):
            h.update(_module_source(v.__module__).encode())
            for name in _global_names(code):
                g = v.__globals__.get(name)
                if inspect.isfunction(g) or inspect.ismodule(g):
                    h.update(f"global:{name}:".encode())
                    _fingerprint(g, h, seen, d)
        return
    if inspect.iscode(v):
        h.update(v.co_code)
        h.update(repr(v.co_names).encode())
        _fingerprint(tuple(v.co_consts), h, seen, d)
        return
    if isinstance(v, np.ndarray):
        h.update(f"nd:{v.dtype}:{v.shape}:".encode())
        a = np.ascontiguousarray(v)
        if a.dtype == object:
            _fingerprint(a.tolist(), h, seen, d)
        elif a.nbytes <= _BIG:
            h.update(memoryview(a.reshape(-1).view(np.uint8)))
        else:
            flat = a.reshape(-1)
            step = flat.size // (_BIG // a.itemsize) + 1
            h.update(memoryview(np.ascontiguousarray(flat[::step]).view(np.uint8)))
        return
    if isinstance(v, np.generic):
        h.update(f"{v.dtype}:{v!r};".encode())
        return
    if isinstance(v, (list, tuple)):
        h.update(f"{type(v).__name__}[{len(v)}]".encode())
        for x in v:
            _fingerprint(x, h, seen, d)
        return
    if isinstance(v, (set, frozenset)):
        h.update(f"{type(v).__name__}[{len(v)}]".encode())
        for x in sorted(v, key=repr):
            _fingerprint(x, h, seen, d)
        return
    if isinstance(v, dict):
        h.update(f"dict[{len(v)}]".encode())
        for k in sorted(v, key=repr):
            _fingerprint(k, h, seen, d)
            _fingerprint(v[k], h, seen, d)
        return
    if dataclasses.is_dataclass(v) and not isinstance(v, type):
        h.update(f"dc:{type(v).__qualname__}".encode())
        for fld in dataclasses.fields(v):
            h.update(fld.name.encode())
            _fingerprint(getattr(v, fld.name), h, seen, d)
        return
    if isinstance(v, functools_partial):
        h.update(b"partial")
        _fingerprint((v.func, v.args, v.keywords), h, seen, d)
        return
    h.update(f"{type(v).__module__}.{type(v).__qualname__}:".encode())
    h.update(_ADDR.sub("", repr(v)).encode())


def _global_names(code) -> list[str]:
    """Global names a code object and the code objects nested in it read."""
    out = list(code.co_names)
    for c in code.co_consts:
        if inspect.iscode(c):
            out += _global_names(c)
    return sorted(set(out))


def fn_fingerprint(fn) -> str:
    """Hex digest of everything an alpha function's result depends on in code: its bytecode
    and constants (nested functions included), defaults, closure values (so closure-built
    variants with other parameters differ), the source of its module, and, recursively, the
    functions and modules of ours it reads as globals (so a changed helper changes it)."""
    h = hashlib.sha1()
    _fingerprint(fn, h, {})
    return h.hexdigest()


def config_hash(a: Alpha, halflives) -> str:
    """Identifier of an evaluated configuration (an alpha's code and parameters, its
    neutralisation, transform and scaling, the half-lives). Changed on 2026-12-17 to cover
    closures, defaults and helper code: earlier rows keep their old hashes. Every evaluation
    is a trial whatever its hash (``trials``)."""
    src = fn_fingerprint(a.fn).encode()
    cfg = {"neutral": a.neutral, "halflives": list(halflives)}
    # (style_thesis is not hashed: it only picks which neutral is the headline, and the
    # neutral is in the hash)
    if a.scale != "rank":  # keeps the hashes of earlier rank-scaled trials
        cfg["scale"] = a.scale
    if a.transform != "rank":  # likewise for the rank transform
        cfg["transform"] = a.transform
    if a.transform == "z":  # z trials before 2026-12-14 winsorised zeros too
        cfg["winsor"] = "nonzero"
    if getattr(a, "gated", False):
        cfg["gated"] = True
    blob = json.dumps(cfg).encode() + src
    return hashlib.sha1(blob).hexdigest()[:12]


@functools_cache
def current_panel() -> str:
    """Stamp of the research panel evaluations run on now: the file name (stem) of
    ``panel.cached()``'s cache file (``panel.cache_path()``: its version, first and last
    sessions, input stamp and precision), so a rebuilt panel has another stamp. Once per
    process; "" when it cannot be named. ``record`` writes it on every registry row (column
    ``panel``) and ``summary`` leaves out rows of another panel."""
    from veyra.research import panel as P

    try:
        return P.cache_path().stem
    except Exception:  # noqa: BLE001 - a panel module that cannot name its cache
        log.warning("cannot name the current panel's cache file: registry rows unstamped")
        return ""


def panel_stamp(ev: Evaluation) -> str:
    """The panel stamp recorded for ``ev``: ``ev.meta["panel"]`` when the caller set it (an
    evaluation on another panel), else ``current_panel()``."""
    return ev.meta.get("panel") or current_panel()


def record(ev: Evaluation, halflives=HALFLIVES) -> str:
    """Append the evaluation to the trial registry and store its daily P&L. Safe to call
    from several processes at once (``slots.registry_lock``).

    A two-way evaluation adds the other version's half-lives to the trial registry as
    trials of their own (``neutral_role`` "other", ``headline`` False, so readers of the
    headline rows see one version per alpha), its labelled metrics to the summary row
    (``two_way_columns``) and its P&L to the P&L file (``<version>_net_best`` and
    ``<version>_gross_best`` for both versions). The unlabelled columns stay the headline's,
    as in records written before two-way evaluation."""
    from veyra.research import slots

    with slots.registry_lock():
        return _record(ev, halflives)


def _record(ev: Evaluation, halflives=HALFLIVES) -> str:
    REGISTRY_DIR.mkdir(parents=True, exist_ok=True)
    h = config_hash(ev.alpha, halflives)
    now = datetime.now(UTC).isoformat(timespec="seconds")
    rev = _git_rev()
    stamp = panel_stamp(ev)
    rows = []
    for e, role in ((ev, "headline"), (ev.other, "other")):
        if e is None:
            continue
        rows += [
            {
                "created": now,
                "git": rev,
                "panel": stamp,
                "alpha": ev.alpha.name,
                "family": ev.alpha.family,
                "idea": ev.alpha.idea,
                "window": ev.window,
                "config": h if e is ev else config_hash(e.alpha, halflives),
                "neutral": e.alpha.neutral,
                "neutral_role": role,
                "halflife": float(r["halflife"]),
                "headline": e is ev and r["halflife"] == ev.summary["halflife"],
                "sharpe_net": float(r["sharpe_net"]),
                "sharpe_gross": float(r["sharpe_gross"]),
                "turnover": float(r["turnover"]),
                "ic_mean": e.summary["ic_mean"],
                "ic_t_nw": e.summary["ic_t_nw"],
            }  # fmt: skip
            for r in e.by_halflife
        ]
    append_rows(RUNS_PATH, pl.DataFrame(rows))
    pdir = REGISTRY_DIR / "pnl" / ev.window
    pdir.mkdir(parents=True, exist_ok=True)
    pnl = ev.pnl
    if ev.other is not None:
        pnl = pnl.with_columns(
            pl.Series(f"{v}_{c}_best", e.pnl[f"{c}_best"])
            for v, e in versions(ev).items()
            for c in ("net", "gross")
        )
    write_parquet_atomic(pnl, pdir / f"{ev.alpha.name}.parquet")
    ddir = REGISTRY_DIR / "detail" / ev.window
    ddir.mkdir(parents=True, exist_ok=True)
    tmp = ddir / f"{ev.alpha.name}.{os.getpid()}.tmp.json"
    tmp.write_text(json.dumps(detail(ev, created=now, config=h)), encoding="utf-8")
    tmp.replace(ddir / f"{ev.alpha.name}.json")
    summ = REGISTRY_DIR / f"summary_{ev.window}.parquet"
    row = pl.DataFrame(
        [{"alpha": ev.alpha.name, "family": ev.alpha.family, "idea": ev.alpha.idea,
          "neutral": ev.alpha.neutral, "config": h, "created": now, "git": rev,
          "panel": stamp,
          # the state of the input tables, the hash of the code, and whether the synthetic leak
          # check ran (``library.run``)
          "tables": ev.meta.get("tables"), "code": ev.meta.get("code"),
          "leak_check": ev.meta.get("leak_check"),
          **{k: float(v) for k, v in ev.summary.items()},
          **two_way_columns(ev),
          "decay": json.dumps([round(d, 5) for d in ev.decay]),
          "by_size": json.dumps(ev.by_size), "by_year": json.dumps(ev.by_year)}]
    )  # fmt: skip
    append_rows(summ, row)  # appended: a re-run never drops an earlier row (``summary`` reads)
    return h


def append_rows(path, rows: pl.DataFrame) -> None:
    """Append ``rows`` to the registry table ``path`` (columns aligned by name): read, concat
    and written through a temporary file renamed over it (``write_parquet_atomic``), so a
    process killed mid-write leaves the old table whole. Call it holding
    ``slots.registry_lock()``, so two processes cannot lose each other's rows."""
    if path.exists():
        rows = pl.concat([pl.read_parquet(path), rows], how="diagonal_relaxed")
    write_parquet_atomic(rows, path)


# columns ``summary`` shows first: the gross headline (best-gross half-life), then h0, the
# residual Sharpe after momentum and reversal, and the clipped and concentration checks
HEAD_COLUMNS = (
    "alpha", "sharpe_gross_best", "halflife_gross", "sharpe_gross_h0", "mr_resid_sharpe",
    "mr_resid_sharpe_h0", "mr_r2", "sharpe_gross_clip30", "top1pct_abs_share", "ic_mean",
    "ic_t_nw", "sharpe_net", "halflife",
)  # fmt: skip


def summary(
    window: str = "ex", columns: list[str] | None = None, all_panels: bool = False
) -> pl.DataFrame:
    """The latest summary row of each alpha evaluated in the window (``summary_<window>``
    keeps every evaluation, in the order recorded); an empty frame when there is none. The
    ``HEAD_COLUMNS`` come first (rows recorded before 2026-12-17 have them null where new).

    Only rows evaluated on the current panel (``current_panel()``; column ``panel``) count:
    rows of another panel, and rows recorded before the stamp existed (2026-12-17, all from
    the panel before the rebuild), are left out. ``all_panels=True`` keeps them, with a
    boolean column ``other_panel`` flagging them."""
    path = REGISTRY_DIR / f"summary_{window}.parquet"
    if not path.exists():
        return pl.DataFrame()
    df = pl.read_parquet(path)
    cur = current_panel()
    stamp = pl.col("panel") if "panel" in df.columns else pl.lit(None, pl.Utf8)
    # unknown current panel (cannot be named): nothing can be told apart, nothing left out
    other = (stamp.fill_null("") != cur) if cur else pl.lit(False)
    df = df.with_columns(other.alias("other_panel"))
    if not all_panels:
        old = df.filter(pl.col("other_panel"))["alpha"].unique()
        df = df.filter(~pl.col("other_panel")).drop("other_panel")
        n_old = old.filter(~old.is_in(df["alpha"])).len()
        if n_old:
            log.info("summary_%s: %d alphas evaluated only on another panel left out "
                     "(all_panels=True shows them)", window, n_old)  # fmt: skip
    df = df.unique("alpha", keep="last", maintain_order=True)
    if columns is not None:
        return df.select(columns)
    head = [c for c in HEAD_COLUMNS if c in df.columns]
    return df.select(head + [c for c in df.columns if c not in head])


# --------------------------------------------------------------------------- results as data


def _version_detail(e: Evaluation) -> dict:
    return {
        "neutral": e.alpha.neutral,
        "summary": {k: float(v) for k, v in e.summary.items()},
        "by_halflife": e.by_halflife, "decay": e.decay, "by_year": e.by_year,
        "by_size": e.by_size, "attribution": e.attribution,
    }  # fmt: skip


def detail(ev: Evaluation, created: str = "", config: str = "") -> dict:
    """Everything an evaluation reports, per version, as plain JSON-able data (what
    ``record`` stores under ``registry/detail/<window>/<alpha>.json`` and ``load`` reads)."""
    return {
        "alpha": ev.alpha.name, "window": ev.window, "start": ev.start, "end": ev.end,
        "created": created, "config": config, "headline": version(ev.alpha.neutral),
        "style_thesis": bool(ev.alpha.style_thesis),
        "styled_plain_corr": float(ev.summary.get("styled_plain_corr", np.nan)),
        "versions": {v: _version_detail(e) for v, e in versions(ev).items()},
    }  # fmt: skip


@dataclass
class VersionResult:
    """One neutralisation's results (``Stored.versions``)."""

    neutral: str
    summary: dict  # every scalar of ``Evaluation.summary``
    by_halflife: pl.DataFrame  # halflife, sharpe_net, sharpe_gross, turnover, ...
    decay: pl.DataFrame  # k, ic: rank IC against the return k sessions ahead
    by_year: pl.DataFrame  # year, ic, Sharpe gross/net at best-net, best-gross (_bg), h0 (_h0)
    by_size: pl.DataFrame  # bucket (low/mid/high liquidity), ic
    factors: pl.DataFrame  # factor, corr: style attribution of the best-net gross P&L
    # per book ("best_gross", "h0"): names, name_days, size (DataFrames), sides, clipped
    # (dicts) and the scalars of ``attribute_pnl``; empty for records before 2026-12-17
    attribution: dict


@dataclass
class Stored:
    """A finished evaluation read back from the registry (``load``)."""

    alpha: str
    window: str
    created: str
    headline: str  # "styled" or "plain": the version the alpha is judged on
    summary: dict  # the summary row (two-way columns included)
    versions: dict[str, VersionResult]
    pnl: pl.DataFrame | None  # date, net/gross per half-life and best, both versions

    @property
    def head(self) -> VersionResult:
        return self.versions[self.headline]


def _frames_attr(a: dict) -> dict:
    out = dict(a)
    for k in ("names", "name_days", "size"):
        if k in out:
            out[k] = pl.DataFrame(out[k], infer_schema_length=None) if out[k] else pl.DataFrame()
    return out


def _version_result(d: dict) -> VersionResult:
    s = d["summary"]
    return VersionResult(
        neutral=d["neutral"], summary=s,
        by_halflife=pl.DataFrame(d.get("by_halflife") or []),
        decay=pl.DataFrame({"k": list(range(1, len(d["decay"]) + 1)), "ic": d["decay"]}),
        by_year=pl.DataFrame(d.get("by_year") or [], infer_schema_length=None),
        by_size=pl.DataFrame({"bucket": list(d["by_size"]), "ic": list(d["by_size"].values())}),
        factors=pl.DataFrame({"factor": list(risk.FACTORS),
                              "corr": [s.get(f"corr_{f}", np.nan) for f in risk.FACTORS]}),
        attribution={k: _frames_attr(v) for k, v in (d.get("attribution") or {}).items()},
    )  # fmt: skip


def load(name: str, window: str = "ex", all_panels: bool = False) -> Stored:
    """The latest recorded evaluation of alpha ``name`` on ``window``, as Python and polars
    objects: ``.summary`` (the summary row), ``.head`` / ``.versions["styled" | "plain"]``
    with ``by_halflife``, ``decay``, ``by_year``, ``by_size``, ``factors`` (style
    correlations) and ``attribution`` (names, name-days, sides, size, clipped check, at the
    best-gross half-life and at h0), and ``.pnl`` (the daily P&L file). Read results with
    this instead of writing your own dumps. Evaluations recorded before 2026-12-17 have no
    detail file: their headline version is rebuilt from the summary row, without
    attribution. Like ``summary``, only evaluations on the current panel unless
    ``all_panels``."""
    summ = summary(window, all_panels=all_panels)
    if summ.is_empty() or name not in summ["alpha"].to_list():
        hint = "" if all_panels else " on the current panel (all_panels=True for older ones)"
        raise KeyError(f"no recorded evaluation of {name!r} on {window!r}{hint}")
    row = summ.filter(pl.col("alpha") == name).row(0, named=True)
    path = REGISTRY_DIR / "detail" / window / f"{name}.json"
    ppath = REGISTRY_DIR / "pnl" / window / f"{name}.parquet"
    pnl = pl.read_parquet(ppath) if ppath.exists() else None
    if path.exists():
        d = json.loads(path.read_text(encoding="utf-8"))
        if d.get("created") == row.get("created"):  # the detail of the latest row
            return Stored(
                alpha=name, window=window, created=d["created"], headline=d["headline"],
                summary=row, pnl=pnl,
                versions={v: _version_result(x) for v, x in d["versions"].items()},
            )  # fmt: skip
    # older record: the headline from the summary row and the trial registry
    head = row.get("headline_version") or version(row["neutral"])
    runs = trials(window)
    if not runs.is_empty():
        runs = runs.filter((pl.col("alpha") == name) & (pl.col("created") == row["created"])
                           & (pl.col("neutral_role") == "headline"))  # fmt: skip
    d = {
        "neutral": row["neutral"],
        "summary": {k: v for k, v in row.items() if isinstance(v, (int, float))},
        "by_halflife": runs.select("halflife", "sharpe_net", "sharpe_gross", "turnover").to_dicts()
        if not runs.is_empty() else [],
        "decay": json.loads(row["decay"]) if row.get("decay") else [],
        "by_year": json.loads(row["by_year"]) if row.get("by_year") else [],
        "by_size": json.loads(row["by_size"]) if row.get("by_size") else {},
    }  # fmt: skip
    return Stored(alpha=name, window=window, created=row["created"], headline=head,
                  summary=row, pnl=pnl, versions={head: _version_result(d)})  # fmt: skip


def trials(window: str = "ex") -> pl.DataFrame:
    """Every trial in the window: one row per evaluation of an alpha configuration and
    half-life, re-runs of the same configuration included (each one is a look at the data).
    The deflated Sharpe counts ``trials(window).height``. Trials on earlier panels are
    counted too (column ``panel``, null before 2026-12-17): they were looks all the same."""
    if not RUNS_PATH.exists():
        return pl.DataFrame()
    for tries in range(20):  # a run in another process may replace the file while it is read
        try:
            return pl.read_parquet(RUNS_PATH).filter(pl.col("window") == window).sort("created")
        except (pl.exceptions.ComputeError, OSError):
            if tries == 19:
                raise
            time.sleep(0.05 * (tries + 1))


def trial_counts(window: str = "ex") -> dict[str, int]:
    """``n_trials``, this universe's count in the window (``trials``), and, for information
    only (not part of ``n_trials``), ``prior_u1000_is``: the in-sample trials of the
    top-1000 research before the reset."""
    return {"n_trials": trials(window).height, "prior_u1000_is": PRIOR_U1000_IS_TRIALS}


def trial_line(window: str = "ex") -> str:
    """One report line with both counts of ``trial_counts``."""
    c = trial_counts(window)
    return (
        f"Trials in this window, every evaluation counted: **{c['n_trials']:,}**. For "
        f"information, not added to it: the top-1000 research before the reset ran "
        f"{c['prior_u1000_is']:,} in-sample trials."
    )
