import json, re, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.sec import r2_overnight as R
cx = X.Ctx()
of = pl.read_parquet(X.OUT / "offer_events.parquet").filter(pl.col("security") == "convertible")
tg = R.offering_targets().select("accn", "filed").unique("accn")
of = of.join(tg, on="accn")
txt = [R.cover_text(R.load_raw("offer", a, f.year), 8000) for a, f in zip(of["accn"], of["filed"])]
of = of.with_columns(pl.Series("text", txt), pl.lit("424B").alias("src")).select("security_id", "cik", "accn", "ts", "text", "src")
units = []
for f, src in (("typed_units_insession.parquet", "8k_in"), ("typed_units_overnight.parquet", "8k_on")):
    p = X.OUT / f
    if p.exists():
        units.append(pl.read_parquet(p).select(pl.col("id").alias("accn"), "security_id", pl.col("published").alias("ts"), "text").with_columns(pl.lit(src).alias("src")))
ty = X.jev_cached("typed").filter(pl.col("event") == "convertible").select(pl.col("id").alias("accn"), "security_id")
k8 = pl.concat(units).join(ty, on=["accn", "security_id"]).join(R.targets().select("accn", "cik").unique("accn").vstack(
    pl.read_parquet(X.config.DATA_DIR / "research" / "news_jev" / "eightk_targets.parquet").select("accn", "cik").unique("accn")).unique("accn"), on="accn", how="left")
ev = pl.concat([of, k8.select(of.columns)])
ev = cx.place(ev).filter(pl.col("member") & (pl.col("kind") != X.NONE))
ev = ev.sort("ts").with_columns(((pl.col("ts") - pl.col("ts").shift(1).over("cik")) > pl.duration(days=5)).fill_null(True).alias("first"))
ev = ev.filter(pl.col("first"))
amt = [X.convertible_amount(t) for t in ev["text"].to_list()]
bb = [bool(re.search(r"(?i)repurchas|buy\s?back", t)) for t in ev["text"].to_list()]
ev = ev.with_columns(pl.Series("amount", amt, pl.Float64), pl.Series("buyback", bb), X.market_cap_at(ev), pl.lit(-1, pl.Int8).alias("side"))
ev = ev.with_columns((pl.col("amount") / pl.col("mcap")).alias("size"))
ev.drop("text").write_parquet(X.OUT / "i14_events.parquet")
print(ev.group_by("kind", "src").agg(pl.len(), (pl.col("size") >= 0.03).sum(), pl.col("buyback").sum(), pl.col("size").is_null().sum().alias("nosize")))
big = ev.filter((pl.col("size") >= 0.03) & ~pl.col("buyback"))
rows = []
on = cx.one_per_company(big.filter(pl.col("kind") == X.OVERNIGHT))
for nm, e in (("size>=3% no buyback", on), ("all convertibles", cx.one_per_company(ev.filter(pl.col("kind") == X.OVERNIGHT)))):
    sig = cx.to_signal(e)
    r = X.eval_overnight(cx, sig, f"I14 {nm} short MOO->MOC", "I14 convertible hedging", {"variant": nm, "leg": "day0 short"})
    row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r); row["net3"] = X.recost(r, X.CM3).summary["net_bps"]; row["pre"] = X.pre_move(cx, e); rows.append(row); print(r, row["pre"])
    r2 = X.eval_overnight(cx, -sig, f"I14 {nm} reversal buy MOC d -> MOC d+5", "I14 convertible hedging", {"variant": nm, "leg": "reversal"}, k=5, start="close")
    row = X.report_row(r2); row["byyear"] = X.by_year(r2); row["liq"] = X.by_liq(r2); rows.append(row); print(r2)
ins = big.filter(pl.col("kind") == X.INSESSION)
print("in-session big convertibles:", ins.height)
if ins.height >= 10:
    r = X.run_to_close(ins.select("security_id", "ts", "side", "dv_rank"), "I14 size>=3% short +1min->close", "I14 convertible hedging", {"variant": "in session"})
    row = X.report_row(r); row["pre"] = r.pre; rows.append(row); print(r, r.pre)
json.dump(rows, open(X.OUT / "i14.json", "w"), default=str, indent=1)
