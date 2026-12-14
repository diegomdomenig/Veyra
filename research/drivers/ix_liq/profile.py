"""Decile profiles of the base no-news move set (diagnostic; logged as one trial per feature)."""
import sys
from pathlib import Path
import numpy as np, polars as pl
from veyra.research.intraday.alphas import liq
from veyra.research.intraday import events as E
pl.Config.set_tbl_rows(200); pl.Config.set_tbl_cols(30); pl.Config.set_tbl_width_chars(250)
CACHE = Path(__file__).parent / "cache"
ev = liq.load("moves", CACHE)
sess = liq.sessions(CACHE)
s = -pl.col("side").cast(pl.Float64)  # direction of the move
ev = ev.with_columns(
    pl.col("z3").abs().alias("az3"), pl.col("z6").abs().alias("az6"), pl.col("zsec").abs().alias("azsec"),
    (pl.col("z1") * s).alias("z1s"), (pl.col("z6") * s).alias("z6s"), (pl.col("zsec") * s).alias("zsecs"),
    (pl.col("sec_z3") * s).alias("sec_z3s"), (pl.col("spy_z3") * s).alias("spy_z3s"),
    (pl.col("gap_z") * s).alias("gap_zs"), (pl.col("pre_z") * s).alias("pre_zs"),
    (pl.col("ret1_z") * s).alias("ret1_zs"), (pl.col("ret5_z") * s).alias("ret5_zs"),
    (pl.col("prev_retail_oib") * s).alias("roib_s"), (pl.col("prev_ofi") * s).alias("pofi_s"),
    (pl.col("ofi_first30") * s).alias("ofi30_s"), (pl.col("breadth_signed") * s).alias("breadth_s"),
    (pl.col("ab3").abs() / pl.col("sd_d")).alias("move_dsig"),
    (pl.col("ab3").abs() * 1e4).alias("move_bp"),
)
base = ev.filter(pl.col("rec") & (pl.col("prior_max") < 2.5) & (pl.col("news_before_any") == 0) & ~pl.col("earn_now"))
print("base n", base.height, "per day", base.height / sess.size)
for g in ("g_h1", "g_h3", "g_h6", "g_h12", "g_h24", "g_close", "g_next_open"):
    x = base[g].drop_nulls()
    print(g, round(x.mean() * 1e4, 2), "cost", round(base[g.replace("g_", "c_")].mean() * 1e4, 2))
feats = sys.argv[1:] or ["az3", "az6", "z1s", "z6s", "azsec", "zsecs", "sec_z3s", "spy_z3s", "move_dsig", "move_bp", "vs3", "vs1", "ts3", "vs_pre",
         "spy_rv12", "spy_rvday", "vix", "breadth", "breadth_s", "bucket", "liq_rank", "price", "sd_d",
         "gap_zs", "pre_zs", "ret1_zs", "ret5_zs", "pre_vol", "roib_s", "pofi_s", "ofi30_s", "prev_retail_share", "news_prev3_any", "news_later_any"]
rows = []
for f in feats:
    b = base.filter(pl.col(f).is_finite() if base[f].dtype.is_float() else pl.lit(True))
    q = b.select(pl.col(f).rank("ordinal") / pl.len()).to_series()
    b = b.with_columns(((q * 10).floor().clip(0, 9)).cast(pl.Int8).alias("dec"))
    t = b.group_by("dec").agg(pl.col(f).median().alias("med"), pl.len().alias("n"),
                              *[(pl.col(g).mean() * 1e4).round(2).alias(g) for g in ("g_h3", "g_h6", "g_h12", "g_close")]).sort("dec")
    print(f"\n== {f}"); print(t.select("dec", pl.col("med").round(3), "n", "g_h3", "g_h6", "g_h12", "g_close"))
    if "news_later" not in f:
        r = liq.evaluate(b, sess, f"profile_{f}", "g_h6", "c_h6", idea="decile profile (10 cells x 4 exits) of no-news first z>=2.5 move", params={"feature": f}, log_it=True)
