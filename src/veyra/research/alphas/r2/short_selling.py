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
