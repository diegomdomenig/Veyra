from ana import *
res_fm, rows = [], []
for y in range(2012, 2020):
    p = pl.read_parquet(f"{OUT}/slot_panel_{y}.parquet")
    # Fama-MacBeth slope per (session, slot)
    fm = (p.group_by("session", "slot").agg(
            ((pl.col("r") - pl.col("r").mean()) * (pl.col("mu40") - pl.col("mu40").mean())).sum().truediv(
             ((pl.col("mu40") - pl.col("mu40").mean())**2).sum()).alias("b"),
            pl.corr("r", "mu40", method="spearman").alias("ic")))
    res_fm.append(fm)
    w = p.pivot(on="slot", index=["session", "col", "liq"], values=["r", "mu40"])
    r = np.column_stack([w[f"r_{h}"].to_numpy() if f"r_{h}" in w.columns else np.full(w.height, np.nan) for h in range(13)]).astype(float)
    m = np.column_stack([w[f"mu40_{h}"].to_numpy() if f"mu40_{h}" in w.columns else np.full(w.height, np.nan) for h in range(13)]).astype(float)
    ok = np.isfinite(r).all(1) & np.isfinite(m).all(1)
    r, m, liq = r[ok], m[ok], w["liq"].to_numpy()[ok]
    C = np.cumsum(r, 1); Pm = np.cumsum(m, 1)          # boundaries: end of slots 0..12 (10:00 .. close)
    # restrict execution window to 10:00..close (13 boundaries)
    hb, hs_ = Pm.argmin(1), Pm.argmax(1)
    twap = C.mean(1)
    sav_buy = twap - C[np.arange(len(C)), hb]
    sav_sell = C[np.arange(len(C)), hs_] - twap
    # 15:30 vs close for the daily book (MOC): buy at 15:30 instead of close if mu_12 > 0
    r12, m12 = r[:, 12], m[:, 12]
    s15_buy = np.where(m12 > 0, r12, 0.0); s15_sell = np.where(m12 < 0, -r12, 0.0)
    rows.append(pl.DataFrame({"year": y, "liq": liq, "sav_path": (sav_buy + sav_sell) / 2, "sav_1530": (s15_buy + s15_sell) / 2,
                              "act_1530": (np.abs(np.sign(m12)) * 0.5), "abs_r12": np.abs(r12)}))
    print(y, flush=True)
fm = pl.concat(res_fm)
print(fm.group_by("slot").agg(pl.col("b").mean().alias("slope"), (pl.col("b").mean() / pl.col("b").std() * pl.len().sqrt()).alias("t"),
                              pl.col("ic").mean().alias("ic"), (pl.col("ic").mean() / pl.col("ic").std() * pl.len().sqrt()).alias("t_ic")).sort("slot"))
o = pl.concat(rows)
print(o.group_by("year").agg((pl.col("sav_path").mean()*1e4).alias("path_bp"), (pl.col("sav_1530").mean()*1e4).alias("s1530_bp")).sort("year"))
print(o.group_by("liq").agg((pl.col("sav_path").mean()*1e4).alias("path_bp"), (pl.col("sav_1530").mean()*1e4).alias("s1530_bp"), (pl.col("abs_r12").mean()*1e4).alias("abs_r12")).sort("liq"))
print("all", o.select((pl.col("sav_path").mean()*1e4), (pl.col("sav_1530").mean()*1e4)))
