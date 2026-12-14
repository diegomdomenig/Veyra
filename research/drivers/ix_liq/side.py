"""Side table from the daily panel: r_on and its 63-day sigma (through d-1), per member-session, 2012-2019."""
import numpy as np, polars as pl
from veyra.research import panel as P, ops, slots
slots.acquire_slot()
p = P.cached()
sd_on = ops.delay(ops.ts_std(p.r_on, 63, 20), 1)
rows = np.flatnonzero((p.dates >= np.datetime64("2012-01-01")) & (p.dates <= np.datetime64("2019-12-31")))
t, n = np.nonzero(p.member[rows])
df = pl.DataFrame({"session": p.dates[rows][t], "security_id": np.asarray(p.ids)[n],
                   "r_on": p.r_on[rows[t], n], "sd_on": sd_on[rows[t], n], "sic2": p.sic2[rows[t], n]})
df.write_parquet("cache/side.parquet"); print(df.shape)
