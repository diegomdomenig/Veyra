"""J4 diagnostic: sample of (d, k, j) with ETF move, own move, gap z and forward residual returns."""
import clean  # noqa: F401  (clean VWAPs)
import sys, time
import numpy as np, polars as pl
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import leadlag as L
p = P.cached()
rng = np.random.default_rng(0)
years = [int(a) for a in sys.argv[1:]] or list(range(2012, 2020))
_, adv = L.C.daily_risk(p)
rk = np.argsort(np.argsort(-np.where(p.member, np.nan_to_num(adv, nan=-1), -2), axis=1), axis=1)
out = []
for y in years:
    t0 = time.time()
    b = B.load_year(y); c = L.context(b, p)
    cr = c.cum_res()
    cl = np.zeros((c.D, B.NB + 1, c.N), np.float32); np.cumsum(np.nan_to_num(c.lr), axis=1, out=cl[:, 1:])
    lrs = np.where(c.etf_col >= 0, c.etf_col, 0)
    F = {h: c.fwd(h) for h in (1, 3, 6, 12, "close")}
    rkb = b.daily(p, rk.astype(float))
    for Lw in (1, 3, 6):
        for k in range(0, 71):
            k0 = max(k - Lw + 1, 0)
            sc = c.scale(k0, k)
            with np.errstate(invalid="ignore", divide="ignore"):
                g = -(cr[:, k + 1] - cr[:, k0]) / sc
                ze = (cl[:, k + 1] - cl[:, k0])[:, lrs] * c.beta / sc
                zo = (cl[:, k + 1] - cl[:, k0]) / sc
            ok = c.mem & c.fresh[:, k] & np.isfinite(g) & ~b.early[:, None]
            if k0 > 0:
                ok &= c.fresh[:, k0 - 1]
            u = rng.random(ok.shape)
            keep = ok & ((u < 0.01) | (np.abs(g) > 3) | (np.abs(ze) > 3))
            d, j = np.nonzero(keep)
            cols = {"year": np.full(d.size, y, np.int16), "d": d.astype(np.int16), "k": np.full(d.size, k, np.int8),
                    "j": j.astype(np.int16), "L": np.full(d.size, Lw, np.int8),
                    "g": g[d, j].astype(np.float32), "ze": ze[d, j].astype(np.float32), "zo": zo[d, j].astype(np.float32),
                    "rk": rkb[d, j].astype(np.int16),
                    "samp": u[d, j] < 0.01}
            for h, f in F.items():
                cols[f"f{h}"] = (f[d, k, j] * 1e4).astype(np.float32)
            out.append(pl.DataFrame(cols))
    print(y, time.time() - t0, flush=True)
    del c, F
df = pl.concat(out)
df.write_parquet("j4_sample.parquet")
print(df.height)
