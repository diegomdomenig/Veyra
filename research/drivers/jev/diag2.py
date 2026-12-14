import numpy as np
import polars as pl
from veyra import config
from veyra.research import panel as P
from veyra.research.intraday import minute_events as ME

O = config.DATA_DIR / "research" / "intraday" / "jev_news"
pl.Config(tbl_rows=60, tbl_cols=12, tbl_width_chars=200)
p = P.cached()
def bp(df, by):
    return (df.group_by(by).agg(pl.len().alias("n"), (pl.col("gross").mean() * 1e4).round(2).alias("gross"),
            (pl.col("gross").std() / pl.len().sqrt()).alias("se"), (pl.col("net").mean() * 1e4).round(2).alias("net"))
            .with_columns((pl.col("gross") / 1e4 / pl.col("se")).round(1).alias("t")).drop("se").sort(by))
t = pl.read_parquet(O / "trades_open_d5_h360.parquet")
# overnight gap from the daily panel (r_on at the session), and daily sigma
ids = np.asarray(p.ids, dtype=object); dates = np.asarray(p.dates, dtype="datetime64[D]")
ix = {s: i for i, s in enumerate(ids)}
di = np.searchsorted(dates, t["session"].to_numpy().astype("datetime64[D]"))
ci = np.array([ix.get(s, -1) for s in t["security_id"].to_list()])
ok = (ci >= 0) & (di < len(dates))
ron = np.full(len(t), np.nan); ron[ok] = np.asarray(p.r_on)[di[ok], ci[ok]]
sd = np.nanstd(np.asarray(p.ret)[-0:], axis=0)  # crude per-name sigma
z = np.full(len(t), np.nan); z[ok] = ron[ok] / sd[ci[ok]]
t = t.with_columns(pl.Series("gapz", z)).with_columns(
    (pl.col("gapz").sign() * pl.col("side")).alias("agree"),
    pl.col("gapz").abs().cut([0.5, 1, 2], labels=["<.5", ".5-1", "1-2", ">2"]).alias("absgap"))
b = t.filter((pl.col("direction_conf") >= 0.8) & (pl.col("category") != "earnings"))
print("== open_d5_h360 conf>=.8 non-earn by year"); print(bp(b.with_columns(pl.col("session").dt.year().alias("y")), "y"))
print("== by category"); print(bp(b, "category").sort("n", descending=True))
print("== by side"); print(bp(b, "side"))
print("== agree with gap x size"); print(bp(b.drop_nulls("agree"), ["agree", "absgap"]))
print("== multiple articles per name-day: dedupe to first"); bd = b.sort("published").unique(["security_id", "session"], keep="first"); print(bp(bd.with_columns(pl.lit(1).alias("k")), "k"))
