import polars as pl, numpy as np, sys
sys.path.insert(0, '.')
from common import *
from veyra.research.intraday.alphas import news as N
O = N.load("opens").select("security_id", "session", "liq_rank")
earn = pl.read_parquet(N.CACHE / "earnings.parquet").select("security_id", "session", "timing")
for nm, ex in [("c6_earn_open_book", "close"), ("c6_earn_open_book", "next_close"), ("c1_earn_big_vol", "close"), ("c2c_earn_small_fade_rev10", "close"),
               ("c2_earn_mid_fade_d5", "close"), ("c5_novel_gap", "close"), ("c3_guide_gap", "next_close")]:
    t = trades(nm, ex).join(O, on=["security_id", "session"], how="left").join(earn, on=["security_id", "session"], how="left")
    g = t["gross"].to_numpy()
    lo, hi = np.quantile(g, [0.01, 0.99])
    w = np.clip(g, lo, hi).mean() * 1e4
    # share of P&L from the best 1% of trades
    s = np.sort(g)[::-1]; top1 = s[: max(1, len(s)//100)].sum() / s.sum()
    print(f"== {nm} {ex}: n {t.height} mean {g.mean()*1e4:.1f} wins1% {w:.1f} median {np.median(g)*1e4:.1f} top1%trades share {top1:.2f}")
    compact(t, N.liq_group(pl.col("liq_rank")), label="liq")
    compact(t, pl.col("timing").fill_null("none"), label="timing")
    compact(t, pl.col("side").cast(pl.String), label="side")
