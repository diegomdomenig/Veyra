"""Round-2 alphas from the px_stat_arb catalogue (docs/alpha_research/ideas/px_stat_arb.md).

PA1 ``etf_resid_s``: the residual of a stock against its best-fitting sector or industry ETF
(plus SPY) is the P&L of a hedged liquidity provider, so it should revert. Avellaneda & Lee
(2010), the ETF variant. Report: docs/alpha_research/reports/px_stat_arb/PA1.md.

Timing (decision 1): the score of session t uses full daily bars up to d = t - 1 (stocks and
ETFs). The ``__1530`` variants add the partial day t: the stock's ``r_1530`` and the ETF's
15:30 return (``snapshot.etf_series``; only the 33 minute-scope ETFs have one, so those
variants pick ETFs from that set). Every per-day quantity below is written at the score row t
and built from rows <= t - 1 (plus the 15:30 snapshot of t where said).

ETFs are read by security_id (``snapshot.etf_ids``) through ``Ctx.get`` keys
``r2pa1_etf_*``, so the look-ahead test can seed them: ``x`` (log total return), ``dv``
(dollar volume) and ``xvw`` (VWAP-to-VWAP log return) are full-day data of their row;
``x1530`` (close of t-1 to 15:30 of t) is known at 15:30.

Construction (catalogue notation): ``x = ln(1 + ret)``, NaN on ``ret_suspect``; ``xw`` = x
clipped each day to the cross-sectional median +- 5 x 1.4826 x MAD (used only to estimate
coefficients). Every 21 sessions each stock gets ``e*``: the sector/industry ETF with the
highest R^2 of xw on (SPY, ETF) over 126 sessions; an ETF qualifies once it has 252 sessions
of bars and a 63-session median dollar volume above $5M. Daily: OLS of xw on (1, SPY, e*)
over the last 60 sessions; residual e = x - fit; X = cumsum(e) in the window; AR(1) on X
gives m, sigma_eq, half-life; s = (X_last - m) / sigma_eq. Score = -s.

Guards (shared definitions): STALE (a missing bar in the last 5 sessions), YOUNG (fewer than
200 valid returns in 252) and PIN (looks like a pending deal) give NaN. JUMP masking is the
``__exj`` variant.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.panel import companies, company_row

FAMILY = "PX-A"

# --------------------------------------------------------------------------- ETF data

# column 0 is SPY; the rest are the candidate hedges (sector SPDRs, then industry ETFs)
_BROAD = ("SPY", "IWM", "MDY", "QQQ")
_SECTOR = ("XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY", "XLRE", "XLC")
_INDUSTRY = ("XBI", "IBB", "SMH", "KRE", "KBE", "XOP", "OIH", "XHB", "ITB", "XRT", "IYT",
             "XME", "GDX")  # fmt: skip
ETFS = (*_BROAD, *_SECTOR, *_INDUSTRY)
_NO_1530 = ("IYT", "XME")  # not in the minute scope: no 15:30 price
_CAND_ALL = tuple(i for i, k in enumerate(ETFS) if k in _SECTOR + _INDUSTRY)
_CAND_1530 = tuple(i for i in _CAND_ALL if ETFS[i] not in _NO_1530)
_CAND_BROAD = tuple(i for i, k in enumerate(ETFS) if k != "SPY")  # adds IWM, MDY, QQQ
_SPY = 0
QUAL_DV = 5e6

# fixed 2-digit SIC -> sector SPDR map for variant (c): crude on purpose
_SIC_SPDR = {
    **{s: "XLP" for s in (1, 2, 7, 8, 9, 20, 21, 54)},
    **{s: "XLB" for s in (10, 14, 24, 26, 30, 32, 33)},
    **{s: "XLE" for s in (12, 13, 29)},
    **{s: "XLI" for s in (15, 16, 17, 34, 35, 37, 40, 41, 42, 44, 45, 46, 47, 87, 99)},
    **{
        s: "XLY"
        for s in (
            22,
            23,
            25,
            27,
            31,
            39,
            50,
            51,
            52,
            53,
            55,
            56,
            57,
            58,
            59,
            70,
            72,
            75,
            78,
            79,
            82,
        )
    },
    **{s: "XLK" for s in (36, 48, 73)},
    **{s: "XLV" for s in (28, 38, 80)},
    49: "XLU",
    **{s: "XLF" for s in range(60, 68)},
}


def _etf_load(p, c: Ctx) -> dict[str, np.ndarray]:
    """(T, K) arrays of the ETFs in ``ETFS`` on the panel's sessions, from the clean bars by
    security_id: x, dv, xvw (full-day data of their row) and x1530 (15:30 of the row)."""
    import polars as pl

    from veyra.clean import prices
    from veyra.research import snapshot

    ids = snapshot.etf_ids(ETFS)
    missing = [k for k in ETFS if k not in ids]
    if missing:
        raise KeyError(f"ETFs without a security_id: {missing}")
    ser = snapshot.etf_series(p, {k: ids[k] for k in ETFS})
    first = p.dates[0].astype("datetime64[D]").item()
    last = p.dates[-1].astype("datetime64[D]").item()
    sel = pl.Series([ids[k] for k in ETFS], dtype=pl.String).implode()
    bars = (
        prices.scan_research()
        .filter(pl.col("security_id").is_in(sel) & pl.col("date").is_between(first, last))
        .select("security_id", "date", "dollar_volume", "vwap", "close", "ret")
        .collect()
    )
    pos = {d: i for i, d in enumerate(p.dates.astype("datetime64[D]").tolist())}
    T, K = p.T, len(ETFS)
    out = {k: np.full((T, K), np.nan) for k in ("x", "dv", "xvw", "x1530")}
    vr = np.full((T, K), np.nan)  # vwap / close of the row
    for j, k in enumerate(ETFS):
        s = ser[k]
        with np.errstate(invalid="ignore", divide="ignore"):
            out["x"][:, j] = np.log1p(s["ret"])
            out["x1530"][:, j] = np.log1p(s["r_1530"])
        b = bars.filter(pl.col("security_id") == ids[k])
        rows = np.array([pos.get(d, -1) for d in b["date"].to_list()], dtype=np.int64)
        ok = rows >= 0
        out["dv"][rows[ok], j] = (
            b["dollar_volume"].cast(pl.Float64).fill_null(np.nan).to_numpy()[ok]
        )
        with np.errstate(invalid="ignore", divide="ignore"):
            r = (b["vwap"] / b["close"]).cast(pl.Float64).fill_null(np.nan).to_numpy()
        vr[rows[ok], j] = r[ok]
    with np.errstate(invalid="ignore", divide="ignore"):
        # VWAP-to-VWAP: (1 + ret) x (vwap/close)_t / (vwap/close)_{t-1}
        out["xvw"] = out["x"] + np.log(vr) - np.log(ops.delay(vr, 1))
    return out


def _etf(p, c: Ctx, field: str) -> np.ndarray:
    """(T, K) ETF array ``field`` (``x``, ``dv``, ``xvw``, ``x1530``)."""

    def f():
        d = _etf_load(p, c)
        for k, v in d.items():  # keep the siblings too: they are loaded together
            if k != field:
                c._cache.setdefault(f"r2pa1_etf_{k}", v)
        return d[field]

    return c.get(f"r2pa1_etf_{field}", f)


def _qualified(p, c: Ctx) -> np.ndarray:
    """(T, K) bool: the ETF has 252 sessions of bars and a 63-session median dollar volume
    above $5M, through row s."""

    def f():
        x, dv = _etf(p, c, "x"), _etf(p, c, "dv")
        n = ops._rolling_sum(np.isfinite(x).astype(np.float64), 252)
        med = np.full(dv.shape, np.nan)
        for j in range(dv.shape[1]):
            v = dv[:, j]
            for t in range(62, len(v)):
                w = v[t - 62 : t + 1]
                w = w[np.isfinite(w)]
                if len(w) >= 40:
                    med[t, j] = np.median(w)
        return (n >= 252) & (med > QUAL_DV)

    return c.get("r2pa1_qual", f)


# --------------------------------------------------------------------------- stock inputs


def _x(p, c: Ctx, src: str = "x") -> np.ndarray:
    def f():
        r = {"x": p.ret, "vw": p.r_vwap}[src]
        with np.errstate(invalid="ignore"):
            return np.where(p.suspect, np.nan, np.log1p(r))

    return c.get(f"r2pa1_x_{src}", f)


def _winsor(x: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """x clipped each row to median +- 5 x 1.4826 x MAD over the masked names."""
    out = np.full(x.shape, np.nan)
    for t in range(x.shape[0]):
        v = x[t]
        ok = mask[t] & np.isfinite(v)
        if ok.sum() < 20:
            out[t] = v
            continue
        med = np.median(v[ok])
        mad = 1.4826 * np.median(np.abs(v[ok] - med))
        out[t] = np.clip(v, med - 5 * mad, med + 5 * mad)
    return out


def _xw(p, c: Ctx, src: str = "x") -> np.ndarray:
    return c.get(f"r2pa1_xw_{src}", lambda: _winsor(_x(p, c, src), p.member))


def _guards(p, c: Ctx) -> np.ndarray:
    """(T, N) bool at the score row t: STALE, YOUNG or PIN from rows <= t-1."""

    def f():
        fin = np.isfinite(p.ret).astype(np.float64)
        n5 = ops._rolling_sum(fin, 5)
        n252 = ops._rolling_sum(fin, 252)
        bad = (n5 < 5) | (n252 < 200)
        bad |= _pin(p, c)
        return ops.delay(bad.astype(np.float64), 1) != 0

    return c.get("r2pa1_guard", f)


def _pin(p, c: Ctx) -> np.ndarray:
    """(T, N) bool at row s (data through s): the stock looks like a pending deal. A day with
    x >= 0.095 on dollar volume >= 3x its 63-session mean (the catalogue says median; the
    mean before the day is used), then sessions 3-12 after it with volatility below 0.35x the
    126-session volatility before it and |beta to mkt| below 0.3. Flagged from the end of that
    window until the 10-session volatility exceeds 0.7x the pre-jump volatility (at most 250
    sessions after the jump)."""
    x = _x(p, c)
    m = c.mkt
    with np.errstate(invalid="ignore", divide="ignore"):
        dvm = ops.delay(ops.ts_mean(p.dv, 63, 40), 1)
        jump = (x >= 0.095) & (p.dv >= 3 * dvm)
    jump[: c.start_row] = False
    flag = np.zeros(x.shape, dtype=bool)
    T = x.shape[0]
    for s0, i in zip(*np.nonzero(jump), strict=True):
        if s0 < 126 or s0 + 12 >= T:
            continue
        pre = x[s0 - 126 : s0, i]
        pre = pre[np.isfinite(pre)]
        if len(pre) < 60:
            continue
        sd0 = pre.std(ddof=1)
        post = x[s0 + 3 : s0 + 13, i]
        mm = np.log1p(m[s0 + 3 : s0 + 13])
        ok = np.isfinite(post)
        if ok.sum() < 8 or not (post[ok].std(ddof=1) < 0.35 * sd0):
            continue
        vm = mm[ok].var()
        b = np.cov(post[ok], mm[ok], ddof=0)[0, 1] / vm if vm > 0 else 0.0
        if abs(b) >= 0.3:
            continue
        end = min(s0 + 250, T - 1)
        s = s0 + 12
        while s <= end:
            w = x[s - 9 : s + 1, i]
            w = w[np.isfinite(w)]
            if len(w) >= 5 and w.std(ddof=1) > 0.7 * sd0:
                break
            flag[s, i] = True
            s += 1
    return flag


def _jump_recent(p, c: Ctx, k: int = 5) -> np.ndarray:
    """(T, N) bool at the score row t: a JUMP day (|e_mkt| > 4 sigma_e and dollar volume
    above 2.5x its 63-session mean) in sessions t-k .. t-1."""

    def f():
        x = _x(p, c)
        beta = 0.7 * ops.delay(c.beta, 1) + 0.3
        e = x - beta * np.log1p(c.mkt)[:, None]
        sd = ops.delay(ops.ts_std(e, 63, 40), 1)
        dvm = ops.delay(ops.ts_mean(p.dv, 63, 40), 1)
        with np.errstate(invalid="ignore"):
            j = (np.abs(e) > 4 * sd) & (p.dv > 2.5 * dvm)
        n = ops._rolling_sum(j.astype(np.float64), k)
        return ops.delay(n, 1) > 0

    return c.get(f"r2pa1_jump{k}", f)


# --------------------------------------------------------------------------- engine


def _moments(Y, My, f1, F2, W):
    """Masked OLS of each column of Y on (1, f1, F2[:, k]) for every ETF k at once.
    Y (L, n) zero-filled, My (L, n) 0/1, f1 (L,), F2 (L, K) zero-filled, W (L, K) 0/1 row
    validity of (f1, F2[:, k]). Returns (a, b1, b2, r2), each (K, n)."""
    A = W.T  # (K, L)
    A1 = A * f1[None, :]
    A2 = A * F2.T
    n = A @ My
    with np.errstate(invalid="ignore", divide="ignore"):
        ny = np.where(n > 0, n, np.nan)
        my = (A @ Y) / ny
        m1 = (A1 @ My) / ny
        m2 = (A2 @ My) / ny
        c11 = (A1 * f1[None, :]) @ My / ny - m1 * m1
        c22 = (A2 * F2.T) @ My / ny - m2 * m2
        c12 = (A1 * F2.T) @ My / ny - m1 * m2
        c1y = (A1 @ Y) / ny - m1 * my
        c2y = (A2 @ Y) / ny - m2 * my
        cyy = (A @ (Y * Y)) / ny - my * my
        det = c11 * c22 - c12 * c12
        b1 = (c22 * c1y - c12 * c2y) / det
        b2 = (c11 * c2y - c12 * c1y) / det
        a = my - b1 * m1 - b2 * m2
        r2 = (b1 * c1y + b2 * c2y) / cyy
    return a, b1, b2, r2, n


def _assign(p, c: Ctx, cand: tuple[int, ...], src: str = "x", every: int = 21,
            win: int = 126) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """((T, N) int16 ETF column, (T, N) float32 R^2) at the score row t: the candidate with
    the highest R^2 of xw on (SPY, ETF) over the ``win`` sessions ending at the last rebuild
    row r <= t-1 (rebuilds every ``every`` sessions). -1 / NaN where none fits."""
    key = f"r2pa1_assign_{src}_{'-'.join(map(str, cand))}_{every}_{win}"

    def f():
        xw = _xw(p, c, src)
        E = _etf(p, c, "xvw" if src == "vw" else "x")
        q = _qualified(p, c)
        T, N = xw.shape
        out = np.full((T, N), -1, dtype=np.int16)
        r2o = np.full((T, N), np.nan, dtype=np.float32)
        r0 = max(c.start_row - 1, win)
        cand_a = np.array(cand)
        for r in range(r0, T - 1, every):
            nxt = min(r + every, T - 1)
            cols = np.flatnonzero(p.member[r + 1 : nxt + 1].any(axis=0))
            Y = xw[r - win + 1 : r + 1][:, cols]
            My = np.isfinite(Y).astype(np.float64)
            Y = np.where(My > 0, Y, 0.0)
            f1 = E[r - win + 1 : r + 1, _SPY]
            F2 = E[r - win + 1 : r + 1][:, cand_a]
            W = (np.isfinite(F2) & np.isfinite(f1)[:, None]).astype(np.float64)
            W[:, ~q[r, cand_a]] = 0.0
            _, _, _, r2, n = _moments(Y, My, np.nan_to_num(f1), np.nan_to_num(F2), W)
            r2 = np.where((n >= 0.8 * win) & np.isfinite(r2), r2, -np.inf)
            best = np.argmax(r2, axis=0)
            bv = r2[best, np.arange(len(cols))]
            ok = np.isfinite(bv)
            sel = np.where(ok, cand_a[best], -1).astype(np.int16)
            out[r + 1 : nxt + 1, cols] = sel
            r2o[r + 1 : nxt + 1, cols] = np.where(ok, bv, np.nan)
        return np.stack([out.astype(np.float32), r2o])

    a = c.get(key, f)
    return a[0].astype(np.int16), a[1]


def _assign_sic(p, c: Ctx) -> np.ndarray:
    """(T, N) int16 ETF column of the stock's sector SPDR by the fixed SIC map (variant c);
    -1 where unmapped or the SPDR does not qualify on t-1."""

    def f():
        lut = np.full(100, -1, dtype=np.int16)
        for s, k in _SIC_SPDR.items():
            lut[s] = ETFS.index(k)
        sic = np.clip(p.sic2.astype(np.int64), 0, 99)
        a = np.where(p.sic2 >= 0, lut[sic], -1).astype(np.int16)
        q = ops.delay(_qualified(p, c).astype(np.float64), 1) > 0
        qa = np.take_along_axis(q, np.clip(a, 0, None).astype(np.int64), axis=1)
        return np.where((a >= 0) & qa, a, -1).astype(np.float32)

    return c.get("r2pa1_assign_sic", f).astype(np.int16)


def _engine(p, c: Ctx, assign: np.ndarray, L: int = 60, src: str = "x",
            snap: bool = False) -> dict[str, np.ndarray]:  # fmt: skip
    """Per score row t, for primary members with an ETF: the 60-session fit through t-1.
    Returns float32 (T, N) arrays ``s`` (the s-score, not demeaned), ``hl`` (half-life),
    ``z5`` (sum of the last 5 in-window residuals / (sd x sqrt 5)) and, with ``snap``, the
    same two with the partial day t added (``s_p``, ``z5_p``), and ``eo`` at row t: the
    out-of-sample residual of session t-1 under the fit through t-2 (data of row t-1)."""
    x, xw = _x(p, c, src), _xw(p, c, src)
    E = _etf(p, c, "xvw" if src == "vw" else "x")
    Ez = np.nan_to_num(E)
    Ef = np.isfinite(E)
    if snap:
        xp = np.log1p(c.r_1530)
        Ep = _etf(p, c, "x1530")
    T, N = x.shape
    names = ("s", "hl", "z5", "eo", "tri") + (("s_p", "z5_p", "tri_p") if snap else ())
    wt = np.arange(1, L + 1, dtype=np.float64) / L  # linear kernel, newest day weight 1
    wn = np.sqrt((wt * wt).sum())
    out = {k: np.full((T, N), np.nan, dtype=np.float32) for k in names}
    prev = None  # (cols, a, b1, b2, assign) of the previous row's fit
    t0 = max(c.start_row, L + 1)
    sq5 = np.sqrt(5.0)
    for t in range(t0, T):
        d = t - 1
        cols = np.flatnonzero(p.primary[t] & (assign[t] >= 0))
        if len(cols) == 0:
            prev = None
            continue
        k = assign[t, cols].astype(np.int64)
        sl = slice(d - L + 1, d + 1)
        Yw = xw[sl][:, cols]
        My = np.isfinite(Yw).astype(np.float64)
        Yw = np.where(My > 0, Yw, 0.0)
        f1 = E[sl, _SPY]
        W = (Ef[sl] & np.isfinite(f1)[:, None]).astype(np.float64)
        a, b1, b2, _, n = _moments(Yw, My, np.nan_to_num(f1), Ez[sl], W)
        jj = np.arange(len(cols))
        a, b1, b2, n = a[k, jj], b1[k, jj], b2[k, jj], n[k, jj]
        F2 = Ez[sl][:, k]
        Y = x[sl][:, cols]
        e = Y - a[None, :] - b1[None, :] * np.nan_to_num(f1)[:, None] - b2[None, :] * F2
        e = np.where(np.isfinite(e), e, 0.0)
        X = np.cumsum(e, axis=0)
        xp_, xn_ = X[:-1], X[1:]
        with np.errstate(invalid="ignore", divide="ignore"):
            mp_, mn_ = xp_.mean(0), xn_.mean(0)
            vxx = ((xp_ - mp_) ** 2).mean(0)
            bb = ((xp_ - mp_) * (xn_ - mn_)).mean(0) / vxx
            aa = mn_ - bb * mp_
            z = xn_ - aa - bb * xp_
            vz = z.var(0)
            m = aa / (1 - bb)
            seq = np.sqrt(vz / (1 - bb * bb))
            s = (X[-1] - m) / seq
            hl = np.log(2) / -np.log(bb)
            nv = My.sum(0)
            sde = np.sqrt((e * e).sum(0) / np.maximum(nv - 3, 1))
            z5 = e[-5:].sum(0) / (sde * sq5)
            tri = (wt[:, None] * e).sum(0) / (sde * wn)
        valid = (bb > 0) & (bb < 1) & (vz > 0) & (n >= 0.8 * L) & np.isfinite(s)
        out["s"][t, cols] = np.where(valid, s, np.nan)
        out["hl"][t, cols] = np.where(valid, hl, np.nan)
        okn = (n >= 0.8 * L) & (sde > 0)
        out["z5"][t, cols] = np.where(okn, z5, np.nan)
        out["tri"][t, cols] = np.where(okn, tri, np.nan)
        if snap:
            yp = xp[t, cols]
            ep = yp - a - b1 * Ep[t, _SPY] - b2 * Ep[t, k]
            with np.errstate(invalid="ignore", divide="ignore"):
                sp = (X[-1] + ep - m) / seq
                zp = (e[-4:].sum(0) + ep) / (sde * sq5)
                # the window shifted by one day: the partial day t is the newest
                trp = ((wt[:-1, None] * e[1:]).sum(0) + ep) / (sde * wn)
            out["s_p"][t, cols] = np.where(valid, sp, np.nan)
            out["z5_p"][t, cols] = np.where(okn, zp, np.nan)
            out["tri_p"][t, cols] = np.where(okn, trp, np.nan)
        # out-of-sample residual of session d under the fit through d-1
        if prev is not None:
            pc, pa, pb1, pb2, pk = prev
            ed = x[d, pc] - pa - pb1 * E[d, _SPY] - pb2 * E[d, pk]
            out["eo"][t, pc] = ed
        prev = (cols, a, b1, b2, k)
    return out


def _base(p, c: Ctx, which: str, cand=_CAND_ALL, L: int = 60, src: str = "x",
          snap: bool = False, sic: bool = False) -> np.ndarray:  # fmt: skip
    """One output of the engine, cached for the default settings (shared by several
    expressions); other settings are computed on demand and not kept."""
    tag = f"{'sic' if sic else '-'.join(map(str, cand))}_{L}_{src}_{int(snap)}"
    key = f"r2pa1_eng_{tag}"
    cache = L == 60 and src == "x" and not sic and cand in (_CAND_ALL, _CAND_1530)

    def build():
        assign = _assign_sic(p, c) if sic else _assign(p, c, cand, src)[0]
        res = _engine(p, c, assign, L, src, snap)
        return res

    if cache:
        if key + "_s" not in c.cached_keys():
            for k, v in build().items():
                c._cache[f"{key}_{k}"] = v
        return c._cache[f"{key}_{which}"]
    return build()[which]


def _s_hl(p, c: Ctx, cand=_CAND_ALL, L: int = 60, src: str = "x", sic: bool = False):
    """(s, hl) of one engine pass with non-default settings, built once and not kept."""
    assign = _assign_sic(p, c) if sic else _assign(p, c, cand, src)[0]
    res = _engine(p, c, assign, L, src, False)
    return res["s"], res["hl"]


def _finish(p, c: Ctx, s: np.ndarray, hl: np.ndarray | None = None,
            max_hl: float | None = 30.0) -> np.ndarray:  # fmt: skip
    """-s with the half-life cap and the guards, demeaned over the valid universe names and
    winsorised at +-3 robust sd."""
    s = np.asarray(s, dtype=np.float64)
    if hl is not None and max_hl is not None:
        s = np.where(np.asarray(hl) <= max_hl, s, np.nan)
    s = np.where(_guards(p, c) | ~p.primary, np.nan, s)
    with np.errstate(invalid="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        mu = np.nanmean(s, axis=1, keepdims=True)
    return -_wins3(s - mu, p.primary)


def _wins3(s: np.ndarray, mask: np.ndarray) -> np.ndarray:
    out = np.full(s.shape, np.nan)
    for t in range(s.shape[0]):
        v = s[t]
        ok = mask[t] & np.isfinite(v)
        if ok.sum() < 10:
            continue
        med = np.median(v[ok])
        mad = 1.4826 * np.median(np.abs(v[ok] - med))
        if not mad > 0:
            continue
        out[t] = np.where(ok, np.clip(v, med - 3 * mad, med + 3 * mad), np.nan)
    return out


# --------------------------------------------------------------------------- PA1 alphas

_B = "r2_pa1_etf_resid_s"


def _main(p, c, max_hl=30.0):
    return _finish(p, c, _base(p, c, "s"), _base(p, c, "hl"), max_hl)


@alpha(_B, FAMILY, "PA1", "Minus the 60-session OU s-score of the residual against SPY and "
       "the best-fit sector/industry ETF (bars to t-1), half-life <= 30", horizon="1-2w")  # fmt: skip
def pa1_main(p, c):
    return _main(p, c)


@alpha(f"{_B}__hl10", FAMILY, "PA1", "PA1 with the half-life capped at 10 sessions (b)",
       horizon="1w")  # fmt: skip
def pa1_hl10(p, c):
    return _main(p, c, 10.0)


@alpha(f"{_B}__sic", FAMILY, "PA1", "PA1 with SPY plus a sector SPDR from a fixed SIC map "
       "instead of the best fit (c)", horizon="1-2w")  # fmt: skip
def pa1_sic(p, c):
    return _finish(p, c, *_s_hl(p, c, sic=True))


@alpha(f"{_B}__sum5", FAMILY, "PA1", "Minus the last 5 in-window ETF residuals over "
       "sd x sqrt 5, no OU fit (d)", horizon="1w")  # fmt: skip
def pa1_sum5(p, c):
    return _finish(p, c, _base(p, c, "z5"), None)


@alpha(f"{_B}__vw", FAMILY, "PA1", "PA1 on VWAP-to-VWAP returns of stocks and ETFs (e)",
       horizon="1-2w")  # fmt: skip
def pa1_vw(p, c):
    return _finish(p, c, *_s_hl(p, c, src="vw"))


@alpha(f"{_B}__1530", FAMILY, "PA1", "PA1 with the partial day t (15:30 stock and ETF "
       "returns) added to the cumulative residual; ETFs with a 15:30 price", horizon="1w")  # fmt: skip
def pa1_1530(p, c):
    return _finish(p, c, _base(p, c, "s_p", _CAND_1530, snap=True),
                   _base(p, c, "hl", _CAND_1530, snap=True))  # fmt: skip


@alpha(f"{_B}__sum5_1530", FAMILY, "PA1", "Minus the 4 last full-day ETF residuals plus "
       "the residual to 15:30 of t, over sd x sqrt 5", horizon="days")  # fmt: skip
def pa1_sum5_1530(p, c):
    return _finish(p, c, _base(p, c, "z5_p", _CAND_1530, snap=True), None)


@alpha(f"{_B}__exj", FAMILY, "PA1", "PA1 with no position for 5 sessions after a JUMP "
       "day ([exJ])", horizon="1-2w", gated=True)  # fmt: skip
def pa1_exj(p, c):
    return ops.gate(_main(p, c), ~_jump_recent(p, c))


@alpha(f"{_B}__r2hi", FAMILY, "PA1", "PA1 only where the best-fit (SPY, ETF) R^2 is above "
       "0.4: names an ETF can really hedge", horizon="1-2w", gated=True)  # fmt: skip
def pa1_r2hi(p, c):
    r2 = _assign(p, c, _CAND_ALL)[1]
    return ops.gate(_main(p, c), r2 > 0.4)


@alpha(f"{_B}__oos", FAMILY, "PA1", "OU s-score (60 sessions) of the out-of-sample hedged "
       "residual: each day's residual under coefficients fitted the day before",
       horizon="1-2w")  # fmt: skip
def pa1_oos(p, c):
    from veyra.research.relations import ou_sscore

    eo = _base(p, c, "eo").astype(np.float64)  # data of row t-1, already at row t
    s, hl = ou_sscore(eo, 60, 30.0)
    return _finish(p, c, s, None)


@alpha(f"{_B}__oos_sum5", FAMILY, "PA1", "Minus the 5-session sum of out-of-sample hedged "
       "residuals over their 63-session sd x sqrt 5", horizon="1w")  # fmt: skip
def pa1_oos_sum5(p, c):
    eo = _base(p, c, "eo").astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        z = ops.ts_sum(eo, 5, 4) / (ops.ts_std(eo, 63, 40) * np.sqrt(5.0))
    return _finish(p, c, z, None)


def _hysteresis(s: np.ndarray, enter: float, leave: float) -> np.ndarray:
    """(T, N) bool: in once |s| > enter, out once |s| < leave or s is NaN or flips side."""
    T, N = s.shape
    state = np.zeros(N, dtype=np.int8)
    out = np.zeros((T, N), dtype=bool)
    for t in range(T):
        v = s[t]
        fin = np.isfinite(v)
        new = np.where(v > enter, 1, np.where(v < -enter, -1, 0)).astype(np.int8)
        keep = fin & (state != 0) & (state * v > leave)
        state = np.where(keep, state, new)
        state[~fin] = 0
        out[t] = state != 0
    return out


@alpha(f"{_B}__tails", FAMILY, "PA1", "PA1 traded as Avellaneda-Lee bands: in when |s| > "
       "1.25, out when |s| < 0.5", horizon="1-2w", gated=True)  # fmt: skip
def pa1_tails(p, c):
    sc = _main(p, c)  # = -s, winsorised
    return ops.gate(sc, _hysteresis(-sc, 1.25, 0.5))


def _pca_ctrl(p, c: Ctx) -> np.ndarray:
    """The library's PCA s-score (``statarb.pca_s``: 15 PCs, 60-session OU fit) on bars to
    t-1: the old engine PA1 is meant to beat, at the round-2 timing."""

    def f():
        from veyra.research.alphas.statarb import _sscores

        return ops.delay(-_sscores(p, c, p.ret, "pca_ret")["s"], 1)

    return c.get("r2pa1_pca_ctrl", f)


@alpha("r2_pa1_pca_s_ctrl", FAMILY, "PA1", "Control: the library's PCA s-score (pca_s) on "
       "bars to t-1, with the PA1 guards", horizon="1-2w")  # fmt: skip
def pa1_pca_ctrl(p, c):
    return _finish(p, c, -_pca_ctrl(p, c), None)


@alpha(f"{_B}__xpca", FAMILY, "PA1", "PA1 main minus its cross-sectional projection on the "
       "PCA s-score (bars to t-1): what the ETF residual adds to pca_s", horizon="1-2w")  # fmt: skip
def pa1_xpca(p, c):
    from veyra.research.relations import cs_resid

    m = _main(p, c)
    return cs_resid(m, [_pca_ctrl(p, c)], p.primary)


@alpha(f"{_B}__w30", FAMILY, "PA1", "PA1 with a 30-session fit and OU window (plateau "
       "check)", horizon="1w")  # fmt: skip
def pa1_w30(p, c):
    return _finish(p, c, *_s_hl(p, c, L=30))


@alpha(f"{_B}__w120", FAMILY, "PA1", "PA1 with a 120-session fit and OU window (plateau "
       "check)", horizon="2-4w")  # fmt: skip
def pa1_w120(p, c):
    return _finish(p, c, *_s_hl(p, c, L=120))


@alpha(f"{_B}__broad", FAMILY, "PA1", "PA1 with IWM, MDY and QQQ also allowed as the best-fit "
       "ETF (size and growth hedges for small caps)", horizon="1-2w")  # fmt: skip
def pa1_broad(p, c):
    return _finish(p, c, *_s_hl(p, c, _CAND_BROAD))


@alpha(f"{_B}__tri", FAMILY, "PA1", "Minus the linearly weighted sum of the 60 in-window "
       "ETF residuals (newest weight 1, oldest 1/60) over sd: the kernel the in-sample "
       "s-score approximates, without the OU fit", horizon="1-2w")  # fmt: skip
def pa1_tri(p, c):
    return _finish(p, c, _base(p, c, "tri"), None)


@alpha(f"{_B}__tri_1530", FAMILY, "PA1", "__tri with the window moved to end at 15:30 of t "
       "(partial-day residual as the newest day)", horizon="1-2w")  # fmt: skip
def pa1_tri_1530(p, c):
    return _finish(p, c, _base(p, c, "tri_p", _CAND_1530, snap=True), None)


def _dispersion(p, c: Ctx) -> np.ndarray:
    """(T,) PA83 conditioner (its ``e^mkt`` variant) at the score row t: the cross-sectional
    sd over the universe of the demeaned log return (1st/99th percentile winsorised), EWMA
    half-life 5, over its 252-session median, in logs; data through t-1."""

    def f():
        x = _x(p, c)
        d = np.full(p.T, np.nan)
        for t in range(max(c.start_row - 300, 0), p.T):
            v = x[t, p.primary[t] & np.isfinite(x[t])]
            if len(v) < 20:
                continue
            v = v - np.median(v)
            lo, hi = np.percentile(v, [1, 99])
            d[t] = np.clip(v, lo, hi).std()
        e = ops.ewm(d[:, None], 5)[:, 0]
        med = np.full(p.T, np.nan)
        for t in range(p.T):
            w = e[max(0, t - 251) : t + 1]
            if np.isfinite(w).sum() >= 126:
                med[t] = np.nanmedian(w)
        with np.errstate(invalid="ignore", divide="ignore"):
            cond = np.log(e / med)
        return ops.delay(cond[:, None], 1)[:, 0]

    return c.get("r2pa1_disp", f)


@alpha(f"{_B}__disp", FAMILY, "PA1", "PA1 traded only on sessions when residual dispersion "
       "(PA83, EWMA 5 over its 252-session median) is above its norm; flat otherwise",
       horizon="1-2w", gated=True)  # fmt: skip
def pa1_disp(p, c):
    on = (_dispersion(p, c) > 0)[:, None]
    return ops.gate(_main(p, c), np.broadcast_to(on, (p.T, p.N)))


@alpha(f"{_B}__pcablend", FAMILY, "PA1", "Equal blend of the ranks of PA1 (ETF hedge) and the "
       "PCA s-score control (bars to t-1): two residual engines whose P&Ls correlate ~0.6",
       horizon="1-2w")  # fmt: skip
def pa1_pcablend(p, c):
    a = ops.cs_rank(_main(p, c), p.primary)
    b = ops.cs_rank(_finish(p, c, -_pca_ctrl(p, c), None), p.primary)  # = r2_pa1_pca_s_ctrl
    return np.where(np.isfinite(a) & np.isfinite(b), 0.5 * (a + b), np.nan)


# --------------------------------------------------------------------------- PA3
#
# PA3 ``voltime_resid_s``: residuals measured in trading time (Avellaneda & Lee 2010, the
# volume-adjusted returns). A residual move on heavy volume is more likely information, the
# same move on light volume pressure from a small imbalance; scaling each day's return by
# min(Vbar / dv, cap), with Vbar the mean dollar volume of the 10 sessions before the day,
# shrinks heavy days and stretches light ones. Report:
# docs/alpha_research/reports/px_stat_arb/PA3.md.
#
# Timing: the score of session t uses full daily bars (returns and dollar volume) through
# d = t - 1. Engine: every 21 sessions the top 15 eigenportfolios of the 252-session
# correlation matrix of xw (as ``pca.scores``, but frozen between rebuilds, where pca_s
# rebuilds every session); each score row regresses the stock's last 60 (weighted) returns
# on (1, factor returns) and fits the OU model to the cumulative residual, as ``pca.scores``
# (valid when 0 < b < 1 and kappa > 252 / 30). Several weightings of the returns share one
# pass. The PA1 guards (STALE, YOUNG, PIN) and ``_finish`` apply.

_C = "r2_pa3_voltime_resid_s"
_PA3_L = 60
_PA3_K = 15
_PA3_EVERY = 21
# (name, ratio lookback, weight of a day from its volume ratio r = dv / Vbar)
_PA3_W = {
    "none": (10, lambda r: np.ones_like(r)),
    "vt3": (10, lambda r: np.minimum(1.0 / r, 3.0)),  # the catalogue's trading time
    "vt2": (10, lambda r: np.minimum(1.0 / r, 2.0)),
    "vt5": (10, lambda r: np.minimum(1.0 / r, 5.0)),
    "vt3_21": (21, lambda r: np.minimum(1.0 / r, 3.0)),
    "inv3": (10, lambda r: np.minimum(r, 3.0)),  # the mirror: heavy days count more
    "sqrt": (10, lambda r: np.clip(r**-0.5, 1 / 3, 3.0)),
    "isqrt": (10, lambda r: np.clip(r**0.5, 1 / 3, 3.0)),
    # added after the first batch (the exponent plateau, and volume net of the market's)
    "p25": (10, lambda r: np.clip(r**-0.25, 1 / 3, 3.0)),
    "p75": (10, lambda r: np.clip(r**-0.75, 1 / 3, 3.0)),
    "sqrt_i": ("10i", lambda r: np.clip(r**-0.5, 1 / 3, 3.0)),
}
_PA3_TRI = ("none", "vt3", "inv3", "sqrt")  # weightings that also get the linear kernel
_PA3_RS = ("vt3", "sqrt")  # weightings also applied to the plain residual, after the fit


def _vratio(p, c: Ctx, nbar: int = 10) -> np.ndarray:
    """(T, N) at row s (data through s): dollar volume of s over its mean over the ``nbar``
    sessions ending s - 1; NaN where either is missing."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            vb = ops.delay(ops.ts_mean(p.dv, nbar, max(nbar // 2, 3)), 1)
            r = p.dv / vb
        return np.where(np.isfinite(r) & (vb > 0), r, np.nan)

    return c.get(f"r2pa3_vr{nbar}", f)


def _vratio_key(p, c: Ctx, key) -> np.ndarray:
    """``_vratio`` for an int key; for ``"10i"`` the 10-session ratio over its cross-sectional
    median over the universe that day (the stock's volume surprise net of the market's)."""
    if not isinstance(key, str):
        return _vratio(p, c, key)

    def f():
        r = _vratio(p, c, int(key[:-1]))
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(np.where(p.primary, r, np.nan), axis=1, keepdims=True)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(med > 0, r / med, np.nan)

    return c.get(f"r2pa3_vr{key}", f)


def _pa3_weight(kind: str, r: np.ndarray) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        w = _PA3_W[kind][1](r)
    return np.where(np.isfinite(w), w, 1.0)


def _pa3_ou(E: np.ndarray, okn: np.ndarray) -> np.ndarray:
    """OU s-score of the cumulative residual columns of E, as ``pca.scores`` (valid when
    0 < b < 1 and kappa > 252 / 30, m centred over the valid names); NaN where invalid."""
    Xc = np.cumsum(E, 0)
    xp_, xn_ = Xc[:-1], Xc[1:]
    with np.errstate(invalid="ignore", divide="ignore"):
        mp_, mn_ = xp_.mean(0), xn_.mean(0)
        b = ((xp_ - mp_) * (xn_ - mn_)).sum(0) / ((xp_ - mp_) ** 2).sum(0)
        a = mn_ - b * mp_
        vz = (xn_ - a - b * xp_).var(0)
        valid = okn & (b > 0) & (b < 1) & (-np.log(b) * 252 > 252 / 30) & (vz > 0)
        m = np.where(valid, a / (1 - b), 0.0)
        mc = m - (m[valid].mean() if valid.any() else 0.0)
        s = (Xc[-1] - mc) / np.sqrt(vz / (1 - b * b))
    return np.where(valid, s, np.nan)


def _pa3_engine(p, c: Ctx) -> dict[str, np.ndarray]:
    """One pass of the frozen-eigenportfolio engine; float32 (T, N) outputs at the score row
    t: ``s_<w>`` (OU s-score of the weighted returns' residual, not demeaned across names),
    ``tri_<w>`` (linearly weighted in-window residual sum / sd, PA1's ``__tri`` kernel),
    ``trihi`` / ``trilo`` (the unweighted residual's centred linear kernel over heavy-volume
    days, r > 1, and light days), ``z5_vt3`` (the last 5 trading-time residuals / sd sqrt 5)
    ``elast`` (the unweighted residual of session t - 1 under the fit through t - 1) and
    ``srs_<w>`` (OU s-score of the plain residual weighted after the fit)."""
    keys = [f"s_{k}" for k in _PA3_W] + [f"tri_{k}" for k in _PA3_TRI]
    keys += ["trihi", "trilo", "z5_vt3", "elast"] + [f"srs_{k}" for k in _PA3_RS]

    def build():
        x, xw = _x(p, c), _xw(p, c)
        rat = {n: _vratio_key(p, c, n) for n in {v[0] for v in _PA3_W.values()}}
        T, N = x.shape
        L, K = _PA3_L, _PA3_K
        out = {k: np.full((T, N), np.nan, dtype=np.float32) for k in keys}
        wt = np.arange(1, L + 1, dtype=np.float64) / L
        wn = np.sqrt((wt * wt).sum())
        wc = wt - wt.mean()
        wcn = np.sqrt((wc * wc).sum())
        t0 = max(c.start_row, 252 + 1)
        first_r = 251 + ((max(t0 - 1 - 251, 0)) // _PA3_EVERY) * _PA3_EVERY
        Q = qcols = None
        nxt_r = first_r
        for t in range(t0, T):
            d = t - 1
            while nxt_r <= d:  # rebuild the eigenportfolios on rows nxt_r - 251 .. nxt_r
                r = nxt_r
                nxt_r += _PA3_EVERY
                R = xw[r - 251 : r + 1]
                okc = p.primary[r] & (np.isfinite(R).sum(0) >= 200)
                qc = np.flatnonzero(okc)
                if len(qc) < 20:
                    Q = qcols = None
                    continue
                Rm = R[:, qc]
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", RuntimeWarning)
                    mu = np.nanmean(Rm, 0)
                    sd = np.sqrt(np.nanmean((Rm - mu) ** 2, 0))
                sd = np.where(sd > 0, sd, 1.0)
                Z = np.where(np.isfinite(Rm), (Rm - mu) / sd, 0.0)
                k = min(K, len(qc) - 1)
                _, _, Vt = np.linalg.svd(Z / np.sqrt(251), full_matrices=False)
                Q, qcols = Vt[:k] / sd, qc
            if Q is None:
                continue
            cols = np.flatnonzero(p.primary[t])
            if len(cols) == 0:
                continue
            sl = slice(d - L + 1, d + 1)
            F = np.nan_to_num(xw[sl][:, qcols]) @ Q.T  # (L, k) factor returns
            A = np.column_stack([np.ones(L), F])
            P = np.linalg.pinv(A)
            X0 = x[sl][:, cols]
            M = np.isfinite(X0)
            nv = M.sum(0)
            okn = nv >= 0.8 * L
            X0 = np.where(M, X0, 0.0)
            dof = np.maximum(nv - A.shape[1], 1)
            for kind, (nb, _) in _PA3_W.items():
                rr = rat[nb][sl][:, cols]
                Y = X0 if kind == "none" else X0 * _pa3_weight(kind, rr)
                E = Y - A @ (P @ Y)
                Xc = np.cumsum(E, 0)
                xp_, xn_ = Xc[:-1], Xc[1:]
                with np.errstate(invalid="ignore", divide="ignore"):
                    mp_, mn_ = xp_.mean(0), xn_.mean(0)
                    sxx = ((xp_ - mp_) ** 2).sum(0)
                    b = ((xp_ - mp_) * (xn_ - mn_)).sum(0) / sxx
                    a = mn_ - b * mp_
                    vz = (xn_ - a - b * xp_).var(0)
                    kappa = -np.log(b) * 252
                    valid = okn & (b > 0) & (b < 1) & (kappa > 252 / 30) & (vz > 0)
                    m = np.where(valid, a / (1 - b), 0.0)
                    seq = np.sqrt(vz / (1 - b * b))
                    mc = m - (m[valid].mean() if valid.any() else 0.0)
                    s = (Xc[-1] - mc) / seq
                    sde = np.sqrt((E * E).sum(0) / dof)
                out[f"s_{kind}"][t, cols] = np.where(valid, s, np.nan)
                okd = okn & (sde > 0)
                with np.errstate(invalid="ignore", divide="ignore"):
                    if kind in _PA3_TRI:
                        tri = (wt[:, None] * E).sum(0) / (sde * wn)
                        out[f"tri_{kind}"][t, cols] = np.where(okd, tri, np.nan)
                    if kind == "vt3":
                        z5 = E[-5:].sum(0) / (sde * np.sqrt(5.0))
                        out["z5_vt3"][t, cols] = np.where(okd, z5, np.nan)
                    if kind == "none":
                        hi = rat[10][sl][:, cols] > 1
                        den = sde * wcn
                        th = (wc[:, None] * E * hi).sum(0) / den
                        tl = (wc[:, None] * E * ~hi).sum(0) / den
                        out["trihi"][t, cols] = np.where(okd, th, np.nan)
                        out["trilo"][t, cols] = np.where(okd, tl, np.nan)
                        el = np.where(M[-1], E[-1], np.nan)
                        out["elast"][t, cols] = np.where(okn, el, np.nan)
                if kind == "none":  # the plain residual, then measured in trading time
                    for kr in _PA3_RS:
                        Er = E * _pa3_weight(kr, rat[_PA3_W[kr][0]][sl][:, cols])
                        out[f"srs_{kr}"][t, cols] = _pa3_ou(Er, okn)
        return out

    if f"r2pa3_eng_{keys[0]}" not in c.cached_keys():
        for k, v in build().items():
            c._cache[f"r2pa3_eng_{k}"] = v
    return {k: c._cache[f"r2pa3_eng_{k}"] for k in keys}


def _pa3(p, c: Ctx, key: str) -> np.ndarray:
    return _pa3_engine(p, c)[key]


def _ctri(e: np.ndarray, L: int = 60) -> np.ndarray:
    """Centred linear kernel over rows t-L+1 .. t of a daily series (newest weight +1/2,
    oldest -1/2, so a constant drift scores 0) over sd x norm; NaN days count as 0; needs
    0.8 L finite days."""
    wt = np.arange(1, L + 1, dtype=np.float64) / L
    wc = wt - wt.mean()
    wcn = np.sqrt((wc * wc).sum())
    T, N = e.shape
    out = np.full((T, N), np.nan)
    fin = np.isfinite(e)
    e0 = np.where(fin, e, 0.0)
    for t in range(L - 1, T):
        w = e0[t - L + 1 : t + 1]
        n = fin[t - L + 1 : t + 1].sum(0)
        with np.errstate(invalid="ignore", divide="ignore"):
            mu = w.sum(0) / n
            sd = np.sqrt(((w - mu) ** 2 * fin[t - L + 1 : t + 1]).sum(0) / np.maximum(n - 1, 1))
            v = (wc[:, None] * w).sum(0) / (sd * wcn)
        out[t] = np.where((n >= 0.8 * L) & (sd > 0), v, np.nan)
    return out


def _vclock(e: np.ndarray, v: np.ndarray, H: float) -> np.ndarray:
    """S_t = 0.5 ** (v_t / H) x S_{t-1} + e_t down each column: an exponential memory whose
    clock runs with ``v`` (v = 1: a calendar half-life of H rows). NaN e adds nothing; NaN v
    counts as 1."""
    T, N = e.shape
    out = np.full((T, N), np.nan)
    S = np.zeros(N)
    seen = np.zeros(N, dtype=bool)
    for t in range(T):
        vt = np.where(np.isfinite(v[t]), v[t], 1.0)
        S = S * 0.5 ** (vt / H)
        ok = np.isfinite(e[t])
        S = np.where(ok, S + e[t], S)
        seen |= ok
        out[t] = np.where(seen, S, np.nan)
    return out


# ---- the catalogue's form and its weightings (OU s-score on the frozen-PCA engine)


@alpha(_C, FAMILY, "PA3", "Minus the 60-session OU s-score of the PCA residual (15 frozen "
       "eigenportfolios, rebuilt every 21 sessions) of returns in trading time, x min(Vbar10 "
       "/ dv, 3); bars to t-1", horizon="1-2w")  # fmt: skip
def pa3_main(p, c):
    return _finish(p, c, _pa3(p, c, "s_vt3"), None)


@alpha(f"{_C}__pca0", FAMILY, "PA3", "Control: the same frozen-PCA OU s-score on plain "
       "returns (no volume weighting)", horizon="1-2w")  # fmt: skip
def pa3_pca0(p, c):
    return _finish(p, c, _pa3(p, c, "s_none"), None)


@alpha(f"{_C}__cap2", FAMILY, "PA3", "PA3 with the trading-time weight capped at 2",
       horizon="1-2w")  # fmt: skip
def pa3_cap2(p, c):
    return _finish(p, c, _pa3(p, c, "s_vt2"), None)


@alpha(f"{_C}__cap5", FAMILY, "PA3", "PA3 with the trading-time weight capped at 5",
       horizon="1-2w")  # fmt: skip
def pa3_cap5(p, c):
    return _finish(p, c, _pa3(p, c, "s_vt5"), None)


@alpha(f"{_C}__v21", FAMILY, "PA3", "PA3 with Vbar over 21 sessions instead of 10",
       horizon="1-2w")  # fmt: skip
def pa3_v21(p, c):
    return _finish(p, c, _pa3(p, c, "s_vt3_21"), None)


@alpha(f"{_C}__inv", FAMILY, "PA3", "Mirror of PA3: returns x min(dv / Vbar10, 3), heavy "
       "days count more (high-volume moves revert more, PS3)", horizon="1-2w")  # fmt: skip
def pa3_inv(p, c):
    return _finish(p, c, _pa3(p, c, "s_inv3"), None)


@alpha(f"{_C}__sqrt", FAMILY, "PA3", "PA3 with the weight (Vbar / dv)^0.5, clipped to "
       "[1/3, 3]: half-strength trading time", horizon="1-2w")  # fmt: skip
def pa3_sqrt(p, c):
    return _finish(p, c, _pa3(p, c, "s_sqrt"), None)


@alpha(f"{_C}__isqrt", FAMILY, "PA3", "Mirror at half strength: weight (dv / Vbar)^0.5, "
       "clipped to [1/3, 3]", horizon="1-2w")  # fmt: skip
def pa3_isqrt(p, c):
    return _finish(p, c, _pa3(p, c, "s_isqrt"), None)


# ---- the linear kernel PA1 found under the in-sample s-score


@alpha(f"{_C}__tri", FAMILY, "PA3", "Minus the linearly weighted (newest 1, oldest 1/60) "
       "in-window PCA residual sum of trading-time returns over sd, no OU fit",
       horizon="1-2w")  # fmt: skip
def pa3_tri(p, c):
    return _finish(p, c, _pa3(p, c, "tri_vt3"), None)


@alpha(f"{_C}__tri0", FAMILY, "PA3", "Control for __tri: the same kernel on plain returns",
       horizon="1-2w")  # fmt: skip
def pa3_tri0(p, c):
    return _finish(p, c, _pa3(p, c, "tri_none"), None)


@alpha(f"{_C}__tri_inv", FAMILY, "PA3", "The __tri kernel on returns x min(dv / Vbar10, 3) "
       "(heavy days count more)", horizon="1-2w")  # fmt: skip
def pa3_tri_inv(p, c):
    return _finish(p, c, _pa3(p, c, "tri_inv3"), None)


@alpha(f"{_C}__tri_hi", FAMILY, "PA3", "The centred linear kernel of the plain PCA residual "
       "over heavy-volume days only (dv above its 10-session mean): do heavy moves revert?",
       horizon="1-2w")  # fmt: skip
def pa3_tri_hi(p, c):
    return _finish(p, c, _pa3(p, c, "trihi"), None)


@alpha(f"{_C}__tri_lo", FAMILY, "PA3", "The same over light-volume days only (dv at or below "
       "its 10-session mean): do light moves revert?", horizon="1-2w")  # fmt: skip
def pa3_tri_lo(p, c):
    return _finish(p, c, _pa3(p, c, "trilo"), None)


@alpha(f"{_C}__sum5", FAMILY, "PA3", "Minus the last 5 in-window trading-time PCA residuals "
       "over sd x sqrt 5 (catalogue variant: 5-session sum, no OU)", horizon="1w")  # fmt: skip
def pa3_sum5(p, c):
    return _finish(p, c, _pa3(p, c, "z5_vt3"), None)


# ---- trading time as the clock of the memory, not the size of the move


def _vclock_score(p, c: Ctx, clock: bool, H: float = 10.0) -> np.ndarray:
    e = _pa3(p, c, "elast").astype(np.float64)  # residual of t-1, at row t
    v = ops.delay(np.clip(_vratio(p, c, 10), 1 / 3, 3.0), 1) if clock else np.ones(e.shape)
    S = _vclock(e, v, H)
    with np.errstate(invalid="ignore", divide="ignore"):
        return S / ops.ts_std(e, 63, 40)


@alpha(f"{_C}__vclock", FAMILY, "PA3", "Minus an exponential memory of the daily PCA residual "
       "whose clock runs in volume: each session decays it by 0.5^(r / 10), r = dv / Vbar10 "
       "clipped to [1/3, 3] (heavy trading absorbs the pressure faster); over the residual "
       "sd", horizon="1-2w")  # fmt: skip
def pa3_vclock(p, c):
    return _finish(p, c, _vclock_score(p, c, True), None)


@alpha(f"{_C}__cal", FAMILY, "PA3", "Control for __vclock: the same memory on a calendar "
       "clock (half-life 10 sessions)", horizon="1-2w")  # fmt: skip
def pa3_cal(p, c):
    return _finish(p, c, _vclock_score(p, c, False), None)


# ---- the ETF residual (PA1's out-of-sample hedge residual) in trading time


def _etf_e(p, c: Ctx, kind: str) -> np.ndarray:
    """PA1's out-of-sample ETF residual of t-1 (at row t), x the weight of day t-1."""
    eo = _base(p, c, "eo").astype(np.float64)
    nb = _PA3_W[kind][0]
    w = _pa3_weight(kind, ops.delay(_vratio(p, c, nb), 1))
    return eo * w


@alpha(f"{_C}__etf_tri0", FAMILY, "PA3", "Minus the centred linear 60-session kernel of "
       "PA1's out-of-sample ETF residual over sd (control, no volume)", horizon="1-2w")  # fmt: skip
def pa3_etf_tri0(p, c):
    return _finish(p, c, _ctri(_etf_e(p, c, "none")), None)


@alpha(f"{_C}__etf_tri", FAMILY, "PA3", "__etf_tri0 on the ETF residual in trading time "
       "(x min(Vbar10 / dv, 3))", horizon="1-2w")  # fmt: skip
def pa3_etf_tri(p, c):
    return _finish(p, c, _ctri(_etf_e(p, c, "vt3")), None)


@alpha(f"{_C}__etf_tri_inv", FAMILY, "PA3", "__etf_tri0 on the ETF residual x min(dv / "
       "Vbar10, 3) (heavy days count more)", horizon="1-2w")  # fmt: skip
def pa3_etf_tri_inv(p, c):
    return _finish(p, c, _ctri(_etf_e(p, c, "inv3")), None)


@alpha(f"{_C}__etf_s", FAMILY, "PA3", "OU s-score (60 sessions, half-life <= 30) of PA1's "
       "out-of-sample ETF residual in trading time: PA1 __oos with the volume clock",
       horizon="1-2w")  # fmt: skip
def pa3_etf_s(p, c):
    from veyra.research.relations import ou_sscore

    s, _ = ou_sscore(_etf_e(p, c, "vt3"), 60, 30.0)
    return _finish(p, c, s, None)


# ---- second batch: the exponent plateau, where the weight is applied, and conditioning
# (diagnosis: weight (Vbar / dv)^0.5 beats both the catalogue's cap-3 form and no weight)


@alpha(f"{_C}__p25", FAMILY, "PA3", "PA3 with the weight (Vbar / dv)^0.25, clipped to "
       "[1/3, 3] (exponent plateau)", horizon="1-2w")  # fmt: skip
def pa3_p25(p, c):
    return _finish(p, c, _pa3(p, c, "s_p25"), None)


@alpha(f"{_C}__p75", FAMILY, "PA3", "PA3 with the weight (Vbar / dv)^0.75, clipped to "
       "[1/3, 3] (exponent plateau)", horizon="1-2w")  # fmt: skip
def pa3_p75(p, c):
    return _finish(p, c, _pa3(p, c, "s_p75"), None)


@alpha(f"{_C}__tri_sqrt", FAMILY, "PA3", "The __tri kernel on returns x (Vbar / dv)^0.5 "
       "clipped to [1/3, 3]", horizon="1-2w")  # fmt: skip
def pa3_tri_sqrt(p, c):
    return _finish(p, c, _pa3(p, c, "tri_sqrt"), None)


@alpha(f"{_C}__sqrt_idio", FAMILY, "PA3", "__sqrt with the volume ratio net of the market's: "
       "dv / Vbar10 over its cross-sectional median that day", horizon="1-2w")  # fmt: skip
def pa3_sqrt_idio(p, c):
    return _finish(p, c, _pa3(p, c, "s_sqrt_i"), None)


@alpha(f"{_C}__sqrt_rs", FAMILY, "PA3", "The plain PCA residual, then each day x (Vbar / "
       "dv)^0.5 before the OU fit (residual measured in trading time, not the return)",
       horizon="1-2w")  # fmt: skip
def pa3_sqrt_rs(p, c):
    return _finish(p, c, _pa3(p, c, "srs_sqrt"), None)


@alpha(f"{_C}__rs", FAMILY, "PA3", "The plain PCA residual, then each day x min(Vbar / dv, "
       "3) before the OU fit", horizon="1-2w")  # fmt: skip
def pa3_rs(p, c):
    return _finish(p, c, _pa3(p, c, "srs_vt3"), None)


@alpha(f"{_C}__sqrt_exj", FAMILY, "PA3", "__sqrt with no position for 5 sessions after a JUMP "
       "day ([exJ])", horizon="1-2w", gated=True)  # fmt: skip
def pa3_sqrt_exj(p, c):
    return ops.gate(_finish(p, c, _pa3(p, c, "s_sqrt"), None), ~_jump_recent(p, c))


@alpha(f"{_C}__sqrt_disp", FAMILY, "PA3", "__sqrt traded only after sessions of above-norm "
       "residual dispersion (PA83, as PA1 __disp); flat otherwise", horizon="1-2w",
       gated=True)  # fmt: skip
def pa3_sqrt_disp(p, c):
    on = (_dispersion(p, c) > 0)[:, None]
    sc = _finish(p, c, _pa3(p, c, "s_sqrt"), None)
    return ops.gate(sc, np.broadcast_to(on, (p.T, p.N)))


@alpha(f"{_C}__sqrt_vs", FAMILY, "PA3", "__sqrt sized by risk (scale vol)", horizon="1-2w",
       scale="vol")  # fmt: skip
def pa3_sqrt_vs(p, c):
    return _finish(p, c, _pa3(p, c, "s_sqrt"), None)


@alpha(f"{_C}__cal_sqrt", FAMILY, "PA3", "__cal (EWMA half-life 10 of the daily PCA residual "
       "over sd) with each day's residual x (Vbar / dv)^0.5", horizon="1-2w")  # fmt: skip
def pa3_cal_sqrt(p, c):
    e = _pa3(p, c, "elast").astype(np.float64)
    e = e * _pa3_weight("sqrt", ops.delay(_vratio(p, c, 10), 1))
    S = _vclock(e, np.ones(e.shape), 10.0)
    with np.errstate(invalid="ignore", divide="ignore"):
        return _finish(p, c, S / ops.ts_std(e, 63, 40), None)


# ---- third reading: which way the clock should run depends on the regime
# (diagnosis: trading time wins 2013-2015, the calm years; the mirror wins 2012 and
# 2019-2020; PS3 found heavy-volume moves revert more. Test: the catalogue's clock after calm
# sessions, the mirror after high residual dispersion, PA83 as in PA1 __disp)


def _dflip(p, c: Ctx, calm: str, hot: str) -> np.ndarray:
    hi = (_dispersion(p, c) > 0)[:, None]
    a = _finish(p, c, _pa3(p, c, calm), None)
    b = _finish(p, c, _pa3(p, c, hot), None)
    return np.where(hi, b, a)


@alpha(f"{_C}__dflip", FAMILY, "PA3", "PA3 (trading time, cap 3) after calm sessions, its "
       "mirror (heavy days count more) after above-norm residual dispersion (PA83)",
       horizon="1-2w")  # fmt: skip
def pa3_dflip(p, c):
    return _dflip(p, c, "s_vt3", "s_inv3")


@alpha(f"{_C}__dflip_sqrt", FAMILY, "PA3", "__dflip at half strength: (Vbar / dv)^0.5 after "
       "calm sessions, (dv / Vbar)^0.5 after high dispersion", horizon="1-2w")  # fmt: skip
def pa3_dflip_sqrt(p, c):
    return _dflip(p, c, "s_sqrt", "s_isqrt")


@alpha(f"{_C}__dflip_rev", FAMILY, "PA3", "Control for __dflip: the opposite assignment "
       "(mirror after calm sessions, trading time after high dispersion)", horizon="1-2w")  # fmt: skip
def pa3_dflip_rev(p, c):
    return _dflip(p, c, "s_inv3", "s_vt3")


# (diagnosis: the plain residual's heavy-volume days revert best in the most liquid tercile,
# its light-volume days in the least liquid one. Test: the catalogue's clock in the less
# liquid half, the mirror in the more liquid half, by 63-session dollar volume through t-1)


def _sflip(p, c: Ctx, thin: str, thick: str) -> np.ndarray:
    liq = ops.delay(c.liq_rank(63), 1) > 0
    a = _finish(p, c, _pa3(p, c, thin), None)
    b = _finish(p, c, _pa3(p, c, thick), None)
    return np.where(liq, b, a)


@alpha(f"{_C}__sflip", FAMILY, "PA3", "PA3 (trading time, cap 3) in the less liquid half, its "
       "mirror (heavy days count more) in the more liquid half", horizon="1-2w")  # fmt: skip
def pa3_sflip(p, c):
    return _sflip(p, c, "s_vt3", "s_inv3")


@alpha(f"{_C}__sflip_rev", FAMILY, "PA3", "Control for __sflip: the mirror in the less liquid "
       "half, trading time in the more liquid half", horizon="1-2w")  # fmt: skip
def pa3_sflip_rev(p, c):
    return _sflip(p, c, "s_inv3", "s_vt3")


# --------------------------------------------------------------------------- PA5
#
# PA5 ``two_level_resid``: between broad factors and stock noise sit local factors, small
# groups of stocks traded as a theme. Theme moves come from slower flows and persist for days;
# the stock-specific remainder reverts. Plain residual reversal fades both; splitting them
# should raise the hit rate. Report: docs/alpha_research/reports/px_stat_arb/PA5.md.
#
# Engine (catalogue shared definitions). Every 21 sessions (rebuild rows r = 251 + 21 k) on
# the 252 sessions of xw ending r, over universe names with >= 200 returns: the top 15
# principal components of the correlation matrix give loadings B (return units); the
# residual correlation matrix (returns standardised, the 15 components projected out) shrunk
# 20% towards zero gives clusters: average linkage on sqrt(2 (1 - rho)), cut to about n / 12
# clusters, any cluster above 40 names split again, clusters under 4 names unassigned.
# Rebuild r serves rows r + 1 .. r + 21, so every row s uses loadings and clusters estimated
# through s - 1. Each row s: e^pca = residual of the cross-sectional OLS of x_s on [1, B];
# local = the leave-one-out mean of e^pca over the stock's cluster (at least 3 others).
# gamma = 126-session OLS slope of e^pca on local, clipped to [0, 2]; spec = e - gamma local.
# Score of session t (bars through d = t - 1, the ``__1530`` variants add the 15:30 partial
# day): - sum_n spec / (sd_spec sqrt n) + lambda sum_n (gamma local) / (sd_gl sqrt n).

_D = "r2_pa5_two_level_resid"
_PA5_EVERY = 21
_PA5_WIN = 252
_PA5_K = 15
_PA5_FIRST = 251  # first rebuild row (absolute, so rebuild dates never depend on the panel end)


def _pa5_cut(D: np.ndarray, k: int) -> np.ndarray:
    """Average-linkage clusters (0-based labels) of the distance matrix D cut to k groups."""
    from scipy.cluster.hierarchy import fcluster, linkage
    from scipy.spatial.distance import squareform

    if D.shape[0] < 2 or k <= 1:
        return np.zeros(D.shape[0], dtype=np.int64)
    Z = linkage(squareform(D, checks=False), "average")
    return fcluster(Z, k, criterion="maxclust").astype(np.int64) - 1


def _pa5_clusters(R: np.ndarray, size: float = 12.0, big: int = 40, small: int = 4):
    """Cluster labels (-1 unassigned) and PC1 weights (mean 1 within each cluster) from the
    shrunk residual correlation matrix R (n, n)."""
    n = R.shape[0]
    D = np.sqrt(np.clip(2.0 * (1.0 - R), 0.0, None))
    np.fill_diagonal(D, 0.0)
    lab = _pa5_cut(D, max(int(round(n / size)), 1))
    nxt = int(lab.max()) + 1
    todo = [g for g in np.unique(lab) if (lab == g).sum() > big]
    while todo:
        g = todo.pop()
        idx = np.flatnonzero(lab == g)
        sub = _pa5_cut(D[np.ix_(idx, idx)], max(2, int(np.ceil(len(idx) / size))))
        if sub.min() == sub.max():  # cannot be split: leave it out
            lab[idx] = -1
            continue
        for u in np.unique(sub):
            lab[idx[sub == u]] = nxt
            if (sub == u).sum() > big:
                todo.append(nxt)
            nxt += 1
    cnt = np.bincount(np.where(lab >= 0, lab, nxt), minlength=nxt + 1)
    lab = np.where((lab >= 0) & (cnt[np.clip(lab, 0, None)] >= small), lab, -1)
    w = np.zeros(n)
    for g in np.unique(lab[lab >= 0]):
        idx = np.flatnonzero(lab == g)
        _, vec = np.linalg.eigh(R[np.ix_(idx, idx)])
        v = vec[:, -1] * np.sign(vec[:, -1].sum() or 1.0)
        v = np.clip(v, 0.0, None)
        w[idx] = v / v.mean() if v.mean() > 0 else 1.0
    return lab, w


def _pa5_tag(size: int) -> str:
    return "" if size == 12 else f"s{size}_"


def _pa5_rebuilds(p, c: Ctx, size: int = 12) -> dict:
    """{r: (cols, B, lab, w, sic)} for every rebuild row r the score rows need; clusters of
    about ``size`` names (split above 40 x size / 12)."""

    def build():
        xw = _xw(p, c)
        sic = c.sic
        s0 = max(c.start_row - 260, _PA5_FIRST + 1)
        r = _PA5_FIRST + max((s0 - 1 - _PA5_FIRST) // _PA5_EVERY, 0) * _PA5_EVERY
        out = {}
        while r < p.T - 1:
            X = xw[r - _PA5_WIN + 1 : r + 1].astype(np.float64)
            okc = p.primary[r] & (np.isfinite(X).sum(0) >= 200)
            qc = np.flatnonzero(okc)
            if len(qc) >= 40:
                Xm = X[:, qc]
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", RuntimeWarning)
                    mu = np.nanmean(Xm, 0)
                    sd = np.sqrt(np.nanmean((Xm - mu) ** 2, 0))
                sd = np.where(sd > 0, sd, 1.0)
                Z = np.where(np.isfinite(Xm), (Xm - mu) / sd, 0.0)
                k = min(_PA5_K, len(qc) // 4)
                _, _, Vt = np.linalg.svd(Z, full_matrices=False)
                V = Vt[:k]
                E = Z - (Z @ V.T) @ V
                E -= E.mean(0)
                cov = E.T @ E
                dd = np.sqrt(np.diag(cov))
                dd = np.where(dd > 0, dd, 1.0)
                R = 0.8 * cov / np.outer(dd, dd)
                np.fill_diagonal(R, 1.0)
                lab, w = _pa5_clusters(R, float(size), int(round(40 * size / 12)))
                out[r] = (qc, (V * sd).T, lab, w, sic[r, qc].astype(np.int64))
            r += _PA5_EVERY
        return out

    key = f"r2pa5_{_pa5_tag(size)}rebuilds"
    if key not in c._cache:
        c._cache[key] = build()
    return c._cache[key]


def _pa5_loo(v: np.ndarray, lab: np.ndarray, w: np.ndarray, sic: np.ndarray | None = None):
    """Leave-one-out weighted mean of v over each name's cluster (at least 3 others; with
    ``sic``, only members of other 2-digit SIC codes, at least 2)."""
    ok = np.isfinite(v) & (lab >= 0)
    G = int(lab.max()) + 1 if (lab >= 0).any() else 0
    li = np.where(lab >= 0, lab, G)
    wv = np.where(ok, w * np.where(ok, v, 0.0), 0.0)
    wo = np.where(ok, w, 0.0)
    S = np.bincount(li, weights=wv, minlength=G + 1)
    W = np.bincount(li, weights=wo, minlength=G + 1)
    Nn = np.bincount(li, weights=ok.astype(np.float64), minlength=G + 1)
    if sic is None:
        Si, Wi, ni = S[li] - wv, W[li] - wo, Nn[li] - ok
        need = 3
    else:
        key = li * 101 + np.clip(sic, -1, 99) + 1
        M = (G + 1) * 101
        Ss = np.bincount(key, weights=wv, minlength=M)
        Ws = np.bincount(key, weights=wo, minlength=M)
        Ns = np.bincount(key, weights=ok.astype(np.float64), minlength=M)
        Si, Wi, ni = S[li] - Ss[key], W[li] - Ws[key], Nn[li] - Ns[key]
        need = 2
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where((lab >= 0) & (ni >= need) & (Wi > 0), Si / Wi, np.nan)


_PA5_LOCS = ("loc", "locw", "locx")


def _pa5_engine(p, c: Ctx, snap: bool = False, size: int = 12) -> dict[str, np.ndarray]:
    """(T, N) in the panel's float type at row s: ``e`` (e^pca of day s), ``loc``
    (equal-weight leave-one-out cluster mean of e), ``locw`` (PC1-weighted), ``locx``
    (members outside the stock's sic2), all from loadings and clusters estimated through
    s - 1. With ``snap``: ``e15`` / ``loc15``,
    the same for the partial day s to 15:30 (close of s - 1 to the 15:30 price)."""
    keys = ("e15", "loc15") if snap else ("e", *_PA5_LOCS)

    def build():
        rb = _pa5_rebuilds(p, c, size)
        if snap:
            with np.errstate(invalid="ignore"):
                x = np.log1p(np.asarray(c.r_1530, dtype=np.float64))
        else:
            x = _x(p, c)
        T, N = x.shape
        out = {k: np.full((T, N), np.nan, dtype=c.float_dtype) for k in keys}
        for r, (qc, B, lab, w, sic) in rb.items():
            k = B.shape[1]
            for s in range(r + 1, min(r + 1 + _PA5_EVERY, T)):
                y = np.asarray(x[s, qc], dtype=np.float64)
                m = np.isfinite(y) & p.primary[s, qc]
                if m.sum() < k + 20:
                    continue
                A = np.column_stack([np.ones(m.sum()), B[m]])
                coef, *_ = np.linalg.lstsq(A, y[m], rcond=None)
                e = np.full(len(qc), np.nan)
                e[m] = y[m] - A @ coef
                if snap:
                    out["e15"][s, qc] = e
                    out["loc15"][s, qc] = _pa5_loo(e, lab, np.ones(len(qc)))
                    continue
                out["e"][s, qc] = e
                out["loc"][s, qc] = _pa5_loo(e, lab, np.ones(len(qc)))
                out["locw"][s, qc] = _pa5_loo(e, lab, w)
                out["locx"][s, qc] = _pa5_loo(e, lab, np.ones(len(qc)), sic)
        return out

    tag = f"r2pa5_{_pa5_tag(size)}"
    if f"{tag}{keys[0]}" not in c.cached_keys():
        for k, v in build().items():
            c._cache[f"{tag}{k}"] = v
    return {k: c._cache[f"{tag}{k}"] for k in keys}


def _pa5_gamma(p, c: Ctx, loc: str = "loc", w: int = 126, size: int = 12) -> np.ndarray:
    """Row s: the w-session OLS slope of e^pca on the local factor, clipped to [0, 2]."""

    def f():
        E = _pa5_engine(p, c, size=size)
        return np.clip(ops.ts_beta(E["e"], E[loc], w, w // 2), 0.0, 2.0)

    return c.get(f"r2pa5_{_pa5_tag(size)}g_{loc}_{w}", f)


def _pa5_parts(p, c: Ctx, loc: str = "loc", size: int = 12) -> tuple[np.ndarray, ...]:
    """(e, local, gamma, gamma x local, spec) at row s, float32."""
    E = _pa5_engine(p, c, size=size)
    e, lo = E["e"], E[loc]
    g = _pa5_gamma(p, c, loc, size=size)
    gl = g * lo
    return e, lo, g, gl, e - gl


def _pa5_legs(p, c: Ctx, n: int = 5, loc: str = "loc", snap: bool = False, size: int = 12):
    """(z_spec, z_loc) at the score row t: the n-session sums of spec and of gamma x local
    over their 63-session sd x sqrt n, from rows t - n .. t - 1 (``snap``: rows t - n + 1 ..
    t - 1 plus the partial day t to 15:30). gamma is the one fitted through t - 1."""
    e, lo, g, gl, sp = _pa5_parts(p, c, loc, size)
    sd_s = ops.delay(ops.ts_std(sp, 63, 40), 1)
    sd_l = ops.delay(ops.ts_std(gl, 63, 40), 1)
    g1 = ops.delay(g, 1)
    if snap:
        S = _pa5_engine(p, c, snap=True, size=size)
        se = ops.delay(ops.ts_sum(e, n - 1, n - 1), 1) + S["e15"] if n > 1 else S["e15"]
        sl = ops.delay(ops.ts_sum(lo, n - 1, n - 1), 1) + S["loc15"] if n > 1 else S["loc15"]
    else:
        se = ops.delay(ops.ts_sum(e, n, n), 1)
        sl = ops.delay(ops.ts_sum(lo, n, n), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        zs = (se - g1 * sl) / (sd_s * np.sqrt(n))
        zl = np.where(g1 * sl == 0, 0.0, g1 * sl / (sd_l * np.sqrt(n)))
    zl = np.where(np.isfinite(zs), zl, np.nan)
    return zs, zl


def _pa5(p, c: Ctx, n: int = 5, lam: float = 0.5, loc: str = "loc", snap: bool = False,
         size: int = 12):  # fmt: skip
    """The catalogue's score (high = expected to outperform), before ``_finish``."""
    zs, zl = _pa5_legs(p, c, n, loc, snap, size)
    if lam == 0:
        return -zs
    return -zs + lam * np.where(np.isfinite(zl), zl, 0.0)


def _pa5_locleg(p, c: Ctx, n: int = 5, snap: bool = False, size: int = 12) -> np.ndarray:
    """The local leg alone; NaN (no position) where gamma is 0 (no exposure to the theme)."""
    zl = _pa5_legs(p, c, n, snap=snap, size=size)[1]
    return np.where(ops.delay(_pa5_gamma(p, c, size=size), 1) > 0, zl, np.nan)


def _pa5_fin(p, c: Ctx, score: np.ndarray) -> np.ndarray:
    """PA1's guards, demeaning and winsorising (``_finish`` takes minus the score)."""
    return _finish(p, c, -np.asarray(score, dtype=np.float64), None)


# ---- the catalogue's form, the two legs alone and lambda


@alpha(_D, FAMILY, "PA5", "Minus the 5-session sum of the stock-specific PCA residual (e^pca "
       "less gamma x its statistical cluster's leave-one-out mean) over sd, plus 0.5 x the "
       "5-session cluster (local factor) leg over sd; bars to t-1", horizon="1w")  # fmt: skip
def pa5_main(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.5))


@alpha(f"{_D}__l0", FAMILY, "PA5", "PA5 with lambda 0: the specific leg alone (fade the part "
       "of the residual its cluster does not explain)", horizon="1w")  # fmt: skip
def pa5_l0(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.0))


@alpha(f"{_D}__l1", FAMILY, "PA5", "PA5 with lambda 1", horizon="1w")
def pa5_l1(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 1.0))


@alpha(f"{_D}__loc", FAMILY, "PA5", "The local leg alone: the 5-session sum of gamma x the "
       "cluster's leave-one-out PCA residual over sd (theme continuation)", horizon="1w")  # fmt: skip
def pa5_loc(p, c):
    return _pa5_fin(p, c, _pa5_locleg(p, c, 5))


@alpha(f"{_D}__e5", FAMILY, "PA5", "Control: minus the 5-session sum of the whole PCA residual "
       "over its sd (no split), same engine and guards, names in a cluster", horizon="1w")  # fmt: skip
def pa5_e5(p, c):
    e, lo, *_ = _pa5_parts(p, c)
    se = ops.delay(ops.ts_sum(e, 5, 5), 1)
    sd = ops.delay(ops.ts_std(e, 63, 40), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        z = se / (sd * np.sqrt(5.0))
    return _pa5_fin(p, c, np.where(np.isfinite(ops.delay(lo, 1)), -z, np.nan))


@alpha(f"{_D}__n3", FAMILY, "PA5", "PA5 with 3-session sums", horizon="1w")
def pa5_n3(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 3, 0.5))


@alpha(f"{_D}__n10", FAMILY, "PA5", "PA5 with 10-session sums", horizon="1-2w")
def pa5_n10(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 10, 0.5))


# ---- other definitions of the local factor


@alpha(f"{_D}__pc1", FAMILY, "PA5", "PA5 with the local factor weighted by the cluster's first "
       "principal component (leave-one-out) instead of an equal-weight mean", horizon="1w")  # fmt: skip
def pa5_pc1(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.5, "locw"))


@alpha(f"{_D}__xsic", FAMILY, "PA5", "PA5 with the local factor from cluster members outside "
       "the stock's sic2 (themes industry neutralisation does not remove)", horizon="1w")  # fmt: skip
def pa5_xsic(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.5, "locx"))


# ---- horizons of the two legs


def _pa5_tri(p, c: Ctx, which: str = "spec") -> np.ndarray:
    """Row t: the centred linear 60-session kernel (``_ctri``) of the daily spec (or e)
    through t - 1."""

    def f():
        e, _, _, gl, sp = _pa5_parts(p, c)
        return ops.delay(_ctri({"spec": sp, "e": e, "gl": gl}[which]), 1)

    return c.get(f"r2pa5_tri_{which}", f)


@alpha(f"{_D}__tri", FAMILY, "PA5", "Minus the centred linear 60-session kernel of the specific "
       "residual over sd (PA3's best reversal form) plus 0.5 x the 5-session local leg",
       horizon="1-2w")  # fmt: skip
def pa5_tri(p, c):
    zl = _pa5_legs(p, c, 5)[1]
    return _pa5_fin(p, c, -_pa5_tri(p, c) + 0.5 * np.where(np.isfinite(zl), zl, 0.0))


@alpha(f"{_D}__tri_e", FAMILY, "PA5", "Control for __tri: minus the same kernel of the whole PCA "
       "residual (no split), names in a cluster", horizon="1-2w")  # fmt: skip
def pa5_tri_e(p, c):
    lo = ops.delay(_pa5_engine(p, c)["loc"], 1)
    return _pa5_fin(p, c, np.where(np.isfinite(lo), -_pa5_tri(p, c, "e"), np.nan))


@alpha(f"{_D}__loc21", FAMILY, "PA5", "The local leg alone over 21 sessions (theme momentum "
       "at a month)", horizon="2-4w")  # fmt: skip
def pa5_loc21(p, c):
    return _pa5_fin(p, c, _pa5_locleg(p, c, 21))


# ---- conditioning and timing


def _pa5_tight(p, c: Ctx) -> np.ndarray:
    """Row t: the 126-session correlation of e^pca with its local factor through t - 1 is
    above that day's cross-sectional median (PA94, the stock's fit to its cluster)."""

    def f():
        E = _pa5_engine(p, c)
        rho = ops.delay(ops.ts_corr(E["e"], E["loc"], 126, 63), 1)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(np.where(p.primary, rho, np.nan), axis=1, keepdims=True)
        return (rho > med).astype(np.float32)

    return c.get("r2pa5_tight", f) > 0


@alpha(f"{_D}__tight", FAMILY, "PA5", "PA5 only for stocks whose residual correlates with "
       "their cluster's above the day's median (PA94 tightness); flat otherwise",
       horizon="1w", gated=True)  # fmt: skip
def pa5_tight(p, c):
    return ops.gate(_pa5_fin(p, c, _pa5(p, c, 5, 0.5)), _pa5_tight(p, c))


@alpha(f"{_D}__exj", FAMILY, "PA5", "PA5 with no position for 5 sessions after a JUMP day "
       "([exJ])", horizon="1w", gated=True)  # fmt: skip
def pa5_exj(p, c):
    return ops.gate(_pa5_fin(p, c, _pa5(p, c, 5, 0.5)), ~_jump_recent(p, c))


@alpha(f"{_D}__1530", FAMILY, "PA5", "PA5 with the sums over the last 4 full sessions plus the "
       "partial day t to 15:30 (residual of the 15:30 return on the same loadings)",
       horizon="1w")  # fmt: skip
def pa5_1530(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.5, snap=True))


@alpha(f"{_D}__loc_1530", FAMILY, "PA5", "The local leg alone over the last 4 full sessions "
       "plus the partial day t to 15:30", horizon="1w")  # fmt: skip
def pa5_loc_1530(p, c):
    return _pa5_fin(p, c, _pa5_locleg(p, c, 5, True))


# ---- second batch (diagnosis: the local leg alone loses, h0 -0.70 styled, IC t -2.9, and
# loses at 21 sessions and with the 15:30 day too: micro-cluster themes revert at days to a
# month. Following them (lambda > 0) costs, the split adds nothing over the whole residual at
# lambda 0. Tests: fade the local leg with its own weight, the gap to the cluster with gamma
# 1, the 60-session kernel on both legs, the 15:30 day, and the cluster size)


@alpha(f"{_D}__lneg", FAMILY, "PA5", "PA5 with lambda -0.5: fade the specific part and, with "
       "half the weight, the local (cluster) part too", horizon="1w")  # fmt: skip
def pa5_lneg(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, -0.5))


@alpha(f"{_D}__lneg1", FAMILY, "PA5", "PA5 with lambda -1: fade both parts at equal z weight",
       horizon="1w")  # fmt: skip
def pa5_lneg1(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, -1.0))


@alpha(f"{_D}__gap", FAMILY, "PA5", "Minus the 5-session sum of the PCA residual less its "
       "cluster's leave-one-out mean (gamma fixed at 1, the gap to the cluster) over sd",
       horizon="1w")  # fmt: skip
def pa5_gap(p, c):
    E = _pa5_engine(p, c)
    gp = E["e"] - E["loc"]
    with np.errstate(invalid="ignore", divide="ignore"):
        z = ops.delay(ops.ts_sum(gp, 5, 5) / (ops.ts_std(gp, 63, 40) * np.sqrt(5.0)), 1)
    return _pa5_fin(p, c, -z)


@alpha(f"{_D}__tri_l0", FAMILY, "PA5", "Minus the centred linear 60-session kernel of the "
       "specific residual over sd, no local leg", horizon="1-2w")  # fmt: skip
def pa5_tri_l0(p, c):
    return _pa5_fin(p, c, -_pa5_tri(p, c))


@alpha(f"{_D}__tri_lneg", FAMILY, "PA5", "Minus the 60-session kernel of the specific residual "
       "minus 0.5 x the same kernel of gamma x local: both parts faded over 60 sessions",
       horizon="1-2w")  # fmt: skip
def pa5_tri_lneg(p, c):
    tl = _pa5_tri(p, c, "gl")
    return _pa5_fin(p, c, -_pa5_tri(p, c) - 0.5 * np.where(np.isfinite(tl), tl, 0.0))


@alpha(f"{_D}__1530_l0", FAMILY, "PA5", "__1530 with lambda 0 (the specific leg, last 4 full "
       "sessions plus the partial day t to 15:30)", horizon="1w")  # fmt: skip
def pa5_1530_l0(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.0, snap=True))


@alpha(f"{_D}__1530_lneg", FAMILY, "PA5", "__1530 with lambda -0.5 (fade both parts, partial "
       "day t included)", horizon="1w")  # fmt: skip
def pa5_1530_lneg(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, -0.5, snap=True))


@alpha(f"{_D}__lneg_xsic", FAMILY, "PA5", "__lneg with the local factor from cluster members "
       "outside the stock's sic2", horizon="1w")  # fmt: skip
def pa5_lneg_xsic(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, -0.5, "locx"))


@alpha(f"{_D}__loc_c24", FAMILY, "PA5", "The local leg alone with clusters of about 24 names "
       "(broader themes)", horizon="1w")  # fmt: skip
def pa5_loc_c24(p, c):
    return _pa5_fin(p, c, _pa5_locleg(p, c, 5, size=24))


@alpha(f"{_D}__loc_c6", FAMILY, "PA5", "The local leg alone with clusters of about 6 names "
       "(tighter themes)", horizon="1w")  # fmt: skip
def pa5_loc_c6(p, c):
    return _pa5_fin(p, c, _pa5_locleg(p, c, 5, size=6))


@alpha(f"{_D}__l0_c24", FAMILY, "PA5", "__l0 (specific leg alone) with clusters of about 24 "
       "names", horizon="1w")  # fmt: skip
def pa5_l0_c24(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.0, size=24))


@alpha(f"{_D}__l0_c6", FAMILY, "PA5", "__l0 (specific leg alone) with clusters of about 6 names",
       horizon="1w")  # fmt: skip
def pa5_l0_c6(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.0, size=6))


# ---- third batch (diagnosis: the 60-session kernel and the partial day t are the two forms
# that work; the split is neutral at both. Tests: the kernel with the 15:30 day as its newest
# day, on the specific part and on the whole residual)


def _pa5_ctri_snap(x: np.ndarray, x15: np.ndarray, L: int = 60) -> np.ndarray:
    """Row t: the centred linear kernel (``_ctri``) over rows t - L + 1 .. t - 1 of the daily
    series x and the partial day t of x15 as the newest day; sd from the same L values."""
    wt = np.arange(1, L + 1, dtype=np.float64) / L
    wc = wt - wt.mean()
    wcn = np.sqrt((wc * wc).sum())
    T, N = x.shape
    out = np.full((T, N), np.nan, dtype=x.dtype)
    for t in range(L - 1, T):
        w = np.concatenate([x[t - L + 1 : t], x15[t : t + 1]]).astype(np.float64)
        fin = np.isfinite(w)
        w0 = np.where(fin, w, 0.0)
        n = fin.sum(0)
        with np.errstate(invalid="ignore", divide="ignore"):
            mu = w0.sum(0) / n
            sd = np.sqrt(((w0 - mu) ** 2 * fin).sum(0) / np.maximum(n - 1, 1))
            v = (wc[:, None] * w0).sum(0) / (sd * wcn)
        out[t] = np.where((n >= 0.8 * L) & (sd > 0) & fin[-1], v, np.nan)
    return out


def _pa5_tri_snap(p, c: Ctx, which: str = "spec", size: int = 12) -> np.ndarray:
    def f():
        e, lo, g, _, sp = _pa5_parts(p, c, size=size)
        S = _pa5_engine(p, c, snap=True, size=size)
        if which == "spec":
            x15 = S["e15"] - ops.delay(g, 1) * S["loc15"]
            return _pa5_ctri_snap(sp, x15)
        return _pa5_ctri_snap(e, S["e15"])

    return c.get(f"r2pa5_{_pa5_tag(size)}tri15_{which}", f)


@alpha(f"{_D}__tri_1530", FAMILY, "PA5", "Minus the centred linear 60-session kernel of the "
       "specific residual with the partial day t to 15:30 as its newest day", horizon="1-2w")  # fmt: skip
def pa5_tri_1530(p, c):
    return _pa5_fin(p, c, -_pa5_tri_snap(p, c))


@alpha(f"{_D}__tri_e_1530", FAMILY, "PA5", "Control for __tri_1530: the same kernel of the "
       "whole PCA residual (no split), names in a cluster", horizon="1-2w")  # fmt: skip
def pa5_tri_e_1530(p, c):
    lo = ops.delay(_pa5_engine(p, c)["loc"], 1)
    return _pa5_fin(p, c, np.where(np.isfinite(lo), -_pa5_tri_snap(p, c, "e"), np.nan))


# ---- plateau checks: the kernel length of the specific leg, and gamma's window


def _pa5_tri_len(p, c: Ctx, L: int) -> np.ndarray:
    def f():
        sp = _pa5_parts(p, c)[4]
        return ops.delay(_ctri(sp, L), 1)

    return c.get(f"r2pa5_tri_spec_{L}", f)


@alpha(f"{_D}__tri_l0_w30", FAMILY, "PA5", "__tri_l0 with a 30-session kernel (plateau check)",
       horizon="1w")  # fmt: skip
def pa5_tri_l0_w30(p, c):
    return _pa5_fin(p, c, -_pa5_tri_len(p, c, 30))


@alpha(f"{_D}__tri_l0_w120", FAMILY, "PA5", "__tri_l0 with a 120-session kernel (plateau "
       "check)", horizon="2-4w")  # fmt: skip
def pa5_tri_l0_w120(p, c):
    return _pa5_fin(p, c, -_pa5_tri_len(p, c, 120))


def _pa5_l0_gw(p, c: Ctx, w: int) -> np.ndarray:
    """__l0 with gamma fitted over w sessions."""
    E = _pa5_engine(p, c)
    e, lo = E["e"], E["loc"]
    g = _pa5_gamma(p, c, "loc", w)
    sp = e - g * lo
    sd = ops.delay(ops.ts_std(sp, 63, 40), 1)
    se = ops.delay(ops.ts_sum(e, 5, 5), 1)
    sl = ops.delay(ops.ts_sum(lo, 5, 5), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return -(se - ops.delay(g, 1) * sl) / (sd * np.sqrt(5.0))


@alpha(f"{_D}__l0_g63", FAMILY, "PA5", "__l0 with gamma fitted over 63 sessions", horizon="1w")
def pa5_l0_g63(p, c):
    return _pa5_fin(p, c, _pa5_l0_gw(p, c, 63))


@alpha(f"{_D}__l0_g252", FAMILY, "PA5", "__l0 with gamma fitted over 252 sessions",
       horizon="1w")  # fmt: skip
def pa5_l0_g252(p, c):
    return _pa5_fin(p, c, _pa5_l0_gw(p, c, 252))


# ---- fourth batch (diagnosis: the local leg reverts less as clusters get tighter: alone it is
# -0.74 at h0 with clusters of about 24 names, -0.70 at 12 and -0.03 at 6 (0.49 after
# momentum and reversal), and the specific leg gains from the split only with the tight
# clusters, __l0_c6 1.25 / 1.11 against 1.15 / 0.99 at 12. Tests: the size plateau below 12,
# following the local leg at size 6, and the two best timings, the partial day t and the
# 60-session kernel, at size 6, with the no-split control for the partial day)


@alpha(f"{_D}__l0_c4", FAMILY, "PA5", "__l0 (specific leg alone) with clusters of about 4 names",
       horizon="1w")  # fmt: skip
def pa5_l0_c4(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.0, size=4))


@alpha(f"{_D}__l0_c8", FAMILY, "PA5", "__l0 (specific leg alone) with clusters of about 8 names",
       horizon="1w")  # fmt: skip
def pa5_l0_c8(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.0, size=8))


@alpha(f"{_D}__loc_c4", FAMILY, "PA5", "The local leg alone with clusters of about 4 names",
       horizon="1w")  # fmt: skip
def pa5_loc_c4(p, c):
    return _pa5_fin(p, c, _pa5_locleg(p, c, 5, size=4))


@alpha(f"{_D}__c6", FAMILY, "PA5", "PA5 (lambda 0.5) with clusters of about 6 names",
       horizon="1w")  # fmt: skip
def pa5_c6(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.5, size=6))


@alpha(f"{_D}__l1_c6", FAMILY, "PA5", "PA5 with lambda 1 and clusters of about 6 names",
       horizon="1w")  # fmt: skip
def pa5_l1_c6(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 1.0, size=6))


@alpha(f"{_D}__1530_e", FAMILY, "PA5", "Control for __1530_l0: minus the whole PCA residual "
       "over the last 4 full sessions plus the partial day t, over sd (no split)",
       horizon="1w")  # fmt: skip
def pa5_1530_e(p, c):
    E = _pa5_engine(p, c)
    S = _pa5_engine(p, c, snap=True)
    e = E["e"]
    se = ops.delay(ops.ts_sum(e, 4, 4), 1) + S["e15"]
    sd = ops.delay(ops.ts_std(e, 63, 40), 1)
    lo = ops.delay(E["loc"], 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        z = se / (sd * np.sqrt(5.0))
    return _pa5_fin(p, c, np.where(np.isfinite(lo), -z, np.nan))


@alpha(f"{_D}__1530_l0_c6", FAMILY, "PA5", "__1530_l0 with clusters of about 6 names",
       horizon="1w")  # fmt: skip
def pa5_1530_l0_c6(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.0, snap=True, size=6))


@alpha(f"{_D}__tri_l0_c6", FAMILY, "PA5", "__tri_l0 (60-session kernel of the specific leg) with "
       "clusters of about 6 names", horizon="1-2w")  # fmt: skip
def pa5_tri_l0_c6(p, c):
    def f():
        return ops.delay(_ctri(_pa5_parts(p, c, size=6)[4]), 1)

    return _pa5_fin(p, c, -c.get("r2pa5_s6_tri_spec", f))


@alpha(f"{_D}__tri_1530_c6", FAMILY, "PA5", "__tri_1530 with clusters of about 6 names",
       horizon="1-2w")  # fmt: skip
def pa5_tri_1530_c6(p, c):
    return _pa5_fin(p, c, -_pa5_tri_snap(p, c, size=6))


# ---- fifth batch (diagnosis: the split pays with tight clusters. Specific leg alone, bars to
# t-1, by cluster size 4 / 6 / 8 / 12 / 24: 1.39 / 1.25 / 1.13 / 1.15 / 1.14 at the best-gross
# half-life, against 1.09 without the split; with the partial day t, size 6 gives 1.41 at h0
# against 1.26 for the no-split control. And at size 6 following the local leg (lambda 0.5)
# beats lambda 0, the catalogue's sign. Tests: the size plateau with the partial day, and the
# catalogue's lambda with tight clusters)


@alpha(f"{_D}__1530_l0_c4", FAMILY, "PA5", "__1530_l0 with clusters of about 4 names",
       horizon="1w")  # fmt: skip
def pa5_1530_l0_c4(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.0, snap=True, size=4))


@alpha(f"{_D}__1530_l0_c8", FAMILY, "PA5", "__1530_l0 with clusters of about 8 names",
       horizon="1w")  # fmt: skip
def pa5_1530_l0_c8(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.0, snap=True, size=8))


@alpha(f"{_D}__1530_c6", FAMILY, "PA5", "PA5 (lambda 0.5) with the partial day t and clusters "
       "of about 6 names", horizon="1w")  # fmt: skip
def pa5_1530_c6(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.5, snap=True, size=6))


@alpha(f"{_D}__1530_c4", FAMILY, "PA5", "PA5 (lambda 0.5) with the partial day t and clusters "
       "of about 4 names", horizon="1w")  # fmt: skip
def pa5_1530_c4(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.5, snap=True, size=4))


@alpha(f"{_D}__c4", FAMILY, "PA5", "PA5 (lambda 0.5) with clusters of about 4 names",
       horizon="1w")  # fmt: skip
def pa5_c4(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 0.5, size=4))


# ---- sixth batch (diagnosis: with the partial day the catalogue's form gains from tighter
# clusters at every step, 1.29 / 1.53 / 1.65 at h0 for sizes 12 / 6 / 4, above lambda 0 at
# the same sizes. Tests: lambda 1 at size 4, the local leg alone at size 4 with the partial
# day, and [exJ])


@alpha(f"{_D}__1530_l1_c4", FAMILY, "PA5", "PA5 with lambda 1, the partial day t and clusters "
       "of about 4 names", horizon="1w")  # fmt: skip
def pa5_1530_l1_c4(p, c):
    return _pa5_fin(p, c, _pa5(p, c, 5, 1.0, snap=True, size=4))


@alpha(f"{_D}__loc_1530_c4", FAMILY, "PA5", "The local leg alone, partial day t included, "
       "clusters of about 4 names", horizon="1w")  # fmt: skip
def pa5_loc_1530_c4(p, c):
    return _pa5_fin(p, c, _pa5_locleg(p, c, 5, True, size=4))


@alpha(f"{_D}__1530_c4_exj", FAMILY, "PA5", "__1530_c4 with no position for 5 sessions after a "
       "JUMP day ([exJ])", horizon="1w", gated=True)  # fmt: skip
def pa5_1530_c4_exj(p, c):
    return ops.gate(_pa5_fin(p, c, _pa5(p, c, 5, 0.5, snap=True, size=4)), ~_jump_recent(p, c))


# --------------------------------------------------------------------------- PA7
#
# PA7 ``resid_on_id_split``: intraday residual moves are mostly liquidity and revert; overnight
# residual moves are mostly news and continue (Barardehi, Bogousslavsky & Muravyev; Lou, Polk
# & Skouras 2019). Scoring the two legs with opposite signs uses both facts. Report:
# docs/alpha_research/reports/px_stat_arb/PA7.md.
#
# Engine: PA5's frozen loadings (``_pa5_rebuilds`` at its default size; its clusters are not
# used). Each row s, the cross-section of a return source over the rebuild's names is
# regressed on [1, B], with the loadings of the last rebuild before s (estimated through
# s - 1); the residual is e_<src>[s]. Full sessions: x_on = ln(1 + r_on), x_id = ln(1 + r_id),
# NaN on ``ret_suspect``. Same-day terms of session t: r_on[t] (known at the open) and the
# open -> 15:30 return ``r_id_1530``, NaN beyond |ln 5| (the suspect flag of t reads the close
# of t, so it is not used there).
# Score of session t: - sum_n e_id / (sd63(e_id) sqrt n) + lambda sum_n e_on / (sd63(e_on)
# sqrt n); sums over rows t - n .. t - 1, the sd over rows t - 63 .. t - 1. ``ont`` (ON-t):
# the overnight sum over the last n - 1 full sessions plus r_on[t]; ``1530``: the intraday
# sum also ends at 15:30 of t (open -> 15:30). Then PA1's guards (STALE, YOUNG, PIN),
# demeaning and +-3 robust-sd winsorising (``_pa5_fin``).

_G = "r2_pa7_resid_on_id_split"
_PA7_BIG = float(np.log(5.0))


def _pa7_in(p, c: Ctx, src: str) -> np.ndarray:
    """(T, N) float64 log return at row s: ``on`` / ``id`` / ``x`` full sessions (NaN on
    suspect); ``on0`` (r_on of s) and ``id15`` (open -> 15:30 of s), NaN beyond |ln 5|."""
    with np.errstate(invalid="ignore", divide="ignore"):
        if src in ("on", "id", "x"):
            r = {"on": p.r_on, "id": p.r_id, "x": p.ret}[src]
            return np.where(p.suspect, np.nan, np.log1p(np.asarray(r, dtype=np.float64)))
        r = p.r_on if src == "on0" else c.r_id_1530
        x = np.log1p(np.asarray(r, dtype=np.float64))
        return np.where(np.abs(x) <= _PA7_BIG, x, np.nan)


def _pa7_resid(p, c: Ctx, src: str, how: str = "pca") -> np.ndarray:
    """(T, N) residual of ``src`` at row s: ``pca`` on [1, B] of the last rebuild before s;
    ``mkt`` minus the equal-weighted mean over the universe (control)."""

    def f():
        x = _pa7_in(p, c, src)
        T, N = x.shape
        out = np.full((T, N), np.nan, dtype=c.float_dtype)
        if how == "mkt":
            m = p.primary & np.isfinite(x)
            xm = np.where(m, x, np.nan)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                mu = np.nanmean(xm, axis=1, keepdims=True)
            out[:] = xm - mu
            return out
        for r, (qc, B, *_) in _pa5_rebuilds(p, c).items():
            k = B.shape[1]
            for s in range(r + 1, min(r + 1 + _PA5_EVERY, T)):
                y = x[s, qc]
                m = np.isfinite(y) & p.primary[s, qc]
                if m.sum() < k + 20:
                    continue
                A = np.column_stack([np.ones(m.sum()), B[m]])
                coef, *_ = np.linalg.lstsq(A, y[m], rcond=None)
                out[s, qc[m]] = y[m] - A @ coef
        return out

    return c.get(f"r2pa7_{how}_{src}", f)


def _pa7_z(p, c: Ctx, src: str, n: int, same: str | None = None, how: str = "pca"):
    """The n-session sum of e_src over rows t - n .. t - 1 (``same``: rows t - n + 1 .. t - 1
    plus the same-day residual ``same`` of row t), over its 63-session sd x sqrt n."""
    e = _pa7_resid(p, c, src, how)
    sd = ops.delay(ops.ts_std(e, 63, 40), 1)
    if same is None:
        s = ops.delay(ops.ts_sum(e, n, n), 1)
    else:
        e0 = _pa7_resid(p, c, same, how)
        s = e0 if n == 1 else ops.delay(ops.ts_sum(e, n - 1, n - 1), 1) + e0
    with np.errstate(invalid="ignore", divide="ignore"):
        return s / (sd * np.sqrt(n))


def _pa7(p, c: Ctx, n: int = 5, lam: float = 0.5, on_n: int | None = None, ont: bool = False,
         id15: bool = False, how: str = "pca") -> np.ndarray:  # fmt: skip
    """The catalogue's score (high = expected to outperform): - z_id + lam z_on, z_on taken as
    0 where missing. ``on_n``: the overnight leg's own window."""
    zi = _pa7_z(p, c, "id", n, "id15" if id15 else None, how)
    if lam == 0:
        return -zi
    zo = _pa7_z(p, c, "on", on_n or n, "on0" if ont else None, how)
    return -zi + lam * np.where(np.isfinite(zo), zo, 0.0)


# ---- first batch (planned before any result): the catalogue's form, the legs alone, lambda,
# the window, ON-t and the partial day, a market-demeaned control, [exJ], and the overnight
# leg at a quarter (the Lou-Polk-Skouras horizon)


@alpha(_G, FAMILY, "PA7", "Minus the 5-session sum of the intraday (open -> close) PCA "
       "residual over its sd, plus 0.5 x the same for the overnight (close -> open) residual "
       "(bars to t-1)", horizon="1w")  # fmt: skip
def pa7_main(p, c):
    return _pa5_fin(p, c, _pa7(p, c))


@alpha(f"{_G}__l0", FAMILY, "PA7", "PA7 with lambda 0: fade the intraday residual alone",
       horizon="1w")  # fmt: skip
def pa7_l0(p, c):
    return _pa5_fin(p, c, _pa7(p, c, lam=0.0))


@alpha(f"{_G}__l1", FAMILY, "PA7", "PA7 with lambda 1", horizon="1w")
def pa7_l1(p, c):
    return _pa5_fin(p, c, _pa7(p, c, lam=1.0))


@alpha(f"{_G}__on", FAMILY, "PA7", "The overnight leg alone: follow the 5-session sum of the "
       "overnight PCA residual over its sd", horizon="1w")  # fmt: skip
def pa7_on(p, c):
    return _pa5_fin(p, c, _pa7_z(p, c, "on", 5))


@alpha(f"{_G}__n10", FAMILY, "PA7", "PA7 with 10-session sums", horizon="1-2w")
def pa7_n10(p, c):
    return _pa5_fin(p, c, _pa7(p, c, n=10))


@alpha(f"{_G}__n21", FAMILY, "PA7", "PA7 with 21-session sums", horizon="1m")
def pa7_n21(p, c):
    return _pa5_fin(p, c, _pa7(p, c, n=21))


@alpha(f"{_G}__ont", FAMILY, "PA7", "PA7 with the overnight leg including the overnight "
       "residual of t itself (ON-t: close of t-1 -> open of t)", horizon="1w")  # fmt: skip
def pa7_ont(p, c):
    return _pa5_fin(p, c, _pa7(p, c, ont=True))


@alpha(f"{_G}__1530", FAMILY, "PA7", "PA7 with both legs ending at 15:30 of t: the overnight "
       "leg includes r_on of t, the intraday leg the open -> 15:30 residual of t",
       horizon="1w")  # fmt: skip
def pa7_1530(p, c):
    return _pa5_fin(p, c, _pa7(p, c, ont=True, id15=True))


@alpha(f"{_G}__on_t", FAMILY, "PA7", "The overnight leg alone with ON-t: follow the overnight "
       "residuals of the last 4 full sessions and of t", horizon="1w")  # fmt: skip
def pa7_on_t(p, c):
    return _pa5_fin(p, c, _pa7_z(p, c, "on", 5, "on0"))


@alpha(f"{_G}__mkt", FAMILY, "PA7", "Control: PA7 on market-demeaned overnight and intraday "
       "returns instead of PCA residuals", horizon="1w")  # fmt: skip
def pa7_mkt(p, c):
    return _pa5_fin(p, c, _pa7(p, c, how="mkt"))


@alpha(f"{_G}__exj", FAMILY, "PA7", "PA7 with no position for 5 sessions after a JUMP day "
       "([exJ])", horizon="1w", gated=True)  # fmt: skip
def pa7_exj(p, c):
    return ops.gate(_pa5_fin(p, c, _pa7(p, c)), ~_jump_recent(p, c))


@alpha(f"{_G}__on63", FAMILY, "PA7", "PA7 with the overnight leg summed over 63 sessions "
       "(overnight momentum at a quarter), the intraday leg over 5", horizon="1w")  # fmt: skip
def pa7_on63(p, c):
    return _pa5_fin(p, c, _pa7(p, c, on_n=63))


# ---- second batch (diagnosis: the overnight leg alone is flat over 5 full sessions (h0
# -0.11) and loses with r_on of t in it (h0 -0.41, IC t -3.2): today's gap reverts after the
# close of t. By liquidity tercile it follows in the least liquid third (0.46 at h0) and
# reverts in the most liquid (-0.56), the catalogue's tier prediction. The intraday leg alone
# carries the result. Tests: fade the overnight leg, fade today's gap alone with the intraday
# leg to 15:30, lambda by tier, the overnight leg by tier, PA3's 60-session kernel, and the
# overnight leg at a quarter alone)


def _pa7_tier(p, c: Ctx, which: str) -> np.ndarray:
    """(T, N) bool at the score row t: the stock is in the least (``s``) or most (``l``)
    liquid third of the universe by 63-session mean dollar volume through t - 1."""
    q = ops.delay(c.liq_rank(63), 1)
    with np.errstate(invalid="ignore"):
        return (q < -1 / 6) if which == "s" else (q > 1 / 6)


def _pa7_gap(p, c: Ctx, mu: float) -> np.ndarray:
    """- z_id (last 4 full sessions plus open -> 15:30 of t) - mu x e_on[t] / sd63(e_on)."""
    zi = _pa7_z(p, c, "id", 5, "id15")
    zg = _pa7_z(p, c, "on", 1, "on0")
    return -zi - mu * np.where(np.isfinite(zg), zg, 0.0)


def _pa7_lam_tier(p, c: Ctx, lam_s: float, lam_l: float) -> np.ndarray:
    """- z_id + lambda z_on (5 full sessions each) with lambda lam_s in the least liquid
    third, lam_l in the most liquid, 0 between."""
    zi = _pa7_z(p, c, "id", 5)
    zo = _pa7_z(p, c, "on", 5)
    lam = np.where(_pa7_tier(p, c, "s"), lam_s, np.where(_pa7_tier(p, c, "l"), lam_l, 0.0))
    return -zi + lam * np.where(np.isfinite(zo), zo, 0.0)


@alpha(f"{_G}__lneg", FAMILY, "PA7", "PA7 with lambda -0.5: fade the overnight residual too",
       horizon="1w")  # fmt: skip
def pa7_lneg(p, c):
    return _pa5_fin(p, c, _pa7(p, c, lam=-0.5))


@alpha(f"{_G}__1530_l0", FAMILY, "PA7", "The intraday leg alone over the last 4 full sessions "
       "plus open -> 15:30 of t", horizon="1w")  # fmt: skip
def pa7_1530_l0(p, c):
    return _pa5_fin(p, c, _pa7(p, c, lam=0.0, id15=True))


@alpha(f"{_G}__1530_lneg", FAMILY, "PA7", "__1530 with lambda -0.5: fade both legs, each "
       "ending at 15:30 of t", horizon="1w")  # fmt: skip
def pa7_1530_lneg(p, c):
    return _pa5_fin(p, c, _pa7(p, c, lam=-0.5, ont=True, id15=True))


@alpha(f"{_G}__1530_gap", FAMILY, "PA7", "Intraday leg to 15:30 of t minus 0.5 x the overnight "
       "residual of t (today's gap) over its sd", horizon="1w")  # fmt: skip
def pa7_1530_gap(p, c):
    return _pa5_fin(p, c, _pa7_gap(p, c, 0.5))


@alpha(f"{_G}__1530_gap1", FAMILY, "PA7", "__1530_gap with today's gap at weight 1",
       horizon="1w")  # fmt: skip
def pa7_1530_gap1(p, c):
    return _pa5_fin(p, c, _pa7_gap(p, c, 1.0))


@alpha(f"{_G}__tier", FAMILY, "PA7", "PA7 with lambda 0.5 in the least liquid third (63-session "
       "dollar volume) and 0 elsewhere", horizon="1w")  # fmt: skip
def pa7_tier(p, c):
    return _pa5_fin(p, c, _pa7_lam_tier(p, c, 0.5, 0.0))


@alpha(f"{_G}__tier2", FAMILY, "PA7", "PA7 with lambda 0.5 in the least liquid third, -0.5 in "
       "the most liquid third, 0 between", horizon="1w")  # fmt: skip
def pa7_tier2(p, c):
    return _pa5_fin(p, c, _pa7_lam_tier(p, c, 0.5, -0.5))


@alpha(f"{_G}__on_s", FAMILY, "PA7", "The overnight leg alone (follow, 5 full sessions), only "
       "in the least liquid third (gated)", horizon="1w", gated=True)  # fmt: skip
def pa7_on_s(p, c):
    return ops.gate(_pa5_fin(p, c, _pa7_z(p, c, "on", 5)), _pa7_tier(p, c, "s"))


@alpha(f"{_G}__on_l", FAMILY, "PA7", "The overnight leg alone (follow, 5 full sessions), only "
       "in the most liquid third (gated)", horizon="1w", gated=True)  # fmt: skip
def pa7_on_l(p, c):
    return ops.gate(_pa5_fin(p, c, _pa7_z(p, c, "on", 5)), _pa7_tier(p, c, "l"))


@alpha(f"{_G}__tri_l0", FAMILY, "PA7", "Minus the centred linear 60-session kernel of the "
       "intraday PCA residual through t-1 (PA3's best form, intraday leg only)",
       horizon="1-2w")  # fmt: skip
def pa7_tri_l0(p, c):
    k = c.get("r2pa7_tri_id", lambda: ops.delay(_ctri(_pa7_resid(p, c, "id")), 1))
    return _pa5_fin(p, c, -k)


@alpha(f"{_G}__on63a", FAMILY, "PA7", "The overnight leg alone over 63 sessions (follow: "
       "overnight momentum at a quarter)", horizon="1m")  # fmt: skip
def pa7_on63a(p, c):
    return _pa5_fin(p, c, _pa7_z(p, c, "on", 63))


# ---- third batch (diagnosis: the overnight leg is flat in both liquidity tiers once gated
# (5 sessions) and at a quarter (P&L 0.07 though its rank IC t is 3.4); fading or following
# it changes little. The intraday leg carries everything, and as PA3's 60-session kernel it
# is the best form so far (1.40 at h2, 1.33 at h0), above PA5's kernel of the whole residual
# (1.28 / 1.22). With the partial day the split ties the whole-residual control (1.26-1.29
# at h0). Tests: the kernel with the partial day, its length, the overnight leg at the
# kernel horizon (both signs and alone), a market-demeaned kernel, [exJ], and whether the
# intraday move reverts more when it goes with or against the overnight move)


def _pa7_tri(p, c: Ctx, src: str = "id", L: int = 60, snap: bool = False,
             how: str = "pca") -> np.ndarray:  # fmt: skip
    """Row t: the centred linear L-session kernel (``_ctri``) of e_src through t - 1; with
    ``snap`` over rows t - L + 1 .. t - 1 plus the open -> 15:30 residual of t as newest."""

    def f():
        e = _pa7_resid(p, c, src, how)
        if snap:
            return _pa5_ctri_snap(e, _pa7_resid(p, c, "id15", how), L)
        return ops.delay(_ctri(e, L), 1)

    return c.get(f"r2pa7_tri_{how}_{src}_{L}_{int(snap)}", f)


def _pa7_tri_lam(p, c: Ctx, lam: float) -> np.ndarray:
    """- kernel(e_id) + lam x kernel(e_on), 60 sessions through t - 1 (z_on 0 where missing)."""
    ko = _pa7_tri(p, c, "on")
    return -_pa7_tri(p, c, "id") + lam * np.where(np.isfinite(ko), ko, 0.0)


def _pa7_agree(p, c: Ctx) -> np.ndarray:
    """(T, N) bool at the score row t: the 5-session intraday and overnight residual sums
    through t - 1 have the same sign."""
    zi, zo = _pa7_z(p, c, "id", 5), _pa7_z(p, c, "on", 5)
    with np.errstate(invalid="ignore"):
        return np.sign(zi) == np.sign(zo)


@alpha(f"{_G}__tri_1530", FAMILY, "PA7", "Minus the centred linear 60-session kernel of the "
       "intraday PCA residual, the open -> 15:30 residual of t as its newest day",
       horizon="1-2w")  # fmt: skip
def pa7_tri_1530(p, c):
    return _pa5_fin(p, c, -_pa7_tri(p, c, snap=True))


@alpha(f"{_G}__tri_l0_w30", FAMILY, "PA7", "__tri_l0 with a 30-session kernel (plateau check)",
       horizon="1-2w")  # fmt: skip
def pa7_tri_l0_w30(p, c):
    return _pa5_fin(p, c, -_pa7_tri(p, c, L=30))


@alpha(f"{_G}__tri_l0_w120", FAMILY, "PA7", "__tri_l0 with a 120-session kernel (plateau "
       "check)", horizon="1-2w")  # fmt: skip
def pa7_tri_l0_w120(p, c):
    return _pa5_fin(p, c, -_pa7_tri(p, c, L=120))


@alpha(f"{_G}__tri", FAMILY, "PA7", "The catalogue's signs at the kernel horizon: minus the "
       "60-session kernel of the intraday residual plus 0.5 x that of the overnight residual",
       horizon="1-2w")  # fmt: skip
def pa7_tri(p, c):
    return _pa5_fin(p, c, _pa7_tri_lam(p, c, 0.5))


@alpha(f"{_G}__tri_lneg", FAMILY, "PA7", "Minus the 60-session kernel of the intraday residual "
       "minus 0.5 x that of the overnight residual (fade both)", horizon="1-2w")  # fmt: skip
def pa7_tri_lneg(p, c):
    return _pa5_fin(p, c, _pa7_tri_lam(p, c, -0.5))


@alpha(f"{_G}__tri_on", FAMILY, "PA7", "The overnight leg alone at the kernel horizon: the "
       "60-session kernel of the overnight residual (follow)", horizon="1-2w")  # fmt: skip
def pa7_tri_on(p, c):
    return _pa5_fin(p, c, _pa7_tri(p, c, "on"))


@alpha(f"{_G}__tri_mkt", FAMILY, "PA7", "Control for __tri_l0: the same kernel of market-"
       "demeaned intraday returns", horizon="1-2w")  # fmt: skip
def pa7_tri_mkt(p, c):
    return _pa5_fin(p, c, -_pa7_tri(p, c, how="mkt"))


@alpha(f"{_G}__tri_l0_exj", FAMILY, "PA7", "__tri_l0 with no position for 5 sessions after a "
       "JUMP day ([exJ])", horizon="1-2w", gated=True)  # fmt: skip
def pa7_tri_l0_exj(p, c):
    return ops.gate(_pa5_fin(p, c, -_pa7_tri(p, c)), ~_jump_recent(p, c))


@alpha(f"{_G}__agree", FAMILY, "PA7", "The intraday leg alone (5 sessions) only where the "
       "5-session intraday and overnight residual sums have the same sign (gated)",
       horizon="1w", gated=True)  # fmt: skip
def pa7_agree(p, c):
    return ops.gate(_pa5_fin(p, c, _pa7(p, c, lam=0.0)), _pa7_agree(p, c))


@alpha(f"{_G}__disagree", FAMILY, "PA7", "The intraday leg alone (5 sessions) only where the "
       "two 5-session sums have opposite signs (gated)", horizon="1w", gated=True)  # fmt: skip
def pa7_disagree(p, c):
    s = _pa7_z(p, c, "on", 5)
    return ops.gate(_pa5_fin(p, c, _pa7(p, c, lam=0.0)), ~_pa7_agree(p, c) & np.isfinite(s))


# ---- fourth batch (diagnosis: the kernel of the intraday residual is the form; the
# overnight leg is flat at every horizon and sign (kernel alone -0.43 at h0), and the PCA
# residual matters (market-demeaned kernel 1.12 / 1.05). Kernel length 30 / 60 / 120 gives
# 1.13 / 1.40 / 1.25. Today's gap reverts (ON-t overnight leg alone -0.41 at h0). Tests: the
# length plateau, the kernel with today's gap faded, [exJ] with the partial day, and a blend
# of the kernel (peaks at h2-h5) with the 15:30 five-session form (peaks at h0))


@alpha(f"{_G}__tri_l0_w45", FAMILY, "PA7", "__tri_l0 with a 45-session kernel (plateau check)",
       horizon="1-2w")  # fmt: skip
def pa7_tri_l0_w45(p, c):
    return _pa5_fin(p, c, -_pa7_tri(p, c, L=45))


@alpha(f"{_G}__tri_l0_w90", FAMILY, "PA7", "__tri_l0 with a 90-session kernel (plateau check)",
       horizon="1-2w")  # fmt: skip
def pa7_tri_l0_w90(p, c):
    return _pa5_fin(p, c, -_pa7_tri(p, c, L=90))


@alpha(f"{_G}__tri_1530_gap", FAMILY, "PA7", "__tri_1530 minus 0.5 x the overnight residual of "
       "t (today's gap) over its 63-session sd", horizon="1-2w")  # fmt: skip
def pa7_tri_1530_gap(p, c):
    zg = _pa7_z(p, c, "on", 1, "on0")
    return _pa5_fin(p, c, -_pa7_tri(p, c, snap=True) - 0.5 * np.where(np.isfinite(zg), zg, 0.0))


@alpha(f"{_G}__tri_1530_exj", FAMILY, "PA7", "__tri_1530 with no position for 5 sessions after "
       "a JUMP day ([exJ])", horizon="1-2w", gated=True)  # fmt: skip
def pa7_tri_1530_exj(p, c):
    return ops.gate(_pa5_fin(p, c, -_pa7_tri(p, c, snap=True)), ~_jump_recent(p, c))


@alpha(f"{_G}__blend", FAMILY, "PA7", "Equal blend of the finished __tri_1530 and __1530_gap "
       "scores (the kernel and the five-session form to 15:30)", horizon="1w")  # fmt: skip
def pa7_blend(p, c):
    a = _pa5_fin(p, c, -_pa7_tri(p, c, snap=True))
    b = _pa5_fin(p, c, _pa7_gap(p, c, 0.5))
    return _pa5_fin(p, c, 0.5 * (a + b))


# ---- fifth batch (robustness of the chosen forms: kernel length 30 / 45 / 60 / 90 / 120 gave
# 1.13 / 1.31 / 1.40 / 0.98 / 1.25 at the best-gross half-life, not a smooth plateau; check
# the length with the partial day, and the window of the five-session form to 15:30)


def _pa7_gap_n(p, c: Ctx, n: int, mu: float = 0.5) -> np.ndarray:
    """``_pa7_gap`` with an n-session intraday leg (n - 1 full sessions plus open -> 15:30)."""
    zi = _pa7_z(p, c, "id", n, "id15")
    zg = _pa7_z(p, c, "on", 1, "on0")
    return -zi - mu * np.where(np.isfinite(zg), zg, 0.0)


@alpha(f"{_G}__tri_1530_w45", FAMILY, "PA7", "__tri_1530 with a 45-session kernel (plateau "
       "check)", horizon="1-2w")  # fmt: skip
def pa7_tri_1530_w45(p, c):
    return _pa5_fin(p, c, -_pa7_tri(p, c, L=45, snap=True))


@alpha(f"{_G}__tri_1530_w120", FAMILY, "PA7", "__tri_1530 with a 120-session kernel (plateau "
       "check)", horizon="1-2w")  # fmt: skip
def pa7_tri_1530_w120(p, c):
    return _pa5_fin(p, c, -_pa7_tri(p, c, L=120, snap=True))


@alpha(f"{_G}__1530_gap_n3", FAMILY, "PA7", "__1530_gap with a 3-session intraday leg",
       horizon="1w")  # fmt: skip
def pa7_1530_gap_n3(p, c):
    return _pa5_fin(p, c, _pa7_gap_n(p, c, 3))


@alpha(f"{_G}__1530_gap_n10", FAMILY, "PA7", "__1530_gap with a 10-session intraday leg",
       horizon="1-2w")  # fmt: skip
def pa7_1530_gap_n10(p, c):
    return _pa5_fin(p, c, _pa7_gap_n(p, c, 10))


# --------------------------------------------------------------------------- PA15
#
# PA15 ``ou_expected_drift``: the s-score says how far a residual is from its equilibrium but
# not how fast that stock reverts. The expected h-session move of the fitted OU process, per
# unit of residual risk, ranks stocks by what is expected to be earned (Avellaneda & Lee 2010
# for the fit; Yeo & Papanicolaou 2017 on mis-estimated speeds, hence the shrinkage). Report:
# docs/alpha_research/reports/px_stat_arb/PA15.md.
#
# Residual: PA5's e^pca (the catalogue's shared definition: the cross-sectional OLS of x_s on
# [1, B], loadings B of the top 15 principal components rebuilt every 21 sessions from the 252
# sessions before), so e of row s uses loadings estimated through s - 1. Clusters C(i): PA5's
# residual-correlation clusters of about 12 names from the same rebuilds.
# Fit for the score of session t (bars through d = t - 1): X = cumulative sum of e over rows
# t - L .. t - 1 (L = 60; missing days count 0, at least 0.8 L finite); OLS X[n+1] = a + b X[n];
# m = a / (1 - b), sigma_eq = sqrt(var(zeta) / (1 - b^2)), valid when 0 < b < 1 and
# var(zeta) > 0. sigma_e = sd of e over rows t - 63 .. t - 1 (at least 40), computed in the
# window (no running sums). b~ = (1 - lam) b + lam median(b over C(i) at t), NaN where the
# name has no cluster or the cluster has fewer than 3 fitted members.
# Score = (m - X_last) (1 - b~^h) / (sigma_e sqrt h), NaN when b~ is outside (0, 1); then
# PA1's guards (STALE, YOUNG, PIN), cross-sectional demeaning and +-3 robust-sd winsorising.
# The ``__1530`` forms add the partial day t: X_last + e^pca of close t-1 -> 15:30 of t on the
# same loadings (PA5's ``e15``), with the fit unchanged (through t - 1).

_F = "r2_pa15_ou_expected_drift"
_PA15_KEYS = ("b", "m", "xl", "seq", "r2", "mp", "mn", "sde")


def _pa15_fit(p, c: Ctx, L: int = 60) -> dict[str, np.ndarray]:
    """Per score row t, from e^pca rows t - L .. t - 1, float32 (T, N): ``b`` (AR(1) slope of
    the cumulative residual; NaN without 0.8 L finite days), ``m`` and ``seq`` (OU mean and
    equilibrium sd; NaN unless 0 < b < 1 and var(zeta) > 0), ``xl`` (X_last), ``r2`` (the
    AR(1) R^2), ``mp`` / ``mn`` (window means of X[n] and X[n+1], to re-derive m under
    another slope) and ``sde`` (sd of e over rows t - 63 .. t - 1, at least 40 finite)."""

    def build():
        e = _pa5_engine(p, c)["e"]
        T, N = e.shape
        out = {k: np.full((T, N), np.nan, dtype=c.float_dtype) for k in _PA15_KEYS}
        W = max(L, 63)
        for t in range(max(c.start_row, W), T):
            cols = np.flatnonzero(p.primary[t])
            if len(cols) == 0:
                continue
            Ew = np.asarray(e[t - W : t][:, cols], dtype=np.float64)
            Mw = np.isfinite(Ew)
            Ew = np.where(Mw, Ew, 0.0)
            n63 = Mw[-63:].sum(0)
            with np.errstate(invalid="ignore", divide="ignore"):
                mu = Ew[-63:].sum(0) / n63
                sde = np.sqrt(((Ew[-63:] - mu) ** 2 * Mw[-63:]).sum(0) / (n63 - 1))
            out["sde"][t, cols] = np.where((n63 >= 40) & (sde > 0), sde, np.nan)
            E = Ew[-L:]
            nv = Mw[-L:].sum(0)
            X = np.cumsum(E, 0)
            xp, xn = X[:-1], X[1:]
            mp, mn = xp.mean(0), xn.mean(0)
            dp, dn = xp - mp, xn - mn
            sxx, sxy, syy = (dp * dp).sum(0), (dp * dn).sum(0), (dn * dn).sum(0)
            with np.errstate(invalid="ignore", divide="ignore"):
                b = sxy / sxx
                a = mn - b * mp
                vz = (syy - b * sxy) / (L - 1)
                r2 = b * sxy / syy
                m = a / (1 - b)
                seq = np.sqrt(vz / (1 - b * b))
            okn = (nv >= 0.8 * L) & (sxx > 0) & np.isfinite(b)
            val = okn & (b > 0) & (b < 1) & (vz > 0)
            out["b"][t, cols] = np.where(okn, b, np.nan)
            out["r2"][t, cols] = np.where(okn, r2, np.nan)
            out["xl"][t, cols] = np.where(okn, X[-1], np.nan)
            out["mp"][t, cols] = np.where(okn, mp, np.nan)
            out["mn"][t, cols] = np.where(okn, mn, np.nan)
            out["m"][t, cols] = np.where(val, m, np.nan)
            out["seq"][t, cols] = np.where(val, seq, np.nan)
        return out

    tag = f"r2pa15_fit{L}_"
    if L != 60:
        return build()
    if f"{tag}b" not in c.cached_keys():
        for k, v in build().items():
            c._cache[f"{tag}{k}"] = v
    return {k: c._cache[f"{tag}{k}"] for k in _PA15_KEYS}


def _pa15_labels(p, c: Ctx, size: int = 12) -> np.ndarray:
    """(T, N) int16 at row s: PA5's cluster of the name in the rebuild serving s (estimated
    through s - 1); -1 when unassigned."""

    def f():
        lab = np.full((p.T, p.N), -1, dtype=np.int16)
        for r, (qc, _, lb, _, _) in _pa5_rebuilds(p, c, size).items():
            lab[r + 1 : min(r + 1 + _PA5_EVERY, p.T), qc] = lb.astype(np.int16)[None, :]
        return lab

    return c.get(f"r2pa15_lab{size}", f)


def _grp_median(v: np.ndarray, g: np.ndarray, need: int = 3) -> np.ndarray:
    """Median of the finite v within each group g >= 0 (one row), given to every member; NaN
    for g < 0 or groups with fewer than ``need`` finite values."""
    out = np.full(v.shape, np.nan, dtype=np.float64)
    ok = np.isfinite(v) & (g >= 0)
    if not ok.any():
        return out
    gi = g[ok].astype(np.int64)
    vi = v[ok].astype(np.float64)
    o = np.lexsort((vi, gi))
    gs, vs = gi[o], vi[o]
    G = int(gs.max()) + 1
    cnt = np.bincount(gs, minlength=G)
    st = np.concatenate([[0], np.cumsum(cnt)[:-1]])
    lo = np.clip(st + (cnt - 1) // 2, 0, len(vs) - 1)
    hi = np.clip(st + cnt // 2, 0, len(vs) - 1)
    med = np.where(cnt >= need, 0.5 * (vs[lo] + vs[hi]), np.nan)
    has = g >= 0
    out[has] = med[np.clip(g[has].astype(np.int64), 0, G - 1)] if G else np.nan
    out[has & (g >= G)] = np.nan
    return out


def _pa15_bmed(p, c: Ctx, to: str = "cl", L: int = 60) -> np.ndarray:
    """(T, N) row-wise median of the fitted b over the name's group: ``cl`` (PA5 cluster of
    ~12), ``sic`` (2-digit SIC), ``uni`` (all fitted names)."""

    def f():
        b = _pa15_fit(p, c, L)["b"]
        if to == "uni":
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                med = np.nanmedian(b, axis=1, keepdims=True)
            return np.where(np.isfinite(b), med, np.nan)
        g = _pa15_labels(p, c) if to == "cl" else c.sic
        out = np.full(b.shape, np.nan, dtype=c.float_dtype)
        for t in range(c.start_row, p.T):
            if np.isfinite(b[t]).any():
                out[t] = _grp_median(b[t], g[t])
        return out

    if L != 60:
        return f()
    return c.get(f"r2pa15_bmed_{to}", f)


def _pa15(p, c: Ctx, h: int = 5, lam: float = 0.5, to: str = "cl", L: int = 60,
          refit: bool = False, snap: bool = False, unit: str = "sde",
          speed: str = "drift") -> np.ndarray:  # fmt: skip
    """The PA15 score before ``_finish`` (high = expected to rise). ``refit``: m re-derived
    under b~ (OLS intercept at the fixed slope b~), so names whose own b is outside (0, 1)
    keep a score; ``snap``: X_last moved to 15:30 of t; ``unit``: ``sde`` (per unit of
    residual risk, sigma_e sqrt h), ``raw`` (return units); ``speed``: ``drift`` (the
    catalogue's 1 - b~^h), ``s`` (the plain s-score on the same fit and names: the control),
    ``dist`` ((m - X) / sigma_e, a constant speed: the other control), ``r2`` (drift x R^2)."""
    F = _pa15_fit(p, c, L)
    b = F["b"]
    with np.errstate(invalid="ignore", divide="ignore", over="ignore"):
        bt = b if lam == 0 else (1 - lam) * b + lam * _pa15_bmed(p, c, to, L)
        ok = (bt > 0) & (bt < 1)
        m = (F["mn"] - bt * F["mp"]) / (1 - bt) if refit else F["m"]
        xl = F["xl"]
        if snap:
            xl = xl + _pa5_engine(p, c, snap=True)["e15"]
        gap = m - xl
        if speed == "s":
            sc = np.where(np.isfinite(F["sde"]), gap / F["seq"], np.nan)
        elif speed == "dist":
            sc = gap / F["sde"]
        else:
            sc = gap * (1 - bt**h)
            sc = sc / (F["sde"] * np.sqrt(h)) if unit == "sde" else sc
            if speed == "r2":
                sc = sc * F["r2"]
    return np.where(ok, sc, np.nan)


def _pa15_fin(p, c: Ctx, score: np.ndarray, mask: np.ndarray | None = None) -> np.ndarray:
    s = score if mask is None else np.where(mask, score, np.nan)
    return _finish(p, c, -np.asarray(s, dtype=np.float64), None)


# ---- the catalogue's form, its variants and the distance controls (planned before results)


@alpha(_F, FAMILY, "PA15", "Expected 5-session OU move of the cumulative PCA residual e^pca "
       "(60-session AR(1) fit, b shrunk halfway to its cluster median) over sigma_e sqrt 5: "
       "(m - X) (1 - b~^5) / (sigma_e sqrt 5); bars to t-1", horizon="1-2w")  # fmt: skip
def pa15_main(p, c):
    return _pa15_fin(p, c, _pa15(p, c))


@alpha(f"{_F}__s", FAMILY, "PA15", "Control: minus the OU s-score (m - X) / sigma_eq of the "
       "same fit on the same names (plain distance from equilibrium)", horizon="1-2w")  # fmt: skip
def pa15_s(p, c):
    return _pa15_fin(p, c, _pa15(p, c, speed="s"))


@alpha(f"{_F}__dist", FAMILY, "PA15", "Control: (m - X) / sigma_e on the same names: the "
       "expected drift with one speed for every name", horizon="1-2w")  # fmt: skip
def pa15_dist(p, c):
    return _pa15_fin(p, c, _pa15(p, c, speed="dist"))


@alpha(f"{_F}__h3", FAMILY, "PA15", "PA15 with h = 3", horizon="1w")
def pa15_h3(p, c):
    return _pa15_fin(p, c, _pa15(p, c, h=3))


@alpha(f"{_F}__h10", FAMILY, "PA15", "PA15 with h = 10", horizon="2w")
def pa15_h10(p, c):
    return _pa15_fin(p, c, _pa15(p, c, h=10))


@alpha(f"{_F}__nos", FAMILY, "PA15", "PA15 without shrinkage (the stock's own b)",
       horizon="1-2w")  # fmt: skip
def pa15_nos(p, c):
    return _pa15_fin(p, c, _pa15(p, c, lam=0.0))


@alpha(f"{_F}__full", FAMILY, "PA15", "PA15 with the cluster's median b alone (full "
       "shrinkage: speed as a cluster property)", horizon="1-2w")  # fmt: skip
def pa15_full(p, c):
    return _pa15_fin(p, c, _pa15(p, c, lam=1.0))


@alpha(f"{_F}__sic", FAMILY, "PA15", "PA15 with b shrunk halfway to its 2-digit SIC median",
       horizon="1-2w")  # fmt: skip
def pa15_sic(p, c):
    return _pa15_fin(p, c, _pa15(p, c, to="sic"))


@alpha(f"{_F}__r2", FAMILY, "PA15", "PA15 x the AR(1) fit's R^2", horizon="1-2w")
def pa15_r2(p, c):
    return _pa15_fin(p, c, _pa15(p, c, speed="r2"))


@alpha(f"{_F}__refit", FAMILY, "PA15", "PA15 with m re-derived under the shrunk slope (OLS "
       "intercept at b~), so names whose own b is outside (0, 1) keep a score",
       horizon="1-2w")  # fmt: skip
def pa15_refit(p, c):
    return _pa15_fin(p, c, _pa15(p, c, refit=True))


@alpha(f"{_F}__raw", FAMILY, "PA15", "PA15 in return units: (m - X) (1 - b~^5), not divided "
       "by residual risk", horizon="1-2w")  # fmt: skip
def pa15_raw(p, c):
    return _pa15_fin(p, c, _pa15(p, c, unit="raw"))


@alpha(f"{_F}__1530", FAMILY, "PA15", "PA15 with X_last moved to 15:30 of t (the partial "
       "day's e^pca on the same loadings); fit through t-1", horizon="1-2w")  # fmt: skip
def pa15_1530(p, c):
    return _pa15_fin(p, c, _pa15(p, c, snap=True))


@alpha(f"{_F}__s_hl10", FAMILY, "PA15", "Control: the s-score of __s only where the fitted "
       "half-life is at most 10 sessions (pca_s_fast's hard gate on the same residual)",
       horizon="1-2w")  # fmt: skip
def pa15_s_hl10(p, c):
    b = _pa15_fit(p, c)["b"]
    return _pa15_fin(p, c, _pa15(p, c, speed="s"), b <= 0.5 ** (1 / 10))


# ---- second batch. Diagnosis of the first (ex rows): the fitted b has no persistence (rank
# correlation 0.01 between non-overlapping 60-session windows), so neither shrinkage nor the
# speed factor changes the ranking (main, -s and the constant-speed distance correlate 0.98-1.00
# in P&L). But within a window, the distance's IC is about three times higher in the fastest
# own-b tercile than in the slowest, while the cluster median's terciles point the other way.
# So: tilt or gate by the name's own in-window speed; check the window length; [exJ]; and a
# speed that might persist (the 252-session variance ratio of the residual).


def _pa15_dist(p, c: Ctx, L: int = 60) -> np.ndarray:
    """(m - X) / sigma_e on the names with a valid own fit (0 < b < 1), no cluster needed."""
    F = _pa15_fit(p, c, L)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (F["m"] - F["xl"]) / F["sde"]


def _pa15_tilt(p, c: Ctx, speed: np.ndarray, sc: np.ndarray) -> np.ndarray:
    """sc x (1 + cross-sectional rank of ``speed`` in [-0.5, 0.5]) over the names with a score:
    weights from 0.5 (slowest) to 1.5 (fastest)."""
    ok = np.isfinite(sc)
    return sc * (1.0 + ops.cs_rank(np.where(ok, speed, np.nan), p.primary))


def _pa15_fast(p, c: Ctx) -> np.ndarray:
    """(T, N) bool: own in-window b below the day's median over the names with a distance."""
    b = _pa15_fit(p, c)["b"]
    b = np.where(np.isfinite(_pa15_dist(p, c)) & p.primary, b, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(b, axis=1, keepdims=True)
    return b < med


def _pa15_vr(p, c: Ctx) -> np.ndarray:
    """(T, N) at the score row t: variance ratio of e^pca over rows t - 252 .. t - 1, the
    variance of overlapping 5-session sums over 5 x the daily variance (below 1: the
    residual reverts within days)."""

    def f():
        e = _pa5_engine(p, c)["e"]
        s5 = ops.ts_sum(e, 5, 5)
        with np.errstate(invalid="ignore", divide="ignore"):
            vr = ops.ts_std(s5, 247, 190) ** 2 / (5 * ops.ts_std(e, 252, 200) ** 2)
        return ops.delay(vr, 1)

    return c.get("r2pa15_vr", f)


@alpha(f"{_F}__s_nos", FAMILY, "PA15", "Expected 5-session drift per unit of equilibrium risk "
       "with the stock's own b: (m - X) (1 - b^5) / sigma_eq (the strongest own-speed tilt)",
       horizon="1-2w")  # fmt: skip
def pa15_s_nos(p, c):
    F = _pa15_fit(p, c)
    with np.errstate(invalid="ignore", divide="ignore"):
        sc = (F["m"] - F["xl"]) * (1 - F["b"] ** 5) / F["seq"]
    return _pa15_fin(p, c, np.where(np.isfinite(F["sde"]), sc, np.nan))


@alpha(f"{_F}__tilt", FAMILY, "PA15", "The distance (m - X) / sigma_e weighted 0.5 to 1.5 by the "
       "cross-sectional rank of the own in-window speed 1 - b", horizon="1-2w")  # fmt: skip
def pa15_tilt(p, c):
    F = _pa15_fit(p, c)
    return _pa15_fin(p, c, _pa15_tilt(p, c, -F["b"], _pa15_dist(p, c)))


@alpha(f"{_F}__tern", FAMILY, "PA15", "The distance ranked within terciles of the own "
       "in-window b (each speed tercile fills the tails equally)", horizon="1-2w")  # fmt: skip
def pa15_tern(p, c):
    d = _pa15_dist(p, c)
    b = np.where(np.isfinite(d) & p.primary, _pa15_fit(p, c)["b"], np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        q1, q2 = (np.nanpercentile(b, q, axis=1, keepdims=True) for q in (100 / 3, 200 / 3))
    out = np.full(d.shape, np.nan, dtype=np.float64)
    for m in (b < q1, (b >= q1) & (b < q2), b >= q2):
        r = ops.cs_rank(d, p.primary & m)
        out = np.where(np.isfinite(r), r, out)
    return _pa15_fin(p, c, out)


@alpha(f"{_F}__fast", FAMILY, "PA15", "The distance only in the faster half of own in-window b "
       "(gated)", horizon="1-2w", gated=True)  # fmt: skip
def pa15_fast(p, c):
    return ops.gate(_pa15_fin(p, c, _pa15_dist(p, c)), _pa15_fast(p, c))


@alpha(f"{_F}__slow", FAMILY, "PA15", "Control for __fast: the distance only in the slower half "
       "(gated)", horizon="1-2w", gated=True)  # fmt: skip
def pa15_slow(p, c):
    d = _pa15_dist(p, c)
    return ops.gate(_pa15_fin(p, c, d), ~_pa15_fast(p, c) & np.isfinite(d))


@alpha(f"{_F}__w30", FAMILY, "PA15", "PA15 with a 30-session fit (window plateau)",
       horizon="1w")  # fmt: skip
def pa15_w30(p, c):
    return _pa15_fin(p, c, _pa15(p, c, L=30))


@alpha(f"{_F}__w120", FAMILY, "PA15", "PA15 with a 120-session fit (window plateau)",
       horizon="2-4w")  # fmt: skip
def pa15_w120(p, c):
    return _pa15_fin(p, c, _pa15(p, c, L=120))


@alpha(f"{_F}__exj", FAMILY, "PA15", "PA15, no position for 5 sessions after a JUMP day (gated)",
       horizon="1-2w", gated=True)  # fmt: skip
def pa15_exj(p, c):
    return ops.gate(_pa15_fin(p, c, _pa15(p, c)), ~_jump_recent(p, c))


@alpha(f"{_F}__vr", FAMILY, "PA15", "The distance weighted 0.5 to 1.5 by the rank of a slower "
       "speed estimate: 1 - the 252-session variance ratio VR(5) of e^pca", horizon="1-2w")  # fmt: skip
def pa15_vr(p, c):
    return _pa15_fin(p, c, _pa15_tilt(p, c, -_pa15_vr(p, c), _pa15_dist(p, c)))


# ---- third batch. Batch 2: own-speed tilts and gates do not help (the faster half alone is
# weaker than the slower half, 0.98 against 1.16 at h0), and the slower half's P&L hardly
# correlates with 1-month reversal or pca_s (0.18 / 0.23). For b near 1 the OU mean
# m = a / (1 - b) extrapolates the window's drift (a linear trend gives b = 1 and a = slope),
# so the score follows residual trends in slow names and fades deviations in fast ones. Split
# the gap m - X_last into (m - mean X) and (mean X - X_last); the window-length plateau; and
# the sign of the cluster speed (its terciles ran against the catalogue's prior).


def _pa15_leg(p, c: Ctx, which: str) -> np.ndarray:
    """``lev``: (mean of X over the window - X_last) / sigma_e, the deviation from the window
    mean; ``drift``: (m - mean of X) / sigma_e, the OU mean's offset from it; both on the names
    with a valid OU fit."""
    F = _pa15_fit(p, c)
    top = F["mp"] - F["xl"] if which == "lev" else F["m"] - F["mp"]
    with np.errstate(invalid="ignore", divide="ignore"):
        v = top / F["sde"]
    return np.where(np.isfinite(F["m"]), v, np.nan)


@alpha(f"{_F}__lev", FAMILY, "PA15", "Reversal leg of the OU gap: (window mean of X - X_last) / "
       "sigma_e on the names with a valid fit", horizon="1-2w")  # fmt: skip
def pa15_lev(p, c):
    return _pa15_fin(p, c, _pa15_leg(p, c, "lev"))


@alpha(f"{_F}__drift", FAMILY, "PA15", "Extrapolation leg of the OU gap: (m - window mean of X) "
       "/ sigma_e, large for b near 1 with a drift in the window", horizon="1-2w")  # fmt: skip
def pa15_drift(p, c):
    return _pa15_fin(p, c, _pa15_leg(p, c, "drift"))


@alpha(f"{_F}__w45", FAMILY, "PA15", "PA15 with a 45-session fit (window plateau)",
       horizon="1-2w")  # fmt: skip
def pa15_w45(p, c):
    return _pa15_fin(p, c, _pa15(p, c, L=45))


@alpha(f"{_F}__w90", FAMILY, "PA15", "PA15 with a 90-session fit (window plateau)",
       horizon="2-4w")  # fmt: skip
def pa15_w90(p, c):
    return _pa15_fin(p, c, _pa15(p, c, L=90))


@alpha(f"{_F}__clslow", FAMILY, "PA15", "The distance weighted 0.5 to 1.5 toward slower "
       "clusters (rank of the cluster median b): the sign the cluster terciles showed",
       horizon="1-2w")  # fmt: skip
def pa15_clslow(p, c):
    return _pa15_fin(p, c, _pa15_tilt(p, c, _pa15_bmed(p, c, "cl"), _pa15_dist(p, c)))


# ---- fourth batch. Batch 3: the two legs of the gap are anticorrelated (P&L correlation
# -0.94 at h0) and each is weaker alone (window-mean leg 1.01, drift leg -0.63) than their sum
# (1.39). Algebra: m = mean X + mean(e) / (1 - b), so (m - X_last) is a kernel on the window's
# residuals, sum_j e_j [1 / ((L - 1)(1 - b)) - (j - 1) / (L - 1)]: follow the oldest days, fade
# the newest, with the crossing set by b (about day 13 of 60 at the median b = 0.92; day 5 for
# fast names, day 50 for slow ones, which is why slow names follow the window's trend). Test
# the kernel with a fixed crossing c, no OU fit: is the per-name b worth anything?


def _pa15_kern(p, c: Ctx, cc: float, L: int = 60) -> np.ndarray:
    """(T, N) at the score row t: sum over rows t - L .. t - 1 (j = 1 oldest) of
    e_j (cc - (j - 1) / (L - 1)) / sigma_e (sigma_e of ``_pa15_fit``); missing days count 0,
    at least 0.8 L finite."""

    def f():
        e = _pa5_engine(p, c)["e"]
        sde = _pa15_fit(p, c)["sde"]
        w = cc - np.arange(L, dtype=np.float64) / (L - 1)
        out = np.full(e.shape, np.nan, dtype=c.float_dtype)
        for t in range(max(c.start_row, L), p.T):
            cols = np.flatnonzero(p.primary[t])
            E = np.asarray(e[t - L : t][:, cols], dtype=np.float64)
            fin = np.isfinite(E)
            k = (w[:, None] * np.where(fin, E, 0.0)).sum(0)
            with np.errstate(invalid="ignore", divide="ignore"):
                v = k / sde[t, cols]
            out[t, cols] = np.where(fin.sum(0) >= 0.8 * L, v, np.nan)
        return out

    return c.get(f"r2pa15_kern{L}_{cc:g}", f)


def _pa15_kfin(p, c: Ctx, cc: float, masked: bool = True) -> np.ndarray:
    k = _pa15_kern(p, c, cc)
    if masked:  # the names with a valid OU fit, as the OU forms
        k = np.where(np.isfinite(_pa15_fit(p, c)["m"]), k, np.nan)
    return _pa15_fin(p, c, k)


@alpha(f"{_F}__kmed", FAMILY, "PA15", "The OU gap's kernel at a fixed crossing, no fit: sum of "
       "the 60 window residuals x (0.21 - (j - 1) / 59) / sigma_e (0.21 = the median b's "
       "1 / (59 (1 - b))), on the names with a valid fit", horizon="1-2w")  # fmt: skip
def pa15_kmed(p, c):
    return _pa15_kfin(p, c, 0.21)


@alpha(f"{_F}__k10", FAMILY, "PA15", "__kmed with the crossing at 0.10 (fade more of the "
       "window)", horizon="1-2w")  # fmt: skip
def pa15_k10(p, c):
    return _pa15_kfin(p, c, 0.10)


@alpha(f"{_F}__k35", FAMILY, "PA15", "__kmed with the crossing at 0.35 (follow more of the "
       "window)", horizon="1-2w")  # fmt: skip
def pa15_k35(p, c):
    return _pa15_kfin(p, c, 0.35)


@alpha(f"{_F}__kmed_all", FAMILY, "PA15", "__kmed on every name with 48 of 60 residuals (no "
       "OU validity filter)", horizon="1-2w")  # fmt: skip
def pa15_kmed_all(p, c):
    return _pa15_kfin(p, c, 0.21, masked=False)


@alpha(f"{_F}__kmed_exj", FAMILY, "PA15", "__kmed, no position for 5 sessions after a JUMP day "
       "(gated)", horizon="1-2w", gated=True)  # fmt: skip
def pa15_kmed_exj(p, c):
    return ops.gate(_pa15_kfin(p, c, 0.21), ~_jump_recent(p, c))


# --------------------------------------------------------------------------- PA20
#
# PA20 ``midspectrum_pc_flow``: eigenportfolios just below the main factors (ranks about
# 16-60) are transient baskets (themes, crowded books, rotations) whose flows take days to
# complete, so their returns continue for a few days, unlike single-stock residuals; the risk
# model does not neutralise them. Extends old X2 (``dx_factor_daily_continuation``) to
# statistical factors. Report: docs/alpha_research/reports/px_stat_arb/PA20.md.
#
# Engine. Every ``every`` sessions (rebuild rows r = 251 + every k, PA5's dates for 21), on the
# 252 sessions of xw ending r, over universe names with >= 200 returns: the top 60 principal
# components of the correlation matrix (as PA5: returns standardised, missing days 0) give
# loadings B (return units, n x 60). Under those loadings, each row s in r - 62 .. r + every - 1
# gets factor returns f_s from the cross-sectional OLS of x_s on [1, B] (x unclipped), and each
# served row t in r + 1 .. r + every gets f15_t from the same regression of the partial-day
# return (close t-1 to 15:30 of t). w_k = 1 / sd(f_k) over rows r - 62 .. r (the 63 sessions
# ending at the rebuild; the catalogue's rolling sd_63, frozen per rebuild so that the
# leave-self-out correction below is exact).
# Score of session t (served by rebuild r, so loadings, w and every factor return come from
# rows <= t - 1): sum_{k in band} B_ik w_k (sum_{j=1..n} f_k,t-j) / sqrt n; band 16-60, n 2.
# ``snap``: the newest of the n days is the partial day t to 15:30 (f15_t). ``loo``: minus
# the stock's own contribution to those factor returns (f = M A' y, so stock i adds
# H_ik y_i to f_k, with H = A M; the correction is sum_k B_ik w_k H_ik y_i per day).
# Eigenvector signs and order change between rebuilds; the score does not depend on them,
# since every factor return in it is computed on the loadings in use.

_H = "r2_pa20_midspectrum_pc_flow"
_PA20_K = 60
_PA20_WIN = 252
_PA20_SDW = 63
_PA20_NMAX = 5
_PA20_BANDS = {"mid": (15, 60), "m1": (15, 30), "m2": (30, 60), "top": (0, 15), "all": (0, 60),
               "none": (0, 0)}  # fmt: skip


def _pa20_fit(y: np.ndarray, m: np.ndarray, B: np.ndarray, kb: np.ndarray,
              w: np.ndarray | None = None, need: int = 20) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(K + 1,) coefficients of the OLS of y[m] on [1, B[m]] (factor returns, intercept
    first) and, with ``w``, the leave-self-out weights sum_{k in kb} B_ik w_k H_ik (n,),
    H = A (A'A)^-1; NaN without K + ``need`` names."""
    K, n = B.shape[1], B.shape[0]
    f = np.full(K + 1, np.nan)
    g = np.full(n, np.nan)
    if m.sum() < K + need:
        return f, g
    A = np.column_stack([np.ones(m.sum()), B[m]])
    M = np.linalg.inv(A.T @ A)
    f = M @ (A.T @ y[m])
    if w is not None:
        H = A @ M
        g[m] = (B[m][:, kb] * w[kb] * H[:, 1:][:, kb]).sum(1)
    return f, g


def _pa20_rebuilds(p, c: Ctx, every: int = 21) -> list[dict]:
    """One dict per rebuild row r that a score row needs: ``r``, ``qc`` (columns), ``B`` (n,
    K) loadings in return units, ``sd`` (n,) the names' window sd, ``ev`` the correlation
    eigenvalues (all), ``w`` (K,) 1 / sd of the factor returns over rows r - 62 .. r, ``F``
    (rows r - 62 .. r + every - 1, K + 1; column 0 the intercept), ``F15`` (rows r + 1 ..
    r + every, K + 1) and ``g`` / ``g15`` (rows r - 4 .. r + every - 1 / the served rows, n):
    the leave-self-out weights sum_{k in 16-60} B_ik w_k H_ik."""

    def build():
        xw = _xw(p, c)
        x = _x(p, c)
        x15 = c.r_1530
        lo, hi = _PA20_BANDS["mid"]
        s0 = max(c.start_row - 260, _PA5_FIRST + 1)
        r = _PA5_FIRST + max((s0 - 1 - _PA5_FIRST) // every, 0) * every
        out = []
        while r < p.T - 1:
            X = xw[r - _PA20_WIN + 1 : r + 1].astype(np.float64)
            qc = np.flatnonzero(p.primary[r] & (np.isfinite(X).sum(0) >= 200))
            K = min(_PA20_K, len(qc) // 4)
            if lo >= K:
                r += every
                continue
            Xm = X[:, qc]
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                mu = np.nanmean(Xm, 0)
                sd = np.sqrt(np.nanmean((Xm - mu) ** 2, 0))
            sd = np.where(sd > 0, sd, 1.0)
            Z = np.where(np.isfinite(Xm), (Xm - mu) / sd, 0.0)
            _, sv, Vt = np.linalg.svd(Z, full_matrices=False)
            B = (Vt[:K] * sd).T
            n = len(qc)
            kb = np.zeros(K, dtype=bool)
            kb[lo : min(hi, K)] = True

            def fit(y, s, w=None, B=B, kb=kb, qc=qc):
                return _pa20_fit(y, np.isfinite(y) & p.primary[s, qc], B, kb, w)

            last = min(r + every, p.T - 1)
            rows = np.arange(r - _PA20_SDW + 1, last)
            F = np.full((len(rows), K + 1), np.nan)
            for j, s in enumerate(rows[rows <= r]):
                F[j] = fit(np.asarray(x[s, qc], dtype=np.float64), s)[0]
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                fsd = np.nanstd(F[:_PA20_SDW, 1:], 0, ddof=1)
            w = np.where(fsd > 0, 1.0 / fsd, np.nan)
            g = np.full((len(rows), n), np.nan, dtype=np.float32)
            for j, s in enumerate(rows):
                if s < r - _PA20_NMAX + 1:
                    continue
                F[j], gj = fit(np.asarray(x[s, qc], dtype=np.float64), s, w)
                g[j] = gj
            srv = np.arange(r + 1, last + 1)
            F15 = np.full((len(srv), K + 1), np.nan)
            g15 = np.full((len(srv), n), np.nan, dtype=np.float32)
            for j, t in enumerate(srv):
                y = np.log1p(np.asarray(x15[t, qc], dtype=np.float64))
                F15[j], g15[j] = fit(y, t, w)
            out.append(dict(r=r, qc=qc, B=B.astype(np.float32), sd=sd.astype(np.float32),
                            ev=(sv**2 / _PA20_WIN).astype(np.float32), w=w, F=F, F15=F15,
                            g=g, g15=g15, rows=rows, srv=srv))  # fmt: skip
            r += every
        return out

    key = f"r2pa20_rebuilds{every}"
    if key not in c._cache:
        with np.errstate(invalid="ignore", divide="ignore"):
            c._cache[key] = build()
    return c._cache[key]


def _pa20(p, c: Ctx, band: str | tuple[int, int] = "mid", n: int = 2, snap: bool = False, norm: bool = True,
          loo: bool = False, big: float | None = None, unit: str = "ret", spec: float = 0.0,
          every: int = 21, rb: list[dict] | None = None) -> np.ndarray:  # fmt: skip
    """The PA20 score before ``_pa5_fin`` (high = expected to rise), float32 (T, N).
    ``norm``: factor moves in units of their sd (the catalogue) or raw (the fitted return
    of the band); ``big``: only factors whose n-session z move exceeds it in absolute value;
    ``unit``: loadings in return units (``ret``), per unit of the name's sd (``z``) or
    eigenportfolio weights (``ep``, loading / sd^2); ``spec``: minus ``spec`` x the name's
    own residual on all 60 factors over the same days, in the same units as the band's part
    (only with ``norm=False``: X2's form). ``rb``: another engine's rebuilds (default the
    252-session PCA every ``every`` sessions); for one built on the residual e^pca, ``x`` and
    the partial day are e and e15. ``band``: a name in ``_PA20_BANDS``, a (first, end) pair of
    0-based ranks, or ``edge``: PCs 2 .. the last eigenvalue above the Marchenko-Pastur edge
    (1 + sqrt(n / 252))^2 of that rebuild."""
    if rb is None:
        rb = _pa20_rebuilds(p, c, every)
        x, x15 = _x(p, c), None
    else:
        x, x15 = _pa5_engine(p, c)["e"], _pa5_engine(p, c, snap=True)["e15"]
    lo, hi = (1, 0) if band == "edge" else _PA20_BANDS.get(band, band)
    out = np.full((p.T, p.N), np.nan, dtype=c.float_dtype)
    for R in rb:
        qc, B, K = R["qc"], R["B"].astype(np.float64), R["B"].shape[1]
        if band == "edge":
            hi = int((R["ev"] > (1 + np.sqrt(len(qc) / _PA20_WIN)) ** 2).sum())
        kb = np.zeros(K, dtype=bool)
        kb[lo : min(hi, K)] = True
        if not kb.any() and not spec:
            continue
        if unit == "z":
            B = B / R["sd"][:, None]
        elif unit == "ep":
            B = B / (R["sd"][:, None].astype(np.float64) ** 2)
        Bb = B[:, kb]
        wb = R["w"][kb]
        rows, srv = R["rows"], R["srv"]
        for jt, t in enumerate(srv):
            if t < c.start_row:
                continue
            past = [t - j for j in range(1, n + (0 if snap else 1))]
            idx = np.searchsorted(rows, past)
            fs = R["F"][idx].sum(0)
            if snap:
                fs = fs + R["F15"][jt]
            if not np.all(np.isfinite(fs[1:][kb])):
                continue
            v = fs[1:][kb]
            if norm:
                v = v * wb / np.sqrt(n)
                if big is not None:
                    v = np.where(np.abs(v) > big, v, 0.0)
            sc = Bb @ v
            if loo:
                own = np.zeros(len(qc))
                for s, j in zip(past, idx, strict=True):
                    own += R["g"][j] * np.asarray(x[s, qc], dtype=np.float64)
                if snap:
                    own += R["g15"][jt] * _pa20_y15(c, x15, t, qc)
                sc = sc - own / np.sqrt(n)
            if spec:
                e = np.zeros(len(qc))
                for s, j in zip(past, idx, strict=True):
                    f = R["F"][j]
                    e += np.asarray(x[s, qc], dtype=np.float64) - f[0] - R["B"] @ f[1:]
                if snap:
                    f = R["F15"][jt]
                    e += _pa20_y15(c, x15, t, qc) - f[0] - R["B"] @ f[1:]
                sc = sc - spec * e
            out[t, qc] = sc
    return out


def _pa20_y15(c: Ctx, x15: np.ndarray | None, t: int, qc: np.ndarray) -> np.ndarray:
    """The partial day t (close t-1 to 15:30) of the engine's input: log return or e15."""
    if x15 is None:
        return np.log1p(np.asarray(c.r_1530[t, qc], dtype=np.float64))
    return np.asarray(x15[t, qc], dtype=np.float64)


def _pa20_fin(p, c: Ctx, score: np.ndarray) -> np.ndarray:
    """PA1's guards (STALE, YOUNG, PIN), demeaning and +-3 robust-sd winsorising."""
    return _pa5_fin(p, c, score)


# ---- first batch (planned before any result): the catalogue's form, window, rank band,
# the main factors as a control, and its catalogue variants


@alpha(_H, FAMILY, "PA20", "Continuation of mid-spectrum eigenportfolios: sum over PCs 16-60 "
       "(252-session PCA of xw, rebuilt every 21 sessions) of loading x the factor's 2-session "
       "return over its sd x sqrt 2; bars to t-1", horizon="1-3d")  # fmt: skip
def pa20_main(p, c):
    return _pa20_fin(p, c, _pa20(p, c))


@alpha(f"{_H}__n1", FAMILY, "PA20", "PA20 on the last session's factor returns (n = 1)",
       horizon="1-3d")  # fmt: skip
def pa20_n1(p, c):
    return _pa20_fin(p, c, _pa20(p, c, n=1))


@alpha(f"{_H}__n5", FAMILY, "PA20", "PA20 on 5-session factor returns (n = 5)",
       horizon="1-3d")  # fmt: skip
def pa20_n5(p, c):
    return _pa20_fin(p, c, _pa20(p, c, n=5))


@alpha(f"{_H}__k16_30", FAMILY, "PA20", "PA20 on PCs 16-30 only (catalogue: stronger)",
       horizon="1-3d")  # fmt: skip
def pa20_k16_30(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band="m1"))


@alpha(f"{_H}__k31_60", FAMILY, "PA20", "PA20 on PCs 31-60 only (catalogue: weaker)",
       horizon="1-3d")  # fmt: skip
def pa20_k31_60(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band="m2"))


@alpha(f"{_H}__top", FAMILY, "PA20", "Control: the same continuation on the main factors, PCs "
       "1-15 (what the risk model is meant to hold)", horizon="1-3d")  # fmt: skip
def pa20_top(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band="top"))


@alpha(f"{_H}__big", FAMILY, "PA20", "PA20 using only factors whose 2-session move exceeds "
       "1.5 sd (catalogue variant)", horizon="1-3d")  # fmt: skip
def pa20_big(p, c):
    return _pa20_fin(p, c, _pa20(p, c, big=1.5))


@alpha(f"{_H}__loo", FAMILY, "PA20", "PA20 minus the stock's own contribution to the factor "
       "returns (leave-self-out: sum_k B_ik w_k H_ik y_i per day)", horizon="1-3d")  # fmt: skip
def pa20_loo(p, c):
    return _pa20_fin(p, c, _pa20(p, c, loo=True))


@alpha(f"{_H}__raw", FAMILY, "PA20", "The 2-session return of the stock explained by PCs 16-60 "
       "(sum B_ik f_k, no per-factor sd)", horizon="1-3d")  # fmt: skip
def pa20_raw(p, c):
    return _pa20_fin(p, c, _pa20(p, c, norm=False))


@alpha(f"{_H}__xspec", FAMILY, "PA20", "X2's form: the 2-session return explained by PCs 16-60 "
       "minus the stock's residual on all 60 PCs over the same days (catalogue: minus the "
       "own specific return)", horizon="1-3d")  # fmt: skip
def pa20_xspec(p, c):
    return _pa20_fin(p, c, _pa20(p, c, norm=False, spec=1.0))


@alpha(f"{_H}__z", FAMILY, "PA20", "PA20 with loadings per unit of the stock's sd (correlation "
       "loadings, no tilt to volatile names)", horizon="1-3d")  # fmt: skip
def pa20_z(p, c):
    return _pa20_fin(p, c, _pa20(p, c, unit="z"))


@alpha(f"{_H}__1530", FAMILY, "PA20", "PA20 with the partial day t to 15:30 as the newer of the "
       "2 days (factor returns from close t-1 to 15:30 on the same loadings)",
       horizon="1-3d")  # fmt: skip
def pa20_1530(p, c):
    return _pa20_fin(p, c, _pa20(p, c, snap=True))


@alpha(f"{_H}__1530_n1", FAMILY, "PA20", "PA20 on the partial day t alone (factor returns from "
       "close t-1 to 15:30)", horizon="1-3d")  # fmt: skip
def pa20_1530_n1(p, c):
    return _pa20_fin(p, c, _pa20(p, c, n=1, snap=True))


# ---- controls: 12-1 momentum and industry momentum at the round-2 timing (bars to t-1)


def _pa20_mom(p, c: Ctx) -> np.ndarray:
    def f():
        s = ops.delay(ops.ts_sum(c.lr, 231, 184), 21)
        return ops.delay(s / ops.ts_std(c.lr, 252, 200), 1)

    return c.get("r2pa20_mom", f)


@alpha(f"{_H}__mom_ctrl", FAMILY, "PA20", "Control: 12-1 momentum (sum of log returns t-252 .. "
       "t-22 over the 252-session sd), bars to t-1", horizon="1-3m")  # fmt: skip
def pa20_mom_ctrl(p, c):
    return _pa20_mom(p, c)


@alpha(f"{_H}__indmom_ctrl", FAMILY, "PA20", "Control: industry momentum, the 2-digit SIC "
       "members' mean 12-1 log return, bars to t-1; market-neutral (industry neutralisation "
       "would remove it)", neutral="market+style", horizon="1-3m")  # fmt: skip
def pa20_indmom_ctrl(p, c):
    s = ops.delay(ops.ts_sum(c.lr, 231, 184), 22)
    return c.group_mean(s)


# ---- transient baskets from recent co-movement (diagnosis of the 252-session PCA on ex
# rows: only about 11 eigenvalues exceed the Marchenko-Pastur edge (~14.5 for 1,985 names);
# PCs 16-60 sit inside the noise bulk (eigenvalues 11.6 to 6.1) and are as spread out as
# random vectors (about 590 effective names, n / 3 for a random vector); their factor returns'
# autocorrelation is +0.005 to +0.008 at lag 1 and about 0 or negative at lags 2-5, the lags a
# score on bars to t-1 trades). A transient theme should show in the recent residual
# co-movement instead: every 5 sessions, PCA of the last L = 63 sessions of PA5's e^pca (the
# residual on the top 15 factors, loadings through s - 1), components above the MP edge for
# (n, L), at most kmax, each spread over at least 20 effective names.


def _pa20_trans_rebuilds(p, c: Ctx, L: int = 63, every: int = 5, kmax: int = 5) -> list[dict]:
    """As ``_pa20_rebuilds`` on the residual e^pca: rebuild r (rows 251 + every k) takes the
    names with at least 0.8 L residuals in rows r - L + 1 .. r, each day clipped to the median
    +- 5 robust sd, standardised; components with eigenvalue above (1 + sqrt(n / L))^2 and
    1 / sum v^4 >= 20, at most ``kmax``. ``F`` (rows r - 62 .. r + every - 1) and ``F15`` are
    the OLS of e (e15 for the partial day) on [1, B]; ``g`` / ``g15`` the leave-self-out
    weights over all kept components."""

    def build():
        e = _pa5_engine(p, c)["e"]
        e15 = _pa5_engine(p, c, snap=True)["e15"]
        s0 = max(c.start_row - 10, _PA5_FIRST + L + 1)
        r = _PA5_FIRST + max((s0 - 1 - _PA5_FIRST) // every, 0) * every
        out = []
        while r < p.T - 1:
            E = np.asarray(e[r - L + 1 : r + 1], dtype=np.float64)
            qc = np.flatnonzero(p.primary[r] & (np.isfinite(E).sum(0) >= 0.8 * L))
            if len(qc) < 100:
                r += every
                continue
            Em = E[:, qc]
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                med = np.nanmedian(Em, 1, keepdims=True)
                mad = 1.4826 * np.nanmedian(np.abs(Em - med), 1, keepdims=True)
                Em = np.clip(Em, med - 5 * mad, med + 5 * mad)
                mu = np.nanmean(Em, 0)
                sd = np.sqrt(np.nanmean((Em - mu) ** 2, 0))
            sd = np.where(sd > 0, sd, 1.0)
            Z = np.where(np.isfinite(Em), (Em - mu) / sd, 0.0)
            _, sv, Vt = np.linalg.svd(Z, full_matrices=False)
            ev = sv**2 / L
            n = len(qc)
            eff = 1.0 / (Vt**4).sum(1)
            keep = np.flatnonzero((ev > (1 + np.sqrt(n / L)) ** 2) & (eff >= 20))[:kmax]
            K = len(keep)
            if K == 0:
                r += every
                continue
            B = (Vt[keep] * sd).T
            kb = np.ones(K, dtype=bool)
            last = min(r + every, p.T - 1)
            rows = np.arange(r - _PA20_SDW + 1, last)
            F = np.full((len(rows), K + 1), np.nan)
            for j, s in enumerate(rows[rows <= r]):
                y = np.asarray(e[s, qc], dtype=np.float64)
                F[j] = _pa20_fit(y, np.isfinite(y) & p.primary[s, qc], B, kb, None, 20)[0]
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                fsd = np.nanstd(F[:_PA20_SDW, 1:], 0, ddof=1)
            w = np.where(fsd > 0, 1.0 / fsd, np.nan)
            g = np.full((len(rows), n), np.nan, dtype=np.float32)
            for j, s in enumerate(rows):
                if s < r - _PA20_NMAX + 1:
                    continue
                y = np.asarray(e[s, qc], dtype=np.float64)
                F[j], g[j] = _pa20_fit(y, np.isfinite(y) & p.primary[s, qc], B, kb, w, 20)
            srv = np.arange(r + 1, last + 1)
            F15 = np.full((len(srv), K + 1), np.nan)
            g15 = np.full((len(srv), n), np.nan, dtype=np.float32)
            for j, t in enumerate(srv):
                y = np.asarray(e15[t, qc], dtype=np.float64)
                F15[j], g15[j] = _pa20_fit(y, np.isfinite(y) & p.primary[t, qc], B, kb, w, 20)
            out.append(dict(r=r, qc=qc, B=B.astype(np.float32), sd=sd.astype(np.float32),
                            ev=ev[keep].astype(np.float32), w=w, F=F, F15=F15, g=g, g15=g15,
                            rows=rows, srv=srv, src="e"))  # fmt: skip
            r += every
        return out

    key = f"r2pa20_trans{L}_{every}_{kmax}"
    if key not in c._cache:
        with np.errstate(invalid="ignore", divide="ignore"):
            c._cache[key] = build()
    return c._cache[key]


def _pa20_tr(p, c: Ctx, L: int = 63, every: int = 5, kmax: int = 5, **kw) -> np.ndarray:
    return _pa20(p, c, band="all", rb=_pa20_trans_rebuilds(p, c, L, every, kmax), **kw)


@alpha(f"{_H}__tr", FAMILY, "PA20", "Transient baskets: continuation of the eigenportfolios of "
       "the last 63 sessions' PCA residual (top 15 out; components above the MP edge, at most "
       "5, rebuilt every 5 sessions), 2-session factor moves over sd, own contribution "
       "removed; bars to t-1", horizon="1-3d")  # fmt: skip
def pa20_tr(p, c):
    return _pa20_fin(p, c, _pa20_tr(p, c, loo=True))


@alpha(f"{_H}__tr_nl", FAMILY, "PA20", "__tr without removing the stock's own contribution",
       horizon="1-3d")  # fmt: skip
def pa20_tr_nl(p, c):
    return _pa20_fin(p, c, _pa20_tr(p, c))


@alpha(f"{_H}__tr_1530", FAMILY, "PA20", "__tr with the partial day t to 15:30 as the newer of "
       "the 2 days (residual of close t-1 to 15:30 on the same loadings)",
       horizon="1-3d")  # fmt: skip
def pa20_tr_1530(p, c):
    return _pa20_fin(p, c, _pa20_tr(p, c, snap=True, loo=True))


# ---- second reading of the diagnosis: the only positive autocorrelation is at lag 1
# (factor return of t predicting t + 1), which only the partial day can reach; the main
# factors (PCs 1-15) have the most of it (+0.017 at lag 1, +0.020 from the partial day t to
# t + 1, against +0.006 / +0.009 for PCs 16-60)


@alpha(f"{_H}__top_1530", FAMILY, "PA20", "Control: continuation of PCs 1-15 with the partial "
       "day t to 15:30 as the newer of the 2 days", horizon="1-3d")  # fmt: skip
def pa20_top_1530(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band="top", snap=True))


@alpha(f"{_H}__top_1530_n1", FAMILY, "PA20", "Control: continuation of PCs 1-15 on the partial "
       "day t alone", horizon="1-3d")  # fmt: skip
def pa20_top_1530_n1(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band="top", n=1, snap=True))


# ---- third batch. The 252-session forms are flat or negative (main -0.44 at h0, 0.06 at
# h60; leave-self-out -0.53, so the loss is not the stock's own return in the factor returns:
# mid factors revert at lags 2-5, as the autocorrelations said). Only X2's form (__xspec,
# 1.02) earns, through its own-residual leg: control for it. The main factors and PCs 31-60
# earn something only when smoothed to h60: try a month of factor returns.


@alpha(f"{_H}__spec", FAMILY, "PA20", "Control for __xspec: minus the stock's residual on all "
       "60 PCs over the last 2 sessions (return units), no factor leg", horizon="1-3d")  # fmt: skip
def pa20_spec(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band="none", norm=False, spec=1.0))


@alpha(f"{_H}__n21", FAMILY, "PA20", "PA20 on 21-session factor returns of PCs 16-60 (theme "
       "momentum at a month)", horizon="1-4w")  # fmt: skip
def pa20_n21(p, c):
    return _pa20_fin(p, c, _pa20(p, c, n=21))


@alpha(f"{_H}__top_n21", FAMILY, "PA20", "Control: 21-session factor momentum of PCs 1-15",
       horizon="1-4w")  # fmt: skip
def pa20_top_n21(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band="top", n=21))


# ---- fourth batch. Mid-spectrum factors do not continue even from the partial day (__1530:
# 0.01 at h0), but the main factors do: PCs 1-15 with the partial day give 0.61 at h0
# styled, 0.80 after momentum and reversal. The evaluator's risk model is sic2 plus beta,
# volatility and size, so every statistical factor but the market is "below the risk model".
# Which ranks carry it? (lag-1 autocorrelation by rank, ex: PC1 -0.03, PCs 2-15 mostly
# +0.02 to +0.07; about 11 eigenvalues above the MP edge.)


@alpha(f"{_H}__k2_15_1530", FAMILY, "PA20", "Continuation of PCs 2-15 (market factor out) with "
       "the partial day t to 15:30 as the newer of the 2 days", horizon="1-3d")  # fmt: skip
def pa20_k2_15_1530(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band=(1, 15), snap=True))


@alpha(f"{_H}__edge_1530", FAMILY, "PA20", "Continuation of PCs 2 .. the last eigenvalue above "
       "the Marchenko-Pastur edge (about 11), partial day as the newer of 2 days",
       horizon="1-3d")  # fmt: skip
def pa20_edge_1530(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band="edge", snap=True))


@alpha(f"{_H}__k2_5_1530", FAMILY, "PA20", "Continuation of PCs 2-5 with the partial day as "
       "the newer of 2 days", horizon="1-3d")  # fmt: skip
def pa20_k2_5_1530(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band=(1, 5), snap=True))


@alpha(f"{_H}__k6_15_1530", FAMILY, "PA20", "Continuation of PCs 6-15 (the lower main factors, "
       "nearest the catalogue's band) with the partial day as the newer of 2 days",
       horizon="1-3d")  # fmt: skip
def pa20_k6_15_1530(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band=(5, 15), snap=True))


@alpha(f"{_H}__k2_30_1530", FAMILY, "PA20", "Continuation of PCs 2-30 with the partial day as "
       "the newer of 2 days (does the upper mid band add to the main factors?)",
       horizon="1-3d")  # fmt: skip
def pa20_k2_30_1530(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band=(1, 30), snap=True))


@alpha(f"{_H}__k2_15_1530_n1", FAMILY, "PA20", "__k2_15_1530 on the partial day t alone "
       "(window plateau)", horizon="1-3d")  # fmt: skip
def pa20_k2_15_1530_n1(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band=(1, 15), n=1, snap=True))


@alpha(f"{_H}__k2_15_1530_n3", FAMILY, "PA20", "__k2_15_1530 over 3 days: 2 full sessions and "
       "the partial day t (window plateau)", horizon="1-3d")  # fmt: skip
def pa20_k2_15_1530_n3(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band=(1, 15), n=3, snap=True))


@alpha(f"{_H}__k2_15", FAMILY, "PA20", "__k2_15_1530 at the catalogue's timing (2 full sessions "
       "to t-1): does the main-factor continuation need the partial day?",
       horizon="1-3d")  # fmt: skip
def pa20_k2_15(p, c):
    return _pa20_fin(p, c, _pa20(p, c, band=(1, 15)))


# --------------------------------------------------------------------------- PA25
#
# PA25 ``cluster_rel_rev``: clusters built from residual correlations group true substitutes
# across SIC lines; a stock's move away from its cluster mean over a few days is mostly
# liquidity and reverts (Cartea, Cucuringu & Jin 2023; Avellaneda & Lee 2010). Report:
# docs/alpha_research/reports/px_stat_arb/PA25.md.
#
# Inputs (catalogue shared definitions): x = ln(1 + ret) (NaN on ret_suspect); mkt = the
# equal-weighted mean of x over U; beta = 0.7 b + 0.3 with b the 252-session OLS slope of xw on
# mkt (at least 126), estimated through s - 1; e^mkt_s = x_s - beta mkt_s.
# Groups, re-formed at PA5's rebuild rows r (every 21 sessions, from the 252 sessions of xw
# ending r) and serving score rows r + 1 .. r + 21:
#   c12 / c4: PA5's residual-correlation clusters of about 12 / 4 names (``_pa5_rebuilds``,
#     clusters under 4 names unassigned), leave-one-out mean over at least 3 others;
#   c3 / c2: the same clustering (``_pa5_clusters`` on the same shrunk residual correlation
#     matrix) cut to about n / 3 and n / 2 groups, groups of 2 or more kept, at least 1 other;
#   p1 / p3 / p10: the stock's own top-k residual-correlation peers, weights proportional to
#     the correlation (a peer list, not a mutually consistent group);
#   sic: the other members of the stock's sic2 among the same names (at least 5): the
#     catalogue's doubt test, reversal demeaned within sic2.
# For a score row t the group serving t is held fixed over the whole window (a frozen spread):
# gap_s = e^mkt_s - group mean of e^mkt_s, s <= t - 1. Score forms: (a) minus the OU s-score
# of gap (60 sessions, cumulative sum, valid for 0 < b < 1), half-life at most 15; (b) minus
# the 5-session sum of gap over its 63-session sd x sqrt 5. ``__1530`` forms replace the oldest
# day by the partial day t to 15:30 (the same gap on the 15:30 return, same beta and group).
# Then PA1's guards (STALE, YOUNG, PIN), demeaning and +-3 robust-sd winsorising.

_P = "r2_pa25_cluster_rel_rev"
_PA25_PEERS = {"p1": 1, "p3": 3, "p10": 10}
_PA25_SMALL = {"c2": (2, 2), "c3": (3, 2), "c3m4": (3, 4), "c4m2": (4, 2)}  # (size, smallest)
_PA25_PA5 = {"c12": 12, "c6": 6, "c4": 4}


def _pa25_x15(p, c: Ctx) -> np.ndarray:
    """(T, N) row t: log return from the close of t - 1 to 15:30 of t."""

    def f():
        with np.errstate(invalid="ignore"):
            return np.log1p(np.asarray(c.r_1530, dtype=np.float64))

    return c.get("r2pa25_x15", f)


def _pa25_mkt(p, c: Ctx, snap: bool = False) -> np.ndarray:
    """(T,) equal-weighted mean over U of x (``snap``: of the 15:30 log return)."""

    def f():
        x = _pa25_x15(p, c) if snap else _x(p, c)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            return np.nanmean(np.where(p.primary, x, np.nan), axis=1).astype(np.float32)

    return c.get(f"r2pa25_mkt{'15' if snap else ''}", f)


def _pa25_beta(p, c: Ctx) -> np.ndarray:
    """Row s: 0.7 b + 0.3, b the 252-session OLS slope of xw on mkt through s - 1."""

    def f():
        b = ops.ts_beta(_xw(p, c), _pa25_mkt(p, c), 252, 126)
        return 0.7 * ops.delay(b, 1) + 0.3

    return c.get("r2pa25_beta", f)


def _pa25_emkt(p, c: Ctx, snap: bool = False) -> np.ndarray:
    """(T, N) e^mkt of day s (``snap``: of the partial day s to 15:30, same beta)."""

    def f():
        x = _pa25_x15(p, c) if snap else _x(p, c)
        return x - _pa25_beta(p, c) * _pa25_mkt(p, c, snap)[:, None]

    return c.get(f"r2pa25_emkt{'15' if snap else ''}", f)


def _pa25_rebuilds(p, c: Ctx) -> dict:
    """{r: {qc, c2, c3, pidx, pw}} at PA5's rebuild rows: the same names and shrunk residual
    correlation matrix as ``_pa5_rebuilds``; labels of ``_pa5_clusters`` cut to about n / 2
    and n / 3 groups (groups of 2 or more kept; ``c3m4``: n / 3, 4 or more; ``c4m2``: n / 4,
    2 or more), and each name's top-10 peers by residual
    correlation (``pidx`` column indices into qc, ``pw`` the correlations, descending)."""

    def build():
        xw = _xw(p, c)
        s0 = max(c.start_row - 260, _PA5_FIRST + 1)
        r = _PA5_FIRST + max((s0 - 1 - _PA5_FIRST) // _PA5_EVERY, 0) * _PA5_EVERY
        out = {}
        while r < p.T - 1:
            X = xw[r - _PA5_WIN + 1 : r + 1].astype(np.float64)
            okc = p.primary[r] & (np.isfinite(X).sum(0) >= 200)
            qc = np.flatnonzero(okc)
            if len(qc) >= 40:
                Xm = X[:, qc]
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", RuntimeWarning)
                    mu = np.nanmean(Xm, 0)
                    sd = np.sqrt(np.nanmean((Xm - mu) ** 2, 0))
                sd = np.where(sd > 0, sd, 1.0)
                Z = np.where(np.isfinite(Xm), (Xm - mu) / sd, 0.0)
                k = min(_PA5_K, len(qc) // 4)
                _, _, Vt = np.linalg.svd(Z, full_matrices=False)
                V = Vt[:k]
                E = Z - (Z @ V.T) @ V
                E -= E.mean(0)
                cov = E.T @ E
                dd = np.sqrt(np.diag(cov))
                dd = np.where(dd > 0, dd, 1.0)
                R = 0.8 * cov / np.outer(dd, dd)
                np.fill_diagonal(R, 1.0)
                d = {"qc": qc}
                for g, (sz, sm) in _PA25_SMALL.items():
                    d[g] = _pa5_clusters(R, float(sz), int(round(40 * sz / 12)), sm)[0]
                Rn = R.copy()
                np.fill_diagonal(Rn, -np.inf)
                kk = min(10, len(qc) - 1)
                idx = np.argpartition(-Rn, kk - 1, axis=1)[:, :kk]
                rho = np.take_along_axis(Rn, idx, 1)
                o = np.argsort(-rho, axis=1)
                d["pidx"] = np.take_along_axis(idx, o, 1)
                d["pw"] = np.take_along_axis(rho, o, 1)
                out[r] = d
            r += _PA5_EVERY
        return out

    key = "r2pa25_rebuilds"
    if key not in c._cache:
        c._cache[key] = build()
    return c._cache[key]


def _pa25_groups(p, c: Ctx, grp: str) -> dict:
    """{r: (qc, kind, data, need)}: ``lab`` (labels, -1 unassigned) or ``peer`` ((idx, w))."""
    if grp in _PA25_PA5 or grp == "sic":
        rb = _pa5_rebuilds(p, c, _PA25_PA5.get(grp, 12))
        if grp == "sic":
            return {r: (qc, "lab", sic, 5) for r, (qc, _, _, _, sic) in rb.items()}
        return {r: (qc, "lab", lab, 3) for r, (qc, _, lab, _, _) in rb.items()}
    rb = _pa25_rebuilds(p, c)
    if grp in _PA25_SMALL:
        need = _PA25_SMALL[grp][1] - 1
        return {r: (d["qc"], "lab", d[grp], need) for r, d in rb.items()}
    k = _PA25_PEERS[grp]
    need = max(1, (k + 1) // 2)
    return {r: (d["qc"], "peer", (d["pidx"][:, :k], np.clip(d["pw"][:, :k], 0.0, None)), need)
            for r, d in rb.items()}  # fmt: skip


def _pa25_pm(E: np.ndarray, kind: str, a, need: int) -> np.ndarray:
    """(rows, n) group mean of E for each name, leaving the name out; NaN below ``need``."""
    ok = np.isfinite(E)
    E0 = np.where(ok, E, 0.0)
    okf = ok.astype(np.float64)
    if kind == "lab":
        lab = np.asarray(a, dtype=np.int64)
        G = int(lab.max()) + 1 if (lab >= 0).any() else 0
        li = np.where(lab >= 0, lab, G)
        M = np.zeros((len(lab), G + 1))
        M[np.arange(len(lab)), li] = 1.0
        S, C = E0 @ M, okf @ M
        Si, ni = S[:, li] - E0, C[:, li] - okf
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where((lab >= 0)[None, :] & (ni >= need), Si / ni, np.nan)
    idx, w = a
    W = w[None] * ok[:, idx]
    S = (E0[:, idx] * W).sum(-1)
    Ws = W.sum(-1)
    n = (ok[:, idx] & (w[None] > 0)).sum(-1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where((n >= need) & (Ws > 0), S / Ws, np.nan)


def _pa25_sd(v: np.ndarray, need: int = 40) -> np.ndarray:
    ok = np.isfinite(v)
    n = ok.sum(0)
    v0 = np.where(ok, v, 0.0)
    with np.errstate(invalid="ignore", divide="ignore"):
        mu = v0.sum(0) / n
        sd = np.sqrt(((v0 - mu) ** 2 * ok).sum(0) / (n - 1))
    return np.where((n >= need) & (sd > 0), sd, np.nan)


_PA25_KEYS = ("s5", "s15", "g15", "sd", "ou", "hl", "ou15", "dz", "cm5", "cm15", "sdcm", "cabs")


def _pa25_build(p, c: Ctx, grp: str, keys: tuple[str, ...]) -> dict[str, np.ndarray]:
    """(T, N) at the score row t, group frozen at the one serving t: ``s5`` (sum of gap over
    rows t - 5 .. t - 1), ``s15`` (rows t - 4 .. t - 1 plus the 15:30 gap of t), ``g15`` (the
    15:30 gap of t alone), ``sd`` (sd of gap over rows t - 63 .. t - 1, at least 40), ``ou`` /
    ``hl`` (OU s-score and half-life of gap over rows t - 60 .. t - 1, at least 48 finite; NaN
    unless 0 < b < 1), ``ou15`` (the same s-score with the 15:30 gap added to X_last), ``dz``
    ((X_last - mean X) / sd X of the same cumulative gap, no AR fit), ``cm5`` / ``cm15`` /
    ``sdcm`` (the same
    sums and sd of the group mean itself) and ``cabs`` (|sum of the group mean over rows
    t - 21 .. t - 1|, at least 15 finite)."""
    G = _pa25_groups(p, c, grp)
    e = _pa25_emkt(p, c)
    snap = any(k in ("s15", "g15", "ou15", "cm15") for k in keys)
    e15 = _pa25_emkt(p, c, True) if snap else None
    T, N = e.shape
    out = {k: np.full((T, N), np.nan, dtype=c.float_dtype) for k in keys}
    L = 60
    for r, (qc, kind, a, need) in G.items():
        t0, t1 = r + 1, min(r + 1 + _PA5_EVERY, T)
        if t1 <= c.start_row - 5 or t0 >= t1:
            continue
        a0 = max(t0 - 1 - 62, 0)
        E = np.asarray(e[a0 : t1 - 1, qc], dtype=np.float64)
        pm = _pa25_pm(E, kind, a, need)
        gap = E - pm
        if snap:
            E15 = np.asarray(e15[t0:t1, qc], dtype=np.float64)
            pm15 = _pa25_pm(E15, kind, a, need)
            g15 = E15 - pm15
        for t in range(t0, t1):
            j = t - 1 - a0
            if j < L - 1:
                continue
            res = {}
            if "s5" in keys:
                res["s5"] = gap[j - 4 : j + 1].sum(0)
            if "s15" in keys:
                res["s15"] = gap[j - 3 : j + 1].sum(0) + g15[t - t0]
            if "g15" in keys:
                res["g15"] = g15[t - t0]
            if "sd" in keys:
                res["sd"] = _pa25_sd(gap[max(j - 62, 0) : j + 1])
            if any(k in keys for k in ("ou", "hl", "ou15")):
                w = gap[j - L + 1 : j + 1]
                fin = np.isfinite(w)
                X = np.cumsum(np.where(fin, w, 0.0), 0)
                xp, xn = X[:-1], X[1:]
                mp, mn = xp.mean(0), xn.mean(0)
                dp, dn = xp - mp, xn - mn
                sxx, sxy, syy = (dp * dp).sum(0), (dp * dn).sum(0), (dn * dn).sum(0)
                with np.errstate(invalid="ignore", divide="ignore"):
                    b = sxy / sxx
                    m = (mn - b * mp) / (1 - b)
                    vz = (syy - b * sxy) / (L - 1)
                    seq = np.sqrt(vz / (1 - b * b))
                    val = (fin.sum(0) >= 0.8 * L) & (sxx > 0) & (b > 0) & (b < 1) & (vz > 0)
                    res["ou"] = np.where(val, (X[-1] - m) / seq, np.nan)
                    res["hl"] = np.where(val, np.log(2.0) / -np.log(np.where(val, b, 0.5)), np.nan)
                    if "ou15" in keys:
                        res["ou15"] = np.where(val, (X[-1] + g15[t - t0] - m) / seq, np.nan)
            if "dz" in keys:
                w = gap[j - L + 1 : j + 1]
                fin = np.isfinite(w)
                X = np.cumsum(np.where(fin, w, 0.0), 0)
                sx = X.std(0, ddof=1)
                with np.errstate(invalid="ignore", divide="ignore"):
                    res["dz"] = np.where((fin.sum(0) >= 0.8 * L) & (sx > 0),
                                         (X[-1] - X.mean(0)) / sx, np.nan)  # fmt: skip
            if "cm5" in keys:
                res["cm5"] = pm[j - 4 : j + 1].sum(0)
            if "cm15" in keys:
                res["cm15"] = pm[j - 3 : j + 1].sum(0) + pm15[t - t0]
            if "sdcm" in keys:
                res["sdcm"] = _pa25_sd(pm[max(j - 62, 0) : j + 1])
            if "cabs" in keys:
                w = pm[max(j - 20, 0) : j + 1]
                n = np.isfinite(w).sum(0)
                res["cabs"] = np.where(n >= 15, np.abs(np.nansum(w, 0)), np.nan)
            for k in keys:
                out[k][t, qc] = res[k]
    return out


def _pa25_get(p, c: Ctx, grp: str, keys: tuple[str, ...]) -> dict[str, np.ndarray]:
    """Cached ``_pa25_build`` outputs (one pass builds every missing key)."""
    miss = tuple(k for k in keys if f"r2pa25_{grp}_{k}" not in c.cached_keys())
    if miss:
        for k, v in _pa25_build(p, c, grp, miss).items():
            c._cache[f"r2pa25_{grp}_{k}"] = v
    return {k: c._cache[f"r2pa25_{grp}_{k}"] for k in keys}


def _pa25_z(p, c: Ctx, grp: str, snap: bool = False) -> np.ndarray:
    """Form (b) before the sign: the 5-day gap sum over sd x sqrt 5."""
    F = _pa25_get(p, c, grp, ("s15" if snap else "s5", "sd"))
    with np.errstate(invalid="ignore", divide="ignore"):
        return F["s15" if snap else "s5"] / (F["sd"] * np.sqrt(5.0))


def _pa25_ou(p, c: Ctx, grp: str, max_hl: float | None = 15.0, snap: bool = False):
    """Form (a) before the sign: the OU s-score of gap, NaN above the half-life cap."""
    F = _pa25_get(p, c, grp, ("ou15" if snap else "ou", "hl"))
    s = F["ou15" if snap else "ou"]
    return s if max_hl is None else np.where(F["hl"] <= max_hl, s, np.nan)


def _pa25_fin(p, c: Ctx, score: np.ndarray) -> np.ndarray:
    return _pa5_fin(p, c, score)


# ---- batch 1: the catalogue's forms at its cluster size (about 12) and the controls


@alpha(_P, FAMILY, "PA25", "Minus the 60-session OU s-score of the gap between the stock's "
       "market residual e^mkt and its residual-correlation cluster's leave-one-out mean "
       "(clusters of ~12, frozen), half-life <= 15; bars to t-1", horizon="1-2w")  # fmt: skip
def pa25_main(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c12"))


@alpha(f"{_P}__ou_nohl", FAMILY, "PA25", "PA25 (a) without the half-life gate (does the gate "
       "add anything?)", horizon="1-2w")  # fmt: skip
def pa25_ou_nohl(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c12", None))


@alpha(f"{_P}__sum5", FAMILY, "PA25", "Variant (b): minus the 5-session sum of the gap to the "
       "cluster (~12) over its 63-session sd x sqrt 5; bars to t-1", horizon="1w")  # fmt: skip
def pa25_sum5(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "c12"))


@alpha(f"{_P}__mom", FAMILY, "PA25", "Variant (d): (b) plus 0.5 x the 5-session sum of the "
       "cluster's leave-one-out mean e^mkt over its sd x sqrt 5 (cluster-momentum hedge)",
       horizon="1w")  # fmt: skip
def pa25_mom(p, c):
    F = _pa25_get(p, c, "c12", ("cm5", "sdcm"))
    with np.errstate(invalid="ignore", divide="ignore"):
        zc = F["cm5"] / (F["sdcm"] * np.sqrt(5.0))
    return _pa25_fin(p, c, -_pa25_z(p, c, "c12") + 0.5 * np.where(np.isfinite(zc), zc, 0.0))


@alpha(f"{_P}__theme", FAMILY, "PA25", "Variant (e): (b) times the cross-sectional rank (0-1] "
       "of the cluster's absolute 21-session move (laggards inside a moving theme)",
       horizon="1w")  # fmt: skip
def pa25_theme(p, c):
    z = -_pa25_z(p, c, "c12")
    cabs = _pa25_get(p, c, "c12", ("cabs",))["cabs"]
    rk = ops.cs_rank(np.where(np.isfinite(z), cabs, np.nan)) + 0.5
    return _pa25_fin(p, c, z * rk)


@alpha(f"{_P}__ctrl_sic", FAMILY, "PA25", "Control (doubt test): minus the 5-session sum of "
       "e^mkt less its sic2 leave-one-out mean (at least 5 others, same names) over sd x "
       "sqrt 5", horizon="1w")  # fmt: skip
def pa25_ctrl_sic(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "sic"))


def _pa25_e5(p, c: Ctx, snap: bool = False) -> np.ndarray:
    e = _pa25_emkt(p, c)
    s = ops.delay(ops.ts_sum(e, 4 if snap else 5, 4 if snap else 5), 1)
    if snap:
        s = s + _pa25_emkt(p, c, True)
    sd = ops.delay(ops.ts_std(e, 63, 40), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return s / (sd * np.sqrt(5.0))


@alpha(f"{_P}__ctrl_e5", FAMILY, "PA25", "Control: minus the 5-session sum of e^mkt over its sd "
       "x sqrt 5 (no cluster), on the names with a cluster gap (~12)", horizon="1w")  # fmt: skip
def pa25_ctrl_e5(p, c):
    ok = np.isfinite(_pa25_z(p, c, "c12"))
    return _pa25_fin(p, c, np.where(ok, -_pa25_e5(p, c), np.nan))


@alpha(f"{_P}__ctrl_rev5", FAMILY, "PA25", "Control: plain 5-day reversal, minus the sum of x "
       "over the last 5 sessions (guards as PA25)", horizon="1w")  # fmt: skip
def pa25_ctrl_rev5(p, c):
    return _pa25_fin(p, c, -ops.delay(ops.ts_sum(_x(p, c), 5, 5), 1))


# ---- batch 2: group size (PA5: tight clusters of ~4 work, size 12 loses on the local leg)


@alpha(f"{_P}__sum5_c4", FAMILY, "PA25", "(b) with PA5's clusters of about 4 names",
       horizon="1w")  # fmt: skip
def pa25_sum5_c4(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "c4"))


@alpha(f"{_P}__sum5_c3", FAMILY, "PA25", "(b) with clusters cut to about n / 3 (groups of 2 "
       "or more)", horizon="1w")  # fmt: skip
def pa25_sum5_c3(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "c3"))


@alpha(f"{_P}__sum5_c2", FAMILY, "PA25", "(b) with clusters cut to about n / 2 (mostly pairs "
       "and triples)", horizon="1w")  # fmt: skip
def pa25_sum5_c2(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "c2"))


@alpha(f"{_P}__sum5_p1", FAMILY, "PA25", "(b) against the single most correlated residual peer "
       "(a pair per stock)", horizon="1w")  # fmt: skip
def pa25_sum5_p1(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "p1"))


@alpha(f"{_P}__sum5_p3", FAMILY, "PA25", "(b) against the correlation-weighted mean of the top 3 "
       "residual-correlation peers", horizon="1w")  # fmt: skip
def pa25_sum5_p3(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "p3"))


@alpha(f"{_P}__sum5_p10", FAMILY, "PA25", "(b) against the top 10 residual-correlation peers "
       "(the rx_stat_pcpeer peer list at 5 sessions)", horizon="1w")  # fmt: skip
def pa25_sum5_p10(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "p10"))


@alpha(f"{_P}__c4", FAMILY, "PA25", "PA25 (a) (OU s-score, half-life <= 15) with clusters of "
       "about 4 names", horizon="1-2w")  # fmt: skip
def pa25_c4(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c4"))


@alpha(f"{_P}__c2", FAMILY, "PA25", "PA25 (a) with clusters cut to about n / 2", horizon="1-2w")
def pa25_c2(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c2"))


# ---- batch 3: the partial day t to 15:30 (PA5: the 15:30 form is the strongest at h0)


@alpha(f"{_P}__1530", FAMILY, "PA25", "(b) at size ~12 with the last 4 full sessions plus the "
       "partial day t to 15:30", horizon="1w")  # fmt: skip
def pa25_1530(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "c12", True))


@alpha(f"{_P}__1530_c4", FAMILY, "PA25", "(b) with the partial day t and clusters of ~4",
       horizon="1w")  # fmt: skip
def pa25_1530_c4(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "c4", True))


@alpha(f"{_P}__1530_c2", FAMILY, "PA25", "(b) with the partial day t and clusters cut to n / 2",
       horizon="1w")  # fmt: skip
def pa25_1530_c2(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "c2", True))


@alpha(f"{_P}__1530_p3", FAMILY, "PA25", "(b) with the partial day t against the top 3 "
       "residual-correlation peers", horizon="1w")  # fmt: skip
def pa25_1530_p3(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "p3", True))


@alpha(f"{_P}__ctrl_sic_1530", FAMILY, "PA25", "Control: the sic2-demeaned reversal with the "
       "partial day t", horizon="1w")  # fmt: skip
def pa25_ctrl_sic_1530(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "sic", True))


@alpha(f"{_P}__ctrl_rev5_1530", FAMILY, "PA25", "Control: plain reversal over the last 4 full "
       "sessions plus the partial day t", horizon="1w")  # fmt: skip
def pa25_ctrl_rev5_1530(p, c):
    s = ops.delay(ops.ts_sum(_x(p, c), 4, 4), 1) + _pa25_x15(p, c)
    return _pa25_fin(p, c, -s)


@alpha(f"{_P}__ctrl_pcpeer1_1530", FAMILY, "PA25", "Control (rx_stat_pcpeer_rev1 at decision-1 "
       "timing): minus the partial day t's gap to the top 10 residual-correlation peers",
       horizon="1d")  # fmt: skip
def pa25_ctrl_pcpeer1_1530(p, c):
    return _pa25_fin(p, c, -_pa25_get(p, c, "p10", ("g15",))["g15"])


@alpha(f"{_P}__ou1530", FAMILY, "PA25", "PA25 (a) at size ~12 with the 15:30 gap of day t added "
       "to the last cumulative value (fit through t-1)", horizon="1-2w")  # fmt: skip
def pa25_ou1530(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c12", snap=True))


@alpha(f"{_P}__ou1530_c4", FAMILY, "PA25", "PA25 (a) with clusters of ~4 and the 15:30 gap of "
       "day t added to the last cumulative value", horizon="1-2w")  # fmt: skip
def pa25_ou1530_c4(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c4", snap=True))


@alpha(f"{_P}__ou1530_c2", FAMILY, "PA25", "PA25 (a) with clusters cut to n / 2 and the 15:30 "
       "gap of day t", horizon="1-2w")  # fmt: skip
def pa25_ou1530_c2(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c2", snap=True))


# ---- batch 4 (diagnosis: the OU form at size ~4 is the best, 1.57 at h0 against 0.98 at
# size 12 and 1.25 at n / 2; the 5-session sum gains less from size (0.78 -> ~1.05). Tests:
# the size plateau of the OU form, the half-life gate's plateau, and [exJ])


@alpha(f"{_P}__c6", FAMILY, "PA25", "PA25 (a) with PA5's clusters of about 6 names",
       horizon="1-2w")  # fmt: skip
def pa25_c6(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c6"))


@alpha(f"{_P}__c3", FAMILY, "PA25", "PA25 (a) with clusters cut to about n / 3 (groups of 2 or "
       "more)", horizon="1-2w")  # fmt: skip
def pa25_c3(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c3"))


@alpha(f"{_P}__c4_hl10", FAMILY, "PA25", "__c4 with the half-life capped at 10 sessions",
       horizon="1-2w")  # fmt: skip
def pa25_c4_hl10(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c4", 10.0))


@alpha(f"{_P}__c4_hl30", FAMILY, "PA25", "__c4 with the half-life capped at 30 sessions",
       horizon="1-2w")  # fmt: skip
def pa25_c4_hl30(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c4", 30.0))


@alpha(f"{_P}__c4_nohl", FAMILY, "PA25", "__c4 without the half-life gate (any 0 < b < 1)",
       horizon="1-2w")  # fmt: skip
def pa25_c4_nohl(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c4", None))


@alpha(f"{_P}__c4_exj", FAMILY, "PA25", "__c4 with no position for 5 sessions after a JUMP day "
       "([exJ])", horizon="1-2w", gated=True)  # fmt: skip
def pa25_c4_exj(p, c):
    return ops.gate(_pa25_fin(p, c, -_pa25_ou(p, c, "c4")), ~_jump_recent(p, c))


# (diagnosis: is it the AR(1) fit and gate, or only a 60-session level? And the catalogue's
# prediction that clusters crossing sic2 lines work better)


@alpha(f"{_P}__dist_c4", FAMILY, "PA25", "Clusters of ~4: minus (X_last - mean X) / sd X of the "
       "60-session cumulative gap (the OU distance without the AR(1) fit or gate)",
       horizon="1-2w")  # fmt: skip
def pa25_dist_c4(p, c):
    return _pa25_fin(p, c, -_pa25_get(p, c, "c4", ("dz",))["dz"])


def _pa25_xsic(p, c: Ctx, grp: str = "c4") -> np.ndarray:
    """(T, N) bool at the score row t: the name's group (the one serving t) has a member in
    another sic2 (sic2 as of the rebuild row)."""

    def f():
        out = np.zeros((p.T, p.N), dtype=np.float32)
        rb = _pa5_rebuilds(p, c, _PA25_PA5[grp])
        for r, (qc, _, lab, _, sic) in rb.items():
            x = np.zeros(len(qc), dtype=bool)
            for g in np.unique(lab[lab >= 0]):
                m = lab == g
                if len(np.unique(sic[m])) > 1:
                    x[m] = True
            out[r + 1 : min(r + 1 + _PA5_EVERY, p.T), qc[x]] = 1.0
        return out

    return c.get(f"r2pa25_xsic_{grp}", f) > 0


@alpha(f"{_P}__c4_xsic", FAMILY, "PA25", "__c4 only for names whose cluster crosses sic2 lines "
       "(the catalogue's prediction: stronger there); flat otherwise", horizon="1-2w",
       gated=True)  # fmt: skip
def pa25_c4_xsic(p, c):
    return ops.gate(_pa25_fin(p, c, -_pa25_ou(p, c, "c4")), _pa25_xsic(p, c))


@alpha(f"{_P}__c4_insic", FAMILY, "PA25", "__c4 only for names whose cluster lies within one "
       "sic2 (the complement of __c4_xsic); flat otherwise", horizon="1-2w", gated=True)  # fmt: skip
def pa25_c4_insic(p, c):
    return ops.gate(_pa25_fin(p, c, -_pa25_ou(p, c, "c4")), ~_pa25_xsic(p, c))


@alpha(f"{_P}__1530_c3", FAMILY, "PA25", "(b) with the partial day t and clusters cut to n / 3",
       horizon="1w")  # fmt: skip
def pa25_1530_c3(p, c):
    return _pa25_fin(p, c, -_pa25_z(p, c, "c3", True))


@alpha(f"{_P}__ou1530_c3", FAMILY, "PA25", "PA25 (a) with clusters cut to n / 3 and the 15:30 "
       "gap of day t", horizon="1-2w")  # fmt: skip
def pa25_ou1530_c3(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c3", snap=True))


# ---- batch 5 (diagnosis: the half-life gate is a real filter at size 4: no gate / 30 / 15 /
# 10 give 1.37 / 1.57 / 1.57 / 1.75 at h0, and the plain distance without the fit 1.34.
# Tests: the gate's edge (5) and the 10-session gate at the other group sizes)


@alpha(f"{_P}__c4_hl5", FAMILY, "PA25", "__c4 with the half-life capped at 5 sessions",
       horizon="1w")  # fmt: skip
def pa25_c4_hl5(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c4", 5.0))


@alpha(f"{_P}__hl10", FAMILY, "PA25", "PA25 (a) at size ~12 with the half-life capped at 10",
       horizon="1-2w")  # fmt: skip
def pa25_hl10(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c12", 10.0))


@alpha(f"{_P}__c2_hl10", FAMILY, "PA25", "PA25 (a) with clusters cut to n / 2 and the "
       "half-life capped at 10", horizon="1-2w")  # fmt: skip
def pa25_c2_hl10(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c2", 10.0))


@alpha(f"{_P}__c3_hl10", FAMILY, "PA25", "PA25 (a) with clusters cut to n / 3 and the "
       "half-life capped at 10", horizon="1-2w")  # fmt: skip
def pa25_c3_hl10(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c3", 10.0))


@alpha(f"{_P}__c6_hl10", FAMILY, "PA25", "PA25 (a) with clusters of ~6 and the half-life "
       "capped at 10", horizon="1-2w")  # fmt: skip
def pa25_c6_hl10(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c6", 10.0))


@alpha(f"{_P}__ou1530_c4_hl10", FAMILY, "PA25", "__c4_hl10 with the 15:30 gap of day t added to "
       "the last cumulative value", horizon="1-2w")  # fmt: skip
def pa25_ou1530_c4_hl10(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c4", 10.0, snap=True))


# ---- batch 6 (diagnosis: the OU form peaks at PA5's clusters of ~4 (h0 1.57; n / 3 and
# n / 2 with groups of 2+ give 1.34 / 1.25, ~6 gives 1.16). Is it the cut (tight groups) or the
# minimum of 4 members (a group mean over at least 3 others)? Tests: n / 3 keeping only groups
# of 4+, and n / 4 keeping groups of 2+)


@alpha(f"{_P}__c3m4", FAMILY, "PA25", "PA25 (a) with clusters cut to n / 3, only groups of 4 or "
       "more kept (at least 3 others)", horizon="1-2w")  # fmt: skip
def pa25_c3m4(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c3m4"))


@alpha(f"{_P}__c4m2", FAMILY, "PA25", "PA25 (a) with clusters cut to n / 4, groups of 2 or more "
       "kept (at least 1 other)", horizon="1-2w")  # fmt: skip
def pa25_c4m2(p, c):
    return _pa25_fin(p, c, -_pa25_ou(p, c, "c4m2"))


# --------------------------------------------------------------------------- PA26
#
# PA26 ``sparse_basket_coint``: one partner is a noisy hedge; a handful chosen together
# replicate a stock's price path better, so the spread that remains is cleaner mispricing,
# and more stocks have a usable spread than have a single cointegrated partner (old P7;
# d'Aspremont 2011). Report: docs/alpha_research/reports/px_stat_arb/PA26.md.
#
# Rebuilds at PA5's rows r (every 21 sessions), each on the 252 sessions ending r and serving
# score rows r + 1 .. r + 21 (coefficients frozen in between). Names: primary at r, at least
# 200 returns and 240 log prices in the window (the few missing log prices filled from the
# neighbouring session). Per stock:
#   candidates: the 30 names (other cik) with the highest correlation of xw over the window
#     (``raw``); variants: the top 30 by the residual correlation after 15 principal
#     components (``rc``, PA5's matrix) or the members of the stock's PA5 cluster of ~12
#     (``clus``, the catalogue's C(i));
#   fit of logp_i on the candidates' logp with intercept (levels centred over the window):
#     the catalogue's elastic net (mixing 0.5, coefficients >= 0, at most 5 non-zero) runs as
#     its fast path, the positive LARS-lasso path on unit-norm columns followed to the knot
#     where a sixth name would enter (the smallest penalty with at most 5 non-zero). ``b5`` /
#     ``b3``: the names selected at most 5 / 3, coefficients refitted by non-negative least
#     squares (the hedge the selection found, without the penalty's shrinkage); ``l5``: the
#     lasso's own shrunk coefficients; ``o3``: plain OLS on the top 3 candidates (signed);
#     ``p1``: OLS on the single most correlated candidate (a pair); ``pa``: the single
#     candidate of the 30 whose pair spread has the most negative ADF t (the best pair);
#   spread sp = logp_i - a - sum_j beta_j logp_j; in the window: sd, the sd of its daily
#     change, the no-lag ADF t of d sp on (1, sp lagged) and the half-life -ln 2 / ln(1 + rho).
# Score row t: z = sp(t - 1) / sd (``z15``: sp at 15:30 of t from ``logp_1530``, same
# coefficients); stopped (NaN) for the rest of the period once |z| > 4 on a row r .. t - 1;
# eligible if ADF t <= -3 and half-life 2-25 sessions (variants change the gate). Score
# -clip(z, -4, 4); ``d5`` form: minus the 5-session change of the frozen spread over its
# daily-change sd x sqrt 5. Then PA1's guards (STALE, YOUNG, PIN), demeaning and +-3
# robust-sd winsorising. Every input is from rows <= t - 1 (``z15``: plus the 15:30 price of t).

_Q = "r2_pa26_sparse_basket_coint"
_PA26_VER = 2  # bump when the rebuild code changes (disk cache key); 2: company point in time
_PA26_NC = 30
_PA26_FITS = {"b5": 5, "b3": 3, "l5": 5, "o3": 3, "p1": 1, "pa": 1}  # fit -> max names
# candidate set -> (candidate ranking, fit window, linear time trend in the fit)
_PA26_CANDS = {
    "raw": ("raw", 252, False),
    "rc": ("rc", 252, False),
    "clus": ("clus", 252, False),
    "rawT": ("raw", 252, True),
    "raw126": ("raw", 126, False),
}
# Engle-Granger 5% critical values of the no-lag ADF t for 1 + k series with a constant
# (MacKinnon 2010, asymptotic), k the number of names in the hedge
_PA26_EG = {1: -3.34, 2: -3.74, 3: -4.10, 4: -4.42, 5: -4.71}


def _pa26_plars(G: np.ndarray, b: np.ndarray, kmax: int = 5) -> dict[int, tuple]:
    """Positive LARS-lasso path on unit-norm columns (Gram ``G``, ``b`` = X'y), followed
    until a (kmax + 1)-th name would enter or the penalty reaches 0. Returns {k: (active
    indices, coefficients)} for k = 1 .. kmax: the lasso solution at the knot where a
    (k + 1)-th name first enters (the smallest penalty with at most k non-zero), or the end
    of the path if it stops first."""
    p = len(b)
    beta = np.zeros(p)
    c = np.array(b, dtype=np.float64)
    act = np.zeros(p, dtype=bool)
    out: dict[int, tuple] = {}
    j = int(np.argmax(c))
    if not c[j] > 0:
        return {k: (np.zeros(0, np.int64), np.zeros(0)) for k in range(1, kmax + 1)}
    act[j] = True
    C = float(c[j])
    for _ in range(6 * kmax + 10):
        A = np.flatnonzero(act)
        try:
            w = np.linalg.solve(G[np.ix_(A, A)], np.ones(len(A)))
        except np.linalg.LinAlgError:
            break
        sw = w.sum()
        if not sw > 0:
            break
        aa = 1.0 / np.sqrt(sw)
        d = aa * w
        a = G[:, A] @ d
        den = aa - a
        with np.errstate(divide="ignore", invalid="ignore"):
            gi = np.where(~act & (den > 1e-12), (C - c) / den, np.inf)
            gd = np.where(d < 0, -beta[A] / d, np.inf)
        gi = np.where(gi > 1e-12, gi, np.inf)
        gd = np.where(gd > 1e-12, gd, np.inf)
        jin, kd = int(np.argmin(gi)), int(np.argmin(gd))
        g_end = C / aa
        g = min(gi[jin], gd[kd], g_end)
        beta[A] += g * d
        c -= g * a
        C -= g * aa
        if g == g_end or not np.isfinite(g):
            break
        if g == gd[kd]:
            beta[A[kd]] = 0.0
            act[A[kd]] = False
            continue
        n = len(A)
        if n not in out:
            out[n] = (A.copy(), beta[A].copy())
        if n >= kmax:
            break
        act[jin] = True
    A = np.flatnonzero(act & (beta > 0))
    for k in range(1, kmax + 1):
        if k not in out:
            out[k] = (A[:k], beta[A[:k]])
    return out


def _pa26_nnls(G: np.ndarray, b: np.ndarray, A: np.ndarray) -> np.ndarray:
    """Non-negative least squares on the columns A from the Gram matrix: min b'G b - 2 b'x."""
    from scipy.linalg import solve_triangular
    from scipy.optimize import nnls

    if len(A) == 0:
        return np.zeros(0)
    GA = G[np.ix_(A, A)] + 1e-10 * np.eye(len(A))
    try:
        R = np.linalg.cholesky(GA).T
    except np.linalg.LinAlgError:
        return np.zeros(len(A))
    q = solve_triangular(R.T, b[A], lower=True)
    return nnls(R, q)[0]


def _pa26_adf(sp: np.ndarray) -> tuple[np.ndarray, ...]:
    """Columns of sp (W, n): no-lag ADF t of d sp on (1, sp lagged), half-life
    -ln 2 / ln(1 + rho) (NaN unless -1 < rho < 0), sd of sp and sd of d sp."""
    ds, s1 = np.diff(sp, axis=0), sp[:-1]
    s1c, dsc = s1 - s1.mean(0), ds - ds.mean(0)
    sxx = (s1c * s1c).sum(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        rho = (s1c * dsc).sum(0) / sxx
        res = dsc - rho * s1c
        se = np.sqrt((res * res).sum(0) / (len(ds) - 2) / sxx)
        adf = rho / se
        ok = (rho > -1) & (rho < 0)
        hl = np.where(ok, -np.log(2.0) / np.log(np.where(ok, 1 + rho, 0.5)), np.nan)
    return adf, hl, sp.std(0, ddof=1), ds.std(0, ddof=1)


def _pa26_fill(L: np.ndarray) -> np.ndarray:
    """Forward-fill each column, then back-fill the leading NaN."""
    n = np.arange(L.shape[0])[:, None]
    i = np.maximum.accumulate(np.where(np.isfinite(L), n, 0), axis=0)
    F = np.take_along_axis(L, i, 0)
    j = np.flip(
        np.minimum.accumulate(np.flip(np.where(np.isfinite(F), n, L.shape[0] - 1), 0), 0), 0
    )
    return np.take_along_axis(F, j, 0)


def _pa26_rows(p, c: Ctx) -> list[int]:
    s0 = max(c.start_row - 30, _PA5_FIRST + 1)
    r = _PA5_FIRST + max((s0 - 1 - _PA5_FIRST) // _PA5_EVERY, 0) * _PA5_EVERY
    return list(range(r, p.T - 1, _PA5_EVERY))


def _pa26_one(p, c: Ctx, r: int, cand: str, cik: np.ndarray) -> dict | None:
    """One rebuild: {fit: (qc, idx (n, k) panel columns or -1, beta (n, k), a (n,), adf, hl,
    sd, sdd, g (n,))} for every fit in ``_PA26_FITS``; the spread of data row s is
    logp_i - a - g (s - r) - sum_j beta_j logp_j (g = 0 without the trend)."""
    how, W, trend = _PA26_CANDS[cand]
    if r - W + 1 < 0:
        return None
    X = np.asarray(_xw(p, c)[r - W + 1 : r + 1], dtype=np.float64)
    L = np.asarray(p.logp[r - W + 1 : r + 1], dtype=np.float64)
    nx, nl = int(round(W * 200 / 252)), int(round(W * 240 / 252))
    okc = p.primary[r] & (np.isfinite(X).sum(0) >= nx) & (np.isfinite(L).sum(0) >= nl)
    qc = np.flatnonzero(okc)
    n = len(qc)
    if n < 40:
        return None
    Xm = X[:, qc]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        mu = np.nanmean(Xm, 0)
        sd = np.sqrt(np.nanmean((Xm - mu) ** 2, 0))
    sd = np.where(sd > 0, sd, 1.0)
    Z = np.where(np.isfinite(Xm), (Xm - mu) / sd, 0.0)
    if how == "rc":
        k = min(_PA5_K, n // 4)
        _, _, Vt = np.linalg.svd(Z, full_matrices=False)
        Z = Z - (Z @ Vt[:k].T) @ Vt[:k]
        Z -= Z.mean(0)
    cov = Z.T @ Z
    dd = np.sqrt(np.diag(cov))
    dd = np.where(dd > 0, dd, 1.0)
    R = cov / np.outer(dd, dd)
    del cov
    ck = cik[qc]
    R[ck[:, None] == ck[None, :]] = -np.inf  # the diagonal and other lines of one company
    if how == "clus":
        rb = _pa5_rebuilds(p, c, 12).get(r)
        if rb is None:
            return None
        lab = np.full(p.N, -1, dtype=np.int64)
        lab[rb[0]] = rb[2]
        lq = lab[qc]
        R[(lq[:, None] != lq[None, :]) | (lq[:, None] < 0)] = -np.inf
    nc = min(_PA26_NC, n - 1)
    top = np.argpartition(-R, nc - 1, axis=1)[:, :nc]
    rt = np.take_along_axis(R, top, 1)
    o = np.argsort(-rt, axis=1)
    top, rt = np.take_along_axis(top, o, 1), np.take_along_axis(rt, o, 1)
    del R
    Lq = _pa26_fill(L[:, qc])
    Lc = Lq - Lq.mean(0)
    tau = np.arange(-W + 1, 1, dtype=np.float64)
    tc = tau - tau.mean()
    if trend:  # the trend projected out of every level series (Frisch-Waugh)
        Lc = Lc - np.outer(tc, tc @ Lc / (tc @ tc))
    GL = Lc.T @ Lc
    nr = np.sqrt(np.diag(GL))
    nr = np.where(nr > 0, nr, 1.0)
    K = max(_PA26_FITS.values())
    sel = {f: (np.full((n, K), -1, np.int64), np.zeros((n, K))) for f in _PA26_FITS}
    for i in range(n):
        cd = top[i][np.isfinite(rt[i])]
        if len(cd) == 0:
            continue
        nc_ = nr[cd]
        Gs = GL[np.ix_(cd, cd)] / np.outer(nc_, nc_)
        bs = GL[cd, i] / (nc_ * nr[i])
        path = _pa26_plars(Gs, bs, 5)
        for f, k in (("b5", 5), ("b3", 3)):
            A = path[k][0]
            bb = _pa26_nnls(Gs, bs, A) * nr[i] / nc_[A]
            sel[f][0][i, : len(A)], sel[f][1][i, : len(A)] = cd[A], bb
        A, bl = path[5]
        sel["l5"][0][i, : len(A)], sel["l5"][1][i, : len(A)] = cd[A], bl * nr[i] / nc_[A]
        A3 = np.arange(min(3, len(cd)))
        try:
            b3 = np.linalg.solve(GL[np.ix_(cd[A3], cd[A3])], GL[cd[A3], i])
        except np.linalg.LinAlgError:
            b3 = np.zeros(len(A3))
        sel["o3"][0][i, : len(A3)], sel["o3"][1][i, : len(A3)] = cd[A3], b3
        b1 = GL[cd, i] / GL[cd, cd]
        sel["p1"][0][i, 0], sel["p1"][1][i, 0] = cd[0], b1[0]
        adf = _pa26_adf(Lc[:, [i]] - Lc[:, cd] * b1)[0]
        j = int(np.nanargmin(np.where(np.isfinite(adf), adf, np.inf)))
        sel["pa"][0][i, 0], sel["pa"][1][i, 0] = cd[j], b1[j]
    out = {}
    m = Lq.mean(0)
    for f, (idx, bt) in sel.items():
        has = idx >= 0
        ii = np.where(has, idx, 0)
        bt = np.where(has, bt, 0.0)
        sp = Lc - np.einsum("wnk,nk->wn", Lc[:, ii], bt)
        adf, hl, s, sdd = _pa26_adf(sp)
        ok = has.any(1)
        a = m - (bt * m[ii]).sum(1)
        g = np.zeros(n)
        if trend:
            y = Lq - np.einsum("wnk,nk->wn", Lq[:, ii], bt)
            g = tc @ (y - y.mean(0)) / (tc @ tc)
            a = y.mean(0) - g * tau.mean()
        out[f] = (qc, np.where(has, qc[ii], -1), bt, a, np.where(ok, adf, np.nan),
                  np.where(ok, hl, np.nan), s, sdd, g)  # fmt: skip
    return out


def _pa26_rebuilds(p, c: Ctx, cand: str = "raw") -> dict:
    """{r: {fit: ...}} (``_pa26_one``) for every rebuild row the score rows need; kept on
    disk under the research directory (key: code version, candidates, panel contents and
    the first rebuild row) when the context persists."""
    key = f"r2pa26_rb_{cand}"
    if key in c._cache:
        return c._cache[key]
    rows = _pa26_rows(p, c)
    f = None
    if c._persist and rows:
        import hashlib
        import pickle

        from veyra.research.alphas.base import price_tag
        from veyra.research.panel import research_dir

        h = hashlib.blake2b(digest_size=8)
        for a in (p.logp, p.primary, np.asarray(p.dates)):
            h.update(np.ascontiguousarray(a).view(np.uint8))
        h.update("|".join(map(str, p.ids)).encode())
        f = (
            research_dir()
            / "r2_pa26"
            / (f"v{_PA26_VER}_{cand}_{price_tag(p)}_{h.hexdigest()}_{rows[0]}_{p.T}.pkl")
        )
        if f.exists():
            with open(f, "rb") as fh:
                c._cache[key] = pickle.load(fh)
            return c._cache[key]
    out = {}
    for r in rows:
        one = _pa26_one(p, c, r, cand, company_row(p, r))
        if one is not None:
            out[r] = one
    if f is not None:
        import os
        import pickle

        f.parent.mkdir(parents=True, exist_ok=True)
        tmp = f.with_name(f"{f.stem}.{os.getpid()}.tmp")
        with open(tmp, "wb") as fh:
            pickle.dump(out, fh, protocol=5)
        try:
            os.replace(tmp, f)
        except OSError:
            tmp.unlink(missing_ok=True)
    c._cache[key] = out
    return out


_PA26_KEYS = ("z", "z15", "d5", "d15", "c3", "c10", "adf", "hl", "nk")
_PA26_CN = {"d15": 5, "c3": 3, "c10": 10}  # change forms ending at 15:30 of t: sessions


def _pa26_build(p, c: Ctx, cand: str, fit: str, keys: tuple[str, ...],
                lag: int = 0) -> dict[str, np.ndarray]:  # fmt: skip
    """(T, N) at the score row t from the rebuild serving t: ``z`` (sp(t - 1) / sd, NaN once
    |z| > 4 on a row r .. t - 1), ``z15`` (sp at 15:30 of t / sd, NaN once stopped through
    t - 1 or |z15| > 4), ``d5`` ((sp(t - 1) - sp(t - 6)) / (sdd sqrt 5)), ``d15`` ((sp at
    15:30 of t - sp(t - 5)) / (sdd sqrt 5); ``c3`` / ``c10``: the same over 3 / 10 sessions),
    ``adf`` / ``hl`` / ``nk`` (names in the hedge). ``lag``: rebuild r serves rows
    r + 1 + 21 lag .. r + 21 (lag + 1) instead (an older fit, so every spread value is out of
    sample by at least 21 lag sessions; the stop counts from the first row served)."""
    rb = _pa26_rebuilds(p, c, cand)
    lp = p.logp
    l15 = np.asarray(c.logp_1530, dtype=np.float64) if {"z15", *_PA26_CN} & set(keys) else None
    T = p.T
    out = {k: np.full((T, p.N), np.nan, dtype=c.float_dtype) for k in keys}
    for r, d in rb.items():
        qc, idx, bt, a, adf, hl, sd, sdd = d[fit][:8]
        g = d[fit][8] if len(d[fit]) > 8 else np.zeros(len(qc))
        has = idx >= 0
        ii = np.where(has, idx, 0)
        t0, t1 = r + 1 + lag * _PA5_EVERY, min(r + 1 + (lag + 1) * _PA5_EVERY, T)
        if t0 >= t1:
            continue

        s_rows = np.arange(max(t0 - 11, 0), t1 - 1)  # data rows r - 10 .. t1 - 2
        Lr = np.asarray(lp[s_rows], dtype=np.float64)
        S = Lr[:, qc] - (np.where(has[None], Lr[:, ii], 0.0) * bt[None]).sum(-1)
        S -= a + np.outer(s_rows - r, g)
        with np.errstate(invalid="ignore", divide="ignore"):
            Zs = S / sd
        off = t0 - 1 - s_rows[0]  # position of data row r in S
        big = np.abs(Zs[off:]) > 4
        stop = np.maximum.accumulate(big, axis=0)
        for t in range(t0, t1):
            j = t - 1 - s_rows[0]
            if "z" in keys:
                out["z"][t, qc] = np.where(stop[j - off], np.nan, Zs[j])
            if l15 is not None:
                s15 = l15[t, qc] - a - g * (t - r) - (np.where(has, l15[t, ii], 0.0) * bt).sum(-1)
            if "z15" in keys:
                with np.errstate(invalid="ignore", divide="ignore"):
                    z15 = s15 / sd
                out["z15"][t, qc] = np.where(stop[j - off] | (np.abs(z15) > 4), np.nan, z15)
            for k, nn in _PA26_CN.items():
                if k in keys and j >= nn - 1:
                    with np.errstate(invalid="ignore", divide="ignore"):
                        out[k][t, qc] = (s15 - S[j - nn + 1]) / (sdd * np.sqrt(nn))
            if "d5" in keys and j >= 5:
                with np.errstate(invalid="ignore", divide="ignore"):
                    out["d5"][t, qc] = (S[j] - S[j - 5]) / (sdd * np.sqrt(5.0))
            if "adf" in keys:
                out["adf"][t, qc] = adf
            if "hl" in keys:
                out["hl"][t, qc] = hl
            if "nk" in keys:
                out["nk"][t, qc] = has.sum(1)
    return out


def _pa26_get(p, c: Ctx, cand: str, fit: str, keys: tuple[str, ...],
              lag: int = 0) -> dict[str, np.ndarray]:  # fmt: skip
    """Cached ``_pa26_build`` outputs (one pass builds every missing key)."""
    tag = f"r2pa26_{cand}_{fit}_" + (f"L{lag}_" if lag else "")
    miss = tuple(k for k in keys if f"{tag}{k}" not in c.cached_keys())
    if miss:
        for k, v in _pa26_build(p, c, cand, fit, miss, lag).items():
            c._cache[f"{tag}{k}"] = v
    return {k: c._cache[f"{tag}{k}"] for k in keys}


def _pa26_gate(F: dict, gate: str) -> np.ndarray:
    adf, hl = F["adf"], F["hl"]
    with np.errstate(invalid="ignore"):
        if gate == "full":
            return (adf <= -3.0) & (hl >= 2) & (hl <= 25)
        if gate == "hl":
            return (hl >= 2) & (hl <= 25)
        if gate == "hl10":
            return (adf <= -3.0) & (hl >= 2) & (hl <= 10)
        if gate == "eg":
            crit = np.full(adf.shape, -np.inf, dtype=adf.dtype)
            for k, v in _PA26_EG.items():
                crit[F["nk"] == k] = v
            return (adf <= crit) & (hl >= 2) & (hl <= 25)
        return np.isfinite(adf)


def _pa26(p, c: Ctx, cand: str = "raw", fit: str = "b5", form: str = "z", gate: str = "full",
          lag: int = 0):  # fmt: skip
    """The score (high = expected to outperform) after the guards: -clip(z, -4, 4) (``z`` /
    ``z15``) or minus the 5-session spread change (``d5``) where eligible, else NaN."""
    keys = (form, "adf", "hl", *(("nk",) if gate == "eg" else ()))
    F = _pa26_get(p, c, cand, fit, keys, lag)
    s = F[form]
    s = -np.clip(s, -4.0, 4.0) if form in ("z", "z15") else -s
    return _pa5_fin(p, c, np.where(_pa26_gate(F, gate), s, np.nan))


# ---- batch 1 (planned before any result): the catalogue's form, its variants, the fit,
# the candidates, the timing, a short-horizon reading, and the one-partner controls


@alpha(_Q, FAMILY, "PA26", "Minus the z-score (spread / its 252-session sd, clipped at 4, stopped "
       "above 4) of logp against a basket of at most 5 of its 30 most return-correlated names "
       "(positive lasso selection, NNLS refit, frozen 21 sessions), only where the spread's "
       "ADF t <= -3 and half-life is 2-25; bars to t-1", horizon="1-3w")  # fmt: skip
def pa26_main(p, c):
    return _pa26(p, c)


@alpha(f"{_Q}__k3", FAMILY, "PA26", "PA26 with at most 3 names in the basket",
       horizon="1-3w")  # fmt: skip
def pa26_k3(p, c):
    return _pa26(p, c, fit="b3")


@alpha(f"{_Q}__lasso", FAMILY, "PA26", "PA26 with the lasso's own shrunk coefficients (no "
       "refit), closer to the catalogue's penalised fit", horizon="1-3w")  # fmt: skip
def pa26_lasso(p, c):
    return _pa26(p, c, fit="l5")


@alpha(f"{_Q}__noadf", FAMILY, "PA26", "PA26 without the ADF gate (half-life 2-25 only)",
       horizon="1-3w")  # fmt: skip
def pa26_noadf(p, c):
    return _pa26(p, c, gate="hl")


@alpha(f"{_Q}__nogate", FAMILY, "PA26", "PA26 on every fitted basket (no ADF or half-life "
       "gate)", horizon="1-3w")  # fmt: skip
def pa26_nogate(p, c):
    return _pa26(p, c, gate="none")


@alpha(f"{_Q}__ols3", FAMILY, "PA26", "PA26 with plain OLS on the top 3 candidates (signed "
       "coefficients, no selection)", horizon="1-3w")  # fmt: skip
def pa26_ols3(p, c):
    return _pa26(p, c, fit="o3")


@alpha(f"{_Q}__p1", FAMILY, "PA26", "Control (one partner): the same spread z against the single "
       "most return-correlated name (OLS hedge ratio), same gate", horizon="1-3w")  # fmt: skip
def pa26_p1(p, c):
    return _pa26(p, c, fit="p1")


@alpha(f"{_Q}__pbest", FAMILY, "PA26", "Control (best pair): the spread z against the one name of "
       "the 30 candidates with the most negative pair ADF t, same gate", horizon="1-3w")  # fmt: skip
def pa26_pbest(p, c):
    return _pa26(p, c, fit="pa")


@alpha(f"{_Q}__rc", FAMILY, "PA26", "PA26 with candidates ranked by residual correlation (15 "
       "principal components out) instead of raw return correlation", horizon="1-3w")  # fmt: skip
def pa26_rc(p, c):
    return _pa26(p, c, cand="rc")


@alpha(f"{_Q}__clus", FAMILY, "PA26", "PA26 with candidates restricted to the stock's residual-"
       "correlation cluster C(i) (PA5's clusters of ~12)", horizon="1-3w")  # fmt: skip
def pa26_clus(p, c):
    return _pa26(p, c, cand="clus")


@alpha(f"{_Q}__1530", FAMILY, "PA26", "PA26 with the spread taken at 15:30 of t (logp_1530 of "
       "the stock and its basket, same frozen coefficients)", horizon="1-3w")  # fmt: skip
def pa26_1530(p, c):
    return _pa26(p, c, form="z15")


@alpha(f"{_Q}__d5", FAMILY, "PA26", "Short reading: minus the 5-session change of the frozen "
       "basket spread over its daily-change sd x sqrt 5, on the eligible names",
       horizon="1w")  # fmt: skip
def pa26_d5(p, c):
    return _pa26(p, c, form="d5")


# ---- batch 2 (diagnosis: the gates do nothing (the ADF t <= -3 gate passes ~80% of baskets;
# no gate 0.93 = main); the NNLS refit beats the lasso's shrunk coefficients (0.67) and OLS on
# the top 3 (0.68); 3 names beat 5 (1.03); the spread at 15:30 lifts h0 to 1.29; the score is
# anti-momentum (score-mom correlation -0.66): a level fit with only an intercept leaves a
# stock's relative drift in the spread. Tests: the two best changes together, a strict
# Engle-Granger gate and a fast half-life gate, the 5-session change with the partial day, a
# linear trend in the fit, and a 126-session fit)


@alpha(f"{_Q}__1530_k3", FAMILY, "PA26", "PA26 with at most 3 names and the spread at 15:30 of t",
       horizon="1-3w")  # fmt: skip
def pa26_1530_k3(p, c):
    return _pa26(p, c, fit="b3", form="z15")


@alpha(f"{_Q}__1530_eg", FAMILY, "PA26", "__1530 eligible only where the ADF t is below the "
       "Engle-Granger 5% value for 1 + k series (-3.34 .. -4.71)", horizon="1-3w")  # fmt: skip
def pa26_1530_eg(p, c):
    return _pa26(p, c, form="z15", gate="eg")


@alpha(f"{_Q}__1530_hl10", FAMILY, "PA26", "__1530 with the spread's half-life capped at 10 "
       "sessions", horizon="1-2w")  # fmt: skip
def pa26_1530_hl10(p, c):
    return _pa26(p, c, form="z15", gate="hl10")


@alpha(f"{_Q}__d5_1530", FAMILY, "PA26", "__d5 with the partial day: minus the change of the "
       "frozen spread from the close of t-5 to 15:30 of t over sd x sqrt 5", horizon="1w")  # fmt: skip
def pa26_d5_1530(p, c):
    return _pa26(p, c, form="d15")


@alpha(f"{_Q}__trend", FAMILY, "PA26", "PA26 with a linear time trend in the fit (the spread "
       "net of the stock's relative drift, extrapolated through the period)",
       horizon="1-3w")  # fmt: skip
def pa26_trend(p, c):
    return _pa26(p, c, cand="rawT")


@alpha(f"{_Q}__1530_trend", FAMILY, "PA26", "__trend with the spread at 15:30 of t",
       horizon="1-3w")  # fmt: skip
def pa26_1530_trend(p, c):
    return _pa26(p, c, cand="rawT", form="z15")


@alpha(f"{_Q}__w126", FAMILY, "PA26", "PA26 with candidates, fit and spread sd over 126 "
       "sessions instead of 252", horizon="1-3w")  # fmt: skip
def pa26_w126(p, c):
    return _pa26(p, c, cand="raw126")


@alpha(f"{_Q}__1530_w126", FAMILY, "PA26", "__w126 with the spread at 15:30 of t",
       horizon="1-3w")  # fmt: skip
def pa26_1530_w126(p, c):
    return _pa26(p, c, cand="raw126", form="z15")


@alpha(f"{_Q}__p1_nogate", FAMILY, "PA26", "Control (one partner, every stock): __p1 without the "
       "ADF and half-life gate, the coverage of the basket", horizon="1-3w")  # fmt: skip
def pa26_p1_nogate(p, c):
    return _pa26(p, c, fit="p1", gate="none")


@alpha(f"{_Q}__p1_1530", FAMILY, "PA26", "Control (one partner, every stock): __p1_nogate with "
       "the spread at 15:30 of t, like-for-like with __1530", horizon="1-3w")  # fmt: skip
def pa26_p1_1530(p, c):
    return _pa26(p, c, fit="p1", form="z15", gate="none")


# ---- batch 3 (diagnosis: the 5-session change of the frozen spread with the partial day
# (__d5_1530) is the strongest form, 1.60 at h0 with IC t 3.5, against 1.29 for the level at
# 15:30; the gates barely matter (strict Engle-Granger 1.27, half-life <= 10 1.33); one
# partner on every stock is a poor hedge (0.37 / 0.46 at 15:30 against 0.93 / 1.29 for the
# basket). Tests: the change form's horizon, gate, basket size and candidates, the one-partner
# control for it, [exJ], and a blend of the level and the change)


@alpha(f"{_Q}__d3_1530", FAMILY, "PA26", "__d5_1530 over 3 sessions (2 full sessions and the "
       "partial day)", horizon="1w")  # fmt: skip
def pa26_d3_1530(p, c):
    return _pa26(p, c, form="c3")


@alpha(f"{_Q}__d10_1530", FAMILY, "PA26", "__d5_1530 over 10 sessions (9 full sessions and the "
       "partial day)", horizon="1-2w")  # fmt: skip
def pa26_d10_1530(p, c):
    return _pa26(p, c, form="c10")


@alpha(f"{_Q}__d5_1530_nogate", FAMILY, "PA26", "__d5_1530 on every fitted basket (no ADF or "
       "half-life gate)", horizon="1w")  # fmt: skip
def pa26_d5_1530_nogate(p, c):
    return _pa26(p, c, form="d15", gate="none")


@alpha(f"{_Q}__d5_1530_k3", FAMILY, "PA26", "__d5_1530 with at most 3 names in the basket",
       horizon="1w")  # fmt: skip
def pa26_d5_1530_k3(p, c):
    return _pa26(p, c, fit="b3", form="d15")


@alpha(f"{_Q}__d5_1530_clus", FAMILY, "PA26", "__d5_1530 with candidates from the stock's PA5 "
       "cluster of ~12", horizon="1w")  # fmt: skip
def pa26_d5_1530_clus(p, c):
    return _pa26(p, c, cand="clus", form="d15")


@alpha(f"{_Q}__d5_1530_p1", FAMILY, "PA26", "Control (one partner, every stock): the 5-session "
       "change with the partial day of the pair spread against the most correlated name",
       horizon="1w")  # fmt: skip
def pa26_d5_1530_p1(p, c):
    return _pa26(p, c, fit="p1", form="d15", gate="none")


@alpha(f"{_Q}__d5_1530_exj", FAMILY, "PA26", "__d5_1530 with no position for 5 sessions after a "
       "JUMP day ([exJ])", horizon="1w", gated=True)  # fmt: skip
def pa26_d5_1530_exj(p, c):
    return ops.gate(_pa26(p, c, form="d15"), ~_jump_recent(p, c))


@alpha(f"{_Q}__blend_1530", FAMILY, "PA26", "Equal blend of the cross-sectional ranks of __1530 "
       "(the spread level) and __d5_1530 (its 5-session change)", horizon="1-2w")  # fmt: skip
def pa26_blend_1530(p, c):
    a, b = ops.cs_rank(_pa26(p, c, form="z15")), ops.cs_rank(_pa26(p, c, form="d15"))
    return np.where(np.isfinite(a) & np.isfinite(b), 0.5 * (a + b), np.nan)


@alpha(f"{_Q}__d5_1530_trend", FAMILY, "PA26", "__d5_1530 on the trend-fitted basket (__trend's "
       "spread, its drift taken out)", horizon="1w")  # fmt: skip
def pa26_d5_1530_trend(p, c):
    return _pa26(p, c, cand="rawT", form="d15")


# ---- batch 4 (diagnosis: the level and the change carry different parts (P&L correlation
# 0.66) and their rank blend is the best h0 (1.72); the trend fit lifts the level (1.29 ->
# 1.39 at 15:30). Test: the blend on the trend-fitted basket)


@alpha(f"{_Q}__blend_1530_trend", FAMILY, "PA26", "__blend_1530 on the trend-fitted basket: "
       "equal blend of the ranks of __1530_trend and __d5_1530_trend", horizon="1-2w")  # fmt: skip
def pa26_blend_1530_trend(p, c):
    a = ops.cs_rank(_pa26(p, c, cand="rawT", form="z15"))
    b = ops.cs_rank(_pa26(p, c, cand="rawT", form="d15"))
    return np.where(np.isfinite(a) & np.isfinite(b), 0.5 * (a + b), np.nan)


# ---- batch 5 (diagnosis: by session since the rebuild, the IC of the 5-session change is
# about 0 for ages 1-7, when the change still includes in-sample days whose residual the fit
# shrinks, and about 1% for ages 15-21, when it is all out of sample. Test: serve each period
# from the previous rebuild, so every spread value is out of sample)


@alpha(f"{_Q}__d5_1530_lag", FAMILY, "PA26", "__d5_1530 with the coefficients of the previous "
       "rebuild (every spread value at least 21 sessions out of sample)", horizon="1w")  # fmt: skip
def pa26_d5_1530_lag(p, c):
    return _pa26(p, c, form="d15", lag=1)


@alpha(f"{_Q}__1530_lag", FAMILY, "PA26", "__1530 with the coefficients of the previous rebuild",
       horizon="1-3w")  # fmt: skip
def pa26_1530_lag(p, c):
    return _pa26(p, c, form="z15", lag=1)


@alpha(f"{_Q}__blend_1530_lag", FAMILY, "PA26", "Equal blend of the ranks of __1530 (the current "
       "fit's level) and __d5_1530_lag (the previous fit's 5-session change)",
       horizon="1-2w")  # fmt: skip
def pa26_blend_1530_lag(p, c):
    a = ops.cs_rank(_pa26(p, c, form="z15"))
    b = ops.cs_rank(_pa26(p, c, form="d15", lag=1))
    return np.where(np.isfinite(a) & np.isfinite(b), 0.5 * (a + b), np.nan)


# --------------------------------------------------------------------------- PA27
#
# PA27 ``pci_pairs``: a pair spread has a permanent part. Splitting the spread into a random
# walk and an AR(1) (partial cointegration, Clegg & Krauss 2018) and trading only the AR(1)
# state keeps a pair useful after a real relative repricing instead of stopping it out.
# Report: docs/alpha_research/reports/px_stat_arb/PA27.md.
#
# Rebuilds at PA5's rows r (every 21 sessions, as PA26), each on the 252 sessions ending r,
# serving score rows r + 1 .. r + 21 with frozen pairs and parameters. Names: primary at r,
# sic2 known, at least 200 returns and 240 log prices in the window (missing log prices filled
# from the neighbouring session). Candidate pairs as ``pairs.form``: same sic2 at r, other
# cik, correlation of xw over the window >= 0.5. Both directions: W = logp_y - a - beta
# logp_x, a and beta by OLS over the window. Model (PA8): W = M + R, M_t = rho M_t-1 + e_M,
# R_t = R_t-1 + e_R; q = sigma_M^2 / sigma_R^2; R2_MR = [2 q / (1 + rho)] / [2 q / (1 + rho)
# + 1] (the AR share of the variance of dW); half-life ln 2 / -ln rho.
#   fit ``w`` (default, all candidates): Whittle maximum likelihood on the periodogram of dW
#     (the PCI model makes dW's spectrum sigma_R^2 [1 + q 2 (1 - cos w) / (1 - 2 rho cos w +
#     rho^2)]), sigma profiled out, a (rho, log q) grid evaluated for every pair at once as a
#     matrix product and refined by a parabola in each coordinate; the likelihood-ratio
#     statistic against a pure random walk (q = 0) comes with it.
#   fit ``kf`` (variant, on the stored subset): the exact Gaussian likelihood from the Kalman
#     filter (M_0 at its stationary variance, R_0 = W_0 - M_0, sigma profiled out) maximised
#     on a local grid around the Whittle estimate.
#   direction: the one with the higher R2_MR; the Engle-Granger control keeps the one with the
#     lower ADF t (as ``pairs.form``).
# Eligible: half-life 2-20, beta 0.2-5, R2_MR >= floor (variants: the likelihood-ratio test at
# the 5% value of the null simulated under the same pipeline). Each stock keeps its k best
# eligible pairs by R2_MR (stored: every eligible pair; the exact fit only on the union of
# every stock's top 10 by R2_MR, plain and LR-tested; variants rank by the LR or cap R2_MR).
# Daily, with the parameters frozen, the Kalman filter runs forward from the window start: M^
# through t - 1, z = M^ / sd(M^) (sd over the window after a 21-session burn-in). The pair is
# stopped (NaN) for the rest of the period once |z| > 4 on a row it serves. Score_i = minus
# the mean over its pairs of the signed z (+z where i is y, -z where i is x), then PA1's guards
# (STALE, YOUNG, PIN), demeaning and +-3 robust-sd winsorising (``_pa5_fin``). ``__1530``: one
# provisional Kalman update with the spread at 15:30 of t (``logp_1530``). Every input is from
# rows <= t - 1 (plus the 15:30 price of t where said).

_R = "r2_pa27_pci_pairs"
_PA27_VER = 3  # bump when the rebuild code changes (disk cache key); 3: company point in time
_PA27_W = 252
_PA27_KEEP = 10  # pairs stored per stock and gate at a rebuild (the largest k of the variants)
_PA27_CORR = 0.5
_PA27_BETA = (0.2, 5.0)
_PA27_HL = (2.0, 20.0)
_PA27_EG = -3.34  # Engle-Granger 5% value for a pair with a constant (``pairs.Params``)
_PA27_LR95 = 6.1  # 5% value of the Whittle LR, simulated: correlated random walks, same pipeline
_PA27_RHO = np.round(np.arange(0.30, 0.9801, 0.02), 4)
_PA27_LQ = np.round(np.arange(-2.4, 2.4001, 0.2), 4)  # log10 q
_PA27_BURN = 21


def _pa27_wgrid() -> tuple[np.ndarray, ...]:
    """Whittle grid: (inverse unit spectra (G, J), mean log unit spectrum (G,), rho (G,),
    log10 q (G,)) over the Fourier frequencies of the 251 daily changes."""
    n = _PA27_W - 1
    J = n // 2
    w = 2 * np.pi * np.arange(1, J + 1) / n
    rho, lq = (a.ravel() for a in np.meshgrid(_PA27_RHO, _PA27_LQ, indexing="ij"))
    h = 2 * (1 - np.cos(w))[None] / (1 - 2 * rho[:, None] * np.cos(w)[None] + rho[:, None] ** 2)
    f = 1 + (10.0**lq)[:, None] * h
    return 1 / f, np.log(f).mean(1), rho, lq


def _pa27_r2(rho: np.ndarray, q: np.ndarray) -> np.ndarray:
    v = 2 * q / (1 + rho)
    return v / (v + 1)


def _pa27_whittle(dW: np.ndarray, grid) -> tuple[np.ndarray, ...]:
    """Whittle fit of the PCI model to the columns of dW (n, P): (rho, q, LR against a pure
    random walk). Grid argmin, then a parabola through the neighbours in each coordinate."""
    invF, cg, rho_g, lq_g = grid
    J = invF.shape[1]
    Fz = np.fft.rfft(dW, axis=0)[1 : J + 1]
    pg = Fz.real**2 + Fz.imag**2
    pg /= np.maximum(pg.mean(0), 1e-300)
    obj = np.log(invF @ pg / J) + cg[:, None]  # (G, P): -log likelihood / J, profiled; RW = 0
    nr, nq = len(_PA27_RHO), len(_PA27_LQ)
    Og = obj.reshape(nr, nq, -1)
    g = np.argmin(obj, 0)
    ir, iq = np.divmod(g, nq)
    P = np.arange(obj.shape[1])

    def vertex(om, o0, op):
        den = om - 2 * o0 + op
        with np.errstate(invalid="ignore", divide="ignore"):
            d = np.where(den > 0, 0.5 * (om - op) / den, 0.0)
        return np.clip(d, -0.5, 0.5)

    irm, irp = np.clip(ir - 1, 0, nr - 1), np.clip(ir + 1, 0, nr - 1)
    iqm, iqp = np.clip(iq - 1, 0, nq - 1), np.clip(iq + 1, 0, nq - 1)
    o0 = Og[ir, iq, P]
    dr = np.where((ir > 0) & (ir < nr - 1), vertex(Og[irm, iq, P], o0, Og[irp, iq, P]), 0.0)
    dq = np.where((iq > 0) & (iq < nq - 1), vertex(Og[ir, iqm, P], o0, Og[ir, iqp, P]), 0.0)
    rho = _PA27_RHO[ir] + dr * (_PA27_RHO[1] - _PA27_RHO[0])
    q = 10.0 ** (_PA27_LQ[iq] + dq * (_PA27_LQ[1] - _PA27_LQ[0]))
    lr = np.maximum(-2 * J * o0, 0.0)
    return rho, q, lr


def _pa27_kf(Wd: np.ndarray, rho: np.ndarray, q: np.ndarray, ll: bool = False):
    """Kalman filter of the PCI model on the columns of Wd (T', P), parameters per column
    (sigma_R = 1; the filter does not depend on the scale). M_0 at its stationary variance,
    R_0 = W_0 - M_0; a NaN row is a prediction only. Returns (M, R, K) with M, R (T', P) the
    filtered states and K the last gain of M, or with ``ll`` (sum log S, sum v^2 / S, n): the
    pieces of the profiled exact log-likelihood."""
    T_, P = Wd.shape
    f11 = q / (1 - rho**2)
    f12, f22 = -f11, f11.copy()
    m = np.zeros(P)
    rr = np.where(np.isfinite(Wd[0]), Wd[0], 0.0)
    K = np.zeros(P)
    if ll:
        sls, svs, nn = np.zeros(P), np.zeros(P), np.zeros(P)
    else:
        M, R = np.full((T_, P), np.nan), np.full((T_, P), np.nan)
        M[0], R[0] = m, rr
    r2_, q_ = rho * rho, q
    for t in range(1, T_):
        p11, p12, p22 = r2_ * f11 + q_, rho * f12, f22 + 1
        mp = rho * m
        w = Wd[t]
        ok = np.isfinite(w)
        a1, a2 = p11 + p12, p12 + p22
        S = a1 + a2
        K = a1 / S
        v = np.where(ok, w - mp - rr, 0.0)
        m = mp + np.where(ok, K * v, 0.0)
        rr = np.where(ok, w - m, rr)
        f11 = np.where(ok, p11 - a1 * a1 / S, p11)
        f12 = np.where(ok, p12 - a1 * a2 / S, p12)
        f22 = np.where(ok, p22 - a2 * a2 / S, p22)
        if ll:
            sls += np.where(ok, np.log(S), 0.0)
            svs += v * v / S
            nn += ok
        else:
            M[t], R[t] = m, rr
    if ll:
        return sls, svs, nn
    return M, R, K


def _pa27_kf_local(Wc: np.ndarray, rho0: np.ndarray, q0: np.ndarray) -> tuple[np.ndarray, ...]:
    """Exact profiled likelihood of the PCI model maximised on a local grid (rho +- 0.04,
    log10 q +- 0.4) around (rho0, q0): (rho, q, LR against a pure random walk)."""
    n = Wc.shape[0] - 1
    dW = np.diff(Wc, axis=0)
    ll_rw = -0.5 * n * np.log(np.maximum((dW * dW).mean(0), 1e-300))
    best = np.full(len(rho0), -np.inf)
    br, bq = rho0.copy(), q0.copy()
    for dr in (-0.04, 0.0, 0.04):
        rho = np.clip(rho0 + dr, 0.05, 0.995)
        for dq in (-0.4, 0.0, 0.4):
            q = q0 * 10.0**dq
            sls, svs, nn = _pa27_kf(Wc, rho, q, ll=True)
            llv = -0.5 * (sls + nn * np.log(np.maximum(svs / nn, 1e-300)))
            up = llv > best
            best = np.where(up, llv, best)
            br, bq = np.where(up, rho, br), np.where(up, q, bq)
    return br, bq, np.maximum(2 * (best - ll_rw), 0.0)


def _pa27_fit(Ly: np.ndarray, Lx: np.ndarray, grid) -> dict[str, np.ndarray]:
    """One direction for the columns of Ly, Lx (W, P) (filled log prices): OLS a, beta; the
    in-sample spread's ADF t, half-life, sd, sd of its change; the Whittle PCI fit."""
    xm, ym = Lx.mean(0), Ly.mean(0)
    xc, yc = Lx - xm, Ly - ym
    with np.errstate(invalid="ignore", divide="ignore"):
        b = (xc * yc).sum(0) / (xc * xc).sum(0)
    Wc = yc - b * xc
    adf, ehl, sd, sdd = _pa26_adf(Wc)
    rho, q, lr = _pa27_whittle(np.diff(Wc, axis=0), grid)
    return {"a": ym - b * xm, "b": b, "adf": adf, "ehl": ehl, "sd": sd, "sdd": sdd,
            "rho": rho, "q": q, "r2": _pa27_r2(rho, q), "lr": lr}  # fmt: skip


def _pa27_topk(st: np.ndarray, key: np.ndarray, k: int, key2: np.ndarray | None = None):
    """bool mask of the entries among each stock's k largest ``key`` (ties by the larger
    ``key2``, then by position)."""
    if len(st) == 0:
        return np.zeros(0, dtype=bool)
    k2 = np.zeros(len(st)) if key2 is None else key2
    o = np.lexsort((np.arange(len(st)), -k2, -key, st))
    s = st[o]
    i = np.arange(len(s))
    start = np.maximum.accumulate(np.where(np.r_[True, s[1:] != s[:-1]], i, 0))
    out = np.zeros(len(st), dtype=bool)
    out[o[i - start < k]] = True
    return out


def _pa27_pairtop(y: np.ndarray, x: np.ndarray, key: np.ndarray, ok: np.ndarray, k: int,
                  key2: np.ndarray | None = None):  # fmt: skip
    """bool (P,): pairs among the k best by ``key`` (then ``key2``) of either leg, over the
    ``ok`` pairs."""
    P = len(y)
    j = np.flatnonzero(ok)
    st = np.r_[y[j], x[j]]
    k2 = None if key2 is None else np.r_[key2[j], key2[j]]
    m = _pa27_topk(st, np.r_[key[j], key[j]], k, k2)
    out = np.zeros(P, dtype=bool)
    out[np.r_[j, j][m]] = True
    return out


def _pa27_hl(rho: np.ndarray) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(
            (rho > 0) & (rho < 1),
            np.log(2.0) / -np.log(np.where((rho > 0) & (rho < 1), rho, 0.5)),
            np.nan,
        )


def _pa27_one(p, c: Ctx, r: int, cik: np.ndarray, grid) -> dict | None:
    """One rebuild: {"pci": fields of the stored pairs in their PCI direction, "eg": the same
    in their Engle-Granger direction, "stats": counts}. Fields: y, x (panel columns), a, b,
    adf, ehl, sd, sdd, rho, q, r2, lr (Whittle) and, for "pci", rho_k, q_k, r2_k, lr_k (exact
    likelihood on the local grid)."""
    W = _PA27_W
    if r - W + 1 < 0:
        return None
    X = np.asarray(_xw(p, c)[r - W + 1 : r + 1], dtype=np.float64)
    L = np.asarray(p.logp[r - W + 1 : r + 1], dtype=np.float64)
    okc = p.primary[r] & (p.sic2[r] >= 0)
    okc &= (np.isfinite(X).sum(0) >= 200) & (np.isfinite(L).sum(0) >= 240)
    qc = np.flatnonzero(okc)
    n = len(qc)
    if n < 40:
        return None
    Xm = X[:, qc]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        mu = np.nanmean(Xm, 0)
        sdx = np.sqrt(np.nanmean((Xm - mu) ** 2, 0))
    sdx = np.where(sdx > 0, sdx, 1.0)
    Z = np.where(np.isfinite(Xm), (Xm - mu) / sdx, 0.0)
    cov = Z.T @ Z
    dd = np.sqrt(np.diag(cov))
    dd = np.where(dd > 0, dd, 1.0)
    Rc = cov / np.outer(dd, dd)
    del cov, Z
    s2, ck = p.sic2[r, qc].astype(np.int64), cik[qc]
    ia, ib = np.triu_indices(n, 1)
    m = (s2[ia] == s2[ib]) & (ck[ia] != ck[ib])
    ia, ib = ia[m], ib[m]
    m = Rc[ia, ib] >= _PA27_CORR
    ia, ib = ia[m], ib[m]
    del Rc
    Lq = _pa26_fill(L[:, qc])
    P = len(ia)
    keys = ("a", "b", "adf", "ehl", "sd", "sdd", "rho", "q", "r2", "lr")
    pci = {k: np.full(P, np.nan) for k in keys}
    eg = {k: np.full(P, np.nan) for k in keys}
    flip_p, flip_e = np.zeros(P, dtype=bool), np.zeros(P, dtype=bool)
    for s0 in range(0, P, 8000):
        sl = slice(s0, min(s0 + 8000, P))
        La, Lb = Lq[:, ia[sl]], Lq[:, ib[sl]]
        d1, d2 = _pa27_fit(La, Lb, grid), _pa27_fit(Lb, La, grid)
        fp = np.nan_to_num(d2["r2"], nan=-1.0) > np.nan_to_num(d1["r2"], nan=-1.0)
        fe = np.nan_to_num(d2["adf"], nan=np.inf) < np.nan_to_num(d1["adf"], nan=np.inf)
        flip_p[sl], flip_e[sl] = fp, fe
        for k in keys:
            pci[k][sl] = np.where(fp, d2[k], d1[k])
            eg[k][sl] = np.where(fe, d2[k], d1[k])
    yp, xp = np.where(flip_p, ib, ia), np.where(flip_p, ia, ib)
    ye, xe = np.where(flip_e, ib, ia), np.where(flip_e, ia, ib)
    with np.errstate(invalid="ignore"):
        hl = _pa27_hl(pci["rho"])
        okp = (hl >= _PA27_HL[0]) & (hl <= _PA27_HL[1])
        okp &= (pci["b"] >= _PA27_BETA[0]) & (pci["b"] <= _PA27_BETA[1])
        oke = (eg["adf"] <= _PA27_EG) & (eg["ehl"] >= _PA27_HL[0]) & (eg["ehl"] <= _PA27_HL[1])
        oke &= (eg["b"] >= _PA27_BETA[0]) & (eg["b"] <= _PA27_BETA[1])
        r2 = np.nan_to_num(pci["r2"], nan=-1.0)
        r2k, lrk = np.round(r2, 2), np.nan_to_num(pci["lr"], nan=0.0)
        # stored: every eligible pair; the exact fit only on each stock's top 10 by R2_MR
        # (plain and among those passing the LR test)
        kfm = _pa27_pairtop(yp, xp, r2k, okp, _PA27_KEEP, lrk)
        kfm |= _pa27_pairtop(yp, xp, r2k, okp & (pci["lr"] >= _PA27_LR95), _PA27_KEEP, lrk)
        keep_p, keep_e = okp, oke
        stats = {
            "names": n,
            "cand": P,
            "pci50": int((okp & (r2 >= 0.5)).sum()),
            "pci50_lr": int((okp & (r2 >= 0.5) & (pci["lr"] >= _PA27_LR95)).sum()),
            "eg": int(oke.sum()),
            "names_pci50": len(np.unique(np.r_[yp[okp & (r2 >= 0.5)], xp[okp & (r2 >= 0.5)]])),
            "names_eg": len(np.unique(np.r_[ye[oke], xe[oke]])),
        }
    out = {"stats": stats}
    for nm, d, keep, y, x in (("pci", pci, keep_p, yp, xp), ("eg", eg, keep_e, ye, xe)):
        j = np.flatnonzero(keep)
        o = {k: d[k][j] for k in keys}
        o["y"], o["x"] = qc[y[j]].astype(np.int32), qc[x[j]].astype(np.int32)
        if nm == "pci":  # exact fit on the kfm pairs, NaN elsewhere (empty sets give empty fields)
            jk = np.flatnonzero(kfm[j])
            Wc = Lq[:, y[j[jk]]] - o["a"][jk] - o["b"][jk] * Lq[:, x[j[jk]]]
            fk = _pa27_kf_local(Wc, o["rho"][jk], o["q"][jk])
            for nk, v in zip(("rho_k", "q_k", "lr_k"), fk, strict=True):
                o[nk] = np.full(len(j), np.nan)
                o[nk][jk] = v
            o["r2_k"] = _pa27_r2(o["rho_k"], o["q_k"])
        out[nm] = o
    return out


def _pa27_rebuilds(p, c: Ctx) -> dict:
    """{r: ``_pa27_one``} for every rebuild row the score rows need (PA26's rows); kept on
    disk under the research directory (key: code version, panel contents, first rebuild row)
    when the context persists."""
    key = "r2pa27_rb"
    if key in c._cache:
        return c._cache[key]
    rows = _pa26_rows(p, c)
    f = None
    if c._persist and rows:
        import hashlib
        import pickle

        from veyra.research.alphas.base import price_tag
        from veyra.research.panel import research_dir

        h = hashlib.blake2b(digest_size=8)
        for a in (p.logp, p.primary, p.sic2, np.asarray(p.dates)):
            h.update(np.ascontiguousarray(a).view(np.uint8))
        h.update("|".join(map(str, p.ids)).encode())
        f = (
            research_dir()
            / "r2_pa27"
            / f"v{_PA27_VER}_{price_tag(p)}_{h.hexdigest()}_{rows[0]}_{p.T}.pkl"
        )
        if f.exists():
            with open(f, "rb") as fh:
                c._cache[key] = pickle.load(fh)
            return c._cache[key]
    grid = _pa27_wgrid()
    out = {}
    for r in rows:
        one = _pa27_one(p, c, r, company_row(p, r), grid)
        if one is not None:
            out[r] = one
    if f is not None:
        import os
        import pickle

        f.parent.mkdir(parents=True, exist_ok=True)
        tmp = f.with_name(f"{f.stem}.{os.getpid()}.tmp")
        with open(tmp, "wb") as fh:
            pickle.dump(out, fh, protocol=5)
        try:
            os.replace(tmp, f)
        except OSError:
            tmp.unlink(missing_ok=True)
    c._cache[key] = out
    return out


def _pa27_select(d: dict, fit: str, floor: float, k: int, lr: bool, cap: float = 2.0,
                 rank: str = "r2"):  # fmt: skip
    """Entries (stock column, pair index, sign: +1 y, -1 x) and the pair fields of one rebuild
    under a selection: ``fit`` "w" (Whittle), "kf" (exact likelihood, on the pairs that have
    it) or "eg" (Engle-Granger control: ADF t <= -3.34, half-life 2-20, ranked by the ADF t);
    PCI fits need half-life 2-20, beta 0.2-5, floor <= R2_MR < cap (and the LR test with
    ``lr``), ranked by R2_MR (to 2 decimals, ties by the LR) or with ``rank="lr"`` by the LR."""
    D = d["eg" if fit == "eg" else "pci"]
    y, x = D["y"].astype(np.int64), D["x"].astype(np.int64)
    sfx = "_k" if fit == "kf" else ""
    with np.errstate(invalid="ignore"):
        if fit == "eg":
            ok = (D["adf"] <= _PA27_EG) & (D["ehl"] >= _PA27_HL[0]) & (D["ehl"] <= _PA27_HL[1])
            key, key2 = -np.nan_to_num(D["adf"], nan=0.0), None
            rho, q = D["rho"], D["q"]
        else:
            rho, q = D["rho" + sfx], D["q" + sfx]
            hl = _pa27_hl(rho)
            r2 = np.nan_to_num(D["r2" + sfx], nan=-1.0)
            ok = (hl >= _PA27_HL[0]) & (hl <= _PA27_HL[1]) & (r2 >= floor) & (r2 < cap)
            ok &= np.isfinite(D["r2" + sfx])
            if lr:
                ok &= D["lr" + sfx] >= _PA27_LR95
            key, key2 = np.round(r2, 2), np.nan_to_num(D["lr" + sfx], nan=0.0)
            if rank == "lr":
                key, key2 = key2, r2
        ok &= (D["b"] >= _PA27_BETA[0]) & (D["b"] <= _PA27_BETA[1])
    j = np.flatnonzero(ok)
    st = np.r_[y[j], x[j]]
    pj = np.r_[j, j]
    sg = np.r_[np.ones(len(j)), -np.ones(len(j))]
    m = _pa27_topk(st, np.r_[key[j], key[j]], k, None if key2 is None else np.r_[key2[j], key2[j]])
    st, pj, sg = st[m], pj[m], sg[m]
    used, inv = np.unique(pj, return_inverse=True)
    pf = {"y": y[used], "x": x[used], "a": D["a"][used], "b": D["b"][used], "sd": D["sd"][used],
          "sdd": D["sdd"][used], "rho": rho[used], "q": q[used],
          "r2": np.nan_to_num(D["r2" + sfx][used], nan=0.0)}  # fmt: skip
    return st, inv, sg, pf


_PA27_FORMS = ("z", "z15", "raw", "raw15", "dw15", "dm15")


def _pa27_build(p, c: Ctx, fit: str, floor: float, k: int, lr: bool, forms: tuple[str, ...],
                lag: int = 0, wt: bool = False, cap: float = 2.0,
                rank: str = "r2") -> dict[str, np.ndarray]:  # fmt: skip
    """(T, N) stock scores at the score row t from the rebuild serving t (before the guards;
    high = the stock is rich against its pairs): the mean over the stock's pairs of the signed
    pair reading (``wt``: weighted by R2_MR). Pair readings: ``z`` M^(t - 1) / sd(M^);
    ``z15`` M^ after a provisional update with the spread at 15:30 of t; ``raw`` the spread
    W(t - 1) / sd(W); ``raw15`` W at 15:30 / sd(W); ``dw15`` (W at 15:30 - W(t - 5)) / (sd(dW)
    sqrt 5); ``dm15`` (M^ at 15:30 - M^(t - 5)) / (sd of M^'s 5-session change). A level
    reading is stopped (NaN) for the rest of the period once |reading| > 4 on a row served.
    ``lag``: rebuild r serves rows r + 1 + 21 lag .. r + 21 (lag + 1) (the filter runs on)."""
    import scipy.sparse as sp

    rb = _pa27_rebuilds(p, c)
    lp = p.logp
    l15 = (
        np.asarray(c.logp_1530, dtype=np.float64)
        if {"z15", "raw15", "dw15", "dm15"} & set(forms)
        else None
    )
    T, N, W = p.T, p.N, _PA27_W
    out = {f: np.full((T, N), np.nan, dtype=c.float_dtype) for f in forms}
    for r, d in rb.items():
        t0, t1 = r + 1 + lag * _PA5_EVERY, min(r + 1 + (lag + 1) * _PA5_EVERY, T)
        if t0 >= t1:
            continue
        st, inv, sg, pf = _pa27_select(d, fit, floor, k, lr, cap, rank)
        if len(st) == 0:
            continue
        y, x = pf["y"], pf["x"]
        w0 = r - W + 1
        legs, li = np.unique(np.r_[y, x], return_inverse=True)
        Lw = _pa26_fill(np.asarray(lp[w0 : r + 1][:, legs], dtype=np.float64))
        Ls = np.asarray(lp[r + 1 : t1 - 1][:, legs], dtype=np.float64)  # data rows r+1 .. t1-2
        Lall = np.vstack([Lw, Ls])
        ly, lx = li[: len(y)], li[len(y) :]
        Wd = Lall[:, ly] - pf["a"] - pf["b"] * Lall[:, lx]  # data rows w0 .. t1 - 2
        Mh, Rh, Kl = _pa27_kf(Wd, pf["rho"], pf["q"])
        sdm = np.nanstd(Mh[_PA27_BURN:W], axis=0, ddof=1)
        dm5 = Mh[_PA27_BURN + 5 : W] - Mh[_PA27_BURN : W - 5]
        sdm5 = np.nanstd(dm5, axis=0, ddof=1)
        rows = np.arange(t0, t1)
        j = rows - 1 - w0  # data row t - 1
        reads = {}
        with np.errstate(invalid="ignore", divide="ignore"):
            if l15 is not None:
                L15 = np.asarray(l15[rows][:, legs], dtype=np.float64)
                W15 = L15[:, ly] - pf["a"] - pf["b"] * L15[:, lx]
                mp = pf["rho"] * Mh[j]
                m15 = mp + Kl * (W15 - mp - Rh[j])
            if "z" in forms:
                reads["z"] = Mh[j] / sdm
            if "z15" in forms:
                reads["z15"] = m15 / sdm
            if "raw" in forms:
                reads["raw"] = Wd[j] / pf["sd"]
            if "raw15" in forms:
                reads["raw15"] = W15 / pf["sd"]
            if "dw15" in forms:
                reads["dw15"] = (W15 - Wd[j - 4]) / (pf["sdd"] * np.sqrt(5.0))
            if "dm15" in forms:
                reads["dm15"] = (m15 - Mh[j - 4]) / sdm5
            # the stop: |level| > 4 on a data row served (t0 - 1 .. t - 1)
            for f, base in (("z", Mh / sdm), ("raw", Wd / pf["sd"])):
                if f in reads or f + "15" in reads:
                    big = np.abs(base[t0 - 1 - w0 : t1 - 1 - w0]) > 4
                    stop = np.maximum.accumulate(big, axis=0)
                    for g in (f, f + "15"):
                        if g in reads:
                            reads[g] = np.where(stop | (np.abs(reads[g]) > 4), np.nan, reads[g])
        wv = pf["r2"][inv] if wt else np.ones(len(inv))
        A = sp.csr_matrix((sg * wv, (inv, st)), shape=(len(y), N))
        A1 = sp.csr_matrix((np.ones(len(inv)), (inv, st)), shape=(len(y), N))
        for f, v in reads.items():
            ok = np.isfinite(v)
            num = (A.T @ np.where(ok, v, 0.0).T).T
            den = (A1.T @ ok.T.astype(np.float64)).T
            with np.errstate(invalid="ignore", divide="ignore"):
                out[f][rows] = np.where(den > 0, num / den, np.nan)
    return out


def _pa27_get(p, c: Ctx, fit: str = "w", floor: float = 0.5, k: int = 5, lr: bool = False,
              form: str = "z", lag: int = 0, wt: bool = False, cap: float = 2.0,
              rank: str = "r2") -> np.ndarray:  # fmt: skip
    """Cached ``_pa27_build`` reading."""
    key = f"r2pa27_{fit}_{floor}_{k}_{int(lr)}_{lag}_{int(wt)}_{cap}_{rank}_{form}"
    if key not in c.cached_keys():
        c._cache[key] = _pa27_build(p, c, fit, floor, k, lr, (form,), lag, wt, cap, rank)[form]
    return c._cache[key]


def _pa27(p, c: Ctx, form: str = "z", **kw) -> np.ndarray:
    """The score after the guards: minus the stock's mean signed pair reading."""
    return _pa5_fin(p, c, -_pa27_get(p, c, form=form, **kw))


# ---- batch 1 (planned before any result): the catalogue's form and its variants (R2_MR
# floor, pairs per stock, the likelihood-ratio test), the fit (exact likelihood), PA8's
# weighted form, the timing (15:30), the same pairs' plain spread, the PA26 lessons (spread
# change at 15:30, the previous rebuild's fit) and the Engle-Granger pair controls


@alpha(_R, FAMILY, "PA27", "Minus the mean signed z of the Kalman-filtered AR(1) state M^ (/ its "
       "in-window sd) of the stock's 5 best same-sic2 pairs by R2_MR (random walk + AR(1) "
       "spread, Whittle ML fit every 21 sessions on 252, R2_MR >= 0.5, half-life 2-20); bars "
       "to t-1", horizon="1-3w")  # fmt: skip
def pa27_main(p, c):
    return _pa27(p, c)


@alpha(f"{_R}__r3", FAMILY, "PA27", "PA27 with the R2_MR floor at 0.3", horizon="1-3w")
def pa27_r3(p, c):
    return _pa27(p, c, floor=0.3)


@alpha(f"{_R}__r7", FAMILY, "PA27", "PA27 with the R2_MR floor at 0.7", horizon="1-3w")
def pa27_r7(p, c):
    return _pa27(p, c, floor=0.7)


@alpha(f"{_R}__k3", FAMILY, "PA27", "PA27 with each stock's 3 best pairs", horizon="1-3w")
def pa27_k3(p, c):
    return _pa27(p, c, k=3)


@alpha(f"{_R}__k10", FAMILY, "PA27", "PA27 with each stock's 10 best pairs", horizon="1-3w")
def pa27_k10(p, c):
    return _pa27(p, c, k=10)


@alpha(f"{_R}__lr", FAMILY, "PA27", "PA27 with pairs also passing the likelihood-ratio test "
       "against a pure random walk (5% value simulated under the same pipeline)",
       horizon="1-3w")  # fmt: skip
def pa27_lr(p, c):
    return _pa27(p, c, lr=True)


@alpha(f"{_R}__kf", FAMILY, "PA27", "PA27 with the exact Kalman likelihood (local grid around "
       "the Whittle fit) for the parameters, the selection and the filter", horizon="1-3w")  # fmt: skip
def pa27_kf(p, c):
    return _pa27(p, c, fit="kf")


@alpha(f"{_R}__wt", FAMILY, "PA27", "PA8's weighted form: no R2_MR floor, each pair's z weighted "
       "by its R2_MR (5 best pairs)", horizon="1-3w")  # fmt: skip
def pa27_wt(p, c):
    return _pa27(p, c, floor=0.0, wt=True)


@alpha(f"{_R}__1530", FAMILY, "PA27", "PA27 with M^ after a provisional Kalman update on the "
       "spread at 15:30 of t (logp_1530 of both legs)", horizon="1-3w")  # fmt: skip
def pa27_1530(p, c):
    return _pa27(p, c, form="z15")


@alpha(f"{_R}__raw", FAMILY, "PA27", "Same pairs, the plain spread: minus the mean signed "
       "W(t-1) / sd(W), stopped above 4 (does trading only the AR state help?)",
       horizon="1-3w")  # fmt: skip
def pa27_raw(p, c):
    return _pa27(p, c, form="raw")


@alpha(f"{_R}__dw5_1530", FAMILY, "PA27", "Same pairs, minus the change of the spread from the "
       "close of t-5 to 15:30 of t over sd(dW) sqrt 5 (PA26's best reading)", horizon="1w")  # fmt: skip
def pa27_dw5_1530(p, c):
    return _pa27(p, c, form="dw15")


@alpha(f"{_R}__lag", FAMILY, "PA27", "PA27 served by the previous rebuild's pairs and parameters "
       "(the filter runs on; every M^ at least 21 sessions out of sample)", horizon="1-3w")  # fmt: skip
def pa27_lag(p, c):
    return _pa27(p, c, lag=1)


@alpha(f"{_R}__ctrl_eg", FAMILY, "PA27", "Control (rx_stat_coint at decision-1 timing): same "
       "candidates, Engle-Granger pairs (ADF t <= -3.34, half-life 2-20), each stock's 3 best by "
       "ADF t, minus the mean signed spread z at t-1", horizon="1-3w")  # fmt: skip
def pa27_ctrl_eg(p, c):
    return _pa27(p, c, fit="eg", k=3, form="raw")


@alpha(f"{_R}__ctrl_eg5", FAMILY, "PA27", "Control: __ctrl_eg with 5 pairs per stock "
       "(like-for-like with the main)", horizon="1-3w")  # fmt: skip
def pa27_ctrl_eg5(p, c):
    return _pa27(p, c, fit="eg", k=5, form="raw")


# ---- batch 2 (diagnosis: the selected pairs are near-pure AR (median R2_MR 0.996, 79% above
# 0.95), so M^ ~ W and the main (0.81) ~ the plain spread on the same pairs (0.78), below the
# Engle-Granger control (0.93 / 0.99); R2_MR >= 0.5 passes 37% of candidates (45% of
# simulated non-cointegrated pairs), so the floor selects little. The LR test (1.11) and the
# exact likelihood (1.00) help; 15:30 helps (0.95); the spread change at 15:30 is 1.60. At the
# pair level fading M^ beats fading W only for R2_MR 0.8-0.95, where the RW part is material.
# Tests: the partial band R2_MR < 0.95, ranking by the LR, the exact fit with the LR test, the
# LR selection at 15:30, the change of M^, the lag device on the changes, the EG controls at
# 15:30)


@alpha(f"{_R}__band", FAMILY, "PA27", "PA27 on partially cointegrated pairs only: 0.5 <= R2_MR "
       "< 0.95 (a material random-walk part)", horizon="1-3w")  # fmt: skip
def pa27_band(p, c):
    return _pa27(p, c, cap=0.95)


@alpha(f"{_R}__band_raw", FAMILY, "PA27", "Control for __band: the same pairs, the plain spread "
       "W(t-1) / sd(W)", horizon="1-3w")  # fmt: skip
def pa27_band_raw(p, c):
    return _pa27(p, c, cap=0.95, form="raw")


@alpha(f"{_R}__band_lr", FAMILY, "PA27", "__band with the likelihood-ratio test", horizon="1-3w")
def pa27_band_lr(p, c):
    return _pa27(p, c, cap=0.95, lr=True)


@alpha(f"{_R}__bylr", FAMILY, "PA27", "PA27 with each stock's 5 pairs of largest LR against a "
       "pure random walk (R2_MR >= 0.5, half-life 2-20)", horizon="1-3w")  # fmt: skip
def pa27_bylr(p, c):
    return _pa27(p, c, rank="lr")


@alpha(f"{_R}__kf_lr", FAMILY, "PA27", "__kf (exact likelihood) with the likelihood-ratio test",
       horizon="1-3w")  # fmt: skip
def pa27_kf_lr(p, c):
    return _pa27(p, c, fit="kf", lr=True)


@alpha(f"{_R}__lr_1530", FAMILY, "PA27", "__lr with M^ after a provisional update at 15:30 of t",
       horizon="1-3w")  # fmt: skip
def pa27_lr_1530(p, c):
    return _pa27(p, c, lr=True, form="z15")


@alpha(f"{_R}__dm5_1530", FAMILY, "PA27", "Minus the change of M^ from the close of t-5 to 15:30 "
       "of t over its in-window sd (the AR state's recent move)", horizon="1w")  # fmt: skip
def pa27_dm5_1530(p, c):
    return _pa27(p, c, form="dm15")


@alpha(f"{_R}__dw5_1530_lag", FAMILY, "PA27", "__dw5_1530 served by the previous rebuild's pairs "
       "and hedge (every spread value out of sample)", horizon="1w")  # fmt: skip
def pa27_dw5_1530_lag(p, c):
    return _pa27(p, c, form="dw15", lag=1)


@alpha(f"{_R}__dm5_1530_lag", FAMILY, "PA27", "__dm5_1530 served by the previous rebuild",
       horizon="1w")  # fmt: skip
def pa27_dm5_1530_lag(p, c):
    return _pa27(p, c, form="dm15", lag=1)


@alpha(f"{_R}__ctrl_eg_1530", FAMILY, "PA27", "Control: __ctrl_eg5 with the spread at 15:30 of t",
       horizon="1-3w")  # fmt: skip
def pa27_ctrl_eg_1530(p, c):
    return _pa27(p, c, fit="eg", k=5, form="raw15")


@alpha(f"{_R}__ctrl_eg_dw5_1530", FAMILY, "PA27", "Control: the Engle-Granger pairs' spread "
       "change from the close of t-5 to 15:30 of t (5 pairs), like-for-like with __dw5_1530",
       horizon="1w")  # fmt: skip
def pa27_ctrl_eg_dw5_1530(p, c):
    return _pa27(p, c, fit="eg", k=5, form="dw15")


# ---- batch 3 (diagnosis: on genuinely partial pairs (0.5 <= R2_MR < 0.95) fading M^ beats
# fading the plain spread, 1.11 against 0.78, and with the LR test the band reaches 1.61 (IC t
# 1.8): the thesis works where the random-walk part is material and the AR part is
# evidenced. The 15:30 update lifts the LR selection (1.11 -> 1.39). The change readings are
# 1.60 (spread or M^), and the lag device does not help them here. Tests: the band with the
# LR test at 15:30, its plain-spread control, its plateau (pairs per stock, band edges, the
# floor), the change of M^ on the band, and level-change blends as in PA26)


@alpha(f"{_R}__band_lr_1530", FAMILY, "PA27", "__band_lr with M^ after a provisional update at "
       "15:30 of t", horizon="1-3w")  # fmt: skip
def pa27_band_lr_1530(p, c):
    return _pa27(p, c, cap=0.95, lr=True, form="z15")


@alpha(f"{_R}__band_lr_raw", FAMILY, "PA27", "Control for __band_lr: the same pairs, the plain "
       "spread W(t-1) / sd(W)", horizon="1-3w")  # fmt: skip
def pa27_band_lr_raw(p, c):
    return _pa27(p, c, cap=0.95, lr=True, form="raw")


@alpha(f"{_R}__band_lr_k3", FAMILY, "PA27", "__band_lr with each stock's 3 best pairs",
       horizon="1-3w")  # fmt: skip
def pa27_band_lr_k3(p, c):
    return _pa27(p, c, cap=0.95, lr=True, k=3)


@alpha(f"{_R}__band_lr_k10", FAMILY, "PA27", "__band_lr with each stock's 10 best pairs",
       horizon="1-3w")  # fmt: skip
def pa27_band_lr_k10(p, c):
    return _pa27(p, c, cap=0.95, lr=True, k=10)


@alpha(f"{_R}__band90_lr", FAMILY, "PA27", "__band_lr with R2_MR < 0.9", horizon="1-3w")
def pa27_band90_lr(p, c):
    return _pa27(p, c, cap=0.9, lr=True)


@alpha(f"{_R}__band98_lr", FAMILY, "PA27", "__band_lr with R2_MR < 0.98", horizon="1-3w")
def pa27_band98_lr(p, c):
    return _pa27(p, c, cap=0.98, lr=True)


@alpha(f"{_R}__band_lr_r3", FAMILY, "PA27", "__band_lr with the R2_MR floor at 0.3",
       horizon="1-3w")  # fmt: skip
def pa27_band_lr_r3(p, c):
    return _pa27(p, c, floor=0.3, cap=0.95, lr=True)


@alpha(f"{_R}__band_lr_dm5_1530", FAMILY, "PA27", "__dm5_1530 (the change of M^ to 15:30) on "
       "the __band_lr pairs", horizon="1w")  # fmt: skip
def pa27_band_lr_dm5_1530(p, c):
    return _pa27(p, c, cap=0.95, lr=True, form="dm15")


def _pa27_blend(a: np.ndarray, b: np.ndarray, union: bool = False) -> np.ndarray:
    """Equal blend of the cross-sectional ranks (centred); ``union``: the mean of the ranks
    a name has, else only names with both."""
    ra, rb_ = ops.cs_rank(a), ops.cs_rank(b)
    if union:
        n = np.isfinite(ra).astype(np.float64) + np.isfinite(rb_)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(n > 0, (np.nan_to_num(ra) + np.nan_to_num(rb_)) / n, np.nan)
    return np.where(np.isfinite(ra) & np.isfinite(rb_), 0.5 * (ra + rb_), np.nan)


@alpha(f"{_R}__blend_1530", FAMILY, "PA27", "Equal blend of the ranks of __band_lr_1530 (the AR "
       "state on partial pairs) and __dm5_1530 (the change of M^ on the main's pairs), names "
       "with either (union)", horizon="1-2w")  # fmt: skip
def pa27_blend_1530(p, c):
    a = _pa27(p, c, cap=0.95, lr=True, form="z15")
    return _pa27_blend(a, _pa27(p, c, form="dm15"), union=True)


@alpha(f"{_R}__blendi_1530", FAMILY, "PA27", "__blend_1530 on names with both readings only",
       horizon="1-2w")  # fmt: skip
def pa27_blendi_1530(p, c):
    a = _pa27(p, c, cap=0.95, lr=True, form="z15")
    return _pa27_blend(a, _pa27(p, c, form="dm15"))


# --------------------------------------------------------------------------- PA23 / PA32
#
# PA32 ``fresh_divergence``: pair gaps that are going to close do so quickly; the longer a gap
# has stayed open, the more likely it reflects real news about one leg. Weighting each open
# gap by its freshness concentrates the bet on liquidity-driven gaps (Engelberg, Gao &
# Jagannathan 2009). Built on PA23 ``distance_pairs`` (the pair set and z_ij, K = 5; PA23 has no
# report of its own yet, and its plain spread score is registered here as PA32's control).
# Report: docs/alpha_research/reports/px_stat_arb/PA32.md.
#
# Formation (PA23, the distance method of Gatev, Goetzmann & Rouwenhorst 2006) at PA5's rebuild
# rows r (every 21 sessions), on the 252 sessions w0 = r - 251 .. r, serving score rows r + 1
# .. r + 21 (data to t - 1 >= r only): names primary at r with sic2 known and at least 250 of
# the 252 log prices (a missing one filled from the neighbouring session); P_i = logp_i -
# logp_i(w0); each stock keeps the K partners in its sic2 at r (other cik) with the lowest sum
# of (P_i - P_j)^2 over the window; sigma_ij = sd of P_i - P_j over the window. Daily, the same
# normalisation extended: z_ij(s) = (P_i(s) - P_j(s)) / sigma_ij on data rows s <= t - 1 (log
# prices forward-filled for the state; a reading needs both bars of s). A pair with |z| > 4 on
# a data row from r on is dropped for the rest of the period (every form).
# age_ij(s): sessions since |z_ij| last rose through 1.5 (|z(u)| >= 1.5 > |z(u - 1)|, u <= s),
# on the pair's own z from the window start w0 (where z = 0), so a pair re-formed at a refresh
# starts its history afresh under the new definition and never inherits an age.
# Scores (high = rich; the alpha is minus it): PA23 (``__ctrl_pa23``) the mean over the stock's
# live pairs of clip(z, -4, 4); PA32 the mean over the live pairs of z * wgt * 1[|z| >= 1.5]
# with wgt = exp(-age / tau) (tau 3, 5, 10), 1[age <= 10] (the hard cut) or |z(d) - z(d - 2)|
# (the speed of opening); ``__exj``: a pair with a JUMP on either leg in t-5 .. t-1 is left
# out. Then PA1's guards (STALE, YOUNG, PIN), demeaning and +-3 robust-sd winsorising
# (``_pa5_fin``). Every input is from rows <= t - 1.

_S = "r2_pa32_fresh_divergence"
_PA32_W = 252
_PA32_K = 5
_PA32_OPEN = 1.5


def _pa32_one(p, c: Ctx, r: int, cik: np.ndarray, k: int = _PA32_K) -> dict | None:
    """One PA23 formation at row r: {"st": stock column, "pt": partner column (one entry per
    stock and partner), "sd": sigma_ij over the window}."""
    W = _PA32_W
    w0 = r - W + 1
    if w0 < 0:
        return None
    L = np.asarray(p.logp[w0 : r + 1], dtype=np.float64)
    okc = p.primary[r] & (p.sic2[r] >= 0) & (np.isfinite(L).sum(0) >= W - 2)
    qc = np.flatnonzero(okc)
    if len(qc) < 40:
        return None
    Lq = _pa26_fill(L[:, qc])
    P = Lq - Lq[0]
    s2, ck = p.sic2[r, qc].astype(np.int64), cik[qc]
    si, pj = [], []
    for g in np.unique(s2):
        m = np.flatnonzero(s2 == g)
        if len(m) < 2:
            continue
        Pg = P[:, m]
        n2 = (Pg * Pg).sum(0)
        ssd = n2[:, None] + n2[None, :] - 2 * (Pg.T @ Pg)
        ssd[ck[m][:, None] == ck[m][None, :]] = np.inf  # itself and other lines of its company
        kk = min(k, len(m) - 1)
        o = np.argsort(ssd, axis=1, kind="stable")[:, :kk]
        ok = np.isfinite(np.take_along_axis(ssd, o, 1))
        rr = np.broadcast_to(np.arange(len(m))[:, None], o.shape)
        si.append(m[rr[ok]])
        pj.append(m[o[ok]])
    if not si:
        return None
    i, j = np.concatenate(si), np.concatenate(pj)
    sd = (P[:, i] - P[:, j]).std(0, ddof=1)
    good = sd > 0
    return {"st": qc[i[good]].astype(np.int32), "pt": qc[j[good]].astype(np.int32),
            "sd": sd[good]}  # fmt: skip


def _pa32_rebuilds(p, c: Ctx, k: int = _PA32_K) -> dict:
    """{r: ``_pa32_one``} for every rebuild row the score rows need (PA26's rows)."""
    key = f"r2pa32_rb_{k}"
    if key not in c._cache:
        out = {}
        for r in _pa26_rows(p, c):
            one = _pa32_one(p, c, r, company_row(p, r), k)
            if one is not None:
                out[r] = one
        c._cache[key] = out
    return c._cache[key]


def _pa32_state(p, c: Ctx, r: int, d: dict, t1: int) -> tuple[np.ndarray, ...]:
    """One formation's pair state on data rows w0 .. t1 - 2 (E entries): z, both bars present,
    age (NaN where |z| < 1.5), the stop (from row r on; row index s - w0) and the
    normalisation base logp(w0) of the stock and of the partner (E,)."""
    W = _PA32_W
    w0 = r - W + 1
    st, pt = d["st"], d["pt"]
    legs, li = np.unique(np.r_[st, pt], return_inverse=True)
    Lr = np.asarray(p.logp[w0 : t1 - 1][:, legs], dtype=np.float64)
    Lf = _pa26_fill(Lr)
    b0 = Lf[0].copy()
    Lf = Lf - b0
    ls, lp_ = li[: len(st)], li[len(st) :]
    Z = (Lf[:, ls] - Lf[:, lp_]) / d["sd"]
    has = np.isfinite(Lr[:, ls]) & np.isfinite(Lr[:, lp_])
    op = np.abs(Z) >= _PA32_OPEN
    cr = op.copy()
    cr[1:] &= ~op[:-1]
    idx = np.arange(Z.shape[0])[:, None]
    last = np.maximum.accumulate(np.where(cr, idx, -1), axis=0)
    age = np.where(op & (last >= 0), idx - last, np.nan)
    stop = np.zeros(Z.shape, dtype=bool)
    stop[W - 1 :] = np.maximum.accumulate(np.abs(Z[W - 1 :]) > 4, axis=0)
    return Z, has, age, stop, b0[ls], b0[lp_]


_PA32_TAU = {"d3": 3.0, "d5": 5.0, "d10": 10.0}


def _pa32_build(p, c: Ctx, form: str, exj: bool = False, k: int = _PA32_K,
                snap: bool = False) -> np.ndarray:  # fmt: skip
    """(T, N) at the score row t (before the guards; high = the stock is rich against its
    pairs): the mean over the stock's live pairs of the pair reading at d = t - 1. ``ctrl``:
    clip(z, -4, 4) (PA23); ``d3``/``d5``/``d10``: z exp(-age / tau) on open gaps (|z| >= 1.5),
    0 on the others; ``cut10``: z on gaps opened at most 10 sessions ago; ``speed``: z |z(d) -
    z(d - 2)| on open gaps; ``old``: minus z on gaps open more than 15 sessions (follow them).
    ``exj``: pairs with a JUMP on either leg in t-5 .. t-1 left out. ``snap``: the reading is
    z at 15:30 of t (``logp_1530`` of both legs, same normalisation and sigma); its age is 0 if
    the gap opened on the partial day, else the age at d + 1; the speed runs from d - 1; a
    reading above 4 in size is left out (the stop on the full sessions still applies)."""
    import scipy.sparse as sp

    rb = _pa32_rebuilds(p, c, k)
    T, N, W = p.T, p.N, _PA32_W
    jmp = _jump_recent(p, c) if exj else None
    l15 = np.asarray(c.logp_1530, dtype=np.float64) if snap else None
    out = np.full((T, N), np.nan, dtype=c.float_dtype)
    for r, d in rb.items():
        t0, t1 = r + 1, min(r + 1 + _PA5_EVERY, T)
        if t0 >= t1 or len(d["st"]) == 0:
            continue
        w0 = r - W + 1
        Z, has, age, stop, bs, bp = _pa32_state(p, c, r, d, t1)
        rows = np.arange(t0, t1)
        j = rows - 1 - w0  # data row t - 1
        zj, aj, zp = Z[j], age[j], Z[j - 2]
        live = has[j] & ~stop[j]
        with np.errstate(invalid="ignore"):
            if snap:
                L15 = l15[rows]
                z15 = ((L15[:, d["st"]] - bs) - (L15[:, d["pt"]] - bp)) / d["sd"]
                was = np.abs(zj) >= _PA32_OPEN
                aj = np.where(np.abs(z15) >= _PA32_OPEN, np.where(was, aj + 1, 0.0), np.nan)
                zj, zp = z15, Z[j - 1]
                live = ~stop[j] & np.isfinite(z15) & (np.abs(z15) <= 4)
            if form == "ctrl":
                v = np.clip(zj, -4.0, 4.0)
            else:
                opn = np.abs(zj) >= _PA32_OPEN
                if form in _PA32_TAU:
                    wgt = np.exp(-aj / _PA32_TAU[form])
                elif form == "cut10":
                    wgt = (aj <= 10).astype(np.float64)
                elif form == "speed":
                    wgt = np.abs(zj - zp)
                elif form == "old":
                    wgt = -(aj > 15).astype(np.float64)
                else:
                    raise ValueError(form)
                v = np.where(opn, zj * wgt, 0.0)
        if exj:
            jr = jmp[rows]
            live &= ~(jr[:, d["st"]] | jr[:, d["pt"]])
        live &= np.isfinite(v)
        E = len(d["st"])
        A = sp.csr_matrix((np.ones(E), (np.arange(E), d["st"])), shape=(E, N))
        num = (A.T @ np.where(live, v, 0.0).T).T
        den = (A.T @ live.T.astype(np.float64)).T
        with np.errstate(invalid="ignore", divide="ignore"):
            out[rows] = np.where(den > 0, num / den, np.nan)
    return out


def _pa32(p, c: Ctx, form: str = "d5", exj: bool = False, k: int = _PA32_K,
         snap: bool = False) -> np.ndarray:  # fmt: skip
    """The score after the guards: minus the stock's mean pair reading."""
    key = f"r2pa32_{form}_{int(exj)}_{k}_{int(snap)}"
    if key not in c.cached_keys():
        c._cache[key] = _pa32_build(p, c, form, exj, k, snap)
    return _pa5_fin(p, c, -c._cache[key])


# ---- batch 1 (planned before any result): the catalogue's form (decay 5), its grid (decay 3
# and 10, the hard cut at 10 sessions, the speed of opening, [exJ] on either leg) and the
# control, PA23's plain spread on the same pairs


@alpha(_S, FAMILY, "PA32", "Minus the mean over the stock's 5 distance pairs (same sic2, lowest "
       "sum of squared normalised-price gaps over 252 sessions, re-formed every 21) of z "
       "exp(-age / 5) on gaps with |z| >= 1.5, age = sessions since |z| rose through 1.5; bars "
       "to t-1", horizon="1-3w")  # fmt: skip
def pa32_main(p, c):
    return _pa32(p, c, "d5")


@alpha(f"{_S}__d3", FAMILY, "PA32", "PA32 with the age decay at 3 sessions", horizon="1-2w")
def pa32_d3(p, c):
    return _pa32(p, c, "d3")


@alpha(f"{_S}__d10", FAMILY, "PA32", "PA32 with the age decay at 10 sessions", horizon="1-3w")
def pa32_d10(p, c):
    return _pa32(p, c, "d10")


@alpha(f"{_S}__cut10", FAMILY, "PA32", "PA32 with a hard cut: z on open gaps whose crossing was "
       "at most 10 sessions ago, unweighted", horizon="1-3w")  # fmt: skip
def pa32_cut10(p, c):
    return _pa32(p, c, "cut10")


@alpha(f"{_S}__speed", FAMILY, "PA32", "PA32 weighting open gaps by the speed of opening, |z(d) - "
       "z(d-2)|, instead of the age decay", horizon="1-2w")  # fmt: skip
def pa32_speed(p, c):
    return _pa32(p, c, "speed")


@alpha(f"{_S}__exj", FAMILY, "PA32", "PA32 leaving out pairs with a JUMP day on either leg in "
       "the last 5 sessions", horizon="1-3w")  # fmt: skip
def pa32_exj(p, c):
    return _pa32(p, c, "d5", exj=True)


@alpha(f"{_S}__ctrl_pa23", FAMILY, "PA32", "Control (PA23 distance_pairs, the unweighted spread): "
       "minus the mean over the same 5 pairs of clip(z, -4, 4), every gap at full weight",
       horizon="1-3m")  # fmt: skip
def pa32_ctrl_pa23(p, c):
    return _pa32(p, c, "ctrl")


# ---- batch 2 (added after seeing batch 1; diagnosis on ex rows: the age gradient is real but
# the base is weak. The plain PA23 spread is 0.26 at h0 and the decay doubles it (0.56). Open
# gaps 0-2 sessions old converge the next day (t 2.0 at the pair level), gaps open more than 30
# sessions keep widening (stock rank IC -0.68%, t -2.7): old gaps continue. Under the rank
# transform a stock holding only old gaps (score near 0, sign of the old gap) still gets a
# visible weight, so the book leans on gaps that continue; and with bars to t-1 the day-t move
# of the fastest-closing (freshest) gaps is lost. Tests: the z transform (weight sizes the
# bet), the 15:30 reading, both, the 15:30 control, and the old gaps followed on their own)


@alpha(f"{_S}__z", FAMILY, "PA32", "PA32 with the z transform instead of rank, so the age weight "
       "sizes the bet (old gaps near zero weight)", horizon="1-3w", transform="z")  # fmt: skip
def pa32_z(p, c):
    return _pa32(p, c, "d5")


@alpha(f"{_S}__1530", FAMILY, "PA32", "PA32 read at 15:30 of t: z from logp_1530 of both legs, "
       "age 0 for a gap that opened on the partial day", horizon="1-2w")  # fmt: skip
def pa32_1530(p, c):
    return _pa32(p, c, "d5", snap=True)


@alpha(f"{_S}__1530_z", FAMILY, "PA32", "__1530 with the z transform", horizon="1-2w",
       transform="z")  # fmt: skip
def pa32_1530_z(p, c):
    return _pa32(p, c, "d5", snap=True)


@alpha(f"{_S}__ctrl_pa23_1530", FAMILY, "PA32", "Control: the PA23 plain spread read at 15:30 "
       "of t (like-for-like with __1530)", horizon="1-3m")  # fmt: skip
def pa32_ctrl_pa23_1530(p, c):
    return _pa32(p, c, "ctrl", snap=True)


@alpha(f"{_S}__old", FAMILY, "PA32", "The other side of the thesis: follow gaps open more than 15 "
       "sessions (plus the mean of z over them, zero for other pairs)", horizon="1-3w")  # fmt: skip
def pa32_old(p, c):
    return _pa32(p, c, "old")


# ---- batch 3 (added after seeing batch 2: the 15:30 reading and the z transform each help and
# add up, __1530_z 0.89 at h0 against 0.32 for the like-for-like plain spread; following old
# gaps is flat at h0 and 0.42 at h40, a slow continuation. Tests, the plateau of __1530_z: the
# decay at 3 and 10, the hard cut, [exJ] on either leg, and the control with the z transform)


@alpha(f"{_S}__1530_z_d3", FAMILY, "PA32", "__1530_z with the age decay at 3 sessions",
       horizon="1-2w", transform="z")  # fmt: skip
def pa32_1530_z_d3(p, c):
    return _pa32(p, c, "d3", snap=True)


@alpha(f"{_S}__1530_z_d10", FAMILY, "PA32", "__1530_z with the age decay at 10 sessions",
       horizon="1-2w", transform="z")  # fmt: skip
def pa32_1530_z_d10(p, c):
    return _pa32(p, c, "d10", snap=True)


@alpha(f"{_S}__1530_z_cut10", FAMILY, "PA32", "__1530_z with the hard cut (gaps opened at most "
       "10 sessions ago, unweighted)", horizon="1-2w", transform="z")  # fmt: skip
def pa32_1530_z_cut10(p, c):
    return _pa32(p, c, "cut10", snap=True)


@alpha(f"{_S}__1530_z_exj", FAMILY, "PA32", "__1530_z leaving out pairs with a JUMP day on "
       "either leg in the last 5 sessions", horizon="1-2w", transform="z")  # fmt: skip
def pa32_1530_z_exj(p, c):
    return _pa32(p, c, "d5", exj=True, snap=True)


@alpha(f"{_S}__ctrl_pa23_1530_z", FAMILY, "PA32", "Control: __ctrl_pa23_1530 with the z "
       "transform (like-for-like with __1530_z)", horizon="1-3m", transform="z")  # fmt: skip
def pa32_ctrl_pa23_1530_z(p, c):
    return _pa32(p, c, "ctrl", snap=True)


# --------------------------------------------------------------------------- PA36
#
# PA36 ``slow_twins``: some pairs share fundamentals (their weekly returns correlate highly) but
# at least one leg adjusts slowly (their daily returns correlate much less: the Epps effect). In
# such a pair a daily gap is unfinished price discovery, so it closes. Report:
# docs/alpha_research/reports/px_stat_arb/PA36.md.
#
# Inputs (catalogue shared definitions): e^mkt = x - beta mkt (``_pa25_emkt``: beta = 0.7 b +
# 0.3, b the 252-session slope of xw on mkt through s - 1); its clipped twin ew = xw - beta mkt
# is used only to estimate correlations and hedge ratios.
# Formation at PA5's rebuild rows r (every 21 sessions, ``_pa26_rows``), serving score rows
# r + 1 .. r + 21, on the 504 sessions of ew ending r (data to t - 1 only): names primary at r
# with at least 450 of the 504 residuals. rho_d = daily correlation (each name demeaned, a
# missing day counts 0); rho_w = correlation of the non-overlapping 5-session sums (blocks end
# at r; ``b10``: 10-session sums). T_5(i): the 5 partners of other cik with the largest
# rho_w - rho_d among those with rho_w >= the floor (0.5; 0.4 / 0.6 variants). beta_ij = rho_w
# sd_w(i) / sd_w(j) from the same block sums, clipped to [0.2, 5]. Pairs are directed: i's score
# averages over i's own list.
# Controls on the same formation: ``match`` (the catalogue's doubt test: for each T_5 partner j
# of i, the unused name k of other cik, outside T_5(i), with rho_d(i, k) nearest rho_d(i, j):
# ordinary correlation peers with the same rho_d, no selection on the weekly-daily gap),
# ``topd`` (the 5 highest rho_d: ordinary correlation peers), ``topw`` (the 5 highest rho_w,
# no rho_d term) and ``anti`` (batch 2: the same candidates, rho_w >= 0.5, but the 5 with the
# smallest rho_w - rho_d); beta as above.
# Daily (unclipped e^mkt): spread s_ij(u) = e_i(u) - beta_ij e_j(u); gap = sum of s_ij over
# the n sessions t - n .. t - 1 (all present); sigma_ij = 63-session sd of s_ij through t - 1
# (at least 40); z_ij = gap / (sigma_ij sqrt n). Stop (shared guard): a pair with |z| > 4 at a
# score row of the period is dropped from that row to the next rebuild. Stock score = minus the
# mean z over its live pairs. ``slow``: only pairs where i is the leg with fewer trades (median
# daily trades over the 63 sessions to r). ``exj``: pairs with a JUMP on either leg in t-5 ..
# t-1 left out. Then PA1's guards (STALE, YOUNG, PIN), demeaning and +-3 robust-sd winsorising.

_U = "r2_pa36_slow_twins"
_PA36_W = 504
_PA36_K = 5
_PA36_MINOBS = 450
_PA36_SD = 63
_PA36_BETA = (0.2, 5.0)
# selection -> (block length, rho_w floor, kind)
_PA36_SELS = {"f50": (5, 0.5, "gap"), "f40": (5, 0.4, "gap"), "f60": (5, 0.6, "gap"),
              "b10": (10, 0.5, "gap"), "match": (5, 0.5, "match"), "topd": (5, None, "topd"),
              "topw": (5, None, "topw"), "f70": (5, 0.7, "gap"), "anti": (5, 0.5, "anti")}  # fmt: skip


def _pa36_ew(p, c: Ctx) -> np.ndarray:
    """(T, N) the clipped market residual xw - beta mkt (estimation only)."""
    return c.get("r2pa36_ew", lambda: _xw(p, c) - _pa25_beta(p, c) * _pa25_mkt(p, c)[:, None])


def _pa36_corr(Z: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Correlation matrix and sd of the (already demeaned, zero-filled) columns of Z."""
    G = Z.T @ Z
    sd = np.sqrt(np.clip(np.diag(G), 0.0, None))
    sd = np.where(sd > 0, sd, np.nan)
    return G / np.outer(sd, sd), sd


def _pa36_mats(p, c: Ctx, r: int, cik: np.ndarray) -> dict | None:
    """The formation matrices at row r: {"qc", "rd", "rw": {5: (rho_w, sd_w), 10: ...}, "ban"}
    (``ban``: the name itself and other lines of its company)."""
    W = _PA36_W
    w0 = r - W + 1
    if w0 < 0:
        return None
    X = np.asarray(_pa36_ew(p, c)[w0 : r + 1], dtype=np.float64)
    okc = p.primary[r] & (np.isfinite(X).sum(0) >= _PA36_MINOBS)
    qc = np.flatnonzero(okc)
    if len(qc) < 40:
        return None
    X = X[:, qc]
    fin = np.isfinite(X)
    mu = np.where(fin, X, 0.0).sum(0) / fin.sum(0)
    Z = np.where(fin, X - mu, 0.0)
    rd, _ = _pa36_corr(Z)
    rw = {}
    for b in (5, 10):
        m = (W // b) * b
        B = Z[W - m :].reshape(m // b, b, len(qc)).sum(1)
        rw[b] = _pa36_corr(B - B.mean(0))
    ck = cik[qc]
    ban = ck[:, None] == ck[None, :]
    np.fill_diagonal(ban, True)
    return {"qc": qc, "rd": rd, "rw": rw, "ban": ban}


def _pa36_top(key: np.ndarray, k: int) -> tuple[np.ndarray, np.ndarray]:
    """(row, col) of each row's k largest finite entries of key (-inf = not allowed)."""
    kk = min(k, key.shape[1] - 1)
    idx = np.argpartition(-key, kk - 1, axis=1)[:, :kk]
    v = np.take_along_axis(key, idx, 1)
    rr = np.broadcast_to(np.arange(key.shape[0])[:, None], idx.shape)
    ok = np.isfinite(v)
    return rr[ok], idx[ok]


def _pa36_match(rd: np.ndarray, ban: np.ndarray, i: np.ndarray, j: np.ndarray):
    """For each (i, j) of T_5, the unused partner k of i (not banned, outside T_5(i)) with
    rho_d(i, k) nearest rho_d(i, j), chosen in the order of i's list."""
    used = ban.copy()
    used[i, j] = True
    first = np.r_[True, i[1:] != i[:-1]]  # i is sorted: slot = position in its stock's list
    run = np.cumsum(first) - 1
    starts = np.flatnonzero(first)
    slot = np.arange(len(i)) - starts[run]
    ki, kk = [], []
    for s in range(int(slot.max()) + 1 if len(i) else 0):
        sel = slot == s
        ii, jj = i[sel], j[sel]
        D = np.abs(rd[ii] - rd[ii, jj][:, None])
        D[used[ii]] = np.inf
        k = np.argmin(D, axis=1)
        ok = np.isfinite(D[np.arange(len(ii)), k])
        ki.append(ii[ok])
        kk.append(k[ok])
        used[ii[ok], k[ok]] = True
    if not ki:
        return np.zeros(0, np.int64), np.zeros(0, np.int64)
    return np.concatenate(ki), np.concatenate(kk)


def _pa36_one(p, c: Ctx, r: int, cik: np.ndarray, trades: bool = True) -> dict | None:
    """One formation at row r: {sel: (st, pt, beta, rho_w, rho_d)} (absolute columns) and
    "tr": the median daily trades over the 63 sessions to r ((N,), NaN outside the set)."""
    M = _pa36_mats(p, c, r, cik)
    if M is None:
        return None
    qc, rd, rw, ban = M["qc"], M["rd"], M["rw"], M["ban"]
    out: dict = {}
    for sel, (b, floor, kind) in _PA36_SELS.items():
        w, sdw = rw[b]
        with np.errstate(invalid="ignore"):
            if kind == "gap":
                key = np.where(~ban & (w >= floor) & np.isfinite(rd), w - rd, -np.inf)
            elif kind == "topd":
                key = np.where(~ban & np.isfinite(rd), rd, -np.inf)
            elif kind == "topw":
                key = np.where(~ban & np.isfinite(w), w, -np.inf)
            elif kind == "anti":  # the reverse selection: the smallest rho_w - rho_d
                key = np.where(~ban & (w >= floor) & np.isfinite(rd), rd - w, -np.inf)
        if kind == "match":
            i0, j0 = out["_f50ij"]
            i, j = _pa36_match(np.where(np.isfinite(rd), rd, np.inf), ban, i0, j0)
        else:
            i, j = _pa36_top(key, _PA36_K)
        beta = np.clip(w[i, j] * sdw[i] / sdw[j], *_PA36_BETA)
        good = np.isfinite(beta)
        i, j = i[good], j[good]
        if sel == "f50":
            out["_f50ij"] = (i, j)
        out[sel] = (qc[i].astype(np.int32), qc[j].astype(np.int32), beta[good],
                    w[i, j].astype(np.float32), rd[i, j].astype(np.float32))  # fmt: skip
    out.pop("_f50ij")
    if trades:
        tr = np.full(p.N, np.nan)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            tr[qc] = np.nanmedian(np.asarray(p.trades[max(r - 62, 0) : r + 1][:, qc],
                                             dtype=np.float64), 0)  # fmt: skip
        out["tr"] = tr
    return out


def _pa36_cik(p, r: int) -> np.ndarray:
    """(N,) company codes on row ``r`` (``panel.company_row``): one company then, one code."""
    return company_row(p, r)


def _pa36_rebuilds(p, c: Ctx) -> dict:
    """{r: ``_pa36_one``} for every rebuild row the score rows need (PA26's rows)."""
    key = "r2pa36_rb"
    if key not in c._cache:
        out = {}
        for r in _pa26_rows(p, c):
            one = _pa36_one(p, c, r, _pa36_cik(p, r))
            if one is not None:
                out[r] = one
        c._cache[key] = out
    return c._cache[key]


def _pa36_build(p, c: Ctx, sel: str = "f50", n: int = 5, slow: bool = False,
                exj: bool = False, snap: bool = False) -> np.ndarray:  # fmt: skip
    """(T, N) at the score row t (before the guards; high = the stock is rich against its
    partners): the mean over the stock's live pairs of z_ij = gap / (sigma sqrt n). ``snap``
    (post-hoc lever): the gap is the n - 1 full sessions to t - 1 plus the partial day t to
    15:30 (same beta and sigma); the stop still runs on the full-session z, and a 15:30 reading
    above 4 in size is left out."""
    import scipy.sparse as sp

    rb = _pa36_rebuilds(p, c)
    T, N, L = p.T, p.N, _PA36_SD
    e = _pa25_emkt(p, c)
    e15 = _pa25_emkt(p, c, True) if snap else None
    jmp = _jump_recent(p, c) if exj else None
    out = np.full((T, N), np.nan, dtype=c.float_dtype)
    for r, d in rb.items():
        t0, t1 = r + 1, min(r + 1 + _PA5_EVERY, T)
        st, pt, be = d[sel][:3]
        if slow:
            with np.errstate(invalid="ignore"):
                k = d["tr"][st] < d["tr"][pt]
            st, pt, be = st[k], pt[k], be[k]
        if t0 >= t1 or len(st) == 0:
            continue
        a = r - L + 1  # first data row read (sigma of the first score row)
        Ee = np.asarray(e[a : t1 - 1], dtype=np.float64)
        S = Ee[:, st] - be * Ee[:, pt]
        fin = np.isfinite(S)
        S0 = np.where(fin, S, 0.0)
        z0 = np.zeros((1, S.shape[1]))
        cs = np.vstack([z0, np.cumsum(S0, 0)])
        c2 = np.vstack([z0, np.cumsum(S0 * S0, 0)])
        cn = np.vstack([z0, np.cumsum(fin, 0)])
        rows = np.arange(t0, t1)
        x = rows - a  # exclusive end of each score row's data (row t - 1 included)
        m = cn[x] - cn[x - L]
        s1, s2 = cs[x] - cs[x - L], c2[x] - c2[x - L]
        with np.errstate(invalid="ignore", divide="ignore"):
            sd = np.sqrt(np.clip((s2 - s1 * s1 / m) / (m - 1), 0.0, None))
            sd = np.where((m >= 40) & (sd > 0), sd, np.nan)
            g = np.where(cn[x] - cn[x - n] == n, cs[x] - cs[x - n], np.nan)
            z = g / (sd * np.sqrt(n))
            stop = np.maximum.accumulate(np.abs(z) > 4, axis=0)
            if snap:
                E15 = np.asarray(e15[rows], dtype=np.float64)
                s15 = E15[:, st] - be * E15[:, pt]
                g15 = np.where(cn[x] - cn[x - n + 1] == n - 1, cs[x] - cs[x - n + 1], np.nan)
                z = (g15 + s15) / (sd * np.sqrt(n))
                z = np.where(np.abs(z) <= 4, z, np.nan)
        live = np.isfinite(z) & ~stop
        if exj:
            jr = jmp[rows]
            live &= ~(jr[:, st] | jr[:, pt])
        E = len(st)
        A = sp.csr_matrix((np.ones(E), (np.arange(E), st)), shape=(E, N))
        num = (A.T @ np.where(live, z, 0.0).T).T
        den = (A.T @ live.T.astype(np.float64)).T
        with np.errstate(invalid="ignore", divide="ignore"):
            out[rows] = np.where(den > 0, num / den, np.nan)
    return out


def _pa36(p, c: Ctx, sel: str = "f50", n: int = 5, slow: bool = False, exj: bool = False,
          snap: bool = False) -> np.ndarray:  # fmt: skip
    """The score after the guards: minus the stock's mean pair z."""
    key = f"r2pa36_{sel}_{n}_{int(slow)}_{int(exj)}_{int(snap)}"
    if key not in c.cached_keys():
        c._cache[key] = _pa36_build(p, c, sel, n, slow, exj, snap)
    return _pa5_fin(p, c, -c._cache[key])


# ---- batch 1 (planned before any result): the catalogue's form (floor 0.5, 5-session sums and
# blocks), its grid (floor 0.4 / 0.6, sums over 3 / 10, 10-session blocks, the slow leg only),
# [exJ], and three controls on the same formation: ordinary peers with the same rho_d (the
# catalogue's doubt test), the top 5 by rho_d and the top 5 by rho_w


@alpha(_U, FAMILY, "PA36", "Minus the mean over the stock's 5 slow twins (other cik, weekly "
       "residual correlation >= 0.5, largest weekly minus daily correlation over 504 sessions, "
       "re-formed every 21) of the 5-session gap e_i - beta e_j over its 63-session sd x sqrt 5, "
       "beta from 5-session sums; bars to t-1", horizon="1w")  # fmt: skip
def pa36_main(p, c):
    return _pa36(p, c, "f50")


@alpha(f"{_U}__fl40", FAMILY, "PA36", "PA36 with the weekly correlation floor at 0.4",
       horizon="1w")  # fmt: skip
def pa36_fl40(p, c):
    return _pa36(p, c, "f40")


@alpha(f"{_U}__fl60", FAMILY, "PA36", "PA36 with the weekly correlation floor at 0.6",
       horizon="1w")  # fmt: skip
def pa36_fl60(p, c):
    return _pa36(p, c, "f60")


@alpha(f"{_U}__n3", FAMILY, "PA36", "PA36 with the gap summed over 3 sessions", horizon="1w")
def pa36_n3(p, c):
    return _pa36(p, c, "f50", n=3)


@alpha(f"{_U}__n10", FAMILY, "PA36", "PA36 with the gap summed over 10 sessions", horizon="1-2w")
def pa36_n10(p, c):
    return _pa36(p, c, "f50", n=10)


@alpha(f"{_U}__b10", FAMILY, "PA36", "PA36 with the weekly correlation (and beta) from "
       "non-overlapping 10-session sums", horizon="1w")  # fmt: skip
def pa36_b10(p, c):
    return _pa36(p, c, "b10")


@alpha(f"{_U}__slow", FAMILY, "PA36", "PA36 scoring only the leg with fewer trades (median daily "
       "trades over the 63 sessions to the rebuild)", horizon="1w")  # fmt: skip
def pa36_slow(p, c):
    return _pa36(p, c, "f50", slow=True)


@alpha(f"{_U}__exj", FAMILY, "PA36", "PA36 leaving out pairs with a JUMP day on either leg in "
       "the last 5 sessions", horizon="1w")  # fmt: skip
def pa36_exj(p, c):
    return _pa36(p, c, "f50", exj=True)


@alpha(f"{_U}__ctrl_match", FAMILY, "PA36", "Control (doubt test): the same gap score against "
       "ordinary correlation peers with the same daily correlation as each slow twin, chosen "
       "without the weekly-daily gap", horizon="1w")  # fmt: skip
def pa36_ctrl_match(p, c):
    return _pa36(p, c, "match")


@alpha(f"{_U}__ctrl_topd", FAMILY, "PA36", "Control: the same gap score against the 5 peers with "
       "the highest daily residual correlation", horizon="1w")  # fmt: skip
def pa36_ctrl_topd(p, c):
    return _pa36(p, c, "topd")


@alpha(f"{_U}__ctrl_topw", FAMILY, "PA36", "Control: the same gap score against the 5 peers with "
       "the highest weekly residual correlation, no daily term", horizon="1w")  # fmt: skip
def pa36_ctrl_topw(p, c):
    return _pa36(p, c, "topw")


# ---- batch 2 (added after seeing batch 1; diagnosis on ex rows, scratch diag.py): the
# weekly-daily gap is sampling noise. Across disjoint 504-session windows its correlation over
# candidate pairs is 0.007; T_5 pairs selected at 0.122 show 0.007 two years later (all
# candidates 0.006); the partner sets overlap less than random candidates do (0.24 against
# 0.28; consecutive rebuilds 0.47 against 0.43). Most stocks have fewer than 5 candidates, so
# T_5 is close to "every peer with rho_w >= 0.5", and the floor carries the result (0.4 / 0.5 /
# 0.6: 0.98 / 1.07 / 1.16 at h0). Tests: the reverse selection on the same candidates (the
# direct test of the selection), the floor at 0.7 (the edge of the plateau), and PA32's 15:30
# lever on the main and on the matched control (post-hoc, like for like)


@alpha(f"{_U}__ctrl_anti", FAMILY, "PA36", "Control: the same candidates (weekly correlation "
       ">= 0.5) but the 5 with the smallest weekly minus daily correlation (fast twins)",
       horizon="1w")  # fmt: skip
def pa36_ctrl_anti(p, c):
    return _pa36(p, c, "anti")


@alpha(f"{_U}__fl70", FAMILY, "PA36", "PA36 with the weekly correlation floor at 0.7",
       horizon="1w")  # fmt: skip
def pa36_fl70(p, c):
    return _pa36(p, c, "f70")


@alpha(f"{_U}__1530", FAMILY, "PA36", "PA36 with the gap ending at 15:30 of t: the last 4 full "
       "sessions plus the partial day (same beta and sd)", horizon="1w")  # fmt: skip
def pa36_1530(p, c):
    return _pa36(p, c, "f50", snap=True)


@alpha(f"{_U}__ctrl_match_1530", FAMILY, "PA36", "Control: __ctrl_match with the gap ending at "
       "15:30 of t (like for like with __1530)", horizon="1w")  # fmt: skip
def pa36_ctrl_match_1530(p, c):
    return _pa36(p, c, "match", snap=True)


# --------------------------------------------------------------------------- PA37
#
# PA37 ``small_vs_large_twin``: small caps have fewer arbitrageurs and noisier prices, liquid
# large caps are priced efficiently, so a small stock's deviation from a replica built from
# large caps is mostly the small stock's error and should close from its side.
# Report: docs/alpha_research/reports/px_stat_arb/PA37.md.
#
# Formation at PA5's rows r (every 21 sessions, ``_pa26_rows``) on the 252 sessions ending r,
# serving score rows r + 1 .. r + 21 with frozen coefficients. Names: primary at r with at
# least 200 returns of xw in the window. Tiers at r: L = the top half of those names by
# 63-session mean dollar volume through r (about universe ranks 1-1,000), S the rest. For each
# tier-S stock i:
#   candidates: the 30 tier-L names (other cik) with the highest correlation of xw over the
#     window (each name standardised, a missing day counted as 0);
#   fit: the non-negative elastic net of xw_i on the standardised candidates (ridge part
#     lambda2 = 0.05 in correlation units) at the knot of its path where a ninth name would
#     enter (the smallest penalty with at most 8 names; positive LARS on the augmented Gram, as
#     PA26), with the Zou-Hastie (1 + lambda2) rescaling. ``nnls``: NNLS refit on the same
#     names (PA26 found the shrunk hedge leaves part of the common move in the spread).
#     Coefficients in return units: beta_j = b_j sd_i / sd_j;
#   residual eps = x_i - sum_j beta_j x_j on unclipped x. The fitted intercept (the window's
#     drift) is left out, as Avellaneda & Lee drop the drift. Where a candidate's bar is
#     missing, the replica is scaled up by the share of sum |beta| present (NaN below one half).
# Score row t: z = the sum of eps over t - n .. t - 1 (all n present) / (sigma sqrt n), sigma
# the 63-session sd of eps through t - 1 (at least 40), all with the frozen coefficients. A
# stock whose |z| exceeds 4 on a row of the period is dropped until the next formation (the
# shared basket stop). Score -z, then PA1's guards (STALE, YOUNG, PIN), demeaning and +-3
# robust-sd winsorising (``_pa5_fin``). Tier-L names: NaN.
# Replicas of the controls: ``small`` (30 tier-S candidates: the doubt test), ``all`` (30
# candidates from both tiers), ``large`` (tier-L stocks against tier-L candidates: the
# catalogue's comparison, scored on tier L), ``sic`` (tier-L candidates in the stock's sic2),
# ``etf`` (PA1's replica: OLS of xw_i on SPY and the stock's best-fit ETF over the same window).
# Every input is from rows <= r for the fit and <= t - 1 for the score (``snap``: plus the
# 15:30 snapshot of t).

_V = "r2_pa37_small_vs_large_twin"
_PA37_W = 252
_PA37_NC = 30
_PA37_K = 8
_PA37_L2 = 0.05
_PA37_SD = 63
_PA37_OU = 60
_PA37_HL = 15.0
# replica -> (scored tier, candidate tier (A: both), same sic2 only)
_PA37_REP = {
    "L": ("S", "L", False),
    "sic": ("S", "L", True),
    "small": ("S", "S", False),
    "all": ("S", "A", False),
    "large": ("L", "L", False),
    "etf": ("S", "-", False),
}


def _pa37_fit(Gs: np.ndarray, bs: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Active positions, elastic-net coefficients and their NNLS refit (standardised units)
    for the Gram ``Gs`` (unit diagonal) and correlations ``bs`` with the target."""
    l2 = _PA37_L2
    Ga = (Gs + l2 * np.eye(len(bs))) / (1.0 + l2)
    A, g = _pa26_plars(Ga, bs / np.sqrt(1.0 + l2), _PA37_K)[_PA37_K]
    return A, np.sqrt(1.0 + l2) * g, _pa26_nnls(Gs, bs, A)


def _pa37_one(p, c: Ctx, r: int, cik: np.ndarray, rep: str) -> dict | None:
    """One formation: {qc: scored panel columns, idx (n, 8) replica columns (panel column, or
    N + ETF column for ``etf``; -1 unused), en / nnls (n, 8) coefficients in return units,
    big: tier-L panel columns}."""
    W = _PA37_W
    if r - W + 1 < 0 or r + 1 >= p.T:
        return None
    X = np.asarray(_xw(p, c)[r - W + 1 : r + 1], dtype=np.float64)
    qc = np.flatnonzero(p.primary[r] & (np.isfinite(X).sum(0) >= 200))
    n = len(qc)
    if n < 40:
        return None
    Xm = X[:, qc]
    del X
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        mu = np.nanmean(Xm, 0)
        sd = np.sqrt(np.nanmean((Xm - mu) ** 2, 0))
        dvm = np.nanmean(np.asarray(p.dv[r - 62 : r + 1][:, qc], dtype=np.float64), 0)
    sd = np.where(sd > 0, sd, 1.0)
    big = np.zeros(n, dtype=bool)
    big[np.argsort(-np.where(np.isfinite(dvm), dvm, -np.inf), kind="stable")[: n // 2]] = True
    tier, pool, sic = _PA37_REP[rep]
    ti = np.flatnonzero(big if tier == "L" else ~big)
    K = _PA37_K
    idx = np.full((len(ti), K), -1, dtype=np.int64)
    ben, bnn = np.zeros((len(ti), K)), np.zeros((len(ti), K))
    r2 = np.full(len(ti), np.nan)
    if rep == "etf":
        E = _etf(p, c, "x")[r - W + 1 : r + 1]
        q = _qualified(p, c)[r]
        ka = _assign(p, c, _CAND_ALL)[0][r + 1, qc[ti]].astype(np.int64)
        Y = Xm[:, ti]
        My = np.isfinite(Y).astype(np.float64)
        f1 = E[:, _SPY]
        F2 = E[:, list(_CAND_ALL)]
        Wm = (np.isfinite(F2) & np.isfinite(f1)[:, None]).astype(np.float64)
        Wm[:, ~q[list(_CAND_ALL)]] = 0.0
        _, b1, b2, r2a, nn = _moments(np.where(My > 0, Y, 0.0), My, np.nan_to_num(f1),
                                      np.nan_to_num(F2), Wm)  # fmt: skip
        pos = {k: j for j, k in enumerate(_CAND_ALL)}
        jj = np.array([pos.get(int(k), -1) for k in ka], dtype=np.int64)
        rr = np.arange(len(ti))
        jc = np.clip(jj, 0, None)
        ok = (jj >= 0) & (nn[jc, rr] >= 0.8 * W) & np.isfinite(b1[jc, rr]) & np.isfinite(b2[jc, rr])
        idx[ok, 0], idx[ok, 1] = p.N + _SPY, p.N + ka[ok]
        ben[ok, 0], ben[ok, 1] = b1[jc, rr][ok], b2[jc, rr][ok]
        r2[ok] = r2a[jc, rr][ok]
        return {"qc": qc[ti], "idx": idx, "en": ben, "nnls": ben.copy(), "big": qc[big], "r2": r2}
    Z = np.where(np.isfinite(Xm), (Xm - mu) / sd, 0.0)
    del Xm
    cov = Z.T @ Z
    dd = np.sqrt(np.diag(cov))
    dd = np.where(dd > 0, dd, 1.0)
    R = cov / np.outer(dd, dd)
    del cov, Z
    ck = cik[qc]
    Rt = R[ti]
    Rt[ck[ti][:, None] == ck[None, :]] = -np.inf  # itself and other lines of one company
    if pool != "A":
        Rt[:, ~big if pool == "L" else big] = -np.inf
    if sic:
        s2 = np.asarray(p.sic2[r, qc], dtype=np.int64)
        Rt[(s2[ti][:, None] != s2[None, :]) | (s2[ti][:, None] < 0)] = -np.inf
    nc = min(_PA37_NC, n - 1)
    top = np.argpartition(-Rt, nc - 1, axis=1)[:, :nc]
    rt = np.take_along_axis(Rt, top, 1)
    del Rt
    for k, i in enumerate(ti):
        cd = top[k][np.isfinite(rt[k])]
        if len(cd) == 0:
            continue
        A, be, bn = _pa37_fit(R[np.ix_(cd, cd)], R[cd, i])
        if len(A) == 0:
            continue
        j = cd[A]
        s = sd[i] / sd[j]
        idx[k, : len(A)], ben[k, : len(A)], bnn[k, : len(A)] = qc[j], be * s, bn * s
        r2[k] = 2.0 * be @ R[j, i] - be @ R[np.ix_(j, j)] @ be  # in-window, standardised
    return {"qc": qc[ti], "idx": idx, "en": ben, "nnls": bnn, "big": qc[big], "r2": r2}


def _pa37_rebuilds(p, c: Ctx, rep: str = "L") -> dict:
    """{r: ``_pa37_one``} for PA26's rows and the one before them (for ``lag``)."""
    key = f"r2pa37_rb_{rep}"
    if key not in c._cache:
        rows = _pa26_rows(p, c)
        out = {}
        for r in [rows[0] - _PA5_EVERY, *rows] if rows else []:
            one = _pa37_one(p, c, r, _pa36_cik(p, r), rep)
            if one is not None:
                out[r] = one
        c._cache[key] = out
    return c._cache[key]


def _pa37_resid(Xr: np.ndarray, st: np.ndarray, idx: np.ndarray, bt: np.ndarray) -> np.ndarray:
    """(rows, n) residual x_i - replica for the rows of ``Xr`` (rows, columns); the replica is
    scaled up by the share of sum |beta| present, NaN below one half or without a replica."""
    has = idx >= 0
    V = Xr[:, np.where(has, idx, 0)]  # (rows, n, K)
    fin = np.isfinite(V) & has
    ab = np.abs(bt) * has
    wall = ab.sum(1)
    with np.errstate(invalid="ignore", divide="ignore"):
        wp = np.where(fin, ab, 0.0).sum(-1)
        rep = (np.where(fin, V, 0.0) * bt).sum(-1) * (wall / wp)
        rep = np.where((wp >= 0.5 * wall) & (wall > 0), rep, np.nan)
    return Xr[:, st] - rep


def _pa37_build(p, c: Ctx, rep: str = "L", fit: str = "en", n: int = 5, lag: int = 0,
                snap: bool = False, ou: bool = False) -> np.ndarray:  # fmt: skip
    """(T, N) z at the score row t (high = the stock is rich against its replica). ``lag``:
    formation r serves rows r + 1 + 21 lag .. r + 21 (lag + 1) (every residual out of sample).
    ``snap`` (post-hoc lever): the sum is the n - 1 full sessions to t - 1 plus the partial day
    t (same coefficients and sigma); the stop still runs on the full-session z, and a 15:30
    reading above 4 in size is left out. ``ou``: kept only where the OU fit of the 60-session
    cumulative residual through t - 1 is valid (0 < b < 1) with a half-life of at most 15."""
    rb = _pa37_rebuilds(p, c, rep)
    T, L = p.T, _PA37_SD
    x = _x(p, c)
    etf = rep == "etf"
    E = _etf(p, c, "x") if etf else None
    x15 = _pa25_x15(p, c) if snap else None
    E15 = _etf(p, c, "x1530") if etf and snap else None
    out = np.full((T, p.N), np.nan, dtype=c.float_dtype)
    for r in sorted(rb):
        d = rb.get(r - lag * _PA5_EVERY)
        t0, t1 = r + 1, min(r + 1 + _PA5_EVERY, T)
        a0 = t0 - L
        if d is None or t0 >= t1 or a0 < 0 or len(d["qc"]) == 0:
            continue
        st, idx, bt = d["qc"], d["idx"], d[fit]
        Xr = np.asarray(x[a0 : t1 - 1], dtype=np.float64)
        if etf:
            Xr = np.hstack([Xr, np.asarray(E[a0 : t1 - 1], dtype=np.float64)])
        e = _pa37_resid(Xr, st, idx, bt)
        del Xr
        fin = np.isfinite(e)
        S0 = np.where(fin, e, 0.0)
        z0 = np.zeros((1, S0.shape[1]))
        cs = np.vstack([z0, np.cumsum(S0, 0)])
        c2 = np.vstack([z0, np.cumsum(S0 * S0, 0)])
        cn = np.vstack([z0, np.cumsum(fin, 0)])
        rows = np.arange(t0, t1)
        xx = rows - a0  # exclusive end of each score row's data (row t - 1 included)
        m = cn[xx] - cn[xx - L]
        s1, s2 = cs[xx] - cs[xx - L], c2[xx] - c2[xx - L]
        with np.errstate(invalid="ignore", divide="ignore"):
            sd = np.sqrt(np.clip((s2 - s1 * s1 / m) / (m - 1), 0.0, None))
            sd = np.where((m >= 40) & (sd > 0), sd, np.nan)
            g = np.where(cn[xx] - cn[xx - n] == n, cs[xx] - cs[xx - n], np.nan)
            z = g / (sd * np.sqrt(n))
            stop = np.maximum.accumulate(np.abs(z) > 4, axis=0)
            if snap:
                X15 = np.asarray(x15[rows], dtype=np.float64)
                if etf:
                    X15 = np.hstack([X15, np.asarray(E15[rows], dtype=np.float64)])
                e15 = _pa37_resid(X15, st, idx, bt)
                g15 = np.where(cn[xx] - cn[xx - n + 1] == n - 1, cs[xx] - cs[xx - n + 1], np.nan)
                z = (g15 + e15) / (sd * np.sqrt(n))
                z = np.where(np.abs(z) <= 4, z, np.nan)
        z = np.where(stop, np.nan, z)
        if ou:
            H = _PA37_OU
            for k, t in enumerate(rows):
                Xc = np.cumsum(S0[t - a0 - H : t - a0], 0)
                xp_, xn_ = Xc[:-1], Xc[1:]
                with np.errstate(invalid="ignore", divide="ignore"):
                    mp_, mn_ = xp_.mean(0), xn_.mean(0)
                    b = ((xp_ - mp_) * (xn_ - mn_)).mean(0) / ((xp_ - mp_) ** 2).mean(0)
                    hl = np.log(2.0) / -np.log(np.where((b > 0) & (b < 1), b, np.nan))
                z[k] = np.where(hl <= _PA37_HL, z[k], np.nan)
        out[t0:t1, st] = z
    return out


def _pa37_raw(p, c: Ctx, rep: str = "L", fit: str = "en", n: int = 5, lag: int = 0,
              snap: bool = False, ou: bool = False) -> np.ndarray:  # fmt: skip
    key = f"r2pa37_{rep}_{fit}_{n}_{lag}_{int(snap)}_{int(ou)}"
    if key not in c.cached_keys():
        c._cache[key] = _pa37_build(p, c, rep, fit, n, lag, snap, ou)
    return c._cache[key]


def _pa37_hi(p, c: Ctx, rep: str = "L") -> np.ndarray:
    """(T, N) bool at the score row t: the stock's in-window R^2 against its ``rep`` replica at
    the formation serving t is at or above the median over that formation's scored names."""
    key = f"r2pa37_hi_{rep}"
    if key not in c._cache:
        out = np.zeros((p.T, p.N), dtype=bool)
        for r, d in _pa37_rebuilds(p, c, rep).items():
            t0, t1 = r + 1, min(r + 1 + _PA5_EVERY, p.T)
            v = d["r2"]
            if t0 < t1 and np.isfinite(v).any():
                with np.errstate(invalid="ignore"):
                    out[t0:t1, d["qc"]] = v >= np.nanmedian(v)
        c._cache[key] = out
    return c._cache[key]


def _pa37(p, c: Ctx, rep: str = "L", fit: str = "en", n: int = 5, lag: int = 0,
          snap: bool = False, ou: bool = False, exj: bool = False,
          hi: str | None = None) -> np.ndarray:  # fmt: skip
    """The score after the guards: minus the stock's z against its replica (``hi``: only the
    stocks in the top half of the in-window R^2 against the ``hi`` replica)."""
    z = _pa37_raw(p, c, rep, fit, n, lag, snap, ou)
    if exj:
        z = np.where(_jump_recent(p, c), np.nan, z)
    if hi is not None:
        z = np.where(_pa37_hi(p, c, hi), z, np.nan)
    return _pa5_fin(p, c, -z)


# ---- batch 1 (planned before any result): the catalogue's form, its grid (3 / 10 sessions,
# OU-gated, same-sic2 candidates), [exJ], and two forms borrowed from PA26's lessons before
# any PA37 result (NNLS refit of the selected names; the previous formation's coefficients)


@alpha(_V, FAMILY, "PA37", "Tier S only: minus the 5-session sum of the residual against a "
       "frozen replica of at most 8 of the 30 most correlated tier-L names (non-negative "
       "elastic net on 252 sessions, refitted every 21) over its 63-session sd x sqrt 5; "
       "bars to t-1", horizon="1w")  # fmt: skip
def pa37_main(p, c):
    return _pa37(p, c)


@alpha(f"{_V}__n3", FAMILY, "PA37", "PA37 with the residual summed over 3 sessions",
       horizon="1w")  # fmt: skip
def pa37_n3(p, c):
    return _pa37(p, c, n=3)


@alpha(f"{_V}__n10", FAMILY, "PA37", "PA37 with the residual summed over 10 sessions",
       horizon="1-2w")  # fmt: skip
def pa37_n10(p, c):
    return _pa37(p, c, n=10)


@alpha(f"{_V}__ou", FAMILY, "PA37", "PA37 kept only where the OU fit of the 60-session "
       "cumulative residual is valid with a half-life of at most 15 sessions",
       horizon="1w")  # fmt: skip
def pa37_ou(p, c):
    return _pa37(p, c, ou=True)


@alpha(f"{_V}__sic", FAMILY, "PA37", "PA37 with the tier-L candidates taken from the stock's "
       "own sic2 only", horizon="1w")  # fmt: skip
def pa37_sic(p, c):
    return _pa37(p, c, rep="sic")


@alpha(f"{_V}__exj", FAMILY, "PA37", "PA37 [exJ]: NaN for 5 sessions after a JUMP day",
       horizon="1w")  # fmt: skip
def pa37_exj(p, c):
    return _pa37(p, c, exj=True)


@alpha(f"{_V}__nnls", FAMILY, "PA37", "PA37 with the elastic net's names refitted by "
       "non-negative least squares (an unshrunk hedge)", horizon="1w")  # fmt: skip
def pa37_nnls(p, c):
    return _pa37(p, c, fit="nnls")


@alpha(f"{_V}__lag", FAMILY, "PA37", "PA37 with the previous formation's replica (every "
       "residual at least 21 sessions out of sample)", horizon="1w")  # fmt: skip
def pa37_lag(p, c):
    return _pa37(p, c, lag=1)


# ---- batch 1 controls (planned): the doubt test (small-cap peers as the replica), both tiers
# as candidates, the same construction within tier L (the catalogue's comparison), PA1's ETF
# replica, and the market as the replica (5-session e^mkt reversal on the same names)


@alpha(f"{_V}__ctrl_small", FAMILY, "PA37", "Control (doubt test): PA37 with the replica built "
       "from the 30 most correlated tier-S names instead of tier L", horizon="1w")  # fmt: skip
def pa37_ctrl_small(p, c):
    return _pa37(p, c, rep="small")


@alpha(f"{_V}__ctrl_all", FAMILY, "PA37", "Control: PA37 with the replica built from the 30 "
       "most correlated names of either tier", horizon="1w")  # fmt: skip
def pa37_ctrl_all(p, c):
    return _pa37(p, c, rep="all")


@alpha(f"{_V}__ctrl_large", FAMILY, "PA37", "Control (the catalogue's comparison): the same "
       "construction for tier-L stocks against tier-L candidates, scored on tier L",
       horizon="1w")  # fmt: skip
def pa37_ctrl_large(p, c):
    return _pa37(p, c, rep="large")


@alpha(f"{_V}__ctrl_etf", FAMILY, "PA37", "Control: PA37 with PA1's replica, OLS on SPY and "
       "the stock's best-fit sector or industry ETF over the same 252 sessions",
       horizon="1w")  # fmt: skip
def pa37_ctrl_etf(p, c):
    return _pa37(p, c, rep="etf")


@alpha(f"{_V}__ctrl_emkt", FAMILY, "PA37", "Control: minus the 5-session sum of e^mkt over its "
       "sd x sqrt 5 (the market as the replica), on the names PA37 scores", horizon="1w")  # fmt: skip
def pa37_ctrl_emkt(p, c):
    ok = np.isfinite(_pa37_raw(p, c))
    return _pa5_fin(p, c, np.where(ok, -_pa25_e5(p, c), np.nan))


# ---- batch 2 (after batch 1: every tier-S replica gives the same book, 0.80-0.83 at h0 with
# the market as replica at 0.73, while tier L against tier L scores 0.89 with a positive IC;
# the replica explains too little of a small stock's variance to change its residual): the
# doubt test on the half of the stocks the large-cap replica fits best, both tiers against a
# large-cap replica (twice the breadth), and the 15:30 lever of PA32 / PA36 (post-hoc)


@alpha(f"{_V}__r2hi", FAMILY, "PA37", "PA37 on the half of the tier-S stocks with the highest "
       "in-window R^2 against their large-cap replica", horizon="1w")  # fmt: skip
def pa37_r2hi(p, c):
    return _pa37(p, c, hi="L")


@alpha(f"{_V}__ctrl_small_r2hi", FAMILY, "PA37", "Control (doubt test on well-hedged names): "
       "the tier-S replica on the same stocks as __r2hi", horizon="1w")  # fmt: skip
def pa37_ctrl_small_r2hi(p, c):
    return _pa37(p, c, rep="small", hi="L")


@alpha(f"{_V}__both", FAMILY, "PA37", "PA37 on both tiers: tier-S stocks as PA37, tier-L stocks "
       "against a replica of other tier-L names (__ctrl_large)", horizon="1w")  # fmt: skip
def pa37_both(p, c):
    a, b = _pa37_raw(p, c), _pa37_raw(p, c, "large")
    return _pa5_fin(p, c, -np.where(np.isfinite(a), a, b))


@alpha(f"{_V}__1530", FAMILY, "PA37", "PA37 with the sum ending at 15:30 of t: the last 4 full "
       "sessions plus the partial day (same replica and sd)", horizon="1w")  # fmt: skip
def pa37_1530(p, c):
    return _pa37(p, c, snap=True)


# ---- batch 3 (after __1530 scored 1.33): the like-for-like control at 15:30 (post-hoc)


@alpha(f"{_V}__ctrl_emkt_1530", FAMILY, "PA37", "Control: __ctrl_emkt with the sum ending at "
       "15:30 of t (the market as the replica, like for like with __1530)",
       horizon="1w")  # fmt: skip
def pa37_ctrl_emkt_1530(p, c):
    ok = np.isfinite(_pa37_raw(p, c))
    return _pa5_fin(p, c, np.where(ok, -_pa25_e5(p, c, True), np.nan))


# --------------------------------------------------------------------------- PA50
# PA50 share_class_z (catalogue section C): two classes of one company are claims on the same
# cash flows, so short-term moves in their price ratio are one-sided flow in one class and
# revert. Report: docs/alpha_research/reports/px_stat_arb/PA50.md.
#
# Class pairs (the common setup of PA50-PA54), at each score row t:
# - candidates: two securities with the same cik (the panel's latest cik) that are both
#   universe members on t, primary or not (membership is decided at the formation date);
# - guard: at least 120 joint daily returns in the 126 sessions through t-1 that correlate at
#   least 0.90 (screens out classes with different rights and tracking stocks of other
#   groups), no missing bar in t-5 .. t-1 (STALE), and tickers of t-1 with the same root
#   (``_pa50_root``: the latest cik joins two companies when one later took over the other's
#   ticker, e.g. ACE / old Chubb, Tyco / old JCI, which correlate above 0.90 while a stock
#   deal is pending);
# - A is the line with the higher 63-session mean dollar volume through t-1, B the other. With
#   three or more lines each line pairs with the most liquid line of its company that passes
#   the guard with it and trades more than it (Liberty's tracking stocks share one cik and
#   pair within their group);
# - r = logp_A - logp_B on the total-return index: dividends are reinvested, so a dividend
#   that differs between the classes moves neither r nor z;
# - z = (r_d - mean over L of r) / sd over L of r, d = t - 1 (bars through t-1); Score_A = -z,
#   Score_B = +z, z clipped at +-3; a line in two pairs sums its two scores. The score is
#   symmetric in A and B, so their order matters only for which line is the anchor.
# Everything else is NaN. The evaluator trades only the primary line of each company
# (Ctx.univ = Panel.primary), so a registered PA50 score is evaluated as its primary leg
# against the market; the two-leg pair book is measured in the report's scratch script.
# Headline neutralisation: market (about 12 names a day; an industry demean zeroes them, and
# the style regression needs 13 names), with market + style beside it.

_PA50 = "r2_pa50_share_class_z"
_PA50_RHO = 0.90


def _pa50_cands(p) -> np.ndarray:
    """(P, 2) columns (i < j) with the same cik that are both members on some session."""
    by: dict[str, list[int]] = {}
    for j, k in enumerate(p.cik):
        if k:
            by.setdefault(k, []).append(j)
    out = []
    for js in by.values():
        for a, i in enumerate(js):
            for j in js[a + 1 :]:
                if (p.member[:, i] & p.member[:, j]).any():
                    out.append((i, j))
    return np.array(out, dtype=np.int64).reshape(-1, 2)


def _pa50_same_root(a: str, b: str) -> bool:
    """Two tickers of share classes of one company: with '.', '-' and '/' removed, their
    common prefix is at least the shorter ticker's length less one (GOOG / GOOGL, BRK.A /
    BRK.B, DISCA / DISCK, Z / ZG), so not ACE / CB or TYC / JCI."""
    a, b = (s.upper().replace(".", "").replace("-", "").replace("/", "") for s in (a, b))
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    return k >= max(1, min(len(a), len(b)) - 1)


def _pa50_root(p, cand: np.ndarray) -> np.ndarray:
    """(T, P) bool at the score row t: the two lines' tickers on t - 1 (the ticker map's
    dated segments, the last known one carried over a gap) have the same root
    (``_pa50_same_root``). The panel's cik is each security's latest, so a security that
    later took over another company's ticker (the old Chubb Corp line, which became Chubb Ltd,
    the former ACE) shares a cik with that company for years before; the dated tickers are
    point in time and tell the two apart."""
    from veyra.clean import identity

    T = p.T
    out = np.zeros((T, len(cand)), dtype=bool)
    if len(cand) == 0:
        return out
    cols = np.unique(cand).tolist()
    tm = identity.load_ticker_map().select("security_id", "ticker", "start_date", "end_date")
    tm = tm.filter(tm["security_id"].is_in([p.ids[j] for j in cols])).sort("start_date")
    dates = np.asarray(p.dates).astype("datetime64[D]")
    tick: dict[int, np.ndarray] = {}
    for j in cols:
        arr = np.full(T, None, dtype=object)
        for tk, s, e in tm.filter(tm["security_id"] == p.ids[j]).drop("security_id").iter_rows():
            lo = int(np.searchsorted(dates, np.datetime64(s, "D")))
            hi = T if e is None else int(np.searchsorted(dates, np.datetime64(e, "D"), "right"))
            arr[lo:hi] = tk
        last = None
        for t in range(T):  # the last known ticker over a gap
            if arr[t] is None:
                arr[t] = last
            else:
                last = arr[t]
        tick[j] = arr
    memo: dict[tuple[str, str], bool] = {}
    for k, (i, j) in enumerate(cand.tolist()):
        ok = np.zeros(T, dtype=bool)
        for t, (a, b) in enumerate(zip(tick[i], tick[j], strict=True)):
            if a is not None and b is not None:
                if (a, b) not in memo:
                    memo[(a, b)] = _pa50_same_root(a, b)
                ok[t] = memo[(a, b)]
        out[1:, k] = ok[:-1]  # the tickers of t - 1
    return out


def _pa50_pairs(p, c: Ctx) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(cand (P, 2), used (T, P) bool, a_first (T, P) bool): the class pairs in use at each
    score row t, and whether the pair's first column is its A line (more liquid)."""

    def f():
        cand = _pa50_cands(p)
        T, P = p.T, len(cand)
        if P == 0:
            return {"cand": cand, "used": np.zeros((T, 0), bool), "a1": np.zeros((T, 0), bool)}
        cols = np.unique(cand)
        x = _x(p, c)
        dv = ops.delay(ops.ts_mean(np.asarray(p.dv[:, cols], dtype=np.float64), 63, 40), 1)
        fin = np.isfinite(np.asarray(p.ret[:, cols], dtype=np.float64)).astype(np.float64)
        fresh = ops.delay(ops._rolling_sum(fin, 5), 1) >= 5
        pos = {int(k): n for n, k in enumerate(cols)}
        a, b = [pos[int(i)] for i in cand[:, 0]], [pos[int(j)] for j in cand[:, 1]]
        xi = np.asarray(x[:, cand[:, 0]], dtype=np.float64)
        xj = np.asarray(x[:, cand[:, 1]], dtype=np.float64)
        rho = ops.delay(ops.ts_corr(xi, xj, 126, 120), 1)
        dva, dvb = dv[:, a], dv[:, b]
        with np.errstate(invalid="ignore"):
            live = (
                p.member[:, cand[:, 0]] & p.member[:, cand[:, 1]] & (rho >= _PA50_RHO)
                & fresh[:, a] & fresh[:, b] & np.isfinite(dva) & np.isfinite(dvb)
            )  # fmt: skip
            live &= c.get("r2pa50_root", lambda: _pa50_root(p, cand))
            # one company on t - 1 (``Panel.company``: Liberty's tracking stocks are not)
            co = companies(p)
            same = np.zeros((T, P), dtype=bool)
            same[1:] = co[:-1, cand[:, 0]] == co[:-1, cand[:, 1]]
            live &= same
            a1 = dva >= dvb  # the first column is A
        # each line keeps only its most liquid partner among the live pairs where it is B
        lo = np.where(a1, np.asarray(b)[None, :], np.asarray(a)[None, :])
        key = np.where(live, np.where(a1, dva, dvb), -np.inf)
        best = np.full((T, len(cols)), -np.inf)
        for k in range(P):
            np.maximum.at(best, (np.arange(T), lo[:, k]), key[:, k])
        used = live & (key >= np.take_along_axis(best, lo, axis=1))
        return {"cand": cand, "used": used, "a1": a1}

    if "r2pa50_pairs" not in c._cache:  # a dict, kept like PA37's formations
        c._cache["r2pa50_pairs"] = f()
    d = c._cache["r2pa50_pairs"]
    return d["cand"], d["used"], d["a1"]


def _pa50_level(p, c: Ctx, src: str, cols: np.ndarray) -> np.ndarray:
    """(T, len(cols)) float64 log price level: ``c`` the close (total-return index), ``vw`` the
    session VWAP on the same index (logp + ln(vwap / close), same-session prices), ``c1530``
    the last trade before 15:30 of the row (``logp_1530``), ``vw1530`` the 09:30-15:30 VWAP of
    the row on the same index."""
    with np.errstate(invalid="ignore", divide="ignore"):
        if src == "c":
            return np.asarray(p.logp[:, cols], dtype=np.float64)
        if src == "vw":
            return np.asarray(p.logp[:, cols], dtype=np.float64) + np.log(
                np.asarray(p.vwap[:, cols], dtype=np.float64)
                / np.asarray(p.close[:, cols], dtype=np.float64)
            )
        l15 = np.asarray(c.logp_1530[:, cols], dtype=np.float64)
        if src == "c1530":
            return l15
        return l15 + np.log(
            np.asarray(c.snap("vwap_1530")[:, cols], dtype=np.float64)
            / np.asarray(c.last_1530[:, cols], dtype=np.float64)
        )


def _pa50_z(p, c: Ctx, form: str = "z", L: int = 63, src: str = "c",
            now: str | None = None) -> np.ndarray:  # fmt: skip
    """(T, P) pair z at the score row t (NaN where the pair is not in use), of r = first
    column - second column, before clipping.

    ``form``: ``z`` (r_d - mean_L) / sd_L; ``ewm`` (r_d - EWMA mean, half-life 20) / the
    63-session sd of r - EWMA; ``dr5`` (r_d - r_{d-5}) / (sd_63(dr) sqrt 5). History through
    d = t - 1 on the ``src`` level. ``now``: the current value is r at 15:30 of t on that
    level (``c1530`` or ``vw1530``) instead of r_d; the mean and sd stay on rows <= t - 1."""

    def f():
        cand, used, _ = _pa50_pairs(p, c)
        if len(cand) == 0:
            return np.zeros((p.T, 0))
        lv = _pa50_level(p, c, src, cand[:, 0]) - _pa50_level(p, c, src, cand[:, 1])
        mp = max(int(0.8 * L), 2)
        if form == "z":
            m, s = ops.ts_mean(lv, L, mp), ops.ts_std(lv, L, mp)
        elif form == "ewm":
            m = ops.ewm(lv, 20.0, max_gap=5)
            s = ops.ts_std(lv - m, 63, 50)
        elif form == "dr5":
            m = ops.delay(lv, 5)
            s = ops.ts_std(lv - ops.delay(lv, 1), 63, 50) * np.sqrt(5.0)
        else:
            raise ValueError(form)
        if now is None:
            cur = ops.delay(lv, 1)
        else:
            cur = _pa50_level(p, c, now, cand[:, 0]) - _pa50_level(p, c, now, cand[:, 1])
        with np.errstate(invalid="ignore", divide="ignore"):
            z = (cur - ops.delay(m, 1)) / ops.delay(s, 1)
        z[~used | ~np.isfinite(z)] = np.nan
        return z

    return c.get(f"r2pa50_z_{form}_{L}_{src}_{now}", f, double=True)


def _pa50_exdiv(p, c: Ctx) -> np.ndarray:
    """(T, P) bool at the score row t: an ex-dividend session in t-5 .. t-1 on which the two
    lines' dividend yields differ (one pays and the other not, or the yields differ by more
    than 10%)."""
    cand, _, _ = _pa50_pairs(p, c)

    def y(cols):
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.asarray(p.div[:, cols], dtype=np.float64) / ops.delay(
                np.asarray(p.close[:, cols], dtype=np.float64), 1
            )
        return np.nan_to_num(v, nan=0.0, posinf=0.0)

    ya, yb = y(cand[:, 0]), y(cand[:, 1])
    hi = np.maximum(ya, yb)
    diff = (hi > 0) & (np.abs(ya - yb) > 0.1 * hi)
    return ops.delay(ops._rolling_sum(diff.astype(np.float64), 5), 1) > 0


def _pa50_score(p, c: Ctx, z: np.ndarray) -> np.ndarray:
    """(T, N) score from the (T, P) pair z: clipped at +-3, -z on the first column and +z on
    the second (a line in two pairs sums them); NaN for every other name."""
    cand, _, _ = _pa50_pairs(p, c)
    out = np.zeros(p.ret.shape, dtype=np.float32)
    has = np.zeros(p.ret.shape, dtype=bool)
    zc = np.clip(z, -3.0, 3.0)
    for k, (i, j) in enumerate(cand):
        ok = np.isfinite(zc[:, k])
        out[ok, i] -= zc[ok, k]
        out[ok, j] += zc[ok, k]
        has[ok, i] = True
        has[ok, j] = True
    out[~has] = np.nan
    return out


def _pa50(p, c: Ctx, **kw) -> np.ndarray:
    return _pa50_score(p, c, _pa50_z(p, c, **kw))


@alpha(_PA50, FAMILY, "PA50", "Share-class pairs (same cik, both members, 126-session return "
       "correlation >= 0.90): minus the 63-session z of the log price ratio of the two lines "
       "on the more liquid line A, plus it on B; bars to t-1", neutral="market",
       transform="z", horizon="1w")  # fmt: skip
def pa50_main(p, c):
    return _pa50(p, c)


@alpha(f"{_PA50}__m21", FAMILY, "PA50", "PA50 with the mean and sd of the ratio over 21 "
       "sessions", neutral="market", transform="z", horizon="1w")  # fmt: skip
def pa50_m21(p, c):
    return _pa50(p, c, L=21)


@alpha(f"{_PA50}__m126", FAMILY, "PA50", "PA50 with the mean and sd of the ratio over 126 "
       "sessions", neutral="market", transform="z", horizon="1w")  # fmt: skip
def pa50_m126(p, c):
    return _pa50(p, c, L=126)


@alpha(f"{_PA50}__ewm20", FAMILY, "PA50", "PA50 against an exponentially weighted mean of the "
       "ratio (half-life 20 sessions), over the 63-session sd of the deviation",
       neutral="market", transform="z", horizon="1w")  # fmt: skip
def pa50_ewm20(p, c):
    return _pa50(p, c, form="ewm")


@alpha(f"{_PA50}__dr5", FAMILY, "PA50", "Minus the 5-session change of the ratio over its "
       "63-session daily sd x sqrt 5 on A (plus on B): the recent move, not the level",
       neutral="market", transform="z", horizon="1w")  # fmt: skip
def pa50_dr5(p, c):
    return _pa50(p, c, form="dr5")


@alpha(f"{_PA50}__stop", FAMILY, "PA50", "PA50 with the pair dropped for 21 sessions after "
       "its |z| exceeds 4 (the shared pair stop)", neutral="market", transform="z",
       horizon="1w")  # fmt: skip
def pa50_stop(p, c):
    z = _pa50_z(p, c)
    with np.errstate(invalid="ignore"):
        big = (np.abs(z) > 4).astype(np.float64)
    return _pa50_score(p, c, np.where(ops._rolling_sum(big, 21) > 0, np.nan, z))


@alpha(f"{_PA50}__vw", FAMILY, "PA50", "PA50 on the ratio of the two lines' session VWAPs "
       "([VW]: removes the bid-ask bounce of the close)", neutral="market", transform="z",
       horizon="1w")  # fmt: skip
def pa50_vw(p, c):
    return _pa50(p, c, src="vw")


@alpha(f"{_PA50}__1530", FAMILY, "PA50", "PA50 with the current ratio at the 15:30 snapshot "
       "of t (both lines), against the 63-session mean and sd of the close ratio to t-1",
       neutral="market", transform="z", horizon="1w")  # fmt: skip
def pa50_1530(p, c):
    return _pa50(p, c, now="c1530")


@alpha(f"{_PA50}__vw1530", FAMILY, "PA50", "PA50 on VWAP: the ratio of the two lines' "
       "09:30-15:30 VWAPs of t against the 63-session mean and sd of the session-VWAP ratio",
       neutral="market", transform="z", horizon="1w")  # fmt: skip
def pa50_vw1530(p, c):
    return _pa50(p, c, src="vw", now="vw1530")


@alpha(f"{_PA50}__exdiv", FAMILY, "PA50", "PA50 with no position in the 5 sessions after an "
       "ex-dividend date on which the two classes' dividend yields differ", neutral="market",
       transform="z", horizon="1w")  # fmt: skip
def pa50_exdiv(p, c):
    return _pa50_score(p, c, np.where(_pa50_exdiv(p, c), np.nan, _pa50_z(p, c)))


@alpha(f"{_PA50}__rank", FAMILY, "PA50", "Control: PA50 with the evaluator's rank transform "
       "instead of z", neutral="market", horizon="1w")  # fmt: skip
def pa50_rank(p, c):
    return _pa50(p, c)


@alpha(f"{_PA50}__indneut", FAMILY, "PA50", "Control: PA50 under the default industry + style "
       "neutralisation (industry only beside it)", transform="z", horizon="1w")  # fmt: skip
def pa50_indneut(p, c):
    return _pa50(p, c)


# ---- after batch 1 (post-hoc): the 15:30 form's plateau over the mean window (the two-leg
# pair book scored 3.2 at 15:30 against 2.0 on bars to t-1)


@alpha(f"{_PA50}__1530_m21", FAMILY, "PA50", "__1530 with the mean and sd of the close ratio "
       "over 21 sessions", neutral="market", transform="z", horizon="1w")  # fmt: skip
def pa50_1530_m21(p, c):
    return _pa50(p, c, L=21, now="c1530")


@alpha(f"{_PA50}__1530_m126", FAMILY, "PA50", "__1530 with the mean and sd of the close ratio "
       "over 126 sessions", neutral="market", transform="z", horizon="1w")  # fmt: skip
def pa50_1530_m126(p, c):
    return _pa50(p, c, L=126, now="c1530")


# --------------------------------------------------------------------------- PA57
#
# PA57 ``ll_big_small_ind``: industry news is priced first in the large, closely followed names
# of an industry and reaches its smaller names days later (Hou 2007; Lo & MacKinlay 1990).
# Report: docs/alpha_research/reports/px_stat_arb/PA57.md.
#
# Inputs (catalogue shared definitions): x = ln(1 + ret) (NaN on ret_suspect); x_on =
# ln(1 + r_on), previous close to the open (clipped each row to the median +- 5 x 1.4826 x MAD
# of the row: ret_suspect is a full-day flag, so it is not used on the open of t); x15 =
# ln(1 + r_1530), close of t - 1 to 15:30 of t. mkt, mkt_on, mkt15: their equal-weighted
# means over U (primary). beta = PA25's (0.7 b + 0.3, b through s - 1). e = x - beta mkt, and
# the same for e_on and e15 with the same beta.
# Industries at row s: the stock's sic2 (``Ctx.sic``) among the U names of s; eligible with at
# least 8 names. Leaders at row s: the top 30% (rounded up) of an eligible industry's names by
# 63-session mean dollar volume through s - 1 (``__mcap``: market capitalisation at s - 1).
# Lead series: A_s = the leaders' mean of e_s weighted by that 63-session dollar volume (A_on,s
# and A15,s the same of e_on, e15), leaving the stock itself out when it is a leader. The
# control aggregate (``__ctrl_ind*``) is the leave-one-out equal-weighted mean of e over every
# name of the industry, with every name scored (``rx_stat_lagbeta_ind``'s aggregate).
# gamma_k at row t: the slope on A_{tau-k} of the 252-session OLS (at least 126 rows) of e_tau
# on (1, A_tau, A_{tau-k}) over tau <= t - 1 (``lag_beta_signal`` with the contemporaneous
# lead as a regressor, solved exactly); shrunk halfway to the median over the industry's
# followers at t. sigma = 63-session sd of x through t - 1 (at least 40).
#
# Timing (decision 1; row t is traded at the close of t):
#   form       lead                          known at       gamma    reads from day t
#   (main)     A_{t-1} + A_on,t               09:30 of t     gamma_1  the open of t
#   __plain    A_{t-1}                        close of t-1   gamma_2  nothing
#   __on_mkt   A_on,t                         09:30 of t     gamma_1  the open of t
#   __1530     A_{t-1} + A15,t                15:30 of t     gamma_1  last trade before 15:30
# A_{t-1} is day t-1's close-to-close residual of the leaders chosen at row t-1 (dollar volume
# through t-2). gamma_2 (slope on A_{tau-2}) is the matched lag for a lead read at t-1 and a
# return from the close of t to the close of t+1.
# Score = gamma (shrunk) x lead / sigma on followers (U names of an eligible industry that are
# not leaders at t); leaders NaN (``__vsled``: 0, so the industry-neutral book holds followers
# against leaders). Then PA1's guards (STALE, YOUNG, PIN), demeaning and +-3 robust-sd
# winsorising (``_pa5_fin``). No smoothing; ``__ewm2`` is the catalogue's half-life-2 lead.
# Look-back: 252 + 2 sessions for gamma, 63 + 1 for the leaders, 376 for PIN.

_PA57 = "r2_pa57_ll_big_small_ind"


def _pa57_xon(p, c: Ctx) -> np.ndarray:
    """(T, N) ln(1 + r_on) of row t (close of t - 1 to the open of t), clipped per row."""

    def f():
        with np.errstate(invalid="ignore"):
            x = np.log1p(np.asarray(p.r_on, dtype=np.float64))
        return _winsor(x, p.member)

    return c.get("r2pa57_xon", f)


def _pa57_e(p, c: Ctx, kind: str) -> np.ndarray:
    """(T, N) market residual of row s: ``x`` the full day s, ``on`` the overnight into s,
    ``15`` close of s - 1 to 15:30 of s; all with PA25's beta through s - 1."""
    if kind == "x":
        return _pa25_emkt(p, c)
    if kind == "15":
        return _pa25_emkt(p, c, True)

    def f():
        x = _pa57_xon(p, c)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            m = np.nanmean(np.where(p.primary, x, np.nan), axis=1)
        return x - _pa25_beta(p, c) * m[:, None]

    return c.get("r2pa57_eon", f)


def _pa57_struct(p, c: Ctx, by: str = "dv") -> dict[str, np.ndarray]:
    """Row s: ``g`` the industry (sic2) of eligible U names (-1 otherwise), ``lead`` the leader
    flag, ``w`` the leaders' weight (63-session mean dollar volume through s - 1)."""
    key = f"r2pa57_struct_{by}"
    if key in c._cache:
        return c._cache[key]
    dvm = ops.delay(ops.ts_mean(p.dv, 63, 40), 1)
    size = dvm if by == "dv" else ops.delay(c.fund("mcap"), 1)
    sic = c.sic
    T, N = dvm.shape
    g = np.full((T, N), -1, dtype=np.int16)
    lead = np.zeros((T, N), dtype=bool)
    for s in range(T):
        ok = p.primary[s] & (sic[s] >= 0) & np.isfinite(size[s]) & np.isfinite(dvm[s])
        idx = np.nonzero(ok)[0]
        if len(idx) == 0:
            continue
        gs = sic[s, idx].astype(np.int64)
        cnt = np.bincount(gs, minlength=100)
        el = cnt[gs] >= 8
        idx, gs = idx[el], gs[el]
        if len(idx) == 0:
            continue
        o = np.lexsort((idx, -size[s, idx].astype(np.float64), gs))
        idx, gs = idx[o], gs[o]
        first = np.searchsorted(gs, gs, side="left")
        pos = np.arange(len(gs)) - first
        k = np.ceil(0.3 * cnt[gs])
        g[s, idx] = gs
        lead[s, idx] = pos < k
    w = np.where(lead, dvm, 0.0).astype(np.float32)
    c._cache[key] = {"g": g, "lead": lead, "w": w}
    return c._cache[key]


def _pa57_A(p, c: Ctx, kind: str, by: str = "dv", agg: str = "lead") -> np.ndarray:
    """(T, N) the aggregate of the stock's industry on row s, the stock left out: ``lead`` the
    leaders' dollar-volume-weighted mean of e (kind), ``ind`` the equal-weighted mean of e over
    every eligible name. NaN outside eligible industries."""

    def f():
        S = _pa57_struct(p, c, by)
        E = _pa57_e(p, c, kind)
        out = np.full(E.shape, np.nan, dtype=np.float32)
        for s in range(E.shape[0]):
            gi = S["g"][s]
            ok = gi >= 0
            if not ok.any():
                continue
            e = E[s].astype(np.float64)
            fin = ok & np.isfinite(e)
            wv = (S["w"][s].astype(np.float64) if agg == "lead" else np.ones(len(e))) * fin
            ev = np.where(fin, e, 0.0)
            gg = np.where(ok, gi, 0).astype(np.int64)
            num = np.bincount(gg[fin], weights=(wv * ev)[fin], minlength=100)
            den = np.bincount(gg[fin], weights=wv[fin], minlength=100)
            n_ = num[gg] - wv * ev
            d_ = den[gg] - wv
            with np.errstate(invalid="ignore", divide="ignore"):
                out[s] = np.where(ok & (d_ > 1e-9 * den[gg]), n_ / d_, np.nan)
        return out

    return c.get(f"r2pa57_A_{kind}_{by}_{agg}", f)


def _pa57_ols2(y: np.ndarray, a: np.ndarray, b: np.ndarray, w: int = 252,
               mp: int = 126) -> np.ndarray:  # fmt: skip
    """Row s: the slope on b of the OLS of y on (1, a, b) over rows s - w + 1 .. s where all
    three are finite (at least mp of them); float32."""
    T, N = y.shape
    out = np.full((T, N), np.nan, dtype=np.float32)
    for j0 in range(0, N, 512):
        j1 = min(j0 + 512, N)
        Y, A, B = (np.asarray(v[:, j0:j1], dtype=np.float64) for v in (y, a, b))
        ok = np.isfinite(Y) & np.isfinite(A) & np.isfinite(B)
        Y, A, B = (np.where(ok, v, 0.0) for v in (Y, A, B))
        n = ops._rolling_sum(ok.astype(np.float64), w)
        sy, sa, sb = (ops._rolling_sum(v, w) for v in (Y, A, B))
        with np.errstate(invalid="ignore", divide="ignore"):
            caa = ops._rolling_sum(A * A, w) - sa * sa / n
            cbb = ops._rolling_sum(B * B, w) - sb * sb / n
            cab = ops._rolling_sum(A * B, w) - sa * sb / n
            cay = ops._rolling_sum(A * Y, w) - sa * sy / n
            cby = ops._rolling_sum(B * Y, w) - sb * sy / n
            det = caa * cbb - cab * cab
            slope = (caa * cby - cab * cay) / det
        slope[(n < mp) | ~np.isfinite(slope) | ~(det > 1e-18)] = np.nan
        out[:, j0:j1] = slope
    return out


def _pa57_gamma(p, c: Ctx, k: int, by: str = "dv", agg: str = "lead") -> np.ndarray:
    """(T, N) gamma_k at row t, fitted over tau <= t - 1 (unshrunk)."""

    def f():
        A = _pa57_A(p, c, "x", by, agg)
        return ops.delay(_pa57_ols2(_pa57_e(p, c, "x"), A, ops.delay(A, k)), 1)

    return c.get(f"r2pa57_gam{k}_{by}_{agg}", f)


def _pa57_shrink(gam: np.ndarray, g: np.ndarray, fol: np.ndarray) -> np.ndarray:
    """gamma shrunk halfway to the median over the industry's followers on the same row."""
    out = np.full(gam.shape, np.nan, dtype=np.float32)
    for s in range(gam.shape[0]):
        ok = fol[s] & np.isfinite(gam[s])
        if not ok.any():
            continue
        idx = np.nonzero(ok)[0]
        gs = g[s, idx].astype(np.int64)
        v = gam[s, idx].astype(np.float64)
        o = np.lexsort((v, gs))
        gs, v, idx = gs[o], v[o], idx[o]
        lo = np.searchsorted(gs, gs, side="left")
        hi = np.searchsorted(gs, gs, side="right")
        med = 0.5 * (v[lo + (hi - lo - 1) // 2] + v[lo + (hi - lo) // 2])
        out[s, idx] = 0.5 * v + 0.5 * med
    return out


def _pa57(p, c: Ctx, lead: str = "on", by: str = "dv", agg: str = "lead", gam: str = "fit",
          leaders: str = "nan", tier: str | None = None, ewm2: bool = False) -> np.ndarray:  # fmt: skip
    """The PA57 score (see the section notes). ``lead``: plain / on / on_t / 1530 / 1530_t /
    w5 (the leaders' residuals summed over t-5 .. t-1, all present); ``gam``: fit (gamma_1,
    gamma_2 for plain) or one; ``tier``: S or L (63-session dollar volume through t - 1 below /
    above the U median)."""
    S = _pa57_struct(p, c, by)
    A = _pa57_A(p, c, "x", by, agg)
    prev = ops.delay(ops.ewm(A, 2.0, max_gap=0) if ewm2 else A, 1)
    legs = {
        "plain": lambda: prev,
        "on": lambda: prev + _pa57_A(p, c, "on", by, agg),
        "on_t": lambda: _pa57_A(p, c, "on", by, agg),
        "1530": lambda: prev + _pa57_A(p, c, "15", by, agg),
        "1530_t": lambda: _pa57_A(p, c, "15", by, agg),
        "w5": lambda: ops.delay(ops.ts_sum(A, 5, 5), 1),
    }
    L = legs[lead]()
    fol = (S["g"] >= 0) & (~S["lead"] if agg == "lead" else True)
    if gam == "one":
        G = np.ones(L.shape, dtype=np.float32)
    else:
        G = _pa57_shrink(_pa57_gamma(p, c, 2 if lead == "plain" else 1, by, agg), S["g"], fol)
    sd = ops.delay(ops.ts_std(_x(p, c), 63, 40), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.where(fol, G * L / sd, np.nan)
    if leaders == "zero":
        s = np.where(S["lead"] & (S["g"] >= 0), 0.0, s)
    if tier is not None:
        dvm = ops.delay(ops.ts_mean(p.dv, 63, 40), 1)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(np.where(p.primary, dvm, np.nan), axis=1, keepdims=True)
        s = np.where((dvm < med) if tier == "S" else (dvm >= med), s, np.nan)
    return _pa5_fin(p, c, s)


# ---- batch 1 (planned before any result)


@alpha(_PA57, FAMILY, "PA57", "Industry leaders (top 30% of an sic2 by dollar volume) to "
       "followers: gamma (252-session lag slope on the leaders' residual, shrunk to the "
       "industry median) x (leaders' residual of t-1 + their overnight residual into t) / sd",
       horizon="1-3d")  # fmt: skip
def pa57_main(p, c):
    return _pa57(p, c)


@alpha(f"{_PA57}__mkt", FAMILY, "PA57", "PA57 (ON-t) neutralised to market + style: the "
       "industry-level bet that followers catch up with their leaders", neutral="market+style",
       horizon="1-3d")  # fmt: skip
def pa57_mkt(p, c):
    return _pa57(p, c)


@alpha(f"{_PA57}__plain", FAMILY, "PA57", "PA57 on bars to t-1: matched-lag gamma (slope on "
       "the lead two sessions back) x the leaders' residual of t-1 / sd", horizon="1-3d")  # fmt: skip
def pa57_plain(p, c):
    return _pa57(p, c, lead="plain")


@alpha(f"{_PA57}__plain_mkt", FAMILY, "PA57", "PA57 on bars to t-1 (matched-lag gamma), "
       "market + style", neutral="market+style", horizon="1-3d")  # fmt: skip
def pa57_plain_mkt(p, c):
    return _pa57(p, c, lead="plain")


@alpha(f"{_PA57}__on_mkt", FAMILY, "PA57", "PA57's overnight leg alone: gamma x the leaders' "
       "overnight residual into t / sd, market + style", neutral="market+style",
       horizon="1-3d")  # fmt: skip
def pa57_on_mkt(p, c):
    return _pa57(p, c, lead="on_t")


@alpha(f"{_PA57}__1530", FAMILY, "PA57", "PA57 with the leaders' residual from the close of "
       "t-1 to 15:30 of t in place of the overnight one", horizon="1-3d")  # fmt: skip
def pa57_1530(p, c):
    return _pa57(p, c, lead="1530")


@alpha(f"{_PA57}__1530_mkt", FAMILY, "PA57", "PA57 at 15:30 (leaders' residual of t-1 plus "
       "close of t-1 to 15:30 of t), market + style", neutral="market+style", horizon="1-3d")  # fmt: skip
def pa57_1530_mkt(p, c):
    return _pa57(p, c, lead="1530")


@alpha(f"{_PA57}__g1_mkt", FAMILY, "PA57", "PA57 (ON-t) with gamma = 1: the leaders' residual "
       "of t-1 plus overnight / the follower's sd, market + style", neutral="market+style",
       horizon="1-3d")  # fmt: skip
def pa57_g1_mkt(p, c):
    return _pa57(p, c, gam="one")


@alpha(f"{_PA57}__s_mkt", FAMILY, "PA57", "PA57 (ON-t) on followers in the less liquid half "
       "(tier S) only, market + style", neutral="market+style", horizon="1-3d")  # fmt: skip
def pa57_s_mkt(p, c):
    return _pa57(p, c, tier="S")


@alpha(f"{_PA57}__vsled", FAMILY, "PA57", "PA57 (ON-t) with the leaders scored 0 instead of "
       "no position, so the industry-neutral book holds followers against their leaders",
       horizon="1-3d")  # fmt: skip
def pa57_vsled(p, c):
    return _pa57(p, c, leaders="zero")


@alpha(f"{_PA57}__ewm2_mkt", FAMILY, "PA57", "PA57 (ON-t) with the leaders' past residuals as "
       "an exponentially weighted mean, half-life 2 sessions, market + style",
       neutral="market+style", horizon="1-3d")  # fmt: skip
def pa57_ewm2_mkt(p, c):
    return _pa57(p, c, ewm2=True)


@alpha(f"{_PA57}__mcap_mkt", FAMILY, "PA57", "PA57 (ON-t) with leaders chosen by market "
       "capitalisation at t-1, market + style", neutral="market+style", horizon="1-3d")  # fmt: skip
def pa57_mcap_mkt(p, c):
    return _pa57(p, c, by="mcap")


@alpha(f"{_PA57}__z_mkt", FAMILY, "PA57", "PA57 (ON-t), market + style, with the z transform "
       "(the size of the leaders' move sizes the bet across industries)",
       neutral="market+style", transform="z", horizon="1-3d")  # fmt: skip
def pa57_z_mkt(p, c):
    return _pa57(p, c)


@alpha(f"{_PA57}__ctrl_ind", FAMILY, "PA57", "Control (rx_stat_lagbeta_ind at decision-1 "
       "timing): every name, the industry's equal-weighted leave-one-out residual of t-1 plus "
       "overnight, same gamma fit", horizon="1-3d")  # fmt: skip
def pa57_ctrl_ind(p, c):
    return _pa57(p, c, agg="ind")


@alpha(f"{_PA57}__ctrl_ind_mkt", FAMILY, "PA57", "Control: the industry equal-weighted "
       "aggregate (every name scored), ON-t, market + style", neutral="market+style",
       horizon="1-3d")  # fmt: skip
def pa57_ctrl_ind_mkt(p, c):
    return _pa57(p, c, agg="ind")


# ---- batch 2 (post-hoc, after batch 1 and the industry-level test in the report: the leaders'
# residual does not predict the followers' next-day residual at any timing, and the fitted
# gamma scored below gamma = 1). The pure industry-level forms (gamma = 1) at each timing,
# Hou's weekly lead, and the equal-weighted industry control at the other two timings.


@alpha(f"{_PA57}__g1_plain_mkt", FAMILY, "PA57", "PA57 on bars to t-1 with gamma = 1: the "
       "leaders' residual of t-1 / the follower's sd, market + style", neutral="market+style",
       horizon="1-3d")  # fmt: skip
def pa57_g1_plain_mkt(p, c):
    return _pa57(p, c, lead="plain", gam="one")


@alpha(f"{_PA57}__g1_1530_mkt", FAMILY, "PA57", "PA57 at 15:30 with gamma = 1: the leaders' "
       "residual of t-1 plus close of t-1 to 15:30 of t / the follower's sd, market + style",
       neutral="market+style", horizon="1-3d")  # fmt: skip
def pa57_g1_1530_mkt(p, c):
    return _pa57(p, c, lead="1530", gam="one")


@alpha(f"{_PA57}__w5_g1_mkt", FAMILY, "PA57", "Hou's weekly lead: the leaders' residuals "
       "summed over the last 5 sessions to t-1 / the follower's sd (gamma = 1), market + style",
       neutral="market+style", horizon="1w")  # fmt: skip
def pa57_w5_g1_mkt(p, c):
    return _pa57(p, c, lead="w5", gam="one")


@alpha(f"{_PA57}__ctrl_ind_plain", FAMILY, "PA57", "Control: the industry equal-weighted "
       "aggregate (every name scored) on bars to t-1, matched-lag gamma", horizon="1-3d")  # fmt: skip
def pa57_ctrl_ind_plain(p, c):
    return _pa57(p, c, lead="plain", agg="ind")


@alpha(f"{_PA57}__ctrl_ind_1530", FAMILY, "PA57", "Control (rx_stat_lagbeta_ind's closest "
       "decision-1 form): the industry equal-weighted aggregate of t-1 plus close of t-1 to "
       "15:30 of t, every name scored", horizon="1-3d")  # fmt: skip
def pa57_ctrl_ind_1530(p, c):
    return _pa57(p, c, lead="1530", agg="ind")


# --------------------------------------------------------------------------- PA59
#
# PA59 ``ll_overnight_peer_gap``: overnight news moves a stock's peers at the open; a stock
# whose opening auction is thin, or that nobody connects to the news, opens only part of the
# way. Some of the catch-up happens by 15:30; for slow names the rest arrives over the next
# sessions. Report: docs/alpha_research/reports/px_stat_arb/PA59.md.
#
# Inputs (catalogue shared definitions, PA57's helpers): x_on = ln(1 + r_on), previous close
# to the open of t, clipped each row to the median +- 5 x 1.4826 x MAD (``_pa57_xon``); x15 =
# ln(1 + r_1530), close of t - 1 to 15:30 of t; x = ln(1 + ret) (NaN on ret_suspect). mkt,
# mkt_on, mkt15: their equal-weighted means over U (primary). beta = PA25's (0.7 b + 0.3, b
# through s - 1). Residuals g_on = x_on - beta mkt_on, g15 = x15 - beta mkt15, e = x - beta mkt.
# Peers P_10(i): PA25's ``p10`` peers (top 10 by the shrunk e^pca residual correlation over the
# 252 sessions of xw to the rebuild row r, every 21 sessions, serving rows r + 1 .. r + 21;
# weights proportional to the correlation; at least 5 with data). G_k,s = the weighted peer
# mean of the residual of kind k on row s, with the peers serving s. Alternatives to the peers:
# ``__etf`` the stock's ETF e*(i) (PA1's assignment, R^2 through t - 1) with G = x_on,e* -
# beta_e mkt_on (beta_e: 252-session slope of the ETF's x on mkt through s - 1; the ETF's
# overnight return is (1 + ret) open / close - 1 of its own row, as ``snapshot.etf_series``
# builds r_1530); ``__lead`` PA57's industry leaders (dollar-volume-weighted, leave-one-out).
# b_k = the 252-session OLS slope (at least 126) of the stock's residual of kind k on G_k,
# same day, over tau <= t - 1, clipped to [0, 2]. sigma_k = 63-session sd of the stock's
# residual of kind k through t - 1 (at least 40).
#
# Timing (decision 1; row t is traded at the close of t; nothing reads the close of t):
#   form        peer term          own term   b      sigma    known at
#   (main)      b G_on,t           g_on,t     b_on   sd g_on  09:30 of t (the open of t)
#   __1530      b G15,t            g15,t      b_x    sd e     15:30 of t (last trade before it)
#   __on1530    b G_on,t           g15,t      b_on   sd e     15:30 of t
# Score = (b G - own) / sigma; ``__peer`` keeps the first term, ``__own`` minus the second,
# on the same names. Then PA1's guards (STALE, YOUNG, PIN), demeaning and +-3 robust-sd
# winsorising (``_pa5_fin``). No smoothing. Look-back: 252 + 1 for b, 252 for the peers, 252
# for beta, 376 for PIN: within the 1,008-session cap.

_PA59 = "r2_pa59_ll_overnight_peer_gap"


def _pa59_mon(p, c: Ctx) -> np.ndarray:
    """(T,) mkt_on: the equal-weighted mean of the clipped x_on over U."""

    def f():
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            return np.nanmean(np.where(p.primary, _pa57_xon(p, c), np.nan), axis=1)

    return c.get("r2pa59_mon", f, double=True)


def _pa59_peer(p, c: Ctx, kind: str) -> np.ndarray:
    """(T, N) G_kind: the P_10 correlation-weighted mean of the residual of kind ``kind``
    (``on`` / ``15`` / ``x``) on row s, with the peers serving s (built through s - 1)."""

    def f():
        E = _pa57_e(p, c, kind)
        T = E.shape[0]
        out = np.full(E.shape, np.nan, dtype=np.float32)
        for r, (qc, kd, a, need) in _pa25_groups(p, c, "p10").items():
            t0, t1 = r + 1, min(r + 1 + _PA5_EVERY, T)
            if t0 >= t1:
                continue
            out[t0:t1, qc] = _pa25_pm(np.asarray(E[t0:t1, qc], dtype=np.float64), kd, a, need)
        return out

    return c.get(f"r2pa59_G_{kind}", f)


def _pa59_etf_xon(p, c: Ctx) -> np.ndarray:
    """(T, K) the ETFs' overnight log return into row s: (1 + ret) open / close - 1 of the
    row (previous close to the open, adjusted like ``snapshot.etf_series``'s r_1530)."""

    def f():
        from veyra.research import snapshot

        ids = snapshot.etf_ids(ETFS)
        ser = snapshot.etf_series(p, {k: ids[k] for k in ETFS})
        out = np.full((p.T, len(ETFS)), np.nan)
        for j, k in enumerate(ETFS):
            s = ser[k]
            with np.errstate(invalid="ignore", divide="ignore"):
                r = np.where(s["close"] > 0, (1.0 + s["ret"]) * s["open"] / s["close"] - 1.0,
                             np.nan)  # fmt: skip
                out[:, j] = np.log1p(r)
        return out

    return c.get("r2pa59_etf_xon", f)


def _pa59_etf_G(p, c: Ctx) -> np.ndarray:
    """(T, N) G of ``__etf``: the overnight residual into row s of the stock's ETF e*(i)."""

    def f():
        ex = np.asarray(_etf(p, c, "x"), dtype=np.float64)
        be = ops.delay(ops.ts_beta(ex, _pa25_mkt(p, c).astype(np.float64), 252, 126), 1)
        ge = _pa59_etf_xon(p, c) - be * _pa59_mon(p, c)[:, None]
        a = _assign(p, c, _CAND_ALL)[0].astype(np.int64)
        v = np.take_along_axis(ge, np.clip(a, 0, None), axis=1)
        return np.where(a >= 0, v, np.nan).astype(np.float32)

    return c.get("r2pa59_G_etf", f)


def _pa59_G(p, c: Ctx, peers: str, kind: str) -> np.ndarray:
    if peers == "p10":
        return _pa59_peer(p, c, kind)
    if peers == "lead":
        return _pa57_A(p, c, kind)
    if kind != "on":
        raise ValueError("the ETF peer term exists only overnight")
    return _pa59_etf_G(p, c)


def _pa59_b(p, c: Ctx, peers: str, kind: str) -> np.ndarray:
    """(T, N) b at row t: the 252-session slope of the stock's residual of kind ``kind`` on
    G of the same kind and day, over tau <= t - 1, clipped to [0, 2]."""

    def f():
        b = ops.ts_beta(_pa57_e(p, c, kind), _pa59_G(p, c, peers, kind), 252, 126)
        return np.clip(ops.delay(b, 1), 0.0, 2.0)

    return c.get(f"r2pa59_b_{peers}_{kind}", f)


def _pa59_sd(p, c: Ctx, kind: str) -> np.ndarray:
    return c.get(f"r2pa59_sd_{kind}",
                 lambda: ops.delay(ops.ts_std(_pa57_e(p, c, kind), 63, 40), 1))  # fmt: skip


_PA59_FORMS = {  # form -> (peer kind, own kind, b kind, sigma kind)
    "on": ("on", "on", "on", "on"),
    "1530": ("15", "15", "x", "x"),
    "on1530": ("on", "15", "on", "x"),
}


def _pa59(p, c: Ctx, form: str = "on", peers: str = "p10", leg: str = "both",
          tier: str | None = None) -> np.ndarray:  # fmt: skip
    """The PA59 score (see the section notes): ``leg`` both / peer / own; ``tier`` S (63-session
    dollar volume through t - 1 below the U median), gated."""
    kp, ko, kb, ks = _PA59_FORMS[form]
    G = _pa59_G(p, c, peers, kp)
    b = _pa59_b(p, c, peers, kb)
    own = _pa57_e(p, c, ko)
    sd = _pa59_sd(p, c, ks)
    with np.errstate(invalid="ignore", divide="ignore"):
        pt, ot = b * G / sd, own / sd
        ok = np.isfinite(pt) & np.isfinite(ot)
        s = {"both": pt - ot, "peer": pt, "own": -ot}[leg]
    s = _pa5_fin(p, c, np.where(ok, s, np.nan))
    if tier is not None:
        dvm = ops.delay(ops.ts_mean(p.dv, 63, 40), 1)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(np.where(p.primary, dvm, np.nan), axis=1, keepdims=True)
        s = ops.gate(s, dvm < med)
    return s


# ---- batch 1 (planned before any result, including 2 controls: the own-gap legs)


@alpha(_PA59, FAMILY, "PA59", "Overnight peer gap (ON-t): (b x the P_10 peers' overnight "
       "market residual into t - the stock's own) / sd of its overnight residual; b = "
       "252-session slope of own on peers' overnight residual, clipped to [0, 2]",
       horizon="1-2d")  # fmt: skip
def pa59_main(p, c):
    return _pa59(p, c)


@alpha(f"{_PA59}__mkt", FAMILY, "PA59", "PA59 (ON-t) neutralised to market + style",
       neutral="market+style", horizon="1-2d")  # fmt: skip
def pa59_mkt(p, c):
    return _pa59(p, c)


@alpha(f"{_PA59}__peer", FAMILY, "PA59", "PA59's peer leg alone: b x the peers' overnight "
       "residual into t / sd (catch-up with the peers)", horizon="1-2d")  # fmt: skip
def pa59_peer(p, c):
    return _pa59(p, c, leg="peer")


@alpha(f"{_PA59}__own", FAMILY, "PA59", "Control, PA59's own leg alone: minus the stock's "
       "overnight residual into t / sd (gap reversal), on the same names", horizon="1-2d")  # fmt: skip
def pa59_own(p, c):
    return _pa59(p, c, leg="own")


@alpha(f"{_PA59}__1530", FAMILY, "PA59", "PA59 at 15:30: (b x the peers' residual from the "
       "close of t-1 to 15:30 of t - the stock's own) / sd; b on full-day residuals",
       horizon="1-2d")  # fmt: skip
def pa59_1530(p, c):
    return _pa59(p, c, form="1530")


@alpha(f"{_PA59}__1530_mkt", FAMILY, "PA59", "PA59 at 15:30, market + style",
       neutral="market+style", horizon="1-2d")  # fmt: skip
def pa59_1530_mkt(p, c):
    return _pa59(p, c, form="1530")


@alpha(f"{_PA59}__1530_peer", FAMILY, "PA59", "PA59 at 15:30, the peer leg alone: b x the "
       "peers' residual from the close of t-1 to 15:30 of t / sd", horizon="1-2d")  # fmt: skip
def pa59_1530_peer(p, c):
    return _pa59(p, c, form="1530", leg="peer")


@alpha(f"{_PA59}__1530_own", FAMILY, "PA59", "Control, PA59 at 15:30, the own leg alone: minus "
       "the stock's residual from the close of t-1 to 15:30 of t / sd, on the same names",
       horizon="1-2d")  # fmt: skip
def pa59_1530_own(p, c):
    return _pa59(p, c, form="1530", leg="own")


@alpha(f"{_PA59}__on1530", FAMILY, "PA59", "PA59, the unfilled overnight news: (b x the peers' "
       "overnight residual into t - the stock's residual from the close of t-1 to 15:30 of "
       "t) / sd", horizon="1-2d")  # fmt: skip
def pa59_on1530(p, c):
    return _pa59(p, c, form="on1530")


@alpha(f"{_PA59}__etf", FAMILY, "PA59", "PA59 (ON-t) with the stock's sector or industry ETF "
       "e*(i) in place of the peers: (b x the ETF's overnight residual - own) / sd",
       horizon="1-2d")  # fmt: skip
def pa59_etf(p, c):
    return _pa59(p, c, peers="etf")


@alpha(f"{_PA59}__lead", FAMILY, "PA59", "PA59 (ON-t) with PA57's industry leaders (top 30% of "
       "an sic2 by dollar volume, leave-one-out) as the peers", horizon="1-2d")  # fmt: skip
def pa59_lead(p, c):
    return _pa59(p, c, peers="lead")


@alpha(f"{_PA59}__s", FAMILY, "PA59", "PA59 (ON-t) on the less liquid half (63-session dollar "
       "volume below the U median, tier S), gated", gated=True, horizon="1-2d")  # fmt: skip
def pa59_s(p, c):
    return _pa59(p, c, tier="S")


# ---- batch 2 (post-hoc, after batch 1 and the diagnostics in the report). The two legs' daily
# P&L correlate -0.71 and the main's P&L is 0.95 the own leg's: with sigma_on scaling the own
# gap has several times the peer term's dispersion, so the catalogue's sum ranks almost by the
# own gap. ``__bal`` gives the legs equal weight (each robust-z per row, clipped at +-3, then
# summed); ``__peer_xo`` keeps the part of the peer term not explained by the own gap (per-row
# OLS residual of the peer term on the own term over the scored names); ``__b1`` sets b = 1.


def _pa59_rz(v: np.ndarray) -> np.ndarray:
    """Each row standardised to (v - median) / (1.4826 MAD), clipped at +-3."""
    out = np.full(v.shape, np.nan)
    for t in range(v.shape[0]):
        ok = np.isfinite(v[t])
        if ok.sum() < 20:
            continue
        med = np.median(v[t, ok])
        mad = 1.4826 * np.median(np.abs(v[t, ok] - med))
        if mad > 0:
            out[t] = np.clip((v[t] - med) / mad, -3.0, 3.0)
    return out


def _pa59x(p, c: Ctx, form: str = "on", how: str = "bal", b1: bool = False) -> np.ndarray:
    """Batch-2 forms of the PA59 score: ``how`` bal (equal-weight robust-z legs), xo (the peer
    term net of the own term, per-row OLS residual) or both (the catalogue's sum)."""
    kp, ko, kb, ks = _PA59_FORMS[form]
    G = _pa59_G(p, c, "p10", kp)
    b = 1.0 if b1 else _pa59_b(p, c, "p10", kb)
    own = _pa57_e(p, c, ko)
    sd = _pa59_sd(p, c, ks)
    bad = _guards(p, c) | ~p.primary
    with np.errstate(invalid="ignore", divide="ignore"):
        pt = np.asarray(b * G / sd, dtype=np.float64)
        ot = -np.asarray(own / sd, dtype=np.float64)
    ok = np.isfinite(pt) & np.isfinite(ot) & ~bad
    pt, ot = np.where(ok, pt, np.nan), np.where(ok, ot, np.nan)
    if how == "both":
        s = pt + ot
    elif how == "bal":
        s = _pa59_rz(pt) + _pa59_rz(ot)
    else:
        s = np.full(pt.shape, np.nan)
        for t in range(pt.shape[0]):
            m_ = ok[t]
            if m_.sum() < 50:
                continue
            A = np.column_stack([np.ones(m_.sum()), ot[t, m_]])
            coef = np.linalg.lstsq(A, pt[t, m_], rcond=None)[0]
            s[t, m_] = pt[t, m_] - A @ coef
    return _pa5_fin(p, c, s)


@alpha(f"{_PA59}__bal", FAMILY, "PA59", "PA59 (ON-t) with the two legs at equal weight: robust "
       "z of the peer term (b x peers' overnight residual / sd) plus robust z of minus the own "
       "overnight residual / sd", horizon="1-2d")  # fmt: skip
def pa59_bal(p, c):
    return _pa59x(p, c)


@alpha(f"{_PA59}__1530_bal", FAMILY, "PA59", "PA59 at 15:30 with the two legs at equal weight "
       "(robust z of each, summed)", horizon="1-2d")  # fmt: skip
def pa59_1530_bal(p, c):
    return _pa59x(p, c, form="1530")


@alpha(f"{_PA59}__peer_xo", FAMILY, "PA59", "PA59's peer leg (ON-t) net of the own gap: each "
       "day's cross-sectional OLS residual of the peer term on minus the own overnight "
       "residual", horizon="1-2d")  # fmt: skip
def pa59_peer_xo(p, c):
    return _pa59x(p, c, how="xo")


@alpha(f"{_PA59}__1530_peer_xo", FAMILY, "PA59", "PA59's peer leg at 15:30 net of the own "
       "move to 15:30 (each day's cross-sectional OLS residual)", horizon="1-2d")  # fmt: skip
def pa59_1530_peer_xo(p, c):
    return _pa59x(p, c, form="1530", how="xo")


@alpha(f"{_PA59}__b1", FAMILY, "PA59", "PA59 (ON-t) with b = 1: (the peers' overnight residual "
       "- the stock's own) / sd", horizon="1-2d")  # fmt: skip
def pa59_b1(p, c):
    return _pa59x(p, c, how="both", b1=True)


# ---- batch 3 (post-hoc plateau of ``__bal``: the peer leg's weight against the own leg's)


def _pa59_balw(p, c: Ctx, wp: float, form: str = "on") -> np.ndarray:
    """``__bal`` with the peer leg's robust z weighted ``wp`` (the own leg's weight 1)."""
    kp, ko, kb, ks = _PA59_FORMS[form]
    G = _pa59_G(p, c, "p10", kp)
    b = _pa59_b(p, c, "p10", kb)
    own = _pa57_e(p, c, ko)
    sd = _pa59_sd(p, c, ks)
    bad = _guards(p, c) | ~p.primary
    with np.errstate(invalid="ignore", divide="ignore"):
        pt = np.asarray(b * G / sd, dtype=np.float64)
        ot = -np.asarray(own / sd, dtype=np.float64)
    ok = np.isfinite(pt) & np.isfinite(ot) & ~bad
    s = wp * _pa59_rz(np.where(ok, pt, np.nan)) + _pa59_rz(np.where(ok, ot, np.nan))
    return _pa5_fin(p, c, s)


@alpha(f"{_PA59}__bal_p05", FAMILY, "PA59", "PA59 balanced legs (ON-t) with the peer leg at "
       "half the own leg's weight", horizon="1-2d")  # fmt: skip
def pa59_bal_p05(p, c):
    return _pa59_balw(p, c, 0.5)


@alpha(f"{_PA59}__bal_p2", FAMILY, "PA59", "PA59 balanced legs (ON-t) with the peer leg at "
       "twice the own leg's weight", horizon="1-2d")  # fmt: skip
def pa59_bal_p2(p, c):
    return _pa59_balw(p, c, 2.0)


# --------------------------------------------------------------------------- PA60
#
# PA60 ``ll_dimson_multilag``: slow-adjusting stocks respond to market, industry and cluster
# moves over several days, not one. Their distributed-lag betas times the aggregate's recent
# moves give the catch-up still due after a one-day skip (Dimson 1979; Hou & Moskowitz 2005).
# Report: docs/alpha_research/reports/px_stat_arb/PA60.md.
#
# Inputs (catalogue shared definitions): x = ln(1 + ret) (NaN on ret_suspect); x15 =
# ln(1 + r_1530), close of t - 1 to 15:30 of t. Aggregates A of row s, all leave-one-out (the
# stock never enters its own aggregate):
#   market: the equal-weighted mean of x over the other U (primary) names (at least 20);
#   ind: the equal-weighted mean of x over the other U names of the stock's sic2 (``Ctx.sic``;
#     at least 5 others, NaN otherwise), minus market;
#   cl: the equal-weighted mean of x over the other members of the stock's PA5 cluster C(i)
#     (about n / 12 names from the shrunk e^pca correlation of the 252 sessions to the rebuild
#     row r, every 21 sessions, serving rows r + 1 .. r + 21; at least 3 others), minus market;
#   etf: x of the stock's ETF e*(i) (PA1's assignment, built through t - 1), minus market.
# A15 is the same of x15 (the 15:30 forms).
# Fit: at refit rows r (every 5 sessions from row 251) the OLS of x_tau on (1, A_tau, A_tau-k
# for k in the lags) over tau = r - 252 .. r - 1 (at least 126 complete rows), served to rows
# r .. r + 4; so row t uses tau <= t - 1. Each b_k is shrunk halfway to its median over the U
# names of the same tier and sic2 at r (at least 5 with a fit; else the tier's median); tier L
# = the top 1,000 U names by 63-session mean dollar volume through r - 1, S the rest.
# Forecast at row t (traded at the close of t, predicting t + 1): f_A = sum over k = 2..4 of
# b_k A_{t+1-k}, i.e. A of t - 1, t - 2, t - 3. ``__1530``: the fit with lags 1-4, plus
# b_1 A15_t. ``__short``: (beta_5 - beta_1) x (A_{t-1} + A_{t-2} + A_{t-3}), beta_5 the
# 252-session slope of overlapping 5-session sums of x on those of A, beta_1 the daily slope,
# both through t - 1 (unshrunk).
# Score = (f_ind + f_cl) / sigma (``__agg_*``: one aggregate), sigma = 63-session sd of x
# through t - 1 (at least 40); then PA1's guards (STALE, YOUNG, PIN), demeaning and +-3
# robust-sd winsorising (``_pa5_fin``).
#
# Timing (decision 1; row t is traded at the close of t; nothing reads the close of t):
#   form          A read                       b fitted on      known at
#   (main)        A_{t-1}, A_{t-2}, A_{t-3}    tau <= t - 1     close of t - 1
#   __1530        + A15_t (with b_1)           tau <= t - 1     15:30 of t
#   __short       A_{t-1} + A_{t-2} + A_{t-3}  tau <= t - 1     close of t - 1
# A_{t-1} uses the clusters / ETF assignment serving row t - 1 (built through t - 2).
# No smoothing. Look-back: 252 + 4 + 4 sessions for b, 252 for the clusters, 376 for PIN.

_PA60 = "r2_pa60_ll_dimson_multilag"
_PA60_W = 252
_PA60_MIN = 126
_PA60_EVERY = 5
_PA60_FIRST = 251  # first refit row (absolute)


def _pa60_xs(p, c: Ctx, snap: bool) -> np.ndarray:
    return _pa25_x15(p, c) if snap else _x(p, c)


def _pa60_mkt(p, c: Ctx, snap: bool = False) -> np.ndarray:
    """(T, N) row s: the equal-weighted mean of x (``snap``: x15) over the other U names."""

    def f():
        x_ = _pa60_xs(p, c, snap)
        out = np.full(x_.shape, np.nan, dtype=np.float32)
        for t0 in range(0, x_.shape[0], 256):
            x = np.asarray(x_[t0 : t0 + 256], dtype=np.float64)
            ok = p.primary[t0 : t0 + 256] & np.isfinite(x)
            x0 = np.where(ok, x, 0.0)
            S = x0.sum(1, keepdims=True)
            n = ok.sum(1, keepdims=True).astype(np.float64)
            with np.errstate(invalid="ignore", divide="ignore"):
                m = (S - x0) / (n - ok)
            out[t0 : t0 + 256] = np.where(n >= 20, m, np.nan)
        return out

    return c.get(f"r2pa60_mkt{'15' if snap else ''}", f)


def _pa60_ind(p, c: Ctx, snap: bool) -> np.ndarray:
    x_, m_, sic = _pa60_xs(p, c, snap), _pa60_mkt(p, c, snap), c.sic
    out = np.full(x_.shape, np.nan, dtype=np.float32)
    for s in range(x_.shape[0]):
        g = sic[s].astype(np.int64)
        has = g >= 0
        xs = np.asarray(x_[s], dtype=np.float64)
        ok = has & p.primary[s] & np.isfinite(xs)
        if not ok.any():
            continue
        gg = np.where(has, g, 0)
        S = np.bincount(gg[ok], weights=xs[ok], minlength=100)
        n = np.bincount(gg[ok], minlength=100)
        ni = n[gg] - ok
        with np.errstate(invalid="ignore", divide="ignore"):
            v = (S[gg] - np.where(ok, xs, 0.0)) / ni - m_[s]
        out[s] = np.where(has & (ni >= 5), v, np.nan)
    return out


def _pa60_cl(p, c: Ctx, snap: bool) -> np.ndarray:
    x_, m_ = _pa60_xs(p, c, snap), _pa60_mkt(p, c, snap)
    T = x_.shape[0]
    out = np.full(x_.shape, np.nan, dtype=np.float32)
    for r, (qc, kd, a, need) in _pa25_groups(p, c, "c12").items():
        t0, t1 = r + 1, min(r + 1 + _PA5_EVERY, T)
        if t0 >= t1:
            continue
        E = np.asarray(x_[t0:t1][:, qc], dtype=np.float64)
        E = np.where(p.primary[t0:t1][:, qc], E, np.nan)
        out[t0:t1, qc] = _pa25_pm(E, kd, a, need) - m_[t0:t1][:, qc]
    return out


def _pa60_etf(p, c: Ctx, snap: bool) -> np.ndarray:
    xe = np.asarray(_etf(p, c, "x1530" if snap else "x"), dtype=np.float64)
    a = _assign(p, c, _CAND_ALL)[0].astype(np.int64)
    v = np.take_along_axis(xe, np.clip(a, 0, None), axis=1)
    with np.errstate(invalid="ignore"):
        return np.where(a >= 0, v - _pa60_mkt(p, c, snap), np.nan).astype(np.float32)


def _pa60_A(p, c: Ctx, agg: str, snap: bool = False) -> np.ndarray:
    """(T, N) the leave-one-out aggregate ``agg`` (market / ind / cl / etf) of row s; all but
    market net of market (see the section notes)."""
    if agg == "market":
        return _pa60_mkt(p, c, snap)
    fn = {"ind": _pa60_ind, "cl": _pa60_cl, "etf": _pa60_etf}[agg]
    return c.get(f"r2pa60_A_{agg}{'15' if snap else ''}", lambda: fn(p, c, snap))


def _pa60_refits(T: int, lags: tuple[int, ...]) -> np.ndarray:
    rows = np.arange(_PA60_FIRST, T, _PA60_EVERY)
    return rows[rows >= _PA60_W + max(lags)]


def _pa60_ols(p, c: Ctx, agg: str, lags: tuple[int, ...]) -> np.ndarray:
    """(refits, N, len(lags)) float32: the slopes on A_tau-k (k in ``lags``) of the OLS of x_tau
    on (1, A_tau, A_tau-k ...) over tau = r - 252 .. r - 1 at each refit row r (unshrunk)."""
    A, y = _pa60_A(p, c, agg), _x(p, c)
    T, N = y.shape
    regl = (0, *lags)
    K = len(regl) + 1
    rows = _pa60_refits(T, lags)
    out = np.full((len(rows), N, len(lags)), np.nan, dtype=np.float32)

    def win(v):
        z = np.zeros((T + 1, v.shape[1]))
        np.cumsum(v, axis=0, out=z[1:])
        return z[rows] - z[rows - _PA60_W]

    for j0 in range(0, N, 256):
        j1 = min(j0 + 256, N)
        Y = np.asarray(y[:, j0:j1], dtype=np.float64)
        Aj = np.asarray(A[:, j0:j1], dtype=np.float64)
        X = [np.ones_like(Y)] + [ops.delay(Aj, k) for k in regl]
        ok = np.isfinite(Y)
        for v in X[1:]:
            ok &= np.isfinite(v)
        Y = np.where(ok, Y, 0.0)
        X = [np.where(ok, v, 0.0) for v in X]
        M = np.empty((len(rows), j1 - j0, K, K))
        V = np.empty((len(rows), j1 - j0, K))
        for a_ in range(K):
            for b_ in range(a_, K):
                M[:, :, a_, b_] = M[:, :, b_, a_] = win(X[a_] * X[b_])
            V[:, :, a_] = win(X[a_] * Y)
        good = M[:, :, 0, 0] >= _PA60_MIN
        M[~good] = np.eye(K)
        V[~good] = 0.0
        try:
            sol = np.linalg.solve(M, V[..., None])[..., 0]
        except np.linalg.LinAlgError:
            sol = (np.linalg.pinv(M) @ V[..., None])[..., 0]
        sol[~good] = np.nan
        out[:, j0:j1] = sol[:, :, 2:]
    return out


def _pa60_shrink(p, c: Ctx, B: np.ndarray, rows: np.ndarray) -> np.ndarray:
    """B (refits, N, lags) shrunk halfway to the median over the U names of the same tier and
    sic2 at the refit row (at least 5; else the tier's median)."""
    dvm = ops.delay(ops.ts_mean(p.dv, 63, 40), 1)
    sic = c.sic
    out = np.full(B.shape, np.nan, dtype=np.float32)
    for i, r in enumerate(rows):
        u = p.primary[r] & np.isfinite(dvm[r])
        if u.sum() < 20:
            continue
        d = np.asarray(dvm[r], dtype=np.float64)
        thr = np.sort(d[u])[::-1][min(1000, u.sum()) - 1]
        tier = np.where(np.isfinite(d) & (d >= thr), 1, 0)
        g = sic[r].astype(np.int64)
        key = np.where(g >= 0, tier * 100 + g, -1)
        for j in range(B.shape[2]):
            v = B[i, :, j].astype(np.float64)
            pop = u & np.isfinite(v)
            if pop.sum() < 10:
                continue
            tm = np.array([np.median(v[pop & (tier == k)]) if (pop & (tier == k)).any()
                           else np.median(v[pop]) for k in (0, 1)])  # fmt: skip
            gm = np.full(200, np.nan)
            pk = pop & (key >= 0)
            ks, vs = key[pk], v[pk]
            o = np.lexsort((vs, ks))
            ks, vs = ks[o], vs[o]
            uk, lo, cnt = np.unique(ks, return_index=True, return_counts=True)
            med = 0.5 * (vs[lo + (cnt - 1) // 2] + vs[lo + cnt // 2])
            gm[uk[cnt >= 5]] = med[cnt >= 5]
            m_ = np.where(key >= 0, gm[np.clip(key, 0, None)], np.nan)
            m_ = np.where(np.isfinite(m_), m_, tm[tier])
            out[i, :, j] = 0.5 * v + 0.5 * m_
    return out


def _pa60_fit(p, c: Ctx, agg: str, lags: tuple[int, ...] = (2, 3, 4), snap1: bool = False,
              keep_b: bool = False, shrink: bool = True) -> dict:  # fmt: skip
    """{k: b_k A_{t+1-k}} at the score row t (float32), b_k shrunk and served from the last
    refit row <= t. The lag-1 piece needs ``snap1`` (A15_t: the full day t is not known at
    15:30). ``keep_b``: also the served b_k under ``b<k>``."""
    if 1 in lags and not snap1:
        raise ValueError("lag 1 reads the close of t: use the 15:30 aggregate (snap1)")
    T, N = p.ret.shape
    rows = _pa60_refits(T, lags)
    B = _pa60_ols(p, c, agg, lags)
    if shrink:
        B = _pa60_shrink(p, c, B, rows)
    ri = np.full(T, -1, dtype=np.int64)
    for i, r in enumerate(rows):
        ri[r : min(r + _PA60_EVERY, T)] = i
    srv = ri >= 0
    A = _pa60_A(p, c, agg)
    out = {}
    for j, k in enumerate(lags):
        bk = np.full((T, N), np.nan, dtype=np.float32)
        bk[srv] = B[ri[srv], :, j]
        Ak = _pa60_A(p, c, agg, True) if k == 1 else ops.delay(A, k - 1)
        out[k] = (bk * Ak).astype(np.float32)
        if keep_b:
            out[f"b{k}"] = bk
    return out


def _pa60_f(p, c: Ctx, agg: str, form: str = "base") -> np.ndarray:
    """(T, N) f_A at row t: ``base`` (lags 2-4), ``1530`` (lags 1-4, lag 1 at 15:30), ``l1``
    (the lag-1 piece of the 1530 fit alone)."""
    key = f"r2pa60_f_{agg}_{form}"
    if key not in c._cache:
        if form == "base":
            P = _pa60_fit(p, c, agg)
            c._cache[key] = (P[2] + P[3] + P[4]).astype(np.float32)
        else:
            P = _pa60_fit(p, c, agg, (1, 2, 3, 4), snap1=True)
            c._cache[f"r2pa60_f_{agg}_l1"] = P[1]
            c._cache[f"r2pa60_f_{agg}_1530"] = (P[1] + P[2] + P[3] + P[4]).astype(np.float32)
    return c._cache[key]


def _pa60_short(p, c: Ctx, agg: str) -> np.ndarray:
    """(T, N) (beta_5 - beta_1) x (A_{t-1} + A_{t-2} + A_{t-3}), betas through t - 1."""

    def f():
        A, y = _pa60_A(p, c, agg), _x(p, c)
        b5 = ops.ts_beta(ops.ts_sum(y, 5, 5), ops.ts_sum(A, 5, 5), _PA60_W, _PA60_MIN)
        b1 = ops.ts_beta(y, A, _PA60_W, _PA60_MIN)
        return ops.delay(b5 - b1, 1) * ops.delay(ops.ts_sum(A, 3, 3), 1)

    return c.get(f"r2pa60_short_{agg}", f)


def _pa60_sd(p, c: Ctx) -> np.ndarray:
    return c.get("r2pa60_sd", lambda: ops.delay(ops.ts_std(_x(p, c), 63, 40), 1))


def _pa60(p, c: Ctx, aggs: tuple[str, ...] = ("ind", "cl"), form: str = "base") -> np.ndarray:
    """The PA60 score: the sum over ``aggs`` of the forecast ``form`` (base / 1530 / l1 /
    short / sum3, the last the control with every b = 1) over sigma."""
    f = None
    for a in aggs:
        if form == "short":
            v = _pa60_short(p, c, a)
        elif form == "sum3":
            v = ops.delay(ops.ts_sum(_pa60_A(p, c, a), 3, 3), 1)
        else:
            v = _pa60_f(p, c, a, form)
        f = v if f is None else f + v
    with np.errstate(invalid="ignore", divide="ignore"):
        s = f / _pa60_sd(p, c)
    return _pa5_fin(p, c, s)


# ---- batch 1 (planned before any result, including 2 controls)


@alpha(_PA60, FAMILY, "PA60", "Dimson multi-lag catch-up: (f_ind + f_cl) / sd, f_A = sum over "
       "lags 2-4 of b_k x the aggregate's move of t-1, t-2, t-3 (industry and cluster, "
       "leave-one-out, net of market); b_k from a 252-session OLS refitted every 5 sessions, "
       "shrunk to the tier x sic2 median", horizon="1-5d")  # fmt: skip
def pa60_main(p, c):
    return _pa60(p, c)


@alpha(f"{_PA60}__mkt", FAMILY, "PA60", "PA60 (industry + cluster, lags 2-4) neutralised to "
       "market + style: keeps the industry-level catch-up bet", neutral="market+style",
       horizon="1-5d")  # fmt: skip
def pa60_mkt(p, c):
    return _pa60(p, c)


@alpha(f"{_PA60}__agg_ind_mkt", FAMILY, "PA60", "PA60 with the industry aggregate alone "
       "(lags 2-4 of the sic2 leave-one-out mean net of market), market + style",
       neutral="market+style", horizon="1-5d")  # fmt: skip
def pa60_agg_ind_mkt(p, c):
    return _pa60(p, c, ("ind",))


@alpha(f"{_PA60}__agg_cl", FAMILY, "PA60", "PA60 with the cluster aggregate alone (lags 2-4 of "
       "the leave-one-out cluster mean net of market)", horizon="1-5d")  # fmt: skip
def pa60_agg_cl(p, c):
    return _pa60(p, c, ("cl",))


@alpha(f"{_PA60}__agg_market", FAMILY, "PA60", "PA60 with the market aggregate alone (Dimson's "
       "form: lags 2-4 of the leave-one-out equal-weighted market)", horizon="1-5d")  # fmt: skip
def pa60_agg_market(p, c):
    return _pa60(p, c, ("market",))


@alpha(f"{_PA60}__agg_etf", FAMILY, "PA60", "PA60 with the stock's sector or industry ETF e*(i) "
       "net of market as the aggregate (lags 2-4)", horizon="1-5d")  # fmt: skip
def pa60_agg_etf(p, c):
    return _pa60(p, c, ("etf",))


@alpha(f"{_PA60}__1530", FAMILY, "PA60", "PA60 (industry + cluster) with lag 1 added: the fit "
       "on lags 1-4, and b_1 x the aggregate's return from the close of t-1 to 15:30 of t",
       horizon="1-5d")  # fmt: skip
def pa60_1530(p, c):
    return _pa60(p, c, form="1530")


@alpha(f"{_PA60}__1530_mkt", FAMILY, "PA60", "PA60 with the 15:30 lag 1 (industry + cluster), "
       "market + style", neutral="market+style", horizon="1-5d")  # fmt: skip
def pa60_1530_mkt(p, c):
    return _pa60(p, c, form="1530")


@alpha(f"{_PA60}__short", FAMILY, "PA60", "PA60's shortcut: (beta on 5-session sums - daily "
       "beta) x the aggregate's last 3 daily moves, industry + cluster", horizon="1-5d")  # fmt: skip
def pa60_short(p, c):
    return _pa60(p, c, form="short")


@alpha(f"{_PA60}__ctrl_l1_1530", FAMILY, "PA60", "Control: the 15:30 lag-1 term alone, b_1 x "
       "the aggregate's return from the close of t-1 to 15:30 of t (industry + cluster, b_1 "
       "from the lags 1-4 fit)", horizon="1-2d")  # fmt: skip
def pa60_ctrl_l1_1530(p, c):
    return _pa60(p, c, form="l1")


@alpha(f"{_PA60}__ctrl_sum3_mkt", FAMILY, "PA60", "Control: every b = 1, the industry and "
       "cluster aggregates' moves of t-1, t-2, t-3 summed, over sd; market + style",
       neutral="market+style", horizon="1-5d")  # fmt: skip
def pa60_ctrl_sum3_mkt(p, c):
    return _pa60(p, c, form="sum3")


# ---- batch 2 (post-hoc, after batch 1 and the doubt test in the report). Lags 2-4 carry
# nothing: their fitted b_k have medians near 0 and are positive for about half the names, and
# neither the b-weighted pieces nor the raw lagged aggregates predict t + 1 (all |t| < 2). The
# 15:30 lag-1 term alone (``__ctrl_l1_1530``) is the one strong expression. These split it by
# aggregate and neutralisation, and refit b_1 without lags 2-4 (``__l1fit_1530``).


def _pa60_l1fit(p, c: Ctx, agg: str) -> np.ndarray:
    """(T, N) b_1 A15_t with b_1 from the fit on (1, A_tau, A_tau-1) alone, shrunk."""
    key = f"r2pa60_f_{agg}_l1fit"
    if key not in c._cache:
        c._cache[key] = _pa60_fit(p, c, agg, (1,), snap1=True)[1]
    return c._cache[key]


def _pa60b(p, c: Ctx, aggs: tuple[str, ...] = ("ind", "cl"), form: str = "l1") -> np.ndarray:
    f = None
    for a in aggs:
        v = _pa60_l1fit(p, c, a) if form == "l1fit" else _pa60_f(p, c, a, form)
        f = v if f is None else f + v
    with np.errstate(invalid="ignore", divide="ignore"):
        s = f / _pa60_sd(p, c)
    return _pa5_fin(p, c, s)


@alpha(f"{_PA60}__ctrl_l1_1530_ind", FAMILY, "PA60", "Control: the 15:30 lag-1 term of the "
       "industry aggregate alone (b_1 from the lags 1-4 fit x the sic2 leave-one-out return "
       "net of market from the close of t-1 to 15:30 of t)", horizon="1-2d")  # fmt: skip
def pa60_ctrl_l1_1530_ind(p, c):
    return _pa60b(p, c, ("ind",))


@alpha(f"{_PA60}__ctrl_l1_1530_cl", FAMILY, "PA60", "Control: the 15:30 lag-1 term of the "
       "cluster aggregate alone", horizon="1-2d")  # fmt: skip
def pa60_ctrl_l1_1530_cl(p, c):
    return _pa60b(p, c, ("cl",))


@alpha(f"{_PA60}__ctrl_l1_1530_mkt", FAMILY, "PA60", "Control: the 15:30 lag-1 term (industry "
       "+ cluster), market + style", neutral="market+style", horizon="1-2d")  # fmt: skip
def pa60_ctrl_l1_1530_mkt(p, c):
    return _pa60b(p, c)


@alpha(f"{_PA60}__l1fit_1530", FAMILY, "PA60", "The 15:30 lag-1 term (industry + cluster) with "
       "b_1 from a fit on the same-day and lag-1 aggregate only (no lags 2-4)",
       horizon="1-2d")  # fmt: skip
def pa60_l1fit_1530(p, c):
    return _pa60b(p, c, form="l1fit")
