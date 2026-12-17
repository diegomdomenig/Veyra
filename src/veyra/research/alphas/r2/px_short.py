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
