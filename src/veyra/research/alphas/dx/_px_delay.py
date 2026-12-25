"""Daily (T, N) lead-lag cross products of 5-minute returns for K18 (intraday price delay),
one pass over the bar years 2011 to ``_px_util.LAST_IS_YEAR``, cached like ``_px_bars`` (later
rows are NaN).

Per stock and session, over buckets k = 3..71 (to 15:30; 3..35 on 13:00 early closes) where
the stock's return r_k and the reference returns m_k, m_(k-1), m_(k-2) all exist:

- SPY: ``d0`` = sum r_k m_k, ``d1`` = sum r_k m_(k-1), ``d2`` = sum r_k m_(k-2), ``dmm`` =
  sum m_k^2;
- the stock's sector ETF (``_px_bars.etf_map``, known before the session): ``e0``, ``e1``,
  ``e2``, ``eee`` likewise.

Summed over a window and divided by the reference variance they give the contemporaneous and
lagged betas of Hou & Moskowitz (2005), measured on 5-minute bars. Row t is known by 15:30.
"""

from __future__ import annotations

import numpy as np

from veyra.research.alphas.dx import _px_bars as PB
from veyra.research.alphas.dx import _px_util as U
from veyra.research.panel import Panel

VERSION = 1
STATS = ("d0", "d1", "d2", "dmm", "e0", "e1", "e2", "eee")
K0 = 3  # first bucket with two lagged reference buckets (bucket 0 is NaN for ETFs)


def lag_products(r: np.ndarray, m: np.ndarray) -> tuple[np.ndarray, ...]:
    """(s0, s1, s2, mm), each (D, N): r (D, K, N) stock bucket returns, m (D, K, N) or
    (D, K, 1) reference returns on buckets 0..K-1; sums over k >= K0 where r_k, m_k, m_(k-1),
    m_(k-2) are all finite. Sessions with fewer than 20 such buckets are NaN."""
    rk = r[:, K0:]
    m0, m1, m2 = m[:, K0:], m[:, K0 - 1 : -1], m[:, K0 - 2 : -2]
    ok = np.isfinite(rk) & np.isfinite(m0) & np.isfinite(m1) & np.isfinite(m2)
    x = np.where(ok, rk, 0.0)
    a0, a1, a2 = (np.where(ok, v, 0.0) for v in (m0, m1, m2))
    good = ok.sum(axis=1) >= 20
    out = ((x * a0).sum(axis=1), (x * a1).sum(axis=1), (x * a2).sum(axis=1),
           (a0 * a0).sum(axis=1))  # fmt: skip
    return tuple(np.where(good, o, np.nan) for o in out)


def build(p: Panel, lr: np.ndarray) -> dict[str, np.ndarray]:
    from veyra.research.intraday import bars as B
    from veyra.research.intraday import features as F

    emap = PB.etf_map(p, lr)
    acc = {s: np.full((p.T, p.N), np.nan, dtype=np.float32) for s in STATS}
    for y in PB._years():
        b = B.load_year(y, fields=("close",))
        rows = b.rows_in(p)
        m = b.col >= 0
        cols = b.col[m]
        early = np.asarray(b.early, bool)
        E = np.array([b.etf.get(t, -1) for t in PB.SECTOR_ETFS])
        spy = b.etf["SPY"]
        for a in range(0, b.D, PB.CHUNK):
            d = slice(a, min(a + PB.CHUNK, b.D))
            r_all = F.ret5(PB._Sub(b, d), p)[:, : PB.CUT + 1]
            r_all[early[d], PB.CUT_EARLY + 1 :] = np.nan
            r = r_all[:, :, m]
            rm = r_all[:, :, spy][:, :, None]
            mp = emap[rows[d]][:, cols].astype(np.int64)
            ok_map = (mp >= 0) & (E[np.clip(mp, 0, None)] >= 0)
            etf_cols = np.where(ok_map, E[np.clip(mp, 0, None)], 0)
            re = np.take_along_axis(r_all, etf_cols[:, None, :], axis=2)
            re[~np.broadcast_to(ok_map[:, None, :], re.shape)] = np.nan
            for names, ref in ((("d0", "d1", "d2", "dmm"), rm), (("e0", "e1", "e2", "eee"), re)):
                for s, v in zip(names, lag_products(r, ref), strict=True):
                    acc[s][np.ix_(rows[d], cols)] = v.astype(np.float32)
            del r_all, r, re
        del b
    return acc


def stat(p: Panel, c, name: str) -> np.ndarray:
    """(T, N) float64 statistic from ``STATS``, built once for all on first use."""

    def one():  # (a file that went away meanwhile)
        return build(p, np.log1p(p.ret))[name]

    def get():
        if all((U.ROOT / U.panel_key(p, VERSION) / f"delay_{s}.npy").exists() for s in STATS):
            return U.disk_cached(p, f"delay_{name}", VERSION, one)
        built = build(p, np.log1p(p.ret))
        for s, a in built.items():
            U.disk_cached(p, f"delay_{s}", VERSION, lambda a=a: a)
        return U.disk_cached(p, f"delay_{name}", VERSION, one)

    return c.get(f"px_delay_{name}", lambda: np.asarray(get(), dtype=np.float64))
