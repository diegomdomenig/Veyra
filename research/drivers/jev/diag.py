"""Jev minute sweep diagnostics + overnight-articles-at-open variant (in-sample 2012-2019)."""
import numpy as np
import polars as pl

from veyra import config
from veyra.news import jev
from veyra.research import panel as P
from veyra.research.intraday import minute_events as ME

O = config.DATA_DIR / "research" / "intraday" / "jev_news"
pl.Config(tbl_rows=60, tbl_cols=12, tbl_width_chars=200)
p = P.cached()

def bp(df, by):
    return (df.group_by(by).agg(pl.len().alias("n"), (pl.col("gross").mean() * 1e4).round(2).alias("gross"),
            (pl.col("gross").std() / pl.len().sqrt()).alias("se"), (pl.col("net").mean() * 1e4).round(2).alias("net"))
            .with_columns((pl.col("gross") / 1e4 / pl.col("se")).round(1).alias("t")).drop("se").sort(by))

t = pl.read_parquet(O / "trades_d1_w3_h60.parquet").filter(pl.col("direction_conf") >= 0.8)
print("== d1_w3_h60 conf>=.8 by year"); print(bp(t.with_columns(pl.col("session").dt.year().alias("y")), "y"))
print("== by category"); print(bp(t, "category").sort("n", descending=True))
print("== by side"); print(bp(t, "side"))
print("== by entry time"); print(bp(t.with_columns((pl.col("entry_min") // 60).alias("hr")), "hr"))
# size: daily-panel dollar volume rank
print("== by cost tercile"); print(bp(t.with_columns(pl.col("cost_spread").qcut(3, labels=["lo", "mid", "hi"]).alias("c")), "c"))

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
specs = [ME.MSpec(delay=d, width=3, hold=h) for d in (1, 5, 30) for h in (30, 60, 360)]
specs = [s for s in specs if s.delay + s.hold < 389]
res = ME.run_many(a, specs, p=p, names=[f"open_d{s.delay:g}_h{s.hold}" for s in specs])
rows = []
cuts = {"all": pl.lit(True), "p>=.8": pl.col("p_max") >= 0.8, "conf>=.8": pl.col("direction_conf") >= 0.8,
        "conf>=.8 non-earnings": (pl.col("direction_conf") >= 0.8) & (pl.col("category") != "earnings"),
        "conf>=.8 earnings": (pl.col("direction_conf") >= 0.8) & (pl.col("category") == "earnings")}
for r in res:
    r.trades.write_parquet(O / f"trades_{r.name}.parquet")
    for c, m in cuts.items():
        s = ME.subset(r, m, c).summary
        rows.append({"spec": r.name, "cut": c, **{k: s[k] for k in ("n_trades", "trades_per_day", "gross_bps", "t_gross", "cost_bps", "net_bps", "sharpe_gross")}})
tab = pl.DataFrame(rows); tab.write_parquet(O / "open_sweep.parquet"); print(tab)
