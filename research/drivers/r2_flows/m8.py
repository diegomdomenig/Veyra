import sys, json, numpy as np, polars as pl
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
from veyra.clean import prices
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
dates = v.dates
ev_ids = pl.read_parquet(R.SP500).filter(pl.col("security_id").is_not_null())["security_id"].unique().to_list()
ids = list(v.ad.ids) + sorted(set(ev_ids) - set(v.ad.ids))
pos = {s: i for i, s in enumerate(ids)}
cb = prices.scan().filter(pl.col("security_id").is_in(ids + ["SPLV@2011-05-05"]) | pl.col("ticker").is_in(["SPLV", "SPHB", "SPY"]), pl.col("date").is_between(date(2010, 1, 1), date(2019, 12, 31))).select("date", "security_id", "ticker", "ret", "ret_price").collect()
T, N = len(dates), len(ids)
ret = np.full((T, N), np.nan); retp = np.full((T, N), np.nan)
r = R.rows_of(dates, cb["date"].to_numpy()); c = np.array([pos.get(s, -1) for s in cb["security_id"].to_list()])
ok = (r >= 0) & (c >= 0)
ret[r[ok], c[ok]] = cb["ret"].to_numpy()[ok]; retp[r[ok], c[ok]] = cb["ret_price"].to_numpy()[ok]
etf = {}
for tk in ("SPLV", "SPHB", "SPY"):
    x = cb.filter(pl.col("ticker") == tk).sort("date")
    print(tk, x["security_id"].unique().to_list())
    a = np.full(T, np.nan); rr = R.rows_of(dates, x["date"].to_numpy()); a[rr[rr >= 0]] = x["ret"].to_numpy()[rr >= 0]; etf[tk] = a
mc = np.full((T, N), np.nan); mc[:, :v.ad.N] = R.fund_slice(v)["mcap"]
mem = R.sp500_members(dates, ids, mc)
print("members per year-start:", [int(mem[np.searchsorted(dates, np.datetime64(f"{y}-01-05"))].sum()) for y in range(2011, 2020)])
cal = R.calendar(dates)
def sched(ref_months, eff_months):
    ref, eff = [], []
    for y in range(2011, 2020):
        for rm, em in zip(ref_months, eff_months):
            rd = cal.filter((pl.col("session").dt.year() == y) & (pl.col("session").dt.month() == rm) & pl.col("month_end"))["session"]
            ed = cal.filter((pl.col("session").dt.year() == y) & (pl.col("session").dt.month() == em) & pl.col("opex"))["session"]
            if rd.len() and ed.len():
                ref.append(rd[0]); eff.append(ed[0])
    return R.rows_of(dates, np.array(ref, dtype="datetime64[D]")), R.rows_of(dates, np.array(eff, dtype="datetime64[D]"))
res = {}
for kind, tk in [("lowvol", "SPLV"), ("highbeta", "SPHB")]:
    for lab, (rm, em) in {"JAJO_ref_FMAN_eff": ((1, 4, 7, 10), (2, 5, 8, 11)), "FMAN_ref_MJSD_eff": ((2, 5, 8, 11), (3, 6, 9, 12))}.items():
        ref, eff = sched(rm, em)
        keep = ref >= 252
        ref, eff = ref[keep], eff[keep]
        w = R.low_vol_targets(dates, retp, mem, ref, kind, mkt=etf["SPY"])
        ir = R.index_returns(ret, eff, w)
        m = np.isfinite(ir) & np.isfinite(etf[tk]) & (dates >= np.datetime64("2012-01-01"))
        r2 = np.corrcoef(ir[m], etf[tk][m])[0, 1] ** 2
        te = np.std(ir[m] - etf[tk][m]) * np.sqrt(252)
        print(f"{tk} {lab}: R2 {r2:.4f}, tracking error {te:.4f}, n {m.sum()}")
        res[(kind, lab)] = (ref, eff, w, r2)
import pickle
pickle.dump({"ids": ids, "res": res, "mem_rows": None}, open(OUT + "m8_res.pkl", "wb"))
