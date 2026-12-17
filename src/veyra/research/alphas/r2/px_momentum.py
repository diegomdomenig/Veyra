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
