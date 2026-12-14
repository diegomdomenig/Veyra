"""Peer propagation of abnormal 15-minute moves (any time of day) and large -> small diffusion."""
import clean  # noqa: F401  (clean VWAPs)
import sys, time
import numpy as np, polars as pl
from scipy import sparse
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday import calibrate as CAL
from veyra.research.intraday.alphas import leadlag as L
from common import liq_rank
p = P.cached()
graphs = sys.argv[1].split(",")
years = [int(a) for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else list(range(2012, 2020))
rk = liq_rank(p)
GR = {g: L.get_graph(p, g) for g in graphs}
rng = np.random.default_rng(1)
shock, ll = [], []
KS = np.arange(3, 71)

def window_z(c, Lw):
    """(D, 78, N) residual z over buckets k-Lw+1..k and freshness of both ends."""
    cr = c.cum_res()
    Z = np.full(cr[:, 1:].shape, np.nan, np.float32)
    FR = np.zeros(Z.shape, bool)
    for k in range(B.NB):
        a0 = max(k - Lw + 1, 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            Z[:, k] = (cr[:, k + 1] - cr[:, a0]) / c.scale(a0, k)
        f = c.fresh[:, k] & c.mem
        if a0 > 0:
            f &= c.fresh[:, a0 - 1]
        FR[:, k] = f & np.isfinite(Z[:, k])
    FR[c.b.early, B.NB_EARLY - 1:] = False
    return Z, FR

for y in years:
    t0 = time.time()
    b = B.load_year(y); c = L.context(b, p)
    intra, over = CAL.news_counts(b, 3)
    cin = np.zeros((b.D, B.NB + 1, b.N), np.int32); np.cumsum(intra, axis=1, out=cin[:, 1:])
    news = (over[:, None, :] > 0) | (cin[:, :-1] > 0)  # [:, k]: articles up to the end of bucket k-1
    F = {h: c.fwd(h) for h in (3, 6, 12, "close")}
    rkb = b.daily(p, rk.astype(float))
    Z3, FR3 = window_z(c, 3)
    act = FR3 & (np.abs(Z3) > 3)
    act[:, :3] = False
    for g in graphs:
        mats = L.graph_mats(GR[g], b, p)
        S, w = L.peer_avg(mats, np.where(act, Z3, np.nan))
        Sn, _ = L.peer_avg(mats, np.where(act & news, Z3, np.nan))
        So, _ = L.peer_avg(mats, np.where(act & ~news, Z3, np.nan))
        ok = FR3 & np.isfinite(S) & ~act & (np.abs(Z3) < 1.5)
        ok &= rng.random(ok.shape, dtype=np.float32) < 0.35
        ok[:, :3] = False; ok[:, 71:] = False
        d, k, j = np.nonzero(ok)
        cols = dict(year=np.full(d.size, y, np.int16), d=d.astype(np.int16), j=j.astype(np.int16),
                    k=k.astype(np.int8), S=S[d, k, j].astype(np.float32), w=w[d, k, j].astype(np.float32), Sn=Sn[d, k, j].astype(np.float32), So=So[d, k, j].astype(np.float32),
                    own=Z3[d, k, j].astype(np.float32), ownnews=news[d, k, j], rk=rkb[d, j].astype(np.int16))
        for h, f in F.items():
            cols[f"f{h}"] = (f[d, k, j] * 1e4).astype(np.float32)
        shock.append(pl.DataFrame(cols).with_columns(pl.lit(g).alias("g")))
        if g in ("sic", "tnic3", "txt10"):
            # peers at least 3x larger (ADV at the segment's first session)
            mb = []
            for d0, d1, W in mats:
                Wc = W.tocoo()
                a = c.adv[d0]
                m = np.nan_to_num(a[Wc.col]) >= 3 * np.nan_to_num(a[Wc.row], nan=np.inf)
                mb.append((d0, d1, sparse.csr_matrix((Wc.data[m], (Wc.row[m], Wc.col[m])), shape=W.shape)))
            for Lw in (3, 12):
                Z, FR = (Z3, FR3) if Lw == 3 else window_z(c, Lw)
                lead, _ = L.peer_avg(mb, np.where(FR, Z, np.nan))
                sp = lead - Z
                ok2 = FR & np.isfinite(sp)
                ok2[:, 71:] = False
                u = rng.random(ok2.shape, dtype=np.float32)
                keep = ok2 & ((u < 0.005) | (np.abs(sp) > 3))
                d, k, j = np.nonzero(keep)
                cols = dict(year=np.full(d.size, y, np.int16), d=d.astype(np.int16), j=j.astype(np.int16),
                            k=k.astype(np.int8), L=np.full(d.size, Lw, np.int8), lead=lead[d, k, j].astype(np.float32),
                            own=Z[d, k, j].astype(np.float32), samp=u[d, k, j] < 0.005, rk=rkb[d, j].astype(np.int16))
                for h, f in F.items():
                    cols[f"f{h}"] = (f[d, k, j] * 1e4).astype(np.float32)
                ll.append(pl.DataFrame(cols).with_columns(pl.lit(g).alias("g")))
    print(y, time.time() - t0, flush=True)
    del c, F
tag = "_".join(graphs)
pl.concat(shock, how="vertical_relaxed").write_parquet(f"shock_{tag}_{years[0]}_{years[-1]}.parquet")
if ll:
    pl.concat(ll, how="vertical_relaxed").write_parquet(f"ll_{tag}_{years[0]}_{years[-1]}.parquet")
