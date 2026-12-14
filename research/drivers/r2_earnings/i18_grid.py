import json, pickle
import polars as pl, numpy as np
from datetime import date
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
v = A.View()
peers = pickle.loads((R.ROOT / "peers.pkl").read_bytes())
jv = R.jev_scores(date(2011, 12, 1), date(2019, 12, 31))
s3 = R.driver_sources(v, jv, z=3.0).filter(pl.col("session").dt.year().is_between(2012, 2019)).with_columns(pl.lit("unclear").alias("driver"))
grid = []
for z in (3.0, 4.0, 6.0):
    src = s3.filter(pl.col("pmz").abs() > z)
    for mf in (0.5, 1e9):
        for gsel in (("txt10", "comp"), ("txt10",)):
            if (z, mf, gsel) == (4.0, 0.5, ("txt10", "comp")):
                continue  # the logged base run
            tr = R.readthrough_trades(v, src, {g: peers[g] for g in gsel}, max_follow=mf).filter(pl.col("kind") == "untyped")
            prm = {"z": z, "max_follow": mf, "graphs": list(gsel)}
            r = R.evaluate_set(v, tr, f"i18_untyped_z{z}_mf{mf}_{'+'.join(gsel)}", "I18 untyped grid", prm, R.CM1, log=True)
            grid.append({**prm, "graphs": "+".join(gsel), "n_day": r.summary["trades_per_day"], "gross": r.summary["gross_bps"], "t": r.summary["t_gross"], "net": r.summary["net_bps"], "yrs": A.years_positive(r)})
            print(grid[-1])
pl.DataFrame(grid).write_parquet(R.ROOT / "i18_grid.parquet")
