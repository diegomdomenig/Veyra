"""Cost-aware alpha combiner: learned forecasts traded through a per-day cost-aware optimiser.

Two steps, both strictly walk-forward:

1. **Forecast.** Every session s, a cross-sectional ridge regression of the mean return over
   the next ``horizon`` sessions (industry-demeaned, clipped) on the z-scores of every alpha's
   prepared score gives one coefficient per alpha: the return that alpha earned per unit of
   z-score. That regression is known at the close of s + horizon. The forecast for session t
   is decided at 15:30 of t, before its close (decision 1 of docs/alpha_research/decisions.md),
   so it is today's z-scores times an EWMA of the coefficients of rows up to t - horizon - 1,
   in daily return units.
   The weights of the alphas are learned, not chosen in-sample, and correlated alphas share
   their weight through the ridge.

2. **Trading.** At each close, starting from yesterday's book drifted by today's returns
   (``w0``), the book solves

       max_w  f'w - (lam/2) sum(s2 w^2) - (mu/2) P(w) - kappa * sum(c |w - w0| + m |w - w0|^1.5)

   with ``s2`` the name's variance (63-session volatility, floored), ``P`` a penalty on net
   exposure to each industry and to the core styles (beta, volatility, size), both as of the
   previous close (``Ctx.style_lag``), ``c`` the
   half-spread and ``m |dw|^1.5`` the square-root impact at ``AUM`` (``research.costs``). The
   linear cost gives each name a no-trade band around its current position and the impact
   term makes trades partial, so fast alphas move the book only when they are strong enough,
   while slow ones build positions that are then held. ``kappa`` scales the costs: the
   forecast is for one session but a position earns over its whole holding period, so the
   right cost per session is below one and is tuned (every value is a counted trial).
   ``lam`` is set so the book's mean gross exposure is ``gross`` (1, as in the library).

The problem is solved per session by FISTA (accelerated proximal gradient) with an exact
closed-form proximal step for the linear-plus-power costs. Names that leave the tradable
universe are sold.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research import backtest, costs, evaluate, ops, panel, ph, risk, stats, views
from veyra.research.alphas import REDUNDANT_OF, REGISTRY, Alpha, Ctx
from veyra.research.not_tradable import READS_FUTURE, USES_CLOSE

log = logging.getLogger(__name__)

OUT_DIR = panel.research_dir() / "combiner"
REPORT = config.REPORTS_DIR / "combiner.md"
WARMUP = 300  # sessions before the window: scores exist from here (as in the library)
NEUTRAL_STYLES = ("beta", "vol", "size")
VOL_FLOOR_Q = 0.10


@dataclass(frozen=True)
class Config:
    horizon: int = 1  # forecast target: mean daily return over the next `horizon` sessions
    coef_halflife: float = 252.0  # EWMA of the daily regression coefficients
    min_obs: int = 126  # regressions needed before the forecast is used
    ridge: float = 0.1  # ridge penalty per name, on unit-variance z-scores
    kappa: float = 0.2  # cost aversion: multiplies the cost model in the optimiser
    mu0: float = 50.0  # neutrality penalty relative to a typical name's own risk
    gross: float = 1.0  # target mean gross exposure
    aum: float = costs.AUM
    iters: int = 300  # FISTA iterations per session
    tag: str = ""  # names a run over another set of alphas: labels, files and report

    def key(self) -> str:
        return hashlib.sha1(json.dumps(asdict(self), sort_keys=True).encode()).hexdigest()[:10]

    def label(self) -> str:
        return f"combiner{self.tag}_opt_h{self.horizon}_k{self.kappa:g}"


# --------------------------------------------------------------------------- inputs


def default_names() -> list[str]:
    """Every registered alpha except the momentum near-copies, those that cannot be traded as
    scored (``not_tradable``) and the daily-idea builds (``dx_*``, about 1,400 grid cells):
    these join a strategy only when named explicitly, one version per idea."""
    out = {*REDUNDANT_OF, *READS_FUTURE, *USES_CLOSE}
    return sorted(n for n in REGISTRY if n not in out and not n.startswith("dx_"))


def select(
    add: list[str] | None = None, net_positive: bool = False, window: str = "ex"
) -> list[str]:
    """``default_names()`` plus ``add``; with ``net_positive``, only alphas whose net Sharpe
    at their best smoothing on ``window`` (the ``sharpe_net`` of ``summary_<window>``; the
    exploration window ``ex`` by default, so the selection never looks at 2022-2023) is > 0.
    Only evaluations on the current panel count (``evaluate.summary``)."""
    unknown = [n for n in add or [] if n not in REGISTRY]
    if unknown:
        raise KeyError(f"unknown alphas: {unknown}")
    names = sorted(set(default_names()) | set(add or []))
    if net_positive:
        summ = evaluate.summary(window)
        if summ.is_empty():
            raise FileNotFoundError(f"no evaluations on {window!r} on the current panel: "
                                    "net_positive cannot select")  # fmt: skip
        ok = set(summ.filter(pl.col("sharpe_net") > 0)["alpha"])
        names = [n for n in names if n in ok]
    return names


def load_scores(
    names: list[str], univ: np.ndarray, lo: int, hi: int, scores_dir: Path | None = None,
    ids: list[str] | None = None,
) -> np.ndarray:  # fmt: skip
    """(K, R, N) float32: each alpha's prepared score on rows lo..hi, z-scored per session over
    the universe, 0 where missing or outside it. Scores are read from ``scores_dir`` (default:
    the library's, ``library.SCORES_DIR``) by ``library.load_score``, which refuses a score
    whose shape is not ``univ``'s or, given ``ids`` (the panel's securities), whose ids stamp
    differs (``library.StaleScore``: built on another panel)."""
    from veyra.research.library import load_score

    u = univ[lo : hi + 1]
    out = np.zeros((len(names), hi - lo + 1, univ.shape[1]), dtype=np.float32)
    for k, n in enumerate(names):
        x = load_score(n, slice(lo, hi + 1), scores_dir, ids=ids,
                       shape=univ.shape).astype(np.float64)  # fmt: skip
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            z = ops.cs_zscore(x, u)
        out[k] = np.where(u & np.isfinite(z), z, 0.0)
    return out


def target(
    ret: np.ndarray, suspect: np.ndarray, univ: np.ndarray, sic: np.ndarray, horizon: int,
    last_row: int,
) -> np.ndarray:  # fmt: skip
    """y[s] = mean return over sessions s+1..s+horizon, industry-demeaned over the universe
    and clipped at 3 cross-sectional standard deviations. NaN where any of those sessions is
    past ``last_row`` (so nothing beyond the window is ever used)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return _target(ret, suspect, univ, sic, horizon, last_row)


def _target(ret, suspect, univ, sic, horizon, last_row):
    T = ret.shape[0]
    r = np.where(suspect | ~np.isfinite(ret), np.nan, np.clip(ret, -0.5, 0.5))
    acc = np.zeros(ret.shape)
    cnt = np.zeros(ret.shape)
    for h in range(1, horizon + 1):
        sh = np.full(ret.shape, np.nan)
        sh[: T - h] = r[h:]
        ok = np.isfinite(sh)
        acc += np.where(ok, sh, 0.0)
        cnt += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        y = np.where(cnt > 0, acc / horizon, np.nan)
    y[max(last_row - horizon + 1, 0) :] = np.nan
    y = ops.cs_demean(y, univ & np.isfinite(y), sic)
    with np.errstate(invalid="ignore"):
        sd = np.nanstd(y, axis=1, keepdims=True)
    return np.clip(y, -3 * sd, 3 * sd)


def ridge_coefs(Z: np.ndarray, y: np.ndarray, mask: np.ndarray, ridge: float) -> np.ndarray:
    """(R, K): per row, ridge regression of y on the K score columns over the masked names."""
    K, R, _ = Z.shape
    out = np.full((R, K), np.nan)
    eye = np.eye(K)
    for t in range(R):
        o = mask[t] & np.isfinite(y[t])
        n = int(o.sum())
        if n < max(100, 3 * K):
            continue
        A = Z[:, t, o].T.astype(np.float64)
        out[t] = np.linalg.solve(A.T @ A + ridge * n * eye, A.T @ y[t, o])
    return out


def forecast(
    Z: np.ndarray, y: np.ndarray, univ: np.ndarray, cfg: Config
) -> tuple[np.ndarray, np.ndarray]:
    """(forecast (R, N), coefficients used (R, K)). Row t uses the regressions of rows up to
    t - horizon - 1 only: their targets end at row t - 1, whose close is known at 15:30 of t
    (the target of row t - horizon ends at the close of t, which is not)."""
    b = ridge_coefs(Z, y, univ, cfg.ridge)
    known = np.full_like(b, np.nan)
    lag = cfg.horizon + 1
    known[lag:] = b[:-lag]
    B = ops.ewm(known, cfg.coef_halflife, min_periods=cfg.min_obs)
    B = np.nan_to_num(B)
    f = np.einsum("krn,rk->rn", Z, B, dtype=np.float64)
    return np.where(univ, f, np.nan), B


# --------------------------------------------------------------------------- optimiser


def prox(v: np.ndarray, w0: np.ndarray, tc: np.ndarray, tm: np.ndarray) -> np.ndarray:
    """argmin_w (w - v)^2 / 2 + tc |w - w0| + tm |w - w0|^1.5, per name, in closed form."""
    u = v - w0
    excess = np.abs(u) - tc
    b = 1.5 * tm
    r = (-b + np.sqrt(b * b + 4 * np.clip(excess, 0, None))) / 2
    return w0 + np.sign(u) * r * r * (excess > 0)


def solve_day(
    f: np.ndarray,
    s2: np.ndarray,
    c: np.ndarray,
    m: np.ndarray,
    w0: np.ndarray,
    groups: np.ndarray,
    X: np.ndarray,
    lam: float,
    mu: float,
    iters: int,
    start: np.ndarray | None = None,
    lb: np.ndarray | None = None,
) -> np.ndarray:
    """One session's book over n tradable names (see the module docstring). ``groups`` are
    industry codes 0..G-1, ``X`` (n, k) style exposures with unit-norm columns, ``c`` and ``m``
    the cost coefficients already multiplied by kappa. ``lb``: lower bounds on the weights
    (-inf for none, at most ``w0``): the proximal step of a 1-D convex term plus ``w >= lb`` is
    the unbounded step raised to ``lb``."""
    ng = int(groups.max()) + 1 if len(groups) else 0
    cnt = np.maximum(np.bincount(groups, minlength=ng), 1).astype(np.float64)
    L = lam * float(s2.max()) + mu * (1.0 + X.shape[1])
    step = 1.0 / L
    tc, tm = step * c, step * m

    def grad(w):
        e = np.bincount(groups, weights=w, minlength=ng) / cnt
        return -f + lam * s2 * w + mu * (e[groups] + X @ (X.T @ w))

    x = (w0 if start is None else start).copy()
    y = x.copy()
    tk = 1.0
    for _ in range(iters):
        xn = prox(y - step * grad(y), w0, tc, tm)
        if lb is not None:
            xn = np.maximum(xn, lb)
        tn = (1.0 + np.sqrt(1.0 + 4.0 * tk * tk)) / 2.0
        y = xn + ((tk - 1.0) / tn) * (xn - x)
        x, tk = xn, tn
    return x


@dataclass
class Inputs:
    """Everything the optimiser needs, on rows lo..hi (row 0 = panel row lo)."""

    lo: int
    f: np.ndarray  # forecast
    s2: np.ndarray  # variance, floored
    hs: np.ndarray  # half-spread (fraction of price)
    im: np.ndarray  # impact coefficient: cost per $ = im * sqrt(dollars traded)
    ret: np.ndarray
    univ: np.ndarray
    sic: np.ndarray
    X: np.ndarray  # (k, R, N) style exposures
    # (R, N) bool or None: names that may not be shorted more than their drifted position
    no_short: np.ndarray | None = None


def variance(ctx: Ctx) -> np.ndarray:
    """Squared 63-session volatility as of ``ctx.style_lag`` sessions before (known when the
    book of t is decided), floored at the session's ``VOL_FLOOR_Q`` quantile."""
    vol = ops.delay(ctx.vol63, ctx.style_lag) if ctx.style_lag else ctx.vol63
    v = np.where(ctx.univ, vol, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        floor = np.nanquantile(v, VOL_FLOOR_Q, axis=1, keepdims=True)
    return np.maximum(v, floor) ** 2


def median_s2(inp: Inputs) -> float:
    """Median variance over the universe: scales the neutrality penalty."""
    with np.errstate(invalid="ignore"):
        return float(np.nanmedian(np.where(inp.univ, inp.s2, np.nan)))


def run_book(inp: Inputs, cfg: Config, lam: float, med_s2: float | None = None) -> np.ndarray:
    """(R, N) target weights at each close, path-dependent through the drifted book.
    ``med_s2`` (default: ``median_s2(inp)``) fixes the neutrality scale, e.g. to its
    in-sample value when the book runs on into the pseudo-holdout."""
    R, N = inp.f.shape
    W = np.zeros((R, N))
    prev = np.zeros(N)
    med_s2 = median_s2(inp) if med_s2 is None else med_s2
    mu = cfg.mu0 * lam * med_s2
    for t in range(R):
        w0 = prev * (1.0 + np.nan_to_num(inp.ret[t]))
        o = inp.univ[t] & np.isfinite(inp.f[t]) & np.isfinite(inp.s2[t])
        if o.sum() < 50:
            W[t] = np.where(inp.univ[t], w0, 0.0)
            prev = W[t]
            continue
        g = inp.sic[t, o].astype(np.int64)
        g = np.unique(g, return_inverse=True)[1]
        Xd = np.nan_to_num(inp.X[:, t, o].T)
        nrm = np.linalg.norm(Xd, axis=0)
        Xd = Xd / np.where(nrm > 0, nrm, 1.0)
        c = cfg.kappa * np.nan_to_num(inp.hs[t, o])
        m = cfg.kappa * np.nan_to_num(inp.im[t, o]) * np.sqrt(cfg.aum)
        lb = None
        if inp.no_short is not None:
            lb = np.where(inp.no_short[t, o], np.minimum(w0[o], 0.0), -np.inf)
        w = np.zeros(N)
        w[o] = solve_day(inp.f[t, o], inp.s2[t, o], c, m, w0[o], g, Xd, lam, mu, cfg.iters,
                         lb=lb)  # fmt: skip
        W[t] = w
        prev = w
    return W


def calibrate(
    inp: Inputs, cfg: Config, rows: slice, rounds: int = 3, med_s2: float | None = None
) -> tuple[float, np.ndarray]:
    """Risk aversion giving mean gross ``cfg.gross`` over ``rows`` (positions only, no
    returns), and the book at that value (``med_s2``: see ``run_book``)."""
    with np.errstate(invalid="ignore", divide="ignore"):
        g0 = np.nansum(np.abs(inp.f) / inp.s2, axis=1)[rows]
    lam = float(np.mean(g0[g0 > 0])) / cfg.gross
    W = run_book(inp, cfg, lam, med_s2)
    for _ in range(rounds - 1):
        gross = float(np.abs(W[rows]).sum(axis=1).mean())
        if abs(gross / cfg.gross - 1) < 0.03:
            break
        lam *= gross / cfg.gross
        W = run_book(inp, cfg, lam, med_s2)
    return lam, W


# --------------------------------------------------------------------------- evaluation


def assess(
    W: np.ndarray, p: panel.Panel, lo: int, rows: slice, cm: dict[str, np.ndarray],
    exposures: tuple[np.ndarray, np.ndarray, np.ndarray], *, aum: float,
) -> dict:  # fmt: skip
    """Backtests of the book at 5 bps and under the cost model ``cm`` at ``aum`` (the fund size
    the book was optimised for, ``Config.aum``), plus diagnostics. ``W`` is on rows lo..;
    ``rows`` selects the evaluation window within it."""
    T, N = p.ret.shape
    full = np.zeros((T, N))
    full[lo : lo + W.shape[0]] = W
    d0, d1 = p.dates[lo + rows.start], p.dates[lo + rows.stop - 1]
    flat = backtest.run(full, p.ret, p.dates, suspect=p.suspect).window(d0, d1)
    kw = {"suspect": p.suspect, "aum": aum, **cm}
    model = backtest.run(full, p.ret, p.dates, **kw).window(d0, d1)
    lag1 = backtest.run(full, p.ret, p.dates, lag=1, **kw).window(d0, d1)
    Wr = W[rows]
    gross = np.abs(Wr).sum(axis=1)
    beta, sic, size = exposures
    ind = []
    for t in range(Wr.shape[0]):
        s = sic[t]
        ok = s >= 0
        e = np.bincount(s[ok].astype(np.int64), weights=Wr[t, ok])
        ind.append(np.abs(e).sum())
    sty = {
        k: float(np.nanmean(np.abs(np.nansum(Wr * np.nan_to_num(x), axis=1))))
        for k, x in (("beta", beta), ("size", size))
    }
    st = backtest.stats(model)
    return {
        "sharpe_gross": backtest.sharpe(model.gross),
        "sharpe_net_flat": backtest.sharpe(flat.net),
        "sharpe_net_model": backtest.sharpe(model.net),
        "sharpe_net_model_lag1": backtest.sharpe(lag1.net),
        "ann_ret_gross": float(model.gross.mean() * backtest.TRADING_DAYS),
        "cost_model_ann": float(model.cost.mean() * backtest.TRADING_DAYS),
        "cost_flat_ann": float(flat.cost.mean() * backtest.TRADING_DAYS),
        "borrow_ann": st["borrow_ann"],
        "ann_vol": st["ann_vol"],
        "max_drawdown": st["max_drawdown"],
        "turnover": float(model.turnover.mean()),
        "gross": float(gross.mean()),
        "holding_days": float(2 * gross.mean() / max(model.turnover.mean(), 1e-12)),
        "names": float((np.abs(Wr) > 1e-6).sum(axis=1).mean()),
        "industry_net_abs": float(np.mean(ind)),
        "beta_exposure_abs": sty["beta"],
        "size_exposure_abs": sty["size"],
        "_pnl": {
            "date": model.dates,
            "gross": model.gross,
            "net_flat": flat.net,
            "net_model": model.net,
        },
    }


def _record(
    label: str, cfg: dict, window: str, s: dict, family: str = "combiner",
    neutral: str = "optimiser", halflife: float = 0.0,
) -> None:  # fmt: skip
    """Append one optimiser configuration (or another strategy book: ``family``, ``neutral``
    and ``halflife`` say which) to the trial registry (counted by the DSR). Safe to call from
    several processes at once (``slots.registry_lock``)."""
    from veyra.research import slots

    evaluate.REGISTRY_DIR.mkdir(parents=True, exist_ok=True)
    row = pl.DataFrame(
        [{"created": datetime.now(UTC).isoformat(timespec="seconds"), "git": evaluate._git_rev(),
          "panel": evaluate.current_panel(), "alpha": label, "family": family, "idea": "2.4", "window": window,
          "config": hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:12],
          "neutral": neutral, "halflife": float(halflife), "headline": True,
          "sharpe_net": s["sharpe_net_model"], "sharpe_gross": s["sharpe_gross"],
          "turnover": s["turnover"], "ic_mean": float("nan"), "ic_t_nw": float("nan")}]
    )  # fmt: skip
    with slots.registry_lock():
        evaluate.append_rows(evaluate.RUNS_PATH, row)
    # a run on a window covering 2022-2023 ("is") is a confirmation view (decision 9)
    d = (s.get("_pnl") or {}).get("date")
    span = (d[0], d[-1]) if d is not None and len(d) else (None, None)
    views.log_view("combine", label, window, *span)


# --------------------------------------------------------------------------- driver


def _window_rows(p: panel.Panel, window: str) -> tuple[int, int, int]:
    """(first row loaded, first evaluated row, last evaluated row) of the panel."""
    start, end = ph.window(window)
    a, b = p.index(start), p.index(end)
    if p.dates[a] < np.datetime64(start, "D"):
        a += 1
    return max(a - WARMUP, 0), a, b


def _setup():
    p = panel.cached()
    from veyra.research import fund

    fund.build(p)
    return p


def _inputs(p, ctx, f, lo, hi) -> Inputs:
    sl = slice(lo, hi + 1)
    cm = costs.model(p)
    return Inputs(
        lo=lo, f=f, s2=variance(ctx)[sl], hs=cm["spread"][sl], im=cm["impact"][sl],
        ret=p.ret[sl], univ=ctx.univ[sl], sic=ctx.sic[sl],
        X=np.stack([risk.exposure(ctx, s, ctx.style_lag)[sl] for s in NEUTRAL_STYLES]),
    )  # fmt: skip


def _run_config(cfg: Config, window: str, fpath: str) -> dict:
    """Worker: optimise and assess one configuration (forecast read from ``fpath``)."""
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    t0 = time.time()
    p = panel.cached()
    lo, a, b = _window_rows(p, window)
    ctx = Ctx(p, start_row=lo)
    f = np.load(fpath)
    inp = _inputs(p, ctx, f, lo, b)
    rows = slice(a - lo, b - lo + 1)
    lam, W = calibrate(inp, cfg, rows)
    expo = (risk.exposure(ctx, "beta")[a : b + 1], ctx.sic[a : b + 1],
            risk.exposure(ctx, "size")[a : b + 1])  # fmt: skip
    s = assess(W, p, lo, rows, costs.model(p), expo, aum=cfg.aum)
    s.update(lam=lam, seconds=round(time.time() - t0, 1), cfg=asdict(cfg), label=cfg.label())
    np.save(OUT_DIR / f"weights_{cfg.label()}.npy", W.astype(np.float32))
    return s


def run(
    window: str = "is",
    horizons: tuple[int, ...] = (1, 5, 20),
    kappas: tuple[float, ...] = (0.05, 0.1, 0.2, 0.5, 1.0),
    names: list[str] | None = None,
    workers: int = 8,
    base: Config = Config(),
    tag: str = "",
) -> str:
    """Forecast for each horizon, the cost-unaware baselines, then the optimiser for every
    (horizon, kappa); record every trial and write ``reports/combiner.md``. ``tag`` (e.g.
    ``"_dx_a"``) keeps a run over another alpha set apart: ``combiner_dx_a_opt_h1_k0.2``,
    ``reports/combiner_dx_a.md``. In-sample only."""
    if window != "is":
        raise PermissionError("the combiner runs in-sample only")
    from veyra.research import library

    if tag and not tag.startswith("_"):
        tag = "_" + tag
    base = replace(base, tag=tag)
    names = names or default_names()
    p = _setup()
    lo, a, b = _window_rows(p, window)
    ctx = Ctx(p, start_row=lo)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    univ = ctx.univ[lo : b + 1]
    log.info("combiner: loading %d scores, rows %d..%d", len(names), lo, b)
    Z = load_scores(names, ctx.univ, lo, b, ids=p.ids)
    sic = ctx.sic[lo : b + 1]
    rows = slice(a - lo, b - lo + 1)

    baselines = {}
    coefs = {}
    fpaths = {}
    cm = costs.model(p)
    for H in horizons:
        cfg = replace(base, horizon=H)
        y = target(p.ret[lo : b + 1], p.suspect[lo : b + 1], univ, sic, H, b - lo)
        f, B = forecast(Z, y, univ, cfg)
        fpaths[H] = str(OUT_DIR / f"forecast{tag}_h{H}.npy")
        np.save(fpaths[H], f)
        coefs[H] = B[rows]
        # cost-unaware baseline: the same forecast through the library's pipeline
        raw = np.full(p.ret.shape, np.nan)
        raw[lo : b + 1] = f
        al = Alpha(
            name=f"combiner{tag}_ridge_h{H}", family="combiner", idea="2.4",
            description=f"Ridge forecast, horizon {H}, ranked and smoothed (no cost awareness)",
            fn=lambda p_, c_, raw=raw: raw, neutral="industry+style",
        )  # fmt: skip
        ev = evaluate.evaluate(al, p, ctx, window, cost_model=cm, raw=raw)
        evaluate.record(ev)
        baselines[al.name] = ev.summary
    del Z

    ew = library.signal_combo(names, window, "industry+style", f"_ew_all{tag}")
    evaluate.record(ew)
    baselines[ew.alpha.name] = ew.summary

    cfgs = [replace(base, horizon=H, kappa=k) for H in horizons for k in kappas]
    results = []
    with ProcessPoolExecutor(max_workers=min(workers, len(cfgs))) as ex:
        futs = {ex.submit(_run_config, c, window, fpaths[c.horizon]): c for c in cfgs}
        for fut in as_completed(futs):
            s = fut.result()
            log.info("%s: net %.2f (model) %.2f (5 bps), turnover %.1f%%, gross %.2f",
                     s["label"], s["sharpe_net_model"], s["sharpe_net_flat"],
                     100 * s["turnover"], s["gross"])  # fmt: skip
            results.append(s)
    for s in results:
        _record(s["label"], s["cfg"], window, s)
        pnl = pl.DataFrame(s["_pnl"]).with_columns(pl.col("date").cast(pl.Date))
        pdir = evaluate.REGISTRY_DIR / "pnl" / window
        pdir.mkdir(parents=True, exist_ok=True)
        write_parquet_atomic(pnl.select(
            "date", pl.col("net_model").alias("net_best"), pl.col("gross").alias("gross_best"),
            "net_flat",
        ), pdir / f"{s['label']}.parquet")  # fmt: skip
    return write_report(window, names, results, baselines, coefs, p.dates[a : b + 1], tag)


# --------------------------------------------------------------------------- report


def _f(x, nd=2) -> str:
    return "-" if x is None or not np.isfinite(x) else f"{x:.{nd}f}"


def write_report(window, names, results, baselines, coefs, dates, tag: str = "") -> str:
    tr = evaluate.trials(window)
    n_trials = tr.height
    sr_var = float(np.nanvar((tr["sharpe_net"] / np.sqrt(evaluate.ANN)).to_numpy()))
    results = sorted(results, key=lambda s: -np.nan_to_num(s["sharpe_net_model"], nan=-9))
    best = results[0]
    years = best["_pnl"]["date"].astype("datetime64[Y]").astype(int) + 1970
    L = [
        "# Cost-aware alpha combiner",
        "",
        f"Window **{window}** ({dates[0]} to {dates[-1]}), {len(names)} alphas"
        + (
            f" (run `{tag[1:]}`, alphas named explicitly): "
            if tag
            else " (every registered alpha except the momentum near-copies and the dx builds): "
        )
        + ", ".join(names)
        + ". Method in `veyra/research/combine.py`.",
        "",
        "Forecast: daily cross-sectional ridge regressions of the next `horizon` sessions' "
        "industry-relative return on all alpha z-scores, EWMA of the coefficients (half-life "
        "252 sessions), walk-forward. Book: each close maximises forecast minus risk minus "
        "kappa x the cost model (half-spread + square-root impact at $100M) of trading from the "
        "drifted book, industry and beta/vol/size neutral by penalty, mean gross 1. Net Sharpe "
        "is under the cost model (the 5 bps column re-prices the same trades at 5 bps per side), "
        "both with 50 bps a year borrow.",
        "",
        evaluate.trial_line(window),
        "",
        "## Optimiser, every configuration",
        "",
        "| horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover "
        "| holding days | gross | names | cost/yr | DSR |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for s in results:
        dsr = stats.deflated_sharpe(s["_pnl"]["net_model"], n_trials, sr_var)
        L.append(
            f"| {s['cfg']['horizon']} | {s['cfg']['kappa']:g} | {_f(s['sharpe_gross'])} | "
            f"**{_f(s['sharpe_net_model'])}** | {_f(s['sharpe_net_flat'])} | "
            f"{_f(s['sharpe_net_model_lag1'])} | {100 * s['turnover']:.1f}% | "
            f"{_f(s['holding_days'], 0)} | {_f(s['gross'])} | {_f(s['names'], 0)} | "
            f"{100 * s['cost_model_ann']:.1f}% | {_f(dsr)} |"
        )
    L += [
        "",
        "## Baselines (no cost awareness)",
        "",
        "`combiner_ridge_h*`: the same forecast through the library pipeline (ranked, "
        "neutralised, best EWMA smoothing, gross 1). `combo_*_ew_all`: equal-weight average of "
        "the same alphas' scores.",
        "",
        "| baseline | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |",
        "|---|---|---|---|---|---|---|",
    ]
    for k, s in baselines.items():
        L.append(
            f"| {k} | {s['halflife']:g} | {100 * s['turnover']:.1f}% | {_f(s['sharpe_gross'])} | "
            f"{_f(s['sharpe_net'])} | {_f(s['sharpe_net_model'])} | {_f(s['sharpe_net_lag1'])} |"
        )
    L += [
        "",
        f"## Best configuration: {best['label']}",
        "",
        f"Annual gross return {100 * best['ann_ret_gross']:.1f}%, cost {100 * best['cost_model_ann']:.1f}%, "
        f"borrow {100 * best['borrow_ann']:.1f}%, volatility {100 * best['ann_vol']:.1f}%, max drawdown "
        f"{100 * best['max_drawdown']:.1f}%. Mean absolute net exposure: industries summed "
        f"{best['industry_net_abs']:.3f}, beta {best['beta_exposure_abs']:.3f}, size "
        f"{best['size_exposure_abs']:.3f} (z-score x capital).",
        "",
        "| year | SR gross | SR net (model) |",
        "|---|---|---|",
    ]
    for y in np.unique(years):
        sel = years == y
        L.append(
            f"| {y} | {_f(backtest.sharpe(best['_pnl']['gross'][sel]))} | "
            f"{_f(backtest.sharpe(best['_pnl']['net_model'][sel]))} |"
        )
    H = best["cfg"]["horizon"]
    B = coefs[H]
    order = np.argsort(-np.abs(B.mean(axis=0)))
    L += [
        "",
        f"## Learned alpha weights (horizon {H})",
        "",
        "Mean over the window of the coefficient used each day: forecast daily return in bps "
        "per unit of z-score, and the share of days it was positive.",
        "",
        "| alpha | bps per z | positive days |",
        "|---|---|---|",
    ]
    for k in order:
        L.append(f"| {names[k]} | {1e4 * B[:, k].mean():.2f} | {100 * (B[:, k] > 0).mean():.0f}% |")
    out = REPORT.with_name(f"combiner{tag}.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    return str(out)
