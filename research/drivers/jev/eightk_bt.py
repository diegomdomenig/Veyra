"""Backtest Jev-scored intraday 8-Ks (EDGAR acceptance time), in-sample 2012-2019."""
import polars as pl
from veyra import config
from veyra.news import jev
from veyra.research import panel as P
from veyra.research.intraday import costs as C, minute_events as ME
from veyra.sec import eightk as E8

O = config.DATA_DIR / "research" / "intraday" / "jev_8k"; O.mkdir(parents=True, exist_ok=True)
pl.Config(tbl_rows=80, tbl_cols=14, tbl_width_chars=220, fmt_str_lengths=40)
p = P.cached()
s = jev.cached(False, source="8k")
tg = E8.targets().select(pl.col("accn").alias("id"), "security_id", "items", "report")
f = lambda c: pl.col(c).fill_null(0.0)  # noqa: E731
ev = (s.join(tg, on=["id", "security_id"]).filter(pl.col("published").dt.year().is_between(2012, 2019))
      .with_columns(pl.max_horizontal(f("direction_p_up"), f("direction_p_down")).alias("p_max"),
                    (f("direction_p_up") - f("direction_p_down")).alias("s_dir"), pl.col("published").alias("ts"),
                    (pl.col("published").dt.convert_time_zone("America/New_York").dt.date() == pl.col("report")).alias("same_day"))
      .with_columns(pl.when((pl.col("p_max") >= 0.5) & (pl.col("s_dir") != 0)).then(pl.col("s_dir").sign()).otherwise(0).cast(pl.Int8).alias("side"))
      .sort("published").unique(["security_id", pl.col("published").dt.date()], keep="first"))
print("scored 8-Ks 2012-19 (one per name-day):", ev.height, "| with a direction:", ev.filter(pl.col("side") != 0).height,
      "| same-day event:", ev.filter(pl.col("same_day")).height)
print(ev.group_by("category").agg(pl.len(), pl.col("same_day").mean().round(2)).sort("len", descending=True))
q = C.CostModel(spread_model="quote")
specs = [ME.MSpec(delay=d, width=3, hold=h, cost=q) for d in (1, 2, 5) for h in (30, 60, 120)]
res = ME.run_many(ev, specs, p=p)
two = pl.col("items").str.contains("2.02")
cuts = {"all": pl.lit(True), "conf>=.8": pl.col("direction_conf") >= 0.8, "p>=.7": pl.col("p_max") >= 0.7,
        "same-day": pl.col("same_day"), "same-day conf>=.8": pl.col("same_day") & (pl.col("direction_conf") >= 0.8),
        "same-day p>=.7": pl.col("same_day") & (pl.col("p_max") >= 0.7),
        "same-day material>=2": pl.col("same_day") & (pl.col("materiality") >= 2),
        "same-day earnings (2.02)": pl.col("same_day") & two, "same-day not 2.02": pl.col("same_day") & ~two,
        "same-day not 2.02 conf>=.8": pl.col("same_day") & ~two & (pl.col("direction_conf") >= 0.8)}
rows = []
for r in res:
    r.trades.write_parquet(O / f"trades_{r.name}.parquet")
    for c, m in cuts.items():
        sm = ME.subset(r, m, c).summary
        rows.append({"spec": r.name, "cut": c, **{k: sm[k] for k in ("n_trades", "trades_per_day", "gross_bps", "t_gross", "cost_bps", "net_bps", "sharpe_gross")}})
tab = pl.DataFrame(rows); tab.write_parquet(O / "sweep.parquet")
print(tab.filter(pl.col("spec") == "d1_w3_h60").with_columns(pl.col(pl.Float64).round(2)))
print(tab.filter(pl.col("cut") == "same-day conf>=.8").with_columns(pl.col(pl.Float64).round(2)))
t = res[[r.name for r in res].index("d1_w3_h60")].trades
b = t.filter(pl.col("same_day") & (pl.col("direction_conf") >= 0.8))
def bp(df, by):
    return (df.group_by(by).agg(pl.len().alias("n"), (pl.col("gross").mean() * 1e4).round(1).alias("gross"),
            (pl.col("gross").mean() / (pl.col("gross").std() / pl.len().sqrt())).round(1).alias("t"), (pl.col("net").mean() * 1e4).round(1).alias("net")).sort(by))
print("== same-day conf>=.8, d1 h60, by year"); print(bp(b.with_columns(pl.col("session").dt.year().alias("y")), "y"))
print("== by category"); print(bp(b, "category").sort("n", descending=True))
print("== by side"); print(bp(b, "side"))
# timing around acceptance
evs = ev.filter(pl.col("side") != 0)
wins = {"-60 to -5 min": (-61, 56), "-5 to 0": (-6, 5), "0 to +2": (-1, 3), "+2 to +10": (2, 8), "+10 to +30": (10, 20), "+30 to +90": (30, 60)}
tim = ME.run_many(evs, [ME.MSpec(delay=d, width=1, hold=h) for d, h in wins.values()], p=p, names=list(wins))
trow = []
for r in tim:
    for c, m in {"all": pl.lit(True), "same-day conf>=.8": pl.col("same_day") & (pl.col("direction_conf") >= 0.8), "late filing (not same-day)": ~pl.col("same_day")}.items():
        x = r.trades.filter(m); g = x["gross"]
        trow.append({"window": r.name, "set": c, "n": x.height, "bp": round(g.mean() * 1e4, 1), "t": round(g.mean() / (g.std() / x.height ** 0.5), 1)})
print(pl.DataFrame(trow).pivot("set", index="window", values="bp")); print(pl.DataFrame(trow).pivot("set", index="window", values="t"))
