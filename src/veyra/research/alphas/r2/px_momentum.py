"""Round-2 alphas from the px_momentum catalogue (docs/alpha_research/ideas/px_momentum.md).

PM10 ``jump_mom``: drift after large firm-specific jumps (Jiang & Zhu 2017). A one-day residual
move beyond a multiple of the stock's own recent residual volatility marks an information
shock; investors with limited attention under-react, so the direction of recent jumps
continues for one to three months. Report: docs/alpha_research/reports/px_momentum/PM10.md.

Timing (decision 1): the score of session t uses full daily bars up to u = t - 1 only. Every
series below is built on rows s (data of session s) and the final score is delayed one row.
Nothing here needs the 15:30 snapshot.

Residual (catalogue notation): a[s] = leg[s] - beta[s-1] * mkt_leg[s], e[s] = a[s] - ind(a)[s],
with beta the 252-session beta on the equal-weighted market (``Ctx.beta``) known before s,
and ind() the 2-digit SIC mean over members. ``leg`` is the daily log return, its overnight
part or its open-to-close part.

Data hygiene: bars flagged ``suspect`` and bars within one session of a split (the 2026-12-16
audit found fake +-30-120% returns on some split days) are never counted as jumps; the
``__withsplit`` variant keeps the split days to measure how much that matters.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

_ID = "PM10"
_BASE = "r2_pm10_jump_mom"


# --------------------------------------------------------------------------- building blocks


def _leg_lr(p, c: Ctx, leg: str) -> np.ndarray:
    x = {"all": c.lr, "on": c.lr_on, "id": c.lr_id}[leg]
    return np.where(p.suspect, np.nan, x)


def _leg_mkt(p, c: Ctx, leg: str) -> np.ndarray:
    """Equal-weighted member log return of the leg, (T,)."""

    def f():
        x = _leg_lr(p, c, leg)
        held = p.member
        prev = np.zeros_like(held)
        prev[1:] = held[:-1]
        ok = prev & np.isfinite(x)
        n = ok.sum(axis=1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(n > 0, np.where(ok, x, 0.0).sum(axis=1) / n, np.nan)

    return c.get(f"pm10_mkt_{leg}", f)


def _resid(p, c: Ctx, leg: str) -> np.ndarray:
    """e[s]: the leg's log return after the market (own beta, known before s) and industry."""

    def f():
        x = _leg_lr(p, c, leg)
        beta = ops.delay(c.beta, 1)
        a = x - np.nan_to_num(beta, nan=1.0) * _leg_mkt(p, c, leg)[:, None]
        a = np.where(np.isfinite(x), a, np.nan)
        ind = c.group_mean(a)
        return a - np.where(np.isfinite(ind), ind, 0.0)

    return c.get(f"pm10_e_{leg}", f)


def _near_split(p) -> np.ndarray:
    """True on sessions s-1, s, s+1 around a split at s. Row s reads the split of s+1, which is
    public before the open of s+1; every use below sums rows up to u - 2 at most."""
    sp = np.nan_to_num(np.asarray(p.split, dtype=np.float64), nan=1.0) != 1.0
    out = sp.copy()
    out[1:] |= sp[:-1]
    out[:-1] |= sp[1:]
    return out


def _jumps(p, c: Ctx, leg: str = "all", thr: float = 3.0, split_ok: bool = False,
           firm_only: bool = False) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(J, e): the jump flag J[s] (|e[s]| > thr * sd of e over s-63..s-1) and the residual."""
    e = _resid(p, c, leg)
    s0 = ops.delay(ops.ts_std(e, 63, 40), 1)
    with np.errstate(invalid="ignore"):
        J = np.abs(e) > thr * s0
    J &= np.isfinite(e) & np.isfinite(s0)
    if not split_ok:
        J &= ~_near_split(p)
    if firm_only:
        # drop jumps on days the stock's whole industry moved by more than 2 of its sds
        ind = c.group_mean(_leg_lr(p, c, leg), f"pm10_ind_{leg}")
        ind_dev = ind - ops.ts_mean(ind, 252, 120)
        ind_sd = ops.delay(ops.ts_std(ind, 252, 120), 1)
        with np.errstate(invalid="ignore"):
            J &= ~(np.abs(ind_dev) > 2 * ind_sd)
    return J, e


def _finish(raw_u: np.ndarray, p, c: Ctx, leg: str) -> np.ndarray:
    """Scale by the residual volatility of the leg at u, then delay to the decision row t."""
    sig_e = ops.ts_std(_resid(p, c, leg), 252, 120)
    with np.errstate(invalid="ignore", divide="ignore"):
        s = raw_u / (sig_e * np.sqrt(3.0))
    s = np.where(np.isfinite(sig_e) & (sig_e > 0), s, np.nan)
    return ops.delay(s, 1)


def _window_sum(x: np.ndarray, window: int, skip: int = 2) -> np.ndarray:
    """At row u: sum of x over rows u - window + 1 ... u - skip (missing rows count as 0;
    NaN when fewer than 80% of the rows were observed)."""
    w = window - skip
    return ops.delay(ops.ts_sum(x, w, int(0.8 * w)), skip)


def _abn_volume(p, c: Ctx) -> np.ndarray:
    """dv[s] over the mean dv of s-63..s-1 (the jump day's own volume against its normal)."""
    return c.get(
        "pm10_abn_dv",
        lambda: p.dv / ops.delay(ops.ts_mean(np.where(p.dv > 0, p.dv, np.nan), 63, 40), 1),
    )


def jump_mom(p, c: Ctx, leg: str = "all", window: int = 63, thr: float = 3.0,
             split_ok: bool = False, firm_only: bool = False, form: str = "size",
             events_only: bool = False, skip: int = 2,
             vol: str | None = None) -> np.ndarray:  # fmt: skip
    """The PM10 score at row t (decided at 15:30 of t from bars up to t - 1).

    form: "size" sums the jump residuals; "sign" counts up jumps minus down jumps (robust to
    the size of a few extreme days); "decay" is an exponentially weighted sum of jump residuals
    with half-life window/3 (fresh shocks count most) instead of a box window.
    events_only: NaN (no position) where the window holds no jump.
    skip: sessions after u left out of the window (2: the day-after reversal; 21: the month).
    vol: "conf" keeps only jumps on at least 2x normal dollar volume (information shocks);
    "quiet" only jumps below that (liquidity or noise shocks)."""
    J, e = _jumps(p, c, leg, thr, split_ok, firm_only)
    if vol is not None:
        with np.errstate(invalid="ignore"):
            hi = _abn_volume(p, c) >= 2.0
        J = J & hi if vol == "conf" else J & ~hi
    obs = np.where(np.isfinite(e), 0.0, np.nan)  # 0 on observed days: counts coverage
    size = np.nan_to_num(e)
    jr = obs + J * (np.sign(size) if form == "sign" else size)
    if form == "decay":
        hl = window / 3.0
        lam = 0.5 ** (1.0 / hl)
        z = np.nan_to_num(jr)
        acc = np.zeros_like(z)
        acc[0] = z[0]
        for s in range(1, z.shape[0]):
            acc[s] = lam * acc[s - 1] + z[s]
        cov = ops.ts_sum(obs, 63, 50)  # require recent data
        raw_u = ops.delay(np.where(np.isfinite(cov), acc, np.nan), 2)
    else:
        raw_u = _window_sum(jr, window, skip)
    if events_only:
        n_j = _window_sum(np.where(np.isfinite(e), J.astype(np.float64), np.nan), window, skip)
        raw_u = np.where(n_j > 0, raw_u, np.nan)
    if form == "sign":
        return ops.delay(raw_u, 1)
    return _finish(raw_u, p, c, leg)


# --------------------------------------------------------------------------- registered alphas
# (name suffix, description, keyword arguments, scale)
_VARIANTS: list[tuple[str, str, dict, str]] = [
    ("", "Sum of 3-sigma residual jumps over t-63..t-3, over residual vol (main)", {}, "rank"),
    ("__on", "Overnight residual jumps only (the paper's strongest leg)", {"leg": "on"}, "rank"),
    ("__id", "Open-to-close residual jumps only (contrast to __on)", {"leg": "id"}, "rank"),
    ("__w21", "Jumps of the last month only (t-21..t-3)", {"window": 21}, "rank"),
    ("__w126", "Jumps of the last six months (t-126..t-3)", {"window": 126}, "rank"),
    ("__thr2p5", "Lower jump threshold: 2.5 sigma", {"thr": 2.5}, "rank"),
    ("__thr4", "Higher jump threshold: 4 sigma", {"thr": 4.0}, "rank"),
    ("__sign", "Count of up minus down jumps (size ignored)", {"form": "sign"}, "rank"),
    ("__decay", "Exponentially decayed jump sum, half-life 21 sessions", {"form": "decay"}, "rank"),
    ("__firm", "Drop jumps on days the industry itself moved >2 sd", {"firm_only": True}, "rank"),
    (
        "__events",
        "Only stocks with a jump in the window hold a position",
        {"events_only": True},
        "rank",
    ),
    (
        "__withsplit",
        "Main, but split-adjacent days may count as jumps (data check)",
        {"split_ok": True},
        "rank",
    ),
    # round 2, after the first batch: overnight jumps continue, open-to-close jumps reverse,
    # and the overnight IC is positive while its z-weighted portfolio is flat (extreme scores)
    (
        "__on_rank",
        "Overnight jumps, ranked instead of z-scored (damps extreme scores)",
        {"leg": "on"},
        "rank",
        "rank",
    ),
    (
        "__on_w126_rank",
        "Overnight jumps of the last six months, ranked",
        {"leg": "on", "window": 126},
        "rank",
        "rank",
    ),
    (
        "__on_minus_id_rank",
        "Overnight jump sum minus open-to-close jump sum, ranked",
        {"leg": "on_minus_id"},
        "rank",
        "rank",
    ),
    (
        "__on_volconf_rank",
        "Overnight jumps on at least 2x normal dollar volume, ranked",
        {"leg": "on", "vol": "conf"},
        "rank",
        "rank",
    ),
]


def _register(suffix: str, desc: str, kw: dict, scale: str, transform: str = "z") -> None:
    if kw.get("leg") == "on_minus_id":
        # the two legs' opposite drifts in one score: long overnight jumps, short the
        # direction of open-to-close jumps
        kw = {k: v for k, v in kw.items() if k != "leg"}

        @alpha(_BASE + suffix, "PM", _ID, desc, horizon="1-3m", scale=scale,
               transform=transform)  # fmt: skip
        def _both(p, c, kw=kw):
            return jump_mom(p, c, leg="on", **kw) - jump_mom(p, c, leg="id", **kw)

        return

    @alpha(_BASE + suffix, "PM", _ID, desc, horizon="1-3m", scale=scale, transform=transform)
    def _fn(p, c, kw=kw):
        return jump_mom(p, c, **kw)


for _v in _VARIANTS:
    _register(*_v)


# =========================================================================== PM1
# PM1 ``resid_mom_beta``: residual momentum with the stock's own beta removed (Blitz, Huij &
# Martens 2011). The firm-specific part of the past year's return continues; the market and
# industry part is a factor bet that reverses when the market turns (momentum crashes).
# Report: docs/alpha_research/reports/px_momentum/PM1.md.
#
# Timing: the catalogue writes T_x(a, b) at u = t - 1: the sum of x over u - a + 1 ... u - b
# over its own volatility. At row t that is a rolling window of a - b rows ending at row
# t - 1 - b, so every window statistic is delayed b + 1 rows. Residual series are built on
# rows s from data of s (and coefficients fitted through s - 1). Nothing of day t is read.

_PM1_ID = "PM1"
_PM1 = "r2_pm1_resid_mom_beta"
_PM1_BLOCK = 1000  # columns per block in the rolling two-regressor OLS (bounds memory)

# 2-digit SIC -> sector SPDR (crude on purpose; XLRE and XLC start too late to use)
_PM1_SPDRS = ("XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY")
_PM1_SIC_SPDR = {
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
    },  # fmt: skip
    **{s: "XLK" for s in (36, 48, 73)},
    **{s: "XLV" for s in (28, 38, 80)},
    49: "XLU",
    **{s: "XLF" for s in range(60, 68)},
}


def _pm1_window(x: np.ndarray, a: int = 252, b: int = 21, form: str = "t") -> np.ndarray:
    """Row t: R_x(a, b) (form "sum") or T_x(a, b) = R / (sd * sqrt(a - b)) (form "t") at
    u = t - 1. NaN unless 80% of the a - b sessions are finite."""
    w = a - b
    mp = int(0.8 * w)
    s = ops.delay(ops.ts_sum(x, w, mp), b + 1)
    if form == "sum":
        return s
    sd = ops.delay(ops.ts_std(x, w, mp), b + 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(sd > 0, s / (sd * np.sqrt(w)), np.nan)


def _pm1_ols2(y: np.ndarray, x1: np.ndarray, x2: np.ndarray, w: int = 252,
              mp: int = 120) -> np.ndarray:  # fmt: skip
    """Out-of-sample residual y[s] - b1 x1[s] - b2 x2[s], the slopes from an OLS with
    intercept over the w rows ending at s - 1 (the intercept is not removed: it is the
    stock's own drift, the part residual momentum wants to keep). x1, x2 broadcast to y."""
    x1 = np.broadcast_to(x1, y.shape)
    x2 = np.broadcast_to(x2, y.shape)
    out = np.full(y.shape, np.nan)
    rs = ops._rolling_sum
    for j0 in range(0, y.shape[1], _PM1_BLOCK):
        sl = slice(j0, j0 + _PM1_BLOCK)
        yy, a, b_ = y[:, sl], x1[:, sl], x2[:, sl]
        ok = np.isfinite(yy) & np.isfinite(a) & np.isfinite(b_)
        yv, av, bv = (np.where(ok, v, 0.0) for v in (yy, a, b_))
        n = rs(ok.astype(np.float64), w)
        with np.errstate(invalid="ignore", divide="ignore"):
            sa, sb, sy = rs(av, w) / n, rs(bv, w) / n, rs(yv, w) / n
            caa = rs(av * av, w) / n - sa * sa
            cbb = rs(bv * bv, w) / n - sb * sb
            cab = rs(av * bv, w) / n - sa * sb
            cay = rs(av * yv, w) / n - sa * sy
            cby = rs(bv * yv, w) / n - sb * sy
            det = caa * cbb - cab * cab
            b1 = (cbb * cay - cab * cby) / det
            b2 = (caa * cby - cab * cay) / det
        bad = (n < mp) | ~np.isfinite(b1) | ~np.isfinite(b2)
        b1[bad], b2[bad] = np.nan, np.nan
        out[:, sl] = yy - ops.delay(b1, 1) * a - ops.delay(b2, 1) * b_
    return out


def _pm1_ind_loo(p, c: Ctx, x: np.ndarray) -> np.ndarray:
    """Equal-weighted 2-digit-SIC mean of x over the other members; the market mean where the
    group has fewer than 5 other members."""
    sic, mem = c.sic, p.member
    out = np.empty(x.shape)
    for t in range(x.shape[0]):
        ok = mem[t] & np.isfinite(x[t]) & (sic[t] >= 0)
        g = sic[t, ok].astype(np.int64)
        s = np.bincount(g, weights=x[t, ok], minlength=100)
        n = np.bincount(g, minlength=100).astype(np.float64)
        gi = np.clip(sic[t].astype(np.int64), 0, None)
        si = np.where(ok, s[gi] - np.nan_to_num(x[t]), s[gi])
        ni = np.where(ok, n[gi] - 1, n[gi])
        mk = x[t, ok].mean() if ok.any() else np.nan
        with np.errstate(invalid="ignore", divide="ignore"):
            out[t] = np.where((sic[t] >= 0) & (ni >= 5), si / ni, mk)
    return out


def _pm1_etf_x(p, c: Ctx, style: bool = False) -> np.ndarray:
    """(T, 1 + 9) daily log total returns of SPY and the sector SPDRs (``_PM1_SPDRS``) on the
    panel's sessions, from the clean bars (row s = session s). Ctx key ``r2pm1_etf_x``.
    ``style``: (T, 3) of IWM, IWD, IWF instead (key ``r2pm1_etf_style``)."""

    def f():
        import polars as pl

        from veyra.clean import prices
        from veyra.research import snapshot

        tick = ("IWM", "IWD", "IWF") if style else ("SPY", *_PM1_SPDRS)
        ids = snapshot.etf_ids(tick)
        first = p.dates[0].astype("datetime64[D]").item()
        last = p.dates[-1].astype("datetime64[D]").item()
        sel = pl.Series([ids[k] for k in tick], dtype=pl.String).implode()
        bars = (
            prices.scan_research()
            .filter(pl.col("security_id").is_in(sel) & pl.col("date").is_between(first, last))
            .select("security_id", "date", "ret")
            .collect()
        )
        pos = {d: i for i, d in enumerate(p.dates.astype("datetime64[D]").tolist())}
        out = np.full((p.T, len(tick)), np.nan)
        for j, k in enumerate(tick):
            b = bars.filter(pl.col("security_id") == ids[k])
            rows = np.array([pos.get(d, -1) for d in b["date"].to_list()], dtype=np.int64)
            ok = rows >= 0
            r = b["ret"].cast(pl.Float64).fill_null(np.nan).to_numpy()
            with np.errstate(invalid="ignore"):
                out[rows[ok], j] = np.log1p(r[ok])
        return out

    return c.get("r2pm1_etf_style" if style else "r2pm1_etf_x", f)


def _pm1_olsk(y: np.ndarray, xs: list[np.ndarray], w: int = 252, mp: int = 150) -> np.ndarray:
    """``_pm1_ols2`` with any number of regressors (each broadcast to y)."""
    k = len(xs)
    xs = [np.broadcast_to(x, y.shape) for x in xs]
    out = np.full(y.shape, np.nan)
    rs = ops._rolling_sum
    for j0 in range(0, y.shape[1], _PM1_BLOCK // 2):
        sl = slice(j0, j0 + _PM1_BLOCK // 2)
        yy = y[:, sl]
        xb = [x[:, sl] for x in xs]
        ok = np.isfinite(yy)
        for x in xb:
            ok &= np.isfinite(x)
        n = rs(ok.astype(np.float64), w)
        with np.errstate(invalid="ignore", divide="ignore"):
            xv = [np.where(ok, x, 0.0) for x in xb]
            yv = np.where(ok, yy, 0.0)
            mx = [rs(x, w) / n for x in xv]
            my = rs(yv, w) / n
            A = np.empty((*yy.shape, k, k))
            bvec = np.empty((*yy.shape, k))
            for i in range(k):
                bvec[..., i] = rs(xv[i] * yv, w) / n - mx[i] * my
                for j in range(i, k):
                    A[..., i, j] = A[..., j, i] = rs(xv[i] * xv[j], w) / n - mx[i] * mx[j]
        good = (n >= mp) & np.isfinite(A).all(axis=(-1, -2)) & np.isfinite(bvec).all(axis=-1)
        A[~good] = np.eye(k)
        bvec[~good] = 0.0
        coef = np.linalg.solve(A, bvec[..., None])[..., 0]
        coef[~good] = np.nan
        coef = np.concatenate([np.full((1, *coef.shape[1:]), np.nan), coef[:-1]])  # through s-1
        fit = sum(coef[..., i] * xb[i] for i in range(k))
        out[:, sl] = yy - fit
        del A, bvec, coef
    return out


def _pm1_series(p, c: Ctx, base: str) -> np.ndarray:
    """The daily series whose window sum is the score (rows s, data of s)."""
    if base == "e":  # catalogue residual: own beta (known before s) x market, then industry
        return _resid(p, c, "all")
    if base == "e_on":  # the same residual on the overnight leg
        return _resid(p, c, "on")
    if base == "raw":  # plain log return (12-1 momentum benchmark)
        return _leg_lr(p, c, "all")

    def f():
        x = _leg_lr(p, c, "all")
        if base == "rel":  # industry-relative return (the old mom_resid benchmark)
            ind = c.group_mean(x, "r2pm1_ind_all")
            return x - np.where(np.isfinite(ind), ind, 0.0)
        if base == "a":  # own beta x market only, industry left in
            beta = np.nan_to_num(ops.delay(c.beta, 1), nan=1.0)
            a = x - beta * _leg_mkt(p, c, "all")[:, None]
            return np.where(np.isfinite(x), a, np.nan)
        if base == "fit":  # market and leave-one-out industry, both loadings fitted
            m = _leg_mkt(p, c, "all")[:, None]
            return _pm1_ols2(x, m, _pm1_ind_loo(p, c, x) - m)
        if base == "etf":  # SPY and the stock's sector SPDR, both loadings fitted
            ex = _pm1_etf_x(p, c)
            spy = ex[:, :1]
            col = np.full(100, -1, dtype=np.int64)
            for s, k in _PM1_SIC_SPDR.items():
                col[s] = 1 + _PM1_SPDRS.index(k)
            ci = col[np.clip(c.sic.astype(np.int64), 0, 99)]
            ci = np.where(c.sic >= 0, ci, -1)
            x2 = np.where(ci > 0, ex[np.arange(p.T)[:, None], np.clip(ci, 0, None)], np.nan)
            e2 = _pm1_ols2(x, spy, x2)
            # sectors without an SPDR: SPY alone
            b = ops.delay(ops.ts_beta(x, spy[:, 0], 252, 120), 1)
            e1 = x - b * spy
            return np.where(ci > 0, e2, e1)
        if base == "etf4":  # SPY, sector SPDR, size (IWM - SPY), value (IWD - IWF)
            ex, st = _pm1_etf_x(p, c), _pm1_etf_x(p, c, style=True)
            spy = ex[:, :1]
            col = np.full(100, -1, dtype=np.int64)
            for s, k in _PM1_SIC_SPDR.items():
                col[s] = 1 + _PM1_SPDRS.index(k)
            ci = col[np.clip(c.sic.astype(np.int64), 0, 99)]
            ci = np.where(c.sic >= 0, ci, -1)
            x2 = ex[np.arange(p.T)[:, None], np.clip(ci, 0, None)]
            # sectors without an SPDR: the equal-weighted market in its place
            x2 = np.where(ci > 0, x2, _leg_mkt(p, c, "all")[:, None])
            return _pm1_olsk(x, [spy, x2, st[:, :1] - spy, st[:, 1:2] - st[:, 2:3]])
        raise ValueError(base)

    return c.get(f"r2pm1_x_{base}", f)


def resid_mom_beta(p, c: Ctx, base: str = "e", a: int = 252, b: int = 21,
                   form: str = "t") -> np.ndarray:  # fmt: skip
    """The PM1 score at row t: T (or R) of the daily series ``base`` over u - a + 1 ... u - b."""
    return _pm1_window(_pm1_series(p, c, base), a, b, form)


def _pm1_r2(p, c: Ctx) -> np.ndarray:
    """Row t: R^2 of the stock's daily log return on market and industry over the 252 sessions
    through t - 1, as 1 - var(e) / var(lr) with e the catalogue residual."""

    def f():
        x = _leg_lr(p, c, "all")
        e = _resid(p, c, "all")
        e = np.where(np.isfinite(x), e, np.nan)
        x = np.where(np.isfinite(e), x, np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            r2 = 1.0 - (ops.ts_std(e, 252, 200) / ops.ts_std(x, 252, 200)) ** 2
        return ops.delay(r2, 1)

    return c.get("r2pm1_r2", f)


def _pm1_mask(p, c: Ctx, cond: str) -> np.ndarray:
    """Row t: the subset, from data through t - 1 (universe halves by cross-sectional rank)."""
    if cond in ("lowr2", "hir2"):
        rk = c.rank(_pm1_r2(p, c))
        return rk < 0 if cond == "lowr2" else rk >= 0
    rk = ops.delay(c.liq_rank(63), 1)  # 63-session mean dollar volume through t - 1
    return rk < 0 if cond == "small" else rk >= 0


def resid_mom_beta_gated(p, c: Ctx, cond: str, **kw) -> np.ndarray:
    return ops.gate(resid_mom_beta(p, c, **kw), _pm1_mask(p, c, cond))


def resid_mom_beta_xraw(p, c: Ctx) -> np.ndarray:
    """The main score with raw 12-1 momentum (the T-stat of the plain log return) regressed
    out across the universe each day: only what the residual adds to raw momentum."""
    y = resid_mom_beta(p, c)
    x = resid_mom_beta(p, c, base="raw")
    out = np.full(y.shape, np.nan)
    u = c.univ
    for t in range(y.shape[0]):
        ok = u[t] & np.isfinite(y[t]) & np.isfinite(x[t])
        if ok.sum() < 50:
            continue
        yy, xx = y[t, ok], x[t, ok]
        xc = xx - xx.mean()
        b = (xc @ (yy - yy.mean())) / (xc @ xc)
        out[t, ok] = yy - yy.mean() - b * xc
    return out


# (suffix, description, keyword arguments, transform[, decorator options])
_PM1_VARIANTS: list[tuple] = [
    ("", "T-stat of the beta+industry residual over t-252..t-22, z (catalogue main)", {}, "z"),
    ("__rank", "Main, ranked instead of z-scored", {}, "rank"),
    ("__w126", "T-stat of the residual over 6-1 months (t-126..t-22)", {"a": 126}, "z"),
    ("__skip5", "T-stat of the residual over t-252..t-6: one-week skip", {"b": 5}, "z"),
    ("__sum", "Unscaled residual sum over 12-1 months", {"form": "sum"}, "z"),
    ("__mkt", "Own beta x market removed, industry left in (12-1 T-stat)", {"base": "a"}, "z"),
    ("__fit", "Residual on market and loo industry, both loadings fitted", {"base": "fit"}, "z"),
    ("__etf", "Residual on SPY and the sector SPDR, loadings fitted", {"base": "etf"}, "z"),
    ("__on", "T-stat of the overnight-leg residual over 12-1 months", {"base": "e_on"}, "z"),
    ("__bench_raw", "Benchmark: T-stat of the raw log return, 12-1", {"base": "raw"}, "z"),
    (
        "__bench_rel",
        "Benchmark: T-stat of the industry-relative return, 12-1 (old mom_resid)",
        {"base": "rel"},
        "z",
    ),  # fmt: skip
    # planned with the first batch, evaluated second: lookback plateau, sizing, the
    # catalogue's predicted subsets (low R^2, bottom half) and their mirrors
    ("__w189", "T-stat of the residual over 9-1 months (t-189..t-22)", {"a": 189}, "z"),
    ("__w378", "T-stat of the residual over 18-1 months (t-378..t-22)", {"a": 378}, "z"),
    ("__vol", "Main, risk-equalised sizing (scale=vol)", {}, "z", {"scale": "vol"}),
    (
        "__lowr2",
        "Main, only the half with low R^2 on market+industry",
        {"cond": "lowr2"},
        "z",
        {"gated": True},
    ),  # fmt: skip
    (
        "__hir2",
        "Main, only the half with high R^2 on market+industry",
        {"cond": "hir2"},
        "z",
        {"gated": True},
    ),  # fmt: skip
    (
        "__small",
        "Main, only the less liquid half of the universe",
        {"cond": "small"},
        "z",
        {"gated": True},
    ),  # fmt: skip
    (
        "__large",
        "Main, only the more liquid half of the universe",
        {"cond": "large"},
        "z",
        {"gated": True},
    ),  # fmt: skip
    # after the first batch: under the styled neutralisation main and raw momentum P&L
    # correlate 0.99, so isolate the part of the residual score that raw momentum lacks
    ("__xraw", "Main with raw 12-1 momentum T-stat regressed out each day", {"xraw": True}, "z"),
    # __w126 beat 12-1 on the residual Sharpe; __on is the only P&L not ~0.99 like main
    ("__w84", "T-stat of the residual over 4-1 months (t-84..t-22)", {"a": 84}, "z"),
    (
        "__on_w126",
        "T-stat of the overnight-leg residual over 6-1 months",
        {"base": "e_on", "a": 126},
        "z",
    ),  # fmt: skip
    # main ~ raw momentum because market and sector components are small over 12 months;
    # remove the size and value themes as well
    (
        "__etf4",
        "Residual on SPY, sector SPDR, IWM-SPY and IWD-IWF, loadings fitted",
        {"base": "etf4"},
        "z",
    ),  # fmt: skip
]


def _pm1_register(suffix: str, desc: str, kw: dict, transform: str, opts: dict | None = None):
    fn = resid_mom_beta_gated if "cond" in kw else resid_mom_beta
    if kw.pop("xraw", False):
        fn = resid_mom_beta_xraw

    @alpha(_PM1 + suffix, "PM", _PM1_ID, desc, horizon="3-12m", transform=transform,
           **(opts or {}))  # fmt: skip
    def _fn(p, c, kw=kw, fn=fn):
        return fn(p, c, **kw)


for _v in _PM1_VARIANTS:
    _pm1_register(*_v)


# =========================================================================== PM2
# PM2 ``resid_mom_pca``: 12-month momentum of the out-of-sample PCA residual. Statistical
# factors catch themes that SIC codes and one beta miss (rates, growth vs value, crowded
# trades); the return left after them is closer to firm news, the part that drifts.
# Report: docs/alpha_research/reports/px_momentum/PM2.md.
#
# Residual (catalogue construction): every ``step`` sessions, at refit row r, take the members
# (one line per company) with at least 240 of the last 252 log returns, standardise each by its
# own mean and sd over those sessions, and take the top K eigenvectors of their correlation
# matrix (from the W x W Gram matrix: memory-light). Eigenportfolio k holds v_k[i] / sd[i];
# its return is a factor. Loadings: OLS of each stock's log return on a constant and the K
# factor returns over the same sessions (any stock with 200 returns, members or not, so new
# members have a history). For rows s = r + 1 ... r + step the residual is
# e_pca[s] = lr[s] - sum_k loading_k * f_k[s], with the eigenportfolio weights and loadings
# fixed at r (out of sample; the intercept is kept: it is the stock's own drift).
# Timing: rows s use data of s and a fit through s - 1; the score at t reads the window
# u - 251 ... u - 21 with u = t - 1 (``_pm1_window``). Nothing of day t is read.

_PM2_ID = "PM2"
_PM2 = "r2_pm2_resid_mom_pca"


def _pm2_fits(p, c: Ctx, k: int, w: int, step: int):
    """Yield (r, s1, x, fit, lod, Q, F, coef) for each refit row r: rows r + 1 ... s1 - 1 use
    it. ``fit``: columns the PCA is built on; ``lod``: columns with loadings; ``Q`` (k, n_fit)
    eigenportfolio weights; ``F`` (w, k) in-window factor returns (rows r - w + 1 ... r);
    ``coef`` (n_lod, 1 + k) the OLS constant and loadings."""
    x = _leg_lr(p, c, "all")
    T = x.shape[0]
    # the score needs 231 residual rows before the first evaluated row, plus the warm-up
    r0 = max(w - 1, c.start_row - 300)
    for r in range(r0, T - 1, step):
        blk = x[r - w + 1 : r + 1]
        fin = np.isfinite(blk)
        nobs = fin.sum(axis=0)
        fit = np.flatnonzero((nobs >= int(round(w * 240 / 252))) & p.member[r] & p.primary[r])
        lod = np.flatnonzero(nobs >= int(round(w * 200 / 252)))
        if len(fit) < k + 20:
            continue
        R = blk[:, fit]
        Rz = np.where(fin[:, fit], R, 0.0)
        n_i = nobs[fit]
        mu = Rz.sum(axis=0) / n_i
        sd = np.sqrt(np.where(fin[:, fit], (R - mu) ** 2, 0.0).sum(axis=0) / (n_i - 1))
        sd = np.where(sd > 0, sd, np.inf)
        Y = np.where(fin[:, fit], (R - mu) / sd, 0.0)
        # top-k eigenvectors of Y'Y (n x n) from the w x w Gram matrix Y Y'
        ev, U = np.linalg.eigh(Y @ Y.T)
        top = np.argsort(ev)[::-1][:k]
        top = top[ev[top] > 1e-10]
        V = (U[:, top].T @ Y) / np.sqrt(ev[top])[:, None]  # (k, n_fit), unit rows
        Q = V / sd  # eigenportfolio weights
        F = Rz @ Q.T  # (w, k) in-window factor returns
        # per-stock OLS on [1, F] over the stock's own observed rows
        X = np.column_stack([np.ones(w), F])
        kk = X.shape[1]
        mL = fin[:, lod].astype(np.float64)
        yz = np.where(fin[:, lod], blk[:, lod], 0.0)
        XX = (X[:, :, None] * X[:, None, :]).reshape(w, kk * kk)
        A = (mL.T @ XX).reshape(len(lod), kk, kk)
        bv = yz.T @ X  # (n_lod, kk)
        A += 1e-12 * np.eye(kk)  # never singular (every stock has 200+ rows)
        coef = np.linalg.solve(A, bv[..., None])[..., 0]
        del Y, U, V, XX, A, yz, mL
        yield r, min(r + 1 + step, T), x, fit, lod, Q, F, coef


def _pm2_resid(p, c: Ctx, k: int = 15, w: int = 252, step: int = 21) -> np.ndarray:
    """(T, N) stitched out-of-sample PCA residual of the log return (rows s, data of s).
    Ctx key ``r2pm2_e_k{k}_w{w}_s{step}``."""

    def f():
        out = np.full((p.T, p.N), np.nan)
        for r, s1, x, fit, lod, Q, _F, coef in _pm2_fits(p, c, k, w, step):
            Fo = np.nan_to_num(x[r + 1 : s1, fit]) @ Q.T  # (<= step, k) out-of-sample factors
            out[r + 1 : s1, lod] = x[r + 1 : s1, lod] - Fo @ coef[:, 1:].T
        return out

    return c.get(f"r2pm2_e_k{k}_w{w}_s{step}", f)


def _pm2_fmom(p, c: Ctx, k: int = 15, w: int = 252, step: int = 21, b: int = 21) -> np.ndarray:
    """Row t: factor momentum through today's loadings. At the last refit r <= t - 1, the
    in-window fitted factor part loading . F over rows r - w + 1 ... r - b, in T-stat form
    (its sum over its sd x sqrt(n)). Held for the ``step`` rows after r."""

    def f():
        out = np.full((p.T, p.N), np.nan)
        for r, s1, _x, _fit, lod, _Q, F, coef in _pm2_fits(p, c, k, w, step):
            C = F[: w - b] @ coef[:, 1:].T  # (w - b, n_lod) fitted factor part
            sd = C.std(axis=0, ddof=1)
            with np.errstate(invalid="ignore", divide="ignore"):
                t = np.where(sd > 0, C.sum(axis=0) / (sd * np.sqrt(w - b)), np.nan)
            out[r + 1 : s1, lod] = t
        return out

    return c.get(f"r2pm2_fmom_k{k}_w{w}_s{step}_b{b}", f)


def _pm2_series(p, c: Ctx, base: str, k: int, w: int) -> np.ndarray:
    e = _pm2_resid(p, c, k, w)
    if base == "e":
        return e
    if base == "e_ind":  # PCA residual minus its 2-digit SIC mean
        return c.get(
            f"r2pm2_eind_k{k}_w{w}",
            lambda: e - np.nan_to_num(c.group_mean(e)),
        )
    if base == "common":  # the factor part lr - e_pca: momentum of the stock's PCA themes
        return c.get(f"r2pm2_com_k{k}_w{w}", lambda: _leg_lr(p, c, "all") - e)
    raise ValueError(base)


def resid_mom_pca(p, c: Ctx, base: str = "e", k: int = 15, w: int = 252, a: int = 252,
                  b: int = 21, form: str = "t") -> np.ndarray:  # fmt: skip
    """The PM2 score at row t: T (or R) of the PCA-residual series over u - a + 1 ... u - b
    (``base`` "fmom": ``_pm2_fmom`` instead, with skip b)."""
    if base == "fmom":
        return _pm2_fmom(p, c, k, w, b=b)
    return _pm1_window(_pm2_series(p, c, base, k, w), a, b, form)


def _pm2_xs(y: np.ndarray, xs: list[np.ndarray], mask: np.ndarray) -> np.ndarray:
    """Per-row cross-sectional OLS residual of y on xs (with intercept), names in mask."""
    out = np.full(y.shape, np.nan)
    for t in range(y.shape[0]):
        m = mask[t] & np.isfinite(y[t])
        for x in xs:
            m &= np.isfinite(x[t])
        if m.sum() < 50:
            continue
        A = np.column_stack([np.ones(m.sum())] + [x[t, m] for x in xs])
        coef, *_ = np.linalg.lstsq(A, y[t, m], rcond=None)
        out[t, m] = y[t, m] - A @ coef
    return out


def resid_mom_pca_x(p, c: Ctx, ctrl: str, **kw) -> np.ndarray:
    """PM2 score with a control regressed out across the universe each day: "raw" the raw
    12-1 log-return T-stat (PM1's benchmark), "pm1" the PM1 main score."""
    y = resid_mom_pca(p, c, **kw)
    if ctrl == "raw":
        xs = [resid_mom_beta(p, c, base="raw")]
    elif ctrl == "pm1":
        xs = [resid_mom_beta(p, c)]
    elif ctrl == "both":
        xs = [resid_mom_beta(p, c, base="raw"), resid_mom_beta(p, c)]
    elif ctrl == "pm2":
        xs = [resid_mom_pca(p, c)]
    else:
        raise ValueError(ctrl)
    return _pm2_xs(y, xs, c.univ)


def resid_mom_pca_blend(p, c: Ctx, k: int = 5, **kw) -> np.ndarray:
    """Equal blend of the winsorised cross-sectional z-scores of the residual side and the
    factor side (both 12-1 T-stats, same K): residual momentum plus PCA factor momentum."""
    u = c.univ
    zs = []
    for base in ("e", "common"):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)  # warm-up rows without a score
            v = ops.cs_winsorize(resid_mom_pca(p, c, base=base, k=k, **kw), 0.01, u)
            zs.append(ops.cs_zscore(v, u, 3.0))
    return zs[0] + zs[1]


def resid_mom_pca_gated(p, c: Ctx, cond: str, **kw) -> np.ndarray:
    return ops.gate(resid_mom_pca(p, c, **kw), _pm1_mask(p, c, cond))


# (suffix, description, keyword arguments, transform[, decorator options])
_PM2_VARIANTS: list[tuple] = [
    ("", "T-stat of the OOS 15-factor PCA residual over t-252..t-22, z (catalogue main)", {}, "z"),
    ("__k5", "Main with 5 PCA factors", {"k": 5}, "z"),
    ("__k30", "Main with 30 PCA factors", {"k": 30}, "z"),
    ("__w126", "T-stat of the PCA residual over 6-1 months (t-126..t-22)", {"a": 126}, "z"),
    ("__ind", "PCA residual minus its industry mean, 12-1 T-stat", {"base": "e_ind"}, "z"),
    ("__sum", "Unscaled PCA-residual sum over 12-1 months", {"form": "sum"}, "z"),
    (
        "__common",
        "T-stat of the PCA factor part (lr - residual), 12-1: the other side of the split",
        {"base": "common"},
        "z",
    ),  # fmt: skip
    ("__xraw", "Main with raw 12-1 momentum T-stat regressed out each day", {"ctrl": "raw"}, "z"),
    ("__xpm1", "Main with the PM1 main score regressed out each day", {"ctrl": "pm1"}, "z"),
    (
        "__small",
        "Main, only the less liquid half of the universe",
        {"cond": "small"},
        "z",
        {"gated": True},
    ),  # fmt: skip
    (
        "__large",
        "Main, only the more liquid half of the universe",
        {"cond": "large"},
        "z",
        {"gated": True},
    ),  # fmt: skip
]


# after batch 1: the residual side is worse than PM1 and its increment over raw momentum
# loses; the factor side (__common) carries a separate, positive edge. Map it: K, lookback,
# the last month, current loadings x past factor returns, and what is left after raw momentum
_PM2_VARIANTS += [
    ("__k1", "Main with 1 PCA factor (bridge to PM1: market only)", {"k": 1}, "z"),
    ("__common_k5", "PCA factor part (lr - residual), 12-1 T-stat, 5 factors", {"base": "common", "k": 5}, "z"),
    ("__common_k30", "PCA factor part, 12-1 T-stat, 30 factors", {"base": "common", "k": 30}, "z"),
    ("__common_w126", "PCA factor part, 6-1 T-stat", {"base": "common", "a": 126}, "z"),
    ("__common_m1", "PCA factor part over the last month (t-21..t-1) T-stat", {"base": "common", "a": 21, "b": 0}, "z"),
    (
        "__fmom",
        "Loadings at the last refit x in-window factor returns over 12-1, T-stat (factor momentum)",
        {"base": "fmom"},
        "z",
    ),
    (
        "__common_xraw",
        "PCA factor part 12-1 with raw 12-1 momentum T-stat regressed out each day",
        {"base": "common", "ctrl": "raw"},
        "z",
    ),
]  # fmt: skip


# after batch 2: the factor side plateaus over K (5 best) and 6-12 months and keeps a
# residual Sharpe of 0.36 after raw momentum is regressed out; in-sample loadings x factor
# returns (__fmom) fall back to raw momentum. Check its form, size halves, and a blend with
# the residual side (P&L correlation 0.3, opposite in Jan-Feb 2021)
_PM2_VARIANTS += [
    ("__common_k10", "PCA factor part, 12-1 T-stat, 10 factors", {"base": "common", "k": 10}, "z"),
    ("__common_k5_sum", "PCA factor part, 12-1 unscaled sum, 5 factors", {"base": "common", "k": 5, "form": "sum"}, "z"),
    ("__blend_k5", "z(residual side) + z(factor side), 12-1 T-stats, 5 factors", {"blend": True, "k": 5}, "z"),
    (
        "__common_k5_small",
        "PCA factor part (5 factors), only the less liquid half",
        {"cond": "small", "base": "common", "k": 5},
        "z",
        {"gated": True},
    ),
    (
        "__common_k5_large",
        "PCA factor part (5 factors), only the more liquid half",
        {"cond": "large", "base": "common", "k": 5},
        "z",
        {"gated": True},
    ),
]  # fmt: skip


def _pm2_register(suffix: str, desc: str, kw: dict, transform: str, opts: dict | None = None):
    fn = resid_mom_pca
    if "cond" in kw:
        fn = resid_mom_pca_gated
    elif "ctrl" in kw:
        fn = resid_mom_pca_x
    elif kw.pop("blend", False):
        fn = resid_mom_pca_blend

    @alpha(_PM2 + suffix, "PM", _PM2_ID, desc, horizon="3-12m", transform=transform,
           **(opts or {}))  # fmt: skip
    def _fn(p, c, kw=kw, fn=fn):
        return fn(p, c, **kw)


for _v in _PM2_VARIANTS:
    _pm2_register(*_v)


# =========================================================================== PM6
# PM6 ``id_mom_term``: intraday-return momentum, industry-relative (adapted from Lou, Polk &
# Skouras 2019). Institutions trade in the session, so their information is in the
# open-to-close return; the overnight return carries retail noise from the open. The intraday
# part of the past year's return should continue. Report:
# docs/alpha_research/reports/px_momentum/PM6.md.
#
# Series (rows s, data of s): x = lr_id - ind(lr_id), with lr_id the open-to-close log return
# (suspect bars removed) and ind() the 2-digit SIC mean over the members of that session with
# data (at least 5; otherwise the member mean, as the catalogue says). Score at row t:
# T_x(a, b) at u = t - 1 (``_pm1_window``): every window ends at t - 1 - b, so nothing of day t
# is read, not even the 15:30 snapshot.

_PM6_ID = "PM6"
_PM6 = "r2_pm6_id_mom_term"


def _pm6_ind(p, c: Ctx, x: np.ndarray) -> np.ndarray:
    """2-digit SIC mean of x over the members with data that session (at least 5), else the
    member mean; NaN where the stock has no x."""
    sic, mem = c.sic, p.member
    out = np.full(x.shape, np.nan, dtype=x.dtype)
    for t in range(x.shape[0]):
        ok = mem[t] & np.isfinite(x[t]) & (sic[t] >= 0)
        if ok.sum() < 5:
            continue
        g = sic[t, ok].astype(np.int64)
        s = np.bincount(g, weights=x[t, ok], minlength=100)
        n = np.bincount(g, minlength=100)
        mk = s.sum() / n.sum()
        with np.errstate(invalid="ignore", divide="ignore"):
            m = np.where(n >= 5, s / np.maximum(n, 1), mk)
        gi = np.clip(sic[t].astype(np.int64), 0, None)
        out[t] = np.where(sic[t] >= 0, m[gi], mk)
    return np.where(np.isfinite(x), out, np.nan).astype(x.dtype)


def _pm6_series(p, c: Ctx, base: str) -> np.ndarray:
    """The daily series (rows s, data of s) whose window statistic is the score."""
    if base == "raw":  # plain open-to-close log return (the old mom_id_12m input)
        return _leg_lr(p, c, "id")
    if base == "e":  # catalogue (e): own beta x market open-to-close return, then industry
        return _resid(p, c, "id")
    if base == "tot":  # plain total log return (12-1 momentum, for the control)
        return _leg_lr(p, c, "all")

    def f():
        if base in ("rel", "rel_clip", "rel_dvw"):
            x = _leg_lr(p, c, "id")
            x = x - c.get("r2pm6_ind_id", lambda: _pm6_ind(p, c, x))
            if base == "rel_clip":  # winsorise each day at 3 sd of the 252 sessions before it
                sd = ops.delay(ops.ts_std(x, 252, 120), 1)
                x = np.where(np.isfinite(sd), np.clip(x, -3 * sd, 3 * sd), np.nan)
            if base == "rel_dvw":  # weight each day by its dollar volume against the 63 before
                dv = np.where(p.dv > 0, p.dv, np.nan)
                rel = dv / ops.delay(ops.ts_mean(dv, 63, 40), 1)
                x = x * np.clip(np.nan_to_num(rel, nan=1.0), 0.0, 5.0).astype(x.dtype)
            return x
        if base in ("on_rel", "tot_rel"):  # the overnight or full-day leg, industry-relative
            leg = "on" if base == "on_rel" else "all"
            x = _leg_lr(p, c, leg)
            return x - c.get(f"r2pm6_ind_{leg}", lambda: _pm6_ind(p, c, x))
        raise ValueError(base)

    return c.get(f"r2pm6_x_{base}", f)


def _pm6_sign(x: np.ndarray, a: int, b: int) -> np.ndarray:
    """Row t: mean of sign(x) over u - a + 1 ... u - b (share of up days minus down days)."""
    w = a - b
    mp = int(0.8 * w)
    sg = np.sign(x)
    n = ops.ts_sum(np.isfinite(x).astype(x.dtype), w, mp)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = ops.ts_sum(sg, w, mp) / n
    return ops.delay(m, b + 1)


def id_mom_term(p, c: Ctx, base: str = "rel", a: int = 252, b: int = 21,
                form: str = "t") -> np.ndarray:  # fmt: skip
    """The PM6 score at row t: T (form "t"), R ("sum") or the up/down-day balance ("sign") of
    the daily series ``base`` over u - a + 1 ... u - b."""
    x = _pm6_series(p, c, base)
    if form == "sign":
        return _pm6_sign(x, a, b)
    return _pm1_window(x, a, b, form)


def _pm6_xs(p, c: Ctx, y: np.ndarray, xs: list[np.ndarray]) -> np.ndarray:
    """y with the controls xs regressed out across the universe each day (OLS with an
    intercept, float64 inside; rows with fewer than 20 names are NaN)."""
    out = np.full(y.shape, np.nan, dtype=y.dtype)
    u = c.univ
    for t in range(y.shape[0]):
        ok = u[t] & np.isfinite(y[t])
        for x in xs:
            ok &= np.isfinite(x[t])
        if ok.sum() < 20:
            continue
        yy = y[t, ok].astype(np.float64)
        X = np.column_stack([np.ones(ok.sum())] + [x[t, ok].astype(np.float64) for x in xs])
        coef, *_ = np.linalg.lstsq(X, yy, rcond=None)
        out[t, ok] = yy - X @ coef
    return out


def id_mom_term_x(p, c: Ctx, ctrl: str | tuple = "tot", ca: int = 252, **kw) -> np.ndarray:
    """The score with the 12-1 T-stat of ``ctrl`` (the total log return by default: plain
    momentum) regressed out each day: what intraday momentum adds. A tuple of "base:form"
    strings regresses out several statistics at once; ``ca`` is their window start (a)."""
    y = id_mom_term(p, c, **kw)
    ctrls = [ctrl + ":t"] if isinstance(ctrl, str) else list(ctrl)
    xs = []
    for s in ctrls:
        base, form = s.split(":")
        xs.append(id_mom_term(p, c, base=base, form=form, a=ca))
    return _pm6_xs(p, c, y, xs)


def id_mom_term_gated(p, c: Ctx, cond: str, **kw) -> np.ndarray:
    return ops.gate(id_mom_term(p, c, **kw), _pm1_mask(p, c, cond))


def id_mom_term_avg(p, c: Ctx, avg: int = 63, **kw) -> np.ndarray:
    """The score averaged over its last ``avg`` rows (a slower book than the evaluator's
    longest half-life, 60)."""
    return ops.ts_mean(id_mom_term(p, c, **kw), avg, int(0.6 * avg))


# (suffix, description, keyword arguments, transform[, decorator options])
_PM6_VARIANTS: list[tuple] = [
    ("", "T-stat of the industry-relative open-to-close return over t-252..t-22, z (catalogue main)", {}, "z"),
    ("__w126", "T-stat of the industry-relative intraday return over 6-1 months", {"a": 126}, "z"),
    ("__m12_7", "T-stat of the industry-relative intraday return over months 12-7", {"b": 126}, "z"),
    ("__bench_old", "Benchmark: raw 12-1 sum of intraday log returns, ranked (old mom_id_12m)", {"base": "raw", "form": "sum"}, "rank"),
    ("__raw", "T-stat of the raw intraday return, 12-1 (is industry-relative better?)", {"base": "raw"}, "z"),
    ("__beta", "T-stat of the beta- and industry-adjusted intraday return, 12-1", {"base": "e"}, "z"),
    ("__sum", "Unscaled industry-relative intraday sum, 12-1 (is the vol scaling what matters?)", {"form": "sum"}, "z"),
    ("__clip", "T-stat of the industry-relative intraday return winsorised daily at 3 sd, 12-1", {"base": "rel_clip"}, "z"),
    ("__sign", "Share of up minus down industry-relative intraday days, 12-1", {"form": "sign"}, "z"),
    ("__xmom", "Main with the total-return 12-1 T-stat regressed out each day", {"ctrl": "tot"}, "z"),
    ("__large", "Main, only the more liquid half of the universe", {"cond": "large"}, "z", {"gated": True}),
    ("__small", "Main, only the less liquid half of the universe", {"cond": "small"}, "z", {"gated": True}),
]  # fmt: skip

# after batch 1: every form is ~0.55 styled with P&L correlation ~0.86 to momentum, yet keeps a
# residual Sharpe ~0.5; __xmom (total momentum regressed out) is best styled but loses in
# 2019-21 and plain, so split intraday continuation from overnight reversal, benchmark both
# legs, map the lookback and skip (h60 best everywhere: try a slower book too)
_PM6_VARIANTS += [
    ("__bench_tot", "Benchmark: T-stat of the industry-relative total return, 12-1", {"base": "tot_rel"}, "z"),
    ("__bench_on", "Benchmark: T-stat of the industry-relative overnight return, 12-1", {"base": "on_rel"}, "z"),
    ("__xon", "Main with the industry-relative overnight 12-1 T-stat regressed out each day", {"ctrl": "on_rel"}, "z"),
    ("__sign_xmom", "Up/down-day balance (__sign) with the total-return 12-1 T-stat regressed out", {"ctrl": "tot", "form": "sign"}, "z"),
    ("__w189", "T-stat of the industry-relative intraday return over 9-1 months", {"a": 189}, "z"),
    ("__w378", "T-stat of the industry-relative intraday return over 18-1 months", {"a": 378}, "z"),
    ("__skip5", "T-stat of the industry-relative intraday return over t-252..t-6", {"b": 5}, "z"),
    ("__skip42", "T-stat of the industry-relative intraday return over t-252..t-43", {"b": 42}, "z"),
    ("__dvw", "Main on intraday returns weighted by relative dollar volume (capped at 5x)", {"base": "rel_dvw"}, "z"),
    ("__avg63", "Main averaged over its last 63 sessions (slower than h60)", {"avg": 63}, "z"),
]  # fmt: skip

# after batch 2: intraday beats total momentum (residual 0.50 vs -0.07) because the overnight
# leg carries momentum risk without its premium; the up/down-day balance with momentum out
# (__sign_xmom) has IC t 8.3 and a residual Sharpe 0.70. Is the consistency intraday-specific
# or the general frog-in-the-pan effect? Benchmark it on the other legs, take the total-return
# balance out too, and map its lookback
_PM6_VARIANTS += [
    ("__bench_sign_tot", "Benchmark: up/down-day balance of the industry-relative total return, 12-1", {"base": "tot_rel", "form": "sign"}, "z"),
    ("__bench_sign_on", "Benchmark: up/down-day balance of the industry-relative overnight return, 12-1", {"base": "on_rel", "form": "sign"}, "z"),
    ("__sign_tot_xmom", "Total-return up/down-day balance with the total 12-1 T-stat regressed out", {"base": "tot_rel", "form": "sign", "ctrl": "tot"}, "z"),
    ("__sign_xboth", "Intraday up/down-day balance with total 12-1 T-stat and total-return balance regressed out", {"form": "sign", "ctrl": ("tot:t", "tot_rel:sign")}, "z"),
    ("__sign_w126", "Up/down-day balance of the industry-relative intraday return, 6-1", {"form": "sign", "a": 126}, "z"),
    ("__sign_w378", "Up/down-day balance of the industry-relative intraday return, 18-1", {"form": "sign", "a": 378}, "z"),
]  # fmt: skip

# after batch 3: the intraday balance beats the total-return one (0.73 vs 0.48 with momentum
# out); lookback plateau of the pick, __sign_xmom
_PM6_VARIANTS += [
    ("__sign_xmom_w126", "__sign_xmom over 6-1 months (balance and control both 6-1)", {"form": "sign", "a": 126, "ctrl": ("tot:t",), "ca": 126}, "z"),
    ("__sign_xmom_w378", "__sign_xmom over 18-1 months (balance and control both 18-1)", {"form": "sign", "a": 378, "ctrl": ("tot:t",), "ca": 378}, "z"),
]  # fmt: skip


def _pm6_register(suffix: str, desc: str, kw: dict, transform: str, opts: dict | None = None):
    fn = id_mom_term
    if "cond" in kw:
        fn = id_mom_term_gated
    elif "ctrl" in kw:
        fn = id_mom_term_x
    elif "avg" in kw:
        fn = id_mom_term_avg

    @alpha(_PM6 + suffix, "PM", _PM6_ID, desc, horizon="3-12m", transform=transform,
           **(opts or {}))  # fmt: skip
    def _fn(p, c, kw=kw, fn=fn):
        return fn(p, c, **kw)


for _v in _PM6_VARIANTS:
    _pm6_register(*_v)


# =========================================================================== PM7
# PM7 ``tug_resid_z``: intraday strength against overnight strength, each on its own scale
# (adapted from Lou, Polk & Skouras 2019 and the old ``tug_12m``). Gains made overnight come
# from attention-driven buyers at the open and fade; gains made in the session come from
# institutional accumulation and continue. Report: docs/alpha_research/reports/px_momentum/PM7.md.
#
# Legs (rows s, data of s; PM6's ``_pm6_series``): xi = lr_id - ind(lr_id), xo = lr_on -
# ind(lr_on), industry = 2-digit SIC mean over the members with data (at least 5, else the
# member mean). Zi = T_xi(a, b), Zo = T_xo(a, b) at u = t - 1 (``_pm1_window``: every window ends
# at t - 1 - b). Score = rk(Zi) - rk(Zo) over the universe of t. Nothing of day t is read.

_PM7_ID = "PM7"
_PM7 = "r2_pm7_tug_resid_z"


def _pm7_leg(p, c: Ctx, leg: str, a: int, b: int, form: str) -> np.ndarray:
    """Row t: the window statistic of the industry-relative leg ("id" or "on"; "id_raw" and
    "on_raw" without the industry step)."""
    if leg.endswith("_raw"):
        x = _leg_lr(p, c, leg[:-4])
        return _pm6_sign(x, a, b) if form == "sign" else _pm1_window(x, a, b, form)
    return id_mom_term(p, c, base="rel" if leg == "id" else "on_rel", a=a, b=b, form=form)


def tug_resid_z(p, c: Ctx, a: int = 252, b: int = 21, form: str = "t", wi: float = 1.0,
                wo: float = 1.0, raw: bool = False) -> np.ndarray:  # fmt: skip
    """The PM7 score at row t: wi * rk(Zi) - wo * rk(Zo) (a leg with weight 0 is not read).
    ``form``: "t" (T-stat), "sum" (unscaled) or "sign" (up/down-day balance)."""
    sfx = "_raw" if raw else ""
    out = None
    if wi:
        out = wi * c.rank(_pm7_leg(p, c, "id" + sfx, a, b, form))
    if wo:
        on = -wo * c.rank(_pm7_leg(p, c, "on" + sfx, a, b, form))
        out = on if out is None else out + on
    return out


def tug_diff(p, c: Ctx, a: int = 252, b: int = 21) -> np.ndarray:
    """T-stat of the daily industry-relative tug d = xi - xo (one series, its own scale)."""
    d = _pm6_series(p, c, "rel") - _pm6_series(p, c, "on_rel")
    return _pm1_window(d, a, b)


def tug_x(p, c: Ctx, ctrl: str = "tot", **kw) -> np.ndarray:
    """The score with the 12-1 T-stat of the total log return (plain momentum) regressed out
    across the universe each day (as PM6's ``__xmom``)."""
    return _pm6_xs(p, c, tug_resid_z(p, c, **kw), [id_mom_term(p, c, base=ctrl)])


def _pm7_mask(p, c: Ctx, cond: str) -> np.ndarray:
    """Row t: the subset from data through t - 1. "small"/"large": less/more liquid half by
    63-session dollar volume; "lowpx"/"hipx": nominal close of t - 1 below/above the median."""
    if cond in ("lowpx", "hipx"):
        rk = c.rank(ops.delay(p.close, 1))
        return rk < 0 if cond == "lowpx" else rk >= 0
    return _pm1_mask(p, c, cond)


def tug_gated(p, c: Ctx, cond: str, fn: str = "score", **kw) -> np.ndarray:
    f = {"score": tug_resid_z, "x": tug_x}[fn]
    return ops.gate(f(p, c, **kw), _pm7_mask(p, c, cond))


def tug_beta(p, c: Ctx, a: int = 252, b: int = 21) -> np.ndarray:
    """rk(Zi) - rk(Zo) on the legs' beta-and-industry residuals (PM10's ``_resid``: the leg's
    log return minus beta (known before s) times the equal-weighted market leg, minus the
    industry mean): overnight strength beyond the stock's share of the overnight premium."""
    zi = _pm1_window(_resid(p, c, "id"), a, b)
    zo = _pm1_window(_resid(p, c, "on"), a, b)
    return c.rank(zi) - c.rank(zo)


def tug_sizecond(p, c: Ctx, a: int = 252, b: int = 21) -> np.ndarray:
    """The catalogue's size prediction as one score: rk(Zi) - rk(Zo) in the less liquid half,
    rk(Zi) alone in the more liquid half (where overnight strength does not fade)."""
    ri = c.rank(_pm7_leg(p, c, "id", a, b, "t"))
    ro = c.rank(_pm7_leg(p, c, "on", a, b, "t"))
    small = _pm1_mask(p, c, "small")
    return ri - np.where(small, ro, np.float32(0.0)).astype(ri.dtype)


def tug_gated_tot(p, c: Ctx, side: str, **kw) -> np.ndarray:
    """The main score among past winners ("win": 12-1 total-return T-stat above the median of
    the universe, through t - 22) or past losers ("lose")."""
    rk = c.rank(id_mom_term(p, c, base="tot"))
    return ops.gate(tug_resid_z(p, c, **kw), rk >= 0 if side == "win" else rk < 0)


def tug_loser(p, c: Ctx, mode: str, **kw) -> np.ndarray:
    """The main score leaning on past losers (12-1 total-return T-stat through t - 22): "third"
    gates to the bottom third; "w" weights every name by 1 - pct(total), so the worst losers
    count fully and the best winners not at all (no gate)."""
    rk = c.rank(id_mom_term(p, c, base="tot"))
    s = tug_resid_z(p, c, **kw)
    if mode == "third":
        return ops.gate(s, rk < -1.0 / 6.0)
    return s * (0.5 - rk)


def tug_sizecond_form(p, c: Ctx, form: str = "sum", a: int = 252, b: int = 21) -> np.ndarray:
    """``tug_sizecond`` on another window statistic of the legs (``form``)."""
    ri = c.rank(_pm7_leg(p, c, "id", a, b, form))
    ro = c.rank(_pm7_leg(p, c, "on", a, b, form))
    small = _pm1_mask(p, c, "small")
    return ri - np.where(small, ro, np.float32(0.0)).astype(ri.dtype)


# (suffix, description, keyword arguments, transform[, decorator options])
_PM7_VARIANTS: list[tuple] = [
    ("", "rk(Zi) - rk(Zo), Z = T-stat of the industry-relative intraday / overnight return over t-252..t-22 (catalogue main)", {}, "z"),
    ("__w126", "rk(Zi) - rk(Zo) over 6-1 months (catalogue b)", {"a": 126}, "z"),
    ("__w63s0", "rk(Zi) - rk(Zo) over the last 63 sessions, no skip (catalogue c)", {"a": 63, "b": 0}, "z"),
    ("__on", "Overnight leg alone: -rk(Zo), 12-1 (catalogue d)", {"wi": 0.0}, "z"),
    ("__id", "Intraday leg alone: rk(Zi), 12-1 (contrast to __on)", {"wo": 0.0}, "z"),
    ("__half", "rk(Zi) - 0.5 rk(Zo), 12-1 (catalogue e)", {"wo": 0.5}, "z"),
    ("__bench_old", "Benchmark: raw 12-1 sum of intraday minus overnight log returns, ranked (old tug_12m, sign flipped)", {"raw": True, "form": "sum", "comb": "sum"}, "rank"),
    ("__diff_t", "T-stat of the daily industry-relative intraday-minus-overnight return, 12-1", {"diff": True}, "z"),
    ("__sign", "rk(up/down-day balance of xi) - rk(balance of xo), 12-1: consistency, not size", {"form": "sign"}, "z"),
    ("__xmom", "Main with the total-return 12-1 T-stat regressed out each day (PM6 __xmom's twin)", {"fn": "x"}, "z"),
    ("__on_xmom", "Overnight leg alone with the total-return 12-1 T-stat regressed out: overnight share at fixed total", {"fn": "x", "wi": 0.0}, "z"),
    ("__on_small", "Overnight leg alone, less liquid half only (catalogue: stronger there)", {"cond": "small", "wi": 0.0}, "z", {"gated": True}),
    ("__on_lowpx", "Overnight leg alone, below-median nominal price only (retail-heavy names)", {"cond": "lowpx", "wi": 0.0}, "z", {"gated": True}),
]  # fmt: skip

# after batch 1: the main (0.81 styled, residual 0.78) is PM6 __xmom again (P&L corr 0.95).
# Next-day split: -Zo predicts the next overnight return negatively (IC -3.1%, t -18) and the
# next open-to-close return positively (+0.9%, t 5.6), netting to ~0 close-to-close; it earns
# styled only as a momentum hedge and in the least liquid third. So: beta-adjusted legs (the
# overnight premium loads on beta), the catalogue's size split as one score, scaling and
# industry (the raw-sum benchmark has the best h0), winners vs losers (the short side earns
# twice the long), and the lookback plateau
_PM7_VARIANTS += [
    ("__beta", "rk(Zi) - rk(Zo) on beta- and industry-adjusted leg residuals, 12-1", {"fn": "beta"}, "z"),
    ("__sizecond", "rk(Zi) - rk(Zo) in the less liquid half, rk(Zi) alone in the more liquid half, 12-1", {"fn": "sizecond"}, "z"),
    ("__sum", "rk(Ri) - rk(Ro): unscaled industry-relative leg sums, 12-1", {"form": "sum"}, "z"),
    ("__raw", "rk(Zi) - rk(Zo) on the raw legs (no industry step), 12-1", {"raw": True}, "z"),
    ("__winners", "Main among past winners only (12-1 total T-stat above the median)", {"fn": "tot", "side": "win"}, "z", {"gated": True}),
    ("__losers", "Main among past losers only (12-1 total T-stat below the median)", {"fn": "tot", "side": "lose"}, "z", {"gated": True}),
    ("__w189", "rk(Zi) - rk(Zo) over 9-1 months", {"a": 189}, "z"),
    ("__w378", "rk(Zi) - rk(Zo) over 18-1 months", {"a": 378}, "z"),
    ("__m12_7", "rk(Zi) - rk(Zo) over months 12-7", {"b": 126}, "z"),
]  # fmt: skip

# after batch 2: the tug works among past losers (0.97, h0 0.84, residual 0.98, spread over the
# size terciles) and not among past winners (0.35, h0 -0.13): the catalogue's "overnight gains
# fade" is not what earns. The size split (__sizecond) is the steadiest (2019-21 about flat),
# unscaled sums beat the T-stats (0.86, h0 0.68). Probe the loser form: a stricter cut, a
# smooth weight instead of a gate, its window and scaling; and the size split on sums
_PM7_VARIANTS += [
    ("__losers_sum", "Unscaled-leg tug (rk(Ri) - rk(Ro)) among past losers only, 12-1", {"fn": "tot", "side": "lose", "form": "sum"}, "z", {"gated": True}),
    ("__losers_w126", "Main among past losers only, legs over 6-1 (loser split stays 12-1)", {"fn": "tot", "side": "lose", "a": 126}, "z", {"gated": True}),
    ("__losers_w378", "Main among past losers only, legs over 18-1 (split stays 12-1)", {"fn": "tot", "side": "lose", "a": 378}, "z", {"gated": True}),
    ("__losers_third", "Main among the bottom third by 12-1 total T-stat only", {"fn": "loser", "mode": "third"}, "z", {"gated": True}),
    ("__loserw", "Main weighted by 1 - pct(12-1 total T-stat): losers count fully, winners not at all", {"fn": "loser", "mode": "w"}, "z"),
    ("__sizecond_sum", "__sizecond on unscaled leg sums", {"fn": "sizecond_form"}, "z"),
]  # fmt: skip


def _pm7_bench_old(p, c: Ctx) -> np.ndarray:
    """Old tug_12m with the sign flipped: R(lr_id) - R(lr_on) over 12-1, raw sums."""
    return _pm1_window(_leg_lr(p, c, "id"), 252, 21, "sum") - _pm1_window(
        _leg_lr(p, c, "on"), 252, 21, "sum"
    )


def _pm7_register(suffix: str, desc: str, kw: dict, transform: str, opts: dict | None = None):
    kw = dict(kw)
    if kw.pop("comb", None) == "sum":
        fn, kw = _pm7_bench_old, {}
    elif kw.pop("diff", False):
        fn = tug_diff
    elif "cond" in kw:
        fn = tug_gated
    elif kw.get("fn") == "x":
        kw.pop("fn")
        fn = tug_x
    elif kw.get("fn") in ("beta", "sizecond", "tot", "loser", "sizecond_form"):
        fn = {"beta": tug_beta, "sizecond": tug_sizecond, "tot": tug_gated_tot,
              "loser": tug_loser, "sizecond_form": tug_sizecond_form}[kw.pop("fn")]  # fmt: skip
    else:
        fn = tug_resid_z

    @alpha(_PM7 + suffix, "PM", _PM7_ID, desc, horizon="3-12m", transform=transform,
           **(opts or {}))  # fmt: skip
    def _fn(p, c, kw=kw, fn=fn):
        return fn(p, c, **kw)


for _v in _PM7_VARIANTS:
    _pm7_register(*_v)


# =========================================================================== PM33
# PM33 ``hi52_recency``: how recently the 52-week high was set (Bhootra & Hur 2013). Investors
# anchor on the 52-week high and under-react to good news near it; a recently set high is the
# more salient anchor, so stocks that made their high recently outperform those that made it
# long ago. Report: docs/alpha_research/reports/px_momentum/PM33.md.
#
# Series (rows s, data of s; float64): y = logp (closing total-return index, catalogue main),
# lh = logp + ln(high / close) (intraday highs), or px = logp - the cumulative log dividend
# yield ln(1 + div / close) (the price-only chart investors see). At row s: H = the latest
# session of s - w + 1 ... s at which y is highest, days = s - H, recency = 1 - days / (w - 1),
# nearness = (the closing value of s) - max y (<= 0). NaN unless 80% of the window and the
# session itself have a bar. Score at row t: the row-s statistic at v = u - skip = t - 1 - skip
# (catalogue skip 5), so nothing of day t is read, not even the 15:30 snapshot.

_PM33_ID = "PM33"
_PM33 = "r2_pm33_hi52_recency"


def _pm33_series(p, c: Ctx, src: str) -> tuple[np.ndarray, np.ndarray]:
    """(y, ref), rows s, float64: the series whose window high is the anchor, and the closing
    value nearness is measured from."""
    lp = np.where(p.suspect, np.nan, p.logp)  # a suspect bar never sets the high
    if src == "close":
        return lp, lp
    if src == "lh":
        with np.errstate(invalid="ignore", divide="ignore"):
            hc = np.log(p.high.astype(np.float64) / p.close.astype(np.float64))
        hc = np.where(np.isfinite(hc) & (hc >= 0), hc, 0.0)
        return lp + hc, lp
    if src == "px":
        with np.errstate(invalid="ignore", divide="ignore"):
            dy = np.log1p(p.div.astype(np.float64) / p.close.astype(np.float64))
        dy = np.where(np.isfinite(dy) & (dy > 0), dy, 0.0)
        y = lp - np.cumsum(dy, axis=0)  # differences inside a window only see its dividends
        return y, y
    if src == "rel":  # the industry-relative path: cumulative lr - ind(lr) (relative strength)
        x = np.where(p.suspect, np.nan, c.rel_lr).astype(np.float64)
        y = np.cumsum(np.nan_to_num(x), axis=0)
        y = np.where(np.isfinite(x) & np.isfinite(lp), y, np.nan)
        return y, y
    raise ValueError(src)


def _pm33_compute(y: np.ndarray, ref: np.ndarray, w: int) -> tuple[np.ndarray, np.ndarray]:
    """(days since the latest window high, nearness to it), rows s, window s - w + 1 ... s."""
    T = y.shape[0]
    fin = np.isfinite(y)
    M = np.where(fin, y, -np.inf)
    D = np.where(fin, np.float32(0.0), np.float32(np.nan)).astype(np.float32)
    for k in range(1, min(w, T)):  # older rows replace the high only when strictly higher:
        a, Mk, Dk = y[: T - k], M[k:], D[k:]  # the latest session of a tie is kept
        upd = a > Mk
        np.copyto(Mk, a, where=upd)
        np.copyto(Dk, np.float32(k), where=upd)
    cnt = ops.ts_sum(fin.astype(np.float32), w, 1)
    cnt[: w - 1] = 0  # full windows only
    ok = fin & (cnt >= 0.8 * w) & np.isfinite(ref)
    days = np.where(ok, D, np.float32(np.nan)).astype(np.float32)
    with np.errstate(invalid="ignore"):
        near = np.where(ok & np.isfinite(M), ref - M, np.nan)
    return days, near.astype(np.float32)


def _pm33_stats(p, c: Ctx, src: str = "close", w: int = 252) -> tuple[np.ndarray, np.ndarray]:
    """(days, nearness) at rows s, cached together."""
    box: dict = {}

    def build():
        if not box:
            y, ref = _pm33_series(p, c, src)
            box["d"], box["n"] = _pm33_compute(y, ref, w)

    def fd():
        build()
        return box["d"]

    def fnear():
        build()
        return box["n"]

    return c.get(f"r2pm33_d_{src}_{w}", fd), c.get(f"r2pm33_n_{src}_{w}", fnear)


def _pm33_raw(p, c: Ctx, src: str = "close", w: int = 252, skip: int = 5,
              form: str = "rec") -> np.ndarray:  # fmt: skip
    """Row t: recency ("rec"), nearness ("near") or the days since the high ("days") at
    v = t - 1 - skip."""
    d, n = _pm33_stats(p, c, src, w)
    if form == "near":
        x = n
    elif form == "days":
        x = d
    elif form == "logd":  # -ln(1 + days): spreads the fresh highs, compresses the stale ones
        x = (-np.log1p(d)).astype(np.float32)
    else:
        x = (1.0 - d / np.float32(w - 1)).astype(np.float32)
    return ops.delay(x, skip + 1)


def hi52_recency(p, c: Ctx, src: str = "close", w: int = 252, skip: int = 5,
                 form: str = "rec") -> np.ndarray:  # fmt: skip
    """The PM33 score at row t. form "rec": recency (catalogue main); "near": plain nearness
    (George & Hwang benchmark); "sum": rk(recency) + rk(nearness)."""
    if form == "sum":
        return c.rank(_pm33_raw(p, c, src, w, skip, "rec")) + c.rank(
            _pm33_raw(p, c, src, w, skip, "near")
        )
    return _pm33_raw(p, c, src, w, skip, form)


def _pm33_mom(p, c: Ctx) -> np.ndarray:
    """Row t: plain 12-1 momentum, the log return over t-252 ... t-22 (the evaluator's factor)."""
    return _pm1_window(c.lr, 252, 21, "sum")


def hi52_recency_x(p, c: Ctx, ctrl: tuple = ("near",), **kw) -> np.ndarray:
    """Recency with the controls regressed out across the universe each day: "near" (the
    nearness of the same window and skip), "mom" (plain 12-1 momentum), "rev21" (the log
    return over t-21 ... t-1)."""
    xs = []
    for k in ctrl:
        if k == "near":
            xs.append(hi52_recency(p, c, **{**kw, "form": "near"}))
        elif k == "mom":
            xs.append(_pm33_mom(p, c))
        elif k == "rev21":
            xs.append(_pm1_window(c.lr, 21, 0, "sum"))
        else:
            raise ValueError(k)
    return _pm6_xs(p, c, hi52_recency(p, c, **kw), xs)


def _pm33_mask(p, c: Ctx, cond: str, **kw) -> np.ndarray:
    """Row t, data through t - 1: "nearhi"/"nearlo" = top/bottom half of the universe by
    nearness (same window and skip as the score); "small"/"large" = less/more liquid half."""
    if cond in ("nearhi", "nearlo"):
        rk = c.rank(hi52_recency(p, c, **{**kw, "form": "near"}))
        return rk >= 0 if cond == "nearhi" else rk < 0
    return _pm1_mask(p, c, cond)


def hi52_recency_gated(p, c: Ctx, cond: str, ctrl: tuple | None = None, **kw) -> np.ndarray:
    s = hi52_recency_x(p, c, ctrl, **kw) if ctrl else hi52_recency(p, c, **kw)
    return ops.gate(s, _pm33_mask(p, c, cond, **kw))


# (suffix, description, keyword arguments, transform[, decorator options])
_PM33_VARIANTS: list[tuple] = [
    ("", "Recency of the 252-session closing high as of t-6: 1 - days since / 251, ranked (catalogue main)", {}, "rank"),
    ("__near", "rk(recency) + rk(nearness to the 252-session closing high), as of t-6", {"form": "sum"}, "rank"),
    ("__w126", "Recency of the 126-session closing high, as of t-6", {"w": 126}, "rank"),
    ("__w504", "Recency of the 504-session closing high, as of t-6", {"w": 504}, "rank"),
    ("__lh", "Recency of the 252-session intraday high (logp + ln(high/close)), as of t-6", {"src": "lh"}, "rank"),
    ("__px", "Recency of the 252-session price-only closing high (dividends removed), as of t-6", {"src": "px"}, "rank"),
    ("__s0", "Recency of the 252-session closing high as of t-1 (no skip)", {"skip": 0}, "rank"),
    ("__s21", "Recency of the 252-session closing high as of t-22 (skip a month)", {"skip": 21}, "rank"),
    ("__bench_near", "Benchmark: nearness to the 252-session closing high as of t-6 (George & Hwang)", {"form": "near"}, "rank"),
    ("__bench_mom", "Benchmark: plain 12-1 momentum, log return over t-252..t-22", {"fn": "mom"}, "rank"),
    ("__xnear", "Recency with nearness (same window, as of t-6) regressed out each day", {"ctrl": ("near",)}, "z"),
    ("__xboth", "Recency with nearness and plain 12-1 momentum regressed out each day", {"ctrl": ("near", "mom")}, "z"),
    ("__nearhi", "Recency among the half of the universe nearest its 252-session high only", {"cond": "nearhi"}, "rank", {"gated": True}),
    ("__small", "Recency, less liquid half of the universe only (catalogue: stronger there)", {"cond": "small"}, "rank", {"gated": True}),
]  # fmt: skip

# after batch 1: recency earns about what 12-1 momentum and nearness earn (0.40 styled) and its
# P&L correlates 0.96 with both; the skip-21 form is best (0.51, residual 0.48), the less
# liquid half helps (0.46, plain 0.37), and recency beyond nearness (__xnear, 0.59 at h0) is the
# most distinct book; recency among near-high names fails (__nearhi, h0 0.01). So: what recency
# adds to momentum alone, the far-from-high half, the skip and window plateau of the residual
# forms, the relative-strength path, a log-days shape, and the best tweaks combined
_PM33_VARIANTS += [
    ("__xmom", "Recency with plain 12-1 momentum regressed out each day", {"ctrl": ("mom",)}, "z"),
    ("__near_xmom", "rk(recency) + rk(nearness) with plain 12-1 momentum regressed out each day", {"form": "sum", "ctrl": ("mom",)}, "z"),
    ("__xnear_s21", "__xnear as of t-22 (recency and nearness both skip a month)", {"ctrl": ("near",), "skip": 21}, "z"),
    ("__xnear_w504", "__xnear on the 504-session high", {"ctrl": ("near",), "w": 504}, "z"),
    ("__xboth_s21", "__xboth as of t-22", {"ctrl": ("near", "mom"), "skip": 21}, "z"),
    ("__nearlo", "Recency among the half of the universe farthest below its 252-session high only", {"cond": "nearlo"}, "rank", {"gated": True}),
    ("__large", "Recency, more liquid half of the universe only (contrast to __small)", {"cond": "large"}, "rank", {"gated": True}),
    ("__small_s21", "Recency as of t-22, less liquid half only", {"cond": "small", "skip": 21}, "rank", {"gated": True}),
    ("__rel", "Recency of the 252-session high of the industry-relative cumulative return, as of t-6", {"src": "rel"}, "rank"),
    ("__logd", "-ln(1 + days since the 252-session closing high), as of t-6, z-scored", {"form": "logd"}, "z"),
    ("__s63", "Recency of the 252-session closing high as of t-64 (skip a quarter)", {"skip": 63}, "rank"),
    ("__px_s21_w504", "Recency of the 504-session price-only closing high as of t-22", {"src": "px", "w": 504, "skip": 21}, "rank"),
]  # fmt: skip

# after batch 2: recency of the 504-session high beyond nearness to it (__xnear_w504) is the best
# and most distinct book (0.87 at h0, residual 0.64, P&L correlation 0.53 with momentum and 0.20
# with nearness at h0); the raw forms stay momentum books (0.86-0.96). Map its window and skip,
# the price-only and less-liquid forms, and whether 12-1 momentum or the last month's return
# (a crash from a fresh high) explains it
_PM33_VARIANTS += [
    ("__xnear_w378", "__xnear on the 378-session high", {"ctrl": ("near",), "w": 378}, "z"),
    ("__xnear_w756", "__xnear on the 756-session high", {"ctrl": ("near",), "w": 756}, "z"),
    ("__xnear_w1000", "__xnear on the 1000-session high (the longest window under the cap)", {"ctrl": ("near",), "w": 1000}, "z"),
    ("__xnear_w504_s21", "__xnear on the 504-session high, as of t-22", {"ctrl": ("near",), "w": 504, "skip": 21}, "z"),
    ("__xnear_w504_px", "__xnear on the 504-session price-only closing high", {"ctrl": ("near",), "w": 504, "src": "px"}, "z"),
    ("__xnear_w504_small", "__xnear on the 504-session high, less liquid half only", {"ctrl": ("near",), "w": 504, "cond": "small"}, "z", {"gated": True}),
    ("__xboth_w504", "Recency of the 504-session high with its nearness and plain 12-1 momentum regressed out", {"ctrl": ("near", "mom"), "w": 504}, "z"),
    ("__xnear_w504_xrev", "Recency of the 504-session high with its nearness and the last month's return regressed out", {"ctrl": ("near", "rev21"), "w": 504}, "z"),
    ("__bench_near_w504", "Benchmark: nearness to the 504-session closing high as of t-6", {"form": "near", "w": 504}, "rank"),
    ("__w756", "Recency of the 756-session closing high, as of t-6", {"w": 756}, "rank"),
]  # fmt: skip


def _pm33_register(suffix: str, desc: str, kw: dict, transform: str, opts: dict | None = None):
    kw = dict(kw)
    fn = hi52_recency
    if kw.pop("fn", None) == "mom":
        fn, kw = (lambda p, c: _pm33_mom(p, c)), {}
    elif "cond" in kw:
        fn = hi52_recency_gated
    elif "ctrl" in kw:
        fn = hi52_recency_x

    @alpha(_PM33 + suffix, "PM", _PM33_ID, desc, horizon="3-12m", transform=transform,
           **(opts or {}))  # fmt: skip
    def _fn(p, c, kw=kw, fn=fn):
        return fn(p, c, **kw)


for _v in _PM33_VARIANTS:
    _pm33_register(*_v)


# =========================================================================== PM42
# PM42 ``signed_volume_co``: volume that went with the price (Byun, Lim & Yun 2016, "Continuing
# overreaction"). Overconfident investors trade more when prices confirm their view, so the
# volume traded in the direction of each month's move measures an overreaction that keeps
# building for months. Report: docs/alpha_research/reports/px_momentum/PM42.md.
#
# Blocks (rows s, data of s): m[s] = sum of x over the 21 rows ending at s (x = the
# industry-relative log return ``rel_lr``, or the plain log return; suspect bars removed),
# V[s] = sum of the volume measure over the same rows (dollar volume ``dv``, turnover dv / mcap,
# or the 09:30-15:30 dollar volume of the minute bars). NaN unless 17 of the 21 rows are finite.
# Block j at row t (u = t - 1) is row u - 21 (j - 1) of m and V, i.e. both delayed 1 + 21 (j - 1)
# rows. Score = sum_j w_j sign(m_j) V_j / sum_j w_j V_j over the valid blocks (at least 80% of
# them), w_j = j0 + nb - j (the catalogue's 14 - j for blocks 2-13). Nothing of day t is read.
# Note: with V constant across months the ratio is the plain recency-weighted sign balance
# (``nov``); volume enters only through its month-to-month variation (``vonly`` = the
# difference).

_PM42_ID = "PM42"
_PM42 = "r2_pm42_signed_volume_co"


def _pm42_ret(p, c: Ctx, src: str) -> np.ndarray:
    """The daily return series whose monthly sign counts, rows s."""
    if src == "rel":
        return c.get("r2pm42_x_rel", lambda: np.where(p.suspect, np.nan, c.rel_lr))
    if src == "raw":
        return _leg_lr(p, c, "all")
    if src == "e":  # market (own beta) and industry removed: PM10's residual
        return _resid(p, c, "all")
    raise ValueError(src)


def _pm42_vol(p, c: Ctx, vol: str) -> np.ndarray:
    """The daily volume measure, rows s (NaN where there is none)."""

    def f():
        dv = np.where(p.dv > 0, p.dv, np.nan)
        if vol == "dv":
            return dv
        if vol == "to":  # turnover: dollar volume over the point-in-time market cap of s
            mc = c.fund("mcap")
            with np.errstate(invalid="ignore", divide="ignore"):
                return np.where(mc > 0, dv / mc, np.nan)
        if vol == "reg":  # 09:30-15:30 dollar volume (no extended hours, no closing auction)
            v = c.snap("volume_1530") * c.snap("vwap_1530")
            return np.where(v > 0, v, np.nan)
        if vol == "one":  # a bar: every session counts the same (the sign balance)
            return np.where(dv > 0, np.float32(1.0), np.float32(np.nan))
        if vol == "idv":  # quiet sessions weigh more: 1 / dv (scaled for the daily sums)
            return (np.float32(1e12) / dv).astype(np.float32)
        raise ValueError(vol)

    return c.get(f"r2pm42_v_{vol}", f)


def _pm42_bsum(x: np.ndarray, n: int = 21, mp: int = 17) -> np.ndarray:
    """Row s: sum of the finite x over rows s - n + 1 ... s, NaN unless mp are finite. Summed
    directly (not by cumulative-sum differences) so that no row reads rounding from data
    years back (the 4-year look-back test compares to 1e-7)."""
    out = np.zeros(x.shape, dtype=np.float32)
    cnt = np.zeros(x.shape, dtype=np.int16)
    for k in range(n):
        xk = ops.delay(x, k)
        ok = np.isfinite(xk)
        out += np.where(ok, xk, np.float32(0.0))
        cnt += ok
    return np.where(cnt >= mp, out, np.float32(np.nan))


def _pm42_block_vol(p, c: Ctx, vol: str) -> np.ndarray:
    return c.get(f"r2pm42_V_{vol}", lambda: _pm42_bsum(_pm42_vol(p, c, vol)))


def _pm42_xnorm(c: Ctx, V: np.ndarray) -> np.ndarray:
    """V over its median across the universe of the same row (a market-wide busy month does
    not tilt the score)."""
    out = np.full(V.shape, np.nan, dtype=V.dtype)
    u = c.univ
    for t in range(V.shape[0]):
        ok = u[t] & np.isfinite(V[t]) & (V[t] > 0)
        if ok.sum() >= 20:
            out[t] = V[t] / np.median(V[t, ok])
    return out


def _pm42_core(p, c: Ctx, src: str, vol: str, j0: int, nb: int, wt: str,
               form: str) -> np.ndarray:  # fmt: skip
    m = c.get(f"r2pm42_m_{src}", lambda: _pm42_bsum(_pm42_ret(p, c, src)))
    if vol.endswith("x"):  # the month's volume over the universe median of the same block
        V = c.get(f"r2pm42_V_{vol}", lambda: _pm42_xnorm(c, _pm42_block_vol(p, c, vol[:-1])))
    else:
        V = _pm42_block_vol(p, c, vol)
    shape, dt = m.shape, m.dtype
    z = np.float32(0.0)
    num, den, snum, sden, mnum, den1 = (np.zeros(shape, dtype=np.float32) for _ in range(6))
    cnt = np.zeros(shape, dtype=np.int16)
    for j in range(j0, j0 + nb):
        w = np.float32(j0 + nb - j if wt == "lin" else 1.0)
        mj = ops.delay(m, 1 + 21 * (j - 1))
        vj = ops.delay(V, 1 + 21 * (j - 1))
        with np.errstate(invalid="ignore"):
            ok = np.isfinite(mj) & np.isfinite(vj) & (vj > 0)
        sg = np.where(ok, np.sign(mj), z)
        vv = np.where(ok, vj, z)
        if form == "inv":  # quiet months weigh more: weights 1 / V
            with np.errstate(divide="ignore"):
                vv = np.where(ok, np.float32(1.0) / vj, z)
        if form != "nov":
            num += w * sg * vv
            den += w * vv
        if form == "paper":
            den1 += vv
        if form in ("nov", "vonly"):
            snum += w * sg
            sden += np.where(ok, w, z)
        if form == "mag":
            mnum += w * np.where(ok, mj, z) * vv
        cnt += ok
        del mj, vj, ok, sg, vv
    valid = (cnt >= np.ceil(0.8 * nb)) & ((den > 0) | (form == "nov"))
    with np.errstate(invalid="ignore", divide="ignore"):
        if form in ("ratio", "inv"):  # catalogue: sum w sign V / sum w V (inv: V -> 1 / V)
            out = num / den
        elif form == "nov":  # the sign balance alone (no volume)
            out = snum / sden
        elif form == "vonly":  # what volume adds: ratio - sign balance
            out = num / den - snum / sden
        elif form == "paper":  # sum w SV / mean V (the paper's normalisation)
            out = num / (den1 / cnt)
        elif form == "mag":  # volume-weighted monthly return: sum w m V / sum w V
            out = mnum / den
        else:
            raise ValueError(form)
    return np.where(valid, out, np.nan).astype(dt)


def signed_volume_co(p, c: Ctx, src: str = "rel", vol: str = "to", j0: int = 2, nb: int = 12,
                     wt: str = "lin", form: str = "ratio") -> np.ndarray:  # fmt: skip
    """The PM42 score at row t from monthly blocks j0 ... j0 + nb - 1 before t. Turnover falls
    back to dollar volume where the market cap is missing (the ratio is scale-free per stock)."""
    if form == "nov":  # volume enters only through the valid-block mask: use any bar
        vol = "dv"
    s = _pm42_core(p, c, src, vol, j0, nb, wt, form)
    if vol in ("to", "tox"):
        s = np.where(np.isfinite(s), s, _pm42_core(p, c, src, "dv" + vol[2:], j0, nb, wt, form))
    return s


def _pm42_daily(p, c: Ctx, vol: str = "dv", a: int = 252, b: int = 21,
                src: str = "e") -> np.ndarray:  # fmt: skip
    """Daily version: sum w_s sign(x[s]) V[s] / sum w_s V[s] over u - a + 1 ... u - b, the
    weights linear (1 for the oldest session, a - b for the newest); 80% of the sessions."""
    x = _pm42_ret(p, c, src)
    v = _pm42_vol(p, c, vol)
    W = a - b
    T, N = x.shape
    out = np.full(x.shape, np.nan, dtype=x.dtype)
    idx = np.arange(T, dtype=np.float64)[:, None]
    for j0_ in range(0, N, 1000):
        sl = slice(j0_, j0_ + 1000)
        xx, vv = x[:, sl].astype(np.float64), v[:, sl].astype(np.float64)
        ok = np.isfinite(xx) & np.isfinite(vv)
        vv = np.where(ok, vv / 1e6, 0.0)
        sv = np.where(ok, np.sign(xx), 0.0) * vv
        rs = ops._rolling_sum
        n = rs(ok.astype(np.float64), W)
        S1, S2 = rs(sv, W), rs(idx * sv, W)
        D1, D2 = rs(vv, W), rs(idx * vv, W)
        base = idx - W  # weight of row s at window end r: s - (r - W)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = (S2 - base * S1) / (D2 - base * D1)
        r[: W - 1] = np.nan
        out[:, sl] = np.where((n >= 0.8 * W) & ((D2 - base * D1) > 0), r, np.nan)
    return ops.delay(out, b + 1)


def _pm42_to_level(p, c: Ctx) -> np.ndarray:
    """Row t: mean turnover (dv / mcap) over u - 251 ... u - 21 = t - 252 ... t - 22 (NaN where
    the market cap is missing or fewer than 80% of the sessions have one)."""
    return ops.delay(ops.ts_mean(_pm42_vol(p, c, "to"), 231, 185), 22)


def _pm42_mom(p, c: Ctx) -> np.ndarray:
    """Row t: plain 12-1 momentum (log return over t-252 ... t-22) as the sum of monthly blocks
    2-12 (each needs 17 of 21 bars), summed directly: the control regressed out of a score that
    can be nearly collinear with it, where cumulative-sum rounding from years back would show."""

    def f():
        m = c.get("r2pm42_m_raw", lambda: _pm42_bsum(_pm42_ret(p, c, "raw")))
        out = np.zeros(m.shape, dtype=np.float32)
        for j in range(2, 13):
            out += ops.delay(m, 1 + 21 * (j - 1))  # NaN if any block is missing
        return out

    return c.get("r2pm42_mom", f)


def signed_volume_co_x(p, c: Ctx, ctrl: tuple = ("mom",), **kw) -> np.ndarray:
    """The score with controls regressed out across the universe each day: "mom" (plain 12-1
    momentum), "nov" (the sign balance of the same blocks), "to" (turnover level), "rev21"."""
    daily = kw.pop("daily", False)
    xs = []
    for k in ctrl:
        if k == "mom":
            xs.append(_pm42_mom(p, c))
        elif k == "nov":
            xs.append(signed_volume_co(p, c, **{**kw, "form": "nov"}))
        elif k == "to":
            xs.append(np.log(_pm42_to_level(p, c)))
        elif k == "rev21":
            xs.append(_pm1_window(c.lr, 21, 0, "sum"))
        else:
            raise ValueError(k)
    fn = _pm42_daily if daily else signed_volume_co
    return _pm6_xs(p, c, fn(p, c, **kw), xs)


def signed_volume_co_gated(p, c: Ctx, cond: str, ctrl: tuple | None = None, **kw) -> np.ndarray:
    s = signed_volume_co_x(p, c, ctrl, **kw) if ctrl else signed_volume_co(p, c, **kw)
    return ops.gate(s, _pm1_mask(p, c, cond))


# (suffix, description, keyword arguments, transform[, decorator options])
_PM42_VARIANTS: list[tuple] = [
    ("", "Signed turnover of monthly blocks 2-13 (industry-relative sign, weights 14-j) over weighted turnover (catalogue main)", {}, "z"),
    ("__dv", "Main with dollar volume in place of turnover", {"vol": "dv"}, "z"),
    ("__b1_12", "Main on blocks 1-12 (no skip month, as in the paper)", {"j0": 1}, "z"),
    ("__eq", "Main with equal block weights", {"wt": "eq"}, "z"),
    ("__b6", "Main on 6 blocks (2-7), weights 7-j+1", {"nb": 6}, "z"),
    ("__raw", "Main with the sign of the plain monthly return (not industry-relative)", {"src": "raw"}, "z"),
    ("__daily", "Daily: sum w sign(e) dv / sum w dv over u-251..u-21, linear weights", {"fn": "daily"}, "z"),
    ("__nov", "Control: the recency-weighted sign balance of blocks 2-13 without volume", {"form": "nov"}, "z"),
    ("__vonly", "What volume adds: main minus the sign balance without volume", {"form": "vonly"}, "z"),
    ("__xmom", "Main with plain 12-1 momentum regressed out each day", {"ctrl": ("mom",)}, "z"),
    ("__xboth", "Main with plain 12-1 momentum and the sign balance regressed out each day", {"ctrl": ("mom", "nov")}, "z"),
    ("__small", "Main, less liquid half of the universe only (catalogue: stronger there)", {"cond": "small"}, "z", {"gated": True}),
    ("__reg", "Main with the 09:30-15:30 minute-bar dollar volume (no extended hours, no auction)", {"vol": "reg"}, "z"),
    ("__bench_mom", "Benchmark: plain 12-1 momentum, log return over t-252..t-22", {"fn": "mom"}, "rank"),
    ("__bench_to", "Benchmark: turnover level, mean dv / mcap over t-252..t-22", {"fn": "to"}, "rank"),
]  # fmt: skip

# after batch 1: the main is a momentum book (P&L correlation 0.96 with 12-1 momentum) and 0.99
# with the same blocks' sign balance without volume (__nov); what volume adds (__vonly) has a
# negative IC (t -3.5), and after momentum and the sign balance (__xboth) t -4.6: volume in the
# direction of the move reverts. The plain monthly sign beats the industry-relative one, the
# daily form keeps a small residual, the less liquid half is worse. So: volume relative to the
# market's that month, quiet months weighted up, the volume-weighted return, the daily form's
# sign and controls, the more liquid half, a longer formation, the paper's literal form
_PM42_VARIANTS += [
    ("__mag", "Volume-weighted monthly return: sum w m_j TO_j / sum w TO_j, blocks 2-13", {"form": "mag"}, "z"),
    ("__tox", "Main with each month's turnover over the universe median turnover of that month", {"vol": "tox"}, "z"),
    ("__inv", "Quiet months weigh more: sum w sign / TO_j over sum w / TO_j, blocks 2-13", {"form": "inv"}, "z"),
    ("__raw_dv", "Main with the plain monthly sign and dollar volume (the two better tweaks)", {"src": "raw", "vol": "dv"}, "z"),
    ("__daily_raw", "Daily form with the sign of the plain daily return", {"fn": "daily", "src": "raw"}, "z"),
    ("__daily_nov", "Daily form without volume: linear-weighted balance of residual up and down days", {"fn": "daily", "vol": "one"}, "z"),
    ("__daily_xmom", "Daily form with plain 12-1 momentum regressed out each day", {"ctrl": ("mom",), "daily": True}, "z"),
    ("__large", "Main, more liquid half of the universe only (contrast to __small)", {"cond": "large"}, "z", {"gated": True}),
    ("__b24", "Main on blocks 2-25 (two years), weights 26-j", {"nb": 24}, "z"),
    ("__paper", "Paper's literal form: blocks 1-12, plain sign, sum w SV / mean TO", {"j0": 1, "src": "raw", "form": "paper"}, "z"),
]  # fmt: skip

# after batch 2: every form stays a momentum book (0.31-0.47 styled). The plain monthly sign
# with dollar volume is the best block form (__raw_dv 0.44, residual 0.26, plain 0.34); the
# more liquid half beats the less liquid one (0.47 vs 0.13, against the catalogue); weighting
# quiet months up (__inv) has the highest IC (t 4.8), again volume with the move does not
# help. So: the plain-sign forms against their own no-volume control, with momentum out, the
# quiet-month weights, the liquid half and a shorter formation
_PM42_VARIANTS += [
    ("__raw_nov", "Control: the plain monthly sign balance of blocks 2-13 without volume", {"src": "raw", "form": "nov"}, "z"),
    ("__raw_inv", "Plain monthly sign, quiet months weigh more (weights 1 / dv)", {"src": "raw", "vol": "dv", "form": "inv"}, "z"),
    ("__raw_dv_xmom", "__raw_dv with plain 12-1 momentum regressed out each day", {"src": "raw", "vol": "dv", "ctrl": ("mom",)}, "z"),
    ("__raw_dv_xboth", "__raw_dv with plain 12-1 momentum and its sign balance regressed out each day", {"src": "raw", "vol": "dv", "ctrl": ("mom", "nov")}, "z"),
    ("__raw_dv_large", "__raw_dv, more liquid half of the universe only", {"src": "raw", "vol": "dv", "cond": "large"}, "z", {"gated": True}),
    ("__raw_dv_b6", "__raw_dv on 6 blocks (2-7)", {"src": "raw", "vol": "dv", "nb": 6}, "z"),
]  # fmt: skip

# after batch 2b: at the daily level volume hurts plainly. The residual up/down-day balance
# without volume (__daily_nov) earns 0.50 (h10), residual 0.48, IC t 6.3; weighting the same
# days by dollar volume (__daily) drops it to 0.41, IC t 3.7. So: quiet days weighted up, the
# balance beyond momentum, and its window and skip
_PM42_VARIANTS += [
    ("__daily_inv", "Daily form with quiet sessions weighted up: weights 1 / dv", {"fn": "daily", "vol": "idv"}, "z"),
    ("__daily_nov_xmom", "__daily_nov with plain 12-1 momentum regressed out each day", {"ctrl": ("mom",), "daily": True, "vol": "one"}, "z"),
    ("__daily_nov_a126", "__daily_nov over u-125..u-21 (6-1 months)", {"fn": "daily", "vol": "one", "a": 126}, "z"),
    ("__daily_nov_b5", "__daily_nov over u-251..u-5 (skip a week)", {"fn": "daily", "vol": "one", "b": 5}, "z"),
    ("__daily_nov_raw", "__daily_nov with the sign of the plain daily return", {"fn": "daily", "vol": "one", "src": "raw"}, "z"),
]  # fmt: skip


def _pm42_register(suffix: str, desc: str, kw: dict, transform: str, opts: dict | None = None):
    kw = dict(kw)
    fn = signed_volume_co
    which = kw.pop("fn", None)
    if which == "mom":
        fn, kw = (lambda p, c: _pm33_mom(p, c)), {}
    elif which == "to":
        fn, kw = (lambda p, c: _pm42_to_level(p, c)), {}
    elif which == "daily":
        fn = _pm42_daily
    elif "cond" in kw:
        fn = signed_volume_co_gated
    elif "ctrl" in kw:
        fn = signed_volume_co_x

    @alpha(_PM42 + suffix, "PM", _PM42_ID, desc, horizon="3-12m", transform=transform,
           **(opts or {}))  # fmt: skip
    def _fn(p, c, kw=kw, fn=fn):
        return fn(p, c, **kw)


for _v in _PM42_VARIANTS:
    _pm42_register(*_v)


# =========================================================================== PM59
# PM59 ``seasonality_resid``: the firm-specific part of annual return seasonality (Heston &
# Sadka 2008; Keloharju, Linnainmaa & Nyberg 2016). A stock's own recurring annual pattern
# (fiscal calendar, earnings month, product cycle, recurring flows) shows as a residual return
# in the same 21-session window of past years. Report:
# docs/alpha_research/reports/px_momentum/PM59.md.
#
# Timing: the score of row t is traded at the close of t and earns rows t+1 ... t+21, so the
# same window k years ago (252-session steps, as the old ``seasonality``) is rows
# t+1-252k ... t+21-252k: the 21-row block sum ending at row t+21-252k, i.e. the block sum
# delayed 252k - 21 rows. The nearest (k = 1) ends at t - 231. Nothing of day t is read.
#
# Look-back cap (decision 12: no input more than 1,008 rows before t):
# - k = 4 starts at row t - 1007: the raw and industry-relative returns fit, k = 5 would not;
# - the catalogue residual ``e`` (PM10's ``_resid``) removes beta[s-1], the 252-session beta
#   over rows s-252 ... s-1, so e over a window starting at row s reads s-252. Year 3 starts
#   at t-755 and reads back to t-1007; year 4 would read t-1259. With ``e`` only years 1-3
#   are buildable;
# - years 1-4 use ``enow``: the industry-relative return minus the stock's *current* beta
#   (through t-1) in excess of its industry's mean beta, times the market's window return,
#   sum_window e ~ sum_window rel - (beta_t - ind(beta_t)) * sum_window mkt. Same residual
#   up to the beta's timing, and within the cap.
# - the catalogue's years 1-10, its variant (d) (years 1-5 against years 6-15) and its
#   minimum of 3 years do not fit; the minimum here is 2 years (as ``seasonality_4y``).
# Block sums are summed directly (``_pm42_bsum``), not by cumulative-sum differences.

_PM59_ID = "PM59"
_PM59 = "r2_pm59_seasonality_resid"
_PM59_CAP = 1007  # oldest row a window may start at, t - 1007 (the 1,008-row cap with e at t)


def _pm59_series(p, c: Ctx, base: str) -> np.ndarray:
    """Daily series (rows s, data of s) whose window sums are compared across years."""
    if base == "e":
        return _resid(p, c, "all")
    if base in ("rel", "raw"):
        return _pm1_series(p, c, base)
    if base == "ind":  # industry mean log return (the industry seasonality)
        return c.group_mean(_leg_lr(p, c, "all"), "r2pm1_ind_all")
    if base == "mkt":  # (T, 1) equal-weighted member log return
        return _leg_mkt(p, c, "all")[:, None].astype(np.float32)
    raise ValueError(base)


def _pm59_block(p, c: Ctx, base: str, n: int) -> np.ndarray:
    """Row s: sum of the series over rows s - n + 1 ... s (80% finite), summed directly."""
    mp = max(1, int(round(0.8 * n)))
    return c.get(f"r2pm59_B_{base}_{n}", lambda: _pm42_bsum(_pm59_series(p, c, base), n, mp))


def _pm59_dbeta(p, c: Ctx) -> np.ndarray:
    """Row t: beta (252 sessions through t - 1) minus its industry mean (0 where no mean)."""

    def f():
        b = np.nan_to_num(ops.delay(c.beta, 1), nan=1.0)
        ib = c.group_mean(b)
        return b - np.where(np.isfinite(ib), ib, 0.0)

    return c.get("r2pm59_dbeta", f)


def _pm59_cal_rows(p, k: int, n: int) -> np.ndarray:
    """(T,) row of the block sum for year k by calendar date: the window starts at the first
    session after the same calendar date k years before t (the analogue of t + 1), and ends
    n - 1 rows later (moved up to t - 1007 if it would start before the cap); -1 where it
    would end after t - 1 or the date is before the panel."""
    days = p.dates.astype("datetime64[D]")
    back = []
    for d in days.tolist():
        try:
            back.append(d.replace(year=d.year - k))
        except ValueError:  # 29 February
            back.append(d.replace(year=d.year - k, day=28))
    back = np.array(back, dtype="datetime64[D]")
    start = np.searchsorted(days, back, side="right")
    t = np.arange(p.T)
    start = np.maximum(start, t - _PM59_CAP)
    end = start + n - 1
    return np.where((end <= t - 1) & (back >= days[0]), end, -1)


def _pm59_w(p, c: Ctx, base: str, k: int, n: int = 21, align: str = "252") -> np.ndarray:
    """Row t: the base's sum over the same n-session window k years before t."""
    if base == "enow":  # industry-relative return minus current excess beta x market
        rel, m = _pm59_w(p, c, "rel", k, n, align), _pm59_w(p, c, "mkt", k, n, align)
        return rel - _pm59_dbeta(p, c) * m
    if base == "fac":  # raw minus residual: the market, beta and industry part
        return _pm59_w(p, c, "raw", k, n, align) - _pm59_w(p, c, "enow", k, n, align)
    B = _pm59_block(p, c, base, n)
    if align == "252":
        lag = 252 * k - n
        if base == "e" and 252 * k + 252 > _PM59_CAP + 1:
            raise ValueError(f"e over year {k} reads past the 1,008-row cap")
        if 252 * k - 1 > _PM59_CAP:
            raise ValueError(f"year {k} reads past the 1,008-row cap")
        return ops.delay(B, lag)
    if base == "e":
        raise ValueError("calendar alignment is built on enow, rel, raw or ind only")
    rows = _pm59_cal_rows(p, k, n)
    out = B[np.clip(rows, 0, None)]
    out[rows < 0] = np.nan
    return out


def _pm59_sig(p, c: Ctx, base: str) -> np.ndarray:
    """Row t: sd of the daily series over the 252 sessions through t - 1 (``sig_e`` for the
    residual forms)."""
    src = {"e": "e", "enow": "e", "rel": "rel", "raw": "raw", "fac": "raw", "ind": "ind"}[base]
    return c.get(
        f"r2pm59_sig_{src}",
        lambda: ops.delay(ops.ts_std(_pm59_series(p, c, src), 252, 120), 1),
    )


def seasonality_resid(p, c: Ctx, base: str = "e", years: tuple = (1, 2, 3), form: str = "mean",
                      minyr: int = 2, scale: str = "sig", n: int = 21,
                      align: str = "252") -> np.ndarray:  # fmt: skip
    """The PM59 score at row t from the window sums W_k of the years given:
    "mean": mean W_k over the years available (at least ``minyr``) / (sig * sqrt(n));
    "hit": share of the available years with W_k > 0, minus 0.5;
    "t": mean / sd of W_k across years * sqrt(number of years) (at least 3);
    "rank": mean over the available years of the cross-sectional rank of W_k / sig;
    "tanh": mean of tanh(W_k / (sig * sqrt(n))), a squashed magnitude;
    "hitrk": "hit" with ties broken by 0.3 x "rank" (stays inside the hit rate's steps)."""
    W = [_pm59_w(p, c, base, k, n, align) for k in years]
    ok = [np.isfinite(w) for w in W]
    cnt = sum(o.astype(np.float32) for o in ok)
    tot = sum(np.where(o, w, np.float32(0.0)) for o, w in zip(ok, W, strict=True))
    with np.errstate(invalid="ignore", divide="ignore"):
        mean = tot / cnt
        if form == "mean":
            s = mean
            if scale == "sig":
                s = s / (_pm59_sig(p, c, base) * np.float32(np.sqrt(n)))
        elif form == "hit":
            pos = sum((o & (w > 0)).astype(np.float32) for o, w in zip(ok, W, strict=True))
            s = pos / cnt - np.float32(0.5)
        elif form == "t":
            ss = sum(
                np.where(o, (w - mean) ** 2, np.float32(0.0)) for o, w in zip(ok, W, strict=True)
            )
            sd = np.sqrt(ss / (cnt - 1))
            s = np.where(sd > 0, mean / sd * np.sqrt(cnt), np.nan)
            minyr = max(minyr, 3)
        elif form in ("rank", "hitrk"):
            sig = _pm59_sig(p, c, base)
            s = sum(
                np.where(o, c.rank(w / sig), np.float32(0.0)) for o, w in zip(ok, W, strict=True)
            )
            s = s / cnt
            if form == "hitrk":
                pos = sum((o & (w > 0)).astype(np.float32) for o, w in zip(ok, W, strict=True))
                s = pos / cnt - np.float32(0.5) + np.float32(0.3) * s
        elif form == "tanh":
            z = _pm59_sig(p, c, base) * np.float32(np.sqrt(n))
            s = sum(
                np.where(o, np.tanh(w / z), np.float32(0.0)) for o, w in zip(ok, W, strict=True)
            )
            s = s / cnt
        else:
            raise ValueError(form)
    return np.where((cnt >= minyr) & np.isfinite(s), s, np.nan).astype(np.float32)


def _pm59_ctrl(p, c: Ctx, which: str) -> np.ndarray:
    if which == "mom":  # plain 12-1 momentum: log return over t-252 ... t-22
        return _pm33_mom(p, c)
    if which == "rev21":  # 1-month reversal: minus the log return over t-21 ... t-1
        return -_pm1_window(c.lr, 21, 0, "sum")
    if which == "raw":  # the old seasonality shape on the capped years: mean raw W_k, 1-4
        return seasonality_resid(p, c, base="raw", years=(1, 2, 3, 4), scale="none")
    if which == "raw24":  # the same over years 2-4: the old shape as ``seasonality_4y`` has it
        return seasonality_resid(p, c, base="raw", years=(2, 3, 4), scale="none")
    raise ValueError(which)


def seasonality_resid_x(p, c: Ctx, ctrl: tuple = ("raw",), **kw) -> np.ndarray:
    """The score with the controls regressed out across the universe each day."""
    return _pm6_xs(p, c, seasonality_resid(p, c, **kw), [_pm59_ctrl(p, c, k) for k in ctrl])


def seasonality_resid_gated(p, c: Ctx, cond: str, **kw) -> np.ndarray:
    return ops.gate(seasonality_resid(p, c, **kw), _pm1_mask(p, c, cond))


_Y14 = {"base": "enow", "years": (1, 2, 3, 4)}
# (suffix, description, keyword arguments, transform[, decorator options])
# batch 1, planned before any result
_PM59_VARIANTS: list[tuple] = [
    ("", "Mean residual (own beta, industry) return of the coming 21-session window in years 1-3 ago (at least 2), over sig_e sqrt(21) (catalogue main, capped)", {}, "z"),
    ("__y1to4", "Main over years 1-4 with the residual on the current beta (enow): the whole capped history", _Y14, "z"),
    ("__rel", "Industry-relative return (no beta) over years 1-4, over its sd sqrt(21)", {"base": "rel", "years": (1, 2, 3, 4)}, "z"),
    ("__hit", "Hit rate: share of years 1-4 with a positive enow window return, minus 0.5 (variant b)", {**_Y14, "form": "hit"}, "z"),
    ("__tstat", "Mean / sd of the enow window return across years 1-4 times sqrt(years), at least 3 (variant c)", {**_Y14, "form": "t"}, "z"),
    ("__y1to2", "enow over years 1-2 only (recent half; variant d capped)", {"base": "enow", "years": (1, 2)}, "z"),
    ("__y3to4", "enow over years 3-4 only (distant half; variant d capped)", {"base": "enow", "years": (3, 4)}, "z"),
    ("__y2to4", "enow over years 2-4: no year 1 (which sits inside the 12-1 momentum window)", {"base": "enow", "years": (2, 3, 4)}, "z"),
    ("__cal", "y1to4 aligned by calendar date (the window starts after the same date k years ago; variant e)", {**_Y14, "align": "cal"}, "z"),
    ("__fac", "Raw minus residual over years 1-4: the market, beta and industry part (variant f)", {"base": "fac", "years": (1, 2, 3, 4)}, "z"),
    ("__unscaled", "y1to4 without the volatility scaling", {**_Y14, "scale": "none"}, "z"),
    ("__ctrl_raw", "Control: old seasonality shape on the capped years, mean raw 21-session window return of years 1-4", {"ctrl": "raw"}, "rank"),
    ("__ctrl_ind", "Control: industry seasonality, mean industry 21-session window return of years 1-4", {"base": "ind", "years": (1, 2, 3, 4), "scale": "none"}, "rank", {"neutral": "market+style"}),
    ("__ctrl_mom", "Control: plain 12-1 momentum, log return over t-252..t-22", {"ctrl": "mom"}, "rank"),
    ("__ctrl_rev21", "Control: 1-month reversal, minus the log return over t-21..t-1", {"ctrl": "rev21"}, "rank"),
]  # fmt: skip

# after batch 1 (h0 gross, styled): year 1 hurts (y1to2 0.09, y2to4 0.43, y3to4 0.44); the
# robust forms beat the mean (hit 0.54, t-stat 0.38, mean 0.20); calendar alignment helps
# (0.34 vs 0.20); the volatility scaling matters (unscaled -0.04); the raw-minus-residual part
# is negative (-0.10); every form earns 2012-18 and loses 2019-21; the hit rate's P&L sits in
# the less liquid third. So: the lag profile year by year, the robust forms without year 1 and
# by calendar date, a rank average, the catalogue residual's hit rate, and the size halves
_PM59_VARIANTS += [
    ("__y1", "enow over year 1 only (lag profile)", {"base": "enow", "years": (1,), "minyr": 1}, "z"),
    ("__y2", "enow over year 2 only (lag profile)", {"base": "enow", "years": (2,), "minyr": 1}, "z"),
    ("__y3", "enow over year 3 only (lag profile)", {"base": "enow", "years": (3,), "minyr": 1}, "z"),
    ("__y4", "enow over year 4 only (lag profile)", {"base": "enow", "years": (4,), "minyr": 1}, "z"),
    ("__hit_cal", "Hit rate over years 1-4, windows aligned by calendar date", {**_Y14, "form": "hit", "align": "cal"}, "z"),
    ("__hit_y2to4", "Hit rate over years 2-4 (enow)", {"base": "enow", "years": (2, 3, 4), "form": "hit"}, "z"),
    ("__hit_y2to4_cal", "Hit rate over years 2-4, calendar-date windows", {"base": "enow", "years": (2, 3, 4), "form": "hit", "align": "cal"}, "z"),
    ("__y2to4_cal", "Mean enow over years 2-4, calendar-date windows", {"base": "enow", "years": (2, 3, 4), "align": "cal"}, "z"),
    ("__rkavg", "Mean over years 1-4 of the cross-sectional rank of W_k / sig (bounded magnitude)", {**_Y14, "form": "rank"}, "z"),
    ("__rkavg_y2to4", "Rank average over years 2-4", {"base": "enow", "years": (2, 3, 4), "form": "rank"}, "z"),
    ("__e_hit", "Hit rate of the catalogue residual e over years 1-3 (at least 2)", {"form": "hit"}, "z"),
    ("__e_y2to3", "Mean catalogue residual e over years 2-3 (both), over sig_e sqrt(21)", {"years": (2, 3)}, "z"),
    ("__hit_small", "Hit rate over years 1-4, less liquid half only", {**_Y14, "form": "hit", "cond": "small"}, "z", {"gated": True}),
    ("__hit_large", "Hit rate over years 1-4, more liquid half only", {**_Y14, "form": "hit", "cond": "large"}, "z", {"gated": True}),
]  # fmt: skip

# after batch 2: the lag profile is year 1 -0.18, year 2 0.45, year 3 0.41, year 4 0.22 (h0);
# year 1 carries momentum (beta 0.27) and loses after it. Without year 1 the hit rate earns
# 0.76 (residual 0.72), the rank average 0.65, the mean 0.43 (0.52 by calendar date); the
# catalogue residual e over years 2-3 earns 0.56. The hit rate's edge is mostly in the less
# liquid half (0.46 vs 0.30). So, around the hit rate over years 2-4: its controls in the same
# form (raw and industry-relative returns), the minimum-years rule, the window length, a
# squashed magnitude and a magnitude tie-break, the size halves, years 2-3 for both residuals
_Y24 = {"base": "enow", "years": (2, 3, 4)}
_H24 = {**_Y24, "form": "hit"}
_PM59_VARIANTS += [
    ("__y2to3", "Mean enow over years 2-3 (both), over sig_e sqrt(21)", {"base": "enow", "years": (2, 3)}, "z"),
    ("__e_hit_y2to3", "Hit rate of the catalogue residual e over years 2-3 (both)", {"years": (2, 3), "form": "hit"}, "z"),
    ("__hit_y2to4_all3", "Hit rate over years 2-4, all three years required", {**_H24, "minyr": 3}, "z"),
    ("__hit_y2to4_n10", "Hit rate over years 2-4 on the coming 10-session window", {**_H24, "n": 10}, "z"),
    ("__hit_y2to4_n42", "Hit rate over years 2-4 on the coming 42-session window", {**_H24, "n": 42}, "z"),
    ("__tanh_y2to4", "Mean of tanh(W_k / (sig_e sqrt(21))) over years 2-4: squashed magnitude", {**_Y24, "form": "tanh"}, "z"),
    ("__hitrk_y2to4", "Hit rate over years 2-4, ties broken by the rank average", {**_Y24, "form": "hitrk"}, "z"),
    ("__hit_y2to4_small", "Hit rate over years 2-4, less liquid half only", {**_H24, "cond": "small"}, "z", {"gated": True}),
    ("__hit_y2to4_large", "Hit rate over years 2-4, more liquid half only", {**_H24, "cond": "large"}, "z", {"gated": True}),
    ("__hit_rel_y2to4", "Hit rate over years 2-4 of the industry-relative return (no beta)", {**_H24, "base": "rel"}, "z"),
    ("__ctrl_raw_hit_y2to4", "Control: hit rate over years 2-4 of the raw return (same form, no residual)", {**_H24, "base": "raw"}, "z"),
    ("__ctrl_raw_y2to4", "Control: old seasonality shape over years 2-4 (as seasonality_4y): mean raw window return", {"ctrl": "raw24"}, "rank"),
]  # fmt: skip


def _pm59_register(suffix: str, desc: str, kw: dict, transform: str, opts: dict | None = None):
    kw = dict(kw)
    fn = seasonality_resid
    if isinstance(kw.get("ctrl"), str):
        which = kw.pop("ctrl")
        fn, kw = (lambda p, c, which=which: _pm59_ctrl(p, c, which)), {}
    elif "ctrl" in kw:
        fn = seasonality_resid_x
    elif "cond" in kw:
        fn = seasonality_resid_gated

    @alpha(_PM59 + suffix, "PM", _PM59_ID, desc, horizon="1m", transform=transform,
           **(opts or {}))  # fmt: skip
    def _fn(p, c, kw=kw, fn=fn):
        return fn(p, c, **kw)


for _v in _PM59_VARIANTS:
    _pm59_register(*_v)


# =========================================================================== PM64
# PM64 ``dividend_month_premium``: the weeks before a predictable ex-dividend date (Hartzmark
# & Solomon 2013). Dividend-seeking investors buy ahead of the ex-date, so a regular payer
# earns an abnormal return in the weeks before its next ex-date; part of it reverses after.
# Report: docs/alpha_research/reports/px_momentum/PM64.md.
#
# Data: ``p.div`` is the USD cash per share going ex on that session (``clean.prices``), and
# ``p.ret`` is the total return ``(close * split + div) / prev_close - 1``: the ex-date's price
# drop is not a loss in the evaluator.
#
# Timing: an ex-dividend date is declared weeks ahead, so a dividend is known on its ex-date
# session at the latest; row t reads ``div`` through row t (``div`` is not a field the 15:30
# rule moves) and closes through t - 1 only. Row t's position is taken at the close of t and
# earns rows t+1, ...; k = d_hat - t is the number of sessions to the predicted ex-date, so
# k = 1 means the next session is the predicted ex-date (held over it, the dividend is earned).
#
# Regular payer at row t (catalogue): at least 3 non-special dividends in rows t-399 ... t,
# with a median gap g between consecutive ones of 55-70 (quarterly), 115-135 (semi-annual) or
# 240-265 sessions (annual: impossible with 3 in 400 rows; ``minn=2`` admits annual payers on
# one gap). Special = a dividend above 3x the median of the previous four dividends (any kind,
# split-adjusted, within 600 rows before it; not recursive, so the whole score reads at most
# 999 rows back). d_hat = last regular ex-date + round(g).

_PM64_ID = "PM64"
_PM64 = "r2_pm64_dividend_month_premium"
_PM64_WIN = 400  # regular-payer window, rows t-399 ... t
_PM64_SPEC = 600  # rows before a dividend searched for the previous four
_PM64_BANDS = ((55, 70, 0), (115, 135, 1), (240, 265, 2))  # median gap -> frequency class


def _pm64_events(p, minn: int = 3) -> dict[str, np.ndarray]:
    """(T, N) float32 state arrays of the regular payers (NaN elsewhere): K = d_hat - t,
    J = t - last regular ex-date, Y = that dividend over the close before its ex-date,
    G = the median gap g, F = frequency class (0 quarterly, 1 semi-annual, 2 annual).
    Only ``div`` through row t, ``split`` through row t and ``close`` through t - 1 are read."""
    div = np.asarray(p.div)
    T, N = div.shape
    out = {k: np.full((T, N), np.nan, dtype=np.float32) for k in "KJYGF"}
    close = np.asarray(p.close)
    for i in range(N):
        d = div[:, i]
        ev = np.flatnonzero(np.isfinite(d) & (d > 0))
        if ev.size < minn:
            continue
        sp = p.split[:, i].astype(np.float64)
        ls = np.cumsum(np.log(np.where(np.isfinite(sp) & (sp > 0), sp, 1.0)))
        amt = d[ev].astype(np.float64)
        special = np.zeros(ev.size, dtype=bool)
        for j in range(1, ev.size):
            lo = j
            while lo > 0 and j - lo < 4 and ev[j] - ev[lo - 1] <= _PM64_SPEC:
                lo -= 1
            if lo < j:  # previous dividends in the current share units
                prev = amt[lo:j] * np.exp(ls[ev[lo:j]] - ls[ev[j]])
                special[j] = amt[j] > 3.0 * np.median(prev)
        reg = ev[~special]
        ramt = amt[~special]
        if reg.size < minn:
            continue
        for j in range(reg.size):
            r0 = reg[j]
            r1 = reg[j + 1] if j + 1 < reg.size else T
            if r0 >= 1 and np.isfinite(close[r0 - 1, i]) and close[r0 - 1, i] > 0:
                sf = sp[r0] if np.isfinite(sp[r0]) and sp[r0] > 0 else 1.0
                y = ramt[j] * sf / float(close[r0 - 1, i])
            else:
                y = np.nan
            # rows [r0, r1) split where an older dividend leaves the 400-row window
            first = j
            while first > 0 and reg[first - 1] > r0 - _PM64_WIN:
                first -= 1
            cuts = [r0] + [int(reg[m]) + _PM64_WIN for m in range(first, j)
                           if r0 < reg[m] + _PM64_WIN < r1] + [r1]  # fmt: skip
            for a, b in zip(cuts[:-1], cuts[1:], strict=True):
                if b <= a:
                    continue
                w = reg[first : j + 1]
                w = w[w > a - _PM64_WIN]  # dividends inside the window at rows a ... b - 1
                if w.size < minn:
                    continue
                g = float(np.median(np.diff(w)))
                cls = next((f for lo_, hi_, f in _PM64_BANDS if lo_ <= g <= hi_), None)
                if cls is None:
                    continue
                rows = np.arange(a, b)
                out["K"][a:b, i] = r0 + int(round(g)) - rows
                out["J"][a:b, i] = rows - r0
                out["Y"][a:b, i] = y
                out["G"][a:b, i] = g
                out["F"][a:b, i] = cls
    return out


def _pm64_state(p, c: Ctx, which: str, minn: int = 3) -> np.ndarray:
    """One of the ``_pm64_events`` arrays, cached (all five are built in one pass)."""
    key = f"r2pm64_ev{minn}_"
    if key + which not in c.cached_keys():
        for k, v in _pm64_events(p, minn).items():
            c.get(key + k, lambda v=v: v)
    return c.get(key + which, lambda: _pm64_events(p, minn)[which])


def _pm64_balance(c: Ctx, pos: np.ndarray, other: np.ndarray) -> np.ndarray:
    """pos (scores of the names in a leg, NaN elsewhere) with the other regular payers given
    the constant that makes the payers' scores sum to zero over today's universe; 0 for
    everyone else. NaN on a session with no name in a leg."""
    u = c.univ
    leg = np.isfinite(pos) & u
    o = other & ~leg & u
    tot = np.where(leg, pos, np.float32(0.0)).sum(axis=1, dtype=np.float64)
    n_o = o.sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        k = np.where(n_o > 0, -tot / n_o, 0.0).astype(np.float32)
    s = np.where(leg, pos, np.where(o, k[:, None], np.float32(0.0))).astype(np.float32)
    s[leg.sum(axis=1) == 0] = np.nan
    return s


def _pm64_reg(p, c: Ctx, minn: int = 3, yq: float | None = None) -> np.ndarray:
    """The regular payers at row t; with ``yq``, only those whose yield Y is at or above that
    quantile of today's regular payers in the universe."""
    reg = np.isfinite(_pm64_state(p, c, "K", minn))
    if yq is not None:
        y = _pm64_state(p, c, "Y", minn)
        cut = np.nanquantile(np.where(reg & c.univ, y, np.nan), yq, axis=1)
        reg &= y >= cut[:, None]
    return reg


def dividend_month_premium(p, c: Ctx, lo: int = 1, hi: int = 20, form: str = "bin",
                           post: int = 0, pre: bool = True, minn: int = 3,
                           yq: float | None = None) -> np.ndarray:  # fmt: skip
    """Pre-ex leg: +1 (``form="bin"``) or +Y (``"yld"``) for regular payers with lo <= k <= hi
    sessions to the predicted ex-date; post-ex leg (``post`` > 0): -1 (or -Y) for the ``post``
    sessions from the last actual ex-date (J = 0 ... post - 1, the position taken at its
    close); the other regular payers balance the legs to zero; non-payers 0. ``pre=False``
    keeps the post leg only. ``yq``: only payers above this quantile of today's yield Y.
    ``form="ydm"``: Y x (1 in the window - the share of today's payers in it), no balancing,
    so the bet is graded by yield without a net tilt towards high yield."""
    k = _pm64_state(p, c, "K", minn)
    reg = _pm64_reg(p, c, minn, yq)
    w = _pm64_state(p, c, "Y", minn) if form in ("yld", "ydm") else np.ones_like(k)
    if form == "ydm":  # yield-graded, demeaned: Y x (in window - today's share in window)
        inn = reg & (k >= lo) & (k <= hi)
        n_in, n_reg = (inn & c.univ).sum(axis=1), (reg & c.univ).sum(axis=1)
        with np.errstate(invalid="ignore", divide="ignore"):
            share = np.where(n_reg > 0, n_in / n_reg, np.nan).astype(np.float32)
        w = np.minimum(w, np.float32(0.25))
        out = np.where(reg, w * (inn.astype(np.float32) - share[:, None]), np.float32(0.0))
        out = np.where(np.isfinite(out), out, np.float32(0.0)).astype(np.float32)
        out[n_in == 0] = np.nan
        return out
    leg = np.full_like(k, np.nan)
    if pre:
        leg = np.where(reg & (k >= lo) & (k <= hi), w, leg)
    if post:
        j = _pm64_state(p, c, "J", minn)
        leg = np.where(reg & (j >= 0) & (j < post) & ~np.isfinite(leg), -w, leg)
    return _pm64_balance(c, leg, reg)


def dividend_month_premium_gated(p, c: Ctx, cond: str, **kw) -> np.ndarray:
    """The score with the cross-section limited to a subset (names outside it neutral):
    ``payers`` (the regular payers, or those above the ``yq`` yield quantile: in the window
    against the other payers, everyone else out of the book), or a liquidity half
    (``small``/``large``, 63-session dollar volume through t-1) of those payers."""
    s = dividend_month_premium(p, c, **kw)
    reg = _pm64_reg(p, c, kw.get("minn", 3), kw.get("yq"))
    mask = reg if cond == "payers" else reg & _pm1_mask(p, c, cond)
    return ops.gate(s, mask)


def _pm64_ctrl(p, c: Ctx, which: str) -> np.ndarray:
    K = _pm64_state(p, c, "K")
    reg = np.isfinite(K)
    if which == "payer":  # regular payer (1) against everyone else (0)
        return np.where(c.univ, reg.astype(np.float32), np.nan).astype(np.float32)
    # annualised yield of the last regular dividend: Y x (252 / g); 0 for non-payers
    ay = _pm64_state(p, c, "Y") * (np.float32(252.0) / _pm64_state(p, c, "G"))
    ay = np.where(reg, np.minimum(ay, np.float32(0.25)), np.float32(0.0))
    if which == "yield":
        return np.where(c.univ, ay, np.nan).astype(np.float32)
    if which == "yield_rank":  # the yield among the regular payers only (used gated)
        return ops.gate(np.where(reg, ay, np.nan).astype(np.float32), reg)
    raise ValueError(which)


_PM64_VARIANTS: list[tuple] = [
    ("", "Regular payer whose predicted next ex-dividend date is 1-20 sessions ahead: +1; other regular payers balance to zero; non-payers 0 (catalogue main)", {}, "z"),
    ("__yld", "Main scaled by the last dividend's yield (dividend / close before its ex-date): +Y in the window, payers balance", {"form": "yld"}, "z"),
    ("__w10", "Main on a 10-session window: predicted ex-date 1-10 sessions ahead", {"hi": 10}, "z"),
    ("__exitpre", "Main, out the day before the predicted ex-date (2-20 sessions ahead, not held over it)", {"lo": 2}, "z"),
    ("__prepost10", "Main plus -1 for the 10 sessions from the actual ex-date (catalogue's post-ex leg)", {"post": 10}, "z"),
    ("__last3", "Doubt clause: only the last 3 sessions before the predicted ex-date (1-3 ahead)", {"hi": 3}, "z"),
    ("__k4to20", "Doubt clause: the window without its last 3 sessions (4-20 sessions ahead)", {"lo": 4}, "z"),
    ("__payers", "Main within regular payers only (non-payers out of the book)", {"cond": "payers"}, "z", {"gated": True}),
    ("__small", "Main within the less liquid half of the regular payers", {"cond": "small"}, "z", {"gated": True}),
    ("__large", "Main within the more liquid half of the regular payers", {"cond": "large"}, "z", {"gated": True}),
    ("__hiyld", "Main among the top-third yield regular payers only (others 0)", {"yq": 2 / 3}, "z"),
    ("__ann", "Main with annual payers admitted (2 regular dividends in 400 sessions suffice)", {"minn": 2}, "z"),
    ("__ctrl_post10", "Control: the post-ex leg alone, -1 for the 10 sessions from the actual ex-date, payers balance", {"post": 10, "pre": False}, "z"),
    ("__ctrl_payer", "Control: regular dividend payer (1) against non-payers (0)", {"ctrl": "payer"}, "z"),
    ("__ctrl_yield", "Control: annualised dividend yield level of the regular payers (non-payers 0)", {"ctrl": "yield"}, "z"),
    ("__ctrl_yield_rank", "Control: annualised dividend yield rank within the regular payers", {"ctrl": "yield_rank"}, "rank", {"gated": True}),
]  # fmt: skip

# after batch 1 (h0 gross, styled): the catalogue main earns 0.23 (2012-14 1.38, 2015-18
# -0.67, 2019-21 0.42); the yield carries it: yield-scaled 0.41, top-third yield payers 1.09
# (subset IC t 3.1); the last 3 days alone 0.27, the window without them 0.10; post-ex leg
# adds nothing (0.08 with it); halves: large 0.27, small 0.06. So: around the high-yield
# payers, the yield cut (plateau), the window, the doubt clause and size within them
_HY = {"yq": 2 / 3}
_PM64_VARIANTS += [
    ("__hiyld_payers", "Top-third yield regular payers only, in the window against the other top-third payers (everyone else out of the book)", {**_HY, "cond": "payers"}, "z", {"gated": True}),
    ("__yq50", "Main among the top-half yield regular payers only (others 0)", {"yq": 0.5}, "z"),
    ("__yq80", "Main among the top-fifth yield regular payers only (others 0)", {"yq": 0.8}, "z"),
    ("__hiyld_yld", "Top-third yield payers, scaled by the yield (+Y in the window, payers balance)", {**_HY, "form": "yld"}, "z"),
    ("__hiyld_last3", "Top-third yield payers, last 3 sessions before the predicted ex-date only", {**_HY, "hi": 3}, "z"),
    ("__hiyld_k4to20", "Top-third yield payers, 4-20 sessions before the predicted ex-date", {**_HY, "lo": 4}, "z"),
    ("__hiyld_w10", "Top-third yield payers, predicted ex-date 1-10 sessions ahead", {**_HY, "hi": 10}, "z"),
    ("__hiyld_w30", "Top-third yield payers, predicted ex-date 1-30 sessions ahead", {**_HY, "hi": 30}, "z"),
    ("__hiyld_exitpre", "Top-third yield payers, out the day before the predicted ex-date (2-20 ahead)", {**_HY, "lo": 2}, "z"),
    ("__hiyld_prepost10", "Top-third yield payers, plus -1 for the 10 sessions from the actual ex-date", {**_HY, "post": 10}, "z"),
    ("__hiyld_small", "Top-third yield payers, less liquid half only", {**_HY, "cond": "small"}, "z", {"gated": True}),
    ("__hiyld_large", "Top-third yield payers, more liquid half only", {**_HY, "cond": "large"}, "z", {"gated": True}),
    ("__ctrl_hiyld_post10", "Control: top-third yield payers, the post-ex leg alone (-1 for the 10 sessions from the actual ex-date)", {**_HY, "post": 10, "pre": False}, "z"),
]  # fmt: skip


# after batch 2: the high-yield book holds on every nearby setting (top half 0.86, third 1.09,
# fifth 1.03; payers-only 1.05; yield-scaled 1.13); it is not the last 3 days (0.53 against
# 0.91 without them); both halves earn (small 0.96, large 0.72); the window lengthens well
# (10: 0.79, 20: 1.09, 30: 1.28), as the event study shows high-yield payers ahead 21-30
# sessions out too. So: the window's edge (40), the 30-session window without its last 3 days,
# yield-graded without a cut, and the 30-session window's payers-only and yield-scaled forms
_PM64_VARIANTS += [
    ("__hiyld_w40", "Top-third yield payers, predicted ex-date 1-40 sessions ahead (the window's edge)", {**_HY, "hi": 40}, "z"),
    ("__hiyld_w30_k4", "Top-third yield payers, 4-30 sessions before the predicted ex-date (doubt clause on the 30-session window)", {**_HY, "lo": 4, "hi": 30}, "z"),
    ("__ydm", "All regular payers, yield-graded without a cut: Y x (in the 20-session window - share of payers in it)", {"form": "ydm"}, "z"),
    ("__hiyld_w30_payers", "Top-third yield payers only (others out of the book), window 1-30 sessions", {**_HY, "hi": 30, "cond": "payers"}, "z", {"gated": True}),
    ("__hiyld_w30_yld", "Top-third yield payers, window 1-30 sessions, scaled by the yield", {**_HY, "hi": 30, "form": "yld"}, "z"),
]  # fmt: skip


def _pm64_register(suffix: str, desc: str, kw: dict, transform: str, opts: dict | None = None):
    kw = dict(kw)
    fn = dividend_month_premium
    if "ctrl" in kw:
        which = kw.pop("ctrl")
        fn, kw = (lambda p, c, which=which: _pm64_ctrl(p, c, which)), {}
    elif "cond" in kw:
        fn = dividend_month_premium_gated

    @alpha(_PM64 + suffix, "PM", _PM64_ID, desc, horizon="1m", transform=transform,
           **(opts or {}))  # fmt: skip
    def _fn(p, c, kw=kw, fn=fn):
        return fn(p, c, **kw)


for _v in _PM64_VARIANTS:
    _pm64_register(*_v)
