"""Round-2 alphas from the short_selling catalogue (docs/alpha_research/ideas/short_selling.md).

SH1 ``svr_level_structural``: shorting that stays heavy for months comes from patient,
informed sellers and prices adjust to it slowly. FINRA's daily off-exchange short ratio
(``SV / TV``) is mostly set by where and how a stock trades (venue mix, retail clientele,
price, liquidity, volatility), so the level is read only after removing those structural
controls ``K``: ``raw = -(Q_w ⟂ K)``, with ``Q_w`` the volume-weighted logit short ratio over
the last ``w`` sessions minus its cross-sectional median. Report:
docs/alpha_research/reports/short_selling/SH1.md.

Timing (decision 1, catalogue shared definitions): FINRA's file for trade date d is posted
by 18:00 ET and ``known`` the next session (checked on 2012-2021: always the next NYSE
session). Every quantity here is built on the trade-date ("as-of") row d from the FINRA file
of d and the full daily bar of d, then delayed one row, so the score of session t reads
FINRA files and bars through t-1 only and nothing of day t.

Look-back (decision 12): the longest window is 252 sessions (plus one row of delay).
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import alpha

FAMILY = "SH"

# keys of the as-of FINRA panels (trade-date row d; seeded by the leak checks)
K_SV, K_TV, K_SX = "r2sh_sv", "r2sh_tv", "r2sh_sx"


# --------------------------------------------------------------------------- shared inputs


def _any_finra_rows(p) -> bool:
    """Whether the FINRA file has any row for the panel's securities (False on a synthetic
    panel, whose ids match nothing: the arrays are then all NaN and nothing is cached)."""
    import polars as pl

    from veyra.research.alphas.dx import _fl_data as D

    last = p.dates[-1].astype("datetime64[D]").item()
    files = [f for f in sorted(D.FINRA_DIR.glob("*.parquet")) if int(f.stem) <= last.year]
    if not files:
        return False
    n = (
        pl.scan_parquet(files)
        .filter(pl.col("security_id").is_in(list(p.ids)) & (pl.col("date") <= last))
        .select(pl.len())
        .collect()
        .item()
    )
    return n > 0


def _finra(p, c, col: str, key: str) -> np.ndarray:
    """FINRA off-exchange ``col`` on the trade-date row (as-of; known one session later),
    from the dx FINRA cache (``_fl_data.finra``)."""
    from veyra.research.alphas.dx import _fl_data as D

    def f():
        if not D.memo(p, "r2sh_any_finra", lambda: _any_finra_rows(p)):
            return np.full((p.T, p.N), np.nan, dtype=np.float32)
        return D.finra(p, col)

    return c.get(key, f)


def _valid(p, c) -> np.ndarray:
    """Catalogue validity of trade date d (as-of row): a bar that is not ``ret_suspect``,
    ``TV >= 5,000`` shares and ``SV <= TV``."""

    def f():
        sv, tv = _finra(p, c, "short_volume", K_SV), _finra(p, c, "total_volume", K_TV)
        with np.errstate(invalid="ignore"):
            ok = np.isfinite(p.dv) & (p.dv > 0) & ~p.suspect
            ok &= np.isfinite(sv) & np.isfinite(tv) & (tv >= 5000) & (sv <= tv)
        return ok

    return c.get("r2sh_valid", f)


def _logit(x: np.ndarray) -> np.ndarray:
    x = np.clip(x, 0.02, 0.98)
    return np.log(x / (1 - x))


def _demedian(x: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """``x`` minus its cross-sectional median over ``mask`` names, row by row."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(np.where(mask, x, np.nan), axis=1, keepdims=True)
    return (x - med).astype(x.dtype, copy=False)


def _q_w(p, c, w: int, denom: str = "tv") -> np.ndarray:
    """``Q_w`` (as-of row d): logit of the volume-weighted short ratio over the w sessions
    ending at d (valid days only, at least 2w/3 of them), minus its median over members.
    ``denom="v"`` divides by consolidated volume (``SV / V``, variant c)."""

    def f():
        ok = _valid(p, c)
        sv = np.where(ok, _finra(p, c, "short_volume", K_SV), np.nan).astype(np.float32)
        if denom == "tv":
            dn = np.where(ok, _finra(p, c, "total_volume", K_TV), np.nan)
        else:
            dn = np.where(ok & (p.volume > 0), p.volume, np.nan)
        dn = dn.astype(np.float32)
        mp = max(1, (2 * w) // 3)
        num = ops.ts_sum(sv, w, mp)
        den = ops.ts_sum(dn, w, mp)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.where(den > 0, num / den, np.nan)
        return _demedian(_logit(r).astype(np.float32), p.member)

    return c.get(f"r2sh_q{w}_{denom}", f)


def _q_daily(p, c) -> np.ndarray:
    """``q*`` (as-of row d): the logit of the day's short ratio minus its median over members."""

    def f():
        ok = _valid(p, c)
        sv, tv = _finra(p, c, "short_volume", K_SV), _finra(p, c, "total_volume", K_TV)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.where(ok, sv / tv, np.nan)
        return _demedian(_logit(r).astype(np.float32), p.member)

    return c.get("r2sh_qstar", f)


def _offx(p, c) -> np.ndarray:
    """``offx = min(TV / V, 1)`` on valid days (as-of row)."""

    def f():
        ok = _valid(p, c)
        tv = _finra(p, c, "total_volume", K_TV)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(ok & (p.volume > 0), np.minimum(tv / p.volume, 1.0), np.nan)

    return c.get("r2sh_offx", f)


def _controls(p, c, which: str = "full") -> list[np.ndarray]:
    """Structural controls ``K`` on the as-of row d: ``M_21(offx)``, ``M_21(tsz)``, ``ln P``,
    ``ln M_63(dv)``, ``ln sigma_63`` (``which="full"``); without ``offx`` (``"nooffx"``,
    variant c); ``offx`` only (``"offx"``, variant d)."""

    def offx21():
        return ops.ts_mean(_offx(p, c), 21, 14)

    def tsz21():
        with np.errstate(invalid="ignore", divide="ignore"):
            tsz = np.where((p.dv > 0) & (p.trades > 0), np.log(p.dv / p.trades), np.nan)
        return ops.ts_mean(tsz.astype(np.float32), 21, 14)

    def lnp():
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(p.close > 0, np.log(p.close), np.nan)

    def lndv():
        m = ops.ts_mean(p.dv, 63, 42)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(m > 0, np.log(m), np.nan)

    def lnsig():
        lr = np.where(p.suspect, np.nan, c.lr)
        s = ops.ts_std(lr.astype(np.float32), 63, 40)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(s > 0, np.log(s), np.nan)

    parts = {
        "offx": lambda: c.get("r2sh_k_offx21", offx21),
        "tsz": lambda: c.get("r2sh_k_tsz21", tsz21),
        "lnp": lambda: c.get("r2sh_k_lnp", lnp),
        "lndv": lambda: c.get("r2sh_k_lndv", lndv),
        "lnsig": lambda: c.get("r2sh_k_lnsig", lnsig),
    }
    names = {
        "full": ("offx", "tsz", "lnp", "lndv", "lnsig"),
        "nooffx": ("tsz", "lnp", "lndv", "lnsig"),
        "offx": ("offx",),
        "none": (),
    }[which]
    return [parts[n]() for n in names]


def _resid(p, c, y: np.ndarray, xs: list[np.ndarray]) -> np.ndarray:
    """``y ⟂ xs`` among members (as-of rows), every input winsorised at the 1st/99th
    percentiles; rows before the evaluation needs them are skipped."""
    m = p.member
    yw = ops.cs_winsorize(y, 0.01, m)
    if not xs:
        return yw
    xw = [ops.cs_winsorize(x, 0.01, m) for x in xs]
    r0 = max(c.start_row - 400, 0)
    out = np.full(y.shape, np.nan, dtype=np.float32)
    out[r0:] = ops.cs_neutralize(yw[r0:], [x[r0:] for x in xw], m[r0:])
    return out


def level(p, c, w: int = 126, ctrl: str = "full", kind: str = "q") -> np.ndarray:
    """``Q_w ⟂ K`` on the as-of row d (higher = more persistent shorting than the stock's
    trading structure explains). ``kind``: ``"q"`` volume-weighted ``Q_w``; ``"mq"`` the mean
    of daily ``q*`` (variant b); ``"v"`` ``SV / V`` (variant c)."""

    def f():
        if kind == "q":
            y = _q_w(p, c, w)
        elif kind == "v":
            y = _q_w(p, c, w, "v")
        else:
            y = ops.ts_mean(_q_daily(p, c), w, max(1, (2 * w) // 3))
        return _resid(p, c, y, _controls(p, c, ctrl))

    return c.get(f"r2sh_lvl_{w}_{ctrl}_{kind}", f)


def _lagged(x: np.ndarray) -> np.ndarray:
    """As-of row d -> the row it is known on (d + 1 session)."""
    return ops.delay(x, 1)


# --------------------------------------------------------------------------- SH1

_N = "r2_sh1_svr_level_structural"
_DESC = (
    "SH1: minus the persistent off-exchange short ratio net of where the stock trades: "
    "-(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions "
    "minus its daily median, K = 21-session off-exchange share and log trade size, log "
    "price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars "
    "through t-1"
)


def _sh1(suffix: str, desc: str, horizon: str = "1-3m", **kw):
    return alpha(f"{_N}{suffix}", FAMILY, "SH1", f"{_DESC}; {desc}", horizon=horizon, **kw)


def _lvl_alpha(w: int = 126, ctrl: str = "full", kind: str = "q"):
    def fn(p, c):
        return _lagged(-level(p, c, w, ctrl, kind))

    return fn


_sh1("", "w = 126 sessions (the catalogue's expected best)")(_lvl_alpha(126))
_sh1("__w21", "w = 21 sessions (variant a)")(_lvl_alpha(21))
_sh1("__w63", "w = 63 sessions (variant a)")(_lvl_alpha(63))
_sh1("__w252", "w = 252 sessions (variant a)")(_lvl_alpha(252))
_sh1("__mq", "w = 126; mean of the daily logit ratios q* instead of the volume-weighted Q "
     "(variant b)")(_lvl_alpha(126, kind="mq"))  # fmt: skip
_sh1("__svv", "w = 126; short volume over consolidated volume (SV/V), K without the "
     "off-exchange share (variant c)")(_lvl_alpha(126, "nooffx", "v"))  # fmt: skip
_sh1("__offx", "w = 126; control for the off-exchange share only (variant d, the old "
     "construction)")(_lvl_alpha(126, "offx"))  # fmt: skip
_sh1("__nok", "w = 126; no structural controls (diagnostic: what K removes)")(
    _lvl_alpha(126, "none")
)
_sh1("__z", "w = 126; z transform (tails weigh more)", transform="z")(_lvl_alpha(126))
_sh1("__vol", "w = 126; sized by volatility", scale="vol")(_lvl_alpha(126))


def _half(p, c, small: bool) -> np.ndarray:
    """Smaller (or larger) half of members by 63-session dollar volume through t-1."""
    lr = ops.delay(c.liq_rank(63), 1)
    with np.errstate(invalid="ignore"):
        return (lr < 0) if small else (lr >= 0)


@_sh1("__small", "w = 126; traded in the less liquid half only (catalogue: stronger in half "
      "S)", gated=True)  # fmt: skip
def _sh1_small(p, c):
    return ops.gate(_lagged(-level(p, c, 126)), _half(p, c, True), hold=5)


@_sh1("__large", "w = 126; traded in the more liquid half only (mirror of __small)",
      gated=True)  # fmt: skip
def _sh1_large(p, c):
    return ops.gate(_lagged(-level(p, c, 126)), _half(p, c, False), hold=5)


@_sh1("__hivol", "w = 126; traded among names with above-median 63-session volatility "
      "(through t-1) only (catalogue: stronger among volatile names)", gated=True)  # fmt: skip
def _sh1_hivol(p, c):
    s = ops.delay(_controls(p, c, "full")[4], 1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(np.where(p.member, s, np.nan), axis=1, keepdims=True)
    with np.errstate(invalid="ignore"):
        mask = s >= med
    return ops.gate(_lagged(-level(p, c, 126)), mask, hold=5)


@_sh1("__xq21", "w = 126 residual also on Q_21: the slow part of shorting net of the last "
      "month's (Wang, Yan and Zheng: long-term flow is the informed part)")  # fmt: skip
def _sh1_xq21(p, c):
    def f():
        y = _q_w(p, c, 126)
        return _resid(p, c, y, _controls(p, c, "full") + [_q_w(p, c, 21)])

    return _lagged(-c.get("r2sh_lvl_126_x21", f))


# SH1, second batch (after the first ex results: w21 beat w126, the small half beat the large
# half, 2020-21 was the weak era)


def _extra(p, c, which: str) -> list[np.ndarray]:
    """Extra controls on the as-of row d: ``"dk"`` the retail-mix shift (21-session minus
    126-session mean of the off-exchange share and of log trade size); ``"rev"`` the 5- and
    21-session log returns; ``"q252"`` the stock's 252-session level ``Q_252``."""
    if which == "q252":
        return [_q_w(p, c, 252)]
    if which == "rev":

        def rets():
            lr = np.where(p.suspect, np.nan, c.lr).astype(np.float32)
            return ops.ts_sum(lr, 5, 4), ops.ts_sum(lr, 21, 14)

        r5, r21 = rets()
        return [r5, r21]

    def shift():
        offx = _offx(p, c)
        with np.errstate(invalid="ignore", divide="ignore"):
            tsz = np.where((p.dv > 0) & (p.trades > 0), np.log(p.dv / p.trades), np.nan)
        tsz = tsz.astype(np.float32)
        d1 = ops.ts_mean(offx, 21, 14) - ops.ts_mean(offx, 126, 84)
        d2 = ops.ts_mean(tsz, 21, 14) - ops.ts_mean(tsz, 126, 84)
        return d1, d2

    return list(shift())


def level_x(p, c, w: int, extra: str) -> np.ndarray:
    """``Q_w ⟂ (K + extra controls)`` on the as-of row d."""

    def f():
        return _resid(p, c, _q_w(p, c, w), _controls(p, c, "full") + _extra(p, c, extra))

    return c.get(f"r2sh_lvlx_{w}_{extra}", f)


_sh1("__w5", "w = 5 sessions (window curve)", horizon="1-4w")(_lvl_alpha(5))
_sh1("__w10", "w = 10 sessions (plateau around 21)", horizon="1-4w")(_lvl_alpha(10))
_sh1("__w42", "w = 42 sessions (plateau around 21)")(_lvl_alpha(42))


@_sh1("__w21_small", "w = 21; traded in the less liquid half only", gated=True)
def _sh1_w21_small(p, c):
    return ops.gate(_lagged(-level(p, c, 21)), _half(p, c, True), hold=5)


@_sh1("__w21_large", "w = 21; traded in the more liquid half only", gated=True)
def _sh1_w21_large(p, c):
    return ops.gate(_lagged(-level(p, c, 21)), _half(p, c, False), hold=5)


@_sh1("__w21_dk", "w = 21; K also holds the retail-mix shift (21- minus 126-session mean "
      "off-exchange share and log trade size): is the 2020-21 weakness a retail surge?")  # fmt: skip
def _sh1_w21_dk(p, c):
    return _lagged(-level_x(p, c, 21, "dk"))


@_sh1("__w21_xrev", "w = 21; also residual on the 5- and 21-session log returns (is it "
      "reversal?)")  # fmt: skip
def _sh1_w21_xrev(p, c):
    return _lagged(-level_x(p, c, 21, "rev"))


@_sh1("__w21_x252", "w = 21; also residual on the stock's 252-session level Q_252: the "
      "recent level against the long-run one")  # fmt: skip
def _sh1_w21_x252(p, c):
    return _lagged(-level_x(p, c, 21, "q252"))


@_sh1("__w21_hivol", "w = 21; traded among names with above-median 63-session volatility "
      "(through t-1) only", gated=True)  # fmt: skip
def _sh1_w21_hivol(p, c):
    s = ops.delay(_controls(p, c, "full")[4], 1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(np.where(p.member, s, np.nan), axis=1, keepdims=True)
    with np.errstate(invalid="ignore"):
        mask = s >= med
    return ops.gate(_lagged(-level(p, c, 21)), mask, hold=5)


@_sh1("__ew10", "exponentially weighted short and total volume (half-life 10 sessions, cut "
      "at 126 sessions) in place of the 21-session window: same centre, smoother edges")  # fmt: skip
def _sh1_ew10(p, c):
    def f():
        ok = _valid(p, c)
        sv = np.where(ok, _finra(p, c, "short_volume", K_SV), 0.0).astype(np.float32)
        tv = np.where(ok, _finra(p, c, "total_volume", K_TV), 0.0).astype(np.float32)
        lam = np.float32(0.5 ** (1 / 10))
        n = ops.ts_sum(ok.astype(np.float32), 21, 1)
        num = np.zeros_like(sv)
        den = np.zeros_like(tv)
        for k in range(126):  # truncated kernel: rows d-125 .. d
            wk = lam**k
            num[k:] += wk * sv[: sv.shape[0] - k]
            den[k:] += wk * tv[: tv.shape[0] - k]
        num[:125] = np.nan
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.where((den > 0) & (n >= 14), num / den, np.nan)
        y = _demedian(_logit(r).astype(np.float32), p.member)
        return _resid(p, c, y, _controls(p, c, "full"))

    return _lagged(-c.get("r2sh_lvl_ew10", f))


# --------------------------------------------------------------------------- SH3
#
# SH3 ``svr_band_decomposition``: which frequency of short flow carries the information.
# With ``E_h`` an exponentially weighted mean of the daily ``q*`` (the logit short ratio
# minus its daily median over members) on the as-of row d, over valid days only, the score
# is split into non-overlapping bands: ``fast = E_2 - E_10``, ``mid = E_10 - E_42``,
# ``slow = E_42 - E_168``, ``base = E_168 ⟂ K``; each band is its own score, ``raw = -band``.
# Report: docs/alpha_research/reports/short_selling/SH3.md.
#
# Kernels: weights 0.5^(k/h) on rows d-k, cut at L = min(6h, 1000) rows (decision 12: the
# score of t then reads rows t-1000 .. t-1 at most; 940 on dsv, whose own inputs read 64
# rows back); a mean needs at least h valid days in
# its window ("started after h valid values"). Same timing as SH1: built on the as-of row
# d, delayed one row.

_N3 = "r2_sh3_svr_band_decomposition"
_DESC3 = (
    "SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted "
    "mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = "
    "logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - "
    "E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; "
    "FINRA files and bars through t-1"
)


def _ew_trunc(x: np.ndarray, h: int, min_n: int | None = None, cap: int = 1000) -> np.ndarray:
    """Truncated exponentially weighted mean down each column over finite values: weights
    0.5^(k/h) on rows t-k, k < L = min(6h, cap); NaN with fewer than ``min_n`` (default h)
    finite values in the window. Exact truncation of the recursive sums (float64)."""
    L = min(6 * h, cap)
    min_n = h if min_n is None else min_n
    lam = 0.5 ** (1.0 / h)
    lamL = lam**L
    ok = np.isfinite(x)
    T, N = x.shape
    out = np.full((T, N), np.nan, dtype=np.float32)
    s = np.zeros(N)
    w = np.zeros(N)
    hs = np.zeros((L, N))  # ring buffers of the recursive sums, L rows back
    hw = np.zeros((L, N))
    cnt = ops.ts_sum(ok.astype(np.float32), L, 1)
    for t in range(T):
        o = ok[t]
        s = lam * s + np.where(o, x[t], 0.0)
        w = lam * w + o
        j = t % L
        if t >= L:
            num, den = s - lamL * hs[j], w - lamL * hw[j]
        else:
            num, den = s, w
        hs[j], hw[j] = s, w
        with np.errstate(invalid="ignore", divide="ignore"):
            out[t] = np.where((cnt[t] >= min_n) & (den > 1e-9), num / den, np.nan)
    return out


def _dsv(p, c) -> np.ndarray:
    """SH26's directional short ratio ``dsv`` (as-of row d): the residual of a daily
    cross-sectional regression among members of ``q*`` on the day's off-exchange share, log
    trade size, log price, |industry-relative return| / sigma, max(industry-relative return,
    0) / sigma and log volume against its 63-session log mean, plus 2-digit SIC dummies
    (absorbed by demeaning every input within SIC2 on the common sample). Inputs winsorised
    at the 1st / 99th percentiles."""

    def f():
        q = _q_daily(p, c)
        offx = _offx(p, c)
        with np.errstate(invalid="ignore", divide="ignore"):
            tsz = np.where((p.dv > 0) & (p.trades > 0), np.log(p.dv / p.trades), np.nan)
            lnp = np.where(p.close > 0, np.log(p.close), np.nan)
            lv = np.where(p.volume > 0, np.log(p.volume), np.nan).astype(np.float32)
        lv_dev = lv - ops.delay(ops.ts_mean(lv, 63, 42), 1)
        lr = np.where(p.suspect, np.nan, c.lr).astype(np.float32)
        rr = np.where(p.suspect, np.nan, c.rel_lr).astype(np.float32)
        sig = ops.ts_std(lr, 63, 40)
        with np.errstate(invalid="ignore", divide="ignore"):
            rs = np.where(sig > 0, rr / sig, np.nan)
        xs = [offx, tsz, lnp, np.abs(rs), np.maximum(rs, 0), lv_dev]
        xs = [np.asarray(x, dtype=np.float32) for x in xs]
        ok = p.member & np.isfinite(q) & (c.sic >= 0)
        for x in xs:
            ok &= np.isfinite(x)
        y = ops.cs_winsorize(q, 0.01, ok)
        xw = [ops.cs_winsorize(x, 0.01, ok) for x in xs]
        y = ops.cs_demean(y, ok, groups=c.sic)
        xw = [ops.cs_demean(x, ok, groups=c.sic) for x in xw]
        return ops.cs_neutralize(y, xw, ok)

    return c.get("r2sh3_dsv", f)


def _e3(p, c, h: int, src: str = "q") -> np.ndarray:
    """``E_h`` of ``q*`` (``src="q"``) or ``dsv`` (``"dsv"``) on the as-of row d."""
    x = (lambda: _q_daily(p, c)) if src == "q" else (lambda: _dsv(p, c))
    # dsv reads 64 sessions back itself (63-session sigma and volume mean, one row delayed)
    cap = 1000 if src == "q" else 940
    return c.get(f"r2sh3_e{h}_{src}", lambda: _ew_trunc(x(), h, cap=cap))


def band3(p, c, which: str, src: str = "q") -> np.ndarray:
    """One SH3 band on the as-of row d (higher = more shorting in that band)."""
    if which == "base":
        return c.get(f"r2sh3_base_{src}",
                     lambda: _resid(p, c, _e3(p, c, 168, src), _controls(p, c, "full")))  # fmt: skip
    lo, hi = {"fast": (2, 10), "mid": (10, 42), "slow": (42, 168)}[which]
    return c.get(f"r2sh3_{which}_{src}", lambda: _e3(p, c, lo, src) - _e3(p, c, hi, src))


def _sh3(suffix: str, desc: str, horizon: str = "1-3m", **kw):
    return alpha(f"{_N3}{suffix}", FAMILY, "SH3", f"{_DESC3}; {desc}", horizon=horizon, **kw)


def _band_alpha(which: str, src: str = "q"):
    def fn(p, c):
        return _lagged(-band3(p, c, which, src))

    return fn


_sh3("__fast", "the fast band -(E2 - E10)", horizon="1-4w")(_band_alpha("fast"))
_sh3("__mid", "the mid band -(E10 - E42)", horizon="1-4w")(_band_alpha("mid"))
_sh3("__slow", "the slow band -(E42 - E168)")(_band_alpha("slow"))
_sh3("__base", "the base band -(E168 ⟂ K)")(_band_alpha("base"))
_sh3("__dsv_fast", "fast band on SH26's directional ratio dsv in place of q*",
     horizon="1-4w")(_band_alpha("fast", "dsv"))  # fmt: skip
_sh3("__dsv_mid", "mid band on dsv", horizon="1-4w")(_band_alpha("mid", "dsv"))
_sh3("__dsv_slow", "slow band on dsv")(_band_alpha("slow", "dsv"))
_sh3("__dsv_base", "base band on dsv (E168 of dsv ⟂ K)")(_band_alpha("base", "dsv"))


def _csz(p, x: np.ndarray) -> np.ndarray:
    """``x`` in units of its cross-sectional standard deviation among members (after
    winsorising at the 1st / 99th percentiles)."""
    return ops.cs_zscore(ops.cs_winsorize(x, 0.01, p.member), p.member, clip=None)


@_sh3("__sum", "the sum of the mid, slow and base bands, each in units of its own "
      "cross-sectional standard deviation (the catalogue's fifth score)")  # fmt: skip
def _sh3_sum(p, c):
    def f():
        return sum(_csz(p, band3(p, c, b)) for b in ("mid", "slow", "base"))

    return _lagged(-c.get("r2sh3_sum_q", f))


def _qsd(p, c) -> np.ndarray:
    """Standard deviation of the stock's daily ``q*`` over 126 sessions (as-of row d, at
    least 84 valid days), floored at its 20th percentile among members that day."""

    def f():
        s = ops.ts_std(_q_daily(p, c), 126, 84)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            fl = np.nanquantile(np.where(p.member, s, np.nan), 0.2, axis=1, keepdims=True)
        return np.maximum(s, fl.astype(s.dtype))

    return c.get("r2sh3_qsd126", f)


def _band_own_alpha(which: str):
    def fn(p, c):
        return _lagged(-band3(p, c, which) / _qsd(p, c))

    return fn


_sh3("__fast_own", "fast band divided by the stock's own 126-session sd of daily q* (a "
     "surprise in the stock's own units, not dominated by noisy ratios)",
     horizon="1-4w")(_band_own_alpha("fast"))  # fmt: skip
_sh3("__mid_own", "mid band divided by the stock's own 126-session sd of daily q*",
     horizon="1-4w")(_band_own_alpha("mid"))  # fmt: skip
_sh3("__slow_own", "slow band divided by the stock's own 126-session sd of daily q*")(
    _band_own_alpha("slow")
)


def _lowpass(p, c, h: int) -> np.ndarray:
    """``E_h ⟂ K`` on the as-of row d: every band slower than h together."""
    return c.get(f"r2sh3_lp{h}",
                 lambda: _resid(p, c, _e3(p, c, h), _controls(p, c, "full")))  # fmt: skip


_sh3("__lp10", "cumulative low-pass -(E10 ⟂ K): mid + slow + base together (SH1's level on "
     "the same kernel)", horizon="1-4w")(lambda p, c: _lagged(-_lowpass(p, c, 10)))  # fmt: skip
_sh3("__lp42", "cumulative low-pass -(E42 ⟂ K): slow + base together")(
    lambda p, c: _lagged(-_lowpass(p, c, 42))
)
_sh3(
    "__dev",
    "mid + slow: -(E10 - E168), the recent level against the stock's own long-run level",
    horizon="1-4w",
)(  # fmt: skip
    lambda p, c: _lagged(-c.get("r2sh3_dev_q", lambda: _e3(p, c, 10) - _e3(p, c, 168)))
)


# SH3, second batch (after the first ex results: slow was the strongest band and held up in
# 2018 and 2020, base the weakest; every band lost money in the least liquid tercile; fast
# earned only on the next session, with the sign reversed from the second session on).


def _band_lh(p, c, lo: int, hi: int) -> np.ndarray:
    """``E_lo - E_hi`` of ``q*`` on the as-of row d."""
    return c.get(f"r2sh3_b{lo}_{hi}_q", lambda: _e3(p, c, lo) - _e3(p, c, hi))


def _lh_alpha(lo: int, hi: int):
    def fn(p, c):
        return _lagged(-_band_lh(p, c, lo, hi))

    return fn


_sh3("__slow_21_168", "slow band with a faster edge: -(E21 - E168)")(_lh_alpha(21, 168))
_sh3("__slow_84_168", "slow band with a slower edge: -(E84 - E168)")(_lh_alpha(84, 168))
_sh3("__slow_42_126", "slow band with a faster base: -(E42 - E126)")(_lh_alpha(42, 126))
_sh3("__slow_42_252", "slow band with a slower base: -(E42 - E252)")(_lh_alpha(42, 252))


@_sh3("__slow_large", "slow band, traded in the more liquid half only (63-session dollar "
      "volume through t-1; hold 5)", gated=True)  # fmt: skip
def _sh3_slow_large(p, c):
    return ops.gate(_lagged(-band3(p, c, "slow")), _half(p, c, False), hold=5)


@_sh3("__slow_small", "slow band, traded in the less liquid half only (mirror)", gated=True)
def _sh3_slow_small(p, c):
    return ops.gate(_lagged(-band3(p, c, "slow")), _half(p, c, True), hold=5)


@_sh3("__fast_large", "fast band, traded in the more liquid half only", gated=True,
      horizon="1-4w")  # fmt: skip
def _sh3_fast_large(p, c):
    return ops.gate(_lagged(-band3(p, c, "fast")), _half(p, c, False), hold=5)


@_sh3("__fast_rev", "the fast band flipped and skipped one session: +(E2 - E10) of the "
      "as-of row d-1 (the fast band's IC turns negative from the second session on)",
      horizon="1-4w")  # fmt: skip
def _sh3_fast_rev(p, c):
    return ops.delay(band3(p, c, "fast"), 2)


def _evw(p, c, h: int) -> np.ndarray:
    """Volume-weighted ``E_h``: logit of the ratio of the truncated exponentially weighted
    means of SV and TV over valid days, minus its median over members (as-of row d)."""

    def f():
        ok = _valid(p, c)
        sv = np.where(ok, _finra(p, c, "short_volume", K_SV), np.nan)
        tv = np.where(ok, _finra(p, c, "total_volume", K_TV), np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = _ew_trunc(sv, h) / _ew_trunc(tv, h)
        return _demedian(_logit(r).astype(np.float32), p.member)

    return c.get(f"r2sh3_evw{h}", f)


_sh3(
    "__slow_vw",
    "slow band on volume-weighted means: -(Evw42 - Evw168), Evw_h = logit of "
    "the exponentially weighted SV over the exponentially weighted TV",
)(  # fmt: skip
    lambda p, c: _lagged(-c.get("r2sh3_slowvw", lambda: _evw(p, c, 42) - _evw(p, c, 168)))
)
_sh3("__mid_vw", "mid band on volume-weighted means: -(Evw10 - Evw42)", horizon="1-4w")(
    lambda p, c: _lagged(-c.get("r2sh3_midvw", lambda: _evw(p, c, 10) - _evw(p, c, 42)))
)


@_sh3("__slow_lvl", "blend: the slow band plus the low-pass level E10 ⟂ K (SH1's level on "
      "this kernel), each in units of its cross-sectional standard deviation")  # fmt: skip
def _sh3_slow_lvl(p, c):
    def f():
        return _csz(p, band3(p, c, "slow")) + _csz(p, _lowpass(p, c, 10))

    return _lagged(-c.get("r2sh3_slow_lvl", f))


# SH3, third batch (after the second: every band earns more in the more liquid half; the
# volume-weighted mid band beat the plain one at h0; the fast band is a one-session signal
# that is strong in the more liquid half).


def _evw_band(p, c, lo: int, hi: int) -> np.ndarray:
    """``Evw_lo - Evw_hi`` on the as-of row d."""
    return c.get(f"r2sh3_vwb{lo}_{hi}", lambda: _evw(p, c, lo) - _evw(p, c, hi))


_sh3("__fast_vw", "fast band on volume-weighted means: -(Evw2 - Evw10)", horizon="1-4w")(
    lambda p, c: _lagged(-_evw_band(p, c, 2, 10))
)


def _gated3(band, mask_fn):
    def fn(p, c):
        return ops.gate(_lagged(-band(p, c)), mask_fn(p, c), hold=5)

    return fn


def _offx_half(p, c, high: bool) -> np.ndarray:
    """Above (or below) the median 21-session off-exchange share among members, through
    t-1."""
    s = ops.delay(_controls(p, c, "offx")[0], 1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(np.where(p.member, s, np.nan), axis=1, keepdims=True)
    with np.errstate(invalid="ignore"):
        return (s >= med) if high else (s < med)


_sh3(
    "__fast_small",
    "fast band, traded in the less liquid half only (catalogue: possibly negative in half S)",
    gated=True,
    horizon="1-4w",
)(  # fmt: skip
    _gated3(lambda p, c: band3(p, c, "fast"), lambda p, c: _half(p, c, True))
)
_sh3(
    "__fast_hioffx",
    "fast band, traded among names with an above-median 21-session "
    "off-exchange share only (catalogue: a jump there is wholesalers filling retail buys)",
    gated=True,
    horizon="1-4w",
)(  # fmt: skip
    _gated3(lambda p, c: band3(p, c, "fast"), lambda p, c: _offx_half(p, c, True))
)
_sh3(
    "__fast_looffx",
    "fast band, traded among names with a below-median off-exchange share only (mirror)",
    gated=True,
    horizon="1-4w",
)(  # fmt: skip
    _gated3(lambda p, c: band3(p, c, "fast"), lambda p, c: _offx_half(p, c, False))
)
_sh3(
    "__fast_vw_large",
    "volume-weighted fast band, more liquid half only",
    gated=True,
    horizon="1-4w",
)(  # fmt: skip
    _gated3(lambda p, c: _evw_band(p, c, 2, 10), lambda p, c: _half(p, c, False))
)
_sh3("__mid_large", "mid band, more liquid half only", gated=True, horizon="1-4w")(
    _gated3(lambda p, c: band3(p, c, "mid"), lambda p, c: _half(p, c, False))
)
_sh3(
    "__mid_vw_large", "volume-weighted mid band, more liquid half only", gated=True, horizon="1-4w"
)(  # fmt: skip
    _gated3(lambda p, c: _evw_band(p, c, 10, 42), lambda p, c: _half(p, c, False))
)
_sh3("__slow_vw_large", "volume-weighted slow band, more liquid half only", gated=True)(
    _gated3(lambda p, c: _evw_band(p, c, 42, 168), lambda p, c: _half(p, c, False))
)


# --------------------------------------------------------------------------- SH12
#
# SH12 ``supplied_rally_reversal``: a rise that short sellers leaned against. When a stock
# rises on an abnormally high short ratio, buyers demanded liquidity and short sellers
# supplied it; liquidity suppliers are paid by a reversal. When it rises and shorts stay
# away, nobody leaned against the move and it is more likely news. With ``a`` the abnormal
# short ratio (``Z_63(q*)``: the day's ``q*`` against its own previous 63 sessions, in units
# of their sd floored at the 20th percentile across members, clipped to +-5), ``A = M_w(a)``,
# ``RR_w`` the industry-relative (leave-one-out SIC2) log return over w sessions and
# ``up = max(RR_w / (sigma sqrt w), 0)``: ``raw = -up * A`` (0 where ``RR_w <= 0``), z
# transform. Report: docs/alpha_research/reports/short_selling/SH12.md.
#
# Timing: as SH1, built on the as-of row d (FINRA file and full bar of d), delayed one row;
# the 15:30 forms add the industry-relative return from the close of t-1 to 15:30 of t.
# Look-back: at most 128 sessions (63-session sigma and Z_63 on a 5-session mean, one row of
# delay; the 21-session controls).

_N12 = "r2_sh12_supplied_rally_reversal"
_DESC12 = (
    "SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = "
    "max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) "
    "log return over w sessions, A = mean over the same w sessions of the abnormal FINRA "
    "short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the "
    "stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1"
)


def _sh12(suffix: str, desc: str, horizon: str = "1-5d", **kw):
    return alpha(f"{_N12}{suffix}", FAMILY, "SH12", f"{_DESC12}; {desc}", horizon=horizon, **kw)


def _loo_rel(p, c, x: np.ndarray) -> np.ndarray:
    """``x`` minus the equal-weighted mean of ``x`` over the other members of its 2-digit SIC
    (at least 5 others; otherwise the mean over all other members), row by row (float64
    inside, float32 out)."""
    sic, mem = c.sic, p.member
    out = np.full(x.shape, np.nan, dtype=np.float32)
    for t in range(x.shape[0]):
        xt = x[t].astype(np.float64)
        ok = mem[t] & np.isfinite(xt) & (sic[t] >= 0)
        if ok.sum() < 6:
            continue
        g = sic[t, ok].astype(np.int64)
        s = np.bincount(g, weights=xt[ok], minlength=100)
        n = np.bincount(g, minlength=100).astype(np.float64)
        gi = np.clip(sic[t].astype(np.int64), 0, None)
        si = np.where(ok, s[gi] - np.where(ok, xt, 0.0), s[gi])
        ni = np.where(ok, n[gi] - 1, n[gi])
        tot, cnt = xt[ok].sum(), ok.sum()
        allm = np.where(ok, (tot - np.where(ok, xt, 0.0)) / (cnt - 1), tot / cnt)
        with np.errstate(invalid="ignore", divide="ignore"):
            ref = np.where((sic[t] >= 0) & (ni >= 5), si / ni, allm)
        out[t] = np.where(mem[t] & np.isfinite(xt), xt - ref, np.nan)
    return out


def _rr12(p, c) -> np.ndarray:
    """``rr``: industry-relative daily log return (as-of row d; NaN on ``ret_suspect``)."""

    def f():
        lr = np.where(p.suspect, np.nan, c.lr)
        return _loo_rel(p, c, lr)

    return c.get("r2sh12_rr", f)


def _sig12(p, c) -> np.ndarray:
    """``sigma``: sd of the daily log return over 63 sessions (at least 40), as-of row d."""

    def f():
        lr = np.where(p.suspect, np.nan, c.lr).astype(np.float32)
        s = ops.ts_std(lr, 63, 40)
        return np.where(s > 0, s, np.nan).astype(np.float32)

    return c.get("r2sh12_sig", f)


def _rrz(p, c, w: int) -> np.ndarray:
    """``RR_w / (sigma sqrt w)`` on the as-of row d (all w days needed)."""

    def f():
        rr = ops.ts_sum(_rr12(p, c), w, w)
        with np.errstate(invalid="ignore", divide="ignore"):
            return (rr / (_sig12(p, c) * np.float32(np.sqrt(w)))).astype(np.float32)

    return c.get(f"r2sh12_rrz{w}", f)


def _floor_sd(p, s: np.ndarray) -> np.ndarray:
    """``max(sd, s0)``, s0 the 20th percentile of sd across members that day."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        fl = np.nanquantile(np.where(p.member, s, np.nan), 0.2, axis=1, keepdims=True)
    return np.maximum(s, fl.astype(s.dtype))


def _abn(p, c) -> np.ndarray:
    """``a = Z_63(q*)`` on the as-of row d: (q*_d - mean) / max(sd, s0), mean and sd over
    d-63 .. d-1 (at least 32 values), clipped to +-5."""

    def f():
        q = _q_daily(p, c)
        m = ops.delay(ops.ts_mean(q, 63, 32), 1)
        s = _floor_sd(p, ops.delay(ops.ts_std(q, 63, 32), 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip((q - m) / s, -5, 5).astype(np.float32)

    return c.get("r2sh12_a", f)


def _A12(p, c, w: int) -> np.ndarray:
    """``A = M_w(a)`` on the as-of row d (at least 2w/3 valid days)."""
    mp = max(1, int(np.ceil(2 * w / 3)))
    return c.get(f"r2sh12_A{w}", lambda: ops.ts_mean(_abn(p, c), w, mp))


def _abn_vw(p, c, w: int) -> np.ndarray:
    """Volume-weighted abnormal ratio over w sessions (as-of row d): the logit of
    ``sum SV / sum TV`` over the w sessions (at least 2w/3 valid), minus its median over
    members, against the stock's daily ``q*`` over the 63 sessions before the window (mean,
    sd floored at the 20th percentile across members, clipped to +-5)."""

    def f():
        if w == 1:
            return _abn(p, c)
        qw = _q_w(p, c, w)
        q = _q_daily(p, c)
        m = ops.delay(ops.ts_mean(q, 63, 32), w)
        s = _floor_sd(p, ops.delay(ops.ts_std(q, 63, 32), w))
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip((qw - m) / s, -5, 5).astype(np.float32)

    return c.get(f"r2sh12_avw{w}", f)


def _raw12(p, c, w: int, kind: str = "a") -> np.ndarray:
    """``-up * A`` on the as-of row d; 0 where ``RR_w <= 0``; NaN without ``A`` or ``RR``.
    ``kind="vw"``: A from the volume-weighted abnormal ratio."""

    def f():
        z = _rrz(p, c, w)
        A = _A12(p, c, w) if kind == "a" else _abn_vw(p, c, w)
        with np.errstate(invalid="ignore"):
            up = np.maximum(z, 0)
            out = np.where(np.isfinite(z) & np.isfinite(A), -up * A, np.nan)
        return out.astype(np.float32)

    return c.get(f"r2sh12_raw{w}_{kind}", f)


def _sh12_alpha(w: int, kind: str = "a"):
    def fn(p, c):
        return _lagged(_raw12(p, c, w, kind))

    return fn


_sh12("", "w = 3 sessions (the catalogue's construction, z transform)",
      transform="z")(_sh12_alpha(3))  # fmt: skip
_sh12("__w1", "w = 1 session (catalogue window)", transform="z")(_sh12_alpha(1))
_sh12("__w5", "w = 5 sessions (catalogue window)", transform="z")(_sh12_alpha(5))
_sh12("__rank", "w = 3, rank transform in place of z")(_sh12_alpha(3))
_sh12("__vw", "w = 3; A from the volume-weighted short ratio over the 3 sessions against the "
      "stock's 63 sessions before them (SH3: volume weighting helped the fast band)",
      transform="z")(_sh12_alpha(3, "vw"))  # fmt: skip


def _xr12(p, x: np.ndarray) -> np.ndarray:
    return ops.cs_rank(x, p.member)


@_sh12("__flag", "flag form, w = 3: among the top fifth of RR_3, -1 for the top third of A, "
       "+1 for the bottom third, 0 between; other names out (gated)", gated=True)  # fmt: skip
def _sh12_flag(p, c):
    def f():
        rr = ops.ts_sum(_rr12(p, c), 3, 3)
        A = _A12(p, c, 3)
        top = _xr12(p, rr) >= 0.3
        ra = _xr12(p, A)
        with np.errstate(invalid="ignore"):
            s = np.where(ra >= 1 / 6, -1.0, np.where(ra <= -1 / 6, 1.0, 0.0))
        return np.where(top & np.isfinite(ra), s, np.nan).astype(np.float32)

    return _lagged(c.get("r2sh12_flag3", f))


@_sh12("__win_a", "w = 3: among the top fifth of RR_3 / sigma only, score -A (which winners "
       "short sellers leaned against), not weighted by the size of the rise (gated)",
       gated=True)  # fmt: skip
def _sh12_win_a(p, c):
    def f():
        z = _rrz(p, c, 3)
        A = _A12(p, c, 3)
        top = _xr12(p, z) >= 0.3
        return np.where(top & np.isfinite(A), -A, np.nan).astype(np.float32)

    return _lagged(c.get("r2sh12_wina3", f))


@_sh12("__xrev", "w = 3, raw also residual (cross-sectional OLS among members, inputs "
       "winsorised) on up, RR_5 / sigma and RR_21 / sigma: the shorting part beyond "
       "reversal", transform="z")  # fmt: skip
def _sh12_xrev(p, c):
    def f():
        z3 = _rrz(p, c, 3)
        up = np.maximum(z3, 0).astype(np.float32)
        return _resid(p, c, _raw12(p, c, 3), [up, _rrz(p, c, 5), _rrz(p, c, 21)])

    return _lagged(c.get("r2sh12_xrev3", f))


def _rr1530(p, c) -> np.ndarray:
    """Industry-relative log return from the close of t-1 to 15:30 of t (row t)."""

    def f():
        # no ret_suspect mask: that flag is set on the full-day bar of t
        with np.errstate(invalid="ignore"):
            x = np.log1p(c.r_1530)
        return _loo_rel(p, c, x.astype(np.float32))

    return c.get("r2sh12_rr1530", f)


@_sh12("__1530", "15:30 form: up = max(industry-relative return from the close of t-1 to "
       "15:30 of t / sigma (through t-1), 0); A = a of d = t-1 (the latest FINRA file)",
       transform="z")  # fmt: skip
def _sh12_1530(p, c):
    def f():
        z = _rr1530(p, c) / _lagged(_sig12(p, c))
        A = _lagged(_A12(p, c, 1))
        with np.errstate(invalid="ignore"):
            out = np.where(np.isfinite(z) & np.isfinite(A), -np.maximum(z, 0) * A, np.nan)
        return out.astype(np.float32)

    return c.get("r2sh12_1530", f)


@_sh12("__small", "w = 3, traded in the less liquid half only (63-session dollar volume "
       "through t-1; catalogue: stronger in half S)", transform="z", gated=True)  # fmt: skip
def _sh12_small(p, c):
    return ops.gate(_lagged(_raw12(p, c, 3)), _half(p, c, True), hold=5)


@_sh12("__large", "w = 3, traded in the more liquid half only (mirror)", transform="z",
       gated=True)  # fmt: skip
def _sh12_large(p, c):
    return ops.gate(_lagged(_raw12(p, c, 3)), _half(p, c, False), hold=5)


# SH12 controls: what the conditioning on a recent rally owes to plain reversal, and what the
# abnormal short ratio is worth alone


@_sh12("__rev5_ctrl", "Control: minus the 5-session log return through t-1 (plain 5-day "
       "reversal)")  # fmt: skip
def _sh12_rev5_ctrl(p, c):
    lr = np.where(p.suspect, np.nan, c.lr).astype(np.float32)
    return _lagged(-ops.ts_sum(lr, 5, 4))


@_sh12("__rev21_ctrl", "Control: minus the 21-session log return through t-1 (plain 1-month "
       "reversal)", horizon="1-4w")  # fmt: skip
def _sh12_rev21_ctrl(p, c):
    lr = np.where(p.suspect, np.nan, c.lr).astype(np.float32)
    return _lagged(-ops.ts_sum(lr, 21, 15))


@_sh12("__up_ctrl", "Control: -up alone (w = 3; the rally reversal with no short flow, 0 "
       "where RR_3 <= 0, z transform), on the same names as the main", transform="z")  # fmt: skip
def _sh12_up_ctrl(p, c):
    def f():
        z = _rrz(p, c, 3)
        A = _A12(p, c, 3)
        with np.errstate(invalid="ignore"):
            out = np.where(np.isfinite(z) & np.isfinite(A), -np.maximum(z, 0), np.nan)
        return out.astype(np.float32)

    return _lagged(c.get("r2sh12_upctrl3", f))


@_sh12("__a_ctrl", "Control: -A alone (w = 3; the abnormal short ratio with no price "
       "condition, SH9's form)")  # fmt: skip
def _sh12_a_ctrl(p, c):
    return _lagged(-_A12(p, c, 3))


# SH12, second batch (after the first ex results: the product earns about as much as -A
# alone, P&L correlation 0.61, residual after -A about 0.1; so is there any rally-specific
# part?)

_sh12("__w2", "w = 2 sessions (window plateau between 1 and 3)", transform="z")(_sh12_alpha(2))


@_sh12("__lose_a", "w = 3: among the bottom fifth of RR_3 / sigma only, score -A (mirror of "
       "__win_a: does the abnormal short ratio say more after a rise than after a fall?)",
       gated=True)  # fmt: skip
def _sh12_lose_a(p, c):
    def f():
        z = _rrz(p, c, 3)
        A = _A12(p, c, 3)
        bot = _xr12(p, z) <= -0.3
        return np.where(bot & np.isfinite(A), -A, np.nan).astype(np.float32)

    return _lagged(c.get("r2sh12_losea3", f))


@_sh12("__xa", "w = 3, the pure interaction: raw residual (cross-sectional OLS among members, "
       "inputs winsorised) on A, up, RR_5 / sigma and RR_21 / sigma", transform="z")  # fmt: skip
def _sh12_xa(p, c):
    def f():
        z3 = _rrz(p, c, 3)
        up = np.maximum(z3, 0).astype(np.float32)
        xs = [_A12(p, c, 3), up, _rrz(p, c, 5), _rrz(p, c, 21)]
        return _resid(p, c, _raw12(p, c, 3), xs)

    return _lagged(c.get("r2sh12_xa3", f))


# SH12, third batch (after the second: -A earns more among the losers, __lose_a 0.77, than
# among the winners, __win_a 0.44 with a negative IC; the pure interaction __xa is 0.19; the
# one-session window w = 1 kept the most after the controls)


@_sh12("__w1_xa", "w = 1, the pure interaction: raw residual on A_1, up_1, RR_5 / sigma and "
       "RR_21 / sigma (the day's rise against the same day's shorting)",
       transform="z")  # fmt: skip
def _sh12_w1_xa(p, c):
    def f():
        z1 = _rrz(p, c, 1)
        up = np.maximum(z1, 0).astype(np.float32)
        xs = [_A12(p, c, 1), up, _rrz(p, c, 5), _rrz(p, c, 21)]
        return _resid(p, c, _raw12(p, c, 1), xs)

    return _lagged(c.get("r2sh12_xa1", f))


@_sh12("__jump_a", "jump days only: names whose industry-relative return on d is at least 2 "
       "sigma, scored -a of d (shorting on the day of a sharp rise; gated, no hold)",
       gated=True)  # fmt: skip
def _sh12_jump_a(p, c):
    def f():
        z = _rrz(p, c, 1)
        A = _A12(p, c, 1)
        with np.errstate(invalid="ignore"):
            m = (z >= 2) & np.isfinite(A)
        return np.where(m, -A, np.nan).astype(np.float32)

    return _lagged(c.get("r2sh12_jumpa", f))


# SH12, fourth batch (after the third: the 15:30 form, today's rise to 15:30 against the
# latest file's abnormal short ratio, is the strongest reading, 1.62 at h0, and keeps 1.35
# after the reversal controls and -A; its own controls and variants)


def _z1530(p, c) -> np.ndarray:
    """Industry-relative return from the close of t-1 to 15:30 of t over sigma (through
    t-1), row t."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return (_rr1530(p, c) / _lagged(_sig12(p, c))).astype(np.float32)


def _raw1530(p, c, w: int = 1) -> np.ndarray:
    """``-max(z1530, 0) * A_w`` (A of the as-of rows through t-1), row t."""

    def f():
        z = _z1530(p, c)
        A = _lagged(_A12(p, c, w))
        with np.errstate(invalid="ignore"):
            out = np.where(np.isfinite(z) & np.isfinite(A), -np.maximum(z, 0) * A, np.nan)
        return out.astype(np.float32)

    return c.get("r2sh12_1530" if w == 1 else f"r2sh12_1530_w{w}", f)


@_sh12("__1530_up_ctrl", "Control: -max(z1530, 0) alone, z1530 = industry-relative return "
       "from the close of t-1 to 15:30 of t over sigma; same names as __1530 (0 for the "
       "fallers), z transform", transform="z")  # fmt: skip
def _sh12_1530_up_ctrl(p, c):
    def f():
        z = _z1530(p, c)
        A = _lagged(_A12(p, c, 1))
        with np.errstate(invalid="ignore"):
            return np.where(np.isfinite(z) & np.isfinite(A), -np.maximum(z, 0), np.nan)

    return c.get("r2sh12_1530_upctrl", f).astype(np.float32)


@_sh12("__1530_rev_ctrl", "Control: -z1530 (two-sided reversal of the day's move to 15:30)")
def _sh12_1530_rev_ctrl(p, c):
    return -_z1530(p, c)


@_sh12("__a1_ctrl", "Control: -a of d alone (the latest file's abnormal short ratio, no price "
       "condition)")  # fmt: skip
def _sh12_a1_ctrl(p, c):
    return _lagged(-_A12(p, c, 1))


@_sh12("__1530_xa", "15:30 form, the pure interaction: raw residual (cross-sectional OLS "
       "among members, inputs winsorised) on a of d, max(z1530, 0), z1530, RR_5 / sigma and "
       "RR_21 / sigma (through t-1)", transform="z")  # fmt: skip
def _sh12_1530_xa(p, c):
    def f():
        z = _z1530(p, c)
        xs = [_lagged(_A12(p, c, 1)), np.maximum(z, 0).astype(np.float32), z,
              _lagged(_rrz(p, c, 5)), _lagged(_rrz(p, c, 21))]  # fmt: skip
        return _resid(p, c, _raw1530(p, c), xs)

    return c.get("r2sh12_1530_xa", f)


_sh12("__1530_w3", "15:30 form with A = mean of a over d-2 .. d (3 files)", transform="z")(
    lambda p, c: _raw1530(p, c, 3)
)
_sh12("__1530_rank", "15:30 form, rank transform")(lambda p, c: _raw1530(p, c))


def _1530_sub(p, c, top: bool) -> np.ndarray:
    def f():
        z = _z1530(p, c)
        A = _lagged(_A12(p, c, 1))
        r = _xr12(p, z)
        with np.errstate(invalid="ignore"):
            m = (r >= 0.3) if top else (r <= -0.3)
        return np.where(m & np.isfinite(A), -A, np.nan).astype(np.float32)

    return c.get(f"r2sh12_1530_sub{int(top)}", f)


_sh12("__1530_win_a", "15:30: among the top fifth of z1530 only, score -a of d (not weighted "
      "by the size of the rise; gated)", gated=True)(lambda p, c: _1530_sub(p, c, True))  # fmt: skip
_sh12("__1530_lose_a", "15:30: among the bottom fifth of z1530 only, score -a of d (mirror; "
      "gated)", gated=True)(lambda p, c: _1530_sub(p, c, False))  # fmt: skip


@_sh12("__1530_small", "15:30 form, less liquid half only (63-session dollar volume through "
       "t-1)", transform="z", gated=True)  # fmt: skip
def _sh12_1530_small(p, c):
    return ops.gate(_raw1530(p, c), _half(p, c, True), hold=5)


@_sh12("__1530_large", "15:30 form, more liquid half only", transform="z", gated=True)
def _sh12_1530_large(p, c):
    return ops.gate(_raw1530(p, c), _half(p, c, False), hold=5)


# --------------------------------------------------------------------------- SH13
#
# SH13 ``long_seller_selloff_rebound``: a fall that short sellers did not join. A fall on an
# abnormally low short ratio is holders selling what they own (liquidations, redemptions,
# retail panic): price pressure, which reverses. A fall on a high short ratio is informed
# selling and continues (the old ``dx_short_into_weakness``). SH12's mirror, on SH12's
# inputs: ``a`` = Z_63(q*), ``A = M_w(a)``, ``RR_w`` the industry-relative return,
# ``dn = max(-RR_w / (sigma sqrt w), 0)``: ``raw = dn * max(-A, 0)`` (0 elsewhere), z
# transform. Report: docs/alpha_research/reports/short_selling/SH13.md.
#
# Timing: as SH12 (as-of row d, delayed one row; the 15:30 forms add the industry-relative
# return from the close of t-1 to 15:30 of t and the 09:30-15:30 volume of t). Look-back: at
# most 128 sessions (as SH12; the 15:30 volume baseline is 63 sessions).

_N13 = "r2_sh13_long_seller_selloff_rebound"
_DESC13 = (
    "SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = "
    "max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) "
    "log return over w sessions, A = mean over the same w sessions of the abnormal FINRA "
    "short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars "
    "through t-1"
)


def _sh13(suffix: str, desc: str, horizon: str = "1-5d", **kw):
    return alpha(f"{_N13}{suffix}", FAMILY, "SH13", f"{_DESC13}; {desc}", horizon=horizon, **kw)


def _prod13(z: np.ndarray, A: np.ndarray, kind: str) -> np.ndarray:
    """``max(-z, 0) * max(-A, 0)`` (``kind="one"``, the catalogue) or ``max(-z, 0) * (-A)``
    (``"two"``, the catalogue's two-sided form: fallers on high shorting score below 0); NaN
    without z or A."""
    with np.errstate(invalid="ignore"):
        dn = np.maximum(-z, 0)
        lo = np.maximum(-A, 0) if kind == "one" else -A
        out = np.where(np.isfinite(z) & np.isfinite(A), dn * lo, np.nan)
    return out.astype(np.float32)


def _raw13(p, c, w: int, kind: str = "one") -> np.ndarray:
    """As-of row d: ``dn * max(-A, 0)`` (or the two-sided form) over w sessions."""
    return c.get(f"r2sh13_raw{w}_{kind}", lambda: _prod13(_rrz(p, c, w), _A12(p, c, w), kind))


def _raw13_1530(p, c, kind: str = "one") -> np.ndarray:
    """15:30 form, row t: dn from today's industry-relative move to 15:30 over sigma
    (through t-1), A = a of d = t-1 (the latest FINRA file)."""
    return c.get(f"r2sh13_1530_{kind}",
                 lambda: _prod13(_z1530(p, c), _lagged(_A12(p, c, 1)), kind))  # fmt: skip


def _lvz13(p, c, w: int) -> np.ndarray:
    """As-of row d: mean log volume over the w sessions ending at d minus the mean log volume
    over the 63 sessions before them (at least 42); ``>= ln 1.5`` is the catalogue's "V above
    1.5 times its normal level" (mean of logs in place of the median)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            lv = np.where(p.volume > 0, np.log(p.volume), np.nan).astype(np.float32)
        base = ops.delay(ops.ts_mean(lv, 63, 42), w)
        return (ops.ts_mean(lv, w, w) - base).astype(np.float32)

    return c.get(f"r2sh13_lvz{w}", f)


def _lvz1530(p, c) -> np.ndarray:
    """Row t: log of the 09:30-15:30 volume of t minus the mean log 09:30-15:30 volume over
    t-63 .. t-1 (at least 42; like with like, decision 1)."""

    def f():
        v = c.snap("volume_1530")
        with np.errstate(invalid="ignore", divide="ignore"):
            lv = np.where(v > 0, np.log(v), np.nan).astype(np.float32)
        return (lv - ops.delay(ops.ts_mean(lv, 63, 42), 1)).astype(np.float32)

    return c.get("r2sh13_lvz1530", f)


def _sh13_alpha(w: int, kind: str = "one"):
    def fn(p, c):
        return _lagged(_raw13(p, c, w, kind))

    return fn


_LN15 = np.float32(np.log(1.5))

# SH13, first batch (planned before any result): the catalogue's as-of forms and controls

_sh13("", "w = 3 sessions (the catalogue's construction, z transform)",
      transform="z")(_sh13_alpha(3))  # fmt: skip
_sh13("__w1", "w = 1 session (catalogue window)", transform="z")(_sh13_alpha(1))
_sh13("__w5", "w = 5 sessions (catalogue window)", transform="z")(_sh13_alpha(5))
_sh13("__two", "w = 3, the catalogue's two-sided form dn * (-A): fallers on heavy shorting "
      "score below 0 (the old continuation half)", transform="z")(_sh13_alpha(3, "two"))  # fmt: skip
_sh13("__rank", "w = 3, rank transform in place of z")(_sh13_alpha(3))


@_sh13("__vol15", "w = 3, only where the mean log volume over the 3 sessions is at least ln "
       "1.5 above its mean over the 63 sessions before (a liquidation needs volume); 0 "
       "elsewhere", transform="z")  # fmt: skip
def _sh13_vol15(p, c):
    def f():
        x = _raw13(p, c, 3)
        with np.errstate(invalid="ignore"):
            return np.where(_lvz13(p, c, 3) >= _LN15, x, np.where(np.isfinite(x), 0, np.nan))

    return _lagged(c.get("r2sh13_vol15", f).astype(np.float32))


@_sh13("__dn_ctrl", "Control: dn alone (w = 3; the fall reversal with no short flow, 0 where "
       "RR_3 >= 0, z transform), on the same names as the main", transform="z")  # fmt: skip
def _sh13_dn_ctrl(p, c):
    def f():
        z, A = _rrz(p, c, 3), _A12(p, c, 3)
        with np.errstate(invalid="ignore"):
            return np.where(np.isfinite(z) & np.isfinite(A), np.maximum(-z, 0), np.nan)

    return _lagged(c.get("r2sh13_dnctrl3", f).astype(np.float32))


@_sh13("__lowa_ctrl", "Control: max(-A, 0) alone (w = 3; the low-shorting half of the "
       "abnormal short ratio with no price condition), z transform", transform="z")  # fmt: skip
def _sh13_lowa_ctrl(p, c):
    with np.errstate(invalid="ignore"):
        return _lagged(np.maximum(-_A12(p, c, 3), 0).astype(np.float32))


# SH13, second batch (planned before any result; SH12 found its thesis only at 15:30): the
# 15:30 forms, today's fall to 15:30 against the latest file's abnormal short ratio

_sh13("__1530", "15:30 form: dn = max(-industry-relative return from the close of t-1 to "
      "15:30 of t / sigma (through t-1), 0); A = a of d = t-1 (the latest FINRA file)",
      transform="z")(lambda p, c: _raw13_1530(p, c))  # fmt: skip
_sh13("__1530_two", "15:30 form, two-sided: dn * (-a of d)", transform="z")(
    lambda p, c: _raw13_1530(p, c, "two")
)


@_sh13("__1530_span", "15:30 form with the fall over d and today: dn from the close of d-1 "
       "to 15:30 of t (industry-relative, over sigma sqrt 2), A = a of d; the shorting day "
       "inside the fall", transform="z")  # fmt: skip
def _sh13_1530_span(p, c):
    def f():
        z = (_lagged(_rr12(p, c)) + _rr1530(p, c)) / (
            _lagged(_sig12(p, c)) * np.float32(np.sqrt(2))
        )
        return _prod13(z.astype(np.float32), _lagged(_A12(p, c, 1)), "one")

    return c.get("r2sh13_1530_span", f)


@_sh13("__1530_vol", "15:30 form, only where today's 09:30-15:30 volume is at least 1.5 times "
       "its normal level (log against the mean log 09:30-15:30 volume of t-63 .. t-1); 0 "
       "elsewhere", transform="z")  # fmt: skip
def _sh13_1530_vol(p, c):
    def f():
        x = _raw13_1530(p, c)
        with np.errstate(invalid="ignore"):
            return np.where(_lvz1530(p, c) >= _LN15, x, np.where(np.isfinite(x), 0, np.nan))

    return c.get("r2sh13_1530_vol", f).astype(np.float32)


@_sh13("__1530_xa", "15:30 form, the pure interaction: raw residual (cross-sectional OLS "
       "among members, inputs winsorised) on a of d, max(-a of d, 0), max(-z1530, 0), z1530, "
       "RR_5 / sigma and RR_21 / sigma (through t-1)", transform="z")  # fmt: skip
def _sh13_1530_xa(p, c):
    def f():
        z = _z1530(p, c)
        a = _lagged(_A12(p, c, 1))
        with np.errstate(invalid="ignore"):
            xs = [a, np.maximum(-a, 0), np.maximum(-z, 0), z,
                  _lagged(_rrz(p, c, 5)), _lagged(_rrz(p, c, 21))]  # fmt: skip
        return _resid(p, c, _raw13_1530(p, c), [x.astype(np.float32) for x in xs])

    return c.get("r2sh13_1530_xa", f)


@_sh13("__1530_dn_ctrl", "Control: max(-z1530, 0) alone (today's fall to 15:30, no short "
       "flow), on the same names as __1530, z transform", transform="z")  # fmt: skip
def _sh13_1530_dn_ctrl(p, c):
    def f():
        z, A = _z1530(p, c), _lagged(_A12(p, c, 1))
        with np.errstate(invalid="ignore"):
            return np.where(np.isfinite(z) & np.isfinite(A), np.maximum(-z, 0), np.nan)

    return c.get("r2sh13_1530_dnctrl", f).astype(np.float32)


@_sh13("__lowa1_ctrl", "Control: max(-a of d, 0) alone (the latest file's low-shorting half, "
       "no price condition), z transform", transform="z")  # fmt: skip
def _sh13_lowa1_ctrl(p, c):
    with np.errstate(invalid="ignore"):
        return _lagged(np.maximum(-_A12(p, c, 1), 0).astype(np.float32))


@_sh13("__xa", "w = 3, the pure interaction: raw residual on A, max(-A, 0), dn, RR_3 / "
       "sigma, RR_5 / sigma and RR_21 / sigma", transform="z")  # fmt: skip
def _sh13_xa(p, c):
    def f():
        z3, A = _rrz(p, c, 3), _A12(p, c, 3)
        with np.errstate(invalid="ignore"):
            xs = [A, np.maximum(-A, 0), np.maximum(-z3, 0), z3, _rrz(p, c, 5), _rrz(p, c, 21)]
        return _resid(p, c, _raw13(p, c, 3), [x.astype(np.float32) for x in xs])

    return _lagged(c.get("r2sh13_xa3", f))


# SH13, third batch (after the first two: the catalogue's product is its two parts, the fall
# alone (P&L correlation 0.88) and the low-shorting half alone (0.43), residual 0.35 after
# both; the pure interaction is 0.22 as-of and below 0 at 15:30; low shorting alone is the
# strongest reading; at 15:30 the high-volume condition doubled the product, as-of it halved
# it). Where does the fall condition help, and does the earnings window (XS19: the
# short-volume sign flips around releases) hide the thesis?

_sh13("__w2", "w = 2 sessions (window plateau between 1 and 3)", transform="z")(_sh13_alpha(2))


@_sh13("__small", "w = 3, traded in the less liquid half only (63-session dollar volume "
       "through t-1; catalogue: stronger in half S)", transform="z", gated=True)  # fmt: skip
def _sh13_small(p, c):
    return ops.gate(_lagged(_raw13(p, c, 3)), _half(p, c, True), hold=5)


@_sh13("__large", "w = 3, traded in the more liquid half only (mirror)", transform="z",
       gated=True)  # fmt: skip
def _sh13_large(p, c):
    return ops.gate(_lagged(_raw13(p, c, 3)), _half(p, c, False), hold=5)


def _sub13(p, c, top: bool) -> np.ndarray:
    def f():
        z, A = _rrz(p, c, 3), _A12(p, c, 3)
        r = _xr12(p, z)
        with np.errstate(invalid="ignore"):
            m = (r >= 0.3) if top else (r <= -0.3)
            return np.where(m & np.isfinite(A), np.maximum(-A, 0), np.nan).astype(np.float32)

    return _lagged(c.get(f"r2sh13_sub{int(top)}", f))


_sh13("__lose_lowa", "w = 3: among the bottom fifth of RR_3 / sigma only, score max(-A, 0) "
      "(which fallers short sellers stayed away from), not weighted by the size of the fall "
      "(gated)", gated=True)(lambda p, c: _sub13(p, c, False))  # fmt: skip
_sh13("__win_lowa", "w = 3: among the top fifth of RR_3 / sigma only, score max(-A, 0) "
      "(mirror: is low shorting worth more after a fall than after a rise?; gated)",
      gated=True)(lambda p, c: _sub13(p, c, True))  # fmt: skip


def _ea13(p, c, k: int = 5) -> np.ndarray:
    """Row t: True where the name had an earnings release (a new SEC ``eps_sue`` or
    ``revenue_sue``, XS18's event row a, usable at a) on one of rows t-k+1 .. t."""
    from veyra.research.alphas.r2.cross_source import _any18

    def f():
        ev = _any18(c).astype(np.float32)
        return ops.ts_sum(ev, k, 1) > 0

    return c.get(f"r2sh13_ea{k}", f)


@_sh13("__xea", "w = 3, names with an earnings release on t-4 .. t out (no position; XS19: "
       "around releases off-exchange shorting behaves like buying)", transform="z")  # fmt: skip
def _sh13_xea(p, c):
    return np.where(_ea13(p, c), np.nan, _lagged(_raw13(p, c, 3))).astype(np.float32)


# SH13, fourth batch (after the third: at 15:30 the high-volume condition keeps 1.10 after
# today's fall, the 5-/21-day reversals and the abnormal ratio, 1.28 after SH12's main too;
# is that the volume, the fall or the low shorting? Its controls and the threshold plateau)


def _vol1530(p, c, x: np.ndarray, k: float, key: str) -> np.ndarray:
    """``x`` where today's 09:30-15:30 volume is at least k times its normal level, 0 on
    the other names with a finite ``x``."""

    def f():
        with np.errstate(invalid="ignore"):
            hv = _lvz1530(p, c) >= np.float32(np.log(k))
            return np.where(hv, x, np.where(np.isfinite(x), 0, np.nan)).astype(np.float32)

    return c.get(key, f)


_sh13("__1530_vol125", "15:30 form, volume at least 1.25 times normal (threshold plateau)",
      transform="z")(lambda p, c: _vol1530(p, c, _raw13_1530(p, c), 1.25, "r2sh13_v125"))  # fmt: skip
_sh13("__1530_vol2", "15:30 form, volume at least 2 times normal (threshold plateau)",
      transform="z")(lambda p, c: _vol1530(p, c, _raw13_1530(p, c), 2.0, "r2sh13_v2"))  # fmt: skip


@_sh13("__1530_dnvol_ctrl", "Control: max(-z1530, 0) alone where today's volume is at least "
       "1.5 times normal (today's high-volume fall, no short flow), same names as "
       "__1530_vol", transform="z")  # fmt: skip
def _sh13_1530_dnvol_ctrl(p, c):
    def f():
        z, A = _z1530(p, c), _lagged(_A12(p, c, 1))
        with np.errstate(invalid="ignore"):
            return np.where(np.isfinite(z) & np.isfinite(A), np.maximum(-z, 0), np.nan)

    return _vol1530(p, c, c.get("r2sh13_1530_dnctrl", f).astype(np.float32), 1.5,
                    "r2sh13_dnvol")  # fmt: skip


@_sh13("__1530_vollowa_ctrl", "Control: max(-a of d, 0) alone where today's volume is at "
       "least 1.5 times normal, whatever today's move (is it the fall or the volume?)",
       transform="z")  # fmt: skip
def _sh13_1530_vollowa_ctrl(p, c):
    def f():
        z, A = _z1530(p, c), _lagged(_A12(p, c, 1))
        with np.errstate(invalid="ignore"):
            return np.where(np.isfinite(z) & np.isfinite(A), np.maximum(-A, 0), np.nan)

    return _vol1530(p, c, c.get("r2sh13_1530_lowactrl", f).astype(np.float32), 1.5,
                    "r2sh13_vollowa")  # fmt: skip


@_sh13("__1530_vol_xea", "__1530_vol with names with an earnings release on t-4 .. t out",
       transform="z")  # fmt: skip
def _sh13_1530_vol_xea(p, c):
    x = _vol1530(p, c, _raw13_1530(p, c), 1.5, "r2sh13_v15")
    return np.where(_ea13(p, c), np.nan, x).astype(np.float32)


# SH13, fifth batch (after the third: dropping earnings windows lifts the as-of main from
# 1.28 to 1.44 and its residual after the fall and the low-shorting controls from 0.35 to
# 0.77; but the controls kept the earnings windows, so the same exclusion on them, and a
# plateau of the window)


def _xea13(p, c, x: np.ndarray, k: int = 5) -> np.ndarray:
    return np.where(_ea13(p, c, k), np.nan, x).astype(np.float32)


_sh13("__xea10", "w = 3, names with an earnings release on t-9 .. t out (window plateau)",
      transform="z")(lambda p, c: _xea13(p, c, _lagged(_raw13(p, c, 3)), 10))  # fmt: skip
_sh13("__two_xea", "w = 3 two-sided dn * (-A), earnings windows (t-4 .. t) out",
      transform="z")(lambda p, c: _xea13(p, c, _lagged(_raw13(p, c, 3, "two"))))  # fmt: skip
_sh13("__dn_xea_ctrl", "Control: __dn_ctrl with earnings windows (t-4 .. t) out",
      transform="z")(lambda p, c: _xea13(p, c, _sh13_dn_ctrl(p, c)))  # fmt: skip
_sh13("__lowa_xea_ctrl", "Control: __lowa_ctrl with earnings windows (t-4 .. t) out",
      transform="z")(lambda p, c: _xea13(p, c, _sh13_lowa_ctrl(p, c)))  # fmt: skip


# SH13, sixth batch (after the fourth: max(-a of d, 0) on today's high-volume names, whatever
# today's move, earns 2.42 against 1.11 for the high-volume fallers weighted by the fall, and
# today's high-volume fall alone earns nothing; so is it the volume, the fall or the low
# shorting? The volume flag alone, the high-volume fallers and risers apart, and the volume
# of the shorting day d in place of today's)


def _hv13(p, c, sign: int) -> np.ndarray:
    """Row t: max(-a of d, 0) on names with today's 09:30-15:30 volume at least 1.5 times
    normal and today's industry-relative move to 15:30 below 0 (``sign=-1``) or above 0
    (``+1``); 0 on the other names with a finite a of d and z1530."""

    def f():
        z, A = _z1530(p, c), _lagged(_A12(p, c, 1))
        with np.errstate(invalid="ignore"):
            m = (_lvz1530(p, c) >= _LN15) & ((z < 0) if sign < 0 else (z > 0))
            ok = np.isfinite(z) & np.isfinite(A)
            return np.where(ok, np.where(m, np.maximum(-A, 0), 0), np.nan).astype(np.float32)

    return c.get(f"r2sh13_hv{sign}", f)


_sh13("__1530_hvfall_lowa", "15:30: max(-a of d, 0) on names that fell (industry-relative) to "
      "15:30 today on at least 1.5 times normal 09:30-15:30 volume, not weighted by the size "
      "of the fall; 0 elsewhere (a high-volume fall the short sellers stayed out of)",
      transform="z")(lambda p, c: _hv13(p, c, -1))  # fmt: skip
_sh13("__1530_hvrise_lowa", "15:30: as __1530_hvfall_lowa on the high-volume risers (mirror)",
      transform="z")(lambda p, c: _hv13(p, c, 1))  # fmt: skip


@_sh13("__1530_hv_ctrl", "Control: 1 where today's 09:30-15:30 volume is at least 1.5 times "
       "normal, 0 elsewhere (the high-volume flag alone), on the names of __1530_vollowa_ctrl",
       transform="z")  # fmt: skip
def _sh13_1530_hv_ctrl(p, c):
    def f():
        z, A = _z1530(p, c), _lagged(_A12(p, c, 1))
        with np.errstate(invalid="ignore"):
            ok = np.isfinite(z) & np.isfinite(A)
            return np.where(ok, (_lvz1530(p, c) >= _LN15).astype(np.float32), np.nan)

    return c.get("r2sh13_hvctrl", f).astype(np.float32)


@_sh13("__hvd_lowa_ctrl", "Control: max(-a of d, 0) where the full-day volume of d (the "
       "shorting day) was at least 1.5 times normal (63 sessions before), 0 elsewhere; "
       "through t-1 (is it today's volume or the shorting day's?)", transform="z")  # fmt: skip
def _sh13_hvd_lowa_ctrl(p, c):
    def f():
        A = _A12(p, c, 1)
        with np.errstate(invalid="ignore"):
            hv = _lvz13(p, c, 1) >= _LN15
            return np.where(np.isfinite(A), np.where(hv, np.maximum(-A, 0), 0), np.nan)

    return _lagged(c.get("r2sh13_hvdlowa", f).astype(np.float32))


# --------------------------------------------------------------------------- SH14
#
# SH14 ``rally_shorted_divergence``: a month-long rise with shorting rising into it. Over a
# month, a stock that climbs while its shorting climbs is being sold by contrarians who think
# it has overshot, and the rise reverses; one that climbs while shorting falls has lost its
# sceptics, and the rise stands. With ``up = max(RR_s / (sigma sqrt s), 0)`` (SH12's
# industry-relative return, at least 2s/3 days) and ``T`` SH4's shorting trend
# ``tr = (M_s(q*) - m_l) / (sd_l / sqrt s)``, m_l and sd_l the mean and sd of the daily q*
# over the l sessions before the short window (at least l/2; sd floored at its 20th
# percentile across members, as in Z_w), clipped to +-5: ``raw = -up * T`` (0 where
# RR_s <= 0), (s, l) = (21, 126). Report: docs/alpha_research/reports/short_selling/SH14.md.
#
# Timing: as SH12 (as-of row d, delayed one row). Look-back: at most 316 sessions
# ((s, l) = (63, 252) plus one row of delay; the 12-1 momentum control reads 253).

_N14 = "r2_sh14_rally_shorted_divergence"
_DESC14 = (
    "SH14: a month-long rise with shorting rising into it reverses, one with shorting "
    "falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the "
    "industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of "
    "the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the "
    "l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; "
    "(s, l) = (21, 126) unless stated; FINRA files and bars through t-1"
)


def _sh14(suffix: str, desc: str, horizon: str = "1-4w", **kw):
    return alpha(f"{_N14}{suffix}", FAMILY, "SH14", f"{_DESC14}; {desc}", horizon=horizon, **kw)


def _qx14(p, c) -> np.ndarray:
    """``q*`` (as-of row d) with the days of an earnings reaction blanked: NaN where the name
    had a release (XS18's event row a, usable at a) on one of rows d-4 .. d."""

    def f():
        return np.where(_ea13(p, c, 5), np.nan, _q_daily(p, c)).astype(np.float32)

    return c.get("r2sh14_qx", f)


def _tr14(p, c, s: int, lb: int, kind: str = "q") -> np.ndarray:
    """SH4's trend ``tr`` on the as-of row d. ``kind="vw"``: the short window's mean is the
    volume-weighted ``Q_s`` in place of the mean of daily q*; ``"x"``: q* without the
    earnings-reaction days (``_qx14``)."""

    def f():
        q = _qx14(p, c) if kind == "x" else _q_daily(p, c)
        ms = _q_w(p, c, s) if kind == "vw" else ops.ts_mean(q, s, int(np.ceil(2 * s / 3)))
        ml = ops.delay(ops.ts_mean(q, lb, lb // 2), s)
        sl = _floor_sd(p, ops.delay(ops.ts_std(q, lb, lb // 2), s))
        with np.errstate(invalid="ignore", divide="ignore"):
            tr = (ms - ml) / (sl / np.float32(np.sqrt(s)))
        return np.clip(tr, -5, 5).astype(np.float32)

    return c.get(f"r2sh14_tr{s}_{lb}_{kind}", f)


def _rrz14(p, c, w: int) -> np.ndarray:
    """``RR_w / (sigma sqrt w)`` on the as-of row d, at least 2w/3 days (missing days add 0)."""

    def f():
        rr = ops.ts_sum(_rr12(p, c), w, int(np.ceil(2 * w / 3)))
        with np.errstate(invalid="ignore", divide="ignore"):
            return (rr / (_sig12(p, c) * np.float32(np.sqrt(w)))).astype(np.float32)

    return c.get(f"r2sh14_rrz{w}", f)


def _raw14(p, c, s: int = 21, lb: int = 126, kind: str = "q") -> np.ndarray:
    """``-up * T`` on the as-of row d; 0 where ``RR_s <= 0``; NaN without T or RR. ``kind``:
    "q" SH4's trend, "vw" its volume-weighted form, "a" ``M_s(a)`` in place of T."""

    def f():
        z = _rrz14(p, c, s)
        x = _A12(p, c, s) if kind == "a" else _tr14(p, c, s, lb, kind)
        with np.errstate(invalid="ignore"):
            out = np.where(np.isfinite(z) & np.isfinite(x), -np.maximum(z, 0) * x, np.nan)
        return out.astype(np.float32)

    return c.get(f"r2sh14_raw{s}_{lb}_{kind}", f)


def _sh14_alpha(s: int = 21, lb: int = 126, kind: str = "q"):
    def fn(p, c):
        return _lagged(_raw14(p, c, s, lb, kind))

    return fn


# SH14, first batch (planned before any result): the catalogue's forms and the controls

_sh14("", "(s, l) = (21, 126), rank transform (the catalogue's construction)")(_sh14_alpha())
_sh14("__z", "(21, 126), z transform (do the tails carry it?)", transform="z")(_sh14_alpha())
_sh14("__s10", "(s, l) = (10, 63), return window 10 sessions (catalogue variant)",
      horizon="1-5d")(_sh14_alpha(10, 63))  # fmt: skip
_sh14("__s63", "(s, l) = (63, 252), return window 63 sessions (catalogue variant)",
      horizon="1-3m")(_sh14_alpha(63, 252))  # fmt: skip
_sh14("__ma", "M_21(a) (the mean abnormal short ratio over the 21 sessions, SH12's a) in "
      "place of T (catalogue variant)")(_sh14_alpha(21, 126, "a"))  # fmt: skip


def _nearhi14(p, c) -> np.ndarray:
    """As-of row d: the total-return index of d within 10% of its maximum over the 126
    sessions ending at d (at least 84)."""

    def f():
        hi = ops.ts_max(p.logp, 126, 84)
        with np.errstate(invalid="ignore"):
            return p.logp >= hi + np.log(0.9)

    return c.get("r2sh14_nearhi", f)


@_sh14("__hi", "(21, 126), only names within 10% of their 126-session high (total-return "
       "index); 0 for the other names (catalogue variant)")  # fmt: skip
def _sh14_hi(p, c):
    def f():
        x = _raw14(p, c)
        return np.where(_nearhi14(p, c), x, np.where(np.isfinite(x), 0, np.nan))

    return _lagged(c.get("r2sh14_hi", f).astype(np.float32))


@_sh14("__up_ctrl", "Control: -up alone ((21, 126) names: the month's rally reversal with no "
       "short flow, 0 where RR_21 <= 0)")  # fmt: skip
def _sh14_up_ctrl(p, c):
    def f():
        z, T = _rrz14(p, c, 21), _tr14(p, c, 21, 126)
        with np.errstate(invalid="ignore"):
            return np.where(np.isfinite(z) & np.isfinite(T), -np.maximum(z, 0), np.nan)

    return _lagged(c.get("r2sh14_upctrl", f).astype(np.float32))


@_sh14("__t_ctrl", "Control: -T alone ((21, 126), SH4's form: rising shorting with no price "
       "condition)")  # fmt: skip
def _sh14_t_ctrl(p, c):
    return _lagged(-_tr14(p, c, 21, 126))


@_sh14("__mom_ctrl", "Control: 12-1 momentum, the log total return from the close of d-252 "
       "to the close of d-21 (through t-1)", horizon="1-3m")  # fmt: skip
def _sh14_mom_ctrl(p, c):
    def f():
        lp = p.logp
        return (ops.delay(lp, 21) - ops.delay(lp, 252)).astype(np.float32)

    return _lagged(c.get("r2sh14_mom", f))


# SH14, second batch (planned before any result): which winners to sell, the pure
# interaction, earnings windows (XS19: around releases the short-volume sign flips), the
# halves (the catalogue's 2020-21 squeeze doubt) and volume weighting


def _sub14(p, c, top: bool) -> np.ndarray:
    def f():
        z, T = _rrz14(p, c, 21), _tr14(p, c, 21, 126)
        r = _xr12(p, z)
        with np.errstate(invalid="ignore"):
            m = (r >= 0.3) if top else (r <= -0.3)
        return np.where(m & np.isfinite(T), -T, np.nan).astype(np.float32)

    return _lagged(c.get(f"r2sh14_sub{int(top)}", f))


_sh14("__win_t", "among the top fifth of RR_21 / sigma only, score -T (which winners the "
      "short sellers leaned against), not weighted by the size of the rise (gated)",
      gated=True)(lambda p, c: _sub14(p, c, True))  # fmt: skip
_sh14("__lose_t", "among the bottom fifth of RR_21 / sigma only, score -T (mirror: does T "
      "say more after a rise than after a fall?; gated)",
      gated=True)(lambda p, c: _sub14(p, c, False))  # fmt: skip


@_sh14("__xa", "the pure interaction: raw residual (cross-sectional OLS among members, "
       "inputs winsorised) on T, up, RR_21 / sigma and RR_5 / sigma")  # fmt: skip
def _sh14_xa(p, c):
    def f():
        z = _rrz14(p, c, 21)
        up = np.maximum(z, 0).astype(np.float32)
        xs = [_tr14(p, c, 21, 126), up, z, _rrz(p, c, 5)]
        return _resid(p, c, _raw14(p, c), xs)

    return _lagged(c.get("r2sh14_xa", f))


@_sh14("__xea", "(21, 126), names with an earnings release on t-21 .. t out (no position; "
       "XS19: around releases off-exchange shorting behaves like buying, and the 21-session "
       "trend window then holds one)")  # fmt: skip
def _sh14_xea(p, c):
    return np.where(_ea13(p, c, 22), np.nan, _lagged(_raw14(p, c))).astype(np.float32)


@_sh14("__small", "(21, 126), traded in the less liquid half only (63-session dollar volume "
       "through t-1; the catalogue's half S squeeze doubt)", gated=True)  # fmt: skip
def _sh14_small(p, c):
    return ops.gate(_lagged(_raw14(p, c)), _half(p, c, True), hold=5)


@_sh14("__large", "(21, 126), traded in the more liquid half only (mirror)", gated=True)
def _sh14_large(p, c):
    return ops.gate(_lagged(_raw14(p, c)), _half(p, c, False), hold=5)


_sh14("__vw", "(21, 126), T with the volume-weighted Q_21 in place of the mean of daily q* "
      "(SH3, SH12: volume weighting helped)")(_sh14_alpha(21, 126, "vw"))  # fmt: skip


# SH14, third batch (after the first two: at (21, 126) the product is mostly -T alone (P&L
# correlation 0.69, residual -0.21 after it) and the rally condition subtracts (-T among the
# top fifth of risers -0.33, the pure interaction -0.46); (63, 252) is the strongest form,
# 0.88 at h0, 0.66 after every control. Its own controls, its pure interaction and the
# window plateau)


def _up_ctrl14(p, c, s: int, lb: int) -> np.ndarray:
    def f():
        z, T = _rrz14(p, c, s), _tr14(p, c, s, lb)
        with np.errstate(invalid="ignore"):
            return np.where(np.isfinite(z) & np.isfinite(T), -np.maximum(z, 0), np.nan)

    return _lagged(c.get(f"r2sh14_upctrl{s}_{lb}", f).astype(np.float32))


_sh14("__up63_ctrl", "Control: -up alone over 63 sessions ((63, 252) names, 0 where RR_63 <= "
      "0)", horizon="1-3m")(lambda p, c: _up_ctrl14(p, c, 63, 252))  # fmt: skip
_sh14("__t63_ctrl", "Control: -T alone at (s, l) = (63, 252) (SH4's variant, no price "
      "condition)", horizon="1-3m")(lambda p, c: _lagged(-_tr14(p, c, 63, 252)))  # fmt: skip


@_sh14("__s63_xa", "(63, 252), the pure interaction: raw residual (cross-sectional OLS among "
       "members, inputs winsorised) on T, up, RR_63 / sigma, RR_21 / sigma and RR_5 / "
       "sigma", horizon="1-3m")  # fmt: skip
def _sh14_s63_xa(p, c):
    def f():
        z = _rrz14(p, c, 63)
        up = np.maximum(z, 0).astype(np.float32)
        xs = [_tr14(p, c, 63, 252), up, z, _rrz14(p, c, 21), _rrz(p, c, 5)]
        return _resid(p, c, _raw14(p, c, 63, 252), xs)

    return _lagged(c.get("r2sh14_xa63", f))


_sh14("__s42", "(s, l) = (42, 168), return window 42 sessions (plateau between 21 and 63)",
      horizon="1-3m")(_sh14_alpha(42, 168))  # fmt: skip
_sh14("__s126", "(s, l) = (126, 252), return window 126 sessions (plateau beyond 63)",
      horizon="1-3m")(_sh14_alpha(126, 252))  # fmt: skip


# SH14, fourth batch (same diagnosis): earnings windows at the level of the shorting days
# (a 63-session window always holds a release, so names cannot be dropped), volume weighting,
# shape and the halves at (63, 252)

_sh14("__xeaq", "(21, 126), T from q* without the earnings-reaction days (rows a .. a+4 of "
      "every release blanked; XS19)")(_sh14_alpha(21, 126, "x"))  # fmt: skip
_sh14("__s63_xeaq", "(63, 252), T from q* without the earnings-reaction days (rows a .. a+4 "
      "of every release blanked; XS19)", horizon="1-3m")(_sh14_alpha(63, 252, "x"))  # fmt: skip
_sh14("__s63_vw", "(63, 252), T with the volume-weighted Q_63 in place of the mean of daily "
      "q*", horizon="1-3m")(_sh14_alpha(63, 252, "vw"))  # fmt: skip
_sh14("__s63_z", "(63, 252), z transform", horizon="1-3m", transform="z")(_sh14_alpha(63, 252))


@_sh14("__s63_small", "(63, 252), traded in the less liquid half only (63-session dollar "
       "volume through t-1)", horizon="1-3m", gated=True)  # fmt: skip
def _sh14_s63_small(p, c):
    return ops.gate(_lagged(_raw14(p, c, 63, 252)), _half(p, c, True), hold=5)


@_sh14("__s63_large", "(63, 252), traded in the more liquid half only (mirror)",
       horizon="1-3m", gated=True)  # fmt: skip
def _sh14_s63_large(p, c):
    return ops.gate(_lagged(_raw14(p, c, 63, 252)), _half(p, c, False), hold=5)


# SH14, fifth batch (after the third: at (63, 252) the product is T alone again (-T at 63
# earns 0.92 at h0, the pure interaction 0.01); the product's window curve is 0.77 / 0.25 /
# 1.07 / 0.88 / 0.59 at s = 10 / 21 / 42 / 63 / 126. The control for the best window, its
# pure interaction, and whether T says more among risers than among fallers at 63)

_sh14("__t42_ctrl", "Control: -T alone at (s, l) = (42, 168), no price condition",
      horizon="1-3m")(lambda p, c: _lagged(-_tr14(p, c, 42, 168)))  # fmt: skip


@_sh14("__s42_xa", "(42, 168), the pure interaction: raw residual (cross-sectional OLS among "
       "members, inputs winsorised) on T, up, RR_42 / sigma, RR_21 / sigma and RR_5 / "
       "sigma", horizon="1-3m")  # fmt: skip
def _sh14_s42_xa(p, c):
    def f():
        z = _rrz14(p, c, 42)
        up = np.maximum(z, 0).astype(np.float32)
        xs = [_tr14(p, c, 42, 168), up, z, _rrz14(p, c, 21), _rrz(p, c, 5)]
        return _resid(p, c, _raw14(p, c, 42, 168), xs)

    return _lagged(c.get("r2sh14_xa42", f))


def _sub14s(p, c, s: int, lb: int, top: bool) -> np.ndarray:
    """-T among the top (or bottom) fifth of RR_s / sigma only; NaN elsewhere."""

    def f():
        z, T = _rrz14(p, c, s), _tr14(p, c, s, lb)
        r = _xr12(p, z)
        with np.errstate(invalid="ignore"):
            m = (r >= 0.3) if top else (r <= -0.3)
        return np.where(m & np.isfinite(T), -T, np.nan).astype(np.float32)

    return _lagged(c.get(f"r2sh14_sub{s}_{lb}_{int(top)}", f))


_sh14("__s63_win_t", "(63, 252): among the top fifth of RR_63 / sigma only, score -T (gated)",
      horizon="1-3m", gated=True)(lambda p, c: _sub14s(p, c, 63, 252, True))  # fmt: skip
_sh14("__s63_lose_t", "(63, 252): among the bottom fifth of RR_63 / sigma only, score -T "
      "(mirror; gated)", horizon="1-3m", gated=True)(
    lambda p, c: _sub14s(p, c, 63, 252, False)
)  # fmt: skip


# SH14, sixth batch (after the fifth: at (63, 252) -T among the top fifth of risers earns
# 0.68 against 0.15 among the bottom fifth, the thesis's conditioning, unlike at 21 (-0.33 /
# -0.19); the earnings-day blanking lifted (63, 252) from 0.88 to 0.99. The same at the best
# window, (42, 168))

_sh14("__s42_xeaq", "(42, 168), T from q* without the earnings-reaction days (rows a .. a+4 "
      "of every release blanked)", horizon="1-3m")(_sh14_alpha(42, 168, "x"))  # fmt: skip
_sh14("__s42_win_t", "(42, 168): among the top fifth of RR_42 / sigma only, score -T (gated)",
      horizon="1-3m", gated=True)(lambda p, c: _sub14s(p, c, 42, 168, True))  # fmt: skip
_sh14("__s42_lose_t", "(42, 168): among the bottom fifth of RR_42 / sigma only, score -T "
      "(mirror; gated)", horizon="1-3m", gated=True)(
    lambda p, c: _sub14s(p, c, 42, 168, False)
)  # fmt: skip


# --------------------------------------------------------------------------- SH4
#
# SH4 ``svr_trend``: a stock that is acquiring short sellers. The level of the short ratio is
# partly structural; a rise against the stock's own norm means new sellers have arrived. With
# q* the daily logit short ratio minus its median over members: ``tr = (M_s(q*) - m_l) /
# (sd_l / sqrt s)``, m_l and sd_l the mean and sd of the daily q* over the l sessions before
# the short window (at least l/2; sd floored at its 20th percentile across members, as in
# Z_w), clipped to +-5; ``raw = -tr``. The trend is SH14's ``_tr14`` (SH4's T inside SH14), so
# SH4's q*-based scores are SH14's T where the windows coincide. Report:
# docs/alpha_research/reports/short_selling/SH4.md.
#
# Timing: as SH1 and SH14 (as-of row d, delayed one row). ``ln(sto)`` divides by the shares
# outstanding known at d (point-in-time market cap over the close, one session earlier).
# Look-back: at most 379 sessions ((s, l) = (126, 252) plus one row of delay).

_N4 = "r2_sh4_svr_trend"
_DESC4 = (
    "SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily "
    "FINRA logit short ratio q* (minus its daily median over members) over the last s "
    "sessions against the mean of the l sessions before them, in units of their sd / sqrt s "
    "(sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) "
    "unless stated; FINRA files and bars through t-1"
)


def _sh4(suffix: str, desc: str, horizon: str = "1-3m", **kw):
    return alpha(f"{_N4}{suffix}", FAMILY, "SH4", f"{_DESC4}; {desc}", horizon=horizon, **kw)


def _shares4(p, c) -> np.ndarray:
    """Shares outstanding known at d (as-of row d): point-in-time market cap over the close,
    one session earlier (catalogue ``sh``)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            sh = np.where(p.close > 0, c.fund("mcap") / p.close, np.nan)
        return ops.delay(np.where(sh > 0, sh, np.nan).astype(np.float32), 1)

    return c.get("r2sh4_sh", f)


def _lto4(p, c, what: str) -> np.ndarray:
    """Log turnover on valid days (as-of row d), minus its median over members:
    ``"sto"`` ln(SV / sh) (short turnover), ``"tvto"`` ln(TV / sh) (off-exchange turnover)."""

    def f():
        ok = _valid(p, c)
        k, col = (K_SV, "short_volume") if what == "sto" else (K_TV, "total_volume")
        v, sh = _finra(p, c, col, k), _shares4(p, c)
        with np.errstate(invalid="ignore", divide="ignore"):
            x = np.where(ok & (v > 0) & (sh > 0), np.log(v / sh), np.nan)
        return _demedian(x.astype(np.float32), p.member)

    return c.get(f"r2sh4_l{what}", f)


def _trx4(p, c, x: np.ndarray, s: int, lb: int, key: str, mode: str = "t") -> np.ndarray:
    """SH4's trend of a daily series ``x`` (as-of row d). ``mode``: ``"t"`` the catalogue's
    form (as ``_tr14``); ``"nf"`` without the sd floor; ``"d"`` the plain difference of means
    ``M_s - m_l`` (no scaling)."""

    def f():
        ms = ops.ts_mean(x, s, int(np.ceil(2 * s / 3)))
        ml = ops.delay(ops.ts_mean(x, lb, lb // 2), s)
        if mode == "d":
            return (ms - ml).astype(np.float32)
        sl = ops.delay(ops.ts_std(x, lb, lb // 2), s)
        if mode == "t":
            sl = _floor_sd(p, sl)
        with np.errstate(invalid="ignore", divide="ignore"):
            tr = (ms - ml) / (np.where(sl > 0, sl, np.nan) / np.float32(np.sqrt(s)))
        return np.clip(tr, -5, 5).astype(np.float32)

    return c.get(f"r2sh4_tr_{key}_{s}_{lb}_{mode}", f)


def _tr4(p, c, s: int, lb: int, src: str = "q", mode: str = "t") -> np.ndarray:
    """T on the as-of row d. ``src``: ``"q"`` daily q* (SH14's ``_tr14``), ``"x"`` q* without
    the earnings-reaction days, ``"vw"`` the volume-weighted short window, ``"sto"``
    ln(SV / sh), ``"tvto"`` ln(TV / sh), ``"offx"`` the off-exchange share."""
    if src in ("q", "x", "vw") and mode == "t":
        return _tr14(p, c, s, lb, src)
    if src == "q":
        return _trx4(p, c, _q_daily(p, c), s, lb, "q", mode)
    if src == "offx":
        return _trx4(p, c, _offx(p, c).astype(np.float32), s, lb, "offx", mode)
    return _trx4(p, c, _lto4(p, c, src), s, lb, src, mode)


def _sh4_alpha(s: int = 21, lb: int = 126, src: str = "q", mode: str = "t"):
    def fn(p, c):
        return _lagged(-_tr4(p, c, s, lb, src, mode))

    return fn


# SH4, first batch (planned before any result): the catalogue's windows and SH14's (42, 168),
# plus a window curve (10, 126) to read the doubt clause (the sign of (5, 63) against the
# slower windows)

_sh4("", "(s, l) = (21, 126) (the catalogue's expected best; SH14's __t_ctrl)",
     horizon="1-4w")(_sh4_alpha())  # fmt: skip
_sh4("__s5", "(s, l) = (5, 63) (catalogue variant; the doubt clause's fast window)",
     horizon="1-5d")(_sh4_alpha(5, 63))  # fmt: skip
_sh4("__s10", "(s, l) = (10, 63) (window curve)", horizon="1-4w")(_sh4_alpha(10, 63))
_sh4("__s42", "(s, l) = (42, 168) (SH14's best window; its __t42_ctrl)")(_sh4_alpha(42, 168))
_sh4("__s63", "(s, l) = (63, 252) (catalogue variant; SH14's __t63_ctrl)")(_sh4_alpha(63, 252))
_sh4("__s126", "(s, l) = (126, 252) (window curve)")(_sh4_alpha(126, 252))


# SH4, second batch (planned before any result): the catalogue's ln(sto) form, and the
# off-exchange turnover trend it contains (ln sto = ln svr + ln(TV / sh))

_sh4("__sto", "T of ln(sto) = ln(SV / sh), short volume over shares outstanding, minus its "
     "daily median (catalogue variant)", horizon="1-4w")(_sh4_alpha(21, 126, "sto"))  # fmt: skip
_sh4("__sto_s5", "(5, 63), T of ln(sto)", horizon="1-5d")(_sh4_alpha(5, 63, "sto"))
_sh4("__sto_s42", "(42, 168), T of ln(sto)")(_sh4_alpha(42, 168, "sto"))
_sh4("__sto_s63", "(63, 252), T of ln(sto)")(_sh4_alpha(63, 252, "sto"))
_sh4("__tvto42_ctrl", "Control: (42, 168), T of ln(TV / sh), the off-exchange turnover trend "
     "(the volume part of ln sto, no shorting)")(_sh4_alpha(42, 168, "tvto"))  # fmt: skip


# SH4, third batch (planned before any result): release days blanked in q* (XS19: around
# releases off-exchange shorting behaves like buying; SH14 found it helped at 63)

_sh4("__xeaq", "T from q* without the earnings-reaction days (the five sessions from each "
     "release blanked)", horizon="1-4w")(_sh4_alpha(21, 126, "x"))  # fmt: skip
_sh4("__s5_xeaq", "(5, 63), q* without the earnings-reaction days",
     horizon="1-5d")(_sh4_alpha(5, 63, "x"))  # fmt: skip
_sh4("__s42_xeaq", "(42, 168), q* without the earnings-reaction days")(_sh4_alpha(42, 168, "x"))
_sh4("__s63_xeaq", "(63, 252), q* without the earnings-reaction days")(_sh4_alpha(63, 252, "x"))


# SH4, fourth batch (planned before any result): the form at (42, 168): the scaling, the
# shape, volume weighting, and what the trend is net of a venue-mix shift and of price

_sh4("__s42_nf", "(42, 168), sd_l not floored (the catalogue's formula as written)")(
    _sh4_alpha(42, 168, "q", "nf")
)
_sh4("__s42_d", "(42, 168), the plain change M_s - m_l, not scaled by the stock's own sd "
     "(is it the size of the change or its surprise?)")(_sh4_alpha(42, 168, "q", "d"))  # fmt: skip
_sh4("__s42_z", "(42, 168), z transform", transform="z")(_sh4_alpha(42, 168))
_sh4("__s42_vw", "(42, 168), the short window's mean is the volume-weighted Q_42")(
    _sh4_alpha(42, 168, "vw")
)


@_sh4("__s42_xoffx", "(42, 168), T residual (cross-sectional OLS among members, inputs "
      "winsorised) on the same trend of the off-exchange share and of ln(TV / sh): new "
      "shorting net of a shift in venue mix and volume")  # fmt: skip
def _sh4_s42_xoffx(p, c):
    def f():
        xs = [_tr4(p, c, 42, 168, "offx"), _tr4(p, c, 42, 168, "tvto")]
        return _resid(p, c, _tr4(p, c, 42, 168), xs)

    return _lagged(-c.get("r2sh4_xoffx42", f))


@_sh4("__s42_xrev", "(42, 168), T residual (cross-sectional OLS among members, inputs "
      "winsorised) on RR_42 / sigma, RR_21 / sigma and RR_5 / sigma: the trend net of the "
      "price moves it follows")  # fmt: skip
def _sh4_s42_xrev(p, c):
    def f():
        xs = [_rrz14(p, c, 42), _rrz14(p, c, 21), _rrz(p, c, 5)]
        return _resid(p, c, _tr4(p, c, 42, 168), xs)

    return _lagged(-c.get("r2sh4_xrev42", f))


# SH4, fifth batch (planned before any result): liquidity halves at (42, 168), and the
# level controls (SH1's structural level and SH12's abnormal ratio at the trend's windows)


@_sh4("__s42_small", "(42, 168), traded in the less liquid half only (63-session dollar "
      "volume through t-1)", gated=True)  # fmt: skip
def _sh4_s42_small(p, c):
    return ops.gate(_lagged(-_tr4(p, c, 42, 168)), _half(p, c, True), hold=5)


@_sh4("__s42_large", "(42, 168), traded in the more liquid half only (mirror)", gated=True)
def _sh4_s42_large(p, c):
    return ops.gate(_lagged(-_tr4(p, c, 42, 168)), _half(p, c, False), hold=5)


_sh4("__a21_ctrl", "Control: -M_21(a), the level of SH12's abnormal short ratio (a = Z_63 of "
     "q*) over 21 sessions", horizon="1-4w")(lambda p, c: _lagged(-_A12(p, c, 21)))  # fmt: skip
_sh4("__a42_ctrl", "Control: -M_42(a), the level of SH12's abnormal short ratio over 42 "
     "sessions")(lambda p, c: _lagged(-_A12(p, c, 42)))  # fmt: skip
_sh4("__lvl42_ctrl", "Control: -(M_42(q*) ⟂ K), SH1's structural level over 42 sessions (the "
     "short window's level, not its change)")(
    lambda p, c: _lagged(-level(p, c, 42, "full", "mq"))
)  # fmt: skip


# SH4, sixth batch (after the first five: volume weighting the short window lifts (42, 168)
# from 0.99 to 1.14 at h0 (IC t 3.8, every year positive); blanking the release days lifts
# every window (5: 0.66 to 0.92, 42: 0.99 to 1.06); the window curve keeps rising to 126
# (1.15); ln(sto) is flat because its turnover part has the opposite sign (-0.41); net of
# the venue-mix and turnover trends (0.73) the trend loses a quarter). The volume-weighted
# window plateau, both windows volume-weighted, volume weighting with release days blanked,
# the window curve between 63 and 126, and the controls these results ask for


def _qvw4(p, c, w: int, x: bool = False) -> np.ndarray:
    """``Q_w`` (as-of row d); ``x=True``: without the earnings-reaction days (the rows a ..
    a+4 of every release, as ``_qx14``) in the sums."""
    if not x:
        return _q_w(p, c, w)

    def f():
        ok = _valid(p, c) & ~_ea13(p, c, 5)
        sv = np.where(ok, _finra(p, c, "short_volume", K_SV), np.nan).astype(np.float32)
        tv = np.where(ok, _finra(p, c, "total_volume", K_TV), np.nan).astype(np.float32)
        mp = max(1, (2 * w) // 3)
        num, den = ops.ts_sum(sv, w, mp), ops.ts_sum(tv, w, mp)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.where(den > 0, num / den, np.nan)
        return _demedian(_logit(r).astype(np.float32), p.member)

    return c.get(f"r2sh4_qx{w}", f)


def _trvw4(p, c, s: int, lb: int, x: bool = False, full: bool = False) -> np.ndarray:
    """T with the volume-weighted short window ``Q_s`` (as-of row d). ``x``: release days
    blanked in every input; ``full``: the long window's mean is the volume-weighted ``Q_l``
    too (the sd stays that of the daily q*)."""

    def f():
        q = _qx14(p, c) if x else _q_daily(p, c)
        ms = _qvw4(p, c, s, x)
        mean_l = _qvw4(p, c, lb, x) if full else ops.ts_mean(q, lb, lb // 2)
        ml = ops.delay(mean_l, s)
        sl = _floor_sd(p, ops.delay(ops.ts_std(q, lb, lb // 2), s))
        with np.errstate(invalid="ignore", divide="ignore"):
            tr = (ms - ml) / (sl / np.float32(np.sqrt(s)))
        return np.clip(tr, -5, 5).astype(np.float32)

    return c.get(f"r2sh4_trvw{s}_{lb}_{int(x)}{int(full)}", f)


_sh4("__s5_vw", "(5, 63), the short window's mean is the volume-weighted Q_5",
     horizon="1-5d")(_sh4_alpha(5, 63, "vw"))  # fmt: skip
_sh4("__vw", "(21, 126), the short window's mean is the volume-weighted Q_21",
     horizon="1-4w")(_sh4_alpha(21, 126, "vw"))  # fmt: skip
_sh4("__s63_vw", "(63, 252), the short window's mean is the volume-weighted Q_63")(
    _sh4_alpha(63, 252, "vw")
)
_sh4("__s126_vw", "(126, 252), the short window's mean is the volume-weighted Q_126")(
    _sh4_alpha(126, 252, "vw")
)
_sh4("__s42_vwx", "(42, 168), volume-weighted short window, the earnings-reaction days (the "
     "five sessions from each release) out of every input")(
    lambda p, c: _lagged(-_trvw4(p, c, 42, 168, x=True))
)  # fmt: skip
_sh4("__s42_vw2", "(42, 168), both windows volume-weighted (Q_42 against the Q of the 168 "
     "sessions before it; sd of the daily q*)")(
    lambda p, c: _lagged(-_trvw4(p, c, 42, 168, full=True))
)  # fmt: skip
_sh4("__s84", "(s, l) = (84, 252) (window curve between 63 and 126)")(_sh4_alpha(84, 252))
_sh4("__s126_xeaq", "(126, 252), q* without the earnings-reaction days")(_sh4_alpha(126, 252, "x"))
_sh4("__offx42_ctrl", "Control: (42, 168), T of the off-exchange share offx = TV / V (the "
     "venue-mix shift, no shorting)")(_sh4_alpha(42, 168, "offx"))  # fmt: skip


@_sh4("__sto_s42_xtv", "(42, 168), T of ln(sto) residual (cross-sectional OLS among members, "
      "inputs winsorised) on T of ln(TV / sh): the short turnover trend net of the "
      "off-exchange turnover trend")  # fmt: skip
def _sh4_sto_s42_xtv(p, c):
    def f():
        return _resid(p, c, _tr4(p, c, 42, 168, "sto"), [_tr4(p, c, 42, 168, "tvto")])

    return _lagged(-c.get("r2sh4_stoxtv42", f))


# SH4, seventh batch (after the sixth: the volume-weighted short window lifts every window (5:
# 0.66 to 0.98, 21: 0.58 to 0.91, 126: 1.15 to 1.27), and with the release days out of every
# input (42, 168) earns 1.26 (IC t 4.0, every year positive); both windows volume-weighted
# earn only 1.00. The plateau of that form, and what the weighting adds on its own)


def _sh4_vwx(s: int, lb: int):
    def fn(p, c):
        return _lagged(-_trvw4(p, c, s, lb, x=True))

    return fn


_sh4("__s5_vwx", "(5, 63), volume-weighted short window, the earnings-reaction days out",
     horizon="1-5d")(_sh4_vwx(5, 63))  # fmt: skip
_sh4("__vwx", "(21, 126), volume-weighted short window, the earnings-reaction days out",
     horizon="1-4w")(_sh4_vwx(21, 126))  # fmt: skip
_sh4("__s63_vwx", "(63, 252), volume-weighted short window, the earnings-reaction days out")(
    _sh4_vwx(63, 252)
)
_sh4("__s126_vwx", "(126, 252), volume-weighted short window, the earnings-reaction days "
     "out")(_sh4_vwx(126, 252))  # fmt: skip


@_sh4("__vwgap42_ctrl", "Control: -(Q_42 - M_42(q*)), the volume-weighted short ratio over "
      "42 sessions minus the mean of the daily ratios (shorting concentrated on heavy-volume "
      "days; what the weighting adds, no trend)")  # fmt: skip
def _sh4_vwgap42_ctrl(p, c):
    def f():
        return (_q_w(p, c, 42) - ops.ts_mean(_q_daily(p, c), 42, 28)).astype(np.float32)

    return _lagged(-c.get("r2sh4_vwgap42", f))


# --------------------------------------------------------------------------- SH26
#
# SH26 ``svr_deretailed_proxy``: directional shorting without tick data. Off-exchange short
# volume mixes bearish shorting with wholesalers selling short to fill retail buys. The
# second part scales with how retail a stock and a day are, so a daily cross-sectional
# regression of q* on retail proxies of that day (off-exchange share, log trade size, log
# price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma, log
# volume against its normal) plus 2-digit SIC dummies splits q* into a directional residual
# ``dsv`` and a facilitation part ``fac`` (the fitted value). ``dsv`` is SH3's ``_dsv``
# (built for SH26's variant of SH3). ``raw = -M_w(Z_63(dsv))``, Z_63 as SH12's ``a`` (the
# stock's previous 63 sessions, sd floored at its 20th percentile across members, clipped
# to +-5). The comparison is SH9, ``-M_w(a)`` with ``a = Z_63(q*)`` (SH12's ``_A12``).
# Report: docs/alpha_research/reports/short_selling/SH26.md.
#
# Timing: as SH1 and SH12. FINRA's file for trade date d is known the next session; the
# regression of day d uses only the FINRA file and the full bar of d (and sigma and the
# volume normal through d), on the as-of row d, and every score is delayed one row, so the
# score of t reads files and bars through t-1. The 15:30 forms add only the 09:30-15:30
# volume of t. Look-back: at most 255 sessions (the per-stock regression: 126 sessions, then
# Z_63 and M_21, plus the delay); dsv's own inputs read 64 rows back.

_N26 = "r2_sh26_svr_deretailed_proxy"
_DESC26 = (
    "SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a "
    "daily cross-sectional regression among members of q* (FINRA logit short ratio minus "
    "its daily median) on the day's off-exchange share, log trade size, log price, "
    "|industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log "
    "volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); "
    "raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its "
    "20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and "
    "bars through t-1"
)


def _sh26(suffix: str, desc: str, horizon: str = "1-4w", **kw):
    return alpha(f"{_N26}{suffix}", FAMILY, "SH26", f"{_DESC26}; {desc}", horizon=horizon, **kw)


def _fac26(p, c) -> np.ndarray:
    """``fac`` (as-of row d): the fitted part of SH3's ``_dsv`` regression, q* (winsorised,
    demeaned within SIC2 on the regression's sample) minus ``dsv``."""

    def f():
        dsv = _dsv(p, c)
        ok = np.isfinite(dsv)
        y = ops.cs_winsorize(_q_daily(p, c), 0.01, ok)
        y = ops.cs_demean(y, ok, groups=c.sic)
        return np.where(ok, y - dsv, np.nan).astype(np.float32)

    return c.get("r2sh26_fac", f)


def _rs26(p, c) -> np.ndarray:
    """Industry-relative return over sigma on the as-of row d, as in ``_dsv``."""
    lr = np.where(p.suspect, np.nan, c.lr).astype(np.float32)
    rr = np.where(p.suspect, np.nan, c.rel_lr).astype(np.float32)
    sig = ops.ts_std(lr, 63, 40)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(sig > 0, rr / sig, np.nan).astype(np.float32)


def _tsz26(p) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        x = np.where((p.dv > 0) & (p.trades > 0), np.log(p.dv / p.trades), np.nan)
    return x.astype(np.float32)


def _lvdev26(p) -> np.ndarray:
    """Log volume of d against its mean over d-63 .. d-1 (as ``_dsv``)."""
    with np.errstate(invalid="ignore", divide="ignore"):
        lv = np.where(p.volume > 0, np.log(p.volume), np.nan).astype(np.float32)
    return (lv - ops.delay(ops.ts_mean(lv, 63, 42), 1)).astype(np.float32)


def _adev26(p, c) -> np.ndarray:
    """``a ⟂ day deviations`` (as-of row d): SH12's abnormal ratio a = Z_63(q*), residual of a
    daily cross-sectional regression among members on the day's deviations of the proxies
    from the stock's own normal (off-exchange share and log trade size against their means
    over d-63 .. d-1, log volume against its normal) and the day's |rr| / sigma and
    max(rr, 0) / sigma, plus SIC2 dummies; inputs winsorised at the 1st / 99th percentiles."""

    def f():
        a = _abn(p, c)
        offx = _offx(p, c).astype(np.float32)
        tsz = _tsz26(p)
        rs = _rs26(p, c)
        xs = [
            offx - ops.delay(ops.ts_mean(offx, 63, 32), 1),
            tsz - ops.delay(ops.ts_mean(tsz, 63, 32), 1),
            _lvdev26(p),
            np.abs(rs),
            np.maximum(rs, 0),
        ]
        xs = [np.asarray(x, dtype=np.float32) for x in xs]
        ok = p.member & np.isfinite(a) & (c.sic >= 0)
        for x in xs:
            ok &= np.isfinite(x)
        y = ops.cs_demean(ops.cs_winsorize(a, 0.01, ok), ok, groups=c.sic)
        xw = [ops.cs_demean(ops.cs_winsorize(x, 0.01, ok), ok, groups=c.sic) for x in xs]
        return ops.cs_neutralize(y, xw, ok)

    return c.get("r2sh26_adev", f)


def _ps26(p, c, W: int = 126, min_n: int = 84) -> np.ndarray:
    """Per-stock residual (as-of row d): q*_d minus its fit from the stock's own OLS of q* on
    the off-exchange share, log trade size and log volume against its normal over the W
    sessions d-W .. d-1 (at least ``min_n`` complete days): the day's shorting that its own
    retail swings do not explain. Column blocks, float64 running sums."""

    def f():
        q = _q_daily(p, c)
        xs = [_offx(p, c).astype(np.float32), _tsz26(p), _lvdev26(p)]
        T, N = q.shape
        k = len(xs) + 1
        out = np.full((T, N), np.nan, dtype=np.float32)
        ridge = 1e-8 * np.eye(k)
        for j0 in range(0, N, 128):
            sl = slice(j0, min(j0 + 128, N))
            y = q[:, sl].astype(np.float64)
            X = np.stack([np.ones_like(y)] + [x[:, sl].astype(np.float64) for x in xs], -1)
            ok = np.isfinite(y) & np.isfinite(X).all(-1)
            X = np.where(ok[..., None], X, 0.0)
            y0 = np.where(ok, y, 0.0)
            cxx = np.cumsum(X[..., :, None] * X[..., None, :], axis=0)
            cxy = np.cumsum(X * y0[..., None], axis=0)
            sxx = np.zeros_like(cxx)
            sxy = np.zeros_like(cxy)
            # sums over rows d-W .. d-1 on row d
            sxx[1:] = cxx[:-1]
            sxy[1:] = cxy[:-1]
            sxx[W + 1 :] -= cxx[: T - W - 1]
            sxy[W + 1 :] -= cxy[: T - W - 1]
            del cxx, cxy
            n = sxx[..., 0, 0]
            b = np.linalg.solve(sxx + ridge, sxy[..., None])[..., 0]
            e = y - (X * b).sum(-1)
            out[:, sl] = np.where(ok & (n >= min_n), e, np.nan)
        return out

    return c.get("r2sh26_ps", f)


def _src26(p, c, src: str) -> np.ndarray:
    """The daily as-of series an SH26 score is built on."""
    if src == "dsv":
        return _dsv(p, c)
    if src == "dsvx":
        return c.get("r2sh26_dsvx",
                     lambda: np.where(_ea13(p, c, 5), np.nan, _dsv(p, c)).astype(np.float32))  # fmt: skip
    if src == "fac":
        return _fac26(p, c)
    if src == "ps":
        return _ps26(p, c)
    raise ValueError(src)


def _z26(p, c, src: str) -> np.ndarray:
    """``Z_63`` of an SH26 series (as-of row d): against the stock's d-63 .. d-1 (at least
    32 values), sd floored at its 20th percentile across members, clipped to +-5; ``adev``
    is already in units of a."""
    if src == "adev":
        return _adev26(p, c)

    def f():
        x = _src26(p, c, src)
        m = ops.delay(ops.ts_mean(x, 63, 32), 1)
        s = _floor_sd(p, ops.delay(ops.ts_std(x, 63, 32), 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip((x - m) / s, -5, 5).astype(np.float32)

    return c.get(f"r2sh26_z_{src}", f)


def _m26(p, c, w: int, src: str = "dsv", z: bool = True) -> np.ndarray:
    """``M_w`` (at least 2w/3 valid days) of ``Z_63(src)`` (``z=False``: of the series
    itself), as-of row d."""
    mp = max(1, int(np.ceil(2 * w / 3)))
    x = (lambda: _z26(p, c, src)) if z else (lambda: _src26(p, c, src))
    return c.get(f"r2sh26_m{w}_{src}_{int(z)}", lambda: ops.ts_mean(x(), w, mp))


def _sh26_alpha(w: int = 10, src: str = "dsv", z: bool = True, sign: int = -1):
    def fn(p, c):
        return _lagged(np.float32(sign) * _m26(p, c, w, src, z))

    return fn


# SH26, first batch (planned before any result): the catalogue's windows and forms, and the
# SH9-equivalent controls -M_w(a) (the doubt control; SH12 registered w = 1 and 3, SH4 w = 21)

_sh26("", "w = 10 (the catalogue's expected best), rank transform")(_sh26_alpha(10))
_sh26("__w5", "w = 5 (catalogue window)")(_sh26_alpha(5))
_sh26("__w21", "w = 21 (catalogue window)")(_sh26_alpha(21))
_sh26("__w1", "w = 1: the latest file's Z_63(dsv) alone (SH9's fastest window)",
      horizon="1-5d")(_sh26_alpha(1))  # fmt: skip
_sh26("__noz", "w = 10, M_10(dsv) without the own-history step (catalogue variant)")(
    _sh26_alpha(10, "dsv", False)
)
_sh26("__ps", "w = 10 on the per-stock residual: q* of d minus its fit from the stock's own "
      "126-session OLS of q* on the off-exchange share, log trade size and the volume "
      "surprise (sessions d-126 .. d-1; catalogue variant), Z_63 then M_10")(
    _sh26_alpha(10, "ps")
)  # fmt: skip
_sh26("__a5_ctrl", "Control: -M_5(a), SH9's abnormal short ratio a = Z_63(q*) (the doubt "
      "control at w = 5)")(lambda p, c: _lagged(-_A12(p, c, 5)))  # fmt: skip
_sh26("__a10_ctrl", "Control: -M_10(a), SH9's form at the main's window (the catalogue's "
      "doubt control)")(lambda p, c: _lagged(-_A12(p, c, 10)))  # fmt: skip


# SH26, second batch (planned before any result): a second reading of the split (the
# day's retail swings against the stock's own normal, removed from a), volume weighting and
# release days (SH4: both helped), the halves (the catalogue: the gain over SH9 should be
# largest in half S) and the removed part as a control


@_sh26("__adev", "w = 10 on a ⟂ the day's deviations of the proxies from the stock's own "
       "normal (off-exchange share, log trade size and log volume against their means over "
       "the previous 63 sessions, |rr| / sigma, max(rr, 0) / sigma, SIC2 dummies): SH9's a "
       "with the day's retail swings taken out")  # fmt: skip
def _sh26_adev(p, c):
    return _lagged(-_m26(p, c, 10, "adev"))


@_sh26("__vw", "w = 10, days weighted by the day's off-exchange volume TV (SH4: volume "
       "weighting helped)")  # fmt: skip
def _sh26_vw(p, c):
    def f():
        z = _z26(p, c, "dsv")
        tv = _finra(p, c, "total_volume", K_TV)
        ok = np.isfinite(z) & np.isfinite(tv) & (tv > 0)
        wt = np.where(ok, tv, 0).astype(np.float32)
        num = ops.ts_sum(np.where(ok, z * wt, 0).astype(np.float32), 10, 1)
        den = ops.ts_sum(wt, 10, 1)
        cnt = ops.ts_sum(ok.astype(np.float32), 10, 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where((cnt >= 7) & (den > 0), num / den, np.nan).astype(np.float32)

    return _lagged(-c.get("r2sh26_vw10", f))


_sh26("__xeaq", "w = 10, dsv without the earnings-reaction days (the five sessions from each "
      "release blanked, in the window and in the Z_63 history; SH4, XS19)")(
    _sh26_alpha(10, "dsvx")
)  # fmt: skip


@_sh26("__small", "w = 10, traded in the less liquid half only (63-session dollar volume "
       "through t-1; the catalogue: the gain over SH9 should be largest here)",
       gated=True)  # fmt: skip
def _sh26_small(p, c):
    return ops.gate(_lagged(-_m26(p, c, 10)), _half(p, c, True), hold=5)


@_sh26("__large", "w = 10, traded in the more liquid half only (mirror)", gated=True)
def _sh26_large(p, c):
    return ops.gate(_lagged(-_m26(p, c, 10)), _half(p, c, False), hold=5)


@_sh26("__a10_small_ctrl", "Control: -M_10(a) (SH9's form) in the less liquid half only",
       gated=True)  # fmt: skip
def _sh26_a10_small_ctrl(p, c):
    return ops.gate(_lagged(-_A12(p, c, 10)), _half(p, c, True), hold=5)


@_sh26("__a10_large_ctrl", "Control: -M_10(a) (SH9's form) in the more liquid half only",
       gated=True)  # fmt: skip
def _sh26_a10_large_ctrl(p, c):
    return ops.gate(_lagged(-_A12(p, c, 10)), _half(p, c, False), hold=5)


_sh26("__fac_ctrl", "Control: -M_10(Z_63(fac)), the removed facilitation part (the fitted "
      "value of the dsv regression) with q*'s sign (is it bullish, as the thesis says?)")(
    _sh26_alpha(10, "fac")
)  # fmt: skip


# SH26, third batch (planned before any result, from SH13: the low-shorting half of the
# latest file's a beats the two-sided a, and today's 09:30-15:30 volume doubles it): the
# same readings on dsv


def _z1_26(p, c) -> np.ndarray:
    """Row t: Z_63(dsv) of d (the latest file)."""
    return _lagged(_z26(p, c, "dsv"))


_sh26("__w1_low", "max(-Z_63(dsv) of d, 0), the low-shorting half of the latest file alone; "
      "z transform (SH13's __lowa1_ctrl on dsv)", horizon="1-5d", transform="z")(
    lambda p, c: np.maximum(-_z1_26(p, c), 0).astype(np.float32)
)  # fmt: skip


@_sh26("__1530_vollow", "15:30: max(-Z_63(dsv) of d, 0) where today's 09:30-15:30 volume is "
       "at least 1.5 times its normal (mean log volume over t-63 .. t-1), 0 elsewhere; z "
       "transform (SH13's __1530_vollowa_ctrl on dsv)", horizon="1-5d",
       transform="z")  # fmt: skip
def _sh26_1530_vollow(p, c):
    with np.errstate(invalid="ignore"):
        x = np.maximum(-_z1_26(p, c), 0).astype(np.float32)
    return _vol1530(p, c, x, 1.5, "r2sh26_vollow")


@_sh26("__1530_vol", "15:30: -Z_63(dsv) of d (both sides) where today's 09:30-15:30 volume "
       "is at least 1.5 times its normal, 0 elsewhere; z transform", horizon="1-5d",
       transform="z")  # fmt: skip
def _sh26_1530_vol(p, c):
    return _vol1530(p, c, (-_z1_26(p, c)).astype(np.float32), 1.5, "r2sh26_vol")


# SH26, fourth batch (after the first three: dsv earns less than SH9's a at every window
# (w = 10: 0.27 against 0.56; w = 1: 1.20 against 1.56) and in both halves (the less liquid
# half 0.00 against 0.19); volume weighting (0.82) and blanking release days (0.50) help; the
# one-session forms are the strong ones, and on today's high-volume names the two-sided
# Z_63(dsv) of d earns 2.21). Which regressors take the signal out, and the two-sided
# SH9-equivalent on the high-volume names


def _dsv26(p, c, which: str) -> np.ndarray:
    """``dsv`` with a subset of the regressors (as-of row d), as ``_dsv`` otherwise:
    ``"noret"`` the retail proxies only (off-exchange share, log trade size, log price, log
    volume against its normal; no return terms); ``"offx"`` the off-exchange share only;
    ``"nooffx"`` every regressor but the off-exchange share."""

    def f():
        q = _q_daily(p, c)
        offx = _offx(p, c).astype(np.float32)
        with np.errstate(invalid="ignore", divide="ignore"):
            lnp = np.where(p.close > 0, np.log(p.close), np.nan).astype(np.float32)
        rs = _rs26(p, c)
        if which == "offx":
            xs = [offx]
        elif which == "noret":
            xs = [offx, _tsz26(p), lnp, _lvdev26(p)]
        else:
            xs = [_tsz26(p), lnp, np.abs(rs), np.maximum(rs, 0), _lvdev26(p)]
        ok = p.member & np.isfinite(q) & (c.sic >= 0)
        for x in xs:
            ok &= np.isfinite(x)
        y = ops.cs_demean(ops.cs_winsorize(q, 0.01, ok), ok, groups=c.sic)
        xw = [ops.cs_demean(ops.cs_winsorize(x, 0.01, ok), ok, groups=c.sic) for x in xs]
        return ops.cs_neutralize(y, xw, ok)

    return c.get(f"r2sh26_dsv_{which}", f)


_SRC26 = {"dsv_noret": "noret", "dsv_offx": "offx", "dsv_nooffx": "nooffx"}
_src26_base = _src26


def _src26(p, c, src: str) -> np.ndarray:  # noqa: F811 (extends the first batch's sources)
    if src in _SRC26:
        return _dsv26(p, c, _SRC26[src])
    return _src26_base(p, c, src)


def _zd26(p, c, src: str = "dsv") -> np.ndarray:
    """Row t: Z_63 of an SH26 series of d (the latest file)."""
    return _lagged(_z26(p, c, src))


def _hv26(p, c, x: np.ndarray, key: str, k: float = 1.5) -> np.ndarray:
    """Row t: ``x`` where today's 09:30-15:30 volume is at least k times its normal, 0 on the
    other names with a finite ``x`` (SH13's ``_vol1530``)."""
    return _vol1530(p, c, x.astype(np.float32), k, key)


for _s, _d in (("noret", "no return terms"), ("offx", "the off-exchange share only"),
               ("nooffx", "every regressor but the off-exchange share")):  # fmt: skip
    _sh26(f"__w1_{_s}", f"w = 1, dsv from the regression on {_d}", horizon="1-5d")(
        _sh26_alpha(1, f"dsv_{_s}")
    )
    _sh26(f"__1530_vol_{_s}", f"as __1530_vol, dsv from the regression on {_d}",
          horizon="1-5d", transform="z")(
        lambda p, c, s=_s: _hv26(p, c, -_zd26(p, c, f"dsv_{s}"), f"r2sh26_vol_{s}")
    )  # fmt: skip
_sh26("__noret", "w = 10, dsv from the regression without the return terms (are they what "
      "takes the signal out?)")(_sh26_alpha(10, "dsv_noret"))  # fmt: skip
_sh26("__w3", "w = 3 (SH12's __a_ctrl window)", horizon="1-5d")(_sh26_alpha(3))
_sh26("__1530_vola_ctrl", "Control: -a of d (SH9's abnormal ratio, both sides) where today's "
      "09:30-15:30 volume is at least 1.5 times its normal, 0 elsewhere; z transform (the "
      "SH9-equivalent of __1530_vol)", horizon="1-5d", transform="z")(
    lambda p, c: _hv26(p, c, -_lagged(_abn(p, c)), "r2sh26_vola")
)  # fmt: skip


@_sh26("__vwx", "w = 10, days weighted by TV, the earnings-reaction days (five sessions from "
       "each release) blanked (both helped)")  # fmt: skip
def _sh26_vwx(p, c):
    def f():
        z = _z26(p, c, "dsvx")
        tv = _finra(p, c, "total_volume", K_TV)
        ok = np.isfinite(z) & np.isfinite(tv) & (tv > 0)
        wt = np.where(ok, tv, 0).astype(np.float32)
        num = ops.ts_sum(np.where(ok, z * wt, 0).astype(np.float32), 10, 1)
        den = ops.ts_sum(wt, 10, 1)
        cnt = ops.ts_sum(ok.astype(np.float32), 10, 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where((cnt >= 7) & (den > 0), num / den, np.nan).astype(np.float32)

    return _lagged(-c.get("r2sh26_vwx10", f))


# SH26, fifth batch (after the fourth: on today's high-volume names SH9's two-sided a earns
# 2.76 against 2.21 for dsv; every regressor taken out moves dsv towards a (no return terms
# 2.41, the off-exchange share only 2.40); at w = 1 the same order). The other two readings of
# the split at the strong form (a net of the day's retail swings, the per-stock residual),
# release days blanked, and the volume threshold of the best form


def _zx26(p, c, src: str) -> np.ndarray:
    """Z_63 of an SH26 series with the earnings-reaction days (rows a .. a+4 of every
    release) blanked in the series and in its history (as-of row d), as ``__xeaq``."""

    def f():
        x = np.where(_ea13(p, c, 5), np.nan, _src26(p, c, src)).astype(np.float32)
        m = ops.delay(ops.ts_mean(x, 63, 32), 1)
        s = _floor_sd(p, ops.delay(ops.ts_std(x, 63, 32), 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip((x - m) / s, -5, 5).astype(np.float32)

    return c.get(f"r2sh26_zx_{src}", f)


def _hvz26(p, c, src: str, key: str, k: float = 1.5) -> np.ndarray:
    """Row t: -Z_63(src) of d on today's high-volume names (k times normal), 0 elsewhere;
    ``"adev"`` included; a source ending in ``x`` has the release days blanked (``_zx26``)."""
    z = _lagged(_zx26(p, c, src[:-1])) if src.endswith("x") else _zd26(p, c, src)
    return _hv26(p, c, -z, key, k)


_sh26("__1530_vol_adev", "as __1530_vol on a ⟂ the day's deviations of the proxies from the "
      "stock's own normal (__adev's split)", horizon="1-5d", transform="z")(
    lambda p, c: _hvz26(p, c, "adev", "r2sh26_vol_adev")
)  # fmt: skip
_sh26("__w1_adev", "w = 1 on a ⟂ the day's deviations of the proxies (__adev's split)",
      horizon="1-5d")(lambda p, c: _lagged(-_z26(p, c, "adev")))  # fmt: skip
_sh26("__1530_vol_ps", "as __1530_vol on the per-stock residual (__ps's split)",
      horizon="1-5d", transform="z")(lambda p, c: _hvz26(p, c, "ps", "r2sh26_vol_ps"))  # fmt: skip
_sh26("__1530_vol_xeaq", "as __1530_vol, names whose latest file falls in the five sessions "
      "from a release blanked (SH13: release windows hide short-flow signals)",
      horizon="1-5d", transform="z")(lambda p, c: _hvz26(p, c, "dsvx", "r2sh26_vol_x"))  # fmt: skip
_sh26("__1530_vol_noretx", "as __1530_vol_noret, names whose latest file falls in the five "
      "sessions from a release blanked", horizon="1-5d", transform="z")(
    lambda p, c: _hvz26(p, c, "dsv_noretx", "r2sh26_vol_noretx")
)  # fmt: skip
_sh26("__1530_vol125_noret", "as __1530_vol_noret, volume at least 1.25 times normal "
      "(threshold plateau)", horizon="1-5d", transform="z")(
    lambda p, c: _hvz26(p, c, "dsv_noret", "r2sh26_vol125_noret", 1.25)
)  # fmt: skip
_sh26("__1530_vol2_noret", "as __1530_vol_noret, volume at least 2 times normal (threshold "
      "plateau)", horizon="1-5d", transform="z")(
    lambda p, c: _hvz26(p, c, "dsv_noret", "r2sh26_vol2_noret", 2.0)
)  # fmt: skip


# SH26, sixth batch (after the fifth: the volume threshold matters most, 2.56 / 2.41 / 1.77
# at 1.25 / 1.5 / 2 times normal for the regression without return terms; the other splits
# (a net of the day's retail swings 2.42, the per-stock residual 2.24) and release blanking
# (2.27) add nothing over it). The threshold's lower end, and SH9's control at 1.25 times

_sh26("__1530_vol1_noret", "as __1530_vol_noret, volume above its normal (1 times; threshold "
      "plateau)", horizon="1-5d", transform="z")(
    lambda p, c: _hvz26(p, c, "dsv_noret", "r2sh26_vol1_noret", 1.0)
)  # fmt: skip
_sh26("__1530_vola125_ctrl", "Control: as __1530_vola_ctrl (SH9's a, both sides), volume at "
      "least 1.25 times normal (the SH9-equivalent of __1530_vol125_noret)", horizon="1-5d",
      transform="z")(lambda p, c: _hv26(p, c, -_lagged(_abn(p, c)), "r2sh26_vola125", 1.25))  # fmt: skip


# SH26, seventh batch (after the sixth: the main is __1530_vol125_noret, 2.56 at h0; SH9's
# a on the same names earns 3.00). The removed part at that form (its sign), and the
# catalogue's doubt test by liquidity half for the main and its SH9 control


def _facn26(p, c) -> np.ndarray:
    """The fitted part of the regression without return terms (as-of row d): q*
    (winsorised, demeaned within SIC2 on the regression's sample) minus ``dsv_noret``."""

    def f():
        dsv = _dsv26(p, c, "noret")
        ok = np.isfinite(dsv)
        y = ops.cs_demean(ops.cs_winsorize(_q_daily(p, c), 0.01, ok), ok, groups=c.sic)
        return np.where(ok, y - dsv, np.nan).astype(np.float32)

    return c.get("r2sh26_fac_noret", f)


@_sh26("__1530_vol125_fac_ctrl", "Control: -Z_63(fac) of d, fac the removed (fitted) part "
       "of the regression without return terms, on names with today's volume at least 1.25 "
       "times normal, 0 elsewhere; z transform (with q*'s sign: is facilitation bullish?)",
       horizon="1-5d", transform="z")  # fmt: skip
def _sh26_1530_vol125_fac_ctrl(p, c):
    def f():
        x = _facn26(p, c)
        m = ops.delay(ops.ts_mean(x, 63, 32), 1)
        s = _floor_sd(p, ops.delay(ops.ts_std(x, 63, 32), 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip((x - m) / s, -5, 5).astype(np.float32)

    z = _lagged(c.get("r2sh26_z_facn", f))
    return _hv26(p, c, -z, "r2sh26_vol125_fac", 1.25)


def _half26(p, c, x: np.ndarray, small: bool) -> np.ndarray:
    return ops.gate(x, _half(p, c, small), hold=5)


_sh26("__1530_vol125_noret_small", "__1530_vol125_noret in the less liquid half only (63-"
      "session dollar volume through t-1; gated)", horizon="1-5d", transform="z", gated=True)(
    lambda p, c: _half26(p, c, _hvz26(p, c, "dsv_noret", "r2sh26_vol125_noret", 1.25), True)
)  # fmt: skip
_sh26("__1530_vol125_noret_large", "__1530_vol125_noret in the more liquid half only (gated)",
      horizon="1-5d", transform="z", gated=True)(
    lambda p, c: _half26(p, c, _hvz26(p, c, "dsv_noret", "r2sh26_vol125_noret", 1.25), False)
)  # fmt: skip
_sh26("__1530_vola125_small_ctrl", "Control: __1530_vola125_ctrl in the less liquid half "
      "only (gated)", horizon="1-5d", transform="z", gated=True)(
    lambda p, c: _half26(p, c, _hv26(p, c, -_lagged(_abn(p, c)), "r2sh26_vola125", 1.25), True)
)  # fmt: skip
_sh26("__1530_vola125_large_ctrl", "Control: __1530_vola125_ctrl in the more liquid half "
      "only (gated)", horizon="1-5d", transform="z", gated=True)(
    lambda p, c: _half26(p, c, _hv26(p, c, -_lagged(_abn(p, c)), "r2sh26_vola125", 1.25), False)
)  # fmt: skip


# SH26, eighth batch (after the seventh: __vwx earns 1.05 against 0.56 for -M_10(a), but the
# control has neither the volume weighting nor the release blanking): the matched control


@_sh26("__a10_vwx_ctrl", "Control: SH9's a (Z_63 of q*) with __vwx's construction: the "
       "earnings-reaction days blanked in the series and its history, days weighted by TV "
       "over 10 sessions (the SH9-equivalent of __vwx)")  # fmt: skip
def _sh26_a10_vwx_ctrl(p, c):
    def f():
        x = np.where(_ea13(p, c, 5), np.nan, _q_daily(p, c)).astype(np.float32)
        m = ops.delay(ops.ts_mean(x, 63, 32), 1)
        s = _floor_sd(p, ops.delay(ops.ts_std(x, 63, 32), 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            z = np.clip((x - m) / s, -5, 5).astype(np.float32)
        tv = _finra(p, c, "total_volume", K_TV)
        ok = np.isfinite(z) & np.isfinite(tv) & (tv > 0)
        wt = np.where(ok, tv, 0).astype(np.float32)
        num = ops.ts_sum(np.where(ok, z * wt, 0).astype(np.float32), 10, 1)
        den = ops.ts_sum(wt, 10, 1)
        cnt = ops.ts_sum(ok.astype(np.float32), 10, 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where((cnt >= 7) & (den > 0), num / den, np.nan).astype(np.float32)

    return _lagged(-c.get("r2sh26_avwx10", f))


# --------------------------------------------------------------------------- SH60
#
# SH60 ``ftd_persistence``: fails to deliver that persist mean the shares can't be found
# (borrow is scarce, pessimists are shut out) and the stock is overpriced; a one-day spike is
# usually operational. With ``fs(s) = F(s) / sh(s)`` the fails balance on settlement date s
# over the shares outstanding, over the W most recent *visible* settlement dates (those of
# every SEC half-month file with ``known <= t``): ``raw = -[fd_W(c) + 0.5 * 1(fend >= c)]``,
# ``fd_W(c)`` the share of the window's dates with ``fs >= c``, ``fend`` the newest visible
# date's ``fs``; W = 42, c = 0.05% unless stated. Names without fails score 0 (no row means
# no fails). Report: docs/alpha_research/reports/short_selling/SH60.md.
#
# Data: ``clean/sec/ftd.parquet``, rows with ``publication_basis`` ``lag_rule`` (2009-07 to
# 2020-11: ``known`` = period end + 24 days, then the next session) or ``last_modified``
# (2020-12 on: the file's posting time, counted on its session if before 15:30). A settlement
# date's rows are used only from its file's ``known`` session. The settlement-date grid is
# every date some file lists (any security); a covered date without a row for a security is
# 0. The two missing half-month files' dates are NaN (2019-10-01 .. 11, 14 October being a
# settlement holiday as in every other year; 2023-08-15 .. 31); they become visible with the
# next file. Visibility is made monotone (a date is visible once it and every earlier date
# are known; the file has one inversion, around the 2013 funding lapse), so the visible
# dates at t are a prefix of the grid and the W-window is its last W dates. A window needs
# 0.7 W non-NaN dates; if the newest visible date is more than 60 sessions before t every
# statistic is NaN. ``sh(s)`` = point-in-time market cap over the close of the session
# before s (SH4's ``sh``). Look-back: at most 63 settlement dates plus the publication lag
# (about 90 sessions in all) and one row.

_N60 = "r2_sh60_ftd_persistence"
_DESC60 = (
    "SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = "
    "-[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = "
    "share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs "
    "on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated"
)
_FTD_GAPS60 = (("2019-10-01", "2019-10-11"), ("2023-08-15", "2023-08-31"))
_C60 = 5e-4  # 0.05% of shares


def _sh60(suffix: str, desc: str, horizon: str = "1-3m", **kw):
    return alpha(f"{_N60}{suffix}", FAMILY, "SH60", f"{_DESC60}; {desc}", horizon=horizon, **kw)


def _tab60(p, c) -> dict:
    """Fails on the settlement-date grid: ``F`` (J, N) balance in shares (0 on covered dates
    without a row, NaN on the missing files' dates), ``srow`` (J,) the first session on or
    after each settlement date, ``krow`` (J,) the session its file is known (``p.T`` when after
    the panel). Seeded by the leak checks."""

    def f():
        import polars as pl

        from veyra.research.alphas.dx.fl_short import FTD_PATH

        dates = p.dates.astype("datetime64[D]")
        last = dates[-1].item()
        lf = pl.scan_parquet(FTD_PATH).filter(
            pl.col("publication_basis").is_in(["lag_rule", "last_modified"])
            & (pl.col("known") <= last)
        )
        cal = (lf.group_by("settlement_date").agg(pl.col("known").max())
               .sort("settlement_date").collect())  # fmt: skip
        sd = cal["settlement_date"].to_numpy().astype("datetime64[D]")
        kn = cal["known"].to_numpy().astype("datetime64[D]")
        gap = [g for a, b in _FTD_GAPS60 for g in dates[(dates >= np.datetime64(a))
                                                       & (dates <= np.datetime64(b))]]  # fmt: skip
        gap = np.array([g for g in gap if g not in set(sd)], dtype="datetime64[D]")
        # a missing file's dates become visible with the next file
        i = np.searchsorted(sd, gap)
        gk = np.where(i < len(sd), kn[np.minimum(i, len(sd) - 1)], np.datetime64("2262-01-01"))
        allsd = np.concatenate([sd, gap])
        allkn = np.concatenate([kn, gk])
        o = np.argsort(allsd, kind="stable")
        allsd, allkn, isgap = allsd[o], allkn[o], np.r_[np.zeros(len(sd), bool),
                                                         np.ones(len(gap), bool)][o]  # fmt: skip
        ids = pl.DataFrame({"security_id": p.ids, "_c": np.arange(p.N, dtype=np.int64)})
        rows = (lf.filter(pl.col("security_id").is_not_null())
                .group_by("security_id", "settlement_date").agg(pl.col("quantity").sum())
                .collect().join(ids, on="security_id", how="inner"))  # fmt: skip
        F = np.zeros((len(allsd), p.N), dtype=np.float32)
        F[isgap] = np.nan
        j = np.searchsorted(allsd, rows["settlement_date"].to_numpy().astype("datetime64[D]"))
        F[j, rows["_c"].to_numpy()] = rows["quantity"].to_numpy().astype(np.float32)
        return {
            "F": F,
            "srow": np.searchsorted(dates, allsd).astype(np.int64),
            "krow": np.searchsorted(dates, allkn).astype(np.int64),
        }

    return c.get("r2sh60_tab", f)


def _fs60(p, c) -> np.ndarray:
    """(J, N) ``fs = F / sh`` on the settlement-date grid; ``sh`` = point-in-time market cap
    over the close of the session before the settlement date (NaN without one)."""

    def f():
        tab = _tab60(p, c)
        with np.errstate(invalid="ignore", divide="ignore"):
            sh = np.where(p.close > 0, c.fund("mcap") / p.close, np.nan)
        sh = np.where(sh > 0, sh, np.nan).astype(np.float32)
        r = tab["srow"] - 1
        shj = np.where((r >= 0)[:, None], sh[np.clip(r, 0, p.T - 1)], np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            return (tab["F"] / shj).astype(np.float32)

    return c.get("r2sh60_fs", f)


def _run60(b: np.ndarray) -> np.ndarray:
    """Longest run of consecutive True rows per column of a (W, N) boolean."""
    cur = np.zeros(b.shape[1], dtype=np.int32)
    best = np.zeros(b.shape[1], dtype=np.int32)
    for row in b:
        cur = np.where(row, cur + 1, 0)
        best = np.maximum(best, cur)
    return best


def _stat60(p, c, kind: str, w: int = 42, cth: float = _C60) -> np.ndarray:
    """(T, N) fails statistic ``kind`` over the ``w`` latest settlement dates visible at t
    (session rows; NaN where the window has fewer than 0.7 w non-NaN dates or the newest
    visible date is more than 60 sessions old). ``kind``: ``main`` fd + 0.5 1(fend >= c),
    ``fd`` the share of dates with fs >= c, ``fend`` 1(fend >= c), ``fm`` mean, ``med``
    median, ``fx`` maximum of fs, ``spike`` fm - med, ``run`` the longest run of consecutive
    dates with fs >= c."""

    def f():
        tab, fs = _tab60(p, c), _fs60(p, c)
        krow = np.maximum.accumulate(tab["krow"])  # visible once every earlier date is
        srow = tab["srow"]
        rows = np.arange(p.T)
        v = np.searchsorted(krow, rows, side="right") - 1
        out = np.full((p.T, p.N), np.nan, dtype=np.float32)
        ok_t = (v >= w - 1) & (rows - srow[np.maximum(v, 0)] <= 60)
        need = int(np.ceil(0.7 * w))
        for u in np.unique(v[ok_t]):
            win = fs[u - w + 1 : u + 1]
            fin = np.isfinite(win)
            n = fin.sum(axis=0)
            with np.errstate(invalid="ignore"):
                hit = fin & (win >= cth)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                if kind in ("main", "fd"):
                    x = hit.sum(axis=0) / np.maximum(n, 1)
                    if kind == "main":
                        x = x + 0.5 * hit[-1]
                elif kind == "fend":
                    x = hit[-1].astype(np.float32)
                elif kind == "fm":
                    x = np.nanmean(win, axis=0)
                elif kind == "med":
                    x = np.nanmedian(win, axis=0)
                elif kind == "fx":
                    x = np.nanmax(win, axis=0)
                elif kind == "spike":
                    x = np.nanmean(win, axis=0) - np.nanmedian(win, axis=0)
                elif kind == "run":
                    x = _run60(hit).astype(np.float32)
                else:
                    raise ValueError(kind)
            out[ok_t & (v == u)] = np.where(n >= need, x, np.nan)
        return out

    return c.get(f"r2sh60_{kind}_{w}_{cth:g}", f)


def _sh60_alpha(kind: str = "main", w: int = 42, cth: float = _C60):
    def fn(p, c):
        return -_stat60(p, c, kind, w, cth)

    return fn


# SH60, first batch (planned before any result): the catalogue's construction, its threshold
# and window variants, and the two other persistence readings it lists (the median of fs and
# the longest run)

_sh60("", "the catalogue's construction (expected strongest: 42 dates at 0.05%)")(_sh60_alpha())
_sh60("__bp1", "threshold c = 0.01% of shares (catalogue variant)")(_sh60_alpha("main", 42, 1e-4))
_sh60("__bp20", "threshold c = 0.2% of shares (catalogue variant)")(_sh60_alpha("main", 42, 2e-3))
_sh60("__n10", "W = 10 settlement dates, about the latest file (catalogue variant)",
      horizon="1-4w")(_sh60_alpha("main", 10))  # fmt: skip
_sh60("__n21", "W = 21 settlement dates (catalogue variant)")(_sh60_alpha("main", 21))
_sh60("__n63", "W = 63 settlement dates (catalogue variant)")(_sh60_alpha("main", 63))
_sh60("__fd", "fd_42(0.05%) alone, without the newest-date term")(_sh60_alpha("fd"))
_sh60("__med", "raw = -median of fs over the 42 dates (catalogue variant: it ignores spikes "
      "too)")(_sh60_alpha("med"))  # fmt: skip
_sh60("__run", "raw = -the longest run of consecutive dates with fs >= 0.05% in the 42 "
      "(catalogue variant)")(_sh60_alpha("run"))  # fmt: skip


# SH60, second batch (planned before any result): the catalogue's doubt test (the spike part
# against the persistence), the level forms the day count competes with, the old file-mean
# measure, and the persistence among failers only and net of the level

_sh60("__spike_ctrl", "Control (the catalogue's doubt test): raw = -(fm_42 - the median of fs "
      "over the 42 dates), the spike part")(_sh60_alpha("spike"))  # fmt: skip
_sh60("__fm_ctrl", "Control: raw = -fm_42, the mean of fs over the 42 dates (the level, "
      "spikes included)")(_sh60_alpha("fm"))  # fmt: skip
_sh60("__fx_ctrl", "Control: raw = -the largest fs over the 42 dates (the spike's size)")(
    _sh60_alpha("fx")
)
_sh60("__fm10_ctrl", "Control: raw = -fm_10, the mean of fs over the 10 latest dates (about "
      "the latest file: dx_ftd_constraint's measure, on the shares at each date)",
      horizon="1-4w")(_sh60_alpha("fm", 10))  # fmt: skip


@_sh60("__among", "traded among names with at least one date at fs >= 0.05% in the 42 only "
       "(gated): persistent against occasional failers", gated=True)  # fmt: skip
def _sh60_among(p, c):
    x = _stat60(p, c, "main")
    with np.errstate(invalid="ignore"):
        return ops.gate(-x, x > 0, hold=5)


@_sh60("__xlvl", "raw = -(the catalogue's score residual, cross-sectional OLS among members, "
       "inputs winsorised, on ln(fm_42 + 0.001%)): the day count net of the fails level")  # fmt: skip
def _sh60_xlvl(p, c):
    def f():
        lv = np.log(_stat60(p, c, "fm") + np.float32(1e-5)).astype(np.float32)
        return _resid(p, c, _stat60(p, c, "main"), [lv])

    return -c.get("r2sh60_xlvl", f)


# SH60, third batch (planned before any result): where the catalogue predicts it is stronger
# (half S, volatile names, from 2018 high short interest) and the shape


def _hivol60(p, c, high: bool) -> np.ndarray:
    s = ops.delay(c.vol63, 1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(np.where(p.member, s, np.nan), axis=1, keepdims=True)
    with np.errstate(invalid="ignore"):
        return (s >= med) if high else (s < med)


def _hisir60(p, c) -> np.ndarray:
    """Members whose short interest over shares (latest FINRA report known at t; shares from
    the close of t-1) is at or above the day's median; False where unknown (before 2018)."""

    def f():
        from veyra.research.alphas.dx.fl_short import short_interest

        with np.errstate(invalid="ignore", divide="ignore"):
            sh = ops.delay(np.where(p.close > 0, c.fund("mcap") / p.close, np.nan), 1)
            sir = np.where(sh > 0, short_interest(p, c) / sh, np.nan)
        sir = np.where(p.member, sir, np.nan)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(sir, axis=1, keepdims=True)
        with np.errstate(invalid="ignore"):
            return (sir >= med).astype(np.float32)

    return c.get("r2sh60_hisir", f) > 0


@_sh60("__small", "traded in the less liquid half only (63-session dollar volume through t-1; "
       "catalogue: stronger in half S)", gated=True)  # fmt: skip
def _sh60_small(p, c):
    return ops.gate(-_stat60(p, c, "main"), _half(p, c, True), hold=5)


@_sh60("__large", "traded in the more liquid half only (mirror)", gated=True)
def _sh60_large(p, c):
    return ops.gate(-_stat60(p, c, "main"), _half(p, c, False), hold=5)


@_sh60("__hivol", "traded among names with above-median 63-session volatility (through t-1) "
       "only (catalogue: stronger among volatile names)", gated=True)  # fmt: skip
def _sh60_hivol(p, c):
    return ops.gate(-_stat60(p, c, "main"), _hivol60(p, c, True), hold=5)


@_sh60("__lovol", "traded among names with below-median volatility only (mirror)", gated=True)
def _sh60_lovol(p, c):
    return ops.gate(-_stat60(p, c, "main"), _hivol60(p, c, False), hold=5)


@_sh60("__hisir", "traded among names with short interest over shares at or above the day's "
       "median only (latest FINRA report known at t; 2018 on, no position before; catalogue: "
       "stronger where sir is high)", gated=True)  # fmt: skip
def _sh60_hisir(p, c):
    x = ops.gate(-_stat60(p, c, "main"), _hisir60(p, c), hold=5)
    live = np.isfinite(x).any(axis=1, keepdims=True)
    return np.where(live, x, np.nan)


_sh60("__z", "z transform (more persistent fails weigh more)", transform="z")(_sh60_alpha())


# SH60, fourth batch (after the first three: every form earns 0.1-0.35 at h0 and twice that
# smoothed; the 63-date window beats 42 and 10, and 0.01% beats 0.05% and 0.2%. A scratch
# sort on ex shows why: the forward 63-session industry-relative return falls steeply with
# fd_42 (about +0.4% for names without fails, -0.3% for fd up to 0.1, -2% to -12% for fd
# above 0.1), but 95% of the failers sit in the flat first bucket, and the rank transform
# gives the tail no more weight than them. Longer windows, the z transform and tail-only
# books)

_sh60("__n126", "W = 126 settlement dates (window curve past the catalogue's)")(
    _sh60_alpha("main", 126)
)
_sh60("__n252", "W = 252 settlement dates (window curve)")(_sh60_alpha("main", 252))
_sh60("__bp1_z", "threshold c = 0.01%, z transform", transform="z")(_sh60_alpha("main", 42, 1e-4))
_sh60("__n63_z", "W = 63 dates, z transform", transform="z")(_sh60_alpha("main", 63))
_sh60("__n126_z", "W = 126 dates, z transform", transform="z")(_sh60_alpha("main", 126))
_sh60("__spike_z_ctrl", "Control (the doubt test in the z shape): raw = -(fm_42 - median), "
      "z transform", transform="z")(_sh60_alpha("spike"))  # fmt: skip
_sh60("__fm_z_ctrl", "Control: raw = -fm_42, z transform", transform="z")(_sh60_alpha("fm"))


def _tail60(p, c, lo: float, w: int = 42, graded: bool = True) -> np.ndarray:
    x = _stat60(p, c, "fd", w)
    with np.errstate(invalid="ignore"):
        hit = x >= lo
    return np.where(hit, -(x if graded else 1.0), np.where(np.isfinite(x), 0.0, np.nan)).astype(
        np.float32
    )


_sh60("__tail10_z", "tail book: raw = -fd_42 where fd_42 >= 0.1, else 0; z transform",
      transform="z")(lambda p, c: _tail60(p, c, 0.1))  # fmt: skip
_sh60("__tail25_z", "tail book: raw = -fd_42 where fd_42 >= 0.25, else 0; z transform",
      transform="z")(lambda p, c: _tail60(p, c, 0.25))  # fmt: skip
_sh60("__tail25", "tail flag: raw = -1 where fd_42 >= 0.25, else 0 (rank: two groups)")(
    lambda p, c: _tail60(p, c, 0.25, graded=False)
)


# SH60, fourth batch, continued (after the third: the less liquid half earns 0.64 at h0 and
# the more liquid half -0.37; the z transform lifts the whole book from 0.19 to 0.43): the
# z shape and the longer window in the less liquid half (subset chosen after the split)


@_sh60("__small_z", "the less liquid half only (gated), z transform", gated=True, transform="z")
def _sh60_small_z(p, c):
    return ops.gate(-_stat60(p, c, "main"), _half(p, c, True), hold=5)


@_sh60("__n126_small", "W = 126 dates, the less liquid half only (gated)", gated=True)
def _sh60_n126_small(p, c):
    return ops.gate(-_stat60(p, c, "main", 126), _half(p, c, True), hold=5)


# SH60, fifth batch (after the fourth: the z transform lifts every window (42: 0.43, 63:
# 0.53, 126: 0.65) and the less liquid half (0.85); a tail flag at fd >= 0.25 earns 0.58; a
# scratch double sort on ex finds persistence monotone within every spike bucket and the
# spike part flat within persistence buckets, and the effect only among volatile names):
# the z shape at the longer windows and in the subsets


def _gz60(w: int, mask: str):
    def fn(p, c):
        m = {"small": lambda: _half(p, c, True), "large": lambda: _half(p, c, False),
             "hivol": lambda: _hivol60(p, c, True)}[mask]()  # fmt: skip
        return ops.gate(-_stat60(p, c, "main", w), m, hold=5)

    return fn


_sh60("__n252_z", "W = 252 dates, z transform", transform="z")(_sh60_alpha("main", 252))
_sh60("__n126_small_z", "W = 126 dates, the less liquid half only (gated), z transform",
      gated=True, transform="z")(_gz60(126, "small"))  # fmt: skip
_sh60("__n252_small_z", "W = 252 dates, the less liquid half only (gated), z transform",
      gated=True, transform="z")(_gz60(252, "small"))  # fmt: skip
_sh60("__n126_large_z", "W = 126 dates, the more liquid half only (gated), z transform "
      "(mirror)", gated=True, transform="z")(_gz60(126, "large"))  # fmt: skip
_sh60("__hivol_z", "names with above-median volatility only (gated), z transform", gated=True,
      transform="z")(_gz60(42, "hivol"))  # fmt: skip
_sh60("__n126_hivol_z", "W = 126 dates, names with above-median volatility only (gated), z "
      "transform", gated=True, transform="z")(_gz60(126, "hivol"))  # fmt: skip


# SH60, sixth batch (after the fifth: W = 126 in the less liquid half with the z transform
# earns 1.14 at h0 (252: 1.06; 42: 0.85); the more liquid half is flat at 126 too (0.12); the
# volatile half earns 0.70): the plateau of that form (window 63, threshold 0.01%), the doubt
# test at its form, and the short-interest subset in the z shape


def _gzk60(kind: str, w: int, cth: float, mask: str):
    def fn(p, c):
        m = _hisir60(p, c) if mask == "hisir" else _half(p, c, True)
        x = ops.gate(-_stat60(p, c, kind, w, cth), m, hold=5)
        return np.where(np.isfinite(x).any(axis=1, keepdims=True), x, np.nan)

    return fn


_sh60("__n63_small_z", "W = 63 dates, the less liquid half only (gated), z transform",
      gated=True, transform="z")(_gzk60("main", 63, _C60, "small"))  # fmt: skip
_sh60("__n126_bp1_small_z", "W = 126 dates, c = 0.01%, the less liquid half only (gated), z "
      "transform", gated=True, transform="z")(_gzk60("main", 126, 1e-4, "small"))  # fmt: skip
_sh60("__n126_small_spike_z_ctrl", "Control (the doubt test at the best form): raw = -(fm_126 "
      "- the median of fs over the 126 dates), the less liquid half only (gated), z transform",
      gated=True, transform="z")(_gzk60("spike", 126, _C60, "small"))  # fmt: skip
_sh60("__n126_hisir_z", "W = 126 dates, names with short interest over shares at or above the "
      "day's median only (gated; 2018 on), z transform", gated=True,
      transform="z")(_gzk60("main", 126, _C60, "hisir"))  # fmt: skip


# --------------------------------------------------------------------------- SH77
#
# SH77 ``short_constraint_index``: we have no borrow fees; several weak signs of a tight
# lending market, combined, should mark the stocks where pessimists are shut out and the
# price is too high (Miller). ``CI`` = the mean of the available components, each as ``xz``
# (cross-sectional z among members, winsorised at the 1st/99th percentiles, clipped to +-3):
#   1. ``fd_42(0.05%)``: persistent fails (SH60's statistic);
#   2. ``ln(fm_126 + 0.001%)``: the level of fails over about six months;
#   3. ``1(frun_42 >= 5)``: rebuilt Reg SHO threshold status (SH61: a run of at least five
#      consecutive visible settlement dates with ``F >= 10,000`` shares and ``fs >= 0.5%``);
#   4. ``max(-M_21(a), 0) * 1(fd_42 > 0)``: shorting fell while fails were present (the
#      borrow ran out); ``a`` the abnormal short ratio of SH12 (FINRA files through t-1);
#   5. ``1(fewer than 252 sessions since the first bar)``: a young stock, little to lend;
#   6. from 2018, ``ln(sir + 0.001)``: short interest over shares (latest FINRA report known at
#      t, carried at most 25 sessions; shares from the close of t-1), capped at 1.
# ``raw = -CI``. Report: docs/alpha_research/reports/short_selling/SH77.md.
#
# Reusable helpers (SH76, SHC1, SH79, SH80): ``constraint_index(p, c, which)`` returns the
# (T, N) CI panel on session rows (higher = harder to short); ``which="fails"`` is the
# fails-only version (components 1-3, one definition for 2012-2023); ``ci_component(p, c, k)``
# returns component k (1-6) raw and ``ci_xz(p, c, k)`` its xz.
#
# Timing (decision 15): every component is dated at its public availability. The fails
# statistics use only settlement dates whose SEC file is known at t (SH60's ``_tab60`` /
# ``_stat60``: rule-dated ``known`` before December 2020, the posting time after); ``a`` is
# built on FINRA files through t-1 (the as-of row delayed one session); short interest is used
# from its ``known`` session (the session after FINRA's publication); the first-bar age reads
# bars through t-1. Binary components (3, 5) are z-scored without winsorising: a flag held by
# fewer than 1% of members would otherwise be clipped to 0 everywhere. A name has a CI only
# where its fails statistic ``fd_42`` exists (shares outstanding known). Look-back: at most
# 126 visible settlement dates plus the publication lag (about 190 sessions); the young flag
# reads bars back to t-1,008.

_N77 = "r2_sh77_short_constraint_index"
_DESC77 = (
    "SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) "
    "persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold "
    "status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock "
    "flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC "
    "fails files and FINRA short interest used from their known session"
)
_CI_BINARY = (3, 5, 7, 8)
_CI_SETS = {"all": (1, 2, 3, 4, 5, 6), "fails": (1, 2, 3), "nosir": (1, 2, 3, 4, 5)}


def _sh77(suffix: str, desc: str, horizon: str = "1-3m", **kw):
    return alpha(f"{_N77}{suffix}", FAMILY, "SH77", f"{_DESC77}; {desc}", horizon=horizon, **kw)


def _frun77(p, c, w: int = 42, fmin: float = 1e4, cth: float = 5e-3) -> np.ndarray:
    """(T, N) ``frun_w``: the longest run of consecutive settlement dates, among the ``w``
    latest visible at t, with ``F >= fmin`` shares and ``fs >= cth`` (SH61's Reg SHO
    threshold condition). Same window and NaN rules as SH60's ``_stat60``."""

    def f():
        tab, fs = _tab60(p, c), _fs60(p, c)
        krow = np.maximum.accumulate(tab["krow"])
        srow = tab["srow"]
        rows = np.arange(p.T)
        v = np.searchsorted(krow, rows, side="right") - 1
        out = np.full((p.T, p.N), np.nan, dtype=np.float32)
        ok_t = (v >= w - 1) & (rows - srow[np.maximum(v, 0)] <= 60)
        need = int(np.ceil(0.7 * w))
        for u in np.unique(v[ok_t]):
            win, F = fs[u - w + 1 : u + 1], tab["F"][u - w + 1 : u + 1]
            fin = np.isfinite(win)
            with np.errstate(invalid="ignore"):
                F = np.nan_to_num(F, nan=0.0)
                hit = fin & (win >= cth) & (F >= fmin)  # noqa: SIM300
            x = _run60(hit).astype(np.float32)
            out[ok_t & (v == u)] = np.where(fin.sum(axis=0) >= need, x, np.nan)
        return out

    return c.get(f"r2sh77_frun_{w}_{fmin:g}_{cth:g}", f)


def _young77(p, c, age: int = 252) -> np.ndarray:
    """(T, N) 1 where the stock's first bar is fewer than ``age`` sessions before t (a bar at
    t-1 and none in rows t-1,007 .. t-age), 0 for other names with a bar at t-1, NaN without
    one. Rows before 1,008 sessions of panel exist are NaN."""

    def f():
        bar = np.isfinite(p.close) & (p.close > 0)
        cs = np.cumsum(bar, axis=0, dtype=np.int32)
        cs = np.vstack([np.zeros((1, p.N), np.int32), cs])  # cs[k] = bars in rows < k
        t = np.arange(p.T)
        lo, hi = np.clip(t - 1007, 0, None), np.clip(t - age + 1, 0, None)
        old = (cs[hi] - cs[lo]) > 0  # a bar in rows t-1007 .. t-age
        prev = ops.delay(bar.astype(np.float32), 1) > 0
        out = np.where(prev, (~old).astype(np.float32), np.nan).astype(np.float32)
        out[: min(1007, p.T)] = np.nan
        return out

    return c.get(f"r2sh77_young_{age}", f)


def _sir77(p, c) -> np.ndarray:
    """(T, N) ``sir``: latest FINRA short interest known at t (carried at most 25 sessions)
    over shares outstanding at the close of t-1, capped at 1 (NaN before 2018)."""

    def f():
        import polars as pl

        from veyra.research.alphas.dx.fl_short import SI_PATH, short_interest

        # a panel whose ids match no report (the leak checks' synthetic one) has no short
        # interest: skip the dx loader, which would write its disk cache
        n = "fl_si" in c.cached_keys() or (
            pl.scan_parquet(SI_PATH).filter(pl.col("security_id").is_in(list(p.ids)))
            .select(pl.len()).collect().item())  # fmt: skip
        if not n:
            return np.full((p.T, p.N), np.nan, dtype=np.float32)
        sh = _shares4(p, c)
        with np.errstate(invalid="ignore", divide="ignore"):
            s = np.where(sh > 0, short_interest(p, c) / sh, np.nan)
        return np.minimum(s, 1.0).astype(np.float32)

    return c.get("r2sh77_sir", f)


def ci_component(p, c, k: int, w_fd: int = 42) -> np.ndarray:
    """(T, N) raw component ``k`` of SH77's constraint index on session rows (higher = harder
    to short): 1-6 the catalogue's (see the SH77 header); two broader flags added after the
    first results: 7 = young under 504 sessions since the first bar (the universe admits few
    names under 252), 8 = the near-threshold flag ``1(frun_42 >= 5)`` at ``fs >= 0.25%``
    (SH61's variant). ``w_fd`` sets the window of the fails day count in components 1 and 4
    (42 in the catalogue)."""

    def f():
        if k == 1:
            return _stat60(p, c, "fd", w_fd)
        if k == 2:
            return np.log(_stat60(p, c, "fm", 126) + np.float32(1e-5)).astype(np.float32)
        if k == 3:
            r = _frun77(p, c, 42)
            with np.errstate(invalid="ignore"):
                return np.where(np.isfinite(r), (r >= 5).astype(np.float32), np.nan)
        if k == 4:
            ma = _lagged(_A12(p, c, 21))  # M_21(a) over FINRA files through t-1
            fd = _stat60(p, c, "fd", w_fd)
            with np.errstate(invalid="ignore"):
                x = np.maximum(-ma, 0) * (fd > 0)
            return np.where(np.isfinite(fd), np.nan_to_num(x, nan=0.0), np.nan).astype(np.float32)
        if k == 5:
            return _young77(p, c)
        if k == 6:
            with np.errstate(invalid="ignore", divide="ignore"):
                return np.log(_sir77(p, c) + np.float32(1e-3)).astype(np.float32)
        if k == 7:
            return _young77(p, c, 504)
        if k == 8:
            r = _frun77(p, c, 42, 1e4, 2.5e-3)
            with np.errstate(invalid="ignore"):
                return np.where(np.isfinite(r), (r >= 5).astype(np.float32), np.nan)
        raise ValueError(k)

    return c.get(f"r2sh77_comp{k}_{w_fd if k in (1, 4) else 42}", f)


def _xz77(p, x: np.ndarray, binary: bool) -> np.ndarray:
    """``xz``: cross-sectional z among members, winsorised at the 1st/99th percentiles (not
    for binary flags), clipped to +-3; NaN on rows where the component does not vary."""
    m = p.member
    xw = x if binary else ops.cs_winsorize(x, 0.01, m)
    return ops.cs_zscore(xw, m, clip=3.0)


def ci_xz(p, c, k: int, w_fd: int = 42) -> np.ndarray:
    """(T, N) ``xz`` of component ``k`` (see ``ci_component``)."""
    return c.get(f"r2sh77_xz{k}_{w_fd if k in (1, 4) else 42}",
                 lambda: _xz77(p, ci_component(p, c, k, w_fd), k in _CI_BINARY))  # fmt: skip


def constraint_index(p, c, which: str = "all", w_fd: int = 42) -> np.ndarray:
    """SH77's short-constraint index ``CI`` (T, N) on session rows, known at t (higher =
    harder to short): the mean of the available ``xz`` components. ``which``: ``"all"`` the
    catalogue's six (short interest from 2018), ``"fails"`` components 1-3 (fails only, one
    definition for 2012-2023), ``"nosir"`` 1-5, or a tuple of component numbers. NaN where
    the name's fails day count ``fd`` is missing. Use ``xr(CI)`` (``ops.cs_rank``) for SHC1's
    gate. ``w_fd``: window of the fails day count (42 in the catalogue)."""
    ks = _CI_SETS[which] if isinstance(which, str) else tuple(which)
    tag = which if isinstance(which, str) else "_".join(map(str, ks))

    def f():
        s = np.zeros((p.T, p.N), dtype=np.float32)
        n = np.zeros((p.T, p.N), dtype=np.float32)
        for k in ks:
            z = ci_xz(p, c, k, w_fd)
            ok = np.isfinite(z)
            s += np.where(ok, z, 0)
            n += ok
        with np.errstate(invalid="ignore", divide="ignore"):
            ci = np.where(n > 0, s / n, np.nan)
        return np.where(np.isfinite(ci_component(p, c, 1, w_fd)), ci, np.nan).astype(np.float32)

    return c.get(f"r2sh77_ci_{tag}_{w_fd}", f)


def _sh77_ci(which="all", w_fd: int = 42):
    def fn(p, c):
        return -constraint_index(p, c, which, w_fd)

    return fn


def _sh77_one(k: int):
    def fn(p, c):
        return -ci_xz(p, c, k)

    return fn


# SH77, first batch (planned before any result): the catalogue's index, the fails-only and
# no-short-interest versions, and the doubt test (each component alone)

_sh77("", "the catalogue's index (all six components where available), rank")(_sh77_ci())
_sh77("__fails", "fails only (components 1-3), one definition for 2012-2023")(_sh77_ci("fails"))
_sh77("__nosir", "components 1-5 (no short interest), one definition for 2012-2023")(
    _sh77_ci("nosir")
)
_sh77("__c1_fd", "component 1 alone: -xz(fd_42(0.05%)), persistent fails (doubt test)")(
    _sh77_one(1)
)
_sh77("__c2_fm", "component 2 alone: -xz(ln(fm_126 + 0.001%)), the fails level (doubt test)")(
    _sh77_one(2)
)
_sh77("__c3_thr", "component 3 alone: -xz(1(frun_42 >= 5)), rebuilt threshold status (doubt "
      "test; rank: two groups)")(_sh77_one(3))  # fmt: skip
_sh77("__c4_dry", "component 4 alone: -xz(max(-M_21(a), 0) * 1(fd_42 > 0)), shorting fell "
      "while fails were present (doubt test)")(_sh77_one(4))  # fmt: skip
_sh77("__c5_young", "component 5 alone: -xz(young-stock flag, < 252 sessions since the first "
      "bar) (doubt test; rank: two groups)")(_sh77_one(5))  # fmt: skip
_sh77("__c6_sir", "component 6 alone: -xz(ln(sir + 0.001)), short interest over shares (2018 "
      "on; doubt test)")(_sh77_one(6))  # fmt: skip


def _pcw77(p, c, ks: tuple, L: int = 504, step: int = 21) -> np.ndarray:
    """(T, len(ks)) weights of the first principal component of the components' xz (their
    pooled correlation over member cells of the trailing ``L`` sessions, rows t-L .. t-1,
    every 3rd row), refitted every ``step`` sessions; sign set so the weights sum to more
    than 0; a component finite on under 20% of the window's cells gets weight 0. NaN rows
    until a full window exists."""

    def f():
        Z = [ci_xz(p, c, k) for k in ks]
        W = np.full((p.T, len(ks)), np.nan, dtype=np.float64)
        m = p.member
        for r in range(L, p.T, step):
            rr = np.arange(r - L, r, 3)
            zs = [np.where(m[rr], z[rr], np.nan).astype(np.float64).ravel() for z in Z]
            base = np.isfinite(zs[0]) if zs else None
            fin = [np.isfinite(z) for z in zs]
            use = [i for i in range(len(ks)) if fin[i].sum() >= 0.2 * base.sum() and base.sum() > 0]
            if len(use) < 2:
                continue
            C = np.eye(len(use))
            for a_, i in enumerate(use):
                for b_, j in enumerate(use[a_ + 1 :], a_ + 1):
                    both = fin[i] & fin[j]
                    zi, zj = zs[i][both], zs[j][both]
                    den = np.sqrt((zi * zi).mean() * (zj * zj).mean())
                    C[a_, b_] = C[b_, a_] = (zi * zj).mean() / den if den > 0 else 0.0
            ev, vec = np.linalg.eigh(C)
            v = vec[:, -1] * (1 if vec[:, -1].sum() > 0 else -1)
            wr = np.zeros(len(ks))
            wr[use] = v
            W[r : r + step] = wr
        return W

    key = "_".join(map(str, ks))
    return c.get(f"r2sh77_pcw_{key}_{L}", f, double=True)


def constraint_index_pc(p, c, which: str = "all") -> np.ndarray:
    """``CI`` with first-principal-component weights (trailing 504 sessions) in place of the
    equal mean: sum of w_k xz_k over the finite components / the sum of their |w_k|."""
    ks = _CI_SETS[which]

    def f():
        W = _pcw77(p, c, ks)
        s = np.zeros((p.T, p.N), dtype=np.float32)
        n = np.zeros((p.T, p.N), dtype=np.float32)
        for i, k in enumerate(ks):
            z = ci_xz(p, c, k)
            w = W[:, i : i + 1].astype(np.float32)
            ok = np.isfinite(z) & np.isfinite(w) & (w != 0)
            s += np.where(ok, z * w, 0)
            n += np.where(ok, np.abs(w), 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            ci = np.where(n > 0, s / n, np.nan)
        return np.where(np.isfinite(ci_component(p, c, 1)), ci, np.nan).astype(np.float32)

    return c.get(f"r2sh77_cipc_{which}", f)


_sh77("__pc", "weights from the first principal component of the components over the "
      "trailing 504 sessions (refitted every 21), in place of the equal mean")(
    lambda p, c: -constraint_index_pc(p, c, "all")
)  # fmt: skip


# SH77, second batch (planned before any result): the shape (SH60 found the information in
# the tail, which the rank transform hides), the predicted subset (half S) and its mirror,
# and SH60's longer persistence window (126 dates) in components 1 and 4


def _g77(which="all", w_fd: int = 42, mask: str = "small"):
    def fn(p, c):
        return ops.gate(-constraint_index(p, c, which, w_fd), _half(p, c, mask == "small"),
                        hold=5)  # fmt: skip

    return fn


_sh77("__z", "the catalogue's index, z transform (the most constrained weigh more)",
      transform="z")(_sh77_ci())  # fmt: skip
_sh77("__fails_z", "fails only (components 1-3), z transform", transform="z")(_sh77_ci("fails"))
_sh77("__small", "the catalogue's index, the less liquid half only (63-session dollar volume "
      "through t-1; gated; catalogue: stronger in half S)", gated=True)(_g77())  # fmt: skip
_sh77("__small_z", "the catalogue's index, the less liquid half only (gated), z transform",
      gated=True, transform="z")(_g77())  # fmt: skip
_sh77("__large_z", "the catalogue's index, the more liquid half only (gated), z transform "
      "(mirror)", gated=True, transform="z")(_g77(mask="large"))  # fmt: skip
_sh77("__fails_small_z", "fails only (components 1-3), the less liquid half only (gated), z "
      "transform", gated=True, transform="z")(_g77("fails"))  # fmt: skip
_sh77("__n126", "components 1 and 4 on fd_126 (the day count over 126 dates, SH60's best "
      "window) in place of fd_42")(_sh77_ci("all", 126))  # fmt: skip
_sh77("__n126_small_z", "fd_126 in components 1 and 4, the less liquid half only (gated), z "
      "transform", gated=True, transform="z")(_g77("all", 126))  # fmt: skip


# SH77, third batch (after the first two and a scratch sort on ex: the forward 63-session
# industry-relative return is flat over CI's lowest nine deciles and falls only in the top
# one (-2.3%, -3.2% in half S); the rebuilt threshold flag alone earns the most at h0 but
# marks a median 3 names a day (-9% over 63 sessions); the young flag is empty on most days
# because the universe needs about a year of history (a median 0 young members, 63 under 504
# sessions); short interest sorts the right way (top decile -1.6%) but loses money as a
# styled book over 2018-2021): a tail book on CI, broader versions of the two flags, and the
# index with them


def _tail77(p, c, which="all", top: float = 0.1) -> np.ndarray:
    """-1 for members in the top ``top`` share of CI that day (cross-sectional rank among
    members with a CI), 0 for the other members with a CI."""
    ci = constraint_index(p, c, which)
    r = ops.cs_rank(ci, p.member)
    with np.errstate(invalid="ignore"):
        return np.where(np.isfinite(r), -(r >= 0.5 - top).astype(np.float32), np.nan)


_sh77("__top10", "tail book: -1 for the top tenth of CI each day, 0 for the rest (rank: two "
      "groups)")(lambda p, c: _tail77(p, c, "all", 0.1))  # fmt: skip
_sh77("__top5", "tail book: -1 for the top twentieth of CI each day, 0 for the rest")(
    lambda p, c: _tail77(p, c, "all", 0.05)
)
_sh77("__c7_young2", "young flag under 504 sessions since the first bar alone (the universe "
      "admits few names under 252; rank: two groups)")(_sh77_one(7))  # fmt: skip
_sh77("__c8_near", "near-threshold flag alone: -1(frun_42 >= 5) at fs >= 0.25% of shares and "
      "F >= 10,000 (SH61's variant; rank: two groups)")(_sh77_one(8))  # fmt: skip
_sh77("__broad", "the index with the broader flags: components 1, 2, 4, 6, the near-threshold "
      "flag (8) and the young flag under 504 sessions (7)")(_sh77_ci((1, 2, 4, 6, 7, 8)))  # fmt: skip


# the same form for the components, so the composite can be judged against its parts


def _g77one(k: int):
    def fn(p, c):
        return ops.gate(-ci_xz(p, c, k), _half(p, c, True), hold=5)

    return fn


_sh77("__c2_small_z", "component 2 alone (-xz(ln(fm_126 + 0.001%))), the less liquid half "
      "only (gated), z transform", gated=True, transform="z")(_g77one(2))  # fmt: skip
_sh77("__c3_small", "component 3 alone (rebuilt threshold flag), the less liquid half only "
      "(gated; rank: two groups)", gated=True)(_g77one(3))  # fmt: skip
_sh77("__c4_small_z", "component 4 alone (shorting fell while fails were present), the less "
      "liquid half only (gated), z transform", gated=True, transform="z")(_g77one(4))  # fmt: skip


# SH77, fourth batch (after the third: in the less liquid half with the z transform the
# fails level alone (component 2, 0.90) matches the fails-only index (0.88) and beats the
# catalogue's index (0.75); the young flags and short interest lose money as books, against
# their sorts; the dry-up component earns only when smoothed; the threshold flags are strong
# but hold a median 3 names a day): the fails-only index on SH60's longer persistence window

_sh77("__fails_n126", "fails only (components 1-3), fd_126 in component 1, rank")(
    _sh77_ci("fails", 126)
)
_sh77("__fails_n126_z", "fails only (components 1-3), fd_126 in component 1, z transform",
      transform="z")(_sh77_ci("fails", 126))  # fmt: skip
_sh77("__fails_n126_small_z", "fails only (components 1-3), fd_126 in component 1, the less "
      "liquid half only (gated), z transform", gated=True,
      transform="z")(_g77("fails", 126))  # fmt: skip


# --------------------------------------------------------------------------- SH76
# SH76 ``constraint_x_disagreement``: a short-sale constraint only causes overpricing when
# investors disagree; then the price is set by the optimists (Miller 1977; Boehme, Danielsen
# & Sorescu 2006). Either condition alone should do little. Disagreement
# ``DIS = xr(xz(ln M_63(to)) + xz(sd_63(a)))``: high turnover (``to = V / sh``) and short
# sellers whose activity swings (``a`` the abnormal short ratio of SH12);
# ``raw = -max(xr(CI), 0) * max(DIS, 0)``, ``CI`` SH77's constraint index (``"all"``, the
# catalogue's six components, is the planned form; the fails-only index over 126 dates, SH77's
# main, is a variant). Report: docs/alpha_research/reports/short_selling/SH76.md.
#
# Timing: ``to`` and ``a`` are built on the trade-date (as-of) row d from the full bar and
# FINRA file of d, over the catalogue's valid days, then delayed one row, so the score of t
# reads bars and FINRA files through t-1; shares are SH4's (market cap over close, known at
# d). ``CI`` is known at t (SH77). Look-back: 63 sessions for ``to``; 63 + 63 for ``sd(a)``;
# CI about 190 sessions.

_N76 = "r2_sh76_constraint_x_disagreement"
_DESC76 = (
    "SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln "
    "M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and "
    "bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * "
    "max(DIS, 0)"
)


def _sh76(suffix: str, desc: str, horizon: str = "1-3m", **kw):
    return alpha(f"{_N76}{suffix}", FAMILY, "SH76", f"{_DESC76}; {desc}", horizon=horizon, **kw)


def _to76(p, c) -> np.ndarray:
    """(T, N) ``ln M_63(to)`` on the known row t: turnover ``V / sh`` over the 63 sessions
    through t-1 (catalogue's valid days, at least 42)."""

    def f():
        ok = _valid(p, c)
        sh = _shares4(p, c)
        with np.errstate(invalid="ignore", divide="ignore"):
            to = np.where(ok & (sh > 0), p.volume / sh, np.nan).astype(np.float32)
            m = ops.ts_mean(to, 63, 42)
            return _lagged(np.where(m > 0, np.log(m), np.nan).astype(np.float32))

    return c.get("r2sh76_lnto63", f)


def _sda76(p, c) -> np.ndarray:
    """(T, N) standard deviation of ``a`` over the 63 sessions through t-1 (at least 42)."""
    return c.get("r2sh76_sda63", lambda: _lagged(ops.ts_std(_abn(p, c), 63, 42)))


def dis76(p, c, which: str = "both") -> np.ndarray:
    """(T, N) ``DIS`` on the known row t, ``xr`` in [-0.5, 0.5] among members: ``"both"`` the
    catalogue's (turnover and the swing of short activity), ``"to"`` turnover only, ``"sda"``
    the swing only. NaN where a part is missing."""

    def f():
        parts = {"to": (_to76,), "sda": (_sda76,), "both": (_to76, _sda76)}[which]
        s = None
        for g in parts:
            z = _xz77(p, g(p, c), False)
            s = z if s is None else s + z
        return ops.cs_rank(s, p.member)

    return c.get(f"r2sh76_dis_{which}", f)


def _cir76(p, c, ci="all", w_fd: int = 42) -> np.ndarray:
    """(T, N) ``xr(CI)`` among members."""
    tag = ci if isinstance(ci, str) else "_".join(map(str, ci))
    return c.get(f"r2sh76_cir_{tag}_{w_fd}",
                 lambda: ops.cs_rank(constraint_index(p, c, ci, w_fd), p.member))  # fmt: skip


def _prod76(p, c, ci="all", w_fd: int = 42, dis: str = "both", kind: str = "prod",
            lo: float = 0.0) -> np.ndarray:  # fmt: skip
    """``-max(xr(CI) - lo, 0) * max(DIS, 0)`` (``kind="prod"``) or the minimum of the two
    hinges (``"min"``)."""
    a = np.maximum(_cir76(p, c, ci, w_fd) - np.float32(lo), 0)
    b = np.maximum(dis76(p, c, dis), 0)
    return -(a * b) if kind == "prod" else -np.minimum(a, b)


def _sh76_alpha(**kw):
    def fn(p, c):
        return _prod76(p, c, **kw)

    return fn


# SH76, first batch (planned before any result): the catalogue's product and its three
# variants, the pure interaction, and the doubt test's parts as books

_sh76("", "the catalogue's product, CI with all six components (fd_42), rank")(_sh76_alpha())
_sh76("__dto", "DIS from turnover only (catalogue variant)")(_sh76_alpha(dis="to"))
_sh76("__fails_n126", "CI = the fails-only index with the day count over 126 dates (SH77's "
      "main index; catalogue variant: CI from fails only)")(
    _sh76_alpha(ci="fails", w_fd=126)
)  # fmt: skip
_sh76("__min", "the minimum of the two hinges in place of the product (catalogue variant)")(
    _sh76_alpha(kind="min")
)


@_sh76("__xint", "the pure interaction: the product's cross-sectional residual (OLS among "
       "members, inputs winsorised) on xr(CI), DIS and their two hinges (doubt test)")  # fmt: skip
def _sh76_xint(p, c):
    ci, d = _cir76(p, c), dis76(p, c)
    xs = [ci, d, np.maximum(ci, 0), np.maximum(d, 0)]
    return _resid(p, c, _prod76(p, c), xs)


_sh76("__cihi_ctrl", "Control: -max(xr(CI), 0) alone (the constraint hinge, no DIS)")(
    lambda p, c: -np.maximum(_cir76(p, c), 0)
)
_sh76("__dishi_ctrl", "Control: -max(DIS, 0) alone (the disagreement hinge, no CI)")(
    lambda p, c: -np.maximum(dis76(p, c), 0)
)
_sh76("__dis_ctrl", "Control: -DIS alone (two-sided)")(lambda p, c: -dis76(p, c))
_sh76("__add_ctrl", "Control: the two hinges added, -(max(xr(CI), 0) + max(DIS, 0)) (the "
      "additive model the product must beat)")(
    lambda p, c: -(np.maximum(_cir76(p, c), 0) + np.maximum(dis76(p, c), 0))
)  # fmt: skip
_sh76("__to_ctrl", "Control: -ln M_63(V / sh) alone (plain turnover, through t-1)")(
    lambda p, c: -_to76(p, c)
)


def _vol76(p, c) -> np.ndarray:
    """(T, N) ``ln sigma_63``: log standard deviation of daily log returns over the 63 sessions
    through t-1 (at least 40; suspect bars dropped)."""

    def f():
        lr = np.where(p.suspect, np.nan, c.lr).astype(np.float32)
        s = ops.ts_std(lr, 63, 40)
        with np.errstate(invalid="ignore", divide="ignore"):
            return _lagged(np.where(s > 0, np.log(s), np.nan).astype(np.float32))

    return c.get("r2sh76_lnsig63", f)


_sh76("__vol_ctrl", "Control: -ln sigma_63 of log returns through t-1 (volatility alone; the "
      "styled version removes it, the plain one keeps it)")(lambda p, c: -_vol76(p, c))  # fmt: skip


# SH76, second batch (planned before any result, from SH60 / SH77: their information sat in
# the top of the constraint sort and in the less liquid half, and the z transform helped):
# the shape, the predicted subset, and the interaction read inside one corner at a time


def _g76(p, c, x: np.ndarray, mask: np.ndarray) -> np.ndarray:
    return ops.gate(x, mask, hold=5)


def _ge76(x: np.ndarray, v: float) -> np.ndarray:
    with np.errstate(invalid="ignore"):
        return x >= v


_sh76("__z", "the catalogue's product, z transform", transform="z")(_sh76_alpha())
_sh76("__small_z", "the catalogue's product, the less liquid half only (63-session dollar "
      "volume through t-1; gated), z transform", gated=True, transform="z")(
    lambda p, c: _g76(p, c, _prod76(p, c), _half(p, c, True))
)  # fmt: skip
_sh76("__fails_n126_small_z", "CI = fails-only index over 126 dates, the less liquid half only "
      "(gated), z transform", gated=True, transform="z")(
    lambda p, c: _g76(p, c, _prod76(p, c, "fails", 126), _half(p, c, True))
)  # fmt: skip
_sh76("__ci10", "the CI hinge moved to its top tenth: -max(xr(CI) - 0.4, 0) * max(DIS, 0) "
      "(SH77: the effect sits in CI's top decile)", transform="z")(_sh76_alpha(lo=0.4))  # fmt: skip
_sh76("__in_ci20", "inside the most constrained fifth only (xr(CI) >= 0.3; gated): -DIS (does "
      "disagreement sort constrained stocks?)", gated=True)(
    lambda p, c: _g76(p, c, -dis76(p, c), _ge76(_cir76(p, c), 0.3))
)  # fmt: skip
_sh76("__in_dis20", "inside the fifth with the most disagreement only (DIS >= 0.3; gated): "
      "-xr(CI) (does the constraint sort high-disagreement stocks?)", gated=True)(
    lambda p, c: _g76(p, c, -_cir76(p, c), _ge76(dis76(p, c), 0.3))
)  # fmt: skip
_sh76("__in_dislo20", "mirror: inside the fifth with the least disagreement only (DIS <= -0.3; "
      "gated): -xr(CI) (the thesis predicts little here)", gated=True)(
    lambda p, c: _g76(p, c, -_cir76(p, c), _ge76(-dis76(p, c), 0.3))
)  # fmt: skip


# SH76, third batch (after the first two and scratch sorts on ex: the product earns nothing
# (-0.10 at h0) and is 0.86-0.92 correlated with its parts; inside the most constrained fifth
# -DIS loses (-0.86): constrained names with more "disagreement" do better. On simple returns
# (a first sort on log returns was biased by volatility drag) the two halves of DIS interact
# with CI in opposite directions: in a Fama-MacBeth fit of the forward 63-session return on
# xr(CI), DIS and their hinge product (half S, with volatility and liquidity controls), the
# turnover product is -9.7 (t -3.9) and the short-ratio swing product +4.6 (t +2.3), so the
# catalogue's sum cancels; the linear turnover term is positive (+1.2, t +2.4)): the
# turnover-only product in the predicted half, the pure turnover interaction net of the
# linear parts, and the swing read the other way (constrained names whose shorting does not
# move: the borrow is stuck)


def _xint76(p, c, ci="all", w_fd: int = 42, dis: str = "to", small: bool = False) -> np.ndarray:
    """The hinge product's cross-sectional residual on xr(CI) and DIS (OLS among members, or
    among members of the less liquid half; inputs winsorised): what the corner adds beyond
    the two linear parts."""
    ci_r, d = _cir76(p, c, ci, w_fd), dis76(p, c, dis)
    m = p.member & _half(p, c, True) if small else p.member
    y = ops.cs_winsorize(_prod76(p, c, ci, w_fd, dis), 0.01, m)
    r0 = max(c.start_row - 400, 0)
    out = np.full(y.shape, np.nan, dtype=np.float32)
    out[r0:] = ops.cs_neutralize(y[r0:], [ci_r[r0:], d[r0:]], m[r0:])
    return out


_sh76("__dto_small_z", "DIS from turnover only, the less liquid half only (gated), z transform",
      gated=True, transform="z")(
    lambda p, c: _g76(p, c, _prod76(p, c, dis="to"), _half(p, c, True))
)  # fmt: skip
_sh76("__dto_fails_n126_small_z", "DIS from turnover only, CI = fails-only index over 126 "
      "dates, the less liquid half only (gated), z transform", gated=True, transform="z")(
    lambda p, c: _g76(p, c, _prod76(p, c, "fails", 126, "to"), _half(p, c, True))
)  # fmt: skip
_sh76("__xto", "the pure turnover interaction: the turnover-only product's cross-sectional "
      "residual on xr(CI) and DIS (turnover), z transform", transform="z")(
    lambda p, c: _xint76(p, c)
)  # fmt: skip
_sh76("__xto_small_z", "the pure turnover interaction fitted among the less liquid half, that "
      "half only (gated), z transform", gated=True, transform="z")(
    lambda p, c: _g76(p, c, _xint76(p, c, small=True), _half(p, c, True))
)  # fmt: skip


@_sh76("__stuck_small_z", "the swing read the other way: -max(xr(CI), 0) * max(-xr(sd_63(a)), "
       "0), constrained names whose short ratio does not move (the borrow is stuck), the less "
       "liquid half only (gated), z transform", gated=True, transform="z")  # fmt: skip
def _sh76_stuck_small_z(p, c):
    x = -(np.maximum(_cir76(p, c), 0) * np.maximum(-dis76(p, c, "sda"), 0))
    return _g76(p, c, x, _half(p, c, True))


# SH76, fourth batch (after the third: in the less liquid half the pure turnover interaction
# earns 0.34 styled / 0.40 plain while the whole-universe one is flat; the stuck-borrow
# product earns 0.72, about what SH77's index alone earns in that form (0.75)): the
# constraint hinge alone in the same form (the fair control), the stuck product net of its
# linear parts, the catalogue's DIS as a pure interaction in half S, and the turnover
# interaction on the fails-only index (plateau)


def _stuck76(p, c) -> np.ndarray:
    return -(np.maximum(_cir76(p, c), 0) * np.maximum(-dis76(p, c, "sda"), 0))


def _xres76(p, c, y: np.ndarray, xs: list[np.ndarray]) -> np.ndarray:
    """``y``'s cross-sectional residual on ``xs`` among members of the less liquid half (OLS,
    ``y`` winsorised), that half only."""
    m = p.member & _half(p, c, True)
    yw = ops.cs_winsorize(y, 0.01, m)
    r0 = max(c.start_row - 400, 0)
    out = np.full(y.shape, np.nan, dtype=np.float32)
    out[r0:] = ops.cs_neutralize(yw[r0:], [x[r0:] for x in xs], m[r0:])
    return _g76(p, c, out, _half(p, c, True))


_sh76("__cihi_small_z_ctrl", "Control: -max(xr(CI), 0) alone, the less liquid half only "
      "(gated), z transform (the constraint hinge in the form of the third batch)", gated=True,
      transform="z")(lambda p, c: _g76(p, c, -np.maximum(_cir76(p, c), 0), _half(p, c, True)))  # fmt: skip
_sh76("__xstuck_small_z", "the stuck-borrow product's residual on xr(CI) and xr(sd_63(a)) among "
      "the less liquid half, that half only (gated), z transform", gated=True, transform="z")(
    lambda p, c: _xres76(p, c, _stuck76(p, c), [_cir76(p, c), dis76(p, c, "sda")])
)  # fmt: skip
_sh76("__xint_small_z", "the catalogue's product (DIS from turnover and swing) as a pure "
      "interaction: its residual on xr(CI) and DIS among the less liquid half, that half only "
      "(gated), z transform", gated=True, transform="z")(
    lambda p, c: _xres76(p, c, _prod76(p, c), [_cir76(p, c), dis76(p, c)])
)  # fmt: skip
_sh76("__xto_fails_n126_small_z", "the pure turnover interaction on the fails-only index over "
      "126 dates, fitted among the less liquid half, that half only (gated), z transform",
      gated=True, transform="z")(
    lambda p, c: _xres76(p, c, _prod76(p, c, "fails", 126, "to"),
                         [_cir76(p, c, "fails", 126), dis76(p, c, "to")])
)  # fmt: skip


# SH76, fifth batch (after the fourth: the stuck-borrow product keeps 0.40 after the
# constraint hinge in its own form, and its pure interaction earns 0.47; the turnover
# interaction adds nothing after the hinge): robustness of the stuck reading on the
# fails-only index and on all names


def _stuckf76(p, c) -> np.ndarray:
    return -(np.maximum(_cir76(p, c, "fails", 126), 0) * np.maximum(-dis76(p, c, "sda"), 0))


_sh76("__stuck_fails_n126_small_z", "the stuck-borrow product on the fails-only index over 126 "
      "dates, the less liquid half only (gated), z transform", gated=True, transform="z")(
    lambda p, c: _g76(p, c, _stuckf76(p, c), _half(p, c, True))
)  # fmt: skip
_sh76("__stuck_z", "the stuck-borrow product, all names, z transform", transform="z")(
    lambda p, c: _stuck76(p, c)
)  # fmt: skip


# --------------------------------------------------------------------------- SH79
# SH79 ``flow_in_constrained_names``: when shorting is expensive or hard, only sellers with
# strong information bother, so the same abnormal short flow should predict more in
# constrained stocks (Diamond & Verrecchia 1987). ``raw = -M_10(a) * (xr(CI) + 1)``: SH12's
# abnormal short ratio ``a = Z_63(q*)`` averaged over the last 10 FINRA files, weighted from
# 0.5 in the least constrained stock to 1.5 in the most (``CI`` SH77's constraint index, the
# catalogue's six components). The plain ``-M_10(a)`` (SH9's form; SH26's ``__a10_ctrl``) is
# the control the weight must beat. Report: docs/alpha_research/reports/short_selling/SH79.md.
#
# Timing: ``M_w(a)`` is built on the as-of row d from the FINRA file and full bar of d and
# delayed one row, so the score of t reads FINRA files and bars through t-1 (as SH12 and
# SH26); ``CI`` is known at t (SH77). Look-back: ``a`` reads 63 + w sessions back; ``CI``
# about 190 sessions (its young flag reads bars back to t-1,007).

_N79 = "r2_sh79_flow_in_constrained_names"
_DESC79 = (
    "SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + "
    "1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's "
    "constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained "
    "stock); w = 10 unless stated"
)


def _sh79(suffix: str, desc: str, horizon: str = "1-4w", **kw):
    return alpha(f"{_N79}{suffix}", FAMILY, "SH79", f"{_DESC79}; {desc}", horizon=horizon, **kw)


def _fa79(p, c, w: int = 10, src: str = "a") -> np.ndarray:
    """(T, N) ``-M_w`` of the flow series on the known row t (FINRA files through t-1):
    ``"a"`` SH12's abnormal short ratio, ``"dsv"`` SH26's ``Z_63(dsv)``."""
    x = _A12(p, c, w) if src == "a" else _m26(p, c, w, "dsv")
    return c.get(f"r2sh79_fa_{w}_{src}", lambda: -_lagged(x))


def _sh79_alpha(w: int = 10, src: str = "a", ci="all", w_fd: int = 42, steep: bool = False):
    def fn(p, c):
        r = _cir76(p, c, ci, w_fd)
        wt = 2 * (r + np.float32(0.5)) if steep else r + np.float32(1)
        return _fa79(p, c, w, src) * wt

    return fn


def _size79(p, c) -> np.ndarray:
    """1.5 in the less liquid half, 0.5 in the more liquid half (63-session dollar volume
    through t-1); NaN without a liquidity rank."""
    lr = ops.delay(c.liq_rank(63), 1)
    with np.errstate(invalid="ignore"):
        return np.where(np.isfinite(lr), np.where(lr < 0, 1.5, 0.5), np.nan).astype(np.float32)


def _ctrl79(p, c, w: int = 10) -> np.ndarray:
    """``-M_w(a)`` on the names with a CI (the sample of the weighted forms)."""
    return np.where(np.isfinite(_cir76(p, c)), _fa79(p, c, w), np.nan)


# SH79, first batch (planned before any result): the catalogue's form and its variants
# (windows, CI from fails only, the size half as the constraint proxy, Z_63(dsv) in place of
# a), the plain control, a steeper weight, and the pure interaction

_sh79("", "the catalogue's form, rank")(_sh79_alpha())
_sh79("__w5", "w = 5 (catalogue window)")(_sh79_alpha(5))
_sh79("__w21", "w = 21 (catalogue window)")(_sh79_alpha(21))
_sh79("__fails", "CI from fails only (SH77's components 1-3; catalogue variant)")(
    _sh79_alpha(ci="fails")
)
_sh79("__fails_n126", "CI = the fails-only index with the day count over 126 dates (SH77's "
      "main index)")(_sh79_alpha(ci="fails", w_fd=126))  # fmt: skip
_sh79("__size", "the size half as the constraint proxy: weight 1.5 in the less liquid half, "
      "0.5 in the more liquid half (63-session dollar volume through t-1; catalogue "
      "variant)")(lambda p, c: _fa79(p, c) * _size79(p, c))  # fmt: skip
_sh79("__dsv", "Z_63(dsv), SH26's directional short ratio net of retail facilitation, in "
      "place of a (catalogue variant)")(_sh79_alpha(src="dsv"))  # fmt: skip
_sh79("__a10_ctrl", "Control: the plain -M_10(a) (no weight) on the names with a CI: the "
      "book the weight must beat (SH26's __a10_ctrl on the same sample)")(
    lambda p, c: _ctrl79(p, c)
)  # fmt: skip
_sh79("__steep", "a steeper weight 2 * (xr(CI) + 0.5): 0 in the least to 2 in the most "
      "constrained stock")(_sh79_alpha(steep=True))  # fmt: skip


@_sh79("__xint", "the pure interaction: xr(-M_10(a)) * xr(CI), residual of a cross-sectional "
       "OLS among members on xr(-M_10(a)) and xr(CI) (inputs winsorised)")  # fmt: skip
def _sh79_xint(p, c):
    f, r = ops.cs_rank(_fa79(p, c), p.member), _cir76(p, c)
    return _resid(p, c, f * r, [f, r])


# SH79, second batch (planned before any result): the doubt test as books, -M_10(a) traded
# inside one band of CI at a time (gated, 5-session hold): the catalogue predicts the top third
# earns at least 1.5 times the bottom third; CI is concentrated in the less liquid half, where
# SH26 found -M_10(a) weakest, so the bands are also cut within each liquidity half


def _band79(p, c, lo: float, hi: float, half: str = "all") -> np.ndarray:
    """Members whose xr(CI) is in [lo, hi] (ranked among the half's members for
    ``half="small"`` / ``"large"``)."""
    ci = constraint_index(p, c, "all")
    m = p.member if half == "all" else p.member & _half(p, c, half == "small")
    r = ops.cs_rank(ci, m)
    with np.errstate(invalid="ignore"):
        return (r >= lo) & (r <= hi)


def _in79(lo: float, hi: float, half: str = "all"):
    def fn(p, c):
        return ops.gate(_fa79(p, c), _band79(p, c, lo, hi, half), hold=5)

    return fn


_T1, _T2 = -1 / 6, 1 / 6
_sh79("__in_cilo", "-M_10(a) inside CI's bottom third only (gated; doubt test)",
      gated=True)(_in79(-0.5, _T1))  # fmt: skip
_sh79("__in_cimid", "-M_10(a) inside CI's middle third only (gated; doubt test)",
      gated=True)(_in79(_T1, _T2))  # fmt: skip
_sh79("__in_cihi", "-M_10(a) inside CI's top third only (gated; doubt test)",
      gated=True)(_in79(_T2, 0.5))  # fmt: skip
_sh79("__in_ci10", "-M_10(a) inside CI's top tenth only (gated; SH77: CI's information sits in "
      "its top decile)", gated=True)(_in79(0.4, 0.5))  # fmt: skip
_sh79("__in_s_cilo", "-M_10(a) inside the less liquid half's bottom third of CI (ranked within "
      "the half; gated; doubt test net of size)", gated=True)(_in79(-0.5, _T1, "small"))  # fmt: skip
_sh79("__in_s_cihi", "-M_10(a) inside the less liquid half's top third of CI (ranked within the "
      "half; gated)", gated=True)(_in79(_T2, 0.5, "small"))  # fmt: skip
_sh79("__in_l_cilo", "-M_10(a) inside the more liquid half's bottom third of CI (ranked within "
      "the half; gated)", gated=True)(_in79(-0.5, _T1, "large"))  # fmt: skip
_sh79("__in_l_cihi", "-M_10(a) inside the more liquid half's top third of CI (ranked within the "
      "half; gated)", gated=True)(_in79(_T2, 0.5, "large"))  # fmt: skip


# SH79, third batch (after the first two and a scratch sort on ex: the weight hurts, the
# catalogue's form 0.41 against the plain -M_10(a) 0.50, the steeper weight 0.36 and the pure
# interaction -0.53 (IC t -3.1); as books, -M_10(a) earns 1.19 in CI's bottom third, 0.05 in
# the middle and -0.04 in the top, within each liquidity half too (0.83 / 0.05 in half S,
# 0.69 / -0.04 in half L); the plain book's P&L is all on its long side (names whose shorting
# fell), and that side is what fails in constrained names; the facilitation part of a is
# smaller there, not larger): the weight inverted, the easy-to-short subset made broader and
# defined without terciles, its window plateau, and Z_63(dsv) in the two extreme bands (the
# market-maker clause)


def _sh79_inv(steep: bool = False):
    def fn(p, c):
        r = _cir76(p, c)
        wt = 2 * (np.float32(0.5) - r) if steep else np.float32(1) - r
        return _fa79(p, c) * wt

    return fn


def _in79x(lo: float, hi: float, w: int = 10, src: str = "a", ci="all", w_fd: int = 42):
    def fn(p, c):
        r = _cir76(p, c, ci, w_fd)
        with np.errstate(invalid="ignore"):
            mask = (r >= lo) & (r <= hi)
        return ops.gate(_fa79(p, c, w, src), mask, hold=5)

    return fn


def _nofail79(p, c) -> np.ndarray:
    """Members with no visible settlement date in the last 42 with fails >= 0.05% of shares
    (SH77's component 1 is 0)."""
    fd = ci_component(p, c, 1, 42)
    with np.errstate(invalid="ignore"):
        return fd == 0


_sh79("__inv", "the weight inverted: -M_10(a) * (1 - xr(CI)), 1.5 in the least to 0.5 in the "
      "most constrained stock")(_sh79_inv())  # fmt: skip
_sh79("__inv_steep", "the weight inverted and steeper: -M_10(a) * 2 * (0.5 - xr(CI)), 2 in the "
      "least to 0 in the most constrained stock")(_sh79_inv(True))  # fmt: skip
_sh79("__in_cilo2", "-M_10(a) inside CI's bottom two thirds only (gated): the easy-to-short "
      "subset, broader", gated=True)(_in79x(-0.5, _T2))  # fmt: skip
_sh79("__in_cilo_fails", "-M_10(a) inside the bottom third of the fails-only CI over 126 dates "
      "(SH77's main index; gated)", gated=True)(_in79x(-0.5, _T1, ci="fails", w_fd=126))  # fmt: skip
_sh79("__in_cilo_w5", "-M_5(a) inside CI's bottom third only (gated; window plateau)",
      gated=True)(_in79x(-0.5, _T1, 5))  # fmt: skip
_sh79("__in_cilo_w21", "-M_21(a) inside CI's bottom third only (gated; window plateau)",
      gated=True)(_in79x(-0.5, _T1, 21))  # fmt: skip
_sh79("__in_nofail", "-M_10(a) among names with no visible settlement date in the last 42 with "
      "fails >= 0.05% of shares only (gated): easy to short without a tercile cut", gated=True)(
    lambda p, c: ops.gate(_fa79(p, c), _nofail79(p, c), hold=5)
)  # fmt: skip
_sh79("__dsv_in_cilo", "-M_10(Z_63(dsv)) (retail facilitation removed) inside CI's bottom third "
      "only (gated; the market-maker clause)", gated=True)(_in79x(-0.5, _T1, src="dsv"))  # fmt: skip
_sh79("__dsv_in_cihi", "-M_10(Z_63(dsv)) inside CI's top third only (gated; the market-maker "
      "clause: does removing facilitation restore the flow's information where shorting is "
      "hard?)", gated=True)(_in79x(_T2, 0.5, src="dsv"))  # fmt: skip


# SH79, fourth batch (after the third: the inverted weight beats the plain book (0.64, steeper
# 0.78); -M_10(a) in CI's bottom third holds over windows (0.92 / 1.19 / 1.14 at w = 5 / 10 /
# 21) and on the fails-only index (0.89), and Z_63(dsv) earns 1.21 there but -0.39 in the top
# third, so removing retail facilitation does not restore the flow's information where
# shorting is hard; "no fails at all" alone earns 0.59): CI without its flow component (4,
# max(-M_21(a), 0) while fails are present, which ties CI to the flow being sorted), so that
# the band is chosen on lending data only

_CI79 = (1, 2, 3, 6)  # SH77's components without the flow part (4) and the empty young flag (5)

_sh79("__in_cilo_xflow", "-M_10(a) inside the bottom third of CI built without its flow "
      "component (SH77 components 1, 2, 3 and 6: fails day count, fails level, threshold flag, "
      "short interest from 2018; gated)", gated=True)(_in79x(-0.5, _T1, ci=_CI79))  # fmt: skip
_sh79("__in_cilo_xflow_w21", "-M_21(a) inside the bottom third of CI without its flow "
      "component (gated)", gated=True)(_in79x(-0.5, _T1, 21, ci=_CI79))  # fmt: skip
_sh79("__dsv_in_cilo_xflow", "-M_10(Z_63(dsv)) inside the bottom third of CI without its flow "
      "component (gated)", gated=True)(_in79x(-0.5, _T1, src="dsv", ci=_CI79))  # fmt: skip


@_sh79("__inv_steep_xflow", "the inverted steep weight on CI without its flow component: "
       "-M_10(a) * 2 * (0.5 - xr(CI)), all names")  # fmt: skip
def _sh79_inv_steep_xflow(p, c):
    return _fa79(p, c) * 2 * (np.float32(0.5) - _cir76(p, c, _CI79))
