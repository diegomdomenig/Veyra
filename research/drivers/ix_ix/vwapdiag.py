import numpy as np, logging
logging.basicConfig(level=logging.WARNING)
from veyra.research import relations
from veyra.research.alphas.ix import _ix_sig as S
p, c = relations.session()
r0, r1 = p.index(relations.IS_START), p.index(relations.IS_END)
rows = slice(r0, r1 + 1)
u = c.univ[rows]
lp = np.log(p.vwap[rows].astype(float)); lt = np.log(S.tr(p, c, "vwap")[rows]); la = np.log(S.tr(p, c, "vwap_all")[rows])
hi = np.log(p.high[rows].astype(float)); lo = np.log(p.low[rows].astype(float))
rid = np.log1p(p.r_id[rows])
for name, a in (("panel-trade(px)", lp - lt), ("panel-trade(all)", lp - la), ("trade all-px", la - lt)):
    d = np.where(u, a, np.nan) * 1e4
    ok = np.isfinite(d) & np.isfinite(rid)
    print(f"{name:18s} median|d|={np.nanmedian(np.abs(d)):.2f}bp p95|d|={np.nanpercentile(np.abs(d),95):.1f}bp corr(d, r_id)={np.corrcoef(d[ok], rid[ok])[0,1]:+.3f}")
out = (lp > hi + 1e-6) | (lp < lo - 1e-6)
print("panel vwap outside daily [low, high]:", float(np.nanmean(np.where(u, out, np.nan))))
for yr in range(2012, 2020):
    m = (p.dates[rows].astype("datetime64[Y]").astype(int) + 1970) == yr
    d = np.where(u[m], (lp - lt)[m], np.nan) * 1e4
    print(yr, f"median|panel-trade|={np.nanmedian(np.abs(d)):.2f}bp")
err = lp - lt  # buy when the panel VWAP is above the trade VWAP: the part of rev_close_vwap due to the VWAP source
raw = np.full(p.ret.shape, np.nan); raw[rows] = err
r = relations.screen(raw, c, "ix_vwap_panel_err", neutral="industry+style")
print({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()})
relations.log_screen([r], {"family": "J", "area": "ix", "round": "ix2"})
