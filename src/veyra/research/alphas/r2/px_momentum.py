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
            prices.scan()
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
