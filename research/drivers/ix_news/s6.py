import polars as pl, sys
sys.path.insert(0, '.')
from sets import *
from veyra.research.intraday.alphas import news as N
from veyra.research.intraday import costs as C
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250)
O = opens_full()
S1 = cand_sets(O, 1)
E = pl.read_parquet(N.CACHE / "earn_events.parquet").select("security_id", "session", "eps_surprise_raw", "revenue_surprise_percent")
c2 = S1["c2_earn_mid_fade"].join(E, on=["security_id", "session"], how="left")
sg = pl.col("g").sign()
S = {
    "c2a_earn_mid_fade_against": c2.filter((pl.col("eps_surprise_raw").sign()*sg < 0) & (pl.col("revenue_surprise_percent").sign()*sg < 0)),
    "c2b_earn_mid_fade_rev10": c2.filter((pl.col("g") - pl.col("g_on")).sign()*sg < 0),
    "c4_intraday_guidance_jump": intraday_guidance(),
}
for k, v in S.items(): print(k, v.height, v.height / 2012)
res = N.backtest(S, exits=(6, 12, "close", "next_close"), idea="J3/J2 refined candidates")
print(pl.DataFrame([N.summary_row(r) for r in res.values()]).drop("trials"))
for k, r in res.items():
    print(k, [round(x, 1) for x in r.by_year["gross_bps"].to_list()])
S5 = cand_sets(O, 5)
St = {"c1_earn_big_vol_x2": S1["c1_earn_big_vol"], "c2_earn_mid_fade_x2": S1["c2_earn_mid_fade"], "c2_earn_mid_fade_d5_x2": S5["c2_earn_mid_fade"],
      "c5_novel_gap_x2": S1["c5_novel_gap"]}
res2 = N.backtest(St, exits=("close", "next_close"), idea="candidates, event-day spread stress", params={"spread_mult": 2},
                  cost=C.CostModel(spread_mult=2.0))
print(pl.DataFrame([N.summary_row(r) for r in res2.values()]).drop("trials"))
