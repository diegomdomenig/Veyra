"""Ex-post check: Abdi-Ranaldo half-spread on the event day itself vs the cost model's."""
import numpy as np, polars as pl, sys
sys.path.insert(0, '.')
from veyra.research import slots
slots.acquire_slot()
from veyra.research.intraday import bars as B, costs as C
from veyra.research.intraday.alphas import news as N
names = sys.argv[1:]
T = {n: pl.read_parquet(N.CACHE / "trades" / f"{n}__close.parquet") for n in names}
acc = {n: [0.0, 0.0, 0.0, 0] for n in names}
prev = B.load_year(2011)
for y in range(2012, 2020):
    b = B.load_year(y)
    hs = C.half_spread(b, prev)
    pos = {s: i for i, s in enumerate(b.ids)}
    for n, t in T.items():
        t = t.filter(pl.col("session").dt.year() == y)
        if t.is_empty():
            continue
        d = np.searchsorted(b.dates, t["session"].to_numpy().astype("datetime64[D]"))
        j = np.array([pos[s] for s in t["security_id"].to_list()])
        hh = np.minimum((t["bucket"].to_numpy() + 1) // 6, 12)
        num = np.asarray(b.ar_num[d, hh, j], dtype=np.float64)
        cnt = np.asarray(b.ar_n[d, hh, j], dtype=np.float64)
        mod = np.asarray(hs[d, hh, j], dtype=np.float64)
        a = acc[n]
        a[0] += num.sum(); a[1] += cnt.sum(); a[2] += np.nansum(mod); a[3] += np.isfinite(mod).sum()
    prev = b
for n, (num, cnt, ms, mc) in acc.items():
    ev = np.sqrt(max(num / cnt, 0)) / 2 * 1e4
    print(f"{n}: event-day AR half-spread {ev:.2f} bp vs model {ms/mc*1e4:.2f} bp (pooled)")
