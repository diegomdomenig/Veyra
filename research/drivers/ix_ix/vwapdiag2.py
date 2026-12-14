import numpy as np
from scipy.stats import spearmanr
from veyra.research import slots, panel
slots.acquire_slot()
p = panel.cached()
from veyra.research.alphas.ix import _ix_data as X
r0, r1 = p.index(panel.IS_START), p.index(panel.IS_END)
err = np.log(p.vwap.astype(float)) - np.log(X.trades(p, "vwap").astype(float))
slip_panel = -(np.log(p.close.astype(float)) - np.log(p.vwap.astype(float)))
slip_tr = -(np.log(p.close.astype(float)) - np.log(X.trades(p, "vwap").astype(float)))
post = X.trades(p, "volume_post").astype(float) / X.trades(p, "volume").astype(float)
on_next = np.full(p.ret.shape, np.nan); on_next[:-1] = np.log1p(p.r_on[1:])
id_next = np.full(p.ret.shape, np.nan); id_next[:-1] = np.log1p(p.r_id[1:])
def ic(x, y, extra=None):
    v = []
    for t in range(r0, r1 + 1, 2):
        m = p.primary[t] & np.isfinite(x[t]) & np.isfinite(y[t])
        if extra is not None: m &= extra[t]
        if m.sum() > 50: v.append(spearmanr(x[t, m], y[t, m])[0])
    v = np.array(v); return f"{v.mean():+.4f} (t {v.mean()/v.std()*np.sqrt(len(v)):+.1f})"
for nm, x in (("err=log(panel vwap/regular vwap)", err), ("rev_close_vwap (panel)", slip_panel), ("close vs regular-trade VWAP", slip_tr)):
    print(f"{nm:34s} IC next overnight {ic(x, on_next)}  next intraday {ic(x, id_next)}")
q = np.nanquantile(np.where(p.primary, post, np.nan)[r0:r1], [0.5])[0]
print("err IC next overnight | post-volume share high:", ic(err, on_next, post > q), " low:", ic(err, on_next, post <= q))
