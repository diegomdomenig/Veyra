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
``strategy_<tag>_<method>_opt_h<H>_k<kappa>[_x1530<fill>]``. In-sample only.

Run ``uv run python -m veyra.research.strategies --help``.
"""

from __future__ import annotations

import argparse
import logging
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import replace
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import combine, costs, evaluate, exec1530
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


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.research.strategies", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)  # fmt: skip
    ap.add_argument("--tag", required=True, help="names the alpha set: strategy_<tag>_*")
    ap.add_argument("--add", nargs="*", default=[], help="alphas added to the default set")
    ap.add_argument("--net-positive", action="store_true", help="see `veyra alpha combine`")
    ap.add_argument("--execution", choices=("close", "1530"), default="close")
    ap.add_argument("--methods", nargs="+", default=list(METHODS), choices=METHODS)
    ap.add_argument("--horizons", type=int, nargs="+", default=[1, 5])
    ap.add_argument("--kappas", type=float, nargs="+", default=[0.2, 0.5, 1.0])
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
    names = combine.select(args.add, net_positive=args.net_positive)
    out = run(names, args.tag, args.execution, tuple(args.methods), tuple(args.horizons),
              tuple(args.kappas), args.workers)  # fmt: skip
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
