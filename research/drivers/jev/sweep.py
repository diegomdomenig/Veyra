"""Jev news, minute-level sweep (in-sample 2012-2019). Writes trade logs and a results table."""

import json
import time

import polars as pl

from veyra import config
from veyra.news import jev
from veyra.research import panel as P
from veyra.research.intraday import minute_events as ME

OUT = config.DATA_DIR / "research" / "intraday" / "jev_news"
OUT.mkdir(parents=True, exist_ok=True)

a = jev.cached(False).filter(pl.col("published").dt.year().is_between(2012, 2019))
f = lambda c: pl.col(c).fill_null(0.0)  # noqa: E731
ev = a.with_columns(
    pl.max_horizontal(f("direction_p_up"), f("direction_p_down")).alias("p_max"),
    (f("direction_p_up") - f("direction_p_down")).alias("s_dir"),
    (f("sentiment_p_positive") - f("sentiment_p_negative")).alias("s_sent"),
    pl.col("published").alias("ts"),
).with_columns(
    pl.when((pl.col("p_max") >= 0.5) & (pl.col("s_dir") > 0)).then(1)
    .when((pl.col("p_max") >= 0.5) & (pl.col("s_dir") < 0)).then(-1).otherwise(0).alias("side")
)  # fmt: skip
print("units", a.height, "events with p>=0.5", ev.filter(pl.col("side") != 0).height, flush=True)

specs = [ME.MSpec(delay=d, width=3, hold=h) for d in (1, 2, 5, 10) for h in (15, 30, 60)]
specs += [ME.MSpec(delay=1, width=5, hold=30), ME.MSpec(delay=5, width=5, hold=30)]
t0 = time.time()
res = ME.run_many(ev, specs, p=P.cached())
print(f"priced in {time.time() - t0:.0f}s", flush=True)

rows = []
nonpc = pl.col("category") != "price_commentary"
fund = pl.col("category").is_in(["earnings", "guidance", "capital", "legal", "clinical",
                                 "management"])  # fmt: skip
cuts = {
    "all p>=.5": pl.lit(True),
    **{f"p>={t}": pl.col("p_max") >= t for t in (0.6, 0.7, 0.8, 0.9)},
    **{f"conf>={t}": pl.col("direction_conf") >= t for t in (0.6, 0.8)},
    "p>=.6 non-commentary": (pl.col("p_max") >= 0.6) & nonpc,
    "p>=.6 material>=1.5": (pl.col("p_max") >= 0.6) & (pl.col("materiality") >= 1.5),
    "p>=.6 material>=2": (pl.col("p_max") >= 0.6) & (pl.col("materiality") >= 2),
    "p>=.6 novel": (pl.col("p_max") >= 0.6) & (pl.col("novelty") == "new"),
    "p>=.6 fundamental cats": (pl.col("p_max") >= 0.6) & fund,
    "p>=.7 fundamental cats": (pl.col("p_max") >= 0.7) & fund,
    "p>=.6 fund, material>=1.5": (pl.col("p_max") >= 0.6) & fund & (pl.col("materiality") >= 1.5),
    "|surprise-2|>=1": (pl.col("surprise") - 2).abs() >= 1,
    "p>=.6 non-analyst non-commentary": (pl.col("p_max") >= 0.6) & nonpc
    & (pl.col("category") != "analyst"),
}
for r in res:
    r.trades.write_parquet(OUT / f"trades_{r.name}.parquet")
    for cname, m in cuts.items():
        s = ME.subset(r, m, f"{r.name} | {cname}").summary
        rows.append({"spec": r.name, "cut": cname, **{k: s[k] for k in (
            "n_trades", "trades_per_day", "gross_bps", "t_gross", "cost_bps", "net_bps",
            "hit_rate", "sharpe_gross", "sharpe_net", "top5pct_days_share", "capped_share")}})
    # per category at p>=.6
    cat = (r.trades.filter(pl.col("p_max") >= 0.6).group_by("category")
           .agg(pl.len().alias("n"), (pl.col("gross").mean() * 1e4).alias("gross_bps"),
                (pl.col("net").mean() * 1e4).alias("net_bps")).sort("n", descending=True))  # fmt: skip
    cat.write_parquet(OUT / f"bycat_{r.name}.parquet")
tab = pl.DataFrame(rows)
tab.write_parquet(OUT / "sweep.parquet")
with pl.Config(tbl_rows=400, tbl_cols=20, tbl_width_chars=250, fmt_str_lengths=40):
    print(tab.filter(pl.col("spec") == "d1_w3_h30"))
    print(tab.filter(pl.col("cut").is_in(["p>=.6 fundamental cats", "p>=.6 fund, material>=1.5"])).sort("cut", "spec"))
json.dump({"units": a.height}, open(OUT / "meta.json", "w"))
