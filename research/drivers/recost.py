"""Re-cost the main event candidates with quote-calibrated spreads (CostModel(spread_model='quote')).
In-sample 2012-2019 only. Nothing logged to runs.parquet."""
import time
import polars as pl
from veyra import config
from veyra.research import panel as P
from veyra.research.intraday import events as E, costs as C, minute_events as ME
from veyra.research.intraday.alphas import news as N, liq as L, eod as EOD, leadlag as LL

p = P.cached(); t0 = time.time()
rows = []
def add(name, r, model):
    s = r.summary
    rows.append({"candidate": name, "model": model, **{k: s[k] for k in ("n_trades", "gross_bps", "t_gross", "cost_bps", "net_bps", "sharpe_net")}})
    print(name, model, round(s["gross_bps"], 2), round(s["cost_bps"], 2), round(s["net_bps"], 2), flush=True)

for model in ("bar", "quote"):
    cm = C.CostModel(spread_model=model)
    o = N.opens_with_context()
    r = N.backtest({"A": N.earnings_open_book(o)}, exits=("close", "next_close"), log_runs=False, save=False, cost=cm)
    for k, v in r.items(): add(f"news A {k[1]}", v, model)
    for name, fn in [("liq C1", L.overextension(tot=2.0)), ("liq C2", L.overextension(tot=2.0, min_sd=0.018)),
                     ("liq C3", L.gap_fade(3.0, 0)), ("eod close seasonality", EOD.close_seasonal_signal())]:
        add(name, E.run(fn, E.Spec(exit="close", cost=cm), name=name, p=p), model)
    rr = LL.run_many([("J4", LL.etf_gap(L=3, z=0, k_lo=6, k_hi=23, z_etf=3, follow_max=0.5), E.Spec(exit="close", hedge="own", cost=cm))],
                     p=p, log_family=None)
    add("leadlag J4", rr["J4"], model)
    print(f"{model} done {time.time()-t0:.0f}s", flush=True)
pl.DataFrame(rows).write_parquet(config.DATA_DIR / "research" / "intraday" / "recost_quote.parquet")
with pl.Config(tbl_rows=40, tbl_width_chars=200):
    print(pl.DataFrame(rows))
