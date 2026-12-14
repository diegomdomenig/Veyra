import polars as pl, sys
sys.path.insert(0, '.')
from sets import *
from veyra.research.intraday.alphas import news as N
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250)
O = opens_full()
S = cand_sets(O)
for k, v in S.items(): print(k, v.height, v.height/2012)
res = N.backtest(S, exits=(6, 12, "close", "next_close", "close+5"), idea="J3/J8 conditioned open candidates",
                 params={"dec": "09:40", "trials_note": "thresholds from bins zg 2/4/8/16, vs 3/6/12"})
rows = [N.summary_row(r) for r in res.values()]
print(pl.DataFrame(rows).drop("trials"))
for k, r in res.items():
    print(k, [round(x, 1) for x in r.by_year["gross_bps"].to_list()])
