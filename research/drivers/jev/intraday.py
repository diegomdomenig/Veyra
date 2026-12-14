"""Pilot, intraday: for articles published 09:30-15:20 NY on a session, abnormal return (minus SPY)
from the close of the bucket after publication (~5-10 min later) to +30 min, +60 min and the close,
by Jev direction. Excludes price-commentary articles in a second cut."""
import numpy as np
import polars as pl
from veyra.news import jev
from veyra.research.intraday import bars as B

a = jev.cached(False)
ny = a["published"].dt.convert_time_zone("America/New_York")
a = a.with_columns(ny.alias("ny"), ny.dt.year().alias("y"),
                   ((ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)) - 570).alias("m"))
a = a.filter((pl.col("m") >= 0) & (pl.col("m") < 350))
a = a.with_columns((pl.col("direction_p_up").fill_null(0) - pl.col("direction_p_down").fill_null(0)).alias("s"))
out = []
for y in sorted(a["y"].unique()):
    b = B.load_year(y)
    di = {np.datetime64(d, "D"): i for i, d in enumerate(np.asarray(b.dates).astype("datetime64[D]"))}
    ci = {s: i for i, s in enumerate(b.ids)}
    spy = b.etf["SPY"]
    close = np.asarray(b.close)
    for r in a.filter(pl.col("y") == y).iter_rows(named=True):
        d = di.get(np.datetime64(r["ny"].date(), "D")); j = ci.get(r["security_id"])
        if d is None or j is None or b.early[d]: continue
        k = r["m"] // 5; e = k + 1
        def ar(x):
            x = min(x, 77)
            if x <= e: return np.nan
            st = close[d, x, j] / close[d, e, j] - 1
            sp = close[d, x, spy] / close[d, e, spy] - 1
            return st - sp
        out.append({**{c: r[c] for c in ("s", "direction", "category", "materiality")},
                    "r30": ar(e + 6), "r60": ar(e + 12), "rcl": ar(77),
                    "r_react": (close[d, e, j] / close[d, max(k - 1, 0), j] - 1) - (close[d, e, spy] / close[d, max(k - 1, 0), spy] - 1)})
d = pl.DataFrame(out).fill_nan(None)
def show(x, label):
    print(f"\n== {label}: {x.height}")
    for c in ("r_react", "r30", "r60", "rcl"):
        z = x.select("s", c).drop_nulls()
        print(f"  corr(s,{c}) {np.corrcoef(z['s'], z[c])[0,1]:+.3f}", end="")
    print()
    print(x.group_by("direction").agg(pl.len(), *[(pl.col(c).mean()*1e4).round(1).alias(c) for c in ("r_react","r30","r60","rcl")]).sort("direction"))
show(d, "intraday-published, all")
show(d.filter(pl.col("category") != "price_commentary"), "excluding price commentary")
show(d.filter((pl.col("category") != "price_commentary") & (pl.col("materiality") >= 1.5)), "excl. price commentary, materiality >= 1.5")
