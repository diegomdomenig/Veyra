"""J11 diagnostic: earnings-day peer catch-up, per graph and decision bucket."""
import clean  # noqa: F401  (clean VWAPs)
import sys, time
import numpy as np, polars as pl
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import leadlag as L
from common import next_day, liq_rank
p = P.cached()
graphs = sys.argv[1].split(",")
years = list(range(2012, 2020))
rk = liq_rank(p)
GR = {g: L.get_graph(p, g) for g in graphs}
out = []
for y in years:
    t0 = time.time()
    b = B.load_year(y); c = L.context(b, p)
    ev = L.earnings_sessions(b); near = L.earnings_any_near(b); nxt = L.next_report_gap(b)
    evany = L.earnings_sessions(b, "any")
    F = {h: c.fwd(h) for h in (6, 12, 24, "close")}
    fn = next_day(c)
    rkb = b.daily(p, rk.astype(float))
    for g in graphs:
        mats = L.graph_mats(GR[g], b, p)
        for at in (0, 2, 5, 11):
            mv = L.cum_from_close(c, at) / c.sd_day
            mon = np.nan_to_num(c.res_on) / c.sd_day
            act = ev & c.mem & np.isfinite(mv)
            lead, w = L.peer_avg(mats, np.where(act, mv, np.nan))
            lead_on, _ = L.peer_avg(mats, np.where(act, mon, np.nan))
            ladv, _ = L.peer_avg(mats, np.where(act, c.adv, np.nan))
            ok = c.mem & np.isfinite(lead) & c.fresh[:, at] & np.isfinite(mv)
            d, j = np.nonzero(ok)
            cols = dict(year=np.full(d.size, y, np.int16), d=d.astype(np.int16), j=j.astype(np.int16),
                        at=np.full(d.size, at, np.int8), lead=lead[d, j], lead_on=lead_on[d, j], w=w[d, j],
                        own=mv[d, j], own_on=mon[d, j], near=near[d, j], ev=evany[d, j], nxt=nxt[d, j],
                        adv=c.adv[d, j], ladv=ladv[d, j], rk=rkb[d, j].astype(np.int16))
            for h, f in F.items():
                cols[f"f{h}"] = f[d, at, j] * 1e4
            cols["fnext"] = fn[d, j] * 1e4
            out.append(pl.DataFrame(cols).with_columns(pl.lit(g).alias("g")))
    print(y, time.time() - t0, flush=True)
    del c, F
df = pl.concat(out, how="vertical_relaxed")
df.write_parquet(f"earn_{'_'.join(graphs)}.parquet")
print(df.height)
