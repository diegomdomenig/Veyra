"""Headline numbers of every module touched by the auction bundle, before / after.

python baseline.py <tag>   -> writes <tag>_summary.json and trade logs <tag>_*.parquet
Nothing is logged to runs.parquet (log=False everywhere)."""

import json
import sys

import numpy as np
import polars as pl

sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import costs as C  # noqa: E402
from veyra.research.intraday.alphas import auction as A  # noqa: E402

OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/bundle_auction/"
tag = sys.argv[1]
parts = sys.argv[2].split(",") if len(sys.argv) > 2 else ["auction", "flows", "orders", "earn"]
out = {}


def keep(name, res):
    s = res.summary
    out[name] = {k: s[k] for k in ("n_trades", "gross_bps", "t_gross", "cost_bps", "net_bps",
                                   "sharpe_gross", "sharpe_net")}
    res.trades.write_parquet(OUT + f"{tag}_{name}.parquet")
    print(name, res, flush=True)


v = A.View()
if "auction" in parts:
    for key in A.CANDIDATES:
        keep(f"auction_{key}", A.run_candidate(v, key) if tag == "before" else
             A.run_candidate(v, key, **({"cut": "1545"} if "composite" in key else {})))

if "flows" in parts:
    from veyra.research.intraday.alphas import r2_flows as R

    e = R.dividend_events(v)
    mcap = R.fund_slice(v)["mcap"]
    adv = R.adv(v)
    rs = R.retail_share(v)
    rs21 = A._lag(A.ts_mean(rs, 21, 10), 1)
    rp = e["r_pay"].to_numpy(); rx = e["r_ex"].to_numpy(); c = e["col"].to_numpy()  # noqa: E702
    dec = rp - 1
    px = v.close[rx - 1, c]
    yld = e["amount"].to_numpy() / px
    with np.errstate(invalid="ignore", divide="ignore"):
        inten_r = yld * mcap[dec, c] / adv[dec, c] * rs21[dec - 1, c]
    e = e.with_columns(pl.Series("inten_r", inten_r), pl.Series("dec", dec),
                       pl.Series("known_ok", e["r_known"].to_numpy() <= dec),
                       pl.Series("mem", v.member[dec, c]))
    e = e.filter(pl.col("known_ok") & pl.col("mem") & ~pl.col("special")
                 & pl.col("inten_r").is_finite()).sort("dec").with_columns(pl.col("dec").cast(pl.Int64))
    d = e["dec"].to_numpy(); x = e["inten_r"].to_numpy(); thr = np.full(len(x), np.nan)  # noqa: E702
    for i in range(len(x)):
        m = (d < d[i]) & (d >= d[i] - 252)
        if m.sum() >= 200:
            thr[i] = np.quantile(x[m], 0.8)
    s = e.filter(pl.Series(x >= thr))
    tl = R.hold_log(v, s["dec"].to_numpy(), s["r_pay"].to_numpy(), s["col"].to_numpy(),
                    np.ones(s.height), "close", "open")
    keep("flows_M13A", R.summarise("M13A", tl, R.is_sessions(v.dates), "M13", log=False))

if "orders" in parts:
    from veyra.research.intraday.alphas import r2_auction_orders as O

    ctx = O.Ctx()
    news = O.news_table()
    keep("orders_M1_k2", O.run_loc(ctx, 2.0, "moo", news=news, log_it=False))

if "earn" in parts:
    from veyra.research.intraday.alphas import r2_earnings as RE

    t = pl.read_parquet(RE.ROOT / "path_table.parquet")
    df, prm = RE.earnings_sets(t)["c_tape30"]
    keep("earn_c_tape30", RE.evaluate_set(v, df, "c_tape30", "x", prm, log=False))
    Z = np.load(RE.ROOT / "echo_panels.npz")
    P = {k: Z[k] for k in Z.files}
    P["dsf"] = A.day_so_far(v, "close")
    with np.errstate(invalid="ignore"):
        P["z_cc"] = (v.ret - v.spy_cc[:, None]) / v.sig_cc
    sigs = RE.echo_signals(v, P)
    earn = np.asarray(v.ad.earn) > 0
    e1d = sigs["e1_down"][1]
    e1e = np.where(A._lag(earn.astype(np.int8)) > 0, e1d, 0).astype(np.int8)
    keep("earn_e1_down", A.evaluate(v, e1d, "on", "e1_down", log=False, cm=RE.CM1))
    keep("earn_e1_down_earn", A.evaluate(v, e1e, "on", "e1_down_earn", log=False, cm=RE.CM1))

json.dump(out, open(OUT + f"{tag}_summary.json", "w"), indent=1, default=float)
