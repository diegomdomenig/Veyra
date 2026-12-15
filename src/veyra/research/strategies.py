"""Strategies: one set of alphas combined three ways and traded the same way.

A strategy turns many alpha scores into one forecast and trades it. Three forecasts, all
walk-forward and in daily return units, each traded through the cost-aware optimiser of
``combine`` with the same configurations:

- **ridge**: ``combine.forecast``, one learned coefficient per alpha (EWMA of daily
  cross-sectional ridge regressions);
- **ew**: the equal-weight average of the alpha z-scores, put in return units by the same
  walk-forward regression with that one column;
- **gbm**: LightGBM on the alpha z-scores, refit at the first session of each year on every
  (session, name) whose target was known by then (a fixed random quarter of them), label =
  the combiner's target. Hyperparameters are fixed (``GBM_PARAMS``), not tuned.

As a cost-unaware baseline each forecast also goes through the library pipeline (ranked,
neutralised, best of the EWMA smoothings, gross 1).

Execution:

- ``close``: scores and fills at the same close (the library's convention);
- ``1530``: scores recomputed at 15:30 (``exec1530``; run ``exec1530 alphas`` for the names
  first) and filled either at the close by a market-on-close order (``moc``) or at the
  15:30-16:00 VWAP with the closing auction (``vwap``). Fill returns are not known at 15:30 of
  the same session, so every forecast learns with one more session of lag.

Every optimiser configuration is recorded in the trial registry as
``strategy_<tag>_<method>_opt_h<H>_k<kappa>[_x1530<fill>]``. The comparison is
in-sample only; the finalists in ``FINALISTS`` have one pseudo-holdout run each (``run_ph``).

Composite strategies (``COMPOSITE_STRATEGIES``, ``run_composite``) trade composites of
correlated alphas (``veyra.research.composites``) instead of raw alphas, optionally in separate
fast and slow books that are smoothed on their own and netted into one traded book.

Run ``uv run python -m veyra.research.strategies --help``.
"""

from __future__ import annotations

import argparse
import logging
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import backtest, combine, costs, evaluate, exec1530, ph
from veyra.research import composites as cx
from veyra.research import panel as P
from veyra.research.alphas import Alpha, Ctx

log = logging.getLogger(__name__)

OUT_DIR = config.DATA_DIR / "research" / "strategies"
METHODS = ("ridge", "ew", "gbm")
GBM_PARAMS = {
    "objective": "regression", "learning_rate": 0.05, "num_leaves": 31,
    "min_data_in_leaf": 2000, "feature_fraction": 0.5, "bagging_fraction": 0.5,
    "bagging_freq": 1, "lambda_l2": 10.0, "verbose": -1, "num_threads": 8, "seed": 0,
}  # fmt: skip
GBM_ROUNDS = 200
GBM_SAMPLE = 0.25


# --------------------------------------------------------------------------- forecasts


def refit_rows(dates: np.ndarray, first: int) -> list[int]:
    """Row ``first`` and the first row of every later calendar year."""
    years = dates.astype("datetime64[Y]")
    return [first] + [t for t in range(first + 1, len(dates)) if years[t] != years[t - 1]]


def gbm_forecast(
    Z: np.ndarray, y: np.ndarray, univ: np.ndarray, dates: np.ndarray, first: int, lag: int,
    seed: int = 0,
) -> np.ndarray:  # fmt: skip
    """(R, N) LightGBM forecast from row ``first`` on (NaN before). A model fitted at row r0
    learns from rows s <= r0 - ``lag`` only (the target of row s is known at s + horizon;
    ``lag`` = horizon, plus one for 15:30 decisions) and predicts rows r0 until the next
    refit."""
    import lightgbm as lgb

    K, R, N = Z.shape
    rng = np.random.default_rng(seed)
    ok = univ & np.isfinite(y)
    s_all, i_all = np.nonzero(ok & (rng.random(ok.shape) < GBM_SAMPLE))
    f = np.full((R, N), np.nan)
    refits = refit_rows(dates, first)
    for j, r0 in enumerate(refits):
        r1 = refits[j + 1] if j + 1 < len(refits) else R
        sel = s_all <= r0 - lag
        if sel.sum() < 10 * GBM_PARAMS["min_data_in_leaf"]:
            continue
        X = Z[:, s_all[sel], i_all[sel]].T
        model = lgb.train(GBM_PARAMS, lgb.Dataset(X, y[s_all[sel], i_all[sel]]), GBM_ROUNDS)
        for t in range(r0, r1):
            o = np.nonzero(univ[t])[0]
            if len(o):
                f[t, o] = model.predict(Z[:, t, o].T)
        log.info("gbm: fit at row %d on %d rows, predicted rows %d..%d", r0, sel.sum(), r0,
                 r1 - 1)  # fmt: skip
    return f


def forecasts(
    method: str, Z: np.ndarray, y: np.ndarray, univ: np.ndarray, dates: np.ndarray,
    first: int, horizon: int, extra_lag: int,
) -> np.ndarray:  # fmt: skip
    """(R, N) forecast of ``method`` on rows 0..R-1 (row 0 = the first loaded panel row)."""
    cfg = replace(combine.Config(), horizon=horizon + extra_lag)
    if method == "ridge":
        return combine.forecast(Z, y, univ, cfg)[0]
    if method == "ew":
        s = Z.mean(axis=0, dtype=np.float64)[None].astype(np.float32)
        return combine.forecast(s, y, univ, cfg)[0]
    if method == "gbm":
        return gbm_forecast(Z, y, univ, dates, first, horizon + extra_lag)
    raise ValueError(f"unknown method {method!r}")


# --------------------------------------------------------------------------- driver


def _baseline(name: str, f: np.ndarray, lo: int, p, ctx, pe, cm, window: str) -> dict:
    raw = np.full(p.ret.shape, np.nan)
    raw[lo : lo + f.shape[0]] = f
    al = Alpha(name=name, family="strategy", idea="2.4", description=name,
               fn=lambda p_, c_: raw, neutral="industry+style")  # fmt: skip
    ev = evaluate.evaluate(al, pe, ctx, window, cost_model=cm, raw=raw)
    evaluate.record(ev)
    return ev.summary


def run(
    names: list[str],
    tag: str,
    execution: str = "close",
    methods: tuple[str, ...] = METHODS,
    horizons: tuple[int, ...] = (1, 5),
    kappas: tuple[float, ...] = (0.2, 0.5, 1.0),
    workers: int = 3,
    window: str = "is",
) -> Path:
    if window != "is":
        raise PermissionError("in-sample only")
    if execution not in ("close", "1530"):
        raise ValueError("execution is 'close' or '1530'")
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if execution == "close":
        p = combine._setup()
        lo, a, b = combine._window_rows(p, window)
        ctx = Ctx(p, start_row=lo)
        Z = combine.load_scores(names, ctx.univ, lo, b)
        fills = {"close": p}
        cm = costs.model(p)
        extra = 0
    else:
        s = exec1530._setup()
        p, ctx, cm = s["p1530"], s["ctx"], s["cm"]
        lo, a, b = combine._window_rows(p, window)
        Z = exec1530.load_scores(names, ctx.univ, lo, b)
        fills = dict(s["pnl"])
        extra = 1
    univ, sic = ctx.univ[lo : b + 1], ctx.sic[lo : b + 1]
    dates = p.dates[lo : b + 1]
    jobs, baselines = [], {}
    for fill, pe in fills.items():
        for H in horizons:
            y = combine.target(pe.ret[lo : b + 1], pe.suspect[lo : b + 1], univ, sic, H, b - lo)
            for m in methods:
                f = forecasts(m, Z, y, univ, dates, a - lo, H, extra)
                key = f"{tag}_{m}" + ("" if execution == "close" else f"_x1530{fill}")
                fpath = str(OUT_DIR / f"forecast_{key}_h{H}.npy")
                np.save(fpath, f)
                baselines[f"strategy_{key}_pipeline_h{H}"] = _baseline(
                    f"strategy_{key}_pipeline_h{H}", f, lo, p, ctx, pe, cm, window
                )
                for k in kappas:
                    cfg = replace(combine.Config(), horizon=H, kappa=k, tag=f"_{tag}_{m}")
                    jobs.append((m, fill, cfg, fpath))
    del Z
    log.info("strategies: %d forecasts in %.0fs, %d optimiser runs", len(baselines),
             time.time() - t0, len(jobs))  # fmt: skip
    results = []
    with ProcessPoolExecutor(max_workers=min(workers, len(jobs)), max_tasks_per_child=1) as ex:
        futs = {}
        for m, fill, cfg, fpath in jobs:
            if execution == "close":
                fut = ex.submit(combine._run_config, cfg, window, fpath)
            else:
                fut = ex.submit(exec1530._run_config, cfg, fill, window, fpath)
            futs[fut] = (m, fill)
        for fut in as_completed(futs):
            r = fut.result()
            r["method"], r["fill"] = futs[fut]
            log.info("%s: net %.2f (model), lag1 %.2f, turnover %.1f%%", r["label"],
                     r["sharpe_net_model"], r["sharpe_net_model_lag1"], 100 * r["turnover"])  # fmt: skip
            results.append(r)
    for r in results:
        label = "strategy" + r["label"].removeprefix("combiner")
        combine._record(label, r["cfg"] | {"execution": execution, "fill": r["fill"],
                                           "names": sorted(names)}, window, r)  # fmt: skip
        pl.DataFrame(r["_pnl"]).with_columns(pl.col("date").cast(pl.Date)).write_parquet(
            OUT_DIR / f"pnl_{label}.parquet"
        )
        r["label"] = label
    return write_report(tag, execution, names, results, baselines)


# --------------------------------------------------------------------------- report


def _f(x, nd=2) -> str:
    return "-" if x is None or not np.isfinite(x) else f"{x:.{nd}f}"


def _sr(r: np.ndarray) -> float:
    sd = r.std(ddof=1)
    return float(r.mean() / sd * np.sqrt(evaluate.ANN)) if sd > 0 else float("nan")


def write_report(tag, execution, names, results, baselines) -> Path:
    out = config.REPORTS_DIR / f"strategies_{tag}_{execution}.md"
    results = sorted(results, key=lambda r: -np.nan_to_num(r["sharpe_net_model"], nan=-9))
    L = [
        f"# Strategies `{tag}`, execution {execution}",
        "",
        f"In-sample 2012-2019, {len(names)} alphas: " + ", ".join(names) + ". Method in "
        "`veyra/research/strategies.py`: the same alphas combined by ridge, equal weight or "
        "LightGBM, each traded through the cost-aware optimiser. Net Sharpe is under the cost "
        "model with 50 bps a year borrow; lag1 trades every book one session later.",
        "",
        "## Optimiser, every configuration",
        "",
        "| method | fill | horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | "
        "SR net lag1 | turnover | holding days | cost/yr |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in results:
        L.append(
            f"| {r['method']} | {r['fill']} | {r['cfg']['horizon']} | {r['cfg']['kappa']:g} | "
            f"{_f(r['sharpe_gross'])} | **{_f(r['sharpe_net_model'])}** | "
            f"{_f(r['sharpe_net_flat'])} | {_f(r['sharpe_net_model_lag1'])} | "
            f"{100 * r['turnover']:.1f}% | {_f(r['holding_days'], 0)} | "
            f"{100 * r['cost_model_ann']:.1f}% |"
        )
    L += [
        "",
        "## Cost-unaware baselines (library pipeline, best smoothing)",
        "",
        "| forecast | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |",
        "|---|---|---|---|---|---|---|",
    ]
    for k, s in sorted(baselines.items(), key=lambda kv: -np.nan_to_num(kv[1]["sharpe_net_model"])):
        L.append(
            f"| {k} | {s['halflife']:g} | {100 * s['turnover']:.1f}% | {_f(s['sharpe_gross'])} | "
            f"{_f(s['sharpe_net'])} | {_f(s['sharpe_net_model'])} | {_f(s['sharpe_net_lag1'])} |"
        )
    best = {}
    for r in results:
        best.setdefault((r["method"], r["fill"]), r)
    L += [
        "",
        "## Best configuration of each method, by year (SR net, model)",
        "",
        "| year | " + " | ".join(f"{m} {fl}" for m, fl in best) + " |",
        "|---|" + "---|" * len(best),
    ]
    first = next(iter(best.values()))
    years = first["_pnl"]["date"].astype("datetime64[Y]").astype(int) + 1970
    for y in np.unique(years):
        sel = years == y
        L.append(f"| {y} | " + " | ".join(_f(_sr(r["_pnl"]["net_model"][sel]))
                                           for r in best.values()) + " |")  # fmt: skip
    keys = list(best)
    C = np.corrcoef(np.stack([best[k]["_pnl"]["net_model"] for k in keys]))
    L += [
        "",
        "## Correlation of the best configurations' daily net P&L",
        "",
        "| | " + " | ".join(f"{m} {fl}" for m, fl in keys) + " |",
        "|---|" + "---|" * len(keys),
    ]
    for i, (m, fl) in enumerate(keys):
        L.append(f"| {m} {fl} | " + " | ".join(f"{C[i, j]:.2f}" for j in range(len(keys))) + " |")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    return out


# --------------------------------------------------------------------------- pseudo-holdout

# The 70 alphas of ``--tag dx_net --net-positive``: net Sharpe > 0 at their best smoothing in
# ``summary_is`` (the library default set plus the 35 dx candidates), frozen on 2026-12-14.
DX_NET = (
    "accruals", "bab", "cash_prof", "dx_acquirer_stock_deal", "dx_cfo_surprise_10q",
    "dx_competition_centrality", "dx_eightk_intensity", "dx_factor_seasonality",
    "dx_filing_day_copycat", "dx_geo_segment_mom", "dx_gov_distress_score",
    "dx_hf_crowding_unwind", "dx_insider_silence", "dx_patent_grant_low_attn", "dx_pt_rev_mom",
    "dx_recall_cluster", "dx_rf_change", "dx_rumor_fade", "dx_slot_momentum",
    "dx_stake_switch_exit", "dx_svr_ex_retail", "dx_tax_surprise", "dx_weekday_seasonality",
    "gross_prof", "ivol", "ix_oddlot_lvl", "ix_rkurt_e_21", "ix_rkurt_f_21", "mom_id_12m",
    "mom_ind_12_1", "rev_21d", "rev_id_21d", "rev_resid_5d", "rev_volume_5d",
    "rx_comp_any_mom_12_1", "rx_comp_mut_mom_6m", "rx_comp_sym_mom_12_1",
    "rx_comp_sym_mom_12_1_xown", "rx_event_comp_news", "rx_event_comp_news_noeps",
    "rx_event_eanews_newsbz25_252", "rx_event_eanewsz_newsbz_63", "rx_event_guide_combo3_63",
    "rx_event_pt_sic_21", "rx_event_rating_own13f_63", "rx_fund_pmom126_k25",
    "rx_fund_pmom12_1_fm", "rx_fund_pmom12_1_fm_bar", "rx_fund_pmom12_1_fm_xown",
    "rx_fund_pmom12_1_k50", "rx_fund_pmom12_1_k50_xown", "rx_fund_rev2_k50",
    "rx_fund_revmom_fm", "rx_fund_revmom_fm_xown", "rx_fund_revmom_k25",
    "rx_fund_revmom_k25_xown", "rx_own_press_hiturn_spread21", "rx_own_press_peer21",
    "rx_own_press_peer21_orth", "rx_sim_pc_other126", "rx_sim_rd_mom12_1",
    "rx_sim_txt_mom_combo", "rx_sim_txt_mom_combo_xown", "rx_sim_txt_rev10_o3",
    "rx_stat_coint", "rx_stat_peer_mom", "rx_stat_peer_mom_xown", "rx_supply_part39_mom63",
    "rx_supply_part_mom63", "sue_rev"
)  # fmt: skip


@dataclass(frozen=True)
class Finalist:
    """A strategy frozen in-sample for its one pseudo-holdout run, 15:30 execution.

    ``kind`` "pipeline": the forecast through the library pipeline at the fixed half-life
    ``halflife``; "opt": the cost-aware optimiser at ``kappa``, its risk aversion calibrated
    in-sample. ``is_label`` names the in-sample trial; ``tag`` its alpha set."""

    names: tuple[str, ...]
    tag: str
    method: str
    fill: str
    horizon: int
    kind: str
    halflife: float | None = None
    kappa: float | None = None
    is_label: str = ""


FINALISTS = {
    "strategy_dx_net_ew_x1530vwap_pipeline_h1": Finalist(
        DX_NET, "dx_net", "ew", "vwap", 1, "pipeline", halflife=5.0,
        is_label="strategy_dx_net_ew_x1530vwap_pipeline_h1",
    ),
    "strategy_dx_net_ew_opt_h1_k0.1_x1530vwap": Finalist(
        DX_NET, "dx_net", "ew", "vwap", 1, "opt", kappa=0.1,
        is_label="strategy_dx_net_ew_opt_h1_k0.1_x1530vwap",
    ),
}  # fmt: skip


@dataclass(frozen=True)
class Book:
    """One book of a composite strategy: its composites (``veyra.research.composites``), the
    EWMA half-life of its positions and its share of the strategy's gross."""

    composites: tuple[tuple[str, ...], ...]
    halflife: float
    share: float


@dataclass(frozen=True)
class CompositeStrategy:
    """Books of composites, each forecast and smoothed on its own, then added into one book
    that trades the net (15:30 signal). ``is_net_model`` is the in-sample net Sharpe under the
    cost model when it was frozen; every run must reproduce it."""

    books: tuple[Book, ...]
    fill: str = "vwap"
    horizon: int = 1
    is_net_model: float = float("nan")


COMPOSITE_STRATEGIES = {
    # the first finalist as a composite strategy: every alpha its own composite (equal weight)
    "strategy_dx_net_ew_x1530vwap_h5": CompositeStrategy(
        (Book(tuple((a,) for a in sorted(DX_NET)), 5.0, 1.0),), is_net_model=1.9008,
    ),
    "strategy_dx_net_comp_x1530vwap_h5": CompositeStrategy(
        (Book(cx.COMPOSITES_ALL, 5.0, 1.0),), is_net_model=2.2668,
    ),
    "strategy_dx_net_fastslow_x1530vwap_h10_10_f40": CompositeStrategy(
        (Book(cx.COMPOSITES_FAST, 10.0, 0.4), Book(cx.COMPOSITES_SLOW, 10.0, 0.6)),
        is_net_model=2.3793,
    ),
}  # fmt: skip


def _pnl_frame(dates, gross, net_model, net_flat) -> pl.DataFrame:
    return pl.DataFrame({"date": dates, "gross": gross, "net_model": net_model,
                         "net_flat": net_flat}).with_columns(pl.col("date").cast(pl.Date))  # fmt: skip


def _ph_pipeline(name: str, fz: Finalist, f: np.ndarray, lo: int) -> dict:
    """The forecast through the library pipeline at the frozen half-life, on both windows."""
    from veyra.research import backtest

    s = exec1530._setup()
    p, ctx, pe, cm = s["p1530"], s["ctx"], s["pnl"][fz.fill], s["cm"]
    raw = np.full(p.ret.shape, np.nan)
    raw[lo : lo + f.shape[0]] = f
    al = Alpha(name=name, family="strategy", idea="2.4", description=name,
               fn=lambda p_, c_: raw, neutral="industry+style")  # fmt: skip
    x = evaluate.prepare(raw, ctx, al.neutral, al.transform)
    out = {}
    for w in ("is", "ph"):
        ev = evaluate.evaluate(al, pe, ctx, w, cost_model=cm, raw=raw, x=x, headline=fz.halflife)
        a, z = combine._window_rows(p, w)[1:]
        bt = slice(a - evaluate.BACKTEST_MARGIN, z + 1)
        wt = evaluate.weights(x, ctx, al.neutral, fz.halflife, al.scale, first_row=bt.start)[bt]
        d0, d1 = p.dates[a], p.dates[z]
        flat = backtest.run(wt, pe.ret[bt], pe.dates[bt], cost_bps=evaluate.COST_BPS,
                            suspect=pe.suspect[bt]).window(d0, d1)  # fmt: skip
        model = backtest.run(wt, pe.ret[bt], pe.dates[bt], suspect=pe.suspect[bt],
                             **{k: v[bt] for k, v in cm.items()}).window(d0, d1)  # fmt: skip
        sm = ev.summary
        if not np.isclose(_sr(model.net), sm["sharpe_net_model"], atol=1e-6):
            raise RuntimeError(f"{w}: model P&L {_sr(model.net):.4f} != evaluate "
                               f"{sm['sharpe_net_model']:.4f}")  # fmt: skip
        out[w] = {
            "sharpe_gross": sm["sharpe_gross"], "sharpe_net_model": sm["sharpe_net_model"],
            "sharpe_net_flat": sm["sharpe_net"], "sharpe_lag1": sm["sharpe_net_lag1"],
            "lag1_costs": "5 bps", "turnover": sm["turnover"],
            "cost_model_ann": sm["cost_model_ann"],
            "pnl": _pnl_frame(model.dates, model.gross, model.net, flat.net),
        }  # fmt: skip
    return out


def _ph_opt(fz: Finalist, f: np.ndarray, lo: int) -> dict:
    """The optimiser at the frozen kappa: risk aversion and neutrality scale calibrated on the
    in-sample rows, then the same book run on through the pseudo-holdout."""
    from veyra.research import risk

    s = exec1530._setup()
    p, ctx, pe, cm = s["p1530"], s["ctx"], s["pnl"][fz.fill], s["cm"]
    _, a_is, b_is = combine._window_rows(p, "is")
    _, a, b = combine._window_rows(p, "ph")
    cfg = replace(combine.Config(), horizon=fz.horizon, kappa=fz.kappa)
    inp_is = exec1530.inputs(f[: b_is - lo + 1], fz.fill, lo, b_is)
    lam, W_is = combine.calibrate(inp_is, cfg, slice(a_is - lo, b_is - lo + 1))
    W = combine.run_book(exec1530.inputs(f, fz.fill, lo, b), cfg, lam,
                         med_s2=combine.median_s2(inp_is))  # fmt: skip
    if not np.allclose(W[: W_is.shape[0]], W_is, atol=1e-10):
        raise RuntimeError("the in-sample rows of the book changed when it ran on")
    out = {"lam": lam}
    for w, (x0, x1) in (("is", (a_is, b_is)), ("ph", (a, b))):
        expo = (risk.exposure(ctx, "beta")[x0 : x1 + 1], ctx.sic[x0 : x1 + 1],
                risk.exposure(ctx, "size")[x0 : x1 + 1])  # fmt: skip
        r = combine.assess(W, pe, lo, slice(x0 - lo, x1 - lo + 1), cm, expo)
        out[w] = {
            "sharpe_gross": r["sharpe_gross"], "sharpe_net_model": r["sharpe_net_model"],
            "sharpe_net_flat": r["sharpe_net_flat"], "sharpe_lag1": r["sharpe_net_model_lag1"],
            "lag1_costs": "model", "turnover": r["turnover"],
            "cost_model_ann": r["cost_model_ann"],
            "pnl": _pnl_frame(*(r["_pnl"][k] for k in ("date", "gross", "net_model", "net_flat"))),
        }  # fmt: skip
    return out


def _by(pnl: pl.DataFrame, every: str) -> pl.DataFrame:
    sr = [(pl.col(c).mean() / pl.col(c).std() * np.sqrt(evaluate.ANN)).alias(c)
          for c in ("gross", "net_model")]  # fmt: skip
    return pnl.group_by_dynamic("date", every=every).agg(
        *sr, (pl.col("net_model").sum() * 100).alias("net_pct")
    )


def _maxdd(r: pl.Series) -> float:
    eq = (1 + r.to_numpy()).cumprod()
    return float((eq / np.maximum.accumulate(eq) - 1).min())


def run_ph(name: str, allow_ph: bool = False, rerun_reason: str | None = None) -> Path:
    """The one pseudo-holdout run (2020-2021) of the finalist ``name``, frozen in
    ``FINALISTS``. The forecast runs walk-forward from the in-sample start; its in-sample rows
    must reproduce the stored in-sample forecast, and the in-sample result is recomputed
    alongside. Logged in ``reports/pseudo_holdout_log.md``; a second run needs
    ``rerun_reason``."""
    ph.require("ph", allow_ph)
    ph.check_not_run(name, rerun_reason)
    fz = FINALISTS[name]
    s = exec1530._setup()
    p, ctx, pe = s["p1530"], s["ctx"], s["pnl"][fz.fill]
    lo, a_is, b_is = combine._window_rows(p, "is")
    b = combine._window_rows(p, "ph")[2]
    ph.guard(p.dates[b], "last session of the run")
    Z = exec1530.load_scores(list(fz.names), ctx.univ, lo, b)
    univ, sic = ctx.univ[lo : b + 1], ctx.sic[lo : b + 1]
    y = combine.target(pe.ret[lo : b + 1], pe.suspect[lo : b + 1], univ, sic, fz.horizon, b - lo)
    f = forecasts(fz.method, Z, y, univ, p.dates[lo : b + 1], a_is - lo, fz.horizon, 1)
    del Z
    stored = np.load(OUT_DIR / f"forecast_{fz.tag}_{fz.method}_x1530{fz.fill}_h{fz.horizon}.npy")
    if not np.allclose(f[: stored.shape[0]], stored, atol=1e-12, equal_nan=True):
        raise RuntimeError("the in-sample forecast does not reproduce the stored one")
    res = _ph_pipeline(name, fz, f, lo) if fz.kind == "pipeline" else _ph_opt(fz, f, lo)
    ph_r, is_r = res["ph"], res["is"]
    pnl = ph_r["pnl"]
    pnl.write_parquet(ph.path("strategies", f"pnl_{name}.parquet", mkdir=True))
    years = pnl["date"].dt.year()
    by_year = {
        y: {"sharpe_gross": _sr(pnl["gross"].filter(years == y).to_numpy()),
            "sharpe_net": _sr(pnl["net_model"].filter(years == y).to_numpy())}
        for y in ph.PH_YEARS
    }  # fmt: skip
    frozen = {k: v for k, v in asdict(fz).items() if k != "names"} | {
        "alphas": len(fz.names), "execution": "15:30 signal", "cost": "cost model, 50 bps borrow",
        "is_sharpe_net_model": round(is_r["sharpe_net_model"], 3),
    }  # fmt: skip
    if "lam" in res:
        frozen["lam"] = res["lam"]
    line = ph.log_ph_run(
        name,
        gross={"sharpe": ph_r["sharpe_gross"]},
        net={"sharpe_model": ph_r["sharpe_net_model"], "sharpe_5bps": ph_r["sharpe_net_flat"],
             f"sharpe_lag1 ({ph_r['lag1_costs']})": ph_r["sharpe_lag1"],
             "turnover": ph_r["turnover"], "cost_ann": ph_r["cost_model_ann"]},
        by_year=by_year, frozen=frozen, family="strategy",
        note=f"window {ph.PH_START}..{ph.PH_END}; in-sample rerun net "
             f"{is_r['sharpe_net_model']:.2f} (model)",
        rerun_reason=rerun_reason,
    )  # fmt: skip
    log.info("PH logged: %s", line)
    return write_ph_report(name, fz, res)


def write_ph_report(name: str, fz: Finalist, res: dict) -> Path:
    out = config.REPORTS_DIR / "pseudo_holdout" / f"{name}.md"
    rows = [("SR gross", "sharpe_gross"), ("**SR net (model)**", "sharpe_net_model"),
            ("SR net (5 bps)", "sharpe_net_flat"), ("SR lag1", "sharpe_lag1")]  # fmt: skip
    how = (f"library pipeline, half-life {fz.halflife:g}" if fz.kind == "pipeline"
           else f"cost-aware optimiser, kappa {fz.kappa:g} (risk aversion {res['lam']:.4g}, "
                "calibrated in-sample)")  # fmt: skip
    L = [
        f"# Pseudo-holdout: `{name}`",
        "",
        f"{fz.method} forecast of {len(fz.names)} alphas (`{fz.tag}`, frozen in "
        f"`strategies.DX_NET`), horizon {fz.horizon}, {how}; 15:30 signal, {fz.fill} fill. "
        "Forecast walk-forward from 2011; nothing chosen on 2020-2021. Net under the cost model "
        f"with 50 bps a year borrow; lag1 costs: {res['ph']['lag1_costs']}.",
        "",
        "| | in-sample 2012-2019 | **pseudo-holdout 2020-2021** |",
        "|---|---|---|",
    ]
    for lab, k in rows:
        L.append(f"| {lab} | {_f(res['is'][k])} | **{_f(res['ph'][k])}** |")
    for lab, k in (("turnover", "turnover"), ("cost / yr", "cost_model_ann")):
        L.append(f"| {lab} | {100 * res['is'][k]:.1f}% | {100 * res['ph'][k]:.1f}% |")
    L.append(f"| max drawdown (net) | {100 * _maxdd(res['is']['pnl']['net_model']):.1f}% | "
             f"{100 * _maxdd(res['ph']['pnl']['net_model']):.1f}% |")  # fmt: skip
    for title, w, every in (("By year", None, "1y"), ("Pseudo-holdout by quarter", "ph", "1q")):
        L += ["", f"## {title}", "", "| period | SR gross | SR net (model) | net return |",
              "|---|---|---|---|"]  # fmt: skip
        pnl = res[w]["pnl"] if w else pl.concat([res["is"]["pnl"], res["ph"]["pnl"]])
        for r in _by(pnl, every).iter_rows(named=True):
            per = str(r["date"])[:4] if every == "1y" else f"{r['date']:%Y-%m}"
            L.append(f"| {per} | {_f(r['gross'])} | {_f(r['net_model'])} | {r['net_pct']:.1f}% |")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    return out


# --------------------------------------------------------------------------- composite strategies


def book_forecast(book: Book, ctx, pe, lo: int, b: int, horizon: int) -> np.ndarray:
    """(b - lo + 1, N) walk-forward forecast of a book: the weighted mean of its alphas'
    15:30 scores put in return units like the ``ew`` method (one session of extra lag)."""
    w = cx.weights(book.composites)
    names = sorted(w)
    Z = exec1530.load_scores(names, ctx.univ, lo, b)
    univ, sic = ctx.univ[lo : b + 1], ctx.sic[lo : b + 1]
    y = combine.target(pe.ret[lo : b + 1], pe.suspect[lo : b + 1], univ, sic, horizon, b - lo)
    sig = np.tensordot(np.array([w[n] for n in names]), Z, axes=1).astype(np.float32)
    del Z
    cfg = replace(combine.Config(), horizon=horizon + 1)
    return combine.forecast(sig[None], y, univ, cfg)[0]


def composite_weights(
    cs: CompositeStrategy, s: dict, lo: int, b: int, first_row: int
) -> np.ndarray:
    """Positions of the strategy on panel rows ``first_row``..``b``: each book through the
    library pipeline at its half-life (gross 1), scaled by its share and added."""
    p, ctx, pe = s["p1530"], s["ctx"], s["pnl"][cs.fill]
    W = np.zeros((b + 1 - first_row, p.ret.shape[1]))
    for book in cs.books:
        f = book_forecast(book, ctx, pe, lo, b, cs.horizon)
        raw = np.full(p.ret.shape, np.nan)
        raw[lo : lo + f.shape[0]] = f
        x = evaluate.prepare(raw, ctx, "industry+style", "rank")
        wb = evaluate.weights(x, ctx, "industry+style", book.halflife, "rank", first_row=first_row)
        W += book.share * np.nan_to_num(wb[first_row : b + 1])
    return W


def _composite_stats(W: np.ndarray, s: dict, fill: str, rows: slice, d0, d1) -> dict:
    pe, cm = s["pnl"][fill], s["cm"]
    kw = {"suspect": pe.suspect[rows]} | {k: v[rows] for k, v in cm.items()}
    model = backtest.run(W, pe.ret[rows], pe.dates[rows], **kw).window(d0, d1)
    lag1 = backtest.run(W, pe.ret[rows], pe.dates[rows], lag=1, **kw).window(d0, d1)
    flat = backtest.run(W, pe.ret[rows], pe.dates[rows], cost_bps=evaluate.COST_BPS,
                        suspect=pe.suspect[rows]).window(d0, d1)  # fmt: skip
    cost = model.gross - model.net
    return {
        "sharpe_gross": _sr(model.gross), "sharpe_net_model": _sr(model.net),
        "sharpe_net_flat": _sr(flat.net), "sharpe_lag1": _sr(lag1.net), "lag1_costs": "model",
        "turnover": float(np.mean(model.turnover)),
        "cost_model_ann": float(np.mean(cost) * evaluate.ANN),
        "pnl": _pnl_frame(model.dates, model.gross, model.net, flat.net),
    }  # fmt: skip


HO_TOL = 0.05  # in-sample net Sharpe drift allowed on the longer (holdout) panel


def run_composite(
    name: str, allow_ph: bool = False, rerun_reason: str | None = None, allow_ho: bool = False
) -> Path:
    """In-sample run of the composite strategy ``name`` (must reproduce ``is_net_model``) and,
    with ``allow_ph``, its logged pseudo-holdout run 2020-2021 from the same book. With
    ``allow_ho`` (holdout open, its own data root) the same book runs on through the holdout;
    every such run is logged in ``reports/holdout/holdout_log.md``. The longer panel has more
    columns (later members), so the in-sample result may drift by up to ``HO_TOL``."""
    cs = COMPOSITE_STRATEGIES[name]
    if allow_ho:
        if not config.HOLDOUT_OPEN:
            raise PermissionError("the holdout is sealed: run with VEYRA_HOLDOUT=open")
        ph.require("ho", allow_ho)
        return _run_holdout(name, cs)
    windows = ("is", "ph") if allow_ph else ("is",)
    if allow_ph:
        ph.require("ph", allow_ph)
        ph.check_not_run(name, rerun_reason)
    s = exec1530._setup()
    p = s["p1530"]
    lo, a_is, _ = combine._window_rows(p, "is")
    b = combine._window_rows(p, windows[-1])[2]
    ph.guard(p.dates[b], "last session of the run")
    first = a_is - evaluate.BACKTEST_MARGIN
    W = composite_weights(cs, s, lo, b, first)
    rows = slice(first, b + 1)
    res = {}
    for w in windows:
        a, z = combine._window_rows(p, w)[1:]
        res[w] = _composite_stats(W, s, cs.fill, rows, p.dates[a], p.dates[z])
    got = res["is"]["sharpe_net_model"]
    if np.isfinite(cs.is_net_model) and abs(got - cs.is_net_model) > 1e-3:
        raise RuntimeError(f"in-sample net {got:.4f} does not reproduce {cs.is_net_model:.4f}")
    log.info("%s in-sample: net %.4f (model), lag1 %.4f", name, got, res["is"]["sharpe_lag1"])
    if allow_ph:
        ph_r, pnl = res["ph"], res["ph"]["pnl"]
        pnl.write_parquet(ph.path("strategies", f"pnl_{name}.parquet", mkdir=True))
        years = pnl["date"].dt.year()
        by_year = {
            y: {"sharpe_gross": _sr(pnl["gross"].filter(years == y).to_numpy()),
                "sharpe_net": _sr(pnl["net_model"].filter(years == y).to_numpy())}
            for y in ph.PH_YEARS
        }  # fmt: skip
        frozen = {
            "books": [{"composites": len(bk.composites),
                       "alphas": sum(len(c) for c in bk.composites),
                       "halflife": bk.halflife, "share": bk.share} for bk in cs.books],
            "fill": cs.fill, "horizon": cs.horizon, "execution": "15:30 signal",
            "cost": "cost model, 50 bps borrow", "is_sharpe_net_model": round(got, 3),
        }  # fmt: skip
        line = ph.log_ph_run(
            name,
            gross={"sharpe": ph_r["sharpe_gross"]},
            net={"sharpe_model": ph_r["sharpe_net_model"], "sharpe_5bps": ph_r["sharpe_net_flat"],
                 "sharpe_lag1 (model)": ph_r["sharpe_lag1"], "turnover": ph_r["turnover"],
                 "cost_ann": ph_r["cost_model_ann"]},
            by_year=by_year, frozen=frozen, family="strategy",
            note=f"window {ph.PH_START}..{ph.PH_END}; composites frozen in-sample 2026-12-14; "
                 "2020-21 had already been seen by earlier finalists",
            rerun_reason=rerun_reason,
        )  # fmt: skip
        log.info("PH logged: %s", line)
    return write_composite_report(name, cs, res)


def _run_holdout(name: str, cs: CompositeStrategy) -> Path:
    windows = ("is", "ph", "ho")
    s = exec1530._setup()
    p = s["p1530"]
    lo, a_is, _ = combine._window_rows(p, "is")
    b = combine._window_rows(p, "ho")[2]
    ph.guard(p.dates[b], "last session of the run")
    first = a_is - evaluate.BACKTEST_MARGIN
    W = composite_weights(cs, s, lo, b, first)
    rows = slice(first, b + 1)
    res = {}
    for w in windows:
        a, z = combine._window_rows(p, w)[1:]
        res[w] = _composite_stats(W, s, cs.fill, rows, p.dates[a], p.dates[z])
    got = res["is"]["sharpe_net_model"]
    drift = got - cs.is_net_model
    if not abs(drift) <= HO_TOL:
        raise RuntimeError(f"in-sample net {got:.4f} on the holdout panel is too far from the "
                           f"frozen {cs.is_net_model:.4f}")  # fmt: skip
    pnl = pl.concat([res[w]["pnl"] for w in windows])
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    pnl.write_parquet(OUT_DIR / f"pnl_ho_{name}.parquet")
    years = pnl["date"].dt.year()
    yrs = sorted(set(years.to_list()) - set(range(2012, 2020)))
    by_year = " ".join(
        f"{y}:{_sr(pnl['net_model'].filter(years == y).to_numpy()):.2f}" for y in yrs
    )
    ho = res["ho"]
    line = (
        f"| {datetime.now(UTC):%Y-%m-%d %H:%M} | {name} | {ph.commit()} | "
        f"{got:.2f} (frozen {cs.is_net_model:.2f}) | {res['ph']['sharpe_net_model']:.2f} | "
        f"{ho['sharpe_gross']:.2f} | **{ho['sharpe_net_model']:.2f}** | {ho['sharpe_lag1']:.2f} | "
        f"{100 * ho['turnover']:.1f}% | {by_year} |"
    )  # fmt: skip
    path = config.REPORTS_DIR / "holdout_log.md"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "# Holdout log (2022 onwards)\n\nEvery strategy run on the holdout, one line each. "
            "Net under the cost model; by year: net Sharpe.\n\n"
            "| when (UTC) | name | commit | IS net | PH net | HO gross | **HO net** | HO lag1 | "
            "turnover | by year (net) |\n|---|---|---|---|---|---|---|---|---|---|\n",
            encoding="utf-8",
        )  # fmt: skip
    with path.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    log.info("holdout logged: %s", line)
    return write_composite_report(name, cs, res)


def write_composite_report(name: str, cs: CompositeStrategy, res: dict) -> Path:
    sub = "holdout" if "ho" in res else "pseudo_holdout" if "ph" in res else "strategies"
    out = (config.REPORTS_DIR if "ho" in res else config.REPORTS_DIR / sub) / f"{name}.md"
    cols = [w for w in ("is", "ph", "ho") if w in res]
    head = {"is": "in-sample 2012-2019", "ph": "**pseudo-holdout 2020-2021**",
            "ho": f"**holdout 2022-{P.DEV_END.year}**"}  # fmt: skip
    books = "; ".join(
        f"{len(bk.composites)} composites of {sum(len(c) for c in bk.composites)} alphas, "
        f"half-life {bk.halflife:g}, {100 * bk.share:.0f}% of gross" for bk in cs.books
    )  # fmt: skip
    L = [
        f"# Composite strategy: `{name}`",
        "",
        f"Books ({books}) from `veyra.research.composites`, each forecast like the equal-weight "
        "method and smoothed on its own, then added into one book that trades the net. "
        f"15:30 signal, {cs.fill} fill, horizon {cs.horizon}. Net under the cost model with "
        "50 bps a year borrow; lag1 also under the cost model.",
        "",
        "| | " + " | ".join(head[w] for w in cols) + " |",
        "|---" * (len(cols) + 1) + "|",
    ]
    for lab, k in (("SR gross", "sharpe_gross"), ("**SR net (model)**", "sharpe_net_model"),
                   ("SR net (5 bps)", "sharpe_net_flat"), ("SR lag1", "sharpe_lag1")):  # fmt: skip
        L.append(f"| {lab} | " + " | ".join(_f(res[w][k]) for w in cols) + " |")
    for lab, k in (("turnover", "turnover"), ("cost / yr", "cost_model_ann")):
        L.append(f"| {lab} | " + " | ".join(f"{100 * res[w][k]:.1f}%" for w in cols) + " |")
    L.append("| max drawdown (net) | " + " | ".join(
        f"{100 * _maxdd(res[w]['pnl']['net_model']):.1f}%" for w in cols) + " |")  # fmt: skip
    L += ["", "## By year", "", "| year | SR gross | SR net (model) | net return |",
          "|---|---|---|---|"]  # fmt: skip
    for r in _by(pl.concat([res[w]["pnl"] for w in cols]), "1y").iter_rows(named=True):
        L.append(f"| {str(r['date'])[:4]} | {_f(r['gross'])} | {_f(r['net_model'])} | "
                 f"{r['net_pct']:.1f}% |")  # fmt: skip
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    return out


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.research.strategies", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)  # fmt: skip
    ap.add_argument("--tag", help="names the alpha set: strategy_<tag>_*")
    ap.add_argument("--add", nargs="*", default=[], help="alphas added to the default set")
    ap.add_argument("--net-positive", action="store_true", help="see `veyra alpha combine`")
    ap.add_argument("--execution", choices=("close", "1530"), default="close")
    ap.add_argument("--methods", nargs="+", default=list(METHODS), choices=METHODS)
    ap.add_argument("--horizons", type=int, nargs="+", default=[1, 5])
    ap.add_argument("--kappas", type=float, nargs="+", default=[0.2, 0.5, 1.0])
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument(
        "--ph", choices=sorted(FINALISTS), help="the one pseudo-holdout run of a finalist"
    )
    ap.add_argument(
        "--composite", choices=sorted(COMPOSITE_STRATEGIES),
        help="a composite strategy: in-sample, plus its logged 2020-2021 run with --allow-ph",
    )  # fmt: skip
    ap.add_argument("--allow-ph", action="store_true", help="required with --ph")
    ap.add_argument(
        "--allow-ho", action="store_true",
        help="with --composite: run on through the holdout (VEYRA_HOLDOUT=open; logged)",
    )  # fmt: skip
    ap.add_argument("--rerun-reason", help="a second --ph run of a finalist (logged)")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
    if args.composite:
        out = run_composite(args.composite, args.allow_ph, args.rerun_reason, args.allow_ho)
        print(f"wrote {out}")
        return
    if args.ph:
        print(f"wrote {run_ph(args.ph, args.allow_ph, args.rerun_reason)}")
        return
    if not args.tag:
        ap.error("--tag is required (or --ph)")
    names = combine.select(args.add, net_positive=args.net_positive)
    out = run(names, args.tag, args.execution, tuple(args.methods), tuple(args.horizons),
              tuple(args.kappas), args.workers)  # fmt: skip
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
