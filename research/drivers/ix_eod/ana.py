"""Helpers for slicing the EOD base trade logs (light; no panel)."""
import os, json
import numpy as np, polars as pl
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import eod
OUT = os.path.dirname(os.path.abspath(__file__))
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_cols(30); pl.Config.set_tbl_width_chars(250)

def load(ex="close"):
    t = pl.read_parquet(f"{OUT}/base_{ex}.parquet")
    d = pl.read_parquet(f"{OUT}/base_{ex}_daily.parquet")
    f = pl.read_parquet(f"{OUT}/feat.parquet")
    cal = eod.calendar_flags(d["session"]).join(eod.macro_days(d["session"]), on="session")
    t = t.join(f, on=["session", "col"], how="left").join(cal, on="session", how="left")
    t = t.with_columns(
        (pl.col("side") * pl.col("roib")).alias("roib_a"),     # >0: retail trades with us
        (pl.col("side") * pl.col("ofi")).alias("ofi_a"),
        (pl.col("side") * pl.col("ofi30")).alias("ofi30_a"),
        (pl.col("side") * pl.col("spy_rod")).alias("spy_a"),   # >0: we trade with the market's day move
        (pl.col("side") * pl.col("z30")).alias("z30_a"),        # >0: 15:00-15:30 already reverting our way
        pl.col("z").abs().alias("az"),
        pl.col("session").dt.year().alias("year"),
    )
    spec = E.Spec(exit=ex, hedge="SPY")
    base = E.Result(f"base_{ex}", spec, t, d, {}, None)
    return base

def res(base, mask, name, idea="eod_cond", params=None, log=True):
    r = eod.subset(base, mask, name)
    if log:
        E.log_run(r, "eod", idea, params or {"name": name})
    return r

def row(r, extra=""):
    s = r.summary
    yb = r.by_year
    pos = int((yb["gross_bps"] > 0).sum()) if yb is not None and yb.height else 0
    return (f"{r.name:<44} n={s['n_trades']:>7} /d={s['trades_per_day']:6.1f} g={s['gross_bps']:6.2f} t={s['t_gross']:5.1f} "
            f"hit={s['hit_rate']:.3f} c={s['cost_bps']:5.2f} net={s['net_bps']:6.2f} SRg={s['sharpe_gross']:5.2f} SRn={s['sharpe_net']:6.2f} "
            f"yrs+={pos}/8 top5={s['top5pct_days_share']:.2f} cap={s['capped_share']:.3f} {extra}")

def years(r):
    return " ".join(f"{y}:{g:5.1f}" for y, g in zip(r.by_year["year"], r.by_year["gross_bps"]))

def liq(r):
    t = r.trades.group_by("liq").agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g"), (pl.col("net").mean()*1e4).alias("n")).sort("liq")
    return " ".join(f"L{a}:{g:5.1f}/{n:5.1f}({c})" for a, c, g, n in t.iter_rows())

def binned(base, col, edges, idea, log=True, prefix=""):
    t = base.trades
    x = pl.col(col)
    out = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (x >= lo) & (x < hi)
        r = res(base, t.select(m.fill_null(False)).to_series(), f"{prefix}{col}[{lo},{hi})", idea, {"col": col, "lo": lo, "hi": hi, "pre": prefix}, log)
        print(row(r), flush=True)
        out.append(r)
    return out
