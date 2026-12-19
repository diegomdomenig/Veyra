"""Round-2 alphas from the px_short catalogue (docs/alpha_research/ideas/px_short.md).

PS3 ``rev_open_to_open``: reversal measured to today's open. At 15:30 the open of t is a fresh
daily datum; a reversal built on the open-to-open return includes today's overnight gap, which
a close-to-close signal ending at t-1 cannot see. Report:
docs/alpha_research/reports/px_short/PS3.md.

Timing (decision 1): a score for session t may use the open and ``r_on`` of t, the 15:30
snapshot of t (``Ctx.snap``: ``r_id_1530``, ``volume_1530``, ...) and full daily bars of
sessions up to t-1. Every full-day series below (``lr``, ``lr_id``, close, VWAP, the
``suspect`` flag) is read through ``ops.delay(., 1)``; the volatility scale sigma(t-1) uses
industry-relative returns of t-64 .. t-2 (the catalogue's sigma(d) with d = t-1 never includes
bar d).

Notation (catalogue): x = industry-relative log return (minus the equal-weighted 2-digit SIC
mean over members that day; the all-member mean where fewer than 5 valid names share the
SIC), x_on, x_id the same for the overnight and open-to-close legs. Bars flagged ``suspect``
are NaN. The overnight leg of t cannot use the ``suspect`` flag of t (it is derived from the
full-day return); the +-6 clip bounds a bad gap instead.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "PS"
_LN5 = float(np.log(5.0))


# --------------------------------------------------------------------------- building blocks


def _ind_rel(p, c: Ctx, v: np.ndarray) -> np.ndarray:
    """v minus the equal-weighted mean of v over members with the same 2-digit SIC that row
    (the all-member mean where fewer than 5 valid members share it). Row t uses row t of v
    and the membership of t only."""
    out = np.full(v.shape, np.nan)
    sic, mem = c.sic, p.member
    for t in range(v.shape[0]):
        ok = mem[t] & np.isfinite(v[t]) & (sic[t] >= 0)
        if ok.sum() < 5:
            continue
        g = sic[t, ok].astype(np.int64)
        s = np.bincount(g, weights=v[t, ok], minlength=100)
        n = np.bincount(g, minlength=100)
        allm = v[t, ok].mean()
        with np.errstate(invalid="ignore", divide="ignore"):
            gm = np.where(n >= 5, s / np.maximum(n, 1), allm)
        gi = np.clip(sic[t].astype(np.int64), 0, None)
        out[t] = np.where(sic[t] >= 0, v[t] - gm[gi], v[t] - allm)
    return out


def _clean(p, x: np.ndarray) -> np.ndarray:
    """A full-day series with ``suspect`` bars set to NaN, delayed one row (row t holds t-1)."""
    return ops.delay(np.where(p.suspect, np.nan, x), 1)


def x_prev(p, c: Ctx) -> np.ndarray:
    """x(t-1): industry-relative close-to-close log return of t-1, on row t."""
    return c.get("r2ps_x1", lambda: _ind_rel(p, c, _clean(p, c.lr)))


def xid_prev(p, c: Ctx) -> np.ndarray:
    """x_id(t-1): industry-relative open-to-close log return of t-1, on row t."""
    return c.get("r2ps_xid1", lambda: _ind_rel(p, c, _clean(p, c.lr_id)))


def xon_prev(p, c: Ctx) -> np.ndarray:
    """x_on(t-1), on row t."""
    return c.get("r2ps_xon1", lambda: _ind_rel(p, c, _clean(p, c.lr_on)))


def xon_now(p, c: Ctx) -> np.ndarray:
    """x_on(t): industry-relative overnight log return into the open of t (known at 09:30).
    Gaps beyond 5x either way are NaN (the bound ``suspect`` uses, on the gap alone)."""

    def f():
        v = c.lr_on
        return _ind_rel(p, c, np.where(np.abs(v) > _LN5, np.nan, v))

    return c.get("r2ps_xon0", f)


def xl_now(p, c: Ctx) -> np.ndarray:
    """Industry-relative log return open(t) -> 15:30(t) (``r_id_1530``)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.log1p(c.r_id_1530)
        return _ind_rel(p, c, np.where(np.abs(v) > _LN5, np.nan, v))

    return c.get("r2ps_xl0", f)


def cvx_prev(p, c: Ctx) -> np.ndarray:
    """cvx(t-1): industry-relative ln(close/VWAP) of t-1, on row t."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            cv = np.log(p.close.astype(np.float64) / p.vwap.astype(np.float64))
        cv = np.where(np.isfinite(cv) & (np.abs(cv) < 0.5), cv, np.nan)
        return _ind_rel(p, c, _clean(p, cv))

    return c.get("r2ps_cvx1", f)


def sig(p, c: Ctx, leg: str = "all") -> np.ndarray:
    """sigma(t-1) on row t: std of the leg's x over t-64 .. t-2 (at least 40 valid)."""
    src = {"all": x_prev, "id": xid_prev, "on": xon_prev}[leg]
    return c.get(f"r2ps_sig_{leg}", lambda: ops.delay(ops.ts_std(src(p, c), 63, 40), 1))


def _cl(v: np.ndarray) -> np.ndarray:
    return np.clip(v, -6.0, 6.0)


def oo_move(p, c: Ctx, k: int) -> np.ndarray:
    """Industry-relative open-to-open log move O*(t) - O*(t-k):
    x_on(t) + sum_{j=1..k-1} x(t-j) + x_id(t-k). Needs every leg valid."""
    m = xon_now(p, c) + ops.delay(xid_prev(p, c), k - 1)
    for j in range(1, k):
        m = m + ops.delay(x_prev(p, c), j - 1)
    return m


def av1530(p, c: Ctx) -> np.ndarray:
    """Abnormal 09:30-15:30 dollar volume of t: ln(volume_1530 * vwap_1530) minus its mean
    over t-63 .. t-1 (at least 40; like with like, the same window on earlier days), minus
    the cross-sectional median over members."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            ld = np.log(
                c.snap("volume_1530").astype(np.float64) * c.snap("vwap_1530").astype(np.float64)
            )
        ld = np.where(np.isfinite(ld), ld, np.nan)
        a = ld - ops.delay(ops.ts_mean(ld, 63, 40), 1)
        a = np.where(p.member, a, np.nan)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(a, axis=1)
        return a - med[:, None]

    return c.get("r2ps_av1530", f)


def _div(a, b):
    with np.errstate(invalid="ignore", divide="ignore"):
        r = a / b
    return np.where(np.isfinite(r), r, np.nan)


# --------------------------------------------------------------------------- PS3


def _ps3(suffix: str, desc: str, horizon: str = "1-2d", **kw):
    return alpha(f"r2_ps3_rev_open_to_open{suffix}", FAMILY, "PS3", desc, horizon=horizon, **kw)


def _oo(k: int):
    def fn(p, c):
        return -_cl(_div(oo_move(p, c, k), sig(p, c) * np.sqrt(k)))

    return fn


_ps3(
    "",
    "Minus the 1-day open-to-open residual move (x_id of t-1 plus today's gap) over "
    "sigma: reversal measured to today's open (catalogue main)",
)(_oo(1))
_ps3("__k3", "Minus the 3-day open-to-open residual move over sigma*sqrt(3)", horizon="3-5d")(
    _oo(3)
)
_ps3("__k5", "Minus the 5-day open-to-open residual move over sigma*sqrt(5)", horizon="3-5d")(
    _oo(5)
)


@_ps3(
    "__cc1",
    "Benchmark: minus the close-to-close residual return of t-1 over sigma "
    "(what PS3 must beat on the close panel)",
)
def _cc1(p, c):
    return -_cl(_div(x_prev(p, c), sig(p, c)))


@_ps3(
    "__cc5",
    "Benchmark: minus the 5-day close-to-close residual move to t-1 over sigma*sqrt(5)",
    horizon="3-5d",
)
def _cc5(p, c):
    m = x_prev(p, c)
    for j in range(1, 5):
        m = m + ops.delay(x_prev(p, c), j)
    return -_cl(_div(m, sig(p, c) * np.sqrt(5)))


@_ps3(
    "__gap",
    "Minus today's residual gap alone, z_on(t) = x_on(t)/sigma_on: does the gap "
    "revert or continue?",
)
def _gap(p, c):
    return -_cl(_div(xon_now(p, c), sig(p, c, "on")))


@_ps3(
    "__gap_small",
    "Minus z_on(t) where |z_on(t)| < 2, neutral elsewhere: small gaps "
    "without news (catalogue variant)",
    gated=True,
)
def _gap_small(p, c):
    z = _div(xon_now(p, c), sig(p, c, "on"))
    return ops.gate(-z, np.abs(z) < 2)


@_ps3(
    "__legs",
    "Minus (z_id(t-1) + z_on(t)), each leg over its own sigma: equal surprise "
    "weight for the gap and yesterday's session",
)
def _legs(p, c):
    return -_cl(_div(xid_prev(p, c), sig(p, c, "id")) + _div(xon_now(p, c), sig(p, c, "on")))


@_ps3(
    "__o2l",
    "Minus the residual move from the open of t-1 to 15:30 of t over sigma: the "
    "PS3 window extended to the decision time",
)
def _o2l(p, c):
    return -_cl(_div(xid_prev(p, c) + xon_now(p, c) + xl_now(p, c), sig(p, c)))


@_ps3(
    "__c2l",
    "Benchmark: minus the residual move close(t-1) -> 15:30(t) over sigma "
    "(today only, the freshest reversal at 15:30)",
)
def _c2l(p, c):
    return -_cl(_div(xon_now(p, c) + xl_now(p, c), sig(p, c)))


@_ps3(
    "__v2o",
    "Minus the residual move from the VWAP of t-1 to the open of t (cvx of t-1 "
    "plus today's gap) over sigma: late-day pressure and the gap",
)
def _v2o(p, c):
    return v2o_score(p, c)


@_ps3(
    "__quiet",
    "Catalogue main only where today's 09:30-15:30 dollar volume is below the "
    "cross-sectional median of its own norm: a gap without volume is pressure, not news",
    gated=True,
)
def _quiet(p, c):
    return ops.gate(_oo(1)(p, c), av1530(p, c) < 0)


@_ps3(
    "__loud",
    "Catalogue main only where today's 09:30-15:30 dollar volume is at or above "
    "the median of its own norm (mirror of __quiet)",
    gated=True,
)
def _loud(p, c):
    return ops.gate(_oo(1)(p, c), av1530(p, c) >= 0)


def _half(p, c: Ctx) -> np.ndarray:
    """Liquidity rank in [-0.5, 0.5] of the 63-session mean dollar volume through t-1."""
    return c.get("r2ps_liq1", lambda: ops.delay(c.liq_rank(63), 1))


# ---- batch 2: the gap of t carries the fresh signal (see the report, section 3)


def _zgap(p, c: Ctx) -> np.ndarray:
    return _div(xon_now(p, c), sig(p, c, "on"))


@_ps3(
    "__l1530",
    "Diagnostic: minus the residual open -> 15:30 move of t alone, over "
    "sigma_id (the leg after the measurement point)",
)
def _l1530(p, c):
    return -_cl(_div(xl_now(p, c), sig(p, c, "id")))


@_ps3(
    "__gap_held",
    "Minus z_on(t) where the open -> 15:30 move of t went the gap's way "
    "(the gap held or extended by 15:30), neutral elsewhere",
    gated=True,
)
def _gap_held(p, c):
    z, l_ = _zgap(p, c), xl_now(p, c)
    return ops.gate(-_cl(z), np.sign(l_) == np.sign(z))


@_ps3(
    "__gap_faded",
    "Minus z_on(t) where the open -> 15:30 move of t went against the gap "
    "(it began to fill), neutral elsewhere (mirror of __gap_held)",
    gated=True,
)
def _gap_faded(p, c):
    z, l_ = _zgap(p, c), xl_now(p, c)
    return ops.gate(-_cl(z), np.sign(l_) == -np.sign(z))


@_ps3(
    "__gap_quiet",
    "Minus z_on(t) where 09:30-15:30 dollar volume of t is below the median "
    "of its own norm: a gap without volume is pressure",
    gated=True,
)
def _gap_quiet(p, c):
    return ops.gate(-_cl(_zgap(p, c)), av1530(p, c) < 0)


@_ps3(
    "__gap_loud",
    "Minus z_on(t) where 09:30-15:30 dollar volume of t is at or above the "
    "median of its own norm (mirror of __gap_quiet)",
    gated=True,
)
def _gap_loud(p, c):
    return ops.gate(-_cl(_zgap(p, c)), av1530(p, c) >= 0)


_ps3(
    "__k2",
    "Minus the 2-day open-to-open residual move over sigma*sqrt(2) (plateau check)",
    horizon="1-3d",
)(_oo(2))
_ps3(
    "__k4",
    "Minus the 4-day open-to-open residual move over sigma*sqrt(4) (plateau check)",
    horizon="3-5d",
)(_oo(4))


@_ps3(
    "__cc3",
    "Benchmark: minus the 3-day close-to-close residual move to t-1 over "
    "sigma*sqrt(3) (what __k3 must beat)",
    horizon="3-5d",
)
def _cc3(p, c):
    m = x_prev(p, c) + ops.delay(x_prev(p, c), 1) + ops.delay(x_prev(p, c), 2)
    return -_cl(_div(m, sig(p, c) * np.sqrt(3)))


@_ps3(
    "__o2l_k3",
    "Minus the residual move from the open of t-3 to 15:30 of t over "
    "sigma*sqrt(3): __k3 extended to the decision time",
    horizon="3-5d",
)
def _o2l_k3(p, c):
    return -_cl(_div(oo_move(p, c, 3) + xl_now(p, c), sig(p, c) * np.sqrt(3)))


# ---- batch 3: VWAP(t-1) -> open(t) carries the most (see the report, section 3)


def v2o_score(p, c: Ctx) -> np.ndarray:
    """Minus (cvx(t-1) + x_on(t)) / sigma(t-1), clipped at +-6."""
    return -_cl(_div(cvx_prev(p, c) + xon_now(p, c), sig(p, c)))


@_ps3(
    "__cvx",
    "Diagnostic: minus cvx(t-1) alone over sigma (yesterday's close against its "
    "VWAP, traded a day later): the other half of __v2o",
)
def _cvx(p, c):
    return -_cl(_div(cvx_prev(p, c), sig(p, c)))


@_ps3(
    "__v2l",
    "Minus the residual move from the VWAP of t-1 to 15:30 of t over sigma: "
    "__v2o extended to the decision time",
)
def _v2l(p, c):
    return -_cl(_div(cvx_prev(p, c) + xon_now(p, c) + xl_now(p, c), sig(p, c)))


@_ps3(
    "__v2o_k3",
    "__v2o plus __k3 (both in sigma units): fresh pressure and the 3-day open-to-open move",
    horizon="1-5d",
)
def _v2o_k3(p, c):
    return v2o_score(p, c) + _oo(3)(p, c)


@_ps3(
    "__v2o_top",
    "__v2o within the more liquid half (63-session dollar volume through "
    "t-1): mostly names with a tick VWAP",
    gated=True,
)
def _v2o_top(p, c):
    return ops.gate(v2o_score(p, c), _half(p, c) >= 0)


@_ps3(
    "__v2o_bottom",
    "__v2o within the less liquid half: mostly names whose VWAP falls back to the daily bar",
    gated=True,
)
def _v2o_bottom(p, c):
    return ops.gate(v2o_score(p, c), _half(p, c) < 0)


_ps3("__v2o_vol", "__v2o sized by volatility (scale='vol')", scale="vol")(v2o_score)


@_ps3(
    "__v2o_rank",
    "Rank blend of the two legs of __v2o: R(-cvx(t-1)/sigma) + R(-z_on(t)); "
    "equal weight for yesterday's late pressure and today's gap, whatever their scales",
)
def _v2o_rank(p, c):
    a = c.rank(-_cl(_div(cvx_prev(p, c), sig(p, c))))
    b = c.rank(-_cl(_zgap(p, c)))
    return a + b


@_ps3(
    "__v2o_rank_held",
    "__v2o_rank with the gap leg only where the gap held or extended "
    "to 15:30 (rank 0 where it began to fill): __gap_held showed faded gaps carry nothing",
)
def _v2o_rank_held(p, c):
    a = c.rank(-_cl(_div(cvx_prev(p, c), sig(p, c))))
    z, l_ = _zgap(p, c), xl_now(p, c)
    g = c.rank(np.where(np.sign(l_) == np.sign(z), -_cl(z), np.where(np.isfinite(z), 0.0, np.nan)))
    return a + g


# --------------------------------------------------------------------------- PS6
# PS6 ``rev_ex_jump``: revert the ordinary days, follow the jump days. Report:
# docs/alpha_research/reports/px_short/PS6.md. Bars d = t-1 ... t-k (full daily bars, so
# every series is delayed one row); the ``__1530`` variants add the partial day t, cut at
# 15:30. z(d) = clip(x(d)/sigma(d), +-6) with sigma(d) the std of x over d-63 .. d-1.
# av(d) = ln dv(d) minus its mean over d-63 .. d-1 (at least 40; the mean of log dollar
# volume stands in for the log of the catalogue's median ADV), minus the cross-sectional
# median over members on d. A jump day has |z| > thr and av > avthr.


def _ps6(suffix: str, desc: str, horizon: str = "3-5d", **kw):
    return alpha(f"r2_ps6_rev_ex_jump{suffix}", FAMILY, "PS6", desc, horizon=horizon, **kw)


def ps6_z1(p, c: Ctx) -> np.ndarray:
    """z(t-1) on row t: x(t-1)/sigma(t-1), clipped at +-6."""
    return c.get("r2ps6_z1", lambda: _cl(_div(x_prev(p, c), sig(p, c))))


def ps6_av1(p, c: Ctx) -> np.ndarray:
    """av(t-1) on row t: abnormal full-day dollar volume of t-1 against its own 63-session
    norm, minus the cross-sectional median over members."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            ld = np.log(p.dv.astype(np.float64))
        ld = np.where(np.isfinite(ld), ld, np.nan)
        a = ld - ops.delay(ops.ts_mean(ld, 63, 40), 1)
        a = np.where(p.member, a, np.nan)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(a, axis=1)
        return ops.delay(a - med[:, None], 1)

    return c.get("r2ps6_av1", f)


def ps6_z0(p, c: Ctx) -> np.ndarray:
    """z of the partial day t on row t: industry-relative close(t-1) -> 15:30(t) move over
    sigma(t) (std of x over t-63 .. t-1), clipped at +-6."""

    def f():
        s0 = ops.ts_std(x_prev(p, c), 63, 40)
        return _cl(_div(xon_now(p, c) + xl_now(p, c), s0))

    return c.get("r2ps6_z0", f)


def ps6_days(p, c: Ctx, k: int, now: bool = False) -> list[tuple[np.ndarray, np.ndarray]]:
    """(z, av) of the k most recent days, newest first: t-1 ... t-k, or with ``now`` the
    partial day t (09:30-15:30 volume against its own norm) followed by t-1 ... t-k+1."""
    z1, a1 = ps6_z1(p, c), ps6_av1(p, c)
    if now:
        out = [(ps6_z0(p, c), av1530(p, c))]
        return out + [(ops.delay(z1, j), ops.delay(a1, j)) for j in range(k - 1)]
    return [(ops.delay(z1, j), ops.delay(a1, j)) for j in range(k)]


def ps6_parts(
    p, c: Ctx, k: int = 5, thr: float = 3.0, avthr: float | None = 0.7, now: bool = False,
    vol_side: str = "loud", split_today: bool = True,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:  # fmt: skip
    """(D, Jmp, n_jumps): D = sum of z over ordinary days, Jmp = sum of z over jump days,
    n_jumps their count. ``avthr`` None drops the volume condition; ``vol_side`` "quiet"
    flips it (jumps with av <= avthr). ``split_today`` False (with ``now``) counts the
    partial day t as ordinary whatever its size and volume. D is NaN when the newest day is missing or fewer
    than k-1 days are valid; missing older days count 0."""
    days = ps6_days(p, c, k, now)
    D = np.zeros(days[0][0].shape)
    J = np.zeros_like(D)
    nj = np.zeros_like(D)
    nv = np.zeros_like(D)
    for i, (z, a) in enumerate(days):
        ok = np.isfinite(z)
        big = ok & (np.abs(z) > thr)
        if now and i == 0 and not split_today:
            big &= False
        if avthr is not None:
            with np.errstate(invalid="ignore"):
                big &= (a > avthr) if vol_side == "loud" else (a <= avthr)
        D += np.where(ok & ~big, z, 0.0)
        J += np.where(big, z, 0.0)
        nj += big
        nv += ok
    bad = ~np.isfinite(days[0][0]) | (nv < k - 1)
    D[bad] = np.nan
    J[bad] = np.nan
    nj[bad] = np.nan
    return D, J, nj


def _ps6_score(k=5, gamma=0.5, thr=3.0, avthr=0.7, now=False, split_today=True):
    def fn(p, c):
        D, J, _ = ps6_parts(p, c, k, thr, avthr, now, split_today=split_today)
        return -D / np.sqrt(k) + gamma * J

    return fn


def _ps6_jmp(k=5, thr=3.0, avthr=0.7, vol_side="loud"):
    """Jump term alone, held where the stock had at least one jump in the window."""

    def fn(p, c):
        _, J, nj = ps6_parts(p, c, k, thr, avthr, vol_side=vol_side)
        with np.errstate(invalid="ignore"):
            return ops.gate(J, nj > 0)

    return fn


_ps6(
    "",
    "Minus the sum of z over ordinary days of the last 5 (over sqrt 5) plus 0.5 x the sum "
    "of z over jump days (|z| > 3 on dollar volume > 2x norm): catalogue main",
)(_ps6_score())
_ps6("__g0", "PS6 with gamma = 0: reversal of the ordinary days only, jump days ignored")(
    _ps6_score(gamma=0.0)
)
_ps6("__g1", "PS6 with gamma = 1: follow jump days at full weight")(_ps6_score(gamma=1.0))
_ps6(
    "__gm05",
    "PS6 with gamma = -0.5: jump days revert too (PS3 found loud gaps revert more)",
)(_ps6_score(gamma=-0.5))
_ps6("__novol", "PS6 main without the volume condition (jumps = |z| > 3 alone)")(
    _ps6_score(avthr=None)
)
_ps6("__t25", "PS6 main with jump threshold |z| > 2.5")(_ps6_score(thr=2.5))
_ps6("__t4", "PS6 main with jump threshold |z| > 4")(_ps6_score(thr=4.0))
_ps6("__k10", "PS6 main over the last 10 days", horizon="5-10d")(_ps6_score(k=10))
_ps6(
    "__1530",
    "PS6 main on the 15:30 panel: day t (close t-1 -> 15:30, 09:30-15:30 volume against its "
    "own norm) and t-1 .. t-4",
)(_ps6_score(now=True))


@_ps6(
    "__all",
    "Benchmark: minus the sum of z over all of the last 5 days over sqrt 5 (PS6 without the "
    "split, same per-day scaling)",
)
def _ps6_all(p, c):
    D, J, _ = ps6_parts(p, c, 5)
    return -(D + J) / np.sqrt(5)


@_ps6(
    "__z5",
    "Benchmark: catalogue -Z_5, minus the 5-day residual move to t-1 over sigma(t-5)*sqrt 5, "
    "clipped at +-6",
)
def _ps6_z5(p, c):
    x = x_prev(p, c)
    m = ops.ts_sum(x, 5, 4) + np.where(np.isfinite(x), 0.0, np.nan)
    return -_cl(_div(m, ops.delay(sig(p, c), 4) * np.sqrt(5)))


_ps6(
    "__jmp",
    "Jump term alone: + sum of z over jump days of the last 5, neutral for names without a "
    "jump (does the heavy-volume jump drift or revert?)",
    gated=True,
)(_ps6_jmp())
_ps6(
    "__jmp_novol",
    "Jump term alone without the volume condition (|z| > 3 on any volume), neutral elsewhere",
    gated=True,
)(_ps6_jmp(avthr=None))
_ps6(
    "__jmp_quiet",
    "Jump term alone for quiet jumps (|z| > 3 on dollar volume at or below its norm), "
    "neutral elsewhere: mirror of the volume condition",
    gated=True,
)(_ps6_jmp(avthr=0.0, vol_side="quiet"))


@_ps6(
    "__jmp21",
    "Heavy-volume jumps of the last 21 days carried with linear decay, + z (drift over weeks, "
    "as after news), neutral elsewhere",
    horizon="2-4w",
    gated=True,
)
def _ps6_jmp21(p, c):
    z1, a1 = ps6_z1(p, c), ps6_av1(p, c)
    s = np.zeros(z1.shape)
    any_ = np.zeros(z1.shape, dtype=bool)
    for j in range(21):
        z, a = ops.delay(z1, j), ops.delay(a1, j)
        with np.errstate(invalid="ignore"):
            big = np.isfinite(z) & (np.abs(z) > 3.0) & (a > 0.7)
        s += np.where(big, (1 - j / 21) * z, 0.0)
        any_ |= big
    return ops.gate(s, any_)


# ---- batch 2: the 15:30 reading against its own benchmark, the volume condition, size


@_ps6(
    "__1530_all",
    "Benchmark at the same timing as __1530: minus the sum of z over day t (to 15:30) and "
    "t-1 .. t-4 over sqrt 5, no split",
)
def _ps6_1530_all(p, c):
    D, J, _ = ps6_parts(p, c, 5, now=True)
    return -(D + J) / np.sqrt(5)


_ps6("__1530_g0", "__1530 with gamma = 0: jump days dropped, not followed")(
    _ps6_score(gamma=0.0, now=True)
)
_ps6("__1530_g1", "__1530 with gamma = 1")(_ps6_score(gamma=1.0, now=True))
_ps6("__1530_vol", "__1530 sized by volatility (scale='vol')", scale="vol")(_ps6_score(now=True))
_ps6(
    "__1530_old",
    "__1530 with today's partial day always reverted (split only t-1 .. t-4): should a loud "
    "jump of today be followed, or does it revert like PS3's loud gaps?",
)(_ps6_score(now=True, split_today=False))
_ps6("__av04", "PS6 main with the volume condition av > 0.4 (1.5x norm)")(_ps6_score(avthr=0.4))
_ps6("__av1", "PS6 main with the volume condition av > 1.0 (2.7x norm)")(_ps6_score(avthr=1.0))
_ps6("__g2", "PS6 main with gamma = 2 (is the gamma plateau still rising?)")(_ps6_score(gamma=2.0))


@_ps6("__1530_top", "__1530 within the more liquid half (63-session dollar volume)", gated=True)
def _ps6_1530_top(p, c):
    return ops.gate(_ps6_score(now=True)(p, c), _half(p, c) >= 0)


@_ps6("__1530_bot", "__1530 within the less liquid half", gated=True)
def _ps6_1530_bot(p, c):
    return ops.gate(_ps6_score(now=True)(p, c), _half(p, c) < 0)


# ---- batch 3: the lookback at 15:30 (PS3 found k = 2-3 best for plain reversal)

_ps6("__1530_k3", "__1530 over day t and t-1, t-2 (k = 3)", horizon="1-3d")(
    _ps6_score(k=3, now=True)
)
_ps6("__1530_k10", "__1530 over day t and t-1 .. t-9 (k = 10)", horizon="5-10d")(
    _ps6_score(k=10, now=True)
)


# --------------------------------------------------------------------------- PS11
# PS11 ``voltime_rev``: reversal on a volume clock. Report:
# docs/alpha_research/reports/px_short/PS11.md. The lookback is m ADV-days of traded
# volume, not a number of sessions: walk back from the newest day d adding
# q_j = dv(d-j)/ADV(d) until the sum reaches m (at most 15 days; the last day is taken in
# proportion), X = sum of x over that span, score = -X/(sigma(d)*sqrt m), clipped at +-6.
# ADV(d) = median dollar volume over d-63 .. d-1 (at least 40). Close panel: d = t-1, every
# series delayed one row. ``__1530``: d = t, the newest day is close(t-1) -> 15:30(t) with
# q_0 = 09:30-15:30 dollar volume of t / ADV(t) (the share of a normal full day's volume
# traded so far; the clock has run about two thirds of a day by 15:30), then t-1, t-2, ...
# The benchmark -Z_5 uses the same x, sigma(d) and timing over 5 sessions.

_PS11_N = 15


def _ps11(suffix: str, desc: str, horizon: str = "3-5d", **kw):
    return alpha(f"r2_ps11_voltime_rev{suffix}", FAMILY, "PS11", desc, horizon=horizon, **kw)


def _ts_median(x: np.ndarray, w: int, min_periods: int) -> np.ndarray:
    """Median of the finite values among the last w rows (at least ``min_periods``)."""

    def med(v):
        ok = np.isfinite(v)
        s = np.sort(np.where(ok, v, np.inf), axis=2)
        n = ok.sum(axis=2)
        lo = np.take_along_axis(s, np.clip((n - 1) // 2, 0, None)[..., None], 2)[..., 0]
        hi = np.take_along_axis(s, np.clip(n // 2, 0, None)[..., None], 2)[..., 0]
        return 0.5 * (lo + hi)

    return ops._windowed(x, w, med, min_periods)


def ps11_dv(p, c: Ctx) -> np.ndarray:
    """Full-day dollar volume, NaN where missing or negative."""
    return c.get("r2ps11_dv", lambda: np.where(p.dv >= 0, p.dv.astype(np.float64), np.nan))


def ps11_adv(p, c: Ctx, kind: str = "med") -> np.ndarray:
    """ADV(t) on row t from full-day dollar volume over t-63 .. t-1 (at least 40): the
    median (``med``, the catalogue's), exp of the mean log (``geo``, PS6's norm) or the
    arithmetic mean (``mean``: a normal week of q then sums to about 5, where the median
    makes it about 6)."""

    def f():
        dv = ps11_dv(p, c)
        if kind == "med":
            return ops.delay(_ts_median(dv, 63, 40), 1)
        if kind == "mean":
            return ops.delay(ops.ts_mean(dv, 63, 40), 1)
        with np.errstate(divide="ignore", invalid="ignore"):
            ld = np.log(dv)
        ld = np.where(np.isfinite(ld), ld, np.nan)
        return np.exp(ops.delay(ops.ts_mean(ld, 63, 40), 1))

    return c.get(f"r2ps11_adv_{kind}", f)


def ps11_dv1530(p, c: Ctx) -> np.ndarray:
    """09:30-15:30 dollar volume of t (``volume_1530 * vwap_1530``)."""

    def f():
        v = c.snap("volume_1530").astype(np.float64) * c.snap("vwap_1530").astype(np.float64)
        return np.where(np.isfinite(v) & (v >= 0), v, np.nan)

    return c.get("r2ps11_dv1530", f)


def ps11_share1530(p, c: Ctx) -> np.ndarray:
    """The stock's usual share of a full day's dollar volume traded by 15:30: exp of the mean
    of ln(dv1530/dv) over t-63 .. t-1 (at least 40). Used only to turn today's partial
    volume into a full-day equivalent for the av_5 subset."""

    def f():
        with np.errstate(divide="ignore", invalid="ignore"):
            lr = np.log(ps11_dv1530(p, c) / ps11_dv(p, c))
        lr = np.where(np.isfinite(lr), lr, np.nan)
        return np.exp(ops.delay(ops.ts_mean(lr, 63, 40), 1))

    return c.get("r2ps11_sh1530", f)


def ps11_x0(p, c: Ctx) -> np.ndarray:
    """Industry-relative close(t-1) -> 15:30(t) log move of t."""
    return c.get("r2ps11_x0", lambda: xon_now(p, c) + xl_now(p, c))


def ps11_sig(p, c: Ctx, now: bool) -> np.ndarray:
    """sigma(d): std of x over d-63 .. d-1 (at least 40), d = t (``now``) or t-1."""
    if now:
        return c.get("r2ps11_sig0", lambda: ops.ts_std(x_prev(p, c), 63, 40))
    return sig(p, c)


def ps11_days(p, c: Ctx, now: bool, n: int = _PS11_N, adv: str = "med"):
    """Yield (x, q) for the n newest days, newest first (q = dollar volume / ADV(d)). Arrays
    are built one day at a time to keep memory low."""
    a = ps11_adv(p, c, adv)
    if not now:
        a = ops.delay(a, 1)
    x1, dv1 = x_prev(p, c), ops.delay(ps11_dv(p, c), 1)
    if now:
        yield ps11_x0(p, c), _div(ps11_dv1530(p, c), a)
        n -= 1
    for j in range(n):
        yield ops.delay(x1, j), _div(ops.delay(dv1, j), a)


def _rowmed(v: np.ndarray, mem: np.ndarray) -> np.ndarray:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmedian(np.where(mem, v, np.nan), axis=1)[:, None]


def ps11_walk(
    p, c: Ctx, m: float = 5.0, now: bool = False, power: float = 1.0, adv: str = "med",
    vz: bool = False, n: int = _PS11_N, clock: str = "vol", edge: str = "frac",
    exj: bool = False,
) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(X, W): X = sum of x over the volume-clock span of m ADV-days (the last day in
    proportion), W = the number of sessions it covers (fractional).
    - ``power`` runs the clock on q**power (0.5 = half way between sessions and volume).
    - ``vz`` sums x/sqrt(q) instead of x (each day's move in volume-time units, q clipped to
      [1/3, 3]).
    - ``clock``: "vol" (q), "inv" (1/q, q clipped to [1/3, 3]: heavy days pass quickly on
      the clock, quiet days slowly), "mkt" (q over its cross-sectional median over members
      that day: market-wide volume days removed).
    - ``edge``: the day where the sum crosses m is taken in proportion ("frac"), whole
      ("whole") or not at all ("drop"; the newest day is always kept).
    - ``exj`` (close panel only): PS6's jump days (|z| > 3 on av > 0.7) add their volume to
      the clock but not their move.
    NaN where the newest day's move or volume is missing."""
    X = W = C = ok0 = None
    mem = ops.delay(p.member.astype(float), 0 if now else 1) > 0
    if exj:
        z1, a1 = ps6_z1(p, c), ps6_av1(p, c)
    for j, (x, q) in enumerate(ps11_days(p, c, now, n, adv)):
        if j == 0:
            ok0 = np.isfinite(x) & np.isfinite(q)
            X, W, C = np.zeros(x.shape), np.zeros(x.shape), np.zeros(x.shape)
        if clock == "mkt":
            q = q / _rowmed(q, mem)
        q = np.where(np.isfinite(q), q, 0.0)
        qc = q**power if power != 1.0 else q
        if clock == "inv":
            qc = 1.0 / np.clip(q, 1 / 3, 3.0)
        with np.errstate(divide="ignore", invalid="ignore"):
            if edge == "frac":
                frac = np.where(qc > 0, np.clip((m - C) / qc, 0.0, 1.0), (m > C).astype(float))
            elif edge == "whole":
                frac = (m > C).astype(float)
            else:
                frac = ((C + qc <= m) | (j == 0)).astype(float)
        xv = np.where(np.isfinite(x), x, 0.0)
        if exj:
            z, a = ops.delay(z1, j), ops.delay(a1, j)
            with np.errstate(invalid="ignore"):
                xv = np.where((np.abs(z) > 3.0) & (a > 0.7), 0.0, xv)
        if vz:
            xv = xv / np.sqrt(np.clip(q, 1 / 3, 3.0))
        X += frac * xv
        W += frac
        C += qc
    X[~ok0] = np.nan
    W[~ok0] = np.nan
    return X, W


def _ps11_score(m=5.0, now=False, power=1.0, adv="med", norm="m", vz=False, **kw):
    def fn(p, c):
        X, W = ps11_walk(p, c, m, now, power, adv, vz, **kw)
        s = ps11_sig(p, c, now)
        den = s * np.sqrt(m) if norm == "m" else s * np.sqrt(W)
        return -_cl(_div(X, den))

    return fn


def ps11_z5(p, c: Ctx, now: bool, k: int = 5) -> np.ndarray:
    """-Z_k at the same timing: minus the sum of x over the k newest days (newest valid, at
    least k-1 valid) over sigma(d)*sqrt k, clipped at +-6."""
    S = nv = ok0 = None
    for j, (x, _) in enumerate(ps11_days(p, c, now, k)):
        if j == 0:
            ok0 = np.isfinite(x)
            S, nv = np.zeros(x.shape), np.zeros(x.shape)
        S += np.where(np.isfinite(x), x, 0.0)
        nv += np.isfinite(x)
    S[~ok0 | (nv < k - 1)] = np.nan
    return -_cl(_div(S, ps11_sig(p, c, now) * np.sqrt(k)))


def ps11_av5(p, c: Ctx, now: bool) -> np.ndarray:
    """av_5(d): ln of the mean full-day-equivalent q over the 5 newest days (today's partial
    volume divided by the stock's usual 15:30 share), minus the cross-sectional median over
    members. ADV(d) is the norm for all five days."""

    def f():
        s = np.zeros(p.dv.shape)
        nv = np.zeros(p.dv.shape)
        for j, (_, q) in enumerate(ps11_days(p, c, now, 5)):
            if j == 0 and now:
                q = _div(q, ps11_share1530(p, c))
            s += np.where(np.isfinite(q), q, 0.0)
            nv += np.isfinite(q)
        with np.errstate(divide="ignore", invalid="ignore"):
            a = np.log(s / nv)
        a = np.where(np.isfinite(a) & (nv >= 4) & p.member, a, np.nan)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(a, axis=1)
        return a - med[:, None]

    return c.get(f"r2ps11_av5_{int(now)}", f)


def _ps11_sub(which: str, now: bool) -> callable:
    def mask(p, c):
        a = ps11_av5(p, c, now)
        with np.errstate(invalid="ignore"):
            return {
                "dif": np.abs(a) > 0.5,
                "hi": a > 0.5,
                "lo": a < -0.5,
                "same": np.abs(a) <= 0.5,
            }[which]

    return mask


def _ps11_gated(score_fn, which: str, now: bool):
    def fn(p, c):
        return ops.gate(score_fn(p, c), _ps11_sub(which, now)(p, c))

    return fn


def _ps11_z5fn(now: bool, k: int = 5):
    def fn(p, c):
        return ps11_z5(p, c, now, k)

    return fn


def _ps11_kernel(h=3.0, now=True, volume=True):
    """Exponential kernel: day j weighted 0.5**(V_j/h), V_j = volume traded after that day
    (sum of q over the newer days; ``volume`` False: j sessions). Score = -sum w x /
    (sigma * sqrt(sum w^2)) over the 15 newest days."""

    def fn(p, c):
        S = S2 = C = ok0 = None
        for j, (x, q) in enumerate(ps11_days(p, c, now)):
            if j == 0:
                ok0 = np.isfinite(x) & np.isfinite(q)
                S, S2, C = np.zeros(x.shape), np.zeros(x.shape), np.zeros(x.shape)
            w = 0.5 ** (C / h) if volume else np.full(x.shape, 0.5 ** (j / h))
            fin = np.isfinite(x)
            S += np.where(fin, w * x, 0.0)
            S2 += np.where(fin, w * w, 0.0)
            C += np.where(np.isfinite(q), q, 0.0)
        S[~ok0] = np.nan
        return -_cl(_div(S, ps11_sig(p, c, now) * np.sqrt(S2)))

    return fn


# ---- batch 1: planned before any result
_ps11(
    "",
    "Minus the industry-relative move over the last 5 ADV-days of traded volume (walk back "
    "until volume sums to 5x median ADV, at most 15 days) over sigma*sqrt 5: catalogue main",
)(_ps11_score())
_ps11("__m2", "PS11 main with m = 2 ADV-days", horizon="1-3d")(_ps11_score(m=2.0))
_ps11("__m10", "PS11 main with m = 10 ADV-days", horizon="5-10d")(_ps11_score(m=10.0))
_ps11("__z5", "Benchmark: -Z_5, the 5-session residual move to t-1 over sigma(t-1)*sqrt 5")(
    _ps11_z5fn(False)
)
_ps11(
    "__dif",
    "PS11 main only where the clocks differ (|av_5| > 0.5), neutral elsewhere: the sharp test",
    gated=True,
)(_ps11_gated(_ps11_score(), "dif", False))
_ps11("__z5_dif", "-Z_5 only where |av_5| > 0.5 (control for __dif)", gated=True)(
    _ps11_gated(_ps11_z5fn(False), "dif", False)
)
_ps11(
    "__1530",
    "PS11 main on the 15:30 panel: day t (close t-1 -> 15:30, its 09:30-15:30 volume on the "
    "clock) then t-1, t-2, ...",
)(_ps11_score(now=True))
_ps11("__1530_m3", "__1530 with m = 3 ADV-days", horizon="1-3d")(_ps11_score(m=3.0, now=True))
_ps11("__1530_m10", "__1530 with m = 10 ADV-days", horizon="5-10d")(_ps11_score(m=10.0, now=True))
_ps11(
    "__1530_z5",
    "Benchmark at 15:30: -Z_5 over day t (to 15:30) and t-1 .. t-4, over sigma(t)*sqrt 5",
)(_ps11_z5fn(True))
for _w, _d in (
    ("dif", "where the clocks differ (|av_5| > 0.5)"),
    ("hi", "after heavy volume (av_5 > 0.5: the volume clock is shorter)"),
    ("lo", "after light volume (av_5 < -0.5: the volume clock is longer)"),
):
    _ps11(f"__1530_{_w}", f"__1530 only {_d}, neutral elsewhere", gated=True)(
        _ps11_gated(_ps11_score(now=True), _w, True)
    )
    _ps11(f"__1530_z5_{_w}", f"-Z_5 at 15:30 only {_d} (control)", gated=True)(
        _ps11_gated(_ps11_z5fn(True), _w, True)
    )
_ps11(
    "__1530_neff",
    "__1530 over sigma*sqrt(sessions spanned) instead of sigma*sqrt m: a calendar z of the "
    "volume-clock move",
)(_ps11_score(now=True, norm="neff"))
_ps11(
    "__1530_sqrt",
    "__1530 with the clock on q**0.5: half way between sessions and volume (PA3's best weight "
    "was half strength)",
)(_ps11_score(now=True, power=0.5))
_ps11(
    "__1530_vz",
    "__1530 summing x/sqrt(q) (each day's move in volume-time units, q in [1/3, 3]) over the "
    "span, over sigma*sqrt(sessions spanned)",
)(_ps11_score(now=True, norm="neff", vz=True))
_ps11(
    "__1530_exp",
    "Soft volume clock at 15:30: each day weighted 0.5**(volume traded since / 3 ADV-days)",
)(_ps11_kernel(3.0, True, True))
_ps11(
    "__1530_exp_cal",
    "Calendar control for __1530_exp: each day weighted 0.5**(sessions since / 3)",
)(_ps11_kernel(3.0, True, False))

# ---- batch 2: in the subset where the clocks differ, -Z_5 beat the volume clock at 15:30
# (see the report, section 3). Where does the close-panel gain come from, and does the
# opposite clock work?
for _w, _d in (
    ("same", "where the clocks agree (|av_5| <= 0.5)"),
    ("hi", "after heavy volume (av_5 > 0.5)"),
    ("lo", "after light volume (av_5 < -0.5)"),
):
    _ps11(f"__{_w}", f"PS11 main only {_d}, neutral elsewhere", gated=True)(
        _ps11_gated(_ps11_score(), _w, False)
    )
    _ps11(f"__z5_{_w}", f"-Z_5 to t-1 only {_d} (control)", gated=True)(
        _ps11_gated(_ps11_z5fn(False), _w, False)
    )
_ps11(
    "__z4",
    "Control: -Z_4 to t-1 (the median volume-clock span on the close panel is 4.7 sessions)",
)(_ps11_z5fn(False, 4))
_ps11(
    "__mean",
    "PS11 main with ADV = 63-session mean dollar volume (a normal week then sums to about 5; "
    "the median makes it about 6)",
)(_ps11_score(adv="mean"))
_ps11(
    "__inv",
    "Inverse clock: walk back on 1/q (q in [1/3, 3]): heavy days pass quickly, quiet days "
    "slowly (PA3: heavy-volume moves should count less)",
)(_ps11_score(clock="inv"))
_ps11("__1530_inv", "__1530 on the inverse clock 1/q")(_ps11_score(now=True, clock="inv"))
_ps11(
    "__mkt",
    "PS11 main with q over its cross-sectional median that day (market-wide volume removed)",
)(_ps11_score(clock="mkt"))
_ps11(
    "__exj",
    "PS11 main with PS6's jump days (|z| > 3 on dollar volume > 2x norm) on the clock but "
    "their move left out",
)(_ps11_score(exj=True))
_ps11("__whole", "PS11 main with the boundary day taken whole")(_ps11_score(edge="whole"))
_ps11("__drop", "PS11 main with the boundary day left out")(_ps11_score(edge="drop"))
_ps11("__m3", "PS11 main with m = 3 ADV-days", horizon="1-3d")(_ps11_score(m=3.0))
_ps11("__m7", "PS11 main with m = 7 ADV-days", horizon="5-10d")(_ps11_score(m=7.0))


@_ps11("__top", "PS11 main within the more liquid half", gated=True)
def _ps11_top(p, c):
    return ops.gate(_ps11_score()(p, c), _half(p, c) >= 0)


@_ps11("__bot", "PS11 main within the less liquid half", gated=True)
def _ps11_bot(p, c):
    return ops.gate(_ps11_score()(p, c), _half(p, c) < 0)


@_ps11(
    "__1530_pre",
    "Today's move to 15:30 counted whole plus the close-panel volume clock of 5 ADV-days "
    "on t-1, t-2, ..., over sigma(t)*sqrt 6",
)
def _ps11_1530_pre(p, c):
    X, _ = ps11_walk(p, c, 5.0, now=False)
    return -_cl(_div(ps11_x0(p, c) + X, ps11_sig(p, c, True) * np.sqrt(6.0)))


# ---- batch 3: the calibrated clock (mean ADV) with the other levers, and the liquid half
_ps11("__mean_exj", "__mean with PS6's jump days' moves left out (as __exj)")(
    _ps11_score(adv="mean", exj=True)
)
_ps11("__1530_mean", "__1530 with ADV = 63-session mean dollar volume")(
    _ps11_score(now=True, adv="mean")
)


@_ps11("__mean_top", "__mean within the more liquid half", gated=True)
def _ps11_mean_top(p, c):
    return ops.gate(_ps11_score(adv="mean")(p, c), _half(p, c) >= 0)


@_ps11("__z5_top", "-Z_5 to t-1 within the more liquid half (control for __top)", gated=True)
def _ps11_z5_top(p, c):
    return ops.gate(ps11_z5(p, c, False), _half(p, c) >= 0)


# --------------------------------------------------------------------------- PS14
# PS14 ``liq_matched_horizon_rev``: the reversal lookback matched to the stock's liquidity
# (Dai, Medhat, Novy-Marx & Rizova 2023: high-volatility stocks revert fast, on the latest
# days; low-turnover stocks revert slowly, over longer windows). Report:
# docs/alpha_research/reports/px_short/PS14.md.
# - Z_k(d) = clip(sum of x over d-k+1 .. d / (sigma(d-k+1) * sqrt k), +-6), at least k-1 valid
#   days and the newest valid; sigma(s) = std of x over s-63 .. s-1 (at least 40).
# - Close panel (no suffix): d = t-1, every series delayed one row. ``__1530``: d = t, the
#   newest day is close(t-1) -> 15:30(t) (x_on(t) plus the open -> 15:30 leg).
# - slow = U(R(-turn) - R(sigma)) in [0, 1], turn = ADV / market cap (ADV = median dollar
#   volume over t-63 .. t-1, market cap at the close of t-1; where the cap is missing the
#   rank of -ADV stands in for the rank of -turn), sigma = sigma(t). The same slow at both
#   timings (bars to t-1).
# - Score = -[(1 - slow) * Z_a + slow * Z_b], (a, b) = (2, 10) for the catalogue's main.


def _ps14(suffix: str, desc: str, horizon: str = "5-10d", **kw):
    return alpha(
        f"r2_ps14_liq_matched_horizon_rev{suffix}", FAMILY, "PS14", desc, horizon=horizon, **kw
    )


def ps14_sig0(p, c: Ctx) -> np.ndarray:
    """sigma(t) on row t: std of x over t-63 .. t-1 (at least 40)."""
    return ps11_sig(p, c, True)


def ps14_zk_raw(p, c: Ctx, k: int, now: bool) -> np.ndarray:
    """Z_k(d) on row t (d = t at 15:30, else t-1), not cached."""
    x1 = x_prev(p, c)
    if now:
        S = ps11_x0(p, c)
        if k > 1:
            S = S + ops.ts_sum(x1, k - 1, k - 2)
        den = ops.delay(ps14_sig0(p, c), k - 1)
    else:
        S = np.where(np.isfinite(x1), ops.ts_sum(x1, k, k - 1), np.nan)
        den = ops.delay(ps14_sig0(p, c), k)
    return _cl(_div(S, den * np.float32(np.sqrt(k))))


def ps14_zk(p, c: Ctx, k: int, now: bool) -> np.ndarray:
    return c.get(f"r2ps14_z{k}_{int(now)}", lambda: ps14_zk_raw(p, c, k, now))


def ps14_turn(p, c: Ctx) -> np.ndarray:
    """turn(t) = ADV(t) / market cap at the close of t-1 (NaN where the cap is missing)."""

    def f():
        mc = ops.delay(c.fund("mcap"), 1)
        return _div(ps11_adv(p, c, "med"), np.where(mc > 0, mc, np.nan))

    return c.get("r2ps14_turn", f)


def ps14_ranks(p, c: Ctx) -> tuple[np.ndarray, np.ndarray]:
    """(R(-turn), R(sigma)) over members on row t, in [-0.5, 0.5]. Where the cap is missing
    the rank of -ADV stands in for R(-turn) (the catalogue's fallback, as a rank)."""

    def f_turn():
        mem = p.member
        rt = ops.cs_rank(-ps14_turn(p, c), mem)
        ra = ops.cs_rank(-ps11_adv(p, c, "med"), mem)
        return np.where(np.isfinite(rt), rt, ra)

    def f_sig():
        return ops.cs_rank(ps14_sig0(p, c), p.member)

    return c.get("r2ps14_rturn", f_turn), c.get("r2ps14_rsig", f_sig)


def ps14_slow(p, c: Ctx, kind: str = "both") -> np.ndarray:
    """slow in [0, 1]: high for low turnover and low volatility (``both``, the catalogue's
    U(R(-turn) - R(sigma))), from turnover only (``turn``) or volatility only (``vol``)."""

    def f():
        rt, rs = ps14_ranks(p, c)
        v = {"both": rt - rs, "turn": rt, "vol": -rs}[kind]
        return ops.cs_rank(v, p.member) + np.float32(0.5)

    return c.get(f"r2ps14_slow_{kind}", f)


def _ps14_blend(a: int = 2, b: int = 10, now: bool = False, slow: str = "both"):
    def fn(p, c):
        s = ps14_slow(p, c, slow)
        return -((1 - s) * ps14_zk(p, c, a, now) + s * ps14_zk(p, c, b, now))

    return fn


def _ps14_fixed(k: int, now: bool = False):
    def fn(p, c):
        return -ps14_zk(p, c, k, now)

    return fn


def _ps14_half(a: int = 2, b: int = 10, now: bool = False):
    def fn(p, c):
        return -0.5 * (ps14_zk(p, c, a, now) + ps14_zk(p, c, b, now))

    return fn


def _ps14_int(a: int = 2, b: int = 10, now: bool = False, slow: str = "both"):
    """The interaction term alone: (Z_a - Z_b) * (slow - 0.5), the main minus the 50/50
    blend."""

    def fn(p, c):
        s = ps14_slow(p, c, slow)
        return (ps14_zk(p, c, a, now) - ps14_zk(p, c, b, now)) * (s - 0.5)

    return fn


def _ps14_kstar(lo: int = 2, hi: int = 10, now: bool = False):
    """-Z_k with a per-stock lookback k = round(lo * (hi/lo)**slow): lo for the fastest names,
    hi for the slowest, geometric in between."""

    def fn(p, c):
        s = ps14_slow(p, c)
        with np.errstate(invalid="ignore"):
            kk = np.rint(lo * (hi / lo) ** s)
        out = np.full(s.shape, np.nan, dtype=np.float32)
        for k in range(lo, hi + 1):
            m = kk == k
            if m.any():
                out = np.where(m, -ps14_zk_raw(p, c, k, now), out)
        return out

    return fn


def _ps14_kern(h_lo: float = 1.0, h_hi: float = 5.0, n: int = 21, now: bool = False):
    """Exponential kernel with a per-stock half-life h = h_lo * (h_hi/h_lo)**slow sessions,
    truncated at n days: score = -sum w_j x(d-j) / (sigma(d) * sqrt(sum w_j^2)), days with a
    missing move left out; NaN where the newest move is missing."""

    def fn(p, c):
        s = ps14_slow(p, c)
        h = h_lo * (h_hi / h_lo) ** s
        x1 = x_prev(p, c)
        S = np.zeros(s.shape, dtype=np.float64)
        S2 = np.zeros(s.shape, dtype=np.float64)
        ok0 = None
        for j in range(n):
            # day j back from d: at 15:30, day 0 is today's move to 15:30
            x = ops.delay(x1, j - 1 if now else j) if (j or not now) else ps11_x0(p, c)
            if j == 0:
                ok0 = np.isfinite(x)
            w = 0.5 ** (j / h)
            fin = np.isfinite(x)
            S += np.where(fin, w * x, 0.0)
            S2 += np.where(fin, w * w, 0.0)
        S[~ok0] = np.nan
        den = ps14_sig0(p, c) if now else ops.delay(ps14_sig0(p, c), 1)
        return -_cl(_div(S, den * np.sqrt(S2))).astype(np.float32)

    return fn


def _ps14_tercile(which: str, score_fn):
    """``score_fn`` only in the fastest (slow < 1/3) or slowest (slow > 2/3) third."""

    def fn(p, c):
        s = ps14_slow(p, c)
        with np.errstate(invalid="ignore"):
            m = s < 1 / 3 if which == "fast" else s > 2 / 3
        return ops.gate(score_fn(p, c), m)

    return fn


# ---- batch 1: planned before any result
_ps14(
    "",
    "Minus the blend (1 - slow) * Z_2 + slow * Z_10 to t-1, slow = U(R(-turnover) - R(sigma)): "
    "short lookback for volatile, high-turnover names, long for quiet, low-turnover ones",
)(_ps14_blend())
_ps14("__1530", "PS14 main on the 15:30 panel (Z_2 and Z_10 end at 15:30 of t)")(
    _ps14_blend(now=True)
)
for _k, _hz in ((2, "1-3d"), (5, "3-5d"), (10, "5-10d")):
    _ps14(f"__z{_k}", f"Control: fixed -Z_{_k} to t-1 for every name", horizon=_hz)(_ps14_fixed(_k))
    _ps14(f"__1530_z{_k}", f"Control: fixed -Z_{_k} ending at 15:30 of t", horizon=_hz)(
        _ps14_fixed(_k, True)
    )
_ps14("__half", "Control: the fixed 50/50 blend -(Z_2 + Z_10)/2 to t-1 (slow = 0.5 for all)")(
    _ps14_half()
)
_ps14("__1530_half", "Control: the fixed 50/50 blend -(Z_2 + Z_10)/2 ending at 15:30 of t")(
    _ps14_half(now=True)
)
_ps14(
    "__int",
    "Interaction alone: (Z_2 - Z_10) * (slow - 0.5) to t-1 (the main minus the 50/50 blend)",
)(_ps14_int())
_ps14("__1530_int", "Interaction alone at 15:30: (Z_2 - Z_10) * (slow - 0.5)")(_ps14_int(now=True))
_ps14("__turn", "PS14 main with slow from turnover only: U(R(-turnover))")(_ps14_blend(slow="turn"))
_ps14("__vol", "PS14 main with slow from volatility only: U(-R(sigma))")(_ps14_blend(slow="vol"))
_ps14("__p1_5", "PS14 main with the lookback pair (Z_1, Z_5)", horizon="3-5d")(_ps14_blend(1, 5))
_ps14("__p5_21", "PS14 main with the lookback pair (Z_5, Z_21)", horizon="2-4w")(_ps14_blend(5, 21))
_ps14(
    "__kstar",
    "-Z_k with a per-stock lookback k = round(2 * 5**slow), 2 for the fastest names to 10 for "
    "the slowest, to t-1",
)(_ps14_kstar())
_ps14(
    "__kern",
    "Exponential reversal kernel with a per-stock half-life 5**slow sessions (1 to 5), "
    "truncated at 21 days, to t-1",
)(_ps14_kern())
for _w, _d in (("fast", "fastest third (slow < 1/3)"), ("slow", "slowest third (slow > 2/3)")):
    for _k in (2, 10):
        _ps14(f"__{_w}_z{_k}", f"-Z_{_k} to t-1 only in the {_d}: the sharp test", gated=True)(
            _ps14_tercile(_w, _ps14_fixed(_k))
        )

# ---- batch 2: the sharp test came out the other way round (report, section 3): in the
# slowest third -Z_2 beats -Z_10 (1.04 against 0.73 at h0); in the fastest third -Z_10 is
# ahead at h0. Flip the matching, find which half of ``slow`` carries the short-lookback
# edge, and repeat the sharp test at 15:30.


def _ps14_mask(kind: str, lo: float, hi: float):
    """slow (``kind``) within [lo, hi)."""

    def fn(p, c):
        s = ps14_slow(p, c, kind)
        with np.errstate(invalid="ignore"):
            return (s >= lo) & (s < hi)

    return fn


def _ps14_gated(score_fn, mask_fn):
    def fn(p, c):
        return ops.gate(score_fn(p, c), mask_fn(p, c))

    return fn


def _ps14_switch(ks=(10, 5, 2), now: bool = False, kind: str = "both"):
    """Hard switch by slow tercile: -Z_ks[0] in the fastest third, -Z_ks[1] in the middle,
    -Z_ks[2] in the slowest."""

    def fn(p, c):
        s = ps14_slow(p, c, kind)
        out = np.full(s.shape, np.nan, dtype=np.float32)
        for i, k in enumerate(ks):
            with np.errstate(invalid="ignore"):
                m = (s >= i / 3) & (s < (i + 1) / 3 + 1e-6)
            out = np.where(m, -ps14_zk(p, c, k, now), out)
        return out

    return fn


def _ps14_wz(k: int = 2, now: bool = False, kind: str = "both", power: float = 1.0):
    """-Z_k weighted by slow**power: the short reversal leaned toward quiet, low-turnover
    names without a hard gate."""

    def fn(p, c):
        return -ps14_zk(p, c, k, now) * ps14_slow(p, c, kind) ** power

    return fn


_ps14(
    "__flip",
    "PS14 with the matching reversed: -[slow * Z_2 + (1 - slow) * Z_10] (short lookback for "
    "quiet, low-turnover names), to t-1",
)(
    lambda p, c: (
        -(
            ps14_slow(p, c) * ps14_zk(p, c, 2, False)
            + (1 - ps14_slow(p, c)) * ps14_zk(p, c, 10, False)
        )
    )
)
_ps14("__1530_flip", "__flip ending at 15:30 of t")(
    lambda p, c: (
        -(
            ps14_slow(p, c) * ps14_zk(p, c, 2, True)
            + (1 - ps14_slow(p, c)) * ps14_zk(p, c, 10, True)
        )
    )
)
_ps14(
    "__switch",
    "Hard switch by slow tercile, to t-1: -Z_10 in the fastest third, -Z_5 in the middle, "
    "-Z_2 in the slowest",
)(_ps14_switch())
_ps14("__1530_switch", "__switch ending at 15:30 of t")(_ps14_switch(now=True))
_ps14(
    "__wz2",
    "-Z_2 to t-1 times slow: the 2-day reversal leaned toward quiet, low-turnover names",
    horizon="1-3d",
)(_ps14_wz())
_ps14("__wz2_sq", "-Z_2 to t-1 times slow**2", horizon="1-3d")(_ps14_wz(power=2.0))
_ps14("__1530_wz2", "-Z_2 at 15:30 times slow", horizon="1-3d")(_ps14_wz(now=True))
_ps14(
    "__slowh_z2", "-Z_2 to t-1 only in the slower half (slow >= 1/2)", gated=True, horizon="1-3d"
)(_ps14_gated(_ps14_fixed(2), _ps14_mask("both", 0.5, 2.0)))
for _k in (1, 3, 5):
    _ps14(f"__slow_z{_k}", f"-Z_{_k} to t-1 only in the slowest third (plateau)", gated=True)(
        _ps14_gated(_ps14_fixed(_k), _ps14_mask("both", 2 / 3, 2.0))
    )
for _kind, _lab in (("turn", "turnover"), ("vol", "volatility")):
    for _k in (2, 10):
        _ps14(
            f"__slow{_kind}_z{_k}",
            f"-Z_{_k} to t-1 only in the third with the lowest {_lab}",
            gated=True,
        )(_ps14_gated(_ps14_fixed(_k), _ps14_mask(_kind, 2 / 3, 2.0)))
for _w, _lo, _hi in (("fast", 0.0, 1 / 3), ("slow", 2 / 3, 2.0)):
    for _k in (2, 10):
        _ps14(
            f"__1530_{_w}_z{_k}",
            f"-Z_{_k} ending at 15:30 only in the {_w}est third of slow (sharp test at 15:30)",
            gated=True,
        )(_ps14_gated(_ps14_fixed(_k, True), _ps14_mask("both", _lo, _hi)))

# ---- batch 3: complete the sharp-test table (middle third), split the slowest third's -Z_2
# by size, and the 1-month reversal control (PR2's form).
for _k in (2, 10):
    _ps14(f"__mid_z{_k}", f"-Z_{_k} to t-1 only in the middle third of slow", gated=True)(
        _ps14_gated(_ps14_fixed(_k), _ps14_mask("both", 1 / 3, 2 / 3))
    )


@_ps14("__slow_z2_top", "__slow_z2 within the more liquid half", gated=True, horizon="1-3d")
def _ps14_slow_z2_top(p, c):
    m = _ps14_mask("both", 2 / 3, 2.0)(p, c) & (_half(p, c) >= 0)
    return ops.gate(-ps14_zk(p, c, 2, False), m)


@_ps14("__slow_z2_bot", "__slow_z2 within the less liquid half", gated=True, horizon="1-3d")
def _ps14_slow_z2_bot(p, c):
    m = _ps14_mask("both", 2 / 3, 2.0)(p, c) & (_half(p, c) < 0)
    return ops.gate(-ps14_zk(p, c, 2, False), m)


@_ps14("__rev21_ctrl", "Control: minus the 21-session log return through t-1 (1-month reversal)")
def _ps14_rev21_ctrl(p, c):
    lr = np.where(p.suspect, np.nan, c.lr)
    return -ops.delay(ops.ts_sum(lr, 21, 15), 1)


_ps14(
    "__kern_fix",
    "Control for __kern: the same truncated kernel with one half-life for every name "
    "(sqrt 5 = 2.24 sessions, the geometric middle of 1 and 5), to t-1",
)(_ps14_kern(5**0.5, 5**0.5))
_ps14(
    "__kern_flip",
    "__kern with the matching reversed: half-life 5 sessions for the fastest names, 1 for "
    "the slowest",
)(_ps14_kern(5.0, 1.0))

# ---- batch 4: in the slowest third the reversal is strong at every lookback and peaks at
# k = 3 (``__slow_z3``); the conditioner says where reversal pays, not which lookback.
# Thresholds, a smooth weight, 15:30, sizing, size halves and the 21-session conditioner.


def ps14_slow21(p, c: Ctx) -> np.ndarray:
    """slow on 21-session windows (PSC3's variant): U(R(-turn21) - R(sigma21)), turn21 = mean
    dollar volume over t-21 .. t-1 / market cap at t-1 (the rank of -mean dollar volume where
    the cap is missing), sigma21 = std of x over t-21 .. t-1 (at least 15)."""

    def f():
        mem = p.member
        adv = ops.delay(ops.ts_mean(ps11_dv(p, c), 21, 15), 1)
        mc = ops.delay(c.fund("mcap"), 1)
        rt = ops.cs_rank(-_div(adv, np.where(mc > 0, mc, np.nan)), mem)
        rt = np.where(np.isfinite(rt), rt, ops.cs_rank(-adv, mem))
        rs = ops.cs_rank(ops.ts_std(x_prev(p, c), 21, 15), mem)
        return ops.cs_rank(rt - rs, mem) + np.float32(0.5)

    return c.get("r2ps14_slow21", f)


def _ps14_slowk(k: int, lo: float = 2 / 3, now: bool = False, half: int = 0, s21: bool = False):
    """-Z_k only where slow >= lo; ``half`` 1 / -1 keeps the more / less liquid half."""

    def fn(p, c):
        s = ps14_slow21(p, c) if s21 else ps14_slow(p, c)
        with np.errstate(invalid="ignore"):
            m = s >= lo
        if half:
            m = m & ((_half(p, c) >= 0) if half > 0 else (_half(p, c) < 0))
        return ops.gate(-ps14_zk(p, c, k, now), m)

    return fn


_ps14("__slowh_z3", "-Z_3 to t-1 only in the slower half (slow >= 1/2)", gated=True)(
    _ps14_slowk(3, 0.5)
)
_ps14("__slowq_z3", "-Z_3 to t-1 only in the slowest fifth (slow >= 0.8)", gated=True)(
    _ps14_slowk(3, 0.8)
)
_ps14("__wz3_sq", "-Z_3 to t-1 times slow**2 (no gate)", horizon="3-5d")(_ps14_wz(3, power=2.0))
_ps14("__1530_slow_z3", "-Z_3 ending at 15:30 only in the slowest third", gated=True)(
    _ps14_slowk(3, now=True)
)
_ps14("__1530_slow_z5", "-Z_5 ending at 15:30 only in the slowest third", gated=True)(
    _ps14_slowk(5, now=True)
)
_ps14(
    "__slow_z3_vol",
    "__slow_z3 sized by inverse volatility (scale='vol')",
    gated=True,
    scale="vol",
)(_ps14_slowk(3))
_ps14("__slow_z3_top", "__slow_z3 within the more liquid half", gated=True)(_ps14_slowk(3, half=1))
_ps14("__slow_z3_bot", "__slow_z3 within the less liquid half", gated=True)(_ps14_slowk(3, half=-1))
_ps14(
    "__slow21_z3",
    "-Z_3 to t-1 only in the slowest third of slow built on 21-session turnover and volatility",
    gated=True,
)(_ps14_slowk(3, s21=True))
_ps14("__z3", "Control: fixed -Z_3 to t-1 for every name", horizon="3-5d")(_ps14_fixed(3))
for _w, _lo, _hi in (("fast", 0.0, 1 / 3), ("mid", 1 / 3, 2 / 3)):
    _ps14(f"__{_w}_z3", f"-Z_3 to t-1 only in the {_w} third of slow", gated=True)(
        _ps14_gated(_ps14_fixed(3), _ps14_mask("both", _lo, _hi))
    )


# --------------------------------------------------------------------------- PS18
# PS18 ``lowvol_move_rev``: fade the part of a short move made on thin volume (Campbell,
# Grossman & Wang 1993; Cooper 1999). Report: docs/alpha_research/reports/px_short/PS18.md.
# - z(d) = clip(x(d)/sigma(d), +-6), sigma(d) = std of x over d-63 .. d-1 (PS6's ``ps6_z1``).
# - av(d) = ln(dv(d)/ADV(d)) minus its cross-sectional median over members on d, ADV(d) =
#   median dollar volume over d-63 .. d-1 (at least 40). ``nt`` is the same on the trade
#   count.
# - Per-day weight w_j = clip(1 - av(d-j), 0, 2) (thin days weigh more); the mirror
#   clip(1 + av, 0, 2). X = sum_{j<k} w_j z(d-j); score = -X/sqrt k. The newest day must have
#   a move and at least k-1 of the k days; a day with a move but no volume weighs 1.
# - Close panel (no suffix): d = t-1, every series delayed one row. ``__1530``: d = t, day t
#   is close(t-1) -> 15:30(t) over sigma(t) (``ps6_z0``) with its 09:30-15:30 dollar volume
#   against the same window on earlier days (``av1530``).


def _ps18(suffix: str, desc: str, horizon: str = "3-5d", **kw):
    return alpha(f"r2_ps18_lowvol_move_rev{suffix}", FAMILY, "PS18", desc, horizon=horizon, **kw)


def _xs_demed(a: np.ndarray, mem: np.ndarray) -> np.ndarray:
    a = np.where(mem & np.isfinite(a), a, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(a, axis=1)
    return (a - med[:, None]).astype(np.float32)


def ps18_av1(p, c: Ctx, src: str = "dv") -> np.ndarray:
    """av(t-1) on row t (``src`` "dv": dollar volume against its 63-session median; "nt": the
    trade count against its own median), minus the cross-sectional median over members."""

    def f():
        if src == "dv":
            v, norm = ps11_dv(p, c), ps11_adv(p, c, "med")
        else:
            v = np.where(p.trades > 0, p.trades.astype(np.float64), np.nan)
            norm = ops.delay(_ts_median(v, 63, 40), 1)
        with np.errstate(divide="ignore", invalid="ignore"):
            a = np.log(v / norm)
        return ops.delay(_xs_demed(a, p.member), 1)

    return c.get(f"r2ps18_av1_{src}", f)


def ps18_avperp(p, c: Ctx) -> np.ndarray:
    """av(t-1) with the part explained by the day's own move size removed: the residual of a
    cross-sectional OLS of av on |z| and a constant over members that day (row t, day t-1)."""

    def f():
        a = ps18_av1(p, c).astype(np.float64)
        z = np.abs(ps6_z1(p, c)).astype(np.float64)
        ok = np.isfinite(a) & np.isfinite(z)
        n = np.maximum(ok.sum(1), 1)[:, None]
        a0, z0 = np.where(ok, a, 0.0), np.where(ok, z, 0.0)
        ma, mz = a0.sum(1, keepdims=True) / n, z0.sum(1, keepdims=True) / n
        da, dz = np.where(ok, a - ma, 0.0), np.where(ok, z - mz, 0.0)
        with np.errstate(divide="ignore", invalid="ignore"):
            b = (da * dz).sum(1, keepdims=True) / (dz * dz).sum(1, keepdims=True)
        b = np.where(np.isfinite(b), b, 0.0)
        return np.where(ok, a - ma - b * (z - mz), np.nan).astype(np.float32)

    return c.get("r2ps18_avperp", f)


def ps18_w(av: np.ndarray, kind: str) -> np.ndarray:
    """Per-day weight from av: ``thin`` clip(1 - av, 0, 2) (the catalogue's), ``mirror``
    clip(1 + av, 0, 2), ``one`` 1 (plain), ``thinonly`` 2 on below-median days, 0 above,
    ``thickonly`` the reverse, ``thin2`` / ``mirror2`` the steeper clip(1 -/+ 2 av, 0, 3),
    ``int`` clip(av, -1, 1) (the interaction alone: main minus plain, sign flipped). A
    missing av weighs 1 (0 for ``int``)."""
    with np.errstate(invalid="ignore"):
        if kind == "thin":
            w = np.clip(1 - av, 0, 2)
        elif kind == "mirror":
            w = np.clip(1 + av, 0, 2)
        elif kind == "one":
            w = np.ones_like(av)
        elif kind == "thinonly":
            w = np.where(av < 0, 2.0, 0.0)
        elif kind == "thickonly":
            w = np.where(av >= 0, 2.0, 0.0)
        elif kind == "thin2":
            w = np.clip(1 - 2 * av, 0, 3)
        elif kind == "mirror2":
            w = np.clip(1 + 2 * av, 0, 3)
        elif kind == "int":
            return np.where(np.isfinite(av), np.clip(av, -1, 1), 0.0)
        else:
            raise ValueError(kind)
    return np.where(np.isfinite(av), w, 1.0)


def ps18_days(p, c: Ctx, k: int, now: bool = False, src: str = "dv"):
    """Yield (z, av) of the k newest days, newest first. ``src``: "dv", "nt", "perp" (av net of
    the move size) or "rank" (1 - 2 R(av): the cross-sectional rank weight, returned as av so
    that clip(1 - av, 0, 2) gives it)."""
    z1 = ps6_z1(p, c)
    if src == "perp":
        a1 = ps18_avperp(p, c)
    elif src == "rank":
        a1 = c.get("r2ps18_avrank", lambda: 2 * ops.cs_rank(ps18_av1(p, c), p.member))
    else:
        a1 = ps18_av1(p, c, src)
    if now:
        yield ps6_z0(p, c), av1530(p, c)
        k -= 1
        for j in range(k):
            yield ops.delay(z1, j), ops.delay(a1, j)
    else:
        for j in range(k):
            yield ops.delay(z1, j), ops.delay(a1, j)


def ps18_x(p, c: Ctx, k: int = 3, kind: str = "thin", now: bool = False, src: str = "dv"):
    """X = sum of w_j z(d-j) over the k newest days; NaN where the newest move is missing or
    fewer than k-1 days have a move."""
    X = nv = ok0 = None
    for j, (z, a) in enumerate(ps18_days(p, c, k, now, src)):
        fin = np.isfinite(z)
        if j == 0:
            ok0 = fin
            X, nv = np.zeros(z.shape, dtype=np.float32), np.zeros(z.shape, dtype=np.float32)
        X += np.where(fin, ps18_w(a, kind) * z, 0.0).astype(np.float32)
        nv += fin
    X[~ok0 | (nv < k - 1)] = np.nan
    return X


def _ps18_score(k: int = 3, kind: str = "thin", now: bool = False, src: str = "dv"):
    def fn(p, c):
        sgn = 1.0 if kind == "int" else -1.0
        return np.float32(sgn / np.sqrt(k)) * ps18_x(p, c, k, kind, now, src)

    return fn


def _ps18_half(score_fn, top: bool):
    def fn(p, c):
        h = _half(p, c)
        with np.errstate(invalid="ignore"):
            return ops.gate(score_fn(p, c), h >= 0 if top else h < 0)

    return fn


# ---- batch 1: planned before any result
_ps18(
    "",
    "Minus the sum over the last 3 days (to t-1) of z weighted by clip(1 - av, 0, 2), over "
    "sqrt 3: the part of the move made on below-normal dollar volume weighs more (catalogue "
    "main, k = 3)",
)(_ps18_score())
_ps18("__k1", "PS18 main with k = 1 (t-1 only)", horizon="1-2d")(_ps18_score(1))
_ps18("__k5", "PS18 main with k = 5")(_ps18_score(5))
_ps18(
    "__mirror",
    "Mirror (registered diagnostic): weights clip(1 + av, 0, 2), the heavy-volume part of the "
    "move weighs more, k = 3",
)(_ps18_score(kind="mirror"))
_ps18("__ctrl", "Control: plain -sum z / sqrt 3 over the same days (weight 1)")(
    _ps18_score(kind="one")
)
_ps18("__ctrl_k1", "Control: plain -z(t-1)", horizon="1-2d")(_ps18_score(1, "one"))
_ps18("__ctrl_k5", "Control: plain -sum z / sqrt 5 over t-1 .. t-5")(_ps18_score(5, "one"))
_ps18(
    "__int",
    "Interaction alone: + sum of clip(av, -1, 1) * z over the last 3 days / sqrt 3 (the main "
    "minus the plain reversal; positive = heavy-volume moves continue, thin ones revert)",
)(_ps18_score(kind="int"))
_ps18("__nt", "PS18 main with the weight from the trade count (nt) instead of dollar volume")(
    _ps18_score(src="nt")
)
_ps18(
    "__avperp",
    "PS18 main with av net of the day's move size (cross-sectional OLS of av on |z| each "
    "day): thin for its move, not just quiet because nothing happened",
)(_ps18_score(src="perp"))
_ps18(
    "__rk",
    "PS18 main with a rank weight 1 - 2 R(av) in [0, 2] (relative to the other names that "
    "day) instead of clip(1 - av, 0, 2)",
)(_ps18_score(src="rank"))
_ps18(
    "__thin5",
    "Only the below-median-volume days of the last 5 (weight 2, the others 0): -sum / sqrt 5",
)(_ps18_score(5, "thinonly"))
_ps18(
    "__thick5",
    "Only the above-median-volume days of the last 5 (weight 2, the others 0): -sum / sqrt 5",
)(_ps18_score(5, "thickonly"))
_ps18(
    "__1530",
    "PS18 main at 15:30: day t (close t-1 -> 15:30, 09:30-15:30 dollar volume against its "
    "own norm) and t-1, t-2",
)(_ps18_score(now=True))
_ps18("__1530_ctrl", "Control at 15:30: plain -sum z / sqrt 3 over day t, t-1, t-2")(
    _ps18_score(kind="one", now=True)
)
_ps18("__1530_mirror", "Mirror at 15:30")(_ps18_score(kind="mirror", now=True))
for _top, _lab in ((True, "top"), (False, "bot")):
    _hn = "more" if _top else "less"
    _ps18(f"__{_lab}", f"PS18 main within the {_hn} liquid half", gated=True)(
        _ps18_half(_ps18_score(), _top)
    )
    _ps18(f"__mirror_{_lab}", f"Mirror within the {_hn} liquid half", gated=True)(
        _ps18_half(_ps18_score(kind="mirror"), _top)
    )
    _ps18(f"__ctrl_{_lab}", f"Plain control within the {_hn} liquid half", gated=True)(
        _ps18_half(_ps18_score(kind="one"), _top)
    )

# ---- batch 2: the halves split as the catalogue predicted (report, section 3): in the more
# liquid half the thin-volume weight beats the plain reversal and the mirror (0.96 against
# 0.86 / 0.86 at h0); in the less liquid half the mirror wins (0.95 against 0.91, thin 0.80).
# The interaction alone in each half, one book that uses each half's side, the plateau in
# the liquid half, and PS14's slow third.


def _ps18_split(k: int = 3, top: str = "thin", bot: str = "mirror", now: bool = False):
    """One book: the ``top`` weight in the more liquid half, the ``bot`` weight in the less
    liquid half."""

    def fn(p, c):
        h = _half(p, c)
        a = _ps18_score(k, top, now)(p, c)
        b = _ps18_score(k, bot, now)(p, c)
        with np.errstate(invalid="ignore"):
            return np.where(h >= 0, a, np.where(h < 0, b, np.nan))

    return fn


def _ps18_slow(score_fn, lo: float = 2 / 3):
    """``score_fn`` only in PS14's slowest third (slow >= 2/3: low turnover, low volatility)."""

    def fn(p, c):
        s = ps14_slow(p, c)
        with np.errstate(invalid="ignore"):
            return ops.gate(score_fn(p, c), s >= lo)

    return fn


for _top, _lab in ((True, "top"), (False, "bot")):
    _hn = "more" if _top else "less"
    _ps18(
        f"__int_{_lab}",
        f"Interaction alone (+ sum clip(av, -1, 1) z / sqrt 3) within the {_hn} liquid half",
        gated=True,
    )(_ps18_half(_ps18_score(kind="int"), _top))
_ps18(
    "__split",
    "One book: thin-volume weights clip(1 - av, 0, 2) in the more liquid half, the mirror "
    "clip(1 + av, 0, 2) in the less liquid half, k = 3",
)(_ps18_split())
_ps18("__split_k5", "__split with k = 5")(_ps18_split(5))
for _k in (2, 5):
    _ps18(f"__top_k{_k}", f"PS18 main with k = {_k} within the more liquid half", gated=True)(
        _ps18_half(_ps18_score(_k), True)
    )
    _ps18(f"__ctrl_top_k{_k}", f"Plain control, k = {_k}, more liquid half", gated=True)(
        _ps18_half(_ps18_score(_k, "one"), True)
    )
for _src, _d in (("nt", "trade-count"), ("perp", "move-size-neutral"), ("rank", "rank")):
    _ps18(f"__top_{_src}", f"PS18 main with the {_d} weight, more liquid half", gated=True)(
        _ps18_half(_ps18_score(src=_src), True)
    )
_ps18(
    "__top_steep",
    "Steeper thin-volume weight clip(1 - 2 av, 0, 3), more liquid half",
    gated=True,
)(_ps18_half(_ps18_score(kind="thin2"), True))
_ps18(
    "__mirror_bot_steep",
    "Steeper mirror clip(1 + 2 av, 0, 3), less liquid half",
    gated=True,
)(_ps18_half(_ps18_score(kind="mirror2"), False))
_ps18("__mirror_bot_k5", "Mirror with k = 5, less liquid half", gated=True)(
    _ps18_half(_ps18_score(5, "mirror"), False)
)
_ps18("__ctrl_bot_k5", "Plain control, k = 5, less liquid half", gated=True)(
    _ps18_half(_ps18_score(5, "one"), False)
)
_ps18("__1530_top", "PS18 main at 15:30, more liquid half", gated=True)(
    _ps18_half(_ps18_score(now=True), True)
)
_ps18("__1530_ctrl_top", "Plain control at 15:30, more liquid half", gated=True)(
    _ps18_half(_ps18_score(kind="one", now=True), True)
)
_ps18("__1530_mirror_bot", "Mirror at 15:30, less liquid half", gated=True)(
    _ps18_half(_ps18_score(kind="mirror", now=True), False)
)
_ps18("__1530_ctrl_bot", "Plain control at 15:30, less liquid half", gated=True)(
    _ps18_half(_ps18_score(kind="one", now=True), False)
)
for _kind, _d in (("thin", "thin-volume weight"), ("one", "plain"), ("mirror", "mirror")):
    _sfx = {"thin": "", "one": "_ctrl", "mirror": "_mirror"}[_kind]
    _ps18(f"__slow{_sfx}", f"PS18 {_d}, k = 3, only in PS14's slowest third", gated=True)(
        _ps18_slow(_ps18_score(kind=_kind))
    )

# ---- batch 3: in PS14's slowest third the mirror wins clearly (1.44 against plain 1.31 and
# thin 1.05 at h0): in quiet, rarely traded names the part of the move made on heavy volume
# reverts most (Campbell, Grossman & Wang's sign). Plateau over k and steepness, volume net of
# the move size, trade count, the thirds table, the slower half, 15:30 and the size halves.


def _ps18_band(score_fn, lo: float, hi: float = 2.0, half: int = 0):
    """``score_fn`` where PS14's slow is in [lo, hi); ``half`` 1 / -1 also keeps only the more
    / less liquid half."""

    def fn(p, c):
        s = ps14_slow(p, c)
        with np.errstate(invalid="ignore"):
            m = (s >= lo) & (s < hi)
            if half:
                h = _half(p, c)
                m = m & ((h >= 0) if half > 0 else (h < 0))
        return ops.gate(score_fn(p, c), m)

    return fn


_S3 = 2 / 3
for _k in (2, 5):
    _ps18(f"__slow_mirror_k{_k}", f"Mirror, k = {_k}, slowest third", gated=True)(
        _ps18_band(_ps18_score(_k, "mirror"), _S3)
    )
    _ps18(f"__slow_ctrl_k{_k}", f"Plain, k = {_k}, slowest third", gated=True)(
        _ps18_band(_ps18_score(_k, "one"), _S3)
    )
_ps18("__slow_mirror_steep", "Steeper mirror clip(1 + 2 av, 0, 3), slowest third", gated=True)(
    _ps18_band(_ps18_score(kind="mirror2"), _S3)
)
for _src, _d in (("perp", "av net of the move size"), ("nt", "trade count"), ("rank", "rank")):
    _ps18(f"__slow_mirror_{_src}", f"Mirror with the {_d} weight, slowest third", gated=True)(
        _ps18_band(_ps18_score(kind="mirror", src=_src), _S3)
    )
_ps18(
    "__slow_int",
    "Interaction alone (+ sum clip(av, -1, 1) z / sqrt 3), slowest third",
    gated=True,
)(_ps18_band(_ps18_score(kind="int"), _S3))
for _kind in ("thick", "thin"):
    _ps18(
        f"__slow_{_kind}5",
        f"Only the {'above' if _kind == 'thick' else 'below'}-median-volume days of the last 5, "
        "slowest third",
        gated=True,
    )(_ps18_band(_ps18_score(5, f"{_kind}only"), _S3))
for _w, _lo, _hi in (("fast", 0.0, 1 / 3), ("mid", 1 / 3, _S3)):
    _ps18(f"__{_w}_mirror", f"Mirror, k = 3, {_w} third of slow", gated=True)(
        _ps18_band(_ps18_score(kind="mirror"), _lo, _hi)
    )
    _ps18(f"__{_w}_ctrl", f"Plain, k = 3, {_w} third of slow", gated=True)(
        _ps18_band(_ps18_score(kind="one"), _lo, _hi)
    )
_ps18("__slowh_mirror", "Mirror, k = 3, slower half of slow (slow >= 1/2)", gated=True)(
    _ps18_band(_ps18_score(kind="mirror"), 0.5)
)
_ps18("__1530_slow_mirror", "Mirror at 15:30, slowest third", gated=True)(
    _ps18_band(_ps18_score(kind="mirror", now=True), _S3)
)
_ps18("__1530_slow_ctrl", "Plain at 15:30, slowest third", gated=True)(
    _ps18_band(_ps18_score(kind="one", now=True), _S3)
)
for _h, _lab in ((1, "top"), (-1, "bot")):
    _hn = "more" if _h > 0 else "less"
    _ps18(f"__slow_mirror_{_lab}", f"Mirror, slowest third, {_hn} liquid half", gated=True)(
        _ps18_band(_ps18_score(kind="mirror"), _S3, half=_h)
    )

# ---- batch 4: the mirror holds in the slowest third at every k, steeper is better (1.54),
# and the move-size-neutral volume is as good (1.51); the interaction alone there is -1.39 at
# h0. Combine the two, register the interaction with its paying sign, and widen the subset.
_ps18(
    "__slow_mirror_steep_perp",
    "Steeper mirror clip(1 + 2 av, 0, 3) on av net of the move size, slowest third",
    gated=True,
)(_ps18_band(_ps18_score(kind="mirror2", src="perp"), _S3))
_ps18(
    "__slow_volrev",
    "Interaction with its paying sign: - sum clip(av, -1, 1) z / sqrt 3 over the last 3 days "
    "(fade the heavy-volume part, follow the thin part), slowest third",
    gated=True,
)(_ps18_band(lambda p, c: -_ps18_score(kind="int")(p, c), _S3))
_ps18(
    "__slow_thick3", "Only the above-median-volume days of the last 3, slowest third", gated=True
)(_ps18_band(_ps18_score(3, "thickonly"), _S3))
_ps18("__slowh_mirror_steep", "Steeper mirror, slower half of slow", gated=True)(
    _ps18_band(_ps18_score(kind="mirror2"), 0.5)
)
_ps18("__1530_slow_mirror_steep", "Steeper mirror at 15:30, slowest third", gated=True)(
    _ps18_band(_ps18_score(kind="mirror2", now=True), _S3)
)


# --------------------------------------------------------------------------- PS31
# PS31 ``ats_signed_move``: a move made in smaller trades than usual was retail or noise and
# reverts; one made in larger trades than usual was institutional (worked over several days)
# and continues. Report: docs/alpha_research/reports/px_short/PS31.md.
# - z(d) = clip(x(d)/sigma(d), +-6) (PS6's ``ps6_z1``; ``ps6_z0`` for the partial day t).
# - tsz(d) = ln ats(d) minus the median of ln ats over d-63 .. d-1 (at least 40; the median
#   of the log is the log of the median), minus its cross-sectional median over members on d.
#   ats = dollars per trade, from one of three sources:
#   ``bar``  the daily bar: dv / trades (calendar day, extended hours and closing auction in
#            both; the catalogue's);
#   ``reg``  the 09:30-15:30 window of the minute bars on every day (snapshot volume_1530 *
#            vwap_1530 / trades_1530: no auction, no extended hours, like with like at 15:30);
#   ``tick`` the tick summary's mean continuous regular-hours trade size times the session
#            VWAP (auctions excluded).
# - g(d) = the "large-trade" measure: clip(tsz, +-1.5) (catalogue), or a rank-mapped
#   3 R(.) in [-1.5, 1.5] of a tick-summary trade-size split shock (share(d) minus its median
#   over d-63 .. d-1, minus the cross-sectional median): the block-volume share (large),
#   minus the odd-lot volume share (small), minus the sub-penny retail volume share.
# - Score = sum_{j<k} 2^-j z(d-j) g(d-j) (catalogue: follow the large-trade move, fade the
#   small-trade one). The newest day needs z and g, and at least k-1 of the k days.
# - Close panel (no suffix): d = t-1, every full-day series delayed one row (the tick
#   summary's whole-session columns are known the next session). ``__1530``: d = t, day t is
#   close(t-1) -> 15:30(t) with the ``reg`` trade size of 09:30-15:30 against the same window
#   on earlier days, then t-1, t-2 from full bars.


def _ps31(suffix: str, desc: str, horizon: str = "1-2d", **kw):
    return alpha(f"r2_ps31_ats_signed_move{suffix}", FAMILY, "PS31", desc, horizon=horizon, **kw)


def ps31_tick(p, c: Ctx, col: str) -> np.ndarray:
    """Whole-session tick-summary column ``col`` (``veyra.intraday.trades``) on the row of its
    own session: known only the next session, so callers delay it. A synthetic leak-test panel
    (ids without the '@' of real security ids) has no tick rows: NaN (the hand check seeds the
    key ``r2ps31_tk_<col>``)."""

    def f():
        if not any("@" in str(i) for i in p.ids[:50]):
            return np.full(p.ret.shape, np.nan, dtype=np.float32)
        from veyra.research.alphas.ix import _ix_data

        return np.array(_ix_data.trades(p, col), dtype=np.float32)

    return c.get(f"r2ps31_tk_{col}", f)


def ps31_lats(p, c: Ctx, src: str) -> np.ndarray:
    """ln ats (dollars per trade) on the row of its own session (``bar`` and ``tick`` are
    full-day values; ``reg`` is the 09:30-15:30 window, known at 15:30 of that session)."""

    def f():
        if src == "bar":
            v = _div(ps11_dv(p, c), np.where(p.trades > 0, p.trades.astype(np.float64), np.nan))
        elif src == "reg":
            n = c.snap("trades_1530").astype(np.float64)
            v = _div(ps11_dv1530(p, c), np.where(n > 0, n, np.nan))
        elif src == "tick":
            v = ps31_tick(p, c, "mean_trade_size").astype(np.float64) * p.vwap.astype(np.float64)
        else:
            raise ValueError(src)
        with np.errstate(divide="ignore", invalid="ignore"):
            lv = np.log(np.where(v > 0, v, np.nan))
        return np.where(np.isfinite(lv), lv, np.nan)

    return c.get(f"r2ps31_lats_{src}", f)


def ps31_shock(p, c: Ctx, src: str) -> np.ndarray:
    """Shock on the row of its own session: value minus its median over the 63 previous
    sessions (at least 40), minus the cross-sectional median over members. ``src`` "bar",
    "reg", "tick" (ln ats: this is tsz) or a tick-summary share column."""

    def f():
        if src in ("bar", "reg", "tick"):
            v = ps31_lats(p, c, src).astype(np.float64)
        else:
            v = ps31_tick(p, c, src).astype(np.float64)
        a = v - ops.delay(_ts_median(v, 63, 40), 1)
        return _xs_demed(a, p.member)

    return c.get(f"r2ps31_shock_{src}", f)


_PS31_SPLIT = {"blk": ("block_volume_share", 1.0), "odd": ("odd_lot_volume_share", -1.0),
               "rtl": ("retail_volume_share", -1.0)}  # fmt: skip


def ps31_g1(p, c: Ctx, src: str = "bar") -> np.ndarray:
    """g(t-1) on row t, the large-trade measure in [-1.5, 1.5]. ``bar``, ``reg``, ``tick``:
    clip(tsz, +-1.5); ``rk``: 3 R(tsz bar); ``perp``: tsz bar net of av (PS18's dollar-volume
    shock, cross-sectional OLS on av and a constant over members), clipped; ``blk``, ``odd``,
    ``rtl``: 3 R(+-shock of the tick trade-size split)."""

    def f():
        if src in ("bar", "reg", "tick"):
            return np.clip(ops.delay(ps31_shock(p, c, src), 1), -1.5, 1.5)
        if src == "rk":
            return 3 * ops.cs_rank(ops.delay(ps31_shock(p, c, "bar"), 1))
        if src == "perp":
            a = ps18_av1(p, c).astype(np.float64)
            y = ops.delay(ps31_shock(p, c, "bar"), 1).astype(np.float64)
            ok = np.isfinite(a) & np.isfinite(y)
            n = np.maximum(ok.sum(1), 1)[:, None]
            ma = np.where(ok, a, 0.0).sum(1, keepdims=True) / n
            my = np.where(ok, y, 0.0).sum(1, keepdims=True) / n
            da, dy = np.where(ok, a - ma, 0.0), np.where(ok, y - my, 0.0)
            with np.errstate(divide="ignore", invalid="ignore"):
                b = (da * dy).sum(1, keepdims=True) / (da * da).sum(1, keepdims=True)
            b = np.where(np.isfinite(b), b, 0.0)
            return np.clip(np.where(ok, y - my - b * (a - ma), np.nan), -1.5, 1.5)
        col, sgn = _PS31_SPLIT[src]
        r = ops.cs_rank(ops.delay(ps31_shock(p, c, col), 1))
        return np.float32(3 * sgn) * r

    return c.get(f"r2ps31_g1_{src}", f)


def ps31_g0(p, c: Ctx) -> np.ndarray:
    """g of the partial day t on row t: clip(tsz, +-1.5) of the 09:30-15:30 trade size of t
    against the same window on t-63 .. t-1 (known at 15:30)."""
    return c.get("r2ps31_g0", lambda: np.clip(ps31_shock(p, c, "reg"), -1.5, 1.5))


def ps31_days(p, c: Ctx, k: int, src: str = "bar", now: bool = False):
    """(z, g) of the k newest days, newest first."""
    z1, g1 = ps6_z1(p, c), ps31_g1(p, c, src)
    if now:
        yield ps6_z0(p, c), ps31_g0(p, c)
        k -= 1
    for j in range(k):
        yield ops.delay(z1, j), ops.delay(g1, j)


def _ps31_term(z: np.ndarray, g: np.ndarray, form: str) -> np.ndarray:
    """One day's term: ``int`` z g (catalogue), ``fade`` z min(g, 0) (the small-trade side
    only), ``follow`` z max(g, 0), ``w`` -z (1 - g/1.5) (a reversal tilted by trade size:
    weight 2 at g = -1.5, 0 at +1.5), ``ctrl`` -z (plain reversal on the same names),
    ``big`` z g on days with |z| > 1 only."""
    with np.errstate(invalid="ignore"):
        if form == "int":
            return z * g
        if form == "fade":
            return z * np.minimum(g, 0)
        if form == "follow":
            return z * np.maximum(g, 0)
        if form == "w":
            return -z * (1 - g / np.float32(1.5))
        if form == "ctrl":
            return -z
        if form == "big":
            return np.where(np.abs(z) > 1, z * g, 0)
    raise ValueError(form)


def ps31_score(p, c: Ctx, k: int = 3, src: str = "bar", form: str = "int", now: bool = False):
    """sum_{j<k} 2^-j term(z(d-j), g(d-j)); NaN where the newest day lacks z or g or fewer than
    k-1 days have both."""
    S = nv = ok0 = None
    for j, (z, g) in enumerate(ps31_days(p, c, k, src, now)):
        fin = np.isfinite(z) & np.isfinite(g)
        if j == 0:
            ok0 = fin
            S, nv = np.zeros(z.shape, dtype=np.float32), np.zeros(z.shape, dtype=np.float32)
        S += np.where(fin, np.float32(2.0**-j) * _ps31_term(z, g, form), 0).astype(np.float32)
        nv += fin
    S[~ok0 | (nv < k - 1)] = np.nan
    return S


def _ps31_score(k: int = 3, src: str = "bar", form: str = "int", now: bool = False):
    def fn(p, c):
        return ps31_score(p, c, k, src, form, now)

    return fn


def _ps31_wk(p, c: Ctx) -> np.ndarray:
    """Z_5(t-1) x clip(mean of tsz over t-5 .. t-1, +-1.5) (at least 4 days of tsz)."""
    g = ps31_g1(p, c, "bar")
    m = ops.ts_mean(np.clip(ops.delay(ps31_shock(p, c, "bar"), 1), -6, 6), 5, 4)
    m = np.where(np.isfinite(g), np.clip(m, -1.5, 1.5), np.nan)
    return ps14_zk(p, c, 5, False) * m


def _ps31_half(score_fn, top: bool):
    def fn(p, c):
        h = _half(p, c)
        with np.errstate(invalid="ignore"):
            return ops.gate(score_fn(p, c), h >= 0 if top else h < 0)

    return fn


# ---- batch 1: planned before any result
_ps31(
    "",
    "Sum over the last 3 days (to t-1) of 2^-j z clip(tsz, +-1.5): follow a move made in "
    "larger trades than usual (dollars per trade from the daily bar against its 63-session "
    "median, cross-sectional median removed), fade one made in smaller trades (catalogue "
    "main, k = 3)",
)(_ps31_score())
_ps31("__k1", "PS31 main with k = 1 (t-1 only)")(_ps31_score(1))
_ps31("__k5", "PS31 main with k = 5", horizon="3-5d")(_ps31_score(5))
_ps31("__big", "PS31 main counting only days with |z| > 1")(_ps31_score(form="big"))
_ps31(
    "__wk",
    "Week version: Z_5(t-1) x clip(mean tsz over t-5 .. t-1, +-1.5)",
    horizon="3-5d",
)(_ps31_wk)
_ps31(
    "__1530",
    "PS31 main at 15:30: day t (close t-1 -> 15:30) with its 09:30-15:30 trade size against "
    "the same window on earlier days, then t-1, t-2 from full bars",
)(_ps31_score(now=True))
_ps31(
    "__reg",
    "PS31 main with the trade size of the 09:30-15:30 minute-bar window on every day (no "
    "closing auction, no extended hours)",
)(_ps31_score(src="reg"))
_ps31(
    "__tick",
    "PS31 main with the tick summary's mean continuous regular-hours trade size (auctions "
    "excluded) times the session VWAP",
)(_ps31_score(src="tick"))
_ps31("__fade", "Small-trade side only: sum 2^-j z min(g, 0) (fade the small-trade moves)")(
    _ps31_score(form="fade")
)
_ps31("__follow", "Large-trade side only: sum 2^-j z max(g, 0) (follow the large-trade moves)")(
    _ps31_score(form="follow")
)
_ps31(
    "__w",
    "Reversal tilted by trade size: -sum 2^-j z (1 - g/1.5) (small-trade moves faded twice "
    "as hard, large-trade moves not faded)",
)(_ps31_score(form="w"))
_ps31("__ctrl", "Control: plain reversal -sum 2^-j z over the same names and days")(
    _ps31_score(form="ctrl")
)
_ps31(
    "__perp",
    "PS31 main with tsz net of the dollar-volume shock av (cross-sectional OLS each day): "
    "trade size, not volume",
)(_ps31_score(src="perp"))
_ps31("__rk", "PS31 main with g = 3 R(tsz) (rank shape, as the trade-size-split variants)")(
    _ps31_score(src="rk")
)
_ps31(
    "__blk",
    "Trade-size split from the tick summary: g = 3 R(block-volume share shock), blocks of "
    "10,000 shares or $200,000 (large-trade moves followed)",
)(_ps31_score(src="blk"))
_ps31(
    "__odd",
    "Trade-size split from the tick summary: g = -3 R(odd-lot volume share shock) (moves made "
    "in odd lots faded; odd lots on the tape from 2013-12-09 only)",
)(_ps31_score(src="odd"))
_ps31(
    "__rtl",
    "Trade-size split from the tick summary: g = -3 R(sub-penny retail volume share shock) "
    "(retail-driven moves faded)",
)(_ps31_score(src="rtl"))
for _h, _lab in ((1, "top"), (-1, "bot")):
    _hn = "more" if _h > 0 else "less"
    _ps31(f"__{_lab}", f"PS31 main within the {_hn} liquid half", gated=True)(
        _ps31_half(_ps31_score(), _h > 0)
    )

# ---- batch 2: the 15:30 reading is far better (1.01 at h0 against 0.38), and the regular-
# hours trade size (no auction, no extended hours) beats the daily bar's (0.63 against 0.38).
# The diagnostic agrees: with the regular-hours size the move of the day we wait out reverts
# most after small trades and least after large ones (the thesis); with the daily bar's size,
# where the closing auction inflates dollars per trade, the reverse. So: day t's own move and
# trade size to 15:30, older days on the regular-hours size; which side carries it; volume
# net of size; a tick-exact size; halves and PS14's slow third.


def ps31_tick15(p, c: Ctx, col: str) -> np.ndarray:
    """Tick-summary column known by 15:30 of its own session (``volume_1530``, ``vwap_1530``,
    ``n_trades_1530``, ``open_auction_volume``), on its own row; NaN on synthetic panels (the
    hand check seeds ``r2ps31_tk_<col>``)."""
    return ps31_tick(p, c, col)


def ps31_lats_t15(p, c: Ctx) -> np.ndarray:
    """ln dollars per continuous trade 09:30-15:30 from the tick summary: (volume_1530 minus
    the opening-auction volume) x vwap_1530 / n_trades_1530 (auction prints out of both),
    on its own row (known at 15:30 of that session)."""

    def f():
        v = ps31_tick15(p, c, "volume_1530").astype(np.float64)
        oa = ps31_tick15(p, c, "open_auction_volume").astype(np.float64)
        v = v - np.where(np.isfinite(oa) & (oa >= 0), oa, 0.0)
        n = ps31_tick15(p, c, "n_trades_1530").astype(np.float64)
        d = v * ps31_tick15(p, c, "vwap_1530").astype(np.float64)
        with np.errstate(divide="ignore", invalid="ignore"):
            lv = np.log(np.where((d > 0) & (n > 0), d / n, np.nan))
        return np.where(np.isfinite(lv), lv, np.nan)

    return c.get("r2ps31_lats_t15", f)


def ps31_shock15(p, c: Ctx, src: str) -> np.ndarray:
    """tsz on its own row for a 15:30-known size: ``reg`` (minute bars, = ps31_shock "reg") or
    ``t15`` (tick summary, continuous trades)."""
    if src == "reg":
        return ps31_shock(p, c, "reg")

    def f():
        v = ps31_lats_t15(p, c).astype(np.float64)
        return _xs_demed(v - ops.delay(_ts_median(v, 63, 40), 1), p.member)

    return c.get("r2ps31_shock_t15", f)


def _ps31_perp(y: np.ndarray, a: np.ndarray) -> np.ndarray:
    """Residual of a cross-sectional OLS of y on a and a constant (rows; NaN where either is)."""
    y, a = y.astype(np.float64), a.astype(np.float64)
    ok = np.isfinite(a) & np.isfinite(y)
    n = np.maximum(ok.sum(1), 1)[:, None]
    ma = np.where(ok, a, 0.0).sum(1, keepdims=True) / n
    my = np.where(ok, y, 0.0).sum(1, keepdims=True) / n
    da, dy = np.where(ok, a - ma, 0.0), np.where(ok, y - my, 0.0)
    with np.errstate(divide="ignore", invalid="ignore"):
        b = (da * dy).sum(1, keepdims=True) / (da * da).sum(1, keepdims=True)
    b = np.where(np.isfinite(b), b, 0.0)
    return np.where(ok, y - my - b * (a - ma), np.nan).astype(np.float32)


def ps31_gnow(p, c: Ctx, src: str = "reg") -> np.ndarray:
    """g on the row of its own session, for sizes known at 15:30 of that session: ``reg``,
    ``t15`` clip(tsz, +-1.5); ``rk`` 3 R(tsz reg); ``perp`` clip(tsz reg net of av1530 (PS3's
    09:30-15:30 dollar-volume shock against the same window), +-1.5). Row t is day t; delay
    it for older days."""

    def f():
        if src in ("reg", "t15"):
            return np.clip(ps31_shock15(p, c, src), -1.5, 1.5)
        if src == "rk":
            return 3 * ops.cs_rank(ps31_shock15(p, c, "reg"))
        if src == "perp":
            return np.clip(_ps31_perp(ps31_shock15(p, c, "reg"), av1530(p, c)), -1.5, 1.5)
        raise ValueError(src)

    return c.get(f"r2ps31_gnow_{src}", f)


def ps31_days2(p, c: Ctx, k: int, src: str = "reg", now: bool = True):
    """(z, g) of the k newest days, newest first, with g from ``ps31_gnow(src)`` on every day
    (day t at 15:30 with ``now``, else from t-1)."""
    g = ps31_gnow(p, c, src)
    z1 = ps6_z1(p, c)
    if now:
        yield ps6_z0(p, c), g
        k -= 1
    g1 = ops.delay(g, 1)
    for j in range(k):
        yield ops.delay(z1, j), ops.delay(g1, j)


def ps31_score2(p, c: Ctx, k: int = 3, src: str = "reg", form: str = "int", now: bool = True):
    """As ``ps31_score`` on ``ps31_days2``; ``form`` "wr" is "w" with g rank-mapped each day
    (3 R(g), so the tilt spans weights 0 to 2)."""
    S = nv = ok0 = None
    for j, (z, g) in enumerate(ps31_days2(p, c, k, src, now)):
        fin = np.isfinite(z) & np.isfinite(g)
        if form == "wr":
            g = 3 * ops.cs_rank(np.where(fin, g, np.nan))
        f = "w" if form == "wr" else form
        if j == 0:
            ok0 = fin
            S, nv = np.zeros(z.shape, dtype=np.float32), np.zeros(z.shape, dtype=np.float32)
        S += np.where(fin, np.float32(2.0**-j) * _ps31_term(z, g, f), 0).astype(np.float32)
        nv += fin
    S[~ok0 | (nv < k - 1)] = np.nan
    return S


def _ps31_s2(k: int = 3, src: str = "reg", form: str = "int", now: bool = True):
    def fn(p, c):
        return ps31_score2(p, c, k, src, form, now)

    return fn


_ps31(
    "__1530_k1",
    "Day t only: z(close t-1 -> 15:30) x clip(tsz of the 09:30-15:30 trade size against the "
    "same window on t-63 .. t-1, +-1.5)",
)(_ps31_s2(1))
_ps31("__1530_k1_ctrl", "Control: -z of day t to 15:30 alone, same names")(_ps31_s2(1, form="ctrl"))
_ps31("__1530_k2", "PS31 at 15:30 over day t and t-1, regular-hours trade size on both")(
    _ps31_s2(2)
)
_ps31(
    "__1530_reg",
    "PS31 at 15:30 over day t, t-1, t-2 with the 09:30-15:30 trade size on every day",
)(_ps31_s2())
_ps31("__1530_ctrl", "Control: -sum 2^-j z over day t (15:30), t-1, t-2, same names")(
    _ps31_s2(form="ctrl")
)
_ps31("__1530_fade", "__1530_reg, small-trade side only: sum 2^-j z min(g, 0)")(
    _ps31_s2(form="fade")
)
_ps31("__1530_follow", "__1530_reg, large-trade side only: sum 2^-j z max(g, 0)")(
    _ps31_s2(form="follow")
)
_ps31(
    "__1530_wr",
    "Reversal tilted by the rank of trade size at 15:30: -sum 2^-j z (1 - 2 R(tsz)) (weight 2 "
    "for the smallest-trade moves, 0 for the largest)",
)(_ps31_s2(form="wr"))
_ps31(
    "__wr",
    "Reversal tilted by the rank of the regular-hours trade size, to t-1: -sum 2^-j z "
    "(1 - 2 R(tsz))",
)(_ps31_s2(form="wr", now=False))
_ps31(
    "__1530_perp",
    "__1530_reg with tsz net of the 09:30-15:30 dollar-volume shock (cross-sectional OLS each "
    "day): trade size, not volume",
)(_ps31_s2(src="perp"))
_ps31("__1530_rk", "__1530_reg with g = 3 R(tsz)")(_ps31_s2(src="rk"))
_ps31(
    "__1530_t15",
    "__1530_reg with the tick summary's 09:30-15:30 dollars per continuous trade (opening "
    "auction out of volume and count) on every day",
)(_ps31_s2(src="t15"))
for _h, _lab in ((1, "top"), (-1, "bot")):
    _hn = "more" if _h > 0 else "less"
    _ps31(f"__1530_{_lab}", f"__1530_reg within the {_hn} liquid half", gated=True)(
        _ps31_half(_ps31_s2(), _h > 0)
    )
_ps31("__1530_slow", "__1530_reg within PS14's slowest third", gated=True)(
    _ps18_band(_ps31_s2(), _S3)
)

# ---- batch 3: trade size net of volume (``perp``) has the best IC (t 5.4) and gross (1.28);
# the less liquid half carries the effect (1.24 against 0.57) and PS14's slow third kills it
# (-0.18). Plateau, sides, halves and thirds on ``perp``; the catalogue's low-price and
# PSC17's trade-size-level predictions.


def ps31_px_rank(p, c: Ctx) -> np.ndarray:
    """Cross-sectional rank in [-0.5, 0.5] of the as-traded close of t-1 among members."""
    return c.get("r2ps31_pxr", lambda: ops.cs_rank(ops.delay(p.close, 1), p.member))


def ps31_ats_level(p, c: Ctx) -> np.ndarray:
    """PSC17: rank of the median 09:30-15:30 dollars per trade over t-63 .. t-1 among members
    (low = a stock traded in small lots)."""

    def f():
        lv = ps31_lats(p, c, "reg").astype(np.float64)
        return ops.cs_rank(ops.delay(_ts_median(lv, 63, 40), 1), p.member)

    return c.get("r2ps31_atslvl", f)


def _ps31_gate(score_fn, which: str):
    def fn(p, c):
        with np.errstate(invalid="ignore"):
            if which in ("lowpx", "hipx"):
                r = ps31_px_rank(p, c)
                m = r < 0 if which == "lowpx" else r >= 0
            else:
                r = ps31_ats_level(p, c)
                m = r < 0 if which == "smallats" else r >= 0
        return ops.gate(score_fn(p, c), m)

    return fn


for _k, _hz in ((1, "1-2d"), (2, "1-2d"), (5, "3-5d")):
    _ps31(f"__1530_perp_k{_k}", f"__1530_perp with k = {_k}", horizon=_hz)(_ps31_s2(_k, src="perp"))
_ps31("__1530_perp_fade", "__1530_perp, small-trade side only: sum 2^-j z min(g, 0)")(
    _ps31_s2(src="perp", form="fade")
)
_ps31("__1530_perp_follow", "__1530_perp, large-trade side only: sum 2^-j z max(g, 0)")(
    _ps31_s2(src="perp", form="follow")
)
for _h, _lab in ((1, "top"), (-1, "bot")):
    _hn = "more" if _h > 0 else "less"
    _ps31(f"__1530_perp_{_lab}", f"__1530_perp within the {_hn} liquid half", gated=True)(
        _ps31_half(_ps31_s2(src="perp"), _h > 0)
    )
_ps31("__1530_ctrl_bot", "Control: plain reversal at 15:30 (as __1530_ctrl), less liquid half",
      gated=True)(_ps31_half(_ps31_s2(form="ctrl"), False))  # fmt: skip
_ps31("__1530_perp_fast", "__1530_perp within PS14's fastest third (slow < 1/3)", gated=True)(
    _ps18_band(_ps31_s2(src="perp"), -1.0, 1 / 3)
)
_ps31("__1530_perp_mid", "__1530_perp within PS14's middle third", gated=True)(
    _ps18_band(_ps31_s2(src="perp"), 1 / 3, _S3)
)
for _w, _d in (
    ("lowpx", "below-median price (close of t-1)"),
    ("hipx", "above-median price"),
    ("smallats", "names usually traded in small lots (PSC17, below-median 63-session ats)"),
    ("bigats", "names usually traded in large lots (above-median ats)"),
):
    _ps31(f"__1530_perp_{_w}", f"__1530_perp within {_d}", gated=True)(
        _ps31_gate(_ps31_s2(src="perp"), _w)
    )

# ---- batch 4: day t alone is the best lookback on ``perp`` (k = 1: 1.61 at h0, IC t 6.3),
# and the effect sits in the less liquid half (1.60 against 0.27), small-lot names (1.48
# against 0.14), low prices (1.25 against 0.28) and PS14's fast third (1.15 against 0.60 in
# the middle). Combine k = 1 with the subsets, check the sides at k = 1, and the tick-exact
# trade size (continuous trades, opening auction out) net of the same volume shock.


def ps31_gperp_t15(p, c: Ctx) -> np.ndarray:
    """g on its own row: clip(tsz of the tick summary's 09:30-15:30 dollars per continuous
    trade, net of av1530 (cross-sectional OLS), +-1.5)."""
    return c.get(
        "r2ps31_gperp_t15",
        lambda: np.clip(_ps31_perp(ps31_shock15(p, c, "t15"), av1530(p, c)), -1.5, 1.5),
    )


def _ps31_k1(src: str = "perp", form: str = "int"):
    """Day t alone: term(z0, g0), g0 from ``ps31_gnow(src)`` or, for ``t15perp``,
    ``ps31_gperp_t15``. NaN where either is missing."""

    def fn(p, c):
        g = ps31_gperp_t15(p, c) if src == "t15perp" else ps31_gnow(p, c, src)
        z = ps6_z0(p, c)
        out = _ps31_term(z, g, form).astype(np.float32)
        return np.where(np.isfinite(z) & np.isfinite(g), out, np.nan)

    return fn


for _h, _lab in ((1, "top"), (-1, "bot")):
    _hn = "more" if _h > 0 else "less"
    _ps31(f"__1530_perp_k1_{_lab}", f"__1530_perp_k1 within the {_hn} liquid half", gated=True)(
        _ps31_half(_ps31_k1(), _h > 0)
    )
_ps31(
    "__1530_perp_k1_smallats",
    "__1530_perp_k1 within names usually traded in small lots (PSC17)",
    gated=True,
)(_ps31_gate(_ps31_k1(), "smallats"))
_ps31("__1530_perp_k1_fade", "__1530_perp_k1, small-trade side only: z min(g, 0)")(
    _ps31_k1(form="fade")
)
_ps31("__1530_perp_k1_follow", "__1530_perp_k1, large-trade side only: z max(g, 0)")(
    _ps31_k1(form="follow")
)
_ps31(
    "__1530_perp_k1_t15",
    "__1530_perp_k1 with the tick summary's dollars per continuous trade to 15:30 (opening "
    "auction out) net of the same volume shock",
)(_ps31_k1("t15perp"))
_ps31("__1530_perp_k1_vol", "__1530_perp_k1 sized by volatility (scale='vol')", scale="vol")(
    _ps31_k1()
)


# --------------------------------------------------------------------------- PS42
# PS42 ``extreme_day_info_split``: big moves with news drift, big moves without news (price
# pressure) revert. From the bar alone, a move that came mostly in the overnight gap and on
# heavy volume is read as news. Report: docs/alpha_research/reports/px_short/PS42.md.
# - z(d) = x(d)/sigma(d), not clipped, |z| capped at 8 (sigma(d): std of x over d-63 .. d-1,
#   PS3's ``sig``). Event: |z| > thr (3).
# - gs(d) = clip(x_on(d)/x(d), 0, 1): the share of the move that came overnight.
# - av(d), abnormal dollar volume: ``dv`` the daily bar against its 63-session median (PS18's
#   ``ps18_av1``, the catalogue's), ``reg`` the 09:30-15:30 window against the same window on
#   earlier sessions (PS3's ``av1530``: no closing auction, no extended hours).
# - info = 0.5 gs + 0.5 clip(av/2, 0, 1); ev(d) = sign(z) min(|z|, 8)/3 (2 info - 1): follow
#   when info is high, fade when low.
# - Score = carry(ev, H) = sum_{j<H} (1 - j/H) ev(d-j). Names with no event in the window are
#   neutral (gated); a session with fewer than 30 live universe names is NaN for every name.
# - Close panel (no ``1530``): d = t-1, full bars. ``__1530``: d = t, day t read at 15:30
#   (close t-1 -> 15:30 move over sigma(t), x_on of t, 09:30-15:30 volume of t against its own
#   norm); the older days t-1 .. t-H+1 from full bars with the 09:30-15:30 volume.
# - ``news`` (validation, not a bar alpha): info = 1 if a non-LIST Benzinga article is linked
#   to the stock (NW1/NW2 loaders; counts only): known by 15:30 of t for day t (K-window), in
#   the close-to-close window for full days (R-window, used from the next row).

_PS42_MIN_LIVE = 30


def _ps42(suffix: str, desc: str, horizon: str = "3-5d", **kw):
    return alpha(
        f"r2_ps42_extreme_day_info_split{suffix}", FAMILY, "PS42", desc, horizon=horizon,
        gated=True, **kw,
    )  # fmt: skip


def ps42_z(p, c: Ctx, now: bool) -> np.ndarray:
    """z on row t, |z| capped at 8 (not clipped at 6): day t to 15:30 over sigma(t) (``now``)
    or the full day t-1 over sigma(t-1)."""

    def f():
        if now:
            v = _div(xon_now(p, c) + xl_now(p, c), ops.ts_std(x_prev(p, c), 63, 40))
        else:
            v = _div(x_prev(p, c), sig(p, c))
        return np.clip(v, -8.0, 8.0)

    return c.get(f"r2ps42_z{int(now)}", f)


def ps42_gs(p, c: Ctx, now: bool) -> np.ndarray:
    """gs on row t: clip(x_on/x, 0, 1) of day t to 15:30 (``now``) or of the full day t-1."""

    def f():
        if now:
            on = xon_now(p, c)
            tot = on + xl_now(p, c)
        else:
            on, tot = xon_prev(p, c), x_prev(p, c)
        return np.clip(_div(on, tot), 0.0, 1.0)

    return c.get(f"r2ps42_gs{int(now)}", f)


def ps42_av(p, c: Ctx, now: bool, src: str = "reg") -> np.ndarray:
    """av on row t: day t's 09:30-15:30 dollar volume (``now``; ``src`` must be "reg"), or day
    t-1's: ``dv`` the daily bar against its 63-session median, ``reg`` its 09:30-15:30 window
    against the same window on earlier sessions."""
    if now:
        if src != "reg":
            raise ValueError("day t has only the 09:30-15:30 volume at 15:30")
        return av1530(p, c)
    if src == "dv":
        return ps18_av1(p, c, "dv")
    return c.get("r2ps42_av1reg", lambda: ops.delay(av1530(p, c), 1))


def ps42_rec(p, c: Ctx, now: bool) -> np.ndarray:
    """1 where the stock also had a full-day |z| > 3 within +-3 sessions of 63, 126, 189 or
    252 sessions before day d (d = t with ``now``, else t-1), an earnings-like cadence."""

    def f():
        big = (np.abs(ps42_z(p, c, False)) > 3).astype(np.float32)  # row r: day r-1
        s = 0 if now else 1
        out = np.zeros(big.shape, dtype=bool)
        for lag in (63, 126, 189, 252):
            for k in range(-3, 4):
                out |= ops.delay(big, s + lag - k - 1) > 0
        return out.astype(np.float32)

    return c.get(f"r2ps42_rec{int(now)}", f)


def ps42_news(p, c: Ctx, now: bool) -> np.ndarray:
    """1/0 news flag on row t (validation input): a non-LIST article known by 15:30 of t
    (``now``), or published in the close-to-close window of t-1."""
    from veyra.research.alphas.r2 import news as nw

    if now:
        return (nw._kx(c) >= 1).astype(np.float32)
    r = ops.delay((nw._rx(c) >= 1).astype(np.float32), 1)
    return np.where(np.isfinite(r), r, np.float32(0.0)).astype(np.float32)


def ps42_info(p, c: Ctx, now: bool, info: str = "both", src: str = "reg") -> np.ndarray:
    """info in [0, 1] on row t: ``both`` (catalogue: 0.5 gs + 0.5 clip(av/2, 0, 1)),
    ``gap`` (gs), ``vol`` (clip(av/2, 0, 1)), ``rec`` (both, set to 1 on a recurring date),
    ``news`` (the Benzinga flag), ``all`` (1: follow every big move, the control)."""
    if info == "all":
        return np.ones(p.ret.shape, dtype=np.float32)
    if info == "news":
        return ps42_news(p, c, now)
    gs = ps42_gs(p, c, now)
    va = np.clip(ps42_av(p, c, now, src) / np.float32(2.0), 0.0, 1.0)
    if info == "gap":
        return gs
    if info == "vol":
        return va
    b = np.float32(0.5) * gs + np.float32(0.5) * va
    if info == "both":
        return b
    if info == "rec":
        return np.where(ps42_rec(p, c, now) > 0, np.float32(1.0), b).astype(np.float32)
    raise ValueError(info)


def ps42_ev(
    p, c: Ctx, now: bool, thr: float = 3.0, info: str = "both", src: str = "reg",
    side: str = "both",
) -> np.ndarray:  # fmt: skip
    """ev on row t (day t at 15:30 with ``now``, else the full day t-1): sign(z) min(|z|, 8)/3
    (2 info - 1) where |z| > thr, NaN elsewhere. ``side`` "fade" keeps only events with
    info < 0.5, "follow" only info > 0.5 (the other events are not live)."""
    z = ps42_z(p, c, now)
    w = np.float32(2.0) * ps42_info(p, c, now, info, src) - np.float32(1.0)
    with np.errstate(invalid="ignore"):
        live = np.abs(z) > thr
        if side == "fade":
            live &= w < 0
        elif side == "follow":
            live &= w > 0
        e = z / np.float32(3.0) * w
    return np.where(live & np.isfinite(e), e, np.float32(np.nan)).astype(np.float32)


def _ps42_floor(c: Ctx, s: np.ndarray, n: int = _PS42_MIN_LIVE) -> np.ndarray:
    """NaN for every name on sessions with fewer than ``n`` live universe names."""
    k = (np.isfinite(s) & c.univ).sum(axis=1)
    return np.where((k >= n)[:, None], s, np.float32(np.nan)).astype(np.float32)


def ps42_carry(
    p, c: Ctx, H: int = 5, now: bool = True, thr: float = 3.0, info: str = "both",
    src: str = "reg", side: str = "both", day0: str = "same",
) -> np.ndarray:  # fmt: skip
    """carry(ev, H) = sum_{j<H} (1 - j/H) ev(d-j), gated to names with a live event, NaN on
    thin sessions. ``now``: d = t (day t at 15:30, then full days t-1 ..); else d = t-1.
    ``day0`` "all" scores day t (age 0) as a plain follow of the move whatever its info."""
    e1 = ps42_ev(p, c, False, thr, info, src, side)
    terms = []
    if now:
        i0, s0 = ("all", "both") if day0 == "all" else (info, side)
        terms.append((ps42_ev(p, c, True, thr, i0, "reg", s0), 1.0))
        terms += [(ops.delay(e1, j - 1), 1.0 - j / H) for j in range(1, H)]
    else:
        terms += [(ops.delay(e1, j), 1.0 - j / H) for j in range(H)]
    S = np.zeros(e1.shape, dtype=np.float32)
    live = np.zeros(e1.shape, dtype=bool)
    for e, w in terms:
        fin = np.isfinite(e)
        S += np.where(fin, np.float32(w) * e, np.float32(0.0))
        live |= fin
    return _ps42_floor(c, ops.gate(S, live))


def _ps42_score(**kw):
    def fn(p, c):
        return ps42_carry(p, c, **kw)

    return fn


def _ps42_half(score_fn, top: bool):
    def fn(p, c):
        s = score_fn(p, c)
        h = _half(p, c)
        with np.errstate(invalid="ignore"):
            return _ps42_floor(c, ops.gate(s, h >= 0 if top else h < 0))

    return fn


# ---- batch 1: planned before any result
_ps42(
    "",
    "Close panel (d = t-1): on days with |z| > 3, sign(z) min(|z|, 8)/3 (2 info - 1) with "
    "info = 0.5 x overnight share of the move + 0.5 clip(av/2, 0, 1) (daily-bar dollar volume "
    "against its 63-session median), carried 5 sessions with linear decay: catalogue main",
)(_ps42_score(now=False, src="dv"))
_ps42(
    "__reg",
    "Catalogue main with the 09:30-15:30 dollar volume against the same window on earlier "
    "sessions (no closing auction, no extended hours)",
)(_ps42_score(now=False, src="reg"))
_ps42(
    "__all",
    "Control for the main: every |z| > 3 day of t-1 .. t-5 followed (info = 1), carried 5 "
    "sessions; its negative is the plain fade of big moves",
)(_ps42_score(now=False, info="all"))
_ps42(
    "__1530",
    "Main at 15:30 (d = t): day t's close t-1 -> 15:30 move, overnight share and 09:30-15:30 "
    "volume, then full days t-1 .. t-4 (09:30-15:30 volume), carried 5 sessions",
)(_ps42_score())
_ps42(
    "__1530_all",
    "Control for __1530: every |z| > 3 day followed (info = 1) at the same timing",
)(_ps42_score(info="all"))
_ps42("__1530_gap", "__1530 with info = overnight share only")(_ps42_score(info="gap"))
_ps42("__1530_vol", "__1530 with info = clip(av/2, 0, 1) only (volume)")(_ps42_score(info="vol"))
_ps42(
    "__1530_rec",
    "__1530 with info = 1 on a recurring date (a |z| > 3 day within +-3 sessions of 63, 126, "
    "189 or 252 sessions before: earnings-like cadence)",
)(_ps42_score(info="rec"))
_ps42(
    "__1530_split",
    "__1530 with day t (age 0) followed whatever its info, the split from age 1 on (NW2: big "
    "moves with or without news continue about a day)",
)(_ps42_score(day0="all"))
_ps42(
    "__1530_news",
    "Validation, not a bar alpha: __1530 with info = the Benzinga news flag (a non-LIST "
    "article known by 15:30 for day t, in the close-to-close window for full days): the "
    "upper bound of the bar classifier",
)(_ps42_score(info="news"))
_ps42(
    "__1530_z", "__1530 with the winsorised z transform (sizes by the event value)", transform="z"
)(_ps42_score())
_ps42("__1530_h3", "__1530 carried 3 sessions", horizon="1-3d")(_ps42_score(H=3))
_ps42("__1530_h10", "__1530 carried 10 sessions", horizon="5-10d")(_ps42_score(H=10))
_ps42("__1530_t25", "__1530 with event threshold |z| > 2.5")(_ps42_score(thr=2.5))
_ps42("__1530_t4", "__1530 with event threshold |z| > 4")(_ps42_score(thr=4.0))
_ps42("__1530_fade", "__1530, low-info events only (info < 0.5: fade)")(_ps42_score(side="fade"))
_ps42("__1530_follow", "__1530, high-info events only (info > 0.5: follow)")(
    _ps42_score(side="follow")
)


# ---- batch 2: the event study (report, section 3) splits the big moves by age, not by side.
# Every big move continues the next day (x(t+1): +0.06 sigma; the low-info fifth +0.15).
# From t+2 on the low-info fifth (info < about 0.19: no supporting gap, light volume)
# reverts (-0.16 sigma over t+2 .. t+5), the middle three fifths drift a little (+0.04) and
# the top fifth is flat. The catalogue's linear 2 info - 1 fades the low-info moves on the
# day they continue and follows the top fifth, which does nothing. Score by age instead:
# a = 0 is day t (read at 15:30), a >= 1 the full day t-a; held flat over the stated ages.


def _ps42_sel(p, c: Ctx, now: bool, sel: str, cut: float, src: str) -> np.ndarray:
    """Event subset on row t: ``all``, ``lo`` (info < cut), ``mid`` (cut <= info < 0.75),
    ``hi`` (info >= cut), ``nonews`` / ``news`` (the Benzinga flag, validation only)."""
    if sel == "all":
        return np.ones(p.ret.shape, dtype=bool)
    if sel in ("nonews", "news"):
        n = ps42_news(p, c, now) > 0
        return ~n if sel == "nonews" else n
    i = ps42_info(p, c, now, "both", src)
    with np.errstate(invalid="ignore"):
        if sel == "lo":
            return i < cut
        if sel == "mid":
            return (i >= cut) & (i < 0.75)
        if sel == "hi":
            return i >= cut
    raise ValueError(sel)


def ps42_ages(
    p, c: Ctx, parts, now: bool = True, thr: float = 3.0, cut: float = 0.25, src: str = "reg",
    floor: int = _PS42_MIN_LIVE,
) -> np.ndarray:  # fmt: skip
    """Sum over ``parts`` = [(a0, a1, sel, sgn[, thr]), ...] of sgn sign(z) min(|z|, 8)/3 for
    events (|z| > thr, the part's own thr if given) in subset ``sel`` aged a0 .. a1 sessions
    (flat weight). ``sel`` "lw" is the low-info subset weighted 1 - info/cut (continuous).
    With ``now`` age 0 is day t read at 15:30 and age a >= 1 the full day t-a; without it age
    a is the full day t-1-a. Gated to names with a live term; NaN on sessions with fewer than
    ``floor`` live names."""
    base = {}

    def ev(day0: bool, sel: str, th: float) -> np.ndarray:
        k = (day0, sel, th)
        if k not in base:
            z = ps42_z(p, c, day0)
            w = np.float32(1.0)
            if sel == "lw":
                w = 1 - ps42_info(p, c, day0, "both", src) / np.float32(cut)
            with np.errstate(invalid="ignore"):
                m = (np.abs(z) > th) & _ps42_sel(p, c, day0, "lo" if sel == "lw" else sel, cut, src)
            e = z / np.float32(3.0) * w
            base[k] = np.where(m, e, np.float32(np.nan)).astype(np.float32)
        return base[k]

    S = np.zeros(p.ret.shape, dtype=np.float32)
    live = np.zeros(p.ret.shape, dtype=bool)
    for part in parts:
        a0, a1, sel, sgn = part[:4]
        th = part[4] if len(part) > 4 else thr
        for a in range(a0, a1 + 1):
            day0 = now and a == 0
            e = ev(True, sel, th) if day0 else ops.delay(ev(False, sel, th), a - 1 if now else a)
            fin = np.isfinite(e)
            S += np.where(fin, np.float32(sgn) * e, np.float32(0.0))
            live |= fin
    return _ps42_floor(c, ops.gate(S, live), floor)


def _ps42_ages(parts, **kw):
    def fn(p, c):
        return ps42_ages(p, c, parts, **kw)

    return fn


_PS42_TS = [(0, 0, "all", 1), (1, 5, "lo", -1)]

_ps42(
    "__1530_d0",
    "Every |z| > 3 move of day t to 15:30 followed for one session (age 0 only): the "
    "next-day continuation alone",
    horizon="1-2d",
)(_ps42_ages([(0, 0, "all", 1)]))
_ps42(
    "__1530_lofade",
    "Low-info big moves (info < 0.25: little gap, light 09:30-15:30 volume) faded at ages "
    "1 .. 5 (skip the day they continue), flat weight",
)(_ps42_ages([(1, 5, "lo", -1)]))
_ps42(
    "__1530_ts",
    "Term structure: every big move followed at age 0 (day t at 15:30), low-info big moves "
    "(info < 0.25) faded at ages 1 .. 5",
)(_ps42_ages(_PS42_TS))
_ps42(
    "__1530_ts_mid",
    "__1530_ts plus the middle-info moves (0.25 <= info < 0.75) followed at ages 1 .. 9",
    horizon="5-10d",
)(_ps42_ages(_PS42_TS + [(1, 9, "mid", 1)]))
_ps42("__1530_ts_z", "__1530_ts with the winsorised z transform", transform="z")(
    _ps42_ages(_PS42_TS)
)
_ps42("__1530_ts_c15", "__1530_ts with the low-info cut at 0.15")(_ps42_ages(_PS42_TS, cut=0.15))
_ps42("__1530_ts_c35", "__1530_ts with the low-info cut at 0.35")(_ps42_ages(_PS42_TS, cut=0.35))
_ps42(
    "__1530_ts_news",
    "Validation, not a bar alpha: __1530_ts with the fade on big moves without a non-LIST "
    "Benzinga article (the true news flag) instead of low info",
)(_ps42_ages([(0, 0, "all", 1), (1, 5, "nonews", -1)]))
_ps42(
    "__lofade",
    "Close panel (d = t-1): low-info big moves of t-1 .. t-5 (info < 0.25, 09:30-15:30 "
    "volume) faded, flat weight",
)(_ps42_ages([(0, 4, "lo", -1)], now=False))


# ---- batch 3: __1530_ts works (1.04 at h0, residual 0.98; z transform 1.15) but the cut is a
# spike (0.15 / 0.25 / 0.35: 0.68 / 1.04 / 0.67), the parts alone are thin (the 30-name floor
# leaves __1530_d0 live on 32% of sessions, __1530_lofade on 47%), and the event study puts
# the reversal in the very lowest info and the largest moves. Smooth the cut, vary the ages and
# thresholds of each part, the floor, the halves and the sizing.


def _ps42_ts_half(top: bool, **kw):
    def fn(p, c):
        s = ps42_ages(p, c, _PS42_TS, floor=0, **kw)
        h = _half(p, c)
        with np.errstate(invalid="ignore"):
            return _ps42_floor(c, ops.gate(s, h >= 0 if top else h < 0))

    return fn


_ps42(
    "__1530_ts_w",
    "__1530_ts with the fade weighted 1 - info/0.35 (continuous; 1 at info 0, 0 from 0.35)",
)(_ps42_ages([(0, 0, "all", 1), (1, 5, "lw", -1)], cut=0.35))
_ps42("__1530_ts_a3", "__1530_ts with the fade at ages 1 .. 3")(
    _ps42_ages([(0, 0, "all", 1), (1, 3, "lo", -1)])
)
_ps42("__1530_ts_a9", "__1530_ts with the fade at ages 1 .. 9", horizon="5-10d")(
    _ps42_ages([(0, 0, "all", 1), (1, 9, "lo", -1)])
)
_ps42("__1530_ts_d0t25", "__1530_ts with the age-0 follow on |z| > 2.5 (fade still |z| > 3)")(
    _ps42_ages([(0, 0, "all", 1, 2.5), (1, 5, "lo", -1)])
)
_ps42("__1530_ts_fz4", "__1530_ts with the fade only on |z| > 4 (the follow on |z| > 3)")(
    _ps42_ages([(0, 0, "all", 1), (1, 5, "lo", -1, 4.0)])
)
_ps42(
    "__1530_lo_rt",
    "Low-info big moves only (info < 0.25): followed at age 0, faded at ages 1 .. 5",
)(_ps42_ages([(0, 0, "lo", 1), (1, 5, "lo", -1)]))
_ps42("__1530_ts_f15", "__1530_ts with the live-name floor at 15 instead of 30")(
    _ps42_ages(_PS42_TS, floor=15)
)
_ps42("__1530_d0_f15", "__1530_d0 with the live-name floor at 15", horizon="1-2d")(
    _ps42_ages([(0, 0, "all", 1)], floor=15)
)
_ps42("__1530_lofade_f15", "__1530_lofade with the live-name floor at 15")(
    _ps42_ages([(1, 5, "lo", -1)], floor=15)
)
_ps42("__1530_ts_top", "__1530_ts within the more liquid half (63-session dollar volume)")(
    _ps42_ts_half(True)
)
_ps42("__1530_ts_bot", "__1530_ts within the less liquid half")(_ps42_ts_half(False))
_ps42("__1530_ts_vol", "__1530_ts sized by volatility (scale='vol')", scale="vol")(
    _ps42_ages(_PS42_TS)
)


# ---- batch 4: is it the info split or just the shape? The same term structure with the fade
# on every big move (no info) and on the high-info moves only (the contrast).

_ps42(
    "__1530_ts_ctrl",
    "Control for __1530_ts: every big move followed at age 0 and faded at ages 1 .. 5, "
    "whatever its info",
)(_ps42_ages([(0, 0, "all", 1), (1, 5, "all", -1)]))
_ps42(
    "__1530_ts_hi",
    "Contrast for __1530_ts: every big move followed at age 0, the high-info ones (info >= "
    "0.25) faded at ages 1 .. 5",
)(_ps42_ages([(0, 0, "all", 1), (1, 5, "hi", -1)]))


# ---- batch 5: the fade selects (fade every big move 0.21 at h0, the high-info ones 0.39,
# the low-info ones 1.04). Plateau of the cut around 0.25 for the z-transform version.

for _c in (0.20, 0.30):
    _ps42(
        f"__1530_ts_z_c{int(_c * 100)}",
        f"__1530_ts_z with the low-info cut at {_c:.2f}",
        transform="z",
    )(_ps42_ages(_PS42_TS, cut=_c))


# --------------------------------------------------------------------------- PS45
# PS45 ``rule201_trigger_daily``: when a stock trades 10% below its prior close, Rule 201 (from
# 2011-02-28) bars short sales at or below the national best bid for the rest of that day and
# all of the next. Bird, Ruchti, Barardehi & Karolyi (OFR WP 23-08) find about 35 bp a day of
# extra return while restricted against near misses, with no give-back. Report:
# docs/alpha_research/reports/px_short/PS45.md.
# - m(d) = low(d) / close(d-1) - 1: the session low against the prior (official, repaired)
#   close, both as traded. The catalogue's (1 + r_on) low / open - 1 is the same number on days
#   without a split or a dividend; on a day with either, m is NaN (the rule uses the unadjusted
#   prior close). Also NaN where the bar of d-1 is ``suspect`` (bad prior close) and, for full
#   days, where the bar of d is.
# - The low. At 15:30 (d = t) only a breach before 15:30 is known: the tick summary's
#   ``low_1530`` (lowest price-eligible regular trade 09:30-15:30 by the consolidated high/low
#   rule: no odd lots, no out-of-sequence or average-price prints; known at 15:30), the minute
#   bars' snapshot ``low_1530`` where the tick row is missing. Never the full-day low for day t.
#   For full days (d <= t-1) the tick summary's regular-session ``low`` (known the next
#   session), the daily bar's low where the tick row is missing.
# - ev(d) = +1 if m <= -0.10 (triggered), -1 if -0.10 < m <= -0.07 (near miss), 0 for other
#   names with an m; NaN without one.
# - Score = ev held H sessions without decay (overlapping events add): on the 15:30 panel day
#   t at 15:30 (age 0: the position earns close t -> close t+1, the restricted day), then full
#   days t-1 .. t-H+1; on the close panel d = t-1 .. t-H (the restricted day has passed: the
#   "no give-back" test). The hold is part of the thesis (the restriction lasts one more
#   session); H = 1 is the thesis, longer H tests the give-back.
# - Not gated (unless ``__g``): names without an event hold 0 and rank in the middle, so each
#   event name is hedged by its industry (and the styles) after neutralisation. A session with
#   fewer than ``floor`` event names among universe members is NaN for every name.

_PS45_TRIG = -0.10
_PS45_NEAR = -0.07


def _ps45(suffix: str, desc: str, horizon: str = "1-2d", **kw):
    return alpha(
        f"r2_ps45_rule201_trigger_daily{suffix}", FAMILY, "PS45", desc, horizon=horizon, **kw
    )


def ps45_low(p, c: Ctx, now: bool, src: str = "tick") -> np.ndarray:
    """The session low on the row of its own session, as traded. ``now``: 09:30-15:30 (known
    at 15:30); else the regular session (known the next session). ``src`` "tick": the tick
    summary, the minute bars (``now``) or the daily bar where it has no row; "mb": the minute
    bars' snapshot low (``now``) or the daily bar."""

    def f():
        mb = (c.snap("low_1530") if now else p.low).astype(np.float64)
        if src == "mb":
            v = mb
        elif src == "tick":
            tk = ps31_tick(p, c, "low_1530" if now else "low").astype(np.float64)
            v = np.where(np.isfinite(tk) & (tk > 0), tk, mb)
        else:
            raise ValueError(src)
        return np.where(np.isfinite(v) & (v > 0), v, np.nan)

    return c.get(f"r2ps45_low{int(now)}_{src}", f, double=True)


def ps45_m(p, c: Ctx, now: bool, src: str = "tick") -> np.ndarray:
    """m on row t: day t's 09:30-15:30 low against the close of t-1 (``now``), or day t-1's
    regular-session low against the close of t-2. NaN on a split or dividend day and where the
    prior close's bar (or, for a full day, the day's own bar) is ``suspect``."""

    def f():
        low = ps45_low(p, c, now, src)
        pc = ops.delay(p.close.astype(np.float64), 1)
        sp = p.split.astype(np.float64)
        dv = p.div.astype(np.float64)
        ok = (~np.isfinite(sp) | (sp == 1.0)) & (~np.isfinite(dv) | (dv == 0.0))
        ok[1:] &= ~p.suspect[:-1]
        ok[0] = False
        if not now:
            ok &= ~p.suspect
        with np.errstate(invalid="ignore", divide="ignore"):
            m = low / pc - 1.0
        m = np.where(ok & np.isfinite(m) & (pc > 0), m, np.nan).astype(np.float32)
        return ops.delay(m, 1) if not now else m

    return c.get(f"r2ps45_m{int(now)}_{src}", f)


def ps45_ev(
    p, c: Ctx, now: bool, kind: str = "pair", near: float = _PS45_NEAR, deep: float = -1.0,
    src: str = "tick",
) -> np.ndarray:  # fmt: skip
    """ev on row t (day t at 15:30 with ``now``, else the full day t-1), 0 for names with an m
    and no event, NaN without an m. ``kind`` "pair": +1 triggered (deep < m <= -0.10), -1 near
    miss (-0.10 < m <= near); "trig": the +1 leg only; "near": the -1 leg only; "all": +1 for
    every m <= near (the control: the same falls without the threshold split)."""
    m = ps45_m(p, c, now, src)
    with np.errstate(invalid="ignore"):
        trig = (m <= _PS45_TRIG) & (m > deep)
        nm = (m > _PS45_TRIG) & (m <= near)
        if kind == "pair":
            e = np.where(trig, 1.0, np.where(nm, -1.0, 0.0))
        elif kind == "trig":
            e = np.where(trig, 1.0, 0.0)
        elif kind == "near":
            e = np.where(nm, -1.0, 0.0)
        elif kind == "all":
            e = np.where(m <= near, 1.0, 0.0)
        else:
            raise ValueError(kind)
    return np.where(np.isfinite(m), e, np.nan).astype(np.float32)


def ps45_expiry(p, c: Ctx, src: str = "tick") -> np.ndarray:
    """The catalogue's "after expiry" leg at 15:30, on row t: -1 if day t-1 (full session)
    triggered and day t has not re-triggered by 15:30 (its restriction covered day t and ends
    at the close of t, so the position earns the first unrestricted day t+1); 0 for other names
    with both m; NaN otherwise."""
    m1, m0 = ps45_m(p, c, False, src), ps45_m(p, c, True, src)
    with np.errstate(invalid="ignore"):
        e = np.where((m1 <= _PS45_TRIG) & (m0 > _PS45_TRIG), -1.0, 0.0)
    return np.where(np.isfinite(m1) & np.isfinite(m0), e, np.nan).astype(np.float32)


def _ps45_floor(c: Ctx, s: np.ndarray, floor: int) -> np.ndarray:
    """NaN for every name on sessions with fewer than ``floor`` universe names whose score is
    non-zero (no live event: no position, decision of 2026-12-18 on dead sessions)."""
    k = (np.isfinite(s) & (s != 0) & c.univ).sum(axis=1)
    return np.where((k >= floor)[:, None], s, np.float32(np.nan)).astype(np.float32)


def _ps45_sum(terms: list[np.ndarray]) -> np.ndarray:
    """Sum of event arrays, NaN as 0, finite where any term is."""
    S = np.zeros(terms[0].shape, dtype=np.float32)
    fin = np.zeros(terms[0].shape, dtype=bool)
    for e in terms:
        f = np.isfinite(e)
        S += np.where(f, e, np.float32(0.0))
        fin |= f
    return np.where(fin, S, np.float32(np.nan)).astype(np.float32)


def ps45_score(
    p, c: Ctx, H: int = 1, now: bool = True, kind: str = "pair", near: float = _PS45_NEAR,
    deep: float = -1.0, src: str = "tick", half: int = 0, gate: bool = False,
    floor: int = 3, expiry: float = 0.0,
) -> np.ndarray:  # fmt: skip
    """ev held H sessions without decay: ``now`` day t at 15:30 then full days t-1 ..
    t-H+1; else full days t-1 .. t-H. ``half`` +1 / -1 keeps events of the more / less liquid
    half only (63-session dollar volume through t-1). ``expiry`` adds that multiple of the
    after-expiry leg (``ps45_expiry``). ``gate``: names without an event are NaN (register with
    ``gated=True``)."""
    e1 = ps45_ev(p, c, False, kind, near, deep, src)
    if now:
        terms = [ps45_ev(p, c, True, kind, near, deep, src)]
        terms += [ops.delay(e1, j - 1) for j in range(1, H)]
    else:
        terms = [ops.delay(e1, j) for j in range(H)]
    if expiry:
        terms.append(np.float32(expiry) * ps45_expiry(p, c, src))
    S = _ps45_sum(terms)
    if half:
        h = _half(p, c)
        with np.errstate(invalid="ignore"):
            keep = (h >= 0) if half > 0 else (h < 0)
        S = np.where(keep | ~np.isfinite(S), S, np.float32(0.0)).astype(np.float32)
    if gate:
        S = ops.gate(S, S != 0)
    return _ps45_floor(c, S, floor)


def _ps45_score(**kw):
    def fn(p, c):
        return ps45_score(p, c, **kw)

    return fn


# ---- batch 1: planned before any result
_ps45(
    "",
    "Close panel (d = t-1): +1 if day t-1's regular-session low was 10% or more below the "
    "close of t-2 (Rule 201 triggered), -1 for near misses (7-10% below), 0 for other names, "
    "held 1 session; the restricted day has passed: the catalogue's no-give-back test",
)(_ps45_score(now=False))
_ps45(
    "__1530",
    "15:30 (d = t): +1 if day t's 09:30-15:30 low (tick summary) is 10% or more below the close "
    "of t-1 (Rule 201 triggered before 15:30), -1 for near misses (7-10%), 0 for other names, "
    "held 1 session: the position earns the restricted day t+1. Catalogue main",
)(_ps45_score())
for _h in (2, 3):
    _ps45(
        f"__1530_h{_h}",
        f"__1530 held {_h} sessions (events of day t at 15:30 and full days t-1 .. t-{_h - 1}): "
        "catalogue H",
    )(_ps45_score(H=_h))
_ps45(
    "__1530_nb8",
    "__1530 with the near-miss band (-10%, -8%]: catalogue variant",
)(_ps45_score(near=-0.08))
_ps45(
    "__1530_trig",
    "__1530, the triggered names alone (+1; every other name 0): catalogue variant",
)(_ps45_score(kind="trig"))
_ps45(
    "__1530_near",
    "__1530, the near misses alone (-1; every other name 0): the other leg",
)(_ps45_score(kind="near"))
_ps45(
    "__1530_all_ctrl",
    "Control: +1 for every name whose 09:30-15:30 low is 7% or more below the close of t-1 "
    "(the same large falls, no threshold split), held 1 session",
)(_ps45_score(kind="all"))


def _ps45_exp(p, c):
    return _ps45_floor(c, ps45_expiry(p, c), 3)


_ps45(
    "__1530_exp",
    "After-expiry leg alone: -1 if day t-1 triggered (full session) and day t has not "
    "re-triggered by 15:30, so the position earns the first unrestricted day: catalogue variant",
)(_ps45_exp)
_ps45(
    "__1530_comb",
    "__1530 plus the after-expiry leg (-1 on names triggered on day t-1 and not again by 15:30 "
    "of t)",
)(_ps45_score(expiry=1.0))
_ps45(
    "__1530_rd13",
    "__1530 with the triggered side cut to (-13%, -10%]: names just past the threshold against "
    "names just short of it (a discontinuity design; deeper falls are news and continue)",
)(_ps45_score(deep=-0.13))
_ps45(
    "__1530_mb",
    "__1530 with the minute bars' 15:30 snapshot low instead of the tick summary's (source check)",
)(_ps45_score(src="mb"))
_ps45(
    "__1530_g",
    "__1530 gated: only event names are scored and neutralised among themselves (no hedge by "
    "the non-event names)",
    gated=True,
)(_ps45_score(gate=True))
_ps45("__1530_top", "__1530, events in the more liquid half only")(_ps45_score(half=1))
_ps45("__1530_bot", "__1530, events in the less liquid half only")(_ps45_score(half=-1))
_ps45("__1530_vol", "__1530 sized by volatility (scale='vol')", scale="vol")(_ps45_score())


# ---- batch 2: the restricted-day premium is not there (triggered names do worse than near
# misses on the restricted day, -13 bp), and the loss is largest on the first unrestricted day
# (-27 bp against near misses, age 1), then fades (age 2 -6 bp, ages 3+ about 0): the
# catalogue's "after expiry" leg (delayed shorting) carries the thesis. Scored by age a since
# the event day (a = 0: day t by 15:30; a >= 1: the full session t-a).


def ps45_aged(
    p, c: Ctx, ages: tuple[int, ...] = (1,), kind: str = "trig", deep: float = -1.0,
    retrig: bool = False, near: float = _PS45_NEAR,
) -> np.ndarray:  # fmt: skip
    """Sum over ``ages`` of the event value of the session t-a on row t: "trig" -1 where it
    triggered (deep < m <= -0.10); "pair" also +1 for its near misses; "all" -1 for every
    m <= near (the control). Unless ``retrig``, an event of age a >= 1 counts only if the stock
    has not triggered again since (full sessions t-a+1 .. t-1, and day t by 15:30): its
    restriction has ended by the close of t. 0 for names with an m and no event, NaN
    without one."""
    m0 = ps45_m(p, c, True)
    m1 = ps45_m(p, c, False)
    terms = []
    for a in ages:
        mm = m0 if a == 0 else ops.delay(m1, a - 1)
        with np.errstate(invalid="ignore"):
            trig = (mm <= _PS45_TRIG) & (mm > deep)
            nm = (mm > _PS45_TRIG) & (mm <= near)
            if kind == "trig":
                e = np.where(trig, -1.0, 0.0)
            elif kind == "pair":
                e = np.where(trig, -1.0, np.where(nm, 1.0, 0.0))
            elif kind == "all":
                e = np.where(mm <= near, -1.0, 0.0)
            else:
                raise ValueError(kind)
            if a >= 1 and not retrig:
                again = m0 <= _PS45_TRIG
                for j in range(1, a):
                    again |= ops.delay(m1, j - 1) <= _PS45_TRIG
                ok = np.isfinite(mm) & np.isfinite(m0)
                e = np.where(again, 0.0, e)
            else:
                ok = np.isfinite(mm)
        terms.append(np.where(ok, e, np.nan).astype(np.float32))
    return _ps45_sum(terms)


def _ps45_aged(half: int = 0, floor: int = 3, **kw):
    def fn(p, c):
        S = ps45_aged(p, c, **kw)
        if half:
            h = _half(p, c)
            with np.errstate(invalid="ignore"):
                keep = (h >= 0) if half > 0 else (h < 0)
            S = np.where(keep | ~np.isfinite(S), S, np.float32(0.0)).astype(np.float32)
        return _ps45_floor(c, S, floor)

    return fn


_ps45(
    "__1530_exp_pair",
    "After expiry against near misses: -1 if day t-1 triggered (not again by 15:30 of t), +1 if "
    "day t-1 was a near miss (7-10% below) and day t has not triggered by 15:30",
)(_ps45_aged(kind="pair"))
_ps45(
    "__1530_exp_all_ctrl",
    "Control for __1530_exp: -1 for every name whose day t-1 low was 7% or more below the close "
    "of t-2 and has not triggered by 15:30 of t (the same falls, no threshold split)",
)(_ps45_aged(kind="all"))
_ps45(
    "__1530_exp_rd13",
    "__1530_exp with the day t-1 depth cut to (-13%, -10%]: just past the threshold",
)(_ps45_aged(deep=-0.13))
_ps45(
    "__1530_exp_x30",
    "__1530_exp without falls deeper than 30% (they rebound)",
)(_ps45_aged(deep=-0.30))
_ps45(
    "__1530_exp_any",
    "__1530_exp counting names that triggered again on day t by 15:30 too (still restricted on "
    "t+1)",
)(_ps45_aged(retrig=True))
_ps45(
    "__1530_exp_a12",
    "After expiry held over the first two unrestricted days: -1 on names triggered on day t-1 "
    "or t-2 and not again since (longer-hold variant; the age profile has -27 / -6 bp at ages "
    "1 / 2 against near misses)",
)(_ps45_aged(ages=(1, 2)))
_ps45(
    "__1530_exp_a13",
    "After expiry held over the first three unrestricted days (ages 1-3)",
)(_ps45_aged(ages=(1, 2, 3)))
_ps45(
    "__1530_ts",
    "Short the triggered names from the trigger (day t by 15:30, the restricted day ahead) "
    "through the first unrestricted day (age 1, not triggered again)",
)(_ps45_aged(ages=(0, 1)))
_ps45("__1530_exp_top", "__1530_exp, events in the more liquid half only")(_ps45_aged(half=1))
_ps45("__1530_exp_bot", "__1530_exp, events in the less liquid half only")(_ps45_aged(half=-1))
_ps45("__1530_exp_vol", "__1530_exp sized by volatility (scale='vol')", scale="vol")(_ps45_aged())
_ps45("__1530_exp_f1", "__1530_exp with a floor of 1 event name a session")(_ps45_aged(floor=1))
_ps45("__1530_exp_f5", "__1530_exp with a floor of 5 event names a session")(_ps45_aged(floor=5))


# ---- batch 3: is the step at -10% (the rule) or anywhere (depth)? A placebo band just short of
# the threshold at age 1; and the after-expiry names split by day t's move to 15:30 (the event
# study: -11 bp when back above the prior close by 15:30, -32 bp when still falling).


def _ps45_plac(p, c):
    """-1 on names whose day t-1 low was 8.5-10% below the close of t-2 (just short of the
    trigger) and that have not triggered by 15:30 of t; 0 for other names with both m."""
    m1, m0 = ps45_m(p, c, False), ps45_m(p, c, True)
    with np.errstate(invalid="ignore"):
        e = np.where((m1 > _PS45_TRIG) & (m1 <= -0.085) & (m0 > _PS45_TRIG), -1.0, 0.0)
    e = np.where(np.isfinite(m1) & np.isfinite(m0), e, np.nan).astype(np.float32)
    return _ps45_floor(c, e, 3)


def _ps45_exp_move(down: bool):
    def fn(p, c):
        e = ps45_expiry(p, c)
        r = c.r_1530
        with np.errstate(invalid="ignore"):
            keep = (r <= 0) if down else (r > 0)
        e = np.where(keep | ~np.isfinite(e), e, np.float32(0.0)).astype(np.float32)
        e = np.where(np.isfinite(r), e, np.float32(np.nan)).astype(np.float32)
        return _ps45_floor(c, e, 3)

    return fn


_ps45(
    "__1530_exp_plac",
    "Placebo for __1530_exp: -1 on names whose day t-1 low was 8.5-10% below the close of t-2 "
    "(just short of the Rule 201 trigger) and not triggered by 15:30 of t",
)(_ps45_plac)
_ps45(
    "__1530_exp_dn",
    "__1530_exp, only names at or below the close of t-1 at 15:30 of t (still falling)",
)(_ps45_exp_move(True))
_ps45(
    "__1530_exp_up",
    "__1530_exp, only names above the close of t-1 at 15:30 of t (rebounding)",
)(_ps45_exp_move(False))


# --------------------------------------------------------------------------- PS55
# PS55 ``rev_gate_illiq_shock``: reversal when the stock's own liquidity has just worsened
# (Nagel 2012; Avramov, Chordia & Goyal 2006; the spread estimator is Abdi & Ranaldo 2017).
# Report: docs/alpha_research/reports/px_short/PS55.md.
# - Abdi-Ranaldo term (log prices on the total-return scale): eta*(s) = (H*(s) + L*(s))/2,
#   q(s) = max(4 (logp(s) - eta*(s)) (logp(s) - eta*(s+1)), 0). With m(s) = ln(sqrt(high low)
#   / close) of day s (as traded, one session): logp(s) - eta*(s) = -m(s) and
#   logp(s) - eta*(s+1) = -r(s+1) - m(s+1). q(s) needs day s+1's bar, so it sits on row s+1
#   (known at the close of s+1). NaN where either bar is ``suspect`` or has a bad range.
# - Close panel (no ``1530``): d = t-1. S_5^2 = mean q over s = d-5 .. d-1 (rows t-5 .. t-1, at
#   least 4), S_63^2 = mean q over s = d-63 .. d-1 (rows t-63 .. t-1, at least 40).
# - ``__1530``: d = t. The newest term q(t-1) uses day t's 09:30-15:30 range and last trade
#   (snapshot ``high_1530``, ``low_1530``, ``last_1530``, ``logp_1530``), never the full-day
#   bar of t: logp(t-1) - eta*(t) = -(logp_1530(t) - logp(t-1)) - ln(sqrt(h l)_1530 / last).
#   S_5^2 = mean of q over rows t-4 .. t-1 and that term (at least 4 of 5); S_63 as on the close
#   panel (full terms only).
# - sh = ln(S_5/S_63) (ranked, so the ratio of the means stands in), av_5 = PS11's ``ps11_av5``
#   (5-day mean dollar volume over ADV, minus its cross-sectional median; at 15:30 today's
#   partial volume over the stock's usual 15:30 share). I = R(sh) + R(-av_5) in [-1, 1].
# - Z_k = PS14's ``ps14_zk`` (industry-relative, over sigma before the window, clipped +-6).
# - Main: -Z_3 (1 + I). Gate term alone: -Z_3 I (the thesis's test).


def _ps55(suffix: str, desc: str, horizon: str = "3-5d", **kw):
    return alpha(
        f"r2_ps55_rev_gate_illiq_shock{suffix}", FAMILY, "PS55", desc, horizon=horizon, **kw
    )


def ps55_mid(p, c: Ctx) -> np.ndarray:
    """m(s) = ln(sqrt(high low) / close) of the full day s on its own row (as traded); NaN on
    ``suspect`` bars and where low <= close <= high fails."""

    def f():
        h, lo, cl = p.high, p.low, p.close
        with np.errstate(invalid="ignore", divide="ignore"):
            m = np.float32(0.5) * (np.log(h / cl) + np.log(lo / cl))
            ok = np.isfinite(m) & (lo > 0) & (lo <= cl) & (cl <= h) & ~p.suspect
        return np.where(ok, m, np.float32(np.nan)).astype(np.float32)

    return c.get("r2ps55_mid", f)


def ps55_mid_now(p, c: Ctx) -> np.ndarray:
    """ln(sqrt(high low) / last) of day t over 09:30-15:30 (snapshot), on row t."""

    def f():
        h, lo, la = c.snap("high_1530"), c.snap("low_1530"), c.snap("last_1530")
        with np.errstate(invalid="ignore", divide="ignore"):
            m = np.float32(0.5) * (np.log(h / la) + np.log(lo / la))
            ok = np.isfinite(m) & (lo > 0) & (lo <= la) & (la <= h)
        return np.where(ok, m, np.float32(np.nan)).astype(np.float32)

    return c.get("r2ps55_mid0", f)


def ps55_q(p, c: Ctx, raw: bool = False) -> np.ndarray:
    """q(s) on row s+1 (known at the close of s+1). ``raw``: the product before the floor at
    0 (for the mean-then-floor estimator)."""

    def f():
        m = ps55_mid(p, c)
        r = np.where(p.suspect, np.float32(np.nan), c.lr)
        with np.errstate(invalid="ignore"):
            v = np.float32(4.0) * (-ops.delay(m, 1)) * (-r - m)
            return (v if raw else np.maximum(v, np.float32(0.0))).astype(np.float32)

    return c.get(f"r2ps55_q{'raw' if raw else ''}", f)


def ps55_q_now(p, c: Ctx, raw: bool = False) -> np.ndarray:
    """q(t-1) on row t, with day t read at 15:30 (no full-day field of t)."""

    def f():
        m1 = ops.delay(ps55_mid(p, c), 1)
        r0 = (c.logp_1530 - ops.delay(p.logp, 1)).astype(np.float32)
        r0 = np.where(np.abs(r0) < _LN5, r0, np.float32(np.nan))
        with np.errstate(invalid="ignore"):
            v = np.float32(4.0) * (-m1) * (-r0 - ps55_mid_now(p, c))
            return (v if raw else np.maximum(v, np.float32(0.0))).astype(np.float32)

    return c.get(f"r2ps55_q0{'raw' if raw else ''}", f)


def ps55_s5(p, c: Ctx, now: bool, raw: bool = False) -> np.ndarray:
    """S_5^2 on row t: the mean of the 5 newest q terms (at least 4 valid); ``raw`` floors
    the mean at 0 instead of each term."""

    def f():
        q = ps55_q(p, c, raw)
        if not now:
            v = ops.delay(ops.ts_mean(q, 5, 4), 1)
        else:
            fin = np.isfinite(q).astype(np.float32)
            s = ops.delay(ops.ts_sum(np.where(np.isfinite(q), q, np.float32(0)), 4, 1), 1)
            n = ops.delay(ops.ts_sum(fin, 4, 1), 1)
            q0 = ps55_q_now(p, c, raw)
            s = np.where(np.isfinite(s), s, 0) + np.where(np.isfinite(q0), q0, 0)
            n = np.where(np.isfinite(n), n, 0) + np.isfinite(q0)
            v = np.where(n >= 4, s / np.maximum(n, 1), np.nan)
        if raw:
            v = np.maximum(v, 0)
        return np.asarray(v, dtype=np.float32)

    return c.get(f"r2ps55_s5_{int(now)}{'raw' if raw else ''}", f)


def ps55_s63(p, c: Ctx, raw: bool = False) -> np.ndarray:
    """S_63^2 on row t: mean of q over rows t-63 .. t-1 (at least 40), both timings."""

    def f():
        v = ops.delay(ops.ts_mean(ps55_q(p, c, raw), 63, 40), 1)
        if raw:
            v = np.maximum(v, 0)
        return np.asarray(v, dtype=np.float32)

    return c.get(f"r2ps55_s63{'raw' if raw else ''}", f)


def ps55_sh(p, c: Ctx, now: bool, raw: bool = False) -> np.ndarray:
    """S_5^2 / S_63^2 (rank-equivalent to sh = ln(S_5/S_63)); NaN where S_63 is 0."""
    s63 = ps55_s63(p, c, raw)
    return _div(ps55_s5(p, c, now, raw), np.where(s63 > 0, s63, np.nan)).astype(np.float32)


def ps55_I(p, c: Ctx, kind: str = "both", now: bool = False) -> np.ndarray:
    """The gate in [-1, 1]: ``both`` R(sh) + R(-av_5) (catalogue), ``spread`` 2 R(sh),
    ``volume`` 2 R(-av_5), ``lvl`` R(S_63) + R(-av_5), ``lvlonly`` 2 R(S_63), ``ar2`` as
    ``both`` with the mean-then-floor spread estimator."""

    def f():
        mem = p.member
        if kind in ("both", "spread", "ar2"):
            rs = ops.cs_rank(ps55_sh(p, c, now, kind == "ar2"), mem)
        elif kind in ("lvl", "lvlonly"):
            rs = ops.cs_rank(ps55_s63(p, c), mem)
        if kind in ("spread", "lvlonly"):
            return 2 * rs
        rv = ops.cs_rank(-ps11_av5(p, c, now), mem)
        if kind == "volume":
            return 2 * rv
        return rs + rv

    return c.get(f"r2ps55_I_{kind}_{int(now)}", f)


def _ps55_score(
    k: int = 3, kind: str = "both", now: bool = False, form: str = "full", half: int = 0
):
    """``form`` "full": -Z_k (1 + I); "gate": -Z_k I. ``half`` 1 / -1: only the more / less
    liquid half (gated)."""

    def fn(p, c):
        z = ps14_zk(p, c, k, now)
        g = ps55_I(p, c, kind, now)
        s = -z * g if form == "gate" else -z * (1 + g)
        if half:
            s = ops.gate(s, (_half(p, c) >= 0) if half > 0 else (_half(p, c) < 0))
        return s.astype(np.float32)

    return fn


def _ps55_third(which: str, k: int = 3, kind: str = "both", now: bool = False):
    """-Z_k only in the top (``hi``) or bottom (``lo``) third of I (gated)."""

    def fn(p, c):
        u = ops.cs_rank(ps55_I(p, c, kind, now), p.member) + np.float32(0.5)
        with np.errstate(invalid="ignore"):
            m = u >= 2 / 3 if which == "hi" else u <= 1 / 3
        return ops.gate(-ps14_zk(p, c, k, now), m)

    return fn


# ---- batch 1: planned before any result (close panel, d = t-1)
_ps55(
    "",
    "Minus Z_3 to t-1 times (1 + I), I = R(ln S_5/S_63) + R(-av_5): the Abdi-Ranaldo spread "
    "and the 5-day volume against their norms (catalogue main)",
)(_ps55_score())
_ps55("__k1", "PS55 main with k = 1", horizon="1-2d")(_ps55_score(k=1))
_ps55("__k5", "PS55 main with k = 5")(_ps55_score(k=5))
_ps55("__gate", "The gate term alone: -Z_3 * I (the thesis's test)")(_ps55_score(form="gate"))
_ps55("__gate_k1", "The gate term alone with k = 1", horizon="1-2d")(_ps55_score(k=1, form="gate"))
_ps55("__gate_k5", "The gate term alone with k = 5")(_ps55_score(k=5, form="gate"))
_ps55("__spread", "-Z_3 (1 + 2 R(sh)): the spread part only")(_ps55_score(kind="spread"))
_ps55("__volume", "-Z_3 (1 + 2 R(-av_5)): the volume part only")(_ps55_score(kind="volume"))
_ps55("__gate_spread", "-Z_3 * 2 R(sh): the spread gate term alone")(
    _ps55_score(kind="spread", form="gate")
)
_ps55("__gate_volume", "-Z_3 * 2 R(-av_5): the volume gate term alone")(
    _ps55_score(kind="volume", form="gate")
)
_ps55("__lvl", "-Z_3 (1 + R(S_63) + R(-av_5)): the spread level in place of the shock")(
    _ps55_score(kind="lvl")
)
_ps55("__gate_lvl", "-Z_3 * 2 R(S_63): the spread-level gate term alone")(
    _ps55_score(kind="lvlonly", form="gate")
)

# ---- batch 1 (cont.): planned before any result. Where it pays (thirds of I, PS14 found a gate
# beats a tilt), the liquidity halves (the catalogue predicts the less liquid half), 15:30.
_ps55("__hi", "-Z_3 only in the top third of I (liquidity just worsened)", gated=True)(
    _ps55_third("hi")
)
_ps55("__lo", "-Z_3 only in the bottom third of I (liquidity just improved)", gated=True)(
    _ps55_third("lo")
)
_ps55("__top", "PS55 main within the more liquid half", gated=True)(_ps55_score(half=1))
_ps55("__bot", "PS55 main within the less liquid half", gated=True)(_ps55_score(half=-1))
_ps55("__gate_top", "The gate term alone within the more liquid half", gated=True)(
    _ps55_score(form="gate", half=1)
)
_ps55("__gate_bot", "The gate term alone within the less liquid half", gated=True)(
    _ps55_score(form="gate", half=-1)
)
_ps55(
    "__1530",
    "PS55 main on the 15:30 panel: Z_3 ends at 15:30 of t, the newest spread term q(t-1) uses "
    "day t's 09:30-15:30 range and last trade, av_5 today's partial volume",
)(_ps55_score(now=True))
_ps55("__1530_gate", "The gate term alone on the 15:30 panel")(_ps55_score(now=True, form="gate"))

# ---- batch 2: the gate term alone carries the thesis (-Z_3 I: 1.12 at h0, residual 1.20, P&L
# correlation with every reversal control within +-0.15; at 15:30 1.54). The spread shock
# correlates 0.20 with a choppy recent path (-autocovariance of x over the same days), so:
# the spread state before the move, the path alone, the spread net of the path, the
# mean-then-floor estimator; at 15:30, the parts, k, the halves, and which input makes the
# 15:30 gain (today's spread term or today's move). CLV controls (close location, PS2/PS33's
# old winner) for the P&L regressions.


def ps55_s5_lag(p, c: Ctx, lag: int = 3) -> np.ndarray:
    """S_5^2 (close panel) over the terms ``lag`` sessions older: s = d-5-lag .. d-1-lag (rows
    t-5-lag .. t-1-lag). lag 3 keeps every term off the days of Z_3 (d-2 .. d)."""
    return c.get(f"r2ps55_s5lag{lag}", lambda: ops.delay(ops.ts_mean(ps55_q(p, c), 5, 4), 1 + lag))


def ps55_ac(p, c: Ctx) -> np.ndarray:
    """Path chop (close panel): -sum_{j=0..3} x(d-j) x(d-j-1) / sigma(d)^2, the negative
    first-order autocovariance of x over the days of Z_5 (missing products count 0; NaN
    where x(d) is missing)."""

    def f():
        x1 = x_prev(p, c)
        s = np.zeros(x1.shape, dtype=np.float32)
        for j in range(4):
            v = ops.delay(x1, j) * ops.delay(x1, j + 1)
            s += np.where(np.isfinite(v), v, np.float32(0))
        s = np.where(np.isfinite(x1), -s, np.nan)
        return _div(s, sig(p, c) ** 2).astype(np.float32)

    return c.get("r2ps55_ac", f)


def ps55_gate2(p, c: Ctx, kind: str) -> np.ndarray:
    """Close-panel gates in [-1, 1] for batch 2: ``shlag`` 2 R(S_5 lagged 3 / S_63), ``ac``
    2 R(path chop), ``shperp`` 2 R(R(sh) net of R(path chop) and R(|Z_3|), cross-sectional
    OLS), ``ar2`` 2 R(sh) with the mean-then-floor estimator."""

    def f():
        mem = p.member
        if kind == "shlag":
            s63 = ps55_s63(p, c)
            v = _div(ps55_s5_lag(p, c), np.where(s63 > 0, s63, np.nan))
        elif kind == "ac":
            v = ps55_ac(p, c)
        elif kind == "shperp":
            rs = ops.cs_rank(ps55_sh(p, c, False), mem)
            ra = ops.cs_rank(ps55_ac(p, c), mem)
            rz = ops.cs_rank(np.abs(ps14_zk(p, c, 3, False)), mem)
            v = _ps31_perp(_ps31_perp(rs, ra), _ps31_perp(rz, ra))
        elif kind == "ar2":
            v = ps55_sh(p, c, False, raw=True)
        return 2 * ops.cs_rank(v, mem)

    return c.get(f"r2ps55_g2_{kind}", f)


def _ps55_gate2(kind: str, k: int = 3):
    def fn(p, c):
        return (-ps14_zk(p, c, k, False) * ps55_gate2(p, c, kind)).astype(np.float32)

    return fn


def _ps55_mix(k: int = 3, kind: str = "both", half: int = 0):
    """The gate term with Z_k ending at 15:30 and the close-panel gate I (bars to t-1 only)."""

    def fn(p, c):
        s = -ps14_zk(p, c, k, True) * ps55_I(p, c, kind, False)
        if half:
            s = ops.gate(s, (_half(p, c) >= 0) if half > 0 else (_half(p, c) < 0))
        return s.astype(np.float32)

    return fn


def ps55_clv(p, c: Ctx, now: bool) -> np.ndarray:
    """Close location (2 close - high - low)/(high - low): of day t-1 on row t (full bar), or
    of day t at 15:30 (last trade in the 09:30-15:30 range; ``now``). 0 where high = low."""

    def f():
        if now:
            h, lo, cl = c.snap("high_1530"), c.snap("low_1530"), c.snap("last_1530")
        else:
            h, lo, cl = p.high, p.low, p.close
        rng = h - lo
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(rng > 0, (2 * cl - h - lo) / rng, np.where(rng == 0, 0, np.nan))
        v = v.astype(np.float32)
        return v if now else ops.delay(np.where(p.suspect, np.float32(np.nan), v), 1)

    return c.get(f"r2ps55_clv{int(now)}", f)


_ps55("__gate_shlag", "-Z_3 * 2 R(S_5/S_63) with S_5 over terms 3 sessions older (off Z_3's days)")(
    _ps55_gate2("shlag")
)
_ps55("__gate_ac", "Path control: -Z_3 * 2 R(-autocovariance of x over the last 5 days)")(
    _ps55_gate2("ac")
)
_ps55("__gate_shperp", "-Z_3 * 2 R(R(sh) net of R(path chop) and R(|Z_3|))")(_ps55_gate2("shperp"))
_ps55("__gate_ar2", "-Z_3 * 2 R(sh), sh from the mean-then-floor Abdi-Ranaldo estimator")(
    _ps55_gate2("ar2")
)


@_ps55("__clv_ctrl", "Control: minus the 5-day mean close location in the day's range, to t-1")
def _ps55_clv_ctrl(p, c):
    return -ops.ts_mean(ps55_clv(p, c, False), 5, 4)


@_ps55(
    "__1530_clv_ctrl",
    "Control: minus today's close location at 15:30 (last trade in the 09:30-15:30 range)",
    horizon="1-2d",
)
def _ps55_clv_ctrl0(p, c):
    return -ps55_clv(p, c, True)


_ps55("__1530_gate_spread", "The spread gate term alone at 15:30: -Z_3 * 2 R(sh)")(
    _ps55_score(kind="spread", now=True, form="gate")
)
_ps55("__1530_gate_volume", "The volume gate term alone at 15:30: -Z_3 * 2 R(-av_5)")(
    _ps55_score(kind="volume", now=True, form="gate")
)
_ps55("__1530_gate_k1", "The gate term alone at 15:30 with k = 1", horizon="1-2d")(
    _ps55_score(k=1, now=True, form="gate")
)
_ps55("__1530_gate_k5", "The gate term alone at 15:30 with k = 5")(
    _ps55_score(k=5, now=True, form="gate")
)
_ps55("__1530_gate_top", "__1530_gate within the more liquid half", gated=True)(
    _ps55_score(now=True, form="gate", half=1)
)
_ps55("__1530_gate_bot", "__1530_gate within the less liquid half", gated=True)(
    _ps55_score(now=True, form="gate", half=-1)
)
_ps55(
    "__1530_gate_iprev",
    "Z_3 ending at 15:30 times the close-panel gate I (bars to t-1 only): which input carries "
    "the 15:30 gain",
)(_ps55_mix())
_ps55("__1530_hi", "-Z_3 at 15:30 only in the top third of I at 15:30", gated=True)(
    _ps55_third("hi", now=True)
)

# ---- batch 3: at 15:30 the gate built on bars to t-1 (``__1530_gate_iprev``: 2.26 at h0, IC t
# 9.5) beats the gate that adds today's partial terms (``__1530_gate`` 1.54): the liquidity
# state of the last five full days, applied to a move that includes today. Its plateau (k,
# the parts, the spread window), the halves, the "where" form, the catalogue's (1 + I) form,
# and the ungated -Z_3 at 15:30 as the control.


def ps55_sn(p, c: Ctx, n: int) -> np.ndarray:
    """S_n^2 / S_63^2 on the close panel: the mean of the n newest q terms (rows t-n .. t-1,
    at least n-1 valid) over the 63-term mean."""

    def f():
        s63 = ps55_s63(p, c)
        sn = ops.delay(ops.ts_mean(ps55_q(p, c), n, n - 1), 1)
        return _div(sn, np.where(s63 > 0, s63, np.nan)).astype(np.float32)

    return c.get(f"r2ps55_sn{n}", f)


def _ps55_iprev_n(n: int, k: int = 3):
    """The 15:30 gate term with the close-panel I whose spread part uses n terms."""

    def fn(p, c):
        mem = p.member
        g = ops.cs_rank(ps55_sn(p, c, n), mem) + ops.cs_rank(-ps11_av5(p, c, False), mem)
        return (-ps14_zk(p, c, k, True) * g).astype(np.float32)

    return fn


def _ps55_mix_full(k: int = 3, kind: str = "both", third: str = ""):
    """15:30 Z_k with the close-panel I: the catalogue's -Z_k (1 + I), or (``third`` hi / lo)
    -Z_k only in that third of I (gated)."""

    def fn(p, c):
        g = ps55_I(p, c, kind, False)
        z = ps14_zk(p, c, k, True)
        if third:
            u = ops.cs_rank(g, p.member) + np.float32(0.5)
            with np.errstate(invalid="ignore"):
                return ops.gate(-z, u >= 2 / 3 if third == "hi" else u <= 1 / 3)
        return (-z * (1 + g)).astype(np.float32)

    return fn


_ps55("__1530_z3_ctrl", "Control: -Z_3 ending at 15:30 of t for every name (ungated)")(
    _ps14_fixed(3, now=True)
)
_ps55("__1530_iprev_k1", "__1530_gate_iprev with k = 1 (day t to 15:30 alone)", horizon="1-2d")(
    _ps55_mix(k=1)
)
_ps55("__1530_iprev_k2", "__1530_gate_iprev with k = 2", horizon="1-2d")(_ps55_mix(k=2))
_ps55("__1530_iprev_k5", "__1530_gate_iprev with k = 5")(_ps55_mix(k=5))
_ps55("__1530_iprev_spread", "15:30 Z_3 times the close-panel spread part 2 R(sh) alone")(
    _ps55_mix(kind="spread")
)
_ps55("__1530_iprev_volume", "15:30 Z_3 times the close-panel volume part 2 R(-av_5) alone")(
    _ps55_mix(kind="volume")
)
_ps55("__1530_iprev_s3", "__1530_gate_iprev with the spread over the 3 newest terms")(
    _ps55_iprev_n(3)
)
_ps55("__1530_iprev_s10", "__1530_gate_iprev with the spread over the 10 newest terms")(
    _ps55_iprev_n(10)
)
_ps55("__1530_iprev_top", "__1530_gate_iprev within the more liquid half", gated=True)(
    _ps55_mix(half=1)
)
_ps55("__1530_iprev_bot", "__1530_gate_iprev within the less liquid half", gated=True)(
    _ps55_mix(half=-1)
)
_ps55("__1530_iprev_full", "15:30 Z_3 times (1 + I), I on bars to t-1 (catalogue form)")(
    _ps55_mix_full()
)
_ps55("__1530_iprev_hi", "-Z_3 at 15:30 only in the top third of the close-panel I", gated=True)(
    _ps55_mix_full(third="hi")
)


# --------------------------------------------------------------------------- PS56
# PS56 ``rev_gate_ac_lag``: the one-day reversal gated on the stock's own autocorrelation at the
# lag we actually trade, both signs (adapted from the old K19 ``dx_ac_gated_rev``, which faded
# names with a negative lag-1 autocorrelation). Report:
# docs/alpha_research/reports/px_short/PS56.md.
# - rho_h on row t = corr(x(s), x(s+h)) over the pairs with s+h in t-w .. t-1 (at least 70% of w
#   valid): full bars only, every pair complete at the close of t-1, so the same rho serves both
#   timings. Row t of ts_corr(delay(x_prev, h), x_prev) is exactly that.
# - Close panel (no ``1530``): signal z(d), d = t-1 (PS3's ``__cc1`` is -z(d)). The first return
#   earned (close t -> close t+1) is x(d+2): lag 2; the next day held earns lag 3. So
#   rho = mean(rho_2, rho_3).
# - ``__1530``: signal z of close(t-1) -> 15:30(t) (PS14's Z_1 at 15:30); the return earned is
#   x(t+1), about lag 1 of that bar. rho = rho_1 on full bars to t-1.
# - Score = z * clip(rho, -0.3, 0.3) / 0.3: follow when rho > 0, fade when rho < 0.


def _ps56(suffix: str, desc: str, horizon: str = "1-2d", **kw):
    return alpha(f"r2_ps56_rev_gate_ac_lag{suffix}", FAMILY, "PS56", desc, horizon=horizon, **kw)


def ps56_xs(p, c: Ctx, kind: str = "x") -> np.ndarray:
    """The series the autocorrelation is measured on, row t holding day t-1: x (``x``), or
    clip(x/sigma, +-3) (``z3``: robust to jumps; sigma of each day before that day)."""
    if kind == "x":
        return x_prev(p, c)
    return c.get(
        "r2ps56_z3s", lambda: np.clip(_div(x_prev(p, c), sig(p, c)), -3, 3).astype(np.float32)
    )


def ps56_rho(p, c: Ctx, h: int, w: int = 126, kind: str = "x") -> np.ndarray:
    """rho_h on row t: pairs (x(s), x(s+h)) with s+h in t-w .. t-1, at least 70% of w valid."""

    def f():
        v = ps56_xs(p, c, kind)
        return ops.ts_corr(ops.delay(v, h), v, w, int(np.ceil(0.7 * w)))

    return c.get(f"r2ps56_rho{h}_{w}_{kind}", f)


def _ps56_indmed(p, c: Ctx, v: np.ndarray) -> np.ndarray:
    """Median of v over members with the same 2-digit SIC on row t (the all-member median where
    fewer than 5 valid members share it)."""
    out = np.full(v.shape, np.nan, dtype=np.float32)
    sic, mem = c.sic, p.member
    for t in range(v.shape[0]):
        ok = mem[t] & np.isfinite(v[t]) & (sic[t] >= 0)
        if ok.sum() < 5:
            continue
        g, vv = sic[t, ok].astype(np.int64), v[t, ok]
        allm = np.median(vv)
        o = np.lexsort((vv, g))
        vs = vv[o]
        n = np.bincount(g, minlength=100)
        start = np.concatenate([[0], np.cumsum(n)[:-1]])
        lo = np.clip(start + (n - 1) // 2, 0, len(vs) - 1)
        hi = np.clip(start + n // 2, 0, len(vs) - 1)
        med = np.where(n >= 5, 0.5 * (vs[lo] + vs[hi]), allm)
        gi = np.clip(sic[t].astype(np.int64), 0, 99)
        out[t] = np.where(sic[t] >= 0, med[gi], allm)
    return out


def ps56_rhom(
    p, c: Ctx, lags=(2, 3), w: int = 126, kind: str = "x", shrink: bool = False
) -> np.ndarray:
    """The mean of rho_h over ``lags``; ``shrink``: halfway to its industry median that day."""

    def f():
        r = ps56_rho(p, c, lags[0], w, kind).astype(np.float32)
        for h in lags[1:]:
            r = r + ps56_rho(p, c, h, w, kind)
        r = r / np.float32(len(lags))
        if shrink:
            r = np.float32(0.5) * r + np.float32(0.5) * _ps56_indmed(p, c, r)
        return r.astype(np.float32)

    lg = "".join(str(h) for h in lags)
    return c.get(f"r2ps56_rhom{lg}_{w}_{kind}_{int(shrink)}", f)


def ps56_rho1_now(p, c: Ctx, w: int = 126) -> np.ndarray:
    """rho_1 read at 15:30 of t: the w-1 newest full pairs (x(s), x(s+1)), s+1 in t-w+1 .. t-1,
    plus the partial pair (x(t-1), x(close t-1 -> 15:30 t)); at least 70% of w valid."""

    def f():
        b = x_prev(p, c)
        a = ops.delay(b, 1)
        a0, b0 = b, ps11_x0(p, c)
        mp = int(np.ceil(0.7 * w))
        T, N = b.shape
        out = np.full((T, N), np.nan, dtype=np.float32)
        for j in range(0, N, 512):
            sl = slice(j, j + 512)
            A, B = a[:, sl].astype(np.float64), b[:, sl].astype(np.float64)
            ok = np.isfinite(A) & np.isfinite(B)
            A, B = np.where(ok, A, 0.0), np.where(ok, B, 0.0)
            A0, B0 = a0[:, sl].astype(np.float64), b0[:, sl].astype(np.float64)
            k0 = np.isfinite(A0) & np.isfinite(B0)
            A0, B0 = np.where(k0, A0, 0.0), np.where(k0, B0, 0.0)
            rs = ops._rolling_sum
            n = rs(ok.astype(np.float64), w - 1) + k0
            sa, sb = rs(A, w - 1) + A0, rs(B, w - 1) + B0
            saa, sbb = rs(A * A, w - 1) + A0 * A0, rs(B * B, w - 1) + B0 * B0
            sab = rs(A * B, w - 1) + A0 * B0
            with np.errstate(invalid="ignore", divide="ignore"):
                cov = sab - sa * sb / n
                r = cov / np.sqrt((saa - sa * sa / n) * (sbb - sb * sb / n))
            r[(n < mp) | ~np.isfinite(r)] = np.nan
            out[:, sl] = np.clip(r, -1, 1)
        return out

    return c.get(f"r2ps56_rho1now_{w}", f)


def _ps56_g(r: np.ndarray, side: str = "both") -> np.ndarray:
    """clip(rho, +-0.3)/0.3 in [-1, 1]; ``neg`` keeps only the fade side (rho < 0, the old
    form), ``pos`` only the follow side."""
    g = np.clip(r, -0.3, 0.3) / np.float32(0.3)
    if side == "neg":
        g = np.minimum(g, 0)
    elif side == "pos":
        g = np.maximum(g, 0)
    return g.astype(np.float32)


def _ps56_score(
    lags=(2, 3),
    w: int = 126,
    now: bool = False,
    k: int = 1,
    side: str = "both",
    kind: str = "x",
    shrink: bool = False,
    half: int = 0,
    rnow: bool = False,
):
    """Z_k(d) * clip(rho, +-0.3)/0.3 (``now``: d = t at 15:30, else t-1). ``rnow``: rho_1 with
    the partial pair of t. ``half`` 1 / -1: the more / less liquid half only (gated)."""

    def fn(p, c):
        r = ps56_rho1_now(p, c, w) if rnow else ps56_rhom(p, c, lags, w, kind, shrink)
        s = ps14_zk(p, c, k, now) * _ps56_g(r, side)
        if half:
            s = ops.gate(s, (_half(p, c) >= 0) if half > 0 else (_half(p, c) < 0))
        return s.astype(np.float32)

    return fn


def _ps56_third(which: str, lags=(2, 3), w: int = 126, now: bool = False, k: int = 1):
    """A gate, not a tilt: -Z_k only in the bottom third of rho (``lo``, fade), or +Z_k only in
    the top third (``hi``, follow); neutral elsewhere."""

    def fn(p, c):
        u = ops.cs_rank(ps56_rhom(p, c, lags, w), p.member) + np.float32(0.5)
        z = ps14_zk(p, c, k, now)
        with np.errstate(invalid="ignore"):
            if which == "lo":
                return ops.gate(-z, u <= 1 / 3)
            return ops.gate(z, u >= 2 / 3)

    return fn


# ---- batch 1: planned before any result (close panel, d = t-1, w = 126 unless named)
_ps56(
    "",
    "z(t-1) times clip(mean(rho_2, rho_3), +-0.3)/0.3: follow or fade yesterday's residual move "
    "by the stock's own 126-session autocorrelation at the lags the trade earns (catalogue main)",
)(_ps56_score())
_ps56("__w63", "PS56 main with a 63-session window for rho")(_ps56_score(w=63))
_ps56("__w252", "PS56 main with a 252-session window for rho")(_ps56_score(w=252))
_ps56("__neg", "PS56 main, the fade side only (rho < 0; zero elsewhere)")(_ps56_score(side="neg"))
_ps56("__pos", "PS56 main, the follow side only (rho > 0; zero elsewhere)")(_ps56_score(side="pos"))
_ps56("__rho2", "PS56 main with rho_2 alone (the lag the unsmoothed book earns)")(
    _ps56_score(lags=(2,))
)
_ps56("__lag1", "Doubt test: the lag-1 gate on the close panel, z(t-1) * clip(rho_1)/0.3")(
    _ps56_score(lags=(1,))
)
_ps56(
    "__lag1_neg",
    "Doubt test, the old K19 form: z(t-1) * min(clip(rho_1)/0.3, 0) (fade only), 126 sessions",
)(_ps56_score(lags=(1,), side="neg"))
_ps56("__lag1_neg_w63", "The old K19 form with its own 63-session window")(
    _ps56_score(lags=(1,), w=63, side="neg")
)
_ps56("__z3", "Z_3 to t-1 times clip(mean(rho_2, rho_3, rho_4))/0.3 (catalogue variant)")(
    _ps56_score(lags=(2, 3, 4), k=3)
)
_ps56("__shrink", "PS56 main with rho shrunk halfway to its industry median that day")(
    _ps56_score(shrink=True)
)
_ps56("__zr", "PS56 main with rho measured on clip(x/sigma, +-3): robust to single jumps")(
    _ps56_score(kind="z3")
)

# ---- batch 1 (cont.): planned before any result. A gate, not a tilt (PS14); the halves (the
# catalogue puts the follow side in the bottom half); the 15:30 panel, where the matched lag is 1.
_ps56("__fade_lo", "-z(t-1) only in the bottom third of mean(rho_2, rho_3)", gated=True)(
    _ps56_third("lo")
)
_ps56("__follow_hi", "+z(t-1) only in the top third of mean(rho_2, rho_3)", gated=True)(
    _ps56_third("hi")
)
_ps56("__top", "PS56 main within the more liquid half", gated=True)(_ps56_score(half=1))
_ps56("__bot", "PS56 main within the less liquid half", gated=True)(_ps56_score(half=-1))
_ps56("__pos_top", "The follow side (rho > 0) within the more liquid half", gated=True)(
    _ps56_score(side="pos", half=1)
)
_ps56("__pos_bot", "The follow side (rho > 0) within the less liquid half", gated=True)(
    _ps56_score(side="pos", half=-1)
)
_ps56(
    "__1530",
    "z of close(t-1) -> 15:30(t) times clip(rho_1)/0.3, rho_1 on full bars to t-1: the 15:30 "
    "form, where the return earned is one day after the signal bar",
)(_ps56_score(lags=(1,), now=True))
_ps56("__1530_neg", "__1530, the fade side only (rho_1 < 0)")(
    _ps56_score(lags=(1,), now=True, side="neg")
)
_ps56("__1530_pos", "__1530, the follow side only (rho_1 > 0)")(
    _ps56_score(lags=(1,), now=True, side="pos")
)
_ps56("__1530_rnow", "__1530 with rho_1 read at 15:30 (adds the partial pair of t)")(
    _ps56_score(lags=(1,), now=True, rnow=True)
)
_ps56("__1530_rho2", "Doubt test at 15:30: the mismatched lag, z at 15:30 times clip(rho_2)/0.3")(
    _ps56_score(lags=(2,), now=True)
)
_ps56("__1530_r12", "z at 15:30 times clip(mean(rho_1, rho_2))/0.3 (the lag earned and the next)")(
    _ps56_score(lags=(1, 2), now=True)
)
_ps56("__1530_z3", "Z_3 to 15:30 times clip(mean(rho_1, rho_2, rho_3))/0.3", horizon="3-5d")(
    _ps56_score(lags=(1, 2, 3), now=True, k=3)
)

# ---- batch 2: the close panel is weak (main 0.26 at h0; matched lag beats lag 1 only a little)
# but the 15:30 form works (``__1530`` 1.22, IC t 6.4; mean(rho_1, rho_2) 1.45). Adding the
# partial pair of t hurts (0.79). rho is barely a stock trait (rank correlation with the next
# 126 sessions' rho_1 0.03, rho_2 0.01), so: is the 15:30 gate the stock's trait or its recent
# path (skip 21 sessions; only the last 21), the window and lag plateau, robust and shrunk rho,
# the halves and the follow side by half, a gate instead of a tilt, the gate net of liquidity
# and volatility, and the ungated -z at 15:30 on the same names as the control.


def ps56_rho_perp(p, c: Ctx, w: int = 126) -> np.ndarray:
    """rho_1 net of R(liquidity) and R(sigma) (cross-sectional OLS each row, Frisch-Waugh),
    plus its cross-sectional mean: the same level and scale, without what those two explain."""

    def f():
        mem = p.member
        r = np.where(mem, ps56_rho(p, c, 1, w), np.nan).astype(np.float32)
        a = np.where(mem, _half(p, c), np.nan).astype(np.float32)
        b = ops.cs_rank(ps14_sig0(p, c), mem)
        res = _ps31_perp(_ps31_perp(r, a), _ps31_perp(b, a))
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            m = np.nanmean(np.where(np.isfinite(res), r, np.nan), axis=1)
        return (res + m[:, None]).astype(np.float32)

    return c.get(f"r2ps56_rhoperp_{w}", f)


def _ps56_1530(
    lags=(1,), w: int = 126, k: int = 1, skip: int = 0, kind: str = "x", shrink: bool = False
):
    """The 15:30 form with rho read ``skip`` sessions earlier (pairs ending at t-1-skip)."""

    def fn(p, c):
        r = ps56_rhom(p, c, lags, w, kind, shrink)
        if skip:
            r = ops.delay(r, skip)
        return (ps14_zk(p, c, k, True) * _ps56_g(r)).astype(np.float32)

    return fn


@_ps56("__1530_perp", "__1530 with rho_1 net of R(liquidity) and R(sigma) (OLS each day)")
def _ps56_1530_perp(p, c):
    return (ps14_zk(p, c, 1, True) * _ps56_g(ps56_rho_perp(p, c))).astype(np.float32)


@_ps56("__1530_z1_ctrl", "Control: -z of close(t-1) -> 15:30(t), ungated, on the names with rho_1")
def _ps56_1530_z1_ctrl(p, c):
    z = ps14_zk(p, c, 1, True)
    return np.where(np.isfinite(ps56_rho(p, c, 1)), -z, np.nan).astype(np.float32)


_ps56("__1530_skip21", "__1530 with rho_1 from pairs ending 21 sessions earlier (the trait)")(
    _ps56_1530(skip=21)
)
_ps56("__1530_w21", "__1530 with rho_1 over the last 21 sessions only (the recent path)")(
    _ps56_1530(w=21)
)
_ps56("__1530_w63", "__1530 with a 63-session window for rho_1")(_ps56_1530(w=63))
_ps56("__1530_w252", "__1530 with a 252-session window for rho_1")(_ps56_1530(w=252))
_ps56("__1530_r123", "z at 15:30 times clip(mean(rho_1, rho_2, rho_3))/0.3")(
    _ps56_1530(lags=(1, 2, 3))
)
_ps56("__1530_shrink", "__1530 with rho_1 shrunk halfway to its industry median")(
    _ps56_1530(shrink=True)
)
_ps56("__1530_zr", "__1530 with rho_1 on clip(x/sigma, +-3)")(_ps56_1530(kind="z3"))
_ps56("__1530_k2", "Z_2 to 15:30 times clip(mean(rho_1, rho_2))/0.3")(_ps56_1530(lags=(1, 2), k=2))
_ps56(
    "__1530_lo", "-z at 15:30 only in the bottom third of rho_1 (a gate, not a tilt)", gated=True
)(_ps56_third("lo", lags=(1,), now=True))
_ps56("__1530_top", "__1530 within the more liquid half", gated=True)(
    _ps56_score(lags=(1,), now=True, half=1)
)
_ps56("__1530_bot", "__1530 within the less liquid half", gated=True)(
    _ps56_score(lags=(1,), now=True, half=-1)
)
_ps56("__1530_pos_top", "__1530's follow side (rho_1 > 0) within the more liquid half", gated=True)(
    _ps56_score(lags=(1,), now=True, side="pos", half=1)
)
_ps56("__1530_pos_bot", "__1530's follow side (rho_1 > 0) within the less liquid half", gated=True)(
    _ps56_score(lags=(1,), now=True, side="pos", half=-1)
)

# ---- batch 3: at 15:30 the gate is the recent path, not a stock trait: rho_1 over the last 21
# sessions gives 2.16 at h0 (IC t 9.7) against 1.44 / 1.22 / 1.11 for 63 / 126 / 252, and rho_1
# from pairs ending 21 sessions back keeps only 0.86. Around w = 21: the plateau (5, 10, 42),
# robust rho, more lags, the sides and the halves; on the close panel the matched-lag gate and
# the lag-1 doubt test redone at w = 21.
_ps56("__1530_w5", "__1530 with rho_1 over the last 5 sessions (5 pairs, at least 4)")(
    _ps56_1530(w=5)
)
_ps56("__1530_w10", "__1530 with rho_1 over the last 10 sessions")(_ps56_1530(w=10))
_ps56("__1530_w42", "__1530 with rho_1 over the last 42 sessions")(_ps56_1530(w=42))
_ps56("__1530_w21_zr", "__1530_w21 with rho_1 on clip(x/sigma, +-3)")(_ps56_1530(w=21, kind="z3"))
_ps56("__1530_w21_r12", "z at 15:30 times clip(mean(rho_1, rho_2))/0.3, 21 sessions")(
    _ps56_1530(lags=(1, 2), w=21)
)
_ps56("__1530_w21_neg", "__1530_w21, the fade side only (rho_1 < 0)")(
    _ps56_score(lags=(1,), w=21, now=True, side="neg")
)
_ps56("__1530_w21_pos", "__1530_w21, the follow side only (rho_1 > 0)")(
    _ps56_score(lags=(1,), w=21, now=True, side="pos")
)
_ps56("__1530_w21_top", "__1530_w21 within the more liquid half", gated=True)(
    _ps56_score(lags=(1,), w=21, now=True, half=1)
)
_ps56("__1530_w21_bot", "__1530_w21 within the less liquid half", gated=True)(
    _ps56_score(lags=(1,), w=21, now=True, half=-1)
)
_ps56("__w21", "PS56 main (close panel, mean(rho_2, rho_3)) over the last 21 sessions")(
    _ps56_score(w=21)
)
_ps56("__lag1_w21", "Doubt test at w = 21: the close-panel lag-1 gate, z(t-1) * clip(rho_1)/0.3")(
    _ps56_score(lags=(1,), w=21)
)

# ---- batch 4: around w = 21 the window is a hump (5 / 10 / 21 / 42 / 63: 1.03 / 1.68 / 2.16 /
# 1.59 / 1.44), rho on clipped z beats rho on x (2.34 against 2.16), and the less liquid half
# carries the edge (2.45 against 0.72). The two levers together, and whether the newest pairs
# carry it (the 21-session rho read 5 sessions back).
_ps56("__1530_w21_zr_top", "__1530_w21_zr within the more liquid half", gated=True)(
    _ps56_score(lags=(1,), w=21, now=True, kind="z3", half=1)
)
_ps56("__1530_w21_zr_bot", "__1530_w21_zr within the less liquid half", gated=True)(
    _ps56_score(lags=(1,), w=21, now=True, kind="z3", half=-1)
)
_ps56("__1530_w21_skip5", "__1530_w21 with rho_1 from pairs ending 5 sessions earlier")(
    _ps56_1530(w=21, skip=5)
)


# --------------------------------------------------------------------------- PS62
# PS62 ``weekly_lag_cont``: the same weekday in the last few weeks. Institutions that trade
# on a weekly schedule repeat on the same weekday, so x at lags 5, 10, 15, ... before the
# return earned should continue while the neighbouring lags revert (Bogousslavsky 2016).
# Report: docs/alpha_research/reports/px_short/PS62.md.
#
# Timing. The score of row t is traded at the close of t and earns close t -> close t+1. The
# term at lag L is the full bar t+1-L, so lag 5 is bar t-4. ``ps62_z`` holds
# z(t-1) = clip(x(t-1)/sigma(t-1), +-6) on row t (PS3's ``__cc1`` without the minus), and
# bar t+1-L is ``ps62_z`` delayed L-2 rows. Every bar used is a full bar at least 4 sessions
# old, so the score is the same on the close and the 15:30 panels.
#
# By calendar: the M newest full bars (t-1 or older) whose weekday is that of session t+1
# (the next session's date comes from the exchange calendar, known in advance).


def _ps62(suffix: str, desc: str, horizon: str = "1-2d", **kw):
    return alpha(f"r2_ps62_weekly_lag_cont{suffix}", FAMILY, "PS62", desc, horizon=horizon, **kw)


def ps62_z(p, c: Ctx) -> np.ndarray:
    """z of bar t-1 on row t: clip(x(t-1)/sigma(t-1), +-6), sigma over t-64 .. t-2."""
    return c.get("r2ps62_z1", lambda: _cl(_div(x_prev(p, c), sig(p, c))))


def ps62_lag(p, c: Ctx, lag: int) -> np.ndarray:
    """z of bar t+1-lag on row t (lag >= 2: full bars only)."""
    return ops.delay(ps62_z(p, c), lag - 2)


def _ps62_mean(terms, min_n: int) -> np.ndarray:
    """Mean of the valid terms, NaN where fewer than ``min_n`` are valid. ``terms`` yields
    arrays one at a time (low memory)."""
    s = n = None
    for v in terms:
        ok = np.isfinite(v)
        if s is None:
            s = np.zeros(v.shape, dtype=np.float32)
            n = np.zeros(v.shape, dtype=np.int16)
        s += np.where(ok, v, np.float32(0))
        n += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        out = s / np.maximum(n, 1)
    return np.where(n >= min_n, out, np.float32(np.nan))


def _ps62_need(m: int) -> int:
    return (m + 1) // 2


def ps62_count(p, c: Ctx, m: int, lag0: int = 5) -> np.ndarray:
    """Mean of z at lags lag0, 2*lag0, ..., m*lag0 (at least half of them valid)."""
    return _ps62_mean((ps62_lag(p, c, lag0 * j) for j in range(1, m + 1)), _ps62_need(m))


def ps62_nbr(p, c: Ctx, lag: int) -> np.ndarray:
    """Mean of z at lags lag-2, lag-1, lag+1, lag+2 (at least 2 valid)."""
    return _ps62_mean((ps62_lag(p, c, lag + d) for d in (-2, -1, 1, 2)), 2)


def ps62_net(p, c: Ctx, m: int) -> np.ndarray:
    """Mean over j = 1..m of z(lag 5j) minus the mean of its four neighbours."""
    terms = (ps62_lag(p, c, 5 * j) - ps62_nbr(p, c, 5 * j) for j in range(1, m + 1))
    return _ps62_mean(terms, _ps62_need(m))


def ps62_cal_rows(p, k: int) -> np.ndarray:
    """For each row t, the row of ``ps62_z`` that holds the k-th newest full bar (t-1 or
    older) on the weekday of session t+1; -1 where there is none."""
    d = p.dates.astype("datetime64[D]")
    wd = ((d.astype(np.int64) + 3) % 7).astype(np.int8)  # Monday = 0
    nxt = np.empty_like(d)
    nxt[:-1] = d[1:]
    last = d[-1] + np.timedelta64(1, "D")
    while (last.astype(np.int64) + 3) % 7 > 4:
        last = last + np.timedelta64(1, "D")
    nxt[-1] = last
    wd_next = ((nxt.astype(np.int64) + 3) % 7).astype(np.int8)
    rows = np.full(d.shape[0], -1, dtype=np.int64)
    t_idx = np.arange(d.shape[0])
    for w in range(7):
        bars = np.flatnonzero(wd == w)
        sel = t_idx[wd_next == w]
        if not len(sel):
            continue
        pos = np.searchsorted(bars, sel - 1, side="right") - k  # bars <= t-1
        ok = pos >= 0
        rows[sel[ok]] = bars[pos[ok]] + 1  # bar s sits on row s+1 of ps62_z
    return rows


def ps62_cal_term(p, c: Ctx, k: int) -> np.ndarray:
    z = ps62_z(p, c)
    rows = ps62_cal_rows(p, k)
    out = z[np.clip(rows, 0, None)]
    out[rows < 0] = np.nan
    return out


def ps62_cal(p, c: Ctx, m: int) -> np.ndarray:
    """Mean of z over the m newest full bars on the weekday of t+1 (at least half valid)."""
    return _ps62_mean((ps62_cal_term(p, c, k) for k in range(1, m + 1)), _ps62_need(m))


def _ps62_half(score_fn, top: bool):
    def fn(p, c):
        h = _half(p, c)
        return ops.gate(score_fn(p, c), (h >= 0) if top else (h < 0))

    return fn


# ---- batch 1: planned before any result
_ps62(
    "",
    "Mean of z = x/sigma at lags 5, 10, 15, 20 before the return earned (bars t-4, t-9, "
    "t-14, t-19): the same weekday over the last four weeks, by count (catalogue, M = 4)",
)(lambda p, c: ps62_count(p, c, 4))
_ps62("__m1", "z at lag 5 alone (bar t-4)")(lambda p, c: ps62_count(p, c, 1))
_ps62("__m2", "Mean of z at lags 5 and 10")(lambda p, c: ps62_count(p, c, 2))
_ps62("__m8", "Mean of z at lags 5, 10, ..., 40 (eight weekly lags)")(
    lambda p, c: ps62_count(p, c, 8)
)
_ps62(
    "__cal4",
    "Mean of z over the four newest full bars on the weekday of session t+1 (by calendar; "
    "differs from the main in holiday weeks)",
)(lambda p, c: ps62_cal(p, c, 4))
_ps62("__cal8", "By calendar, the eight newest full bars on the weekday of session t+1")(
    lambda p, c: ps62_cal(p, c, 8)
)
_ps62(
    "__net1",
    "Doubt test: z at lag 5 minus the mean of z at lags 3, 4, 6, 7 (strips plain reversal)",
)(lambda p, c: ps62_net(p, c, 1))
_ps62(
    "__net4",
    "Net of neighbours, M = 4: mean over the weekly lags 5m of z(5m) minus the mean of "
    "z(5m-2), z(5m-1), z(5m+1), z(5m+2)",
)(lambda p, c: ps62_net(p, c, 4))
_ps62(
    "__nbr4_ctrl",
    "Control: mean over m = 1..4 of the neighbours' mean z (lags 5m-2, 5m-1, 5m+1, 5m+2), "
    "the reversal part the net variant strips",
)(lambda p, c: _ps62_mean((ps62_nbr(p, c, 5 * j) for j in range(1, 5)), 2))
_ps62("__top", "Main within the more liquid half", gated=True)(
    _ps62_half(lambda p, c: ps62_count(p, c, 4), top=True)
)
_ps62("__bot", "Main within the less liquid half", gated=True)(
    _ps62_half(lambda p, c: ps62_count(p, c, 4), top=False)
)

# ---- batch 2: the planned set is flat (main -0.11 at h0, IC t 1.4) and the neighbours carry a
# reversal (__nbr4_ctrl -0.87); net of neighbours is the best planned form (0.38-0.40). The lag
# profile (report, section 3) has weak positive ICs at 5-6, 10-11, 15-16 and negative ones at
# 4 and 13-14. The net form's M grid and halves; the 1-month reversal taken out globally; and
# one form built on the profile (lags 5m and 5m+1: chosen after seeing it).
_ps62("__net2", "Net of neighbours, M = 2 (weekly lags 5 and 10)")(lambda p, c: ps62_net(p, c, 2))
_ps62("__net8", "Net of neighbours, M = 8 (weekly lags 5 .. 40)")(lambda p, c: ps62_net(p, c, 8))
_ps62("__net4_top", "__net4 within the more liquid half", gated=True)(
    _ps62_half(lambda p, c: ps62_net(p, c, 4), top=True)
)
_ps62("__net4_bot", "__net4 within the less liquid half", gated=True)(
    _ps62_half(lambda p, c: ps62_net(p, c, 4), top=False)
)


def ps62_rev20(p, c: Ctx) -> np.ndarray:
    """Mean z over lags 2 .. 21 (bars t-1 .. t-20; at least 15 valid)."""
    return _ps62_mean((ps62_lag(p, c, k) for k in range(2, 22)), 15)


_ps62(
    "__perp",
    "Main net of the 1-month move: residual of a cross-sectional OLS of the M = 4 weekly mean "
    "on the mean z over lags 2 .. 21",
)(lambda p, c: _ps31_perp(ps62_count(p, c, 4), ps62_rev20(p, c)))
_ps62(
    "__pair4",
    "Post-hoc (from the lag profile): mean z at lags 5m and 5m+1, m = 1..4 (bars t-4, t-5, "
    "t-9, t-10, ...)",
)(lambda p, c: _ps62_mean((ps62_lag(p, c, 5 * j + d) for j in range(1, 5) for d in (0, 1)), 4))

# ---- batch 3: stripping the 1-month reversal is what works (__perp 0.55 at h0, __net4 0.40,
# __net4_top 0.57 against __net4_bot 0.17; the post-hoc __pair4 -0.17). The global form's halves
# (the catalogue expects the top half) and M = 2 (the net form's best M).


def ps62_perp(p, c: Ctx, m: int = 4) -> np.ndarray:
    """The weekly mean of z (M = m) net of the mean z over lags 2 .. 21 (cross-sectional OLS)."""
    return _ps31_perp(ps62_count(p, c, m), ps62_rev20(p, c))


_ps62("__perp_top", "__perp within the more liquid half", gated=True)(
    _ps62_half(lambda p, c: ps62_perp(p, c), top=True)
)
_ps62("__perp_bot", "__perp within the less liquid half", gated=True)(
    _ps62_half(lambda p, c: ps62_perp(p, c), top=False)
)
_ps62("__perp_m2", "__perp with M = 2 (weekly lags 5 and 10)")(lambda p, c: ps62_perp(p, c, 2))


# --------------------------------------------------------------------------- PS2
# PS2 ``rev_three_leg``: the three legs of a day mix news and pressure differently. Overnight
# (a) is mostly news, open -> VWAP (b) is untested, VWAP -> close (c) is end-of-day pressure.
# Report: docs/alpha_research/reports/px_short/PS2.md.
# - Legs of day s (industry-relative, PS3's ``_ind_rel``): a = x_on/sigma_on, b = ovx/sigma_id,
#   c = cvx/sigma_id, each clipped at +-6; ov = ln(vwap/open), cv = ln(close/vwap), so
#   ov + cv = r_id. sigma_leg(s) = std of the leg's x over s-63 .. s-1 (at least 40).
# - Score = sum_{j<k} 2^(-j/2) [lambda a - b - 2c](d-j); lambda = +0.5, k = 3 (catalogue main).
#   The newest day is required; an older missing day counts 0, at least k-1 days valid.
# - Close panel (no ``1530``): d = t-1, every leg a full bar delayed one row (PS3's ``_clean``).
# - ``__1530``: d = t. Day t is cut at 15:30: a(t) = x_on(t) (the open of t), b(t) =
#   ln(vwap_1530/open), c(t) = ln(last_1530/vwap_1530) (minute-bar snapshot, 09:30-15:30),
#   over sigma(t) from full bars t-63 .. t-1; days t-1, t-2, ... are full bars. No close,
#   full-day VWAP or ``suspect`` flag of t is read (gaps/legs beyond the PS3 bounds are NaN).
# - Single legs (``__leg_*``) are scored as reversals (-leg), so a negative Sharpe for ``a``
#   means the overnight leg continues.


def _ps2(suffix: str, desc: str, horizon: str = "1-2d", **kw):
    return alpha(f"r2_ps2_rev_three_leg{suffix}", FAMILY, "PS2", desc, horizon=horizon, **kw)


def _ps2_log(num: np.ndarray, den: np.ndarray, bound: float) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        v = np.log(num.astype(np.float64) / den.astype(np.float64))
    return np.where(np.isfinite(v) & (np.abs(v) < bound), v, np.nan)


def ps2_ovx_prev(p, c: Ctx) -> np.ndarray:
    """ovx(t-1): industry-relative ln(vwap/open) of the full day t-1, on row t."""
    return c.get("r2ps2_ovx1", lambda: _ind_rel(p, c, _clean(p, _ps2_log(p.vwap, p.open, _LN5))))


def ps2_ovx_now(p, c: Ctx) -> np.ndarray:
    """Industry-relative ln(vwap_1530/open) of t: open -> VWAP over 09:30-15:30, on row t."""
    return c.get(
        "r2ps2_ovx0",
        lambda: _ind_rel(p, c, _ps2_log(c.snap("vwap_1530"), p.open, _LN5)),
    )


def ps2_cvx_now(p, c: Ctx) -> np.ndarray:
    """Industry-relative ln(last_1530/vwap_1530) of t: the 15:30 price against the 09:30-15:30
    VWAP, on row t (same 0.5 bound as ``cvx_prev``)."""
    return c.get(
        "r2ps2_cvx0",
        lambda: _ind_rel(p, c, _ps2_log(c.snap("last_1530"), c.snap("vwap_1530"), 0.5)),
    )


def ps2_sig0(p, c: Ctx, leg: str) -> np.ndarray:
    """sigma_leg(t) on row t: std of the leg's x over t-63 .. t-1 (full bars, at least 40)."""
    src = {"on": xon_prev, "id": xid_prev}[leg]
    return c.get(f"r2ps2_sig0_{leg}", lambda: ops.ts_std(src(p, c), 63, 40))


def ps2_leg(p, c: Ctx, leg: str, now: bool) -> np.ndarray:
    """clip(leg / sigma, +-6) of day d on row t (d = t to 15:30 if ``now``, else t-1)."""

    def f():
        if leg == "a":
            num = xon_now(p, c) if now else xon_prev(p, c)
            den = ps2_sig0(p, c, "on") if now else sig(p, c, "on")
        else:
            if leg == "b":
                num = ps2_ovx_now(p, c) if now else ps2_ovx_prev(p, c)
            else:
                num = ps2_cvx_now(p, c) if now else cvx_prev(p, c)
            den = ps2_sig0(p, c, "id") if now else sig(p, c, "id")
        return _cl(_div(num, den)).astype(np.float32)

    return c.get(f"r2ps2_L{leg}{int(now)}", f)


def ps2_kern(p, c: Ctx, leg: str, k: int, now: bool) -> np.ndarray:
    """sum_{j<k} 2^(-j/2) leg(d-j) on row t; newest day required, older missing days count
    0, at least max(k-1, 1) days valid."""
    new = ps2_leg(p, c, leg, now)
    old = ps2_leg(p, c, leg, False)  # day t-1 on row t
    ok = np.isfinite(new)
    s = np.where(ok, new, np.float32(0.0)).astype(np.float32)
    n = ok.astype(np.int16)
    for j in range(1, k):
        v = ops.delay(old, j - 1 if now else j)
        f = np.isfinite(v)
        s += np.where(f, v, np.float32(0.0)) * np.float32(2.0 ** (-j / 2))
        n += f
    return np.where(ok & (n >= max(k - 1, 1)), s, np.float32(np.nan))


def _ps2_score(k: int = 3, lam: float = 0.5, now: bool = False):
    def fn(p, c):
        a = ps2_kern(p, c, "a", k, now)
        b = ps2_kern(p, c, "b", k, now)
        cc = ps2_kern(p, c, "c", k, now)
        return np.float32(lam) * a - b - np.float32(2.0) * cc

    return fn


def _ps2_leg(leg: str, k: int = 3, now: bool = False):
    def fn(p, c):
        return -ps2_kern(p, c, leg, k, now)

    return fn


def _ps2_half(score_fn, top: bool):
    def fn(p, c):
        h = _half(p, c)
        return ops.gate(score_fn(p, c), (h >= 0) if top else (h < 0))

    return fn


# ---- batch 1: planned before any result. The catalogue's grid (k in {1, 3, 5}, lambda in
# {-0.5, 0, +0.5}, one at a time around the main) and the three single legs, on both panels;
# the b leg by size half (the catalogue expects it stronger in the bottom half).
_PS2_PANELS = (
    (False, "", "__", "close panel, d = t-1"),
    (True, "__1530", "__1530_", "d = t to 15:30"),
)
for _now, _main, _pre, _pan in _PS2_PANELS:
    _ps2(
        _main,
        f"Sum over the 3 newest days ({_pan}) of 2^(-j/2) (0.5 a - b - 2c): a = overnight, "
        "b = open -> VWAP, c = VWAP -> close legs in sigma units"
        + (" (catalogue main)" if not _now else ""),
    )(_ps2_score(3, 0.5, _now))
    _ps2(f"{_pre}k1", f"The three-leg score on the newest day only ({_pan})")(
        _ps2_score(1, 0.5, _now)
    )
    _ps2(f"{_pre}k5", f"The three-leg score over the 5 newest days ({_pan})", horizon="1-5d")(
        _ps2_score(5, 0.5, _now)
    )
    _ps2(f"{_pre}lneg", f"lambda = -0.5: the overnight leg reverted too ({_pan})")(
        _ps2_score(3, -0.5, _now)
    )
    _ps2(f"{_pre}l0", f"lambda = 0: the overnight leg left out ({_pan})")(_ps2_score(3, 0.0, _now))
    for _leg, _what in (("a", "overnight"), ("b", "open -> VWAP"), ("c", "VWAP -> close")):
        _ps2(
            f"{_pre}leg_{_leg}",
            f"Diagnostic: minus the {_what} leg alone, 2^(-j/2) over the 3 newest days ({_pan})",
        )(_ps2_leg(_leg, 3, _now))
    _ps2(
        f"{_pre}leg_b_top",
        f"Minus the open -> VWAP leg (3 days, {_pan}) within the more liquid half",
        gated=True,
    )(_ps2_half(_ps2_leg("b", 3, _now), top=True))
    _ps2(
        f"{_pre}leg_b_bot",
        f"Minus the open -> VWAP leg (3 days, {_pan}) within the less liquid half",
        gated=True,
    )(_ps2_half(_ps2_leg("b", 3, _now), top=False))

for _leg, _what in (("b", "open -> VWAP"), ("c", "VWAP -> 15:30")):
    _ps2(
        f"__1530_k1_leg_{_leg}",
        f"Diagnostic: minus today's {_what} leg alone, to 15:30 (the purest test of the leg)",
    )(_ps2_leg(_leg, 1, True))


# ---- controls: the old library's leg reversals, retimed to decision 1 (the originals read the
# close of t and were filled at that same close). Raw log returns, as the old code.


@_ps2(
    "__cv_d1_ctrl",
    "Control: the old rev_close_vwap traded one session later, -ln(close/vwap) of t-1",
)
def _ps2_cv_d1(p, c):
    return -_clean(p, _ps2_log(p.close, p.vwap, 0.5))


@_ps2(
    "__cv1530_ctrl",
    "Control: the old rev_close_vwap at 15:30, -ln(last_1530/vwap_1530) of t",
)
def _ps2_cv1530(p, c):
    return -_ps2_log(c.snap("last_1530"), c.snap("vwap_1530"), 0.5)


@_ps2(
    "__id5_1530_ctrl",
    "Control: the old rev_id_5d at 15:30, minus ln(last_1530/open) of t plus the open-to-close "
    "log returns of t-1 .. t-4",
    horizon="1w",
)
def _ps2_id5(p, c):
    now = _ps2_log(c.snap("last_1530"), p.open, _LN5)
    old = ops.ts_sum(_clean(p, c.lr_id), 4, 3)
    return -(now + old)


@_ps2(
    "__on5_ctrl",
    "Control: the old rev_on_5d as written, minus the overnight log returns of t .. t-4 (the "
    "gap of t is known at the open)",
    horizon="1w",
)
def _ps2_on5(p, c):
    lo = np.where(np.abs(c.lr_on) > _LN5, np.nan, c.lr_on)
    return -ops.ts_sum(lo, 5, 4)


# ---- batch 2 (added after seeing batch 1): on the close panel the c leg alone beats the
# catalogue's blend (1.17 against 0.97 at h0) and -b has no residual after the reversal
# factors (0.04); at 15:30 every reading is weaker than on the close panel, but the day-t b leg
# has the larger IC (t 3.0). So: the c leg's look-back plateau and halves (the halves also
# stand in for tick-VWAP and fallback-VWAP names), and the doubt test as a book: -b net of -c
# and the matching reversal, on each panel.


def _ps2_perp(y: np.ndarray, *xs: np.ndarray) -> np.ndarray:
    """Residual of a per-row cross-sectional OLS of y on xs and a constant (NaN where any is,
    rows with fewer than 30 valid names NaN)."""
    ok = np.isfinite(y)
    for x in xs:
        ok &= np.isfinite(x)
    out = np.full(y.shape, np.nan, dtype=np.float32)
    for t in np.flatnonzero(ok.sum(1) >= 30):
        o = ok[t]
        X = np.column_stack([np.ones(o.sum())] + [x[t, o].astype(np.float64) for x in xs])
        yy = y[t, o].astype(np.float64)
        b, *_ = np.linalg.lstsq(X, yy, rcond=None)
        out[t, o] = (yy - X @ b).astype(np.float32)
    return out


_ps2("__leg_c_k1", "Minus the VWAP -> close leg of t-1 alone (close panel), over sigma_id")(
    _ps2_leg("c", 1, False)
)
_ps2(
    "__leg_c_k5",
    "Minus the VWAP -> close leg, 2^(-j/2) over the 5 newest full days (close panel)",
    horizon="1-5d",
)(_ps2_leg("c", 5, False))
_ps2("__leg_c_top", "__leg_c within the more liquid half", gated=True)(
    _ps2_half(_ps2_leg("c", 3, False), top=True)
)
_ps2("__leg_c_bot", "__leg_c within the less liquid half", gated=True)(
    _ps2_half(_ps2_leg("c", 3, False), top=False)
)


@_ps2(
    "__leg_b_perp",
    "Doubt test (close panel): minus the open -> VWAP leg (3 days) net of minus the VWAP -> "
    "close leg (3 days) and -Z_3, by cross-sectional OLS",
)
def _ps2_b_perp(p, c):
    return _ps2_perp(
        -ps2_kern(p, c, "b", 3, False), -ps2_kern(p, c, "c", 3, False), -ps14_zk(p, c, 3, False)
    )


@_ps2(
    "__1530_k1_leg_b_perp",
    "Doubt test at 15:30: minus today's open -> VWAP leg net of minus today's VWAP -> 15:30 "
    "leg and -z of close t-1 -> 15:30, by cross-sectional OLS",
)
def _ps2_b_perp_now(p, c):
    return _ps2_perp(
        -ps2_kern(p, c, "b", 1, True), -ps2_kern(p, c, "c", 1, True), -ps14_zk(p, c, 1, True)
    )


# --------------------------------------------------------------------------- PS33
# PS33 ``clv_resid``: what in close location carries the signal. The old ``clv_5d`` (minus the
# 5-day mean CLV, traded on the close it read) was one of the best old signals, but CLV is
# correlated with the day's return and with close-vs-VWAP, both known to revert. Report:
# docs/alpha_research/reports/px_short/PS33.md.
# - CLV(s) = (2 close - high - low)/(high - low), 0 where high = low (PS55's ``ps55_clv``).
# - u(s) = CLV(s) net of z(s), cv(s)/sigma_id(s) and x_on(s)/sigma_on(s) (each clipped at +-6;
#   cv = ln(close/vwap), raw as the catalogue writes it), by a cross-sectional OLS with a
#   constant over the members of row t that have all four values (at least 30 names).
#   fit(s) = CLV(s) - u(s), the part the three controls explain.
# - Score = -sum_{j<k} 2^(-j/2) u(d-j), k = 3 for the catalogue main. The newest day is
#   required; an older missing day counts 0, at least max(k-1, 1) days valid (PS2's kernel).
# - Close panel (no ``1530``): d = t-1, every input a full bar delayed one row.
# - ``__1530``: d = t. Day t is cut at 15:30: CLV from last_1530 in the 09:30-15:30 range,
#   z = industry-relative close(t-1) -> 15:30(t) over sigma(t), cv = ln(last_1530/vwap_1530),
#   x_on(t) from the open of t; days t-1, t-2, ... are the close panel's full bars.


def _ps33(suffix: str, desc: str, horizon: str = "1-2d", **kw):
    return alpha(f"r2_ps33_clv_resid{suffix}", FAMILY, "PS33", desc, horizon=horizon, **kw)


def ps33_cvs(p, c: Ctx, now: bool) -> np.ndarray:
    """clip(cv / sigma_id, +-6) of day d on row t, cv = ln(close/vwap) (raw, not
    industry-relative), d = t to 15:30 (``now``: last_1530/vwap_1530) or t-1 (full bar)."""

    def f():
        if now:
            cv = _ps2_log(c.snap("last_1530"), c.snap("vwap_1530"), 0.5)
            den = ps2_sig0(p, c, "id")
        else:
            cv = _clean(p, _ps2_log(p.close, p.vwap, 0.5))
            den = sig(p, c, "id")
        return _cl(_div(cv, den)).astype(np.float32)

    return c.get(f"r2ps33_cvs{int(now)}", f)


def _ps33_perp(y: np.ndarray, xs: list, mask: np.ndarray) -> np.ndarray:
    """Residual of a per-row cross-sectional OLS of y on xs and a constant over ``mask`` names
    with every value finite (rows with fewer than 30 such names NaN)."""
    ok = mask & np.isfinite(y)
    for x in xs:
        ok &= np.isfinite(x)
    out = np.full(y.shape, np.nan, dtype=np.float32)
    for t in np.flatnonzero(ok.sum(1) >= 30):
        o = ok[t]
        X = np.column_stack([np.ones(o.sum())] + [x[t, o].astype(np.float64) for x in xs])
        yy = y[t, o].astype(np.float64)
        b, *_ = np.linalg.lstsq(X, yy, rcond=None)
        out[t, o] = (yy - X @ b).astype(np.float32)
    return out


def ps33_u(p, c: Ctx, now: bool, regs: str = "zco") -> np.ndarray:
    """u(d) on row t: CLV of day d net of the controls named in ``regs`` (z = z, c = cv/sigma_id,
    o = x_on/sigma_on), by cross-sectional OLS over the members of row t."""

    def f():
        src = {
            "z": lambda: ps14_zk(p, c, 1, now),
            "c": lambda: ps33_cvs(p, c, now),
            "o": lambda: ps2_leg(p, c, "a", now),
        }
        return _ps33_perp(ps55_clv(p, c, now), [src[r]() for r in regs], p.member)

    return c.get(f"r2ps33_u{int(now)}_{regs}", f)


def ps33_fit(p, c: Ctx, now: bool) -> np.ndarray:
    """fit(d) = CLV(d) - u(d): the part of close location the three controls explain."""
    return c.get(f"r2ps33_fit{int(now)}", lambda: ps55_clv(p, c, now) - ps33_u(p, c, now))


def ps33_wide(p, c: Ctx) -> np.ndarray:
    """0.5 + U(hl(d) / median hl over d-63 .. d-1) on row t (d = t-1, full bars, at least 40
    days in the median; hl = ln(high/low)). Ranked over the members of row t."""

    def f():
        hl = _ps2_log(p.high, p.low, _LN5)
        med = ops.delay(_ts_median(hl, 63, 40), 1)
        hr = _clean(p, _div(hl, np.where(med > 0, med, np.nan)))
        return (0.5 + (ops.cs_rank(hr, p.member) + 0.5)).astype(np.float32)

    return c.get("r2ps33_wide", f)


def ps33_kern(new: np.ndarray, old: np.ndarray, k: int, now: bool) -> np.ndarray:
    """sum_{j<k} 2^(-j/2) v(d-j) on row t: ``new`` holds day d on row t, ``old`` the close
    panel's day t-1 on row t. Newest day required, older missing days count 0, at least
    max(k-1, 1) days valid."""
    ok = np.isfinite(new)
    s = np.where(ok, new, np.float32(0.0)).astype(np.float32)
    n = ok.astype(np.int16)
    for j in range(1, k):
        v = ops.delay(old, j - 1 if now else j)
        f = np.isfinite(v)
        s += np.where(f, v, np.float32(0.0)) * np.float32(2.0 ** (-j / 2))
        n += f
    return np.where(ok & (n >= max(k - 1, 1)), s, np.float32(np.nan))


def _ps33_score(k: int = 3, now: bool = False, part: str = "u", wide: bool = False):
    """Minus the kernel of ``part``: ``u`` (the residual), ``clv`` (raw close location), or
    ``u_z`` / ``u_c`` (CLV net of z alone / of cv/sigma_id alone)."""

    def fn(p, c):
        def day(nw):
            if part == "clv":
                return ps55_clv(p, c, nw)
            return ps33_u(p, c, nw, {"u": "zco", "u_z": "z", "u_c": "c"}[part])

        old = day(False)
        if wide:
            old = old * ps33_wide(p, c)
        new = day(True) if now else old
        return -ps33_kern(new, old, k, now)

    return fn


# ---- batch 1: planned before any result. The catalogue's grid (k in {1, 3, 5}, the
# wide-range weight), the raw-CLV book with the same kernel (the doubt test's benchmark), CLV
# net of each control alone (which control absorbs CLV), the 15:30 readings, and the old
# clv_5d retimed, with its decomposition into the residual and the explained part.
_ps33(
    "",
    "Minus 2^(-j/2) over the 3 newest full days (close panel) of CLV net of z, cv/sigma_id "
    "and x_on/sigma_on (catalogue main)",
)(_ps33_score(3))
_ps33("__k1", "Minus the residual close location u of t-1 alone (close panel)")(_ps33_score(1))
_ps33("__k5", "Minus u, 2^(-j/2) over the 5 newest full days", horizon="1-5d")(_ps33_score(5))
_ps33("__wide", "Main with u weighted by 0.5 + U(range / its 63-day median): wide-range days more")(
    _ps33_score(3, wide=True)
)
_ps33("__raw", "Raw close location, minus 2^(-j/2) CLV over the 3 newest full days (benchmark)")(
    _ps33_score(3, part="clv")
)
_ps33("__perp_z", "Diagnostic: minus the kernel (k = 3) of CLV net of z alone")(
    _ps33_score(3, part="u_z")
)
_ps33("__perp_cv", "Diagnostic: minus the kernel (k = 3) of CLV net of cv/sigma_id alone")(
    _ps33_score(3, part="u_c")
)
_ps33("__1530", "Main on the 15:30 panel: u of t to 15:30, then full days t-1, t-2")(
    _ps33_score(3, now=True)
)
_ps33("__1530_k1", "Minus u of t to 15:30 alone (CLV of the 15:30 price in the 09:30-15:30 range)")(
    _ps33_score(1, now=True)
)
_ps33("__1530_raw", "Raw CLV kernel (k = 3) on the 15:30 panel")(
    _ps33_score(3, now=True, part="clv")
)


@_ps33(
    "__clv5_ctrl",
    "Control: the old clv_5d a session later, minus the 5-day mean close location of t-1 .. t-5",
    horizon="1-5d",
)
def _ps33_clv5(p, c):
    h, lo, cl = (getattr(p, k).astype(np.float64) for k in ("high", "low", "close"))
    rng = h - lo
    with np.errstate(divide="ignore", invalid="ignore"):
        v = np.where(rng > 0, ((cl - lo) - (h - cl)) / rng, np.nan)
    return -ops.delay(ops.ts_mean(v, 5, 4), 1).astype(np.float32)


@_ps33(
    "__dec_u",
    "Decomposition of the retimed clv_5d: minus the 5-day mean of u (the residual part)",
    horizon="1-5d",
)
def _ps33_dec_u(p, c):
    return -ops.ts_mean(ps33_u(p, c, False), 5, 4)


@_ps33(
    "__dec_fit",
    "Decomposition of the retimed clv_5d: minus the 5-day mean of CLV - u (the explained part)",
    horizon="1-5d",
)
def _ps33_dec_fit(p, c):
    return -ops.ts_mean(ps33_fit(p, c, False), 5, 4)


# ---- batch 2 (added after seeing batch 1): u earns 1.22 at h0 with a residual of 0.70 after
# raw CLV, PS2's c leg and the 1-day / 5-day reversal books, but its rank IC is negative
# (t -2.4); CLV net of z alone (``__perp_z``) is the top h0 (1.38). So: the main by liquidity
# half, the main sized by value (z transform; the rank IC and the P&L disagree), and the
# look-back plateau of ``__perp_z``.
_ps33("__top", "Main within the more liquid half", gated=True)(_ps2_half(_ps33_score(3), top=True))
_ps33("__bot", "Main within the less liquid half", gated=True)(_ps2_half(_ps33_score(3), top=False))
_ps33("__zt", "Main with the z transform (sized by the value of u, not its rank)", transform="z")(
    _ps33_score(3)
)
_ps33("__perp_z_k1", "CLV net of z alone, day t-1 only", horizon="1-2d")(_ps33_score(1, part="u_z"))
_ps33("__perp_z_k5", "CLV net of z alone, 2^(-j/2) over the 5 newest full days", horizon="1-5d")(
    _ps33_score(5, part="u_z")
)


# --------------------------------------------------------------------------- PS34
# PS34 ``cvwap_run``: closing pressure that builds over days. One day's close above VWAP
# reverts; several days in a row of closing above VWAP mean someone is buying into every close
# (benchmarked or index flow), and that pressure unwinds over days once the buyer is done, so a
# multi-day sum should survive the one-day wait better than the single day. Report:
# docs/alpha_research/reports/px_short/PS34.md.
# - c(s) = clip(cvx(s)/sigma_id(s), +-6): PS2's c leg (``ps2_leg(.., "c", ..)``); cvx is the
#   industry-relative ln(close/vwap), sigma_id(s) the std of x_id over s-63 .. s-1.
# - P = sum_{j<k} 2^(-j/h) c(d-j); score = -P; (k, h) = (5, 3) is the catalogue main. The newest
#   day is required; an older missing day counts 0, at least max(k-1, 1) days valid (PS2's
#   rule). The grid's (1, -) and (3, 2) are PS2's ``__leg_c_k1`` and ``__leg_c`` (identical
#   scores), so they are not registered again.
# - Close panel (no ``1530``): d = t-1, every input a full bar delayed one row. ``__1530``: c(t)
#   = industry-relative ln(last_1530/vwap_1530) over sigma_id(t) (PS2's 15:30 c leg), then the
#   full bars of t-1, t-2, ...
# - ``__dp``: c(s) clip(1 + av(s), 0, 3), av = ln(dv/ADV) minus its cross-sectional median, ADV
#   the median dv over s-63 .. s-1 (PS18's ``ps18_av1``). ``__rng``: c(s) replaced by the
#   industry-relative cv(s)/hl(s), hl = ln(high/low), clipped at +-1, 0 when high = low.


def _ps34(suffix: str, desc: str, horizon: str = "3-5d", **kw):
    return alpha(f"r2_ps34_cvwap_run{suffix}", FAMILY, "PS34", desc, horizon=horizon, **kw)


def ps34_rng(p, c: Ctx) -> np.ndarray:
    """Industry-relative cv/hl of the full day t-1 on row t (cv = ln(close/vwap), hl =
    ln(high/low); clipped at +-1, 0 when high = low)."""

    def f():
        cv = _ps2_log(p.close, p.vwap, 0.5)
        hl = _ps2_log(p.high, p.low, _LN5)
        r = np.where(hl > 0, _div(cv, np.where(hl > 0, hl, np.nan)), np.nan)
        r = np.where((hl == 0) & np.isfinite(cv), 0.0, r)
        return _ind_rel(p, c, _clean(p, np.clip(r, -1.0, 1.0)))

    return c.get("r2ps34_rng1", f)


def ps34_dp(p, c: Ctx) -> np.ndarray:
    """c(t-1) clip(1 + av(t-1), 0, 3) on row t: the c leg weighted by dollar pressure."""

    def f():
        w = np.clip(np.float32(1.0) + ps18_av1(p, c), 0.0, 3.0)
        return (ps2_leg(p, c, "c", False) * w).astype(np.float32)

    return c.get("r2ps34_dp1", f)


def ps34_day(p, c: Ctx, kind: str) -> np.ndarray:
    """Day t-1's value on row t: ``c`` (the c leg), ``dp`` (dollar-pressure weighted) or
    ``rng`` (range-normalised)."""
    if kind == "dp":
        return ps34_dp(p, c)
    if kind == "rng":
        return ps34_rng(p, c)
    return ps2_leg(p, c, "c", False)


def ps34_kern(
    new: np.ndarray, old: np.ndarray, k: int, h: float, now: bool, skip0: bool = False
) -> np.ndarray:
    """sum_{j<k} 2^(-j/h) v(d-j) on row t: ``new`` holds day d on row t, ``old`` the close
    panel's day t-1 on row t. Newest day required, older missing days count 0, at least
    max(k-1, 1) days valid. ``skip0`` leaves the newest day out of the sum (same names)."""
    ok = np.isfinite(new)
    if skip0:
        s = np.zeros(new.shape, dtype=np.float32)
    else:
        s = np.where(ok, new, np.float32(0.0)).astype(np.float32)
    n = ok.astype(np.int16)
    for j in range(1, k):
        v = ops.delay(old, j - 1 if now else j)
        f = np.isfinite(v)
        s += np.where(f, v, np.float32(0.0)) * np.float32(2.0 ** (-j / h))
        n += f
    return np.where(ok & (n >= max(k - 1, 1)), s, np.float32(np.nan))


def ps34_cons(new: np.ndarray, old: np.ndarray, k: int, now: bool) -> np.ndarray:
    """|sum of sign(v)| / number of valid days over the k newest days: 1 when every day closed
    on the same side of VWAP, 0 when the sides balance."""
    ok = np.isfinite(new)
    s = np.where(ok, np.sign(new), np.float32(0.0)).astype(np.float32)
    n = ok.astype(np.float32)
    for j in range(1, k):
        v = ops.delay(old, j - 1 if now else j)
        f = np.isfinite(v)
        s += np.where(f, np.sign(v), np.float32(0.0))
        n += f
    return np.abs(s) / np.maximum(n, np.float32(1.0))


def _ps34_score(
    k: int = 5,
    h: float = 3.0,
    now: bool = False,
    kind: str = "c",
    skip0: bool = False,
    cons: bool = False,
):
    def fn(p, c):
        old = ps34_day(p, c, kind)
        new = ps2_leg(p, c, "c", True) if now else old
        P = ps34_kern(new, old, k, h, now, skip0)
        if cons:
            P = P * ps34_cons(new, old, k, now)
        return -P

    return fn


# ---- batch 1: planned before any result. The catalogue's grid (k, h) = (5, 3) main and
# (10, 5) (its (1, -) and (3, 2) are PS2's ``__leg_c_k1`` / ``__leg_c``), the two weightings
# (dollar pressure, range), a run reading (same-side consistency), the doubt test as a book
# (the main without the newest day), the size halves (closing-auction flow is expected in the
# top half), the 15:30 panel, and the main sized by value (PS2's rank IC was near zero while
# its book earned).
_ps34(
    "",
    "Minus 2^(-j/3) over the 5 newest full days (close panel) of the industry-relative "
    "ln(close/VWAP) over sigma_id (catalogue main)",
)(_ps34_score(5, 3.0))
_ps34("__k10", "Minus 2^(-j/5) c over the 10 newest full days", horizon="5-10d")(
    _ps34_score(10, 5.0)
)
_ps34(
    "__old",
    "Doubt test: the main without the newest day (days t-2 .. t-5 only, the same names)",
)(_ps34_score(5, 3.0, skip0=True))
_ps34("__zt", "Main with the z transform (sized by the value of P, not its rank)", transform="z")(
    _ps34_score(5, 3.0)
)
_ps34(
    "__dp",
    "Main with each day's c weighted by dollar pressure, clip(1 + av, 0, 3)",
)(_ps34_score(5, 3.0, kind="dp"))
_ps34(
    "__rng",
    "Main with c replaced by the range-normalised ln(close/VWAP) / ln(high/low), industry-relative",
)(_ps34_score(5, 3.0, kind="rng"))
_ps34(
    "__cons",
    "Main times the same-side consistency of the 5 days (|sum of signs| / days): runs count "
    "fully, alternating days fade",
)(_ps34_score(5, 3.0, cons=True))
_ps34("__top", "Main within the more liquid half", gated=True)(
    _ps2_half(_ps34_score(5, 3.0), top=True)
)
_ps34("__bot", "Main within the less liquid half", gated=True)(
    _ps2_half(_ps34_score(5, 3.0), top=False)
)
_ps34(
    "__1530",
    "Main on the 15:30 panel: c of t to 15:30 (last_1530 / vwap_1530), then full days t-1 .. t-4",
)(_ps34_score(5, 3.0, now=True))


# ---- batch 2 (added after seeing batch 1): every weighting lands at 1.18-1.22 at h0 and the
# lag profile of single days (report, section 3) is flat over j = 0 .. 4 and noise beyond, so
# the decay weights may not matter: the flat 5-day sum checks the shape of the plateau.
_ps34("__flat", "Minus the plain sum of c over the 5 newest full days (no decay weights)")(
    _ps34_score(5, float("inf"))
)
