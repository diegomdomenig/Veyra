"""Re-cost the Jev candidates (J-A, J-B, J-C) with quote-calibrated spreads."""
import numpy as np
import polars as pl
from veyra import config
from veyra.news import jev
from veyra.research import panel as P
from veyra.research.intraday import costs as C, minute_events as ME

O = config.DATA_DIR / "research" / "intraday" / "jev_news"
p = P.cached()
def bp(df, label):
    n = df.height; g = df["gross"]; return {"cand": label, "n": n, "gross": g.mean() * 1e4, "t": g.mean() / (g.std() / n ** 0.5),
                                            "cost": df["cost"].mean() * 1e4, "net": df["net"].mean() * 1e4}
# ---- overnight articles traded after the open ----
a = jev.cached(False).filter(pl.col("published").dt.year().is_between(2012, 2019))
f = lambda c: pl.col(c).fill_null(0.0)  # noqa: E731
a = a.with_columns(pl.max_horizontal(f("direction_p_up"), f("direction_p_down")).alias("p_max"),
                   (f("direction_p_up") - f("direction_p_down")).alias("s_dir"))
a = a.with_columns(pl.when((pl.col("p_max") >= 0.5) & (pl.col("s_dir") > 0)).then(1)
                   .when((pl.col("p_max") >= 0.5) & (pl.col("s_dir") < 0)).then(-1).otherwise(0).alias("side")).filter(pl.col("side") != 0)
ny = pl.col("published").dt.convert_time_zone("America/New_York")
a = a.with_columns(ny.alias("_ny"))
sess = pl.DataFrame({"s": np.asarray(p.dates, dtype="datetime64[D]")}).with_columns(pl.col("s").cast(pl.Date))
# decision session = first session whose 09:30 is after publication; keep only articles published after the prior session's 16:00
a = a.with_columns(pl.col("_ny").dt.date().alias("d"), (pl.col("_ny").dt.hour().cast(pl.Int32) * 60 + pl.col("_ny").dt.minute().cast(pl.Int32)).alias("hm"))
a = a.with_columns(pl.when(pl.col("hm") < 570).then(pl.col("d")).otherwise(pl.col("d") + pl.duration(days=1)).alias("d0"))
a = a.filter((pl.col("hm") < 570) | (pl.col("hm") >= 960)).sort("d0")
a = a.join_asof(sess.sort("s"), left_on="d0", right_on="s", strategy="forward").drop_nulls("s")
a = a.with_columns(pl.col("s").cast(pl.Datetime("us")).dt.replace_time_zone("America/New_York").dt.offset_by("9h30m").dt.convert_time_zone("UTC").alias("ts"))
a = a.with_columns(pl.col("ts").dt.convert_time_zone(a["published"].dtype.time_zone or "UTC")).drop("_ny", "d", "hm", "d0", "s")
print("overnight events", a.height)
ret = np.asarray(p.ret, dtype=float)
# trailing 63-session sigma of daily returns, known before session d (uses d-1 and earlier)
r2 = np.where(np.isfinite(ret), ret, 0.0) ** 2; n = np.isfinite(ret).astype(float)
c2 = np.cumsum(r2, 0); cn = np.cumsum(n, 0)
def lag_sum(c, w):
    out = np.full_like(c, np.nan); out[w + 1:] = c[w:-1] - c[:-w - 1]; return out
sig = np.sqrt(lag_sum(c2, 63) / np.maximum(lag_sum(cn, 63), 1)); sig[lag_sum(cn, 63) < 40] = np.nan
ids = np.asarray(p.ids, dtype=object); dates = np.asarray(p.dates, dtype="datetime64[D]"); ix = {s: i for i, s in enumerate(ids)}

q = C.CostModel(spread_model="quote")
res_open = ME.run_many(a, [ME.MSpec(delay=5, width=3, hold=360, cost=q)], p=p, names=["open_d5_h360_q"])[0].trades
intr = pl.read_parquet(O / "trades_d1_w3_h60.parquet").select("id", "security_id", "published", "category", "direction_conf", "p_max", "s_dir", "side", "ts")
res_in = ME.run_many(intr, [ME.MSpec(delay=1, width=3, hold=60, cost=q)], p=p, names=["d1_w3_h60_q"])[0].trades
rows = []
for model, t_open, t_in in [("bar", pl.read_parquet(O / "trades_open_d5_h360.parquet"), pl.read_parquet(O / "trades_d1_w3_h60.parquet")),
                            ("quote", res_open, res_in)]:
    t = t_open
    di = np.searchsorted(dates, t["session"].to_numpy().astype("datetime64[D]")); ci = np.array([ix.get(s, -1) for s in t["security_id"].to_list()])
    ok = (ci >= 0) & (di < len(dates)) & (di > 0)
    z = np.full(len(t), np.nan); z[ok] = np.asarray(p.r_on)[di[ok], ci[ok]] / sig[di[ok], ci[ok]]
    t = t.with_columns(pl.Series("gapz", z)).with_columns((pl.col("gapz").sign() * pl.col("side")).alias("agree"))
    b = t.filter((pl.col("direction_conf") >= 0.8) & (pl.col("category") != "earnings"))
    d = (b.group_by("security_id", "session").agg(pl.col("side").sum().alias("ss"), pl.col("gross").first(), pl.col("net").first(), pl.col("cost").first(),
          pl.col("agree").first(), pl.col("gapz").first(), pl.col("side").first().alias("s0"))
         .filter((pl.col("ss") != 0) & (pl.col("ss").sign() == pl.col("s0"))))
    rows.append({"model": model, **bp(d, "J-A")})
    rows.append({"model": model, **bp(d.filter((pl.col("agree") == 1) & (pl.col("gapz").abs() > 2)), "J-B")})
    rows.append({"model": model, **bp(d.filter((pl.col("agree") == 1) & (pl.col("gapz").abs() > 3)), "J-B'")})
    ci_ = t_in.filter((pl.col("direction_conf") >= 0.8) & ~pl.col("category").is_in(["earnings", "price_commentary", "clinical", "macro"]))
    rows.append({"model": model, **bp(ci_.sort("published").unique(["security_id", "session"], keep="first"), "J-C")})
with pl.Config(tbl_rows=20, tbl_width_chars=160):
    print(pl.DataFrame(rows).with_columns(pl.col(pl.Float64).round(2)))
