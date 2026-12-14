"""Where does the move happen around a Jev-scored intraday article? Side-signed, SPY-hedged returns
over windows relative to publication (in-sample 2012-2019), conf>=0.8, one per name-day."""
import polars as pl
from veyra import config
from veyra.research import panel as P
from veyra.research.intraday import minute_events as ME
O = config.DATA_DIR / "research" / "intraday" / "jev_news"
ev = pl.read_parquet(O / "trades_d1_w3_h60.parquet").select("id", "security_id", "published", "category", "direction_conf", "side", "ts")
ev = ev.filter(pl.col("direction_conf") >= 0.8).sort("published").unique(["security_id", pl.col("published").dt.date()], keep="first")
# (delay, hold) with width 1: entry VWAP of minute ceil(m+delay), exit minute +hold
wins = {"-60 to -30 min": (-61, 30), "-30 to -5 min": (-31, 25), "-5 to 0 min": (-6, 5),
        "0 to +1 min (before we can trade)": (-1, 2), "+1 to +5": (1, 4), "+5 to +30": (5, 25), "+30 to +60": (30, 30), "+60 to +120": (60, 60)}
specs = [ME.MSpec(delay=d, width=1, hold=h) for d, h in wins.values()]
res = ME.run_many(ev, specs, p=P.cached(), names=list(wins))
rows = []
for r in res:
    for lab, m in {"all": pl.lit(True), "not earnings/price comm.": ~pl.col("category").is_in(["earnings", "price_commentary"]),
                   "earnings": pl.col("category") == "earnings", "price_commentary": pl.col("category") == "price_commentary"}.items():
        t = r.trades.filter(m); g = t["gross"]
        rows.append({"window": r.name, "subset": lab, "n": t.height, "bp": g.mean() * 1e4, "t": g.mean() / (g.std() / t.height ** 0.5)})
with pl.Config(tbl_rows=60, tbl_width_chars=160):
    print(pl.DataFrame(rows).with_columns(pl.col("bp", "t").round(2)).pivot("subset", index="window", values="bp"))
    print(pl.DataFrame(rows).with_columns(pl.col("t").round(1)).pivot("subset", index="window", values="t"))
