import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
from veyra.research.intraday import ph_news as N
v = N.view("ph", allow_ph=True)
arrs = N.n3_arrays(v, "ph", build=True)
import numpy as np
d = v.dates
for y in (2019, 2020, 2021):
    m = (d >= np.datetime64(f"{y}-01-01")) & (d <= np.datetime64(f"{y}-12-31"))
    print(y, "late_vol finite share among members", float(np.isfinite(np.asarray(arrs["late_vol"])[m][v.member[m]]).mean()))
