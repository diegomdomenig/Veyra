"""New _auction_data v2 fields against the modules that built them before."""

import sys

import numpy as np
import polars as pl

sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A  # noqa: E402
from veyra.research.intraday.alphas import r2_auction_orders as O  # noqa: E402
from veyra.research.intraday.alphas import r2_earnings as RE  # noqa: E402
from veyra.research.intraday.alphas import r2_flows as R  # noqa: E402

v = A.View()
a = v.ad
f = lambda x: np.asarray(x, dtype=np.float64)  # noqa: E731


def same(name, x, y, rows=slice(None)):
    x, y = f(x)[rows], f(y)[rows]
    eq = np.array_equal(x, y, equal_nan=True)
    m = np.isfinite(x) & np.isfinite(y)
    print(f"{name}: identical={eq}; finite both {m.sum()}, max abs diff "
          f"{np.abs(x[m] - y[m]).max() if m.any() else 0:.3g}; nan mismatch "
          f"{(np.isfinite(x) != np.isfinite(y)).sum()}")


md = O.load()
r0 = int(np.searchsorted(v.dates, np.datetime64(O.FIRST)))
same("lx vs r2_auction_orders", a.lx, md.lx, slice(r0, None))
same("otime", a.otime, md.otime, slice(r0, None))
same("ctime", a.ctime, md.ctime, slice(r0, None))
same("csrc", a.csrc, md.csrc, slice(r0, None))
same("retail_share vs r2_flows.retail_share", a.retail_share, R.retail_share(v))
ps = R.panel_slice(v, ("split", "div"))
same("split vs panel_slice", a.split, ps["split"].astype(np.float32))
same("div vs panel_slice", a.div, ps["div"].astype(np.float32))
same("mcap vs fund_slice", a.mcap, R.fund_slice(v)["mcap"].astype(np.float32))
sh, since = R.shares_asof(v)
same("shares_out vs shares_asof", a.shares_out, sh.astype(np.float32))
same("shares_since", a.shares_since, since.astype(np.float32))

t = pl.read_parquet(RE.ROOT / "path_table.parquet")
d, j = t["d"].to_numpy(), t["j"].to_numpy()
pn = t["p_n"].fill_null(0).to_numpy()
po = f(a.po_n)[d, j]
print("po_n vs path_table p_n:", "events", len(d), "equal", int((po == pn).sum()),
      "max abs diff", np.abs(po - pn).max(), "active agree",
      int(((po >= 30) == (pn >= 30)).sum()))
if "p_px" in t.columns:
    px = t["p_px"].to_numpy()
    pv = f(a.po_vwap)[d, j]
    m = np.isfinite(px) & np.isfinite(pv)
    print("po_vwap vs p_px: rel diff p99", np.quantile(np.abs(pv[m] / px[m] - 1), 0.99),
          "max", np.abs(pv[m] / px[m] - 1).max(), "n", m.sum())
# candidate C restricted to an active tape from the dataset field, against row 1 of r2_earnings
sigc = A.cand_earnings_gap(v, 4.0)[0][1]
act = np.where(f(a.po_n) >= 30, sigc, 0).astype(np.int8)
print(A.evaluate(v, act, "id", "C & po_n>=30", log=False))
