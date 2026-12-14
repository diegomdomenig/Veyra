import numpy as np
import polars as pl
from veyra import config
from veyra.research import panel as P
O = config.DATA_DIR / "research" / "intraday" / "jev_news"
pl.Config(tbl_rows=60, tbl_cols=12, tbl_width_chars=200)
p = P.cached()
def bp(df, by):
    return (df.group_by(by).agg(pl.len().alias("n"), (pl.col("gross").mean() * 1e4).round(2).alias("gross"),
            (pl.col("gross").std() / pl.len().sqrt()).alias("se"), (pl.col("net").mean() * 1e4).round(2).alias("net"))
            .with_columns((pl.col("gross") / 1e4 / pl.col("se")).round(1).alias("t")).drop("se").sort(by))
ret = np.asarray(p.ret, dtype=float)
# trailing 63-session sigma of daily returns, known before session d (uses d-1 and earlier)
r2 = np.where(np.isfinite(ret), ret, 0.0) ** 2; n = np.isfinite(ret).astype(float)
c2 = np.cumsum(r2, 0); cn = np.cumsum(n, 0)
def lag_sum(c, w):
    out = np.full_like(c, np.nan); out[w + 1:] = c[w:-1] - c[:-w - 1]; return out
sig = np.sqrt(lag_sum(c2, 63) / np.maximum(lag_sum(cn, 63), 1)); sig[lag_sum(cn, 63) < 40] = np.nan
ids = np.asarray(p.ids, dtype=object); dates = np.asarray(p.dates, dtype="datetime64[D]"); ix = {s: i for i, s in enumerate(ids)}
for name in ["open_d5_h360", "open_d5_h60", "open_d1_h360"]:
    t = pl.read_parquet(O / f"trades_{name}.parquet")
    di = np.searchsorted(dates, t["session"].to_numpy().astype("datetime64[D]")); ci = np.array([ix.get(s, -1) for s in t["security_id"].to_list()])
    ok = (ci >= 0) & (di < len(dates)) & (di > 0)
    z = np.full(len(t), np.nan); z[ok] = np.asarray(p.r_on)[di[ok], ci[ok]] / sig[di[ok], ci[ok]]
    t = t.with_columns(pl.Series("gapz", z)).with_columns((pl.col("gapz").sign() * pl.col("side")).alias("agree"))
    b = t.filter((pl.col("direction_conf") >= 0.8) & (pl.col("category") != "earnings"))
    # one trade per name-day: majority side of conf>=.8 non-earnings articles; drop conflicting days
    d = (b.group_by("security_id", "session").agg(pl.col("side").sum().alias("ss"), pl.col("gross").first(), pl.col("net").first(),
          pl.col("agree").first(), pl.col("gapz").first(), pl.col("category").mode().first(), pl.col("side").first().alias("s0"))
         .filter((pl.col("ss") != 0) & (pl.col("ss").sign() == pl.col("s0"))))
    print(f"##### {name}: deduped name-days", d.height)
    print(bp(d.with_columns(pl.lit("all").alias("k")), "k"))
    G = d.filter((pl.col("agree") == 1) & (pl.col("gapz").abs() > 2))
    print("== agree & |gap|>2 (trailing sigma), by year"); print(bp(G.with_columns(pl.col("session").dt.year().alias("y")), "y"))
    print(bp(G.with_columns(pl.lit("all").alias("k")), "k")); print(bp(G, "s0")); print(bp(G, "category").sort("n", descending=True).head(6))
    print("== |gap|>2 disagree"); print(bp(d.filter((pl.col("agree") == -1) & (pl.col("gapz").abs() > 2)).with_columns(pl.lit("x").alias("k")), "k"))
    print("== agree, |gap| 3+"); print(bp(d.filter((pl.col("agree") == 1) & (pl.col("gapz").abs() > 3)).with_columns(pl.lit("x").alias("k")), "k"))
