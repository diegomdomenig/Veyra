from pathlib import Path
import numpy as np, polars as pl
from veyra.research.intraday.alphas import liq
pl.Config.set_tbl_rows(200); pl.Config.set_tbl_cols(30); pl.Config.set_tbl_width_chars(250)
CACHE = Path(__file__).parent / "cache"
SESS = liq.sessions(CACHE)
ND = SESS.size
OUTS = ("g_h3", "g_h6", "g_h12", "g_h24", "g_close", "g_next_open")

def load_moves(paths=False):
    r = liq.load("moves", CACHE, paths=paths)
    ev = r[0] if paths else r
    side = pl.read_parquet(CACHE / "side.parquet")
    s = -pl.col("side").cast(pl.Float64)
    ev = ev.join(side, on=["session", "security_id"], how="left").with_columns(
        pl.col("z3").abs().alias("az3"), (pl.col("ab3").abs() / pl.col("sd_d")).alias("move_dsig"),
        (pl.col("ab3").abs() * 1e4).alias("move_bp"),
        (s * pl.col("r_on") / pl.col("sd_d")).alias("gap_s"), (pl.col("pre_z") * s).alias("pre_zs"),
        (pl.col("ret1_z") * s).alias("ret1_zs"), (pl.col("ret5_z") * s).alias("ret5_zs"),
        (pl.col("spy_z3") * s).alias("spy_z3s"), (pl.col("sec_z3") * s).alias("sec_z3s"),
        (pl.col("zsec") * s).alias("zsecs"), (pl.col("z1") * s).alias("z1s"), (pl.col("z6") * s).alias("z6s"),
        (pl.col("ofi_first30") * s).alias("ofi30_s"), (pl.col("prev_retail_oib") * s).alias("roib_s"),
        (pl.col("prev_ofi") * s).alias("pofi_s"),
    ).with_columns((pl.col("gap_s") + pl.col("pre_zs") + pl.col("move_dsig")).alias("tot_s"))
    return (ev, r[1], r[2]) if paths else ev

NONEWS = (pl.col("news_before_any") == 0) & ~pl.col("earn_now")

def stats(df, outs=OUTS, sign=1):
    """n/day, gross bp per exit, day-clustered t and years positive for h6 and close."""
    out = {"n": df.height, "per_day": round(df.height / ND, 2)}
    for g in outs:
        x = df.filter(pl.col(g).is_finite())
        out[g] = round(x[g].mean() * 1e4 * sign, 2) if x.height else None
    for g in ("g_h6", "g_close"):
        d = df.filter(pl.col(g).is_finite()).group_by("session").agg((pl.col(g).mean() * sign).alias("m"))
        m = d["m"].to_numpy()
        out["t" + g[1:]] = round(m.mean() / m.std(ddof=1) * np.sqrt(m.size), 1) if m.size > 5 else None
        y = df.filter(pl.col(g).is_finite()).group_by(pl.col("session").dt.year()).agg(pl.col(g).mean() * sign)
        out["yrs+" + g[1:]] = int((y[g] > 0).sum())
    out["cost6"] = round(df["c_h6"].mean() * 1e4, 2) if df.height else None
    out["costC"] = round(df["c_close"].mean() * 1e4, 2) if df.height else None
    return out

def show(rows):
    print(pl.DataFrame(rows))
