"""Daily (T, N) statistics of the 5-minute bars for the PX group's intraday ideas (M2, M3, M4,
M7, M9, M11), computed in one pass over the bar years from 2011 to ``_px_util.LAST_IS_YEAR``
(the panel's last year) and cached under ``<research dir>/dx_px/<panel key>/``
(``_px_util.disk_cached``). Later years are never read: their rows are NaN.

**Point in time.** Every statistic uses buckets 0-71 only (09:30-15:30; buckets 0-35 on
13:00 early closes), so row t is known by 15:30 of session t. Bucket returns are
``features.ret5`` (bucket 0 from the official open for stocks; NaN for ETFs, which have no
daily-panel open), and the cross products with an ETF use buckets 1-71.

Statistics (per stock and session):

- M2 (semibetas, SPY): ``nn`` = sum r_i- r_m-, ``pn`` = sum r_i+ r_m-, ``pp`` = sum r_i+ r_m+,
  ``np_`` = sum r_i- r_m+, ``mm`` = sum r_m^2 over the buckets where both returns exist
  (r- = min(r, 0), r+ = max(r, 0)); Bollerslev, Patton & Quaedvlieg (2022).
- M3 (jump beta): ``sjxy``, ``sjxx`` = the same cross product and SPY square over SPY jump
  buckets (|r_m| > 2.5 local SD, see below).
- M4 (basket footprint): with each stock's sector ETF e (``etf_map``): ``sxy`` = sum r_i r_e,
  ``sxx`` = sum r_e^2, ``re`` = sum r_e, ``ri`` = sum r_i over buckets 1-71 where both exist.
- M7 (jumps): ``jsum`` = sum of the bucket returns flagged as jumps, ``jcnt`` their count. A
  jump is |r_k| > 4 sqrt(bv / n) f_k, with bv the session's bipower variation of the stock's
  bucket returns (Barndorff-Nielsen & Shephard) and f_k the same session's time-of-day shape
  (cross-sectional median |r_k| over its RMS across buckets), a Lee-Mykland-style test.
- M9 (intraday impact): ``imp`` = slope through the origin of |r_k| on sqrt(dollar volume_k),
  buckets 1-71.
- M11 (VWAP vs TWAP): ``vtw`` = (VWAP - TWAP) / (high - low) to 15:30, VWAP from bucket VWAPs
  and volumes, TWAP the mean of the bucket closes.

The stock -> sector ETF map (``etf_map``) is rebuilt every 21 sessions from the trailing 252
sessions of daily log returns (stock total return; ETF close-to-close from the bars), using
rows up to the rebuild row, and applied from the next row: the ETF with the highest
correlation among ``SECTOR_ETFS``.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _px_util as U
from veyra.research.panel import Panel

VERSION = 2  # 2: SPY jump threshold 2.5 local SD (was 3: too few jump sessions)
NB, CUT, CUT_EARLY = 78, 71, 35
SECTOR_ETFS = ("XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY",
               "SMH", "KRE", "XBI", "XOP", "XRT", "ITB")  # fmt: skip
STATS = ("nn", "pn", "pp", "np_", "mm", "sjxy", "sjxx", "sxy", "sxx", "re", "ri",
         "jsum", "jcnt", "imp", "vtw")  # fmt: skip
REMAP = 21
SPY_JUMP_SD = 2.5
CHUNK = 64  # sessions per block in the bar pass (bounds memory)


def _years() -> list[int]:
    from veyra.research.intraday import bars as B

    return [y for y in B.years_built() if y <= U.LAST_IS_YEAR]


def etf_close(p: Panel) -> np.ndarray:
    """(T, len(SECTOR_ETFS)+1) last-bucket close of each sector ETF and SPY (last column) on
    the panel's rows, bar years to ``LAST_IS_YEAR`` only (NaN elsewhere)."""
    from veyra.research.intraday import bars as B

    out = np.full((p.T, len(SECTOR_ETFS) + 1), np.nan)
    for y in _years():
        b = B.load_year(y, fields=("close",))
        rows = b.rows_in(p)
        last = np.where(np.asarray(b.early, bool), 41, NB - 1)
        c = np.asarray(b.close, dtype=np.float64)
        for j, t in enumerate((*SECTOR_ETFS, "SPY")):
            if t in b.etf:
                out[rows, j] = c[np.arange(b.D), last, b.etf[t]]
    return out


def etf_map(p: Panel, lr: np.ndarray) -> np.ndarray:
    """(T, N) int8 index into SECTOR_ETFS (-1 unknown) of each stock's sector ETF, from the
    rebuild before row t (rows up to t-1)."""
    ec = etf_close(p)[:, : len(SECTOR_ETFS)]
    with np.errstate(invalid="ignore", divide="ignore"):
        elr = np.log(ec[1:] / ec[:-1])
    elr = np.vstack([np.full((1, ec.shape[1]), np.nan), elr])
    first = int(np.argmax(np.isfinite(ec).any(axis=1)))
    return map_from_returns(lr, elr, first)


def map_from_returns(lr: np.ndarray, elr: np.ndarray, first: int = 0, window: int = 252,
                     every: int = REMAP) -> np.ndarray:  # fmt: skip
    """(T, N) int8 argmax over the columns of elr (T, E) of the trailing ``window``-session
    return correlation, computed at rows first, first+every, ... and applied from the row
    after each rebuild (so row t only reflects returns up to t-1)."""
    T, N = lr.shape
    rebuild = np.arange(first, T, every)
    best = np.full((len(rebuild), N), -np.inf)
    arg = np.full((len(rebuild), N), -1, dtype=np.int8)
    for j in range(elr.shape[1]):
        cj = ops.ts_corr(lr, np.broadcast_to(elr[:, j : j + 1], lr.shape), window,
                         window // 2)[rebuild]  # fmt: skip
        better = np.isfinite(cj) & (cj > best)
        best[better] = cj[better]
        arg[better] = j
    out = np.full((T, N), -1, dtype=np.int8)
    for i, r in enumerate(rebuild):
        out[r + 1 : r + 1 + every] = arg[i]
    return out


def _bipower(x: np.ndarray, ok: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(bv, n) over axis 1 of x (D, K, N) with validity mask ok."""
    ax = np.abs(np.where(ok, x, 0.0))
    n = ok.sum(axis=1).astype(np.float64)
    prod = (ax[:, 1:] * ax[:, :-1]).sum(axis=1)
    npair = (ok[:, 1:] & ok[:, :-1]).sum(axis=1)
    bv = (np.pi / 2) * np.where(npair > 0, prod * n / np.maximum(npair, 1), np.nan)
    return bv, n


def _block(r, rm, re, vw, vol, hi, lo, cl) -> dict[str, np.ndarray]:
    """Statistics of one block. r (D, 72, N) stock bucket returns (buckets 0-71, NaN after the
    cut), rm (D, 72) SPY, re (D, 72, N) the stock's sector ETF, vw/vol/hi/lo/cl (D, 72, N)."""
    out: dict[str, np.ndarray] = {}
    ri, rmi, rei = r[:, 1:], rm[:, 1:, None], re[:, 1:]
    # ---- SPY semibetas and jump beta
    ok = np.isfinite(ri) & np.isfinite(rmi)
    x = np.where(ok, ri, 0.0)
    y = np.where(ok, rmi, 0.0)
    xn, xp = np.minimum(x, 0), np.maximum(x, 0)
    yn, yp = np.minimum(y, 0), np.maximum(y, 0)
    out["nn"] = (xn * yn).sum(axis=1)
    out["pn"] = (xp * yn).sum(axis=1)
    out["pp"] = (xp * yp).sum(axis=1)
    out["np_"] = (xn * yp).sum(axis=1)
    out["mm"] = (y * y).sum(axis=1)
    okm = np.isfinite(rm[:, 1:])
    bvm, nm = _bipower(rm[:, 1:, None], okm[:, :, None])
    # ---- time-of-day shape of the session (cross-sectional median |r_k|)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(np.abs(r), axis=2)  # (D, 72)
        f = med / np.sqrt(np.nanmean(med * med, axis=1, keepdims=True))
    f = np.where(np.isfinite(f) & (f > 0), f, 1.0)
    sdm = np.sqrt(bvm[:, 0] / np.maximum(nm[:, 0], 1))  # (D,)
    jm = okm & (np.abs(np.where(okm, rm[:, 1:], 0.0)) > SPY_JUMP_SD * sdm[:, None] * f[:, 1:])
    out["sjxy"] = (x * y * jm[:, :, None]).sum(axis=1)
    out["sjxx"] = (y * y * jm[:, :, None]).sum(axis=1)
    # ---- sector ETF cross products
    ok = np.isfinite(ri) & np.isfinite(rei)
    x = np.where(ok, ri, 0.0)
    y = np.where(ok, rei, 0.0)
    out["sxy"] = (x * y).sum(axis=1)
    out["sxx"] = (y * y).sum(axis=1)
    out["re"] = y.sum(axis=1)
    out["ri"] = x.sum(axis=1)
    has = ok.sum(axis=1) >= 20
    for k in ("sxy", "sxx", "re", "ri"):
        out[k] = np.where(has, out[k], np.nan)
    # ---- jumps of the stock (buckets 0-71)
    okr = np.isfinite(r)
    bv, n = _bipower(r, okr)
    thr = 4.0 * np.sqrt(bv / np.maximum(n, 1))[:, None, :] * f[:, :, None]
    rr = np.where(okr, r, 0.0)
    jj = okr & (np.abs(rr) > thr)
    good = n >= 20
    out["jsum"] = np.where(good, (rr * jj).sum(axis=1), np.nan)
    out["jcnt"] = np.where(good, jj.sum(axis=1).astype(np.float64), np.nan)
    # ---- impact: |r_k| on sqrt(dollar volume_k), buckets 1-71
    dv = np.where(np.isfinite(vw[:, 1:]) & (vol[:, 1:] > 0), vw[:, 1:] * vol[:, 1:], np.nan)
    ok = np.isfinite(ri) & np.isfinite(dv)
    num = (np.abs(np.where(ok, ri, 0.0)) * np.sqrt(np.where(ok, dv, 0.0))).sum(axis=1)
    den = np.where(ok, dv, 0.0).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        out["imp"] = np.where((ok.sum(axis=1) >= 20) & (den > 0), num / den, np.nan)
        # ---- VWAP against TWAP, to the cut
        v = np.where(np.isfinite(vw) & (vol > 0), vol, 0.0)
        vwap = (np.where(v > 0, vw, 0.0) * v).sum(axis=1) / v.sum(axis=1)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            twap = np.nanmean(cl, axis=1)
            H = np.nanmax(hi, axis=1)
            L = np.nanmin(lo, axis=1)
        out["vtw"] = np.where(H > L, (vwap - twap) / (H - L), np.nan)
    return out


def build(p: Panel, lr: np.ndarray) -> dict[str, np.ndarray]:
    """Every statistic, (T, N) float32, NaN outside the bar years (one pass, ~1-2 GB)."""
    from veyra.research.intraday import bars as B
    from veyra.research.intraday import features as F

    emap = etf_map(p, lr)
    acc = {s: np.full((p.T, p.N), np.nan, dtype=np.float32) for s in STATS}
    for y in _years():
        b = B.load_year(y, fields=("open", "high", "low", "close", "vwap", "volume"))
        rows = b.rows_in(p)
        m = b.col >= 0
        cols = b.col[m]
        early = np.asarray(b.early, bool)
        E = np.array([b.etf.get(t, -1) for t in SECTOR_ETFS])
        spy = b.etf["SPY"]
        for a in range(0, b.D, CHUNK):
            d = slice(a, min(a + CHUNK, b.D))
            sub = _Sub(b, d)
            r_all = F.ret5(sub, p)[:, : CUT + 1]  # (D, 72, N_y)
            r_all[early[d], CUT_EARLY + 1 :] = np.nan
            r = r_all[:, :, m]
            rm = r_all[:, :, spy]
            # sector ETF of each stock (from the map known before the session)
            mp = emap[rows[d]][:, cols].astype(np.int64)  # (D, Nm)
            ok_map = (mp >= 0) & (E[np.clip(mp, 0, None)] >= 0)
            etf_cols = np.where(ok_map, E[np.clip(mp, 0, None)], 0)
            re = np.take_along_axis(r_all, etf_cols[:, None, :], axis=2)
            re[~np.broadcast_to(ok_map[:, None, :], re.shape)] = np.nan

            def fld(name, b=b, d=d, m=m, early=early):
                x = np.asarray(getattr(b, name)[d, : CUT + 1], dtype=np.float64)[:, :, m]
                x[early[d], CUT_EARLY + 1 :] = np.nan
                return x

            st = _block(r, rm, re, fld("vwap"), np.nan_to_num(fld("volume")), fld("high"),
                        fld("low"), fld("close"))  # fmt: skip
            for s in STATS:
                acc[s][np.ix_(rows[d], cols)] = st[s].astype(np.float32)
            del r_all, r, re, st
        del b
    acc["etf_map"] = emap.astype(np.float32)
    return acc


class _Sub:
    """A block of sessions of a ``Bars`` (what ``features.ret5`` reads)."""

    def __init__(self, b, d: slice):
        self._b, self._d = b, d
        self.close = b.close[d]
        self.early = np.asarray(b.early, bool)[d]
        self.dates = b.dates[d]
        self.col = b.col

    def daily(self, p, arr, fill=np.nan):
        r = np.searchsorted(p.dates, self.dates)
        out = np.full(
            (len(self.dates), len(self.col)), fill, dtype=np.result_type(arr.dtype, type(fill))
        )
        m = self.col >= 0
        out[:, m] = arr[r][:, self.col[m]]
        return out


def stat(p: Panel, c, name: str) -> np.ndarray:
    """(T, N) float64 statistic (``STATS`` or ``"etf_map"``), built once for all on first use."""

    def one():  # (a file that went away meanwhile)
        return build(p, np.log1p(p.ret))[name]

    def get():
        if all((U.ROOT / U.panel_key(p, VERSION) / f"bars_{s}.npy").exists()
               for s in (*STATS, "etf_map")):  # fmt: skip
            return U.disk_cached(p, f"bars_{name}", VERSION, one)
        built = build(p, np.log1p(p.ret))
        for s, a in built.items():
            U.disk_cached(p, f"bars_{s}", VERSION, lambda a=a: a)
        return U.disk_cached(p, f"bars_{name}", VERSION, one)

    return c.get(f"px_bars_{name}", lambda: np.asarray(get(), dtype=np.float64))
