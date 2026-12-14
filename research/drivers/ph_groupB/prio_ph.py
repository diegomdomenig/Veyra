"""Priority list of 2020-21 overnight 8-K accessions for the N10 PH fetch: filings whose
security is a universe member (dev panel, cut at 2021-12-31) at the trade session or the
session either side (a margin: the PH auction dataset's member flag is the panel's)."""
import json
import sys
from datetime import date

import numpy as np
import polars as pl

from veyra.research import panel as P
from veyra.research import ph
from veyra.sec import r2_overnight as R

out = sys.argv[1]
tg = ph.clip(R.targets(), "ph", col="accepted")
tg = tg.filter(pl.col("filed") < date(2022, 1, 1))  # trade session in 2022: never
ph.guard(tg)
p = P.cached(end=P.DEV_END)
dates = p.dates
ny = tg["accepted"].dt.convert_time_zone("America/New_York")
day = ny.dt.date().to_numpy().astype("datetime64[D]")
i = np.searchsorted(dates, day)
i = np.minimum(i, len(dates) - 1)
pos = {s: j for j, s in enumerate(p.ids)}
col = np.array([pos.get(s, -1) for s in tg["security_id"].to_list()])
ok = col >= 0
mem = np.zeros(tg.height, bool)
for di in (-1, 0, 1, 2):
    r = np.clip(i + di, 0, len(dates) - 1)
    mem |= ok & p.member[r, np.where(ok, col, 0)]
sel = tg.filter(pl.Series(mem)).sort("accepted")
accns = sel["accn"].unique(maintain_order=True).to_list()
assert max(sel["filed"].to_list()) < date(2022, 1, 1)
print("2020-21 targets", tg["accn"].n_unique(), "member (with margin)", len(accns))
json.dump(accns, open(out, "w"))
