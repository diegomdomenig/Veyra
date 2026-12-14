import pickle, numpy as np, polars as pl
from pathlib import Path
from veyra.research.intraday.alphas import r2_sharpen as R, liq, _auction_data as AD
pl.Config(tbl_rows=80, tbl_cols=30, tbl_width_chars=250)
CACHE = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\cache")
SESS = liq.sessions(CACHE)
ev = pl.read_parquet(R.ROOT / "i4_c1_candidates.parquet")
c = pl.col
def first(df):
    return df.sort("session", "security_id", "bucket").unique(["session", "security_id"], keep="first", maintain_order=True)
def mk(df):
    return df.select("session", "bucket", "security_id", "side", "liq_rank", "year", "yrow", "eid", "stop_k", "sd_d",
                     pl.col("g_close").alias("gross"), pl.col("c_close").alias("cost"), "capped", "g_h12", "c_h12",
                     "n_bef", "inf_bef", "k8_bef").with_columns((c("gross") - c("cost")).alias("net")).filter(c("gross").is_finite())
sets = pickle.load(open("i4_sets.pkl", "rb"))
rows = []
for nm, f in {"C1 Jev no-news, multi-ticker unscored ignored (a2)": c("infw_bef") == 0,
              "C1 Jev no-news (a2) + no 8-K": (c("infw_bef") == 0) & (c("k8_bef") == 0)}.items():
    for sub, extra in (("", pl.lit(True)), (" [C2 sigma>=1.8%]", c("sd_d") >= 0.018)):
        t = mk(first(ev.filter(f & extra)))
        r = R.summarise(nm + sub + " (table)", t, SESS, idea="I4 overextension fade no-news definitions (liq table, bar costs)",
                        params={"filter": nm, "c2": bool(sub)})
        rows.append(R.row(r)); sets[nm + sub] = t
print(pl.DataFrame(rows).drop("hit"))
base = sets["C1 (liq: no article)"]
for k in ("C1 Jev no-news, multi-ticker unscored ignored (a2)", "C1 Jev no-news (a2) + no 8-K"):
    new = sets[k].join(base.select("session", "security_id"), on=["session", "security_id"], how="anti")
    print(k, "added trades", new.height, "gross", round(new["gross"].mean() * 1e4, 2), "t", R.spread_test(new.with_columns(pl.lit(True).alias("x")), c("x")))
pickle.dump(sets, open("i4_sets.pkl", "wb"))

# ---------------- news stop (c)
def with_stop(t):
    out = []
    for y in range(2012, 2020):
        s = t.filter(c("year") == y)
        if s.is_empty():
            continue
        z = np.load(CACHE / f"moves_{y}.npz")
        yr = s["yrow"].to_numpy()
        pv = z["path_v"][yr].astype(np.float64)
        etf = dict(np.load(CACHE / f"etf_{y}.npz"))
        hc, hv = liq.hedge_paths(s, etf)
        k = s["bucket"].to_numpy().astype(int); sk = s["stop_k"].to_numpy().astype(int)
        h = sk - k
        side = s["side"].to_numpy().astype(float)
        stop = (sk >= 0) & (sk + 1 < 78) & (h >= 1)
        hh = np.clip(h, 0, 77)
        g_stop = side * (pv[np.arange(len(s)), hh] - hv[np.arange(len(s)), hh])
        stop &= np.isfinite(g_stop)
        skip = (sk >= 0) & (h == 0)
        g = np.where(stop, g_stop, s["gross"].to_numpy())
        cst = np.where(stop, s["c_h12"].to_numpy(), s["cost"].to_numpy())
        g = np.where(skip, 0.0, g); cst = np.where(skip, 0.0, cst)
        out.append(s.with_columns(pl.Series("gross_stop", g), pl.Series("cost_stop", cst), pl.Series("stopped", stop), pl.Series("skipped", skip)))
    return pl.concat(out)
srows = []
for k in ("C1 (liq: no article)", "C1 (liq: no article) [C2 sigma>=1.8%]", "C1 Jev no-news (a2) + no 8-K", "C1 Jev no-news (a2) + no 8-K [C2 sigma>=1.8%]"):
    t = with_stop(sets[k])
    st = t.filter(c("stopped"))
    srows.append({"set": k, "n": t.height, "stopped": st.height, "skipped": int(t["skipped"].sum()),
                  "gross": round(t["gross"].mean()*1e4, 2), "gross_stop": round(t["gross_stop"].mean()*1e4, 2),
                  "stopped_g_close": round(st["gross"].mean()*1e4, 2), "stopped_g_stop": round(st["gross_stop"].mean()*1e4, 2),
                  "cost": round(t["cost"].mean()*1e4, 2), "cost_stop": round(t["cost_stop"].mean()*1e4, 2)})
    tt = t.with_columns(c("gross_stop").alias("gross"), c("cost_stop").alias("cost")).with_columns((c("gross") - c("cost")).alias("net"))
    r = R.summarise(k + " + news stop (table)", tt.select("session", "bucket", "security_id", "side", "liq_rank", "gross", "cost", "net", "capped"), SESS,
                    idea="I4 (c) news stop on the overextension fade (liq table, bar costs)", params={"set": k, "stop": "materiality>=2"})
    srows[-1].update({"t_stop": round(r.summary["t_gross"], 2), "yrs_stop": int((r.by_year["gross_bps"] > 0).sum())})
print(pl.DataFrame(srows))

# ---------------- M31 gating (fit medians on 2012-2015, confirm 2016-2019)
ad = AD.load(); spyc = ad.spy["close"]; dts = ad.dates.astype("datetime64[D]")
grow = []
for k in ("C1 (liq: no article)", "C1 (liq: no article) [C2 sigma>=1.8%]"):
    t = sets[k]
    daily = pl.DataFrame({"session": SESS}).with_columns(c("session").cast(pl.Date)).join(
        t.group_by("session").agg(c("gross").sum().alias("dg")), on="session", how="left").fill_null(0.0).sort("session")
    daily = daily.with_columns(c("dg").shift(1).rolling_sum(5).alias("book5"))
    di = np.searchsorted(dts, daily["session"].to_numpy().astype("datetime64[D]"))
    spy5 = spyc[di - 1] / spyc[di - 6] - 1
    daily = daily.with_columns(pl.Series("spy5", spy5))
    t = t.join(daily.select("session", "book5", "spy5"), on="session", how="left")
    t = t.with_columns(pl.int_range(pl.len()).over("session", order_by=["bucket", "security_id"]).alias("_r"))
    trig = t.group_by("session", "bucket").agg(pl.len().alias("nb")).sort("session", "bucket").with_columns(c("nb").cum_sum().over("session").alias("trig"))
    t = t.join(trig.select("session", "bucket", "trig"), on=["session", "bucket"], how="left")
    fit = t.filter(c("year") <= 2015)
    for g in ("book5", "spy5", "trig"):
        med = fit[g].median()
        for half, lab in ((c("year") <= 2015, "fit 2012-15"), (c("year") >= 2016, "confirm 2016-19")):
            s = t.filter(half)
            res = R.spread_test(s, c(g) > med)
            grow.append({"set": k, "gate": g, "median": round(med, 5), "half": lab, **res})
        for side_ in ("above",):
            kept = t.filter(c(g) > med)
            r = R.summarise(f"{k} gated {g} above 2012-15 median (table)", kept.select("session", "bucket", "security_id", "side", "liq_rank", "gross", "cost", "net", "capped"), SESS,
                            idea="M31 capital-state gating of the overextension fade (liq table, bar costs)", params={"set": k, "gate": g, "median": med})
print(pl.DataFrame(grow))
