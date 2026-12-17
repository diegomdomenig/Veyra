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
        prices.scan()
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
