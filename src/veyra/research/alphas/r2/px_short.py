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
