"""2020-21 diagnosis of the equal-weight finalist (PH-informed, diagnostic only; nothing here
is selected or logged as a PH run). 15:30 signal, VWAP fill, cost model.

Part 1: each of the 70 alphas alone, h0 and its in-sample 15:30 half-life, IS and PH, by year.
Part 2: the finalist's EW forecast (pipeline, half-life 5) on each theme alone and with each
theme left out, by year.
"""

from __future__ import annotations

import logging
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import polars as pl

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
warnings.simplefilter("ignore")


def theme(n: str) -> str:
    if n.startswith("rev_"):
        return "own reversal"
    if n in ("mom_id_12m", "mom_ind_12_1"):
        return "own momentum"
    if n in ("accruals", "cash_prof", "gross_prof", "sue_rev", "bab", "ivol"):
        return "fundamental / risk"
    if n.startswith("ix_"):
        return "intraday-derived"
    if n.startswith("rx_event_"):
        return "event propagation"
    if n.startswith("rx_") and ("mom" in n or n in ("rx_sim_rd_mom12_1", "rx_sim_pc_other126")):
        return "peer momentum"
    if n.startswith("rx_"):
        return "peer reversal / pressure"
    if n in (
        "dx_insider_silence",
        "dx_stake_switch_exit",
        "dx_svr_ex_retail",
        "dx_hf_crowding_unwind",
    ):
        return "dx flows"
    if n in ("dx_factor_seasonality", "dx_weekday_seasonality", "dx_slot_momentum"):
        return "dx seasonal"
    if n.startswith("dx_"):
        return "dx events / text"
    return "other"


def _yr(pnl: pl.DataFrame, col: str) -> dict:
    out = {}
    y = pnl["date"].dt.year()
    for yy in (2020, 2021):
        r = pnl[col].filter(y == yy).to_numpy()
        sd = r.std(ddof=1)
        out[yy] = float(r.mean() / sd * np.sqrt(252)) if sd > 0 else float("nan")
    return out


def one_alpha(name: str, h_is: float) -> dict:
    from veyra.research import evaluate, exec1530
    from veyra.research.alphas import REGISTRY

    s = exec1530._setup()
    ctx, pe, cm = s["ctx"], s["pnl"]["vwap"], s["cm"]
    x = np.load(exec1530.SCORES_DIR / f"{name}.npy").astype(np.float64)
    a = REGISTRY[name]
    hl = tuple(sorted({0.0, float(h_is)}))
    row = {"alpha": name, "theme": theme(name), "h_is": h_is}
    for w in ("is", "ph"):
        ev = evaluate.evaluate(
            a, pe, ctx, w, cost_model=cm, x=x, halflives=hl, headline=float(h_is)
        )
        sm = ev.summary
        row[f"{w}_gross_h0"] = sm["sharpe_gross_h0"]
        row[f"{w}_gross"] = sm["sharpe_gross"]
        row[f"{w}_net_model"] = sm["sharpe_net_model"]
        if w == "ph":
            for yy, v in _yr(ev.pnl, "gross_best").items():
                row[f"g{yy}"] = v
            for yy, v in _yr(ev.pnl, "gross_h0").items():
                row[f"g0_{yy}"] = v
    print("ok", row.get("alpha") or row.get("subset"), flush=True)
    return row


def ew_subset(label: str, names: list[str]) -> dict:
    from dataclasses import replace

    from veyra.research import combine, exec1530, strategies

    s = exec1530._setup()
    p, ctx, pe = s["p1530"], s["ctx"], s["pnl"]["vwap"]
    lo, a_is, _ = combine._window_rows(p, "is")
    b = combine._window_rows(p, "ph")[2]
    Z = exec1530.load_scores(names, ctx.univ, lo, b)
    univ, sic = ctx.univ[lo : b + 1], ctx.sic[lo : b + 1]
    y = combine.target(pe.ret[lo : b + 1], pe.suspect[lo : b + 1], univ, sic, 1, b - lo)
    f = strategies.forecasts("ew", Z, y, univ, p.dates[lo : b + 1], a_is - lo, 1, 1)
    del Z
    fz = replace(
        strategies.FINALISTS["strategy_dx_net_ew_x1530vwap_pipeline_h1"], names=tuple(names)
    )
    res = strategies._ph_pipeline(f"diag_{label}", fz, f, lo)
    row = {"subset": label, "alphas": len(names)}
    for w in ("is", "ph"):
        row[f"{w}_gross"] = res[w]["sharpe_gross"]
        row[f"{w}_net"] = res[w]["sharpe_net_model"]
    for yy, v in _yr(res["ph"]["pnl"], "net_model").items():
        row[f"net{yy}"] = v
    for yy, v in _yr(res["ph"]["pnl"], "gross").items():
        row[f"gross{yy}"] = v
    print("ok", row.get("alpha") or row.get("subset"), flush=True)
    return row


def main():
    logging.basicConfig(level=logging.WARNING)
    from veyra.research import exec1530
    from veyra.research.strategies import DX_NET

    names = list(DX_NET)
    al = pl.read_parquet(exec1530.OUT_DIR / "alphas_is.parquet")
    h = dict(zip(al["alpha"], al["halflife_vwap"], strict=True))
    with ProcessPoolExecutor(max_workers=2) as ex:
        rows = list(ex.map(one_alpha, names, [h[n] for n in names]))
    df1 = pl.DataFrame(rows)
    df1.write_parquet(f"{OUT}/alphas.parquet")
    print("part 1 done", flush=True)

    themes = sorted({theme(n) for n in names})
    jobs = [("all", names)]
    for t in themes:
        inn = [n for n in names if theme(n) == t]
        jobs.append((f"only: {t}", inn))
        jobs.append((f"without: {t}", [n for n in names if theme(n) != t]))
    with ProcessPoolExecutor(max_workers=2) as ex:
        rows = list(ex.map(ew_subset, [j[0] for j in jobs], [j[1] for j in jobs]))
    pl.DataFrame(rows).write_parquet(f"{OUT}/subsets.parquet")
    print("part 2 done", flush=True)


if __name__ == "__main__":
    main()
