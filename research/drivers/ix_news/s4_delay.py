import polars as pl, sys
sys.path.insert(0, '.')
from sets import *
from veyra.research.intraday.alphas import news as N
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250)
O = opens_full()
S = {}
for dec in (2, 5):
    for k, v in cand_sets(O, dec).items():
        if k != "c1b_earn_big":
            S[f"{k}_d{dec}"] = v
res = N.backtest(S, exits=(12, "close", "next_close"), idea="J3/J8 candidates, delayed entry robustness",
                 params={"note": "same selection (info to 09:40), later entry"})
print(pl.DataFrame([N.summary_row(r) for r in res.values()]).drop("trials"))
for k, r in res.items():
    print(k, [round(x, 1) for x in r.by_year["gross_bps"].to_list()])
