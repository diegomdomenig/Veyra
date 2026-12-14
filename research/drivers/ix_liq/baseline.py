from pathlib import Path
import polars as pl
from veyra.research.intraday.alphas import liq
pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250)
CACHE = Path(__file__).parent / "cache"
ev = liq.load("moves", CACHE); sess = liq.sessions(CACHE)
cal = ev.filter(pl.col("cal"))
defs = {
  "cal_fullday_nonews_le2 (LOOK-AHEAD replica)": (pl.col("news_over_2") == 0) & (pl.col("news_before_2") + pl.col("news_later_2") == 0),
  "cal_pit_nonews_any": (pl.col("news_before_any") == 0) & ~pl.col("earn_now"),
  "cal_pit_nonews_any_but_later_news": (pl.col("news_before_any") == 0) & ~pl.col("earn_now") & (pl.col("news_later_any") > 0),
  "cal_pit_news_before": (pl.col("news_before_any") > 0),
}
for lab, f in defs.items():
    sub = cal.filter(f)
    for g in ("g_h6", "g_close"):
        r = liq.evaluate(sub, sess, f"base_{lab}_{g}", g, g.replace("g_", "c_"), idea="baseline / look-ahead check of calibration no-news fade")
        s = r.summary
        print(f"{lab:50s} {g:8s} n/day {s['trades_per_day']:6.1f} gross {s['gross_bps']:6.2f} t {s['t_gross']:5.1f} cost {s['cost_bps']:5.2f} net {s['net_bps']:6.2f}", r.by_year["gross_bps"].round(1).to_list())
