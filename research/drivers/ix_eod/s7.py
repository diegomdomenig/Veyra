from ana import *
sc = pl.read_parquet(f"{OUT}/score_close.parquet")
base = load("next_open")
t = base.trades.join(sc, on=["session","bucket","col"], how="left").with_columns((pl.col("score").rank()/pl.len()).over("session").alias("srk"))
base.trades = t
for q in (0.8, 0.9, 0.95):
    r = res(base, t["srk"] >= q, f"nextopen_score_top{1-q:.2f}", "eod_score_loyo", {"q": q, "exit": "next_open"})
    print(row(r)); print("   ", years(r))
for sd in (1,-1):
    r = res(base, (t["side"]==sd), f"nextopen_side{sd}", "eod_scan_clean"); print(row(r)); print("   ", years(r))
