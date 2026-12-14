"""Reproduction runs (in-sample 2012-2019 only, panel cut at 2019, no 2020 bars).
usage: repro.py <tag>   -> writes trade logs and summaries under bundle_events/<tag>/"""
import json, logging, sys, time
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
import numpy as np, polars as pl
from veyra.research.intraday import bars as B, costs as C, events as E
from veyra.research.intraday.alphas import liq as L, news as NW, r2_edgar as X

tag = sys.argv[1]
which = sys.argv[2].split(",") if len(sys.argv) > 2 else ["c1", "news", "i11"]
OUT = Path("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/bundle_events") / tag
OUT.mkdir(parents=True, exist_ok=True)
p = X.panel_is()
assert p.dates[-1] <= np.datetime64("2019-12-31")


def run_is(fn, spec, name):
    """events.run for exits that need no next-year bars: years 2012-2019, prev 2011."""
    d0, d1, years = E._window_years("is")
    risk = C.daily_risk(p)
    logs, dropped, sess = [], 0, []
    prev = B.load_year(years[0] - 1)
    for y in years:
        b = B.load_year(y)
        hs = C.spread_table(b, prev, p, spec.cost.spread_model)
        sig = np.asarray(fn(b, p), dtype=np.int8)
        df, dr = E.simulate(b, p, sig, spec, hs, risk, d0, d1)
        logs.append(df); dropped += dr
        sess.append(b.dates[(b.dates >= d0) & (b.dates <= d1)])
        prev = b
    return E.summarise(name, spec, pl.concat(logs), np.concatenate(sess), dropped)


def run_is_var(fn, spec, name):
    d0, d1, years = E._window_years("is")
    risk = C.daily_risk(p)
    logs, dropped, sess = [], 0, []
    prev = B.load_year(years[0] - 1)
    for y in years:
        b = B.load_year(y)
        hs = C.spread_table(b, prev, p, spec.cost.spread_model)
        sig, ex = fn(b, p)
        df, dr = E.simulate(b, p, np.asarray(sig, np.int8), spec, hs, risk, d0, d1, exit_bucket=ex)
        logs.append(df); dropped += dr
        sess.append(b.dates[(b.dates >= d0) & (b.dates <= d1)])
        prev = b
    return E.summarise(name, spec, pl.concat(logs), np.concatenate(sess), dropped)


def save(r, key):
    r.trades.write_parquet(OUT / f"{key}.parquet")
    s = {k: v for k, v in r.summary.items() if isinstance(v, (int, float, str, bool))}
    (OUT / f"{key}.json").write_text(json.dumps(s, indent=1, default=str))
    print(key, r, flush=True)


t0 = time.time()
BAR = C.CostModel(spread_model="bar")
if "c1" in which:
    for cm, lab in ((BAR, "bar"), (C.CostModel(spread_model="quote"), "quote")):
        save(run_is(L.overextension(tot=2.0), E.Spec(exit="close", hedge="SPY", cost=cm), "C1"), f"c1_{lab}")
    print("c1 done", round(time.time() - t0), flush=True)
if "news" in which:
    ev = NW.earnings_open_book(NW.opens_with_context())
    save(run_is(NW.as_signal(ev), E.Spec(exit="close", hedge="SPY", cost=BAR), "EOB"), "eob_close_bar")
    print("news done", round(time.time() - t0), flush=True)
if "i11" in which:
    cx = X.Ctx()
    ev = cx.one_per_company(pl.read_parquet(X.OUT / "i11_events.parquet").filter(pl.col("member")))
    ins = ev.filter(pl.col("kind") == X.INSESSION).select("security_id", "ts", "side", "dv_rank")
    ins.write_parquet(OUT / "i11_ins_events.parquet")
    r = X.run_to_close(ins, "I11 +1min->close", "repro", delay=1.0, pre=(), log_run=False)
    save(r, "i11_insession")
    print("i11 done", round(time.time() - t0), flush=True)
if "run" in which:  # events.run itself (new: never loads 2020 bars), C1 bar costs
    r = E.run(L.overextension(tot=2.0), E.Spec(exit="close", hedge="SPY", cost=BAR), "is", "C1 run", p=p)
    save(r, "c1_bar_eventsrun")
if "varexit" in which:  # per-trade exits: all -1 == spec exit; all k+1+6 == int exit 6
    base = L.overextension(tot=2.0)
    def fn_m1(b, p):
        s = base(b, p); return s, np.full(s.shape, -1, np.int16)
    def fn_h6(b, p):
        s = base(b, p); kk = np.arange(B.NB)[None, :, None] + 1 + 6
        return s, np.broadcast_to(kk, s.shape).astype(np.int16)
    save(run_is_var(fn_m1, E.Spec(exit="close", hedge="SPY", cost=BAR), "C1 var -1"), "c1_var_m1")
    save(run_is(base, E.Spec(exit=6, hedge="SPY", cost=BAR), "C1 h6"), "c1_h6")
    save(run_is_var(fn_h6, E.Spec(exit="close", hedge="SPY", cost=BAR), "C1 var h6"), "c1_var_h6")
if "moc" in which:  # minute_events exit="close" against r2_sharpen.minute_close_trades (I3 log)
    from veyra.research.intraday import minute_events as ME
    from veyra.research.intraday.alphas import r2_sharpen as R
    old = pl.read_parquet(R.ROOT / "i3_jc_close.parquet")
    ev = old.select("id", "security_id", "ts", "side")
    specs = [ME.MSpec(delay=1.0, width=3, exit="close", cost=C.CostModel(spread_model="quote")),
             ME.MSpec(delay=1.0, width=3, exit="last", cost=C.CostModel(spread_model="quote")),
             ME.MSpec(delay=1.0, width=3, exit="next_open", cost=C.CostModel(spread_model="quote")),
             ME.MSpec(delay=1.0, width=3, hold=10_000)]
    res = ME.run_many(ev, specs, "is", ["JC moc", "JC last", "JC moo", "JC none"], p=p)
    for r, k in zip(res, ("jc_moc", "jc_last", "jc_moo", "jc_none")):
        save(r, k)
    print("old I3 log:", old.height, "gross", round(old["gross"].mean() * 1e4, 3), "cost", round(old["cost"].mean() * 1e4, 3))
    j = old.select("id", "security_id", pl.col("gross").alias("g0"), pl.col("cost").alias("c0")).join(
        res[0].trades.select("id", "security_id", "gross", "cost"), on=["id", "security_id"], how="full", coalesce=True)
    print("matched", j.drop_nulls().height, "only old", j.filter(pl.col("gross").is_null()).height,
          "only new", j.filter(pl.col("g0").is_null()).height,
          "max |gross diff| bp", float((j["gross"] - j["g0"]).abs().max() * 1e4),
          "max |cost diff| bp", float((j["cost"] - j["c0"]).abs().max() * 1e4))
