"""Round-2 alphas from the macro_etf catalogue (docs/alpha_research/ideas/macro_etf.md).

MA4 ``credit_leads_equity``: credit investors price default and funding risk before equity
investors do. When credit moves by more or less than the equity market's move implies, the
stocks whose residual returns load on credit follow it late. Report:
docs/alpha_research/reports/macro_etf/MA4.md.

Shared definitions (catalogue section "Shared definitions"):

- ``e``: the stock's out-of-sample residual return after the equal-weighted market and its
  leave-one-out 2-digit-SIC industry, (b, c) from a 252-session OLS through s-1
  (``px_risk.resid``, the same construction).
- ETF factors from the clean daily bars, selected by security_id (``snapshot.etf_ids``: the
  security that holds the ticker today; for SPY, HYG, IEF, LQD and TLT that is one security
  over 2008-2023). ``CRD = g_HYG - g_IEF``; ``F_perp = F - a g_SPY`` with ``a`` the slope of
  F on g_SPY over the 252 sessions through s-1; a shock is winsorised at +-3 of its trailing
  252-session standard deviation (through s-1).
- Exposure ``B``: OLS slope of overlapping 5-session sums of ``e`` on the same sums of the
  factor over 504 sessions (60% valid), refitted every 21 sessions; the window ends
  ``EXPO_GAP`` + 1 sessions before the refit row so that no shock window of k <= 5 sessions
  ever falls inside its own beta. Shrunk to the SIC2 median by the OLS standard error
  (x sqrt 5 for the overlap). ``Bw = B - SIC2 median``.
- ``IMP(k)[t] = Bw * sum F_perp over t-k .. t-1``; ``OWN(k)`` the same sum of ``e``;
  ``IMP_orth`` the residual of a cross-sectional OLS of IMP on OWN and a constant over the
  universe.

Timing (decision 1): close-based quantities (ETF and stock daily returns, residuals) enter
the score of row t only through row t-1. The ``__on`` form adds the open of t (the ETF's and
the stock's overnight return, known at 09:30); the ``__1530`` forms add the 15:30 snapshot
of t (the ETF's ``r_1530`` from ``snapshot.etf_series``; the stock's ``r_1530``).

ETF inputs are read through ``Ctx.get`` keys ``r2ma_etf_x`` (full-day log return of the row),
``r2ma_etf_xon`` (overnight log return of the row, known at its open) and
``r2ma_etf_x1530`` (close of t-1 to 15:30 of t), (T, len(ETFS)) each, so the look-ahead
checks can seed them. FRED and Cboe series are read by observation date the same way
(``r2ma_mac_baa``, ``r2ma_mac_vix``: the value of the row's own day, known the session after).

Look-back (decision 12): residual fit 252 + exposure window 504 + 5-session sums + gap 6 +
21-session refit hold: about 790 sessions, inside the 1,008 cap.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ahead, ops
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.alphas.r2 import px_risk as _pr

FAMILY = "MA"

# --------------------------------------------------------------------------- data

ETFS = ("SPY", "HYG", "IEF", "LQD", "TLT")
_J = {k: j for j, k in enumerate(ETFS)}
_ETF_MEMO: dict[tuple, dict[str, np.ndarray]] = {}


def _etf_load(p) -> dict[str, np.ndarray]:
    """(T, K) log returns of ``ETFS`` on the panel's sessions: ``x`` (close to close, total),
    ``xon`` (previous close to open, with split and dividend, as the panel's ``r_on``) and
    ``x1530`` (previous close to 15:30, ``snapshot.etf_series``; NaN for IEF, which has no
    intraday data)."""
    key = (p.T, str(p.dates[0]), str(p.dates[-1]))
    if key in _ETF_MEMO:
        return _ETF_MEMO[key]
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
        .sort("security_id", "date")
        .with_columns(pl.col("close_clean").shift(1).over("security_id").alias("_pc"))
        .with_columns(
            pl.when(pl.col("ret").is_not_null() & (pl.col("open") > 0))
            .then((pl.col("open") * pl.col("split_factor") + pl.col("dividend")) / pl.col("_pc"))
            .alias("_on")
        )
        .select("security_id", "date", "_on")
        .collect()
    )
    pos = {d: i for i, d in enumerate(p.dates.astype("datetime64[D]").tolist())}
    T, K = p.T, len(ETFS)
    out = {k: np.full((T, K), np.nan) for k in ("x", "xon", "x1530")}
    for j, k in enumerate(ETFS):
        s = ser[k]
        with np.errstate(invalid="ignore", divide="ignore"):
            out["x"][:, j] = np.log1p(s["ret"])
            out["x1530"][:, j] = np.log1p(s["r_1530"])
        b = bars.filter(pl.col("security_id") == ids[k])
        rows = np.array([pos.get(d, -1) for d in b["date"].to_list()], dtype=np.int64)
        ok = rows >= 0
        v = b["_on"].cast(pl.Float64).fill_null(np.nan).to_numpy()
        with np.errstate(invalid="ignore", divide="ignore"):
            out["xon"][rows[ok], j] = np.log(v[ok])
    _ETF_MEMO.clear()
    _ETF_MEMO[key] = out
    return out


def _etf(p, c: Ctx, kind: str) -> np.ndarray:
    return c.get(f"r2ma_etf_{kind}", lambda: _etf_load(p)[kind])


BAA_MAX_LAG = 6  # sessions: an observation published later than this is not used for exposures


def _mac_load(p, name: str) -> np.ndarray:
    """(T, 1) value of a market series for the row's own day (full-day data of the row, known
    the session after at the earliest). ``vix``: the Cboe VIX close (published at about
    16:15 the same day). ``baa``: FRED ``BAA10Y``, first published value of each observation
    date; its publication often lags 2-5 days, so an observation is kept here only if it was
    known within ``BAA_MAX_LAG`` sessions of its date (this array feeds the exposures,
    whose window ends 6 sessions before the refit row). NaN where the day has none."""
    import polars as pl

    from veyra import config

    last = p.dates[-1].astype("datetime64[D]").item()
    if name == "baa":
        v = _baa_first(p).filter(pl.col("lag_rows") <= BAA_MAX_LAG)
    elif name == "vix":
        v = (
            pl.read_parquet(config.DATA_DIR / "clean" / "macro" / "cboe.parquet")
            .filter((pl.col("index") == "VIX") & (pl.col("date") <= last))
            .select("date", pl.col("close").alias("value"))
        )
    else:
        raise KeyError(name)
    pos = {d: i for i, d in enumerate(p.dates.astype("datetime64[D]").tolist())}
    out = np.full((p.T, 1), np.nan)
    for d, x in zip(v["date"].to_list(), v["value"].cast(pl.Float64).to_list(), strict=True):
        i = pos.get(d, -1)
        if i >= 0 and x is not None:
            out[i, 0] = x
    return out


def _baa_first(p):
    """BAA10Y per observation date (through the panel's end): the first published value,
    its change from the previous observation's first value (``d``), the panel row of the
    first session whose 15:30 decision may use it (``krow``: ``known``, or ``known_est`` for
    observations backfilled before the first vintage of 2014-01, as ``asof`` does for close
    series) and ``lag_rows`` = krow minus the row of the observation date (NaN-free rows
    only: observations dated on a session)."""
    import polars as pl

    from veyra.macro import asof

    last = p.dates[-1].astype("datetime64[D]").item()
    v = (
        asof.load("BAA10Y")
        .filter(pl.col("date") <= last)
        .sort("date", "realtime_start")
        .group_by("date", maintain_order=True)
        .first()
        .with_columns(
            pl.when(pl.col("backfill")).then(pl.col("known_est")).otherwise(pl.col("known"))
            .alias("kn")
        )
        .sort("date")
        .with_columns((pl.col("value") - pl.col("value").shift(1)).alias("d"))
    )  # fmt: skip
    dates = p.dates.astype("datetime64[D]")
    obs = v["date"].to_numpy().astype("datetime64[D]")
    kn = v["kn"].to_numpy().astype("datetime64[D]")
    orow = np.searchsorted(dates, obs)  # row of the observation date (or the next session)
    krow = np.searchsorted(dates, kn)  # first session on or after the known date
    on_session = (orow < len(dates)) & (dates[np.minimum(orow, len(dates) - 1)] == obs)
    return (
        v.with_columns(
            pl.Series("orow", orow), pl.Series("krow", krow), pl.Series("on_session", on_session)
        )
        .with_columns((pl.col("krow") - pl.col("orow")).alias("lag_rows"))
        .filter(pl.col("on_session") & (pl.col("krow") < len(dates)))
    )


def _baak_load(p) -> np.ndarray:
    """(T, 3) BAA10Y news known at the 15:30 decision of row u: column 0 the sum of the
    changes of the observations first known at u, column 1 the sum of SPY's log returns on
    those observations' dates (to purge the market), column 2 the level of the latest
    observation known at u (as ``asof``)."""
    v = _baa_first(p)
    x = _etf_load(p)["x"][:, _J["SPY"]]
    out = np.full((p.T, 3), np.nan)
    kr, orow = v["krow"].to_numpy(), v["orow"].to_numpy()
    d = v["d"].fill_null(np.nan).to_numpy()
    val = v["value"].to_numpy()
    acc = np.zeros((p.T, 2))
    cnt = np.zeros(p.T)
    for u, o, dd in zip(kr, orow, d, strict=True):
        if np.isfinite(dd) and np.isfinite(x[o]):
            acc[u, 0] += dd
            acc[u, 1] += x[o]
            cnt[u] += 1
    out[:, :2] = np.where(cnt[:, None] > 0, acc, 0.0)
    # latest observation known at each row: the largest observation date with krow <= u
    lvl = np.full(p.T, np.nan)
    best = np.full(p.T, -1)
    for u, o, vv in zip(kr, orow, val, strict=True):
        if o > best[u]:
            best[u], lvl[u] = o, vv
    run_o, run_v = -1, np.nan
    for u in range(p.T):
        if best[u] > run_o:
            run_o, run_v = best[u], lvl[u]
        out[u, 2] = run_v
    first = int(kr.min()) if len(kr) else p.T
    out[:first, :2] = np.nan
    return out


def _mac(p, c: Ctx, name: str) -> np.ndarray:
    return c.get(f"r2ma_mac_{name}", lambda: _mac_load(p, name))[:, 0]


def _baak(p, c: Ctx) -> np.ndarray:
    return c.get("r2ma_mac_baak", lambda: _baak_load(p))


# --------------------------------------------------------------------------- factor helpers

PURGE_W = 252
EXPO_WIN = 504
EXPO_REFIT = 21
EXPO_GAP = 5  # the exposure window ends EXPO_GAP + 1 sessions before the refit row
SUM = 5  # overlapping sums for the exposure


def _roll_ols(y: np.ndarray, xs: list[np.ndarray], w: int = PURGE_W, minp: int = 120):
    """(T, len(xs)) slopes of a rolling OLS (with intercept) of the (T,) series y on xs over
    the ``w`` rows through s - 1 (row s uses rows < s only)."""
    T = len(y)
    X = np.column_stack(xs)
    out = np.full((T, X.shape[1]), np.nan)
    ok = np.isfinite(y) & np.isfinite(X).all(axis=1)
    for s in range(minp, T):
        lo = max(0, s - w)
        m = ok[lo:s]
        if m.sum() < minp:
            continue
        A = np.column_stack([np.ones(m.sum()), X[lo:s][m]])
        coef, *_ = np.linalg.lstsq(A, y[lo:s][m], rcond=None)
        out[s] = coef[1:]
    return out


def _purge(y: np.ndarray, xs: list[np.ndarray], xs_now: list[np.ndarray] | None = None):
    """y minus its trailing-252 fit on xs (coefficients through s - 1). ``xs_now``: apply the
    coefficients to these regressors instead (the overnight or 15:30 versions)."""
    b = _roll_ols(y, xs)
    use = xs if xs_now is None else xs_now
    return y - sum(b[:, j] * use[j] for j in range(len(use)))


def _winsor(f: np.ndarray, ref: np.ndarray | None = None) -> np.ndarray:
    """f clipped at +-3 of the trailing 252-session standard deviation of ``ref`` (default
    f) through s - 1."""
    ref = f if ref is None else ref
    sd = ops.delay(ops.ts_std(ref[:, None], PURGE_W, 120), 1)[:, 0]
    return np.clip(f, -3 * sd, 3 * sd)


def _sd(f: np.ndarray) -> np.ndarray:
    """Trailing 252-session standard deviation of f through s - 1."""
    return ops.delay(ops.ts_std(f[:, None], PURGE_W, 120), 1)[:, 0]


def _x(p, c: Ctx, j: str) -> np.ndarray:
    return _etf(p, c, "x")[:, _J[j]]


def factor(p, c: Ctx, name: str) -> np.ndarray:
    """(T,) market-purged daily factor of the row's own day (full-day data: use through
    t - 1). Cached by name."""

    def f():
        spy = _x(p, c, "SPY")
        if name == "crd":  # HYG - IEF, purged of SPY
            return _purge(_x(p, c, "HYG") - _x(p, c, "IEF"), [spy])
        if name == "dec":  # decompression HYG - LQD, purged of SPY
            return _purge(_x(p, c, "HYG") - _x(p, c, "LQD"), [spy])
        if name == "hyp":  # HYG purged of SPY and TLT (the 15:30 form's daily twin)
            return _purge(_x(p, c, "HYG"), [spy, _x(p, c, "TLT")])
        if name == "crdv":  # CRD purged of SPY and of the VIX log change
            vix = _mac(p, c, "vix")
            with np.errstate(invalid="ignore", divide="ignore"):
                dv = np.log(vix) - np.log(ops.delay(vix[:, None], 1)[:, 0])
            return _purge(_x(p, c, "HYG") - _x(p, c, "IEF"), [spy, dv])
        if name == "baa":  # minus the daily change of BAA10Y (pp), purged of SPY
            baa = _mac(p, c, "baa")
            d = -(baa - ops.delay(baa[:, None], 1)[:, 0])
            return _purge(d, [spy])
        raise KeyError(name)

    return c.get(f"r2ma_f_{name}", f)


def _e(p, c: Ctx) -> np.ndarray:
    """Residual return e of the row's own day (full-day: use through t - 1)."""
    return _pr.resid(p, c)


def exposure(p, c: Ctx, fname: str, demean: bool = True) -> np.ndarray:
    """(T, N) shrunk exposure of e to factor ``fname``: ``Bw`` (minus the SIC2 median) or
    ``B``. Row t uses data through row t0 - EXPO_GAP - 1 of its refit row t0 <= t."""

    def f():
        e = _e(p, c)
        F = factor(p, c, fname)
        e5 = ops.ts_sum(e, SUM, SUM)
        F5 = ops.ts_sum(F[:, None], SUM, SUM)[:, 0]
        T, N = e.shape
        B = np.full((T, N), np.nan, dtype=np.float32)
        Bw = np.full((T, N), np.nan, dtype=np.float32)
        sic, univ = c.sic, c.univ
        minn = int(0.6 * EXPO_WIN)
        for t0 in range(0, T, EXPO_REFIT):
            hi = t0 - EXPO_GAP
            lo = hi - EXPO_WIN
            if lo < 0:
                continue
            y = np.asarray(e5[lo:hi], dtype=np.float64)
            x = F5[lo:hi]
            ok = np.isfinite(y) & np.isfinite(x)[:, None]
            n = ok.sum(axis=0).astype(np.float64)
            xv = np.where(ok, x[:, None], 0.0)
            yv = np.where(ok, y, 0.0)
            with np.errstate(invalid="ignore", divide="ignore"):
                sx, sy = xv.sum(0), yv.sum(0)
                sxx = (xv * xv).sum(0) - sx * sx / n
                sxy = (xv * yv).sum(0) - sx * sy / n
                syy = (yv * yv).sum(0) - sy * sy / n
                b = sxy / sxx
                s2 = (syy - b * sxy) / (n - 2)
                se = np.sqrt(np.maximum(s2, 0) / sxx) * np.sqrt(SUM)
            good = (n >= minn) & np.isfinite(b) & np.isfinite(se) & (se > 0)
            m = good & univ[t0]
            if m.sum() < 30:
                continue
            g = sic[t0].astype(np.int64)
            med_all = float(np.median(b[m]))
            mind = np.full(N, med_all)
            for s in np.unique(g[m]):
                if s < 0:
                    continue
                gm = m & (g == s)
                if gm.sum() >= 5:
                    mind[g == s] = np.median(b[gm])
            vb = float(np.var(b[m]))
            tau2 = max(vb - float(np.mean(se[m] ** 2)), 0.1 * vb)
            w = tau2 / (tau2 + se**2)
            Bi = np.where(good, w * b + (1 - w) * mind, np.nan)
            B[t0 : t0 + EXPO_REFIT] = Bi
            Bw[t0 : t0 + EXPO_REFIT] = Bi - mind
        return {"B": B, "Bw": Bw}

    d = c.get(f"r2ma_expo_{fname}", f)
    return d["Bw"] if demean else d["B"]


def _orth(y: np.ndarray, xs: list[np.ndarray], mask: np.ndarray) -> np.ndarray:
    """Per row, the residual of a cross-sectional OLS of y on xs and a constant over the
    names in ``mask`` where all are finite (NaN elsewhere, and on rows with < 30 names)."""
    out = np.full(y.shape, np.nan, dtype=np.float32)
    for t in range(y.shape[0]):
        m = mask[t] & np.isfinite(y[t])
        for x in xs:
            m &= np.isfinite(x[t])
        if m.sum() < 30:
            continue
        A = np.column_stack([np.ones(m.sum())] + [np.asarray(x[t, m], np.float64) for x in xs])
        yy = np.asarray(y[t, m], np.float64)
        coef, *_ = np.linalg.lstsq(A, yy, rcond=None)
        out[t, m] = yy - A @ coef
    return out


def _past_sum(x: np.ndarray, k: int) -> np.ndarray:
    """Sum over rows t-k .. t-1 (all valid), on row t."""
    if x.ndim == 1:
        return ops.delay(ops.ts_sum(x[:, None], k, k), 1)[:, 0]
    return ops.delay(ops.ts_sum(x, k, k), 1)


def shock(p, c: Ctx, fname: str, k: int) -> np.ndarray:
    """(T,) winsorised purged factor summed over t-k .. t-1 (for ``baa``: the BAA10Y news
    that became known over the last k decisions, ``shock_baa``)."""
    if fname == "baa":
        return shock_baa(p, c, k)
    F = factor(p, c, fname)
    return _past_sum(_winsor(F), k)


def shock_baa(p, c: Ctx, k: int) -> np.ndarray:
    """(T,) minus the BAA10Y changes first known at the decisions t-k+1 .. t (publication
    dated: ``_baak``), purged of SPY's returns on the observation dates with the slope of the
    daily series estimated on observations at least ``BAA_MAX_LAG`` + 1 sessions old (all
    known by then), clipped at +-4 trailing deviations of the purged daily series."""

    def f():
        kk = _baak(p, c)
        spy = _x(p, c, "SPY")
        baa = _mac(p, c, "baa")
        d = -(baa - ops.delay(baa[:, None], 1)[:, 0])
        a = ops.delay(_roll_ols(d, [spy]), BAA_MAX_LAG)[:, 0]
        sd = ops.delay(_sd(factor(p, c, "baa"))[:, None], BAA_MAX_LAG)[:, 0]
        news = -kk[:, 0] - a * kk[:, 1]
        return np.clip(news, -4 * sd, 4 * sd)

    news = c.get("r2ma_baa_news", f)
    return ops.ts_sum(news[:, None], k, k)[:, 0]


def own(p, c: Ctx, k: int) -> np.ndarray:
    """OWN(k): the stock's residual return summed over t-k .. t-1."""
    return _past_sum(_e(p, c), k)


def _rel(c: Ctx, x: np.ndarray) -> np.ndarray:
    """x minus its SIC2 member mean (same row)."""
    return x - c.group_mean(x)


def imp(p, c: Ctx, fname: str = "crd", k: int = 3, orth: bool = True, demean: bool = True):
    """IMP_orth(F; k) (or plain IMP): the move the stock's exposure implies."""
    S = shock(p, c, fname, k)
    v = exposure(p, c, fname, demean) * S[:, None].astype(np.float32)
    return _orth(v, [own(p, c, k)], c.univ) if orth else v


def shock_on(p, c: Ctx) -> np.ndarray:
    """(T,) overnight credit shock of t: (HYG - IEF) overnight log return minus the
    trailing slope (daily overnight returns through t-1) times SPY's overnight return."""

    def f():
        xon = _etf(p, c, "xon")
        y = xon[:, _J["HYG"]] - xon[:, _J["IEF"]]
        r = _purge(y, [xon[:, _J["SPY"]]])
        return _winsor(r)

    return c.get("r2ma_shock_on", f)


def shock_1530(p, c: Ctx) -> np.ndarray:
    """(T,) 15:30 credit shock of t: HYG's close(t-1)->15:30 log return minus a g_SPY^1530 +
    c g_TLT^1530, with (a, c) from the 252-session daily regression of HYG on SPY and TLT
    through t-1; winsorised at +-3 of the daily purged HYG return's trailing deviation."""

    def f():
        x, x15 = _etf(p, c, "x"), _etf(p, c, "x1530")
        b = _roll_ols(x[:, _J["HYG"]], [x[:, _J["SPY"]], x[:, _J["TLT"]]])
        s = x15[:, _J["HYG"]] - b[:, 0] * x15[:, _J["SPY"]] - b[:, 1] * x15[:, _J["TLT"]]
        return _winsor(s, factor(p, c, "hyp"))

    return c.get("r2ma_shock_1530", f)


def _day_gate(score: np.ndarray, rows: np.ndarray, c: Ctx) -> np.ndarray:
    """Score on the rows where ``rows`` (T,) is true, for the universe; NaN elsewhere (for a
    ``gated=True`` alpha: no position on the other days)."""
    return ops.gate(score, rows[:, None] & c.univ)


# --------------------------------------------------------------------------- MA4

_MA4 = "r2_ma4_credit_leads_equity"
_MA4_D = (
    "Credit leads equity: stocks' within-industry exposure to the market-purged credit return "
    "(HYG - IEF) times the credit shock"
)


def _reg(suffix: str, desc: str, horizon: str = "1-5d", **kw):
    name = _MA4 + (f"__{suffix}" if suffix else "")
    return alpha(name, FAMILY, "MA4", f"{_MA4_D}: {desc}", horizon=horizon, **kw)


@_reg("", "IMP_orth(CRD; 3), close form (the catalogue's main)")
def _ma4_main(p, c):
    return imp(p, c, "crd", 3)


@_reg("k1", "IMP_orth(CRD; 1)")
def _ma4_k1(p, c):
    return imp(p, c, "crd", 1)


@_reg("k5", "IMP_orth(CRD; 5)")
def _ma4_k5(p, c):
    return imp(p, c, "crd", 5)


@_reg("plain", "plain IMP(CRD; 3), not orthogonal to the stock's own move (benchmark)")
def _ma4_plain(p, c):
    return imp(p, c, "crd", 3, orth=False)


@_reg("raw", "IMP_orth(CRD; 3) with the un-demeaned shrunk exposure B")
def _ma4_raw(p, c):
    return imp(p, c, "crd", 3, demean=False)


@_reg("lqd", "decompression factor HYG - LQD in place of HYG - IEF, k = 3")
def _ma4_lqd(p, c):
    return imp(p, c, "dec", 3)


@_reg("on", "open form: Bw(CRD) x the overnight credit shock of t, orthogonal to the stock's "
      "industry-relative overnight return", horizon="1-3d")  # fmt: skip
def _ma4_on(p, c):
    S = shock_on(p, c)
    v = exposure(p, c, "crd") * S[:, None].astype(np.float32)
    return _orth(v, [_rel(c, c.lr_on)], c.univ)


def _x1530_rel(c: Ctx) -> np.ndarray:
    return c.get("r2ma_rel1530", lambda: _rel(c, np.log1p(c.r_1530)))


@_reg("1530", "15:30 form: Bw(HYG purged of SPY and TLT) x today's 15:30 purged HYG move, "
      "orthogonal to the stock's industry-relative move to 15:30", horizon="1-3d")  # fmt: skip
def _ma4_1530(p, c):
    S = shock_1530(p, c)
    v = exposure(p, c, "hyp") * S[:, None].astype(np.float32)
    return _orth(v, [_x1530_rel(c)], c.univ)


@_reg("1530k3", "15:30 form over three sessions: today's 15:30 purged HYG move plus the two "
      "previous sessions' daily ones, orthogonal to the stock's own moves over the same span")  # fmt: skip
def _ma4_1530k3(p, c):
    S = shock_1530(p, c) + shock(p, c, "hyp", 2)
    v = exposure(p, c, "hyp") * S[:, None].astype(np.float32)
    return _orth(v, [own(p, c, 2), _x1530_rel(c)], c.univ)


def _z(p, c, fname: str, k: int) -> np.ndarray:
    """Standardised k-session shock: the sum over sqrt(k) trailing deviations."""
    return shock(p, c, fname, k) / (_sd(factor(p, c, fname)) * np.sqrt(k))


@_reg("big", "main score only on days with a large 3-session credit shock (|z| > 1); flat "
      "on other days", gated=True)  # fmt: skip
def _ma4_big(p, c):
    return _day_gate(imp(p, c, "crd", 3), np.abs(_z(p, c, "crd", 3)) > 1, c)


@_reg("neg", "main score only after credit worsened (3-session shock < 0); flat after a "
      "credit rally", gated=True)  # fmt: skip
def _ma4_neg(p, c):
    return _day_gate(imp(p, c, "crd", 3), shock(p, c, "crd", 3) < 0, c)


def lag_forecast(p, c: Ctx, fname: str = "crd") -> np.ndarray:
    """LAGF: per stock, regress e[s] on F[s-2], F[s-3] and F[s-4] + F[s-5] + F[s-6]
    (winsorised purged factor, with a constant) over the 504 sessions through the refit row
    t0 - 1 (every 21 sessions); shrink each slope to its SIC2 median by its standard error;
    the forecast for the return earned after the close of t is c1 F[t-1] + c2 F[t-2] +
    c3 (F[t-5] + F[t-4] + F[t-3])."""

    def f():
        e = _e(p, c)
        F = _winsor(factor(p, c, fname))
        T, N = e.shape
        X = np.column_stack(
            [
                np.ones(T),
                ops.delay(F[:, None], 2)[:, 0],
                ops.delay(F[:, None], 3)[:, 0],
                ops.delay(ops.ts_sum(F[:, None], 3, 3), 4)[:, 0],
            ]
        )
        coefs = np.full((T, N, 3), np.nan, dtype=np.float32)
        sic, univ = c.sic, c.univ
        minn = int(0.6 * EXPO_WIN)
        for t0 in range(0, T, EXPO_REFIT):
            lo = t0 - EXPO_WIN
            if lo < 0:
                continue
            y = np.asarray(e[lo:t0], dtype=np.float64)
            Xw = X[lo:t0]
            M = (np.isfinite(y) & np.isfinite(Xw).all(axis=1)[:, None]).astype(np.float64)
            Xw0 = np.nan_to_num(Xw)
            y0 = np.where(M > 0, y, 0.0)
            n = M.sum(axis=0)
            XtX = np.einsum("tn,ti,tj->nij", M, Xw0, Xw0)
            Xty = np.einsum("tn,ti->ni", y0, Xw0)
            yty = (y0 * y0).sum(axis=0)
            good = n >= minn
            XtX[~good] = np.eye(4)
            try:
                inv = np.linalg.inv(XtX)
            except np.linalg.LinAlgError:
                continue
            b = np.einsum("nij,nj->ni", inv, Xty)
            s2 = (yty - (b * Xty).sum(axis=1)) / np.maximum(n - 4, 1)
            se = np.sqrt(np.maximum(s2[:, None], 0) * np.diagonal(inv, axis1=1, axis2=2))
            good &= np.isfinite(b).all(axis=1) & (se[:, 1:] > 0).all(axis=1)
            m = good & univ[t0]
            if m.sum() < 30:
                continue
            g = sic[t0].astype(np.int64)
            for j in range(1, 4):
                bj, sej = b[:, j], se[:, j]
                mind = np.full(N, float(np.median(bj[m])))
                for s in np.unique(g[m]):
                    if s < 0:
                        continue
                    gm = m & (g == s)
                    if gm.sum() >= 5:
                        mind[g == s] = np.median(bj[gm])
                vb = float(np.var(bj[m]))
                tau2 = max(vb - float(np.mean(sej[m] ** 2)), 0.1 * vb)
                w = tau2 / (tau2 + sej**2)
                coefs[t0 : t0 + EXPO_REFIT, :, j - 1] = np.where(
                    good, w * bj + (1 - w) * mind, np.nan
                )
        f1 = ops.delay(F[:, None], 1)[:, 0]
        f2 = ops.delay(F[:, None], 2)[:, 0]
        f3 = ops.delay(ops.ts_sum(F[:, None], 3, 3), 3)[:, 0]
        return (
            coefs[:, :, 0] * f1[:, None]
            + coefs[:, :, 1] * f2[:, None]
            + coefs[:, :, 2] * f3[:, None]
        ).astype(np.float32)

    return c.get(f"r2ma_lagf_{fname}", f)


def _baa_wide(p, c: Ctx) -> np.ndarray:
    """(T,) True where the latest BAA10Y known at the decision is above its median over the
    504 decisions before."""

    def f():
        b = _baak(p, c)[:, 2]
        out = np.zeros(len(b), dtype=np.float64)
        for t in range(1, len(b)):
            w = b[max(0, t - 504) : t]
            w = w[np.isfinite(w)]
            out[t] = float(len(w) >= 252 and b[t] > np.median(w))
        return out

    return c.get("r2ma_baa_wide", f) > 0


@_reg("level_ctrl", "control: the within-industry credit exposure Bw(CRD) alone, no shock "
      "(its P&L is the credit-beta book the main score times)", horizon="")  # fmt: skip
def _ma4_level(p, c):
    return exposure(p, c, "crd")


@_reg("level_hyp_ctrl", "control: the exposure to HYG purged of SPY and TLT alone, no shock",
      horizon="")  # fmt: skip
def _ma4_level_hyp(p, c):
    return exposure(p, c, "hyp")


@_reg("lagf", "lag-beta forecast: per-stock slopes of e on the credit factor 2, 3 and 4-6 "
      "sessions earlier, shrunk to the SIC2 median, applied to the last sessions' credit moves")  # fmt: skip
def _ma4_lagf(p, c):
    return lag_forecast(p, c, "crd")


@_reg("vix", "IMP_orth(CRD; 3) with the credit factor purged of the VIX log change as well "
      "as SPY (exposure and shock)")  # fmt: skip
def _ma4_vix(p, c):
    return imp(p, c, "crdv", 3)


@_reg("baa", "IMP_orth(-dBAA10Y; 3): the Moody's Baa spread change (FRED; the news known over the "
      "last 3 decisions by publication date) in place of HYG - IEF")  # fmt: skip
def _ma4_baa(p, c):
    return imp(p, c, "baa", 3)


@_reg("wide", "main score only on days when BAA10Y is above its trailing median (wide "
      "spreads); flat otherwise", gated=True)  # fmt: skip
def _ma4_wide(p, c):
    return _day_gate(imp(p, c, "crd", 3), _baa_wide(p, c), c)


def _half_s(c: Ctx) -> np.ndarray:
    """Half S: the less liquid half of the universe by 63-session dollar volume through t-1."""
    return c.get("r2ma_half_s", lambda: ops.delay(c.liq_rank(63), 1) < 0)


@_reg("onrev_ctrl", "control: minus the stock's industry-relative overnight return of t (the "
      "overnight reversal that the open form's orthogonalisation can pick up)", horizon="1d")  # fmt: skip
def _ma4_onrev(p, c):
    return -_rel(c, c.lr_on)


@_reg("on_plain", "open form without the orthogonalisation: Bw(CRD) x the overnight credit "
      "shock of t", horizon="1-3d")  # fmt: skip
def _ma4_on_plain(p, c):
    return exposure(p, c, "crd") * shock_on(p, c)[:, None].astype(np.float32)


@_reg("on_o1530", "open form orthogonal to the stock's industry-relative move to 15:30 (the "
      "move it has made by the decision) instead of its overnight move", horizon="1-3d")  # fmt: skip
def _ma4_on_o1530(p, c):
    v = exposure(p, c, "crd") * shock_on(p, c)[:, None].astype(np.float32)
    return _orth(v, [_x1530_rel(c)], c.univ)


@_reg("level_small_ctrl", "control: Bw(CRD) alone in half S (the less liquid half)",
      horizon="", gated=True)  # fmt: skip
def _ma4_level_small(p, c):
    return ops.gate(exposure(p, c, "crd"), _half_s(c))


@_reg("k1_small", "IMP_orth(CRD; 1) in half S only (the catalogue expects slower reaction "
      "there)", gated=True)  # fmt: skip
def _ma4_k1_small(p, c):
    return ops.gate(imp(p, c, "crd", 1), _half_s(c))


@_reg("mkt", "IMP_orth(CRD; 3) with the un-demeaned exposure, neutralised to the market (and "
      "styles) only, so industries that load on credit can lag it too",
      neutral="market+style")  # fmt: skip
def _ma4_mkt(p, c):
    return imp(p, c, "crd", 3, demean=False)


@_reg("baa_k1", "IMP_orth(-dBAA10Y; 1): the news known at the last decision only")
def _ma4_baa_k1(p, c):
    return imp(p, c, "baa", 1)


@_reg("baa_k5", "IMP_orth(-dBAA10Y; 5)")
def _ma4_baa_k5(p, c):
    return imp(p, c, "baa", 5)


@_reg("baa_plain", "plain IMP(-dBAA10Y; 3), not orthogonal to the own move")
def _ma4_baa_plain(p, c):
    return imp(p, c, "baa", 3, orth=False)


@_reg("level_baa_ctrl", "control: the exposure to the purged Baa spread change alone",
      horizon="")  # fmt: skip
def _ma4_level_baa(p, c):
    return exposure(p, c, "baa")


@_reg("mkt_k1", "IMP_orth(CRD; 1), un-demeaned exposure, market (and style) neutral",
      neutral="market+style")  # fmt: skip
def _ma4_mkt_k1(p, c):
    return imp(p, c, "crd", 1, demean=False)


@_reg("mkt_k5", "IMP_orth(CRD; 5), un-demeaned exposure, market (and style) neutral",
      neutral="market+style")  # fmt: skip
def _ma4_mkt_k5(p, c):
    return imp(p, c, "crd", 5, demean=False)


# --------------------------------------------------------------------------- MA15
#
# MA15 ``overnight_macro_gap``: most macro news arrives outside US hours (08:30 releases,
# foreign sessions, central banks). Macro ETFs reprice at the open in liquid, closely watched
# markets; a stock's own open is set in a thin auction by people who watch the stock, so its
# macro exposure is under-reflected at the open and through the day. At 15:30 the ETFs'
# overnight moves and the stock's own move are known. Report:
# docs/alpha_research/reports/macro_etf/MA15.md.
#
# Inputs, through ``Ctx.get`` keys so the look-ahead checks can seed them: ``r2ma15_etf_x``
# (full-day log return of the row), ``r2ma15_etf_xon`` (previous close to the open of the
# row, with split and dividend: known at 09:30) and ``r2ma15_etf_x1530`` (close of t-1 to
# 15:30 of t; NaN for IEF, UUP and VXX, which have no intraday data), columns ``ETF15``.
# VXX is the original ETN through its last bar (2019-01-29), then the series-B note
# (security VXXB@2018-01-18), each on its own closes (no splice return).
#
# Factors (catalogue tags): DUR = g_TLT, CRD = g_HYG - g_IEF, OIL = g_USO, GLD = g_GLD,
# USD = g_UUP, VOL = g_VXX; each purged of SPY with the trailing 252-session slope through
# s-1 (daily on daily; overnight on SPY's overnight; the 15:30 move with the daily slope).
# The overnight and 15:30 shocks are winsorised at +-3 trailing deviations.
#
# Exposure ``[joint]``: one ridge regression per stock of 5-session sums of ``e`` on the 5-sums
# of the purged factors (penalty 0.1 x the mean diagonal of the centred X'X), 504 sessions
# ending EXPO_GAP + 1 sessions before the refit row (every 21 sessions), at least 60% valid;
# each coefficient shrunk to its SIC2 median by its (ridge sandwich) standard error x sqrt 5.
#
# ``e_on`` / ``e_1530``: the stock's overnight (or close-to-15:30) return minus b x the market's
# and c x (leave-one-out SIC2 industry - market), (b, c) the same 252-session fit through t-1
# as ``e`` (``px_risk.resid``), market and industry equal-weighted over the members.
#
# Look-back: refit hold 21 + gap 6 + exposure window 504 + 5-sums back to the oldest window
# row, whose purged factor and residual each read 252 sessions before it: about 790
# sessions, inside the 1,008 cap.

ETF15 = ("SPY", "TLT", "HYG", "IEF", "USO", "GLD", "UUP", "VXX", "FXE")
_J15 = {k: j for j, k in enumerate(ETF15)}
F15 = {
    "dur": ("TLT", None), "crd": ("HYG", "IEF"), "oil": ("USO", None),
    "gld": ("GLD", None), "usd": ("UUP", None), "vol": ("VXX", None),
    "usdx": (None, "FXE"),  # the dollar as minus the euro trust (catalogue variant)
}  # fmt: skip
J5 = ("dur", "crd", "oil", "gld", "usd")
J6 = J5 + ("vol",)
J5X = ("dur", "crd", "oil", "gld", "usdx")
HAS_1530 = ("dur", "oil", "gld")  # factors whose ETFs (TLT, USO, GLD) have a 15:30 price
_ETF15_MEMO: dict[tuple, dict[str, np.ndarray]] = {}


def _etf15_load(p) -> dict[str, np.ndarray]:
    """(T, len(ETF15)) log returns ``x``, ``xon`` and ``x1530`` of ``ETF15`` on the panel's
    sessions (see the MA15 block comment)."""
    key = (p.T, str(p.dates[0]), str(p.dates[-1]))
    if key in _ETF15_MEMO:
        return _ETF15_MEMO[key]
    import polars as pl

    from veyra import config
    from veyra.clean import prices
    from veyra.research import snapshot

    tm = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    vx = tm.filter(pl.col("ticker") == "VXX").sort("start_date")
    vx_old, vx_new = vx["security_id"][0], vx["security_id"][-1]
    vx_end = np.datetime64(vx["end_date"][0], "D")
    ids = snapshot.etf_ids([k for k in ETF15 if k != "VXX"])
    missing = [k for k in ETF15 if k != "VXX" and k not in ids]
    if missing:
        raise KeyError(f"ETFs without a security_id: {missing}")
    lab = dict(ids) | {"VXX_old": vx_old, "VXX_new": vx_new}
    ser = snapshot.etf_series(p, lab)
    first = p.dates[0].astype("datetime64[D]").item()
    last = p.dates[-1].astype("datetime64[D]").item()
    sel = pl.Series(sorted(set(lab.values())), dtype=pl.String).implode()
    bars = (
        prices.scan_research()
        .filter(pl.col("security_id").is_in(sel) & pl.col("date").is_between(first, last))
        .sort("security_id", "date")
        .with_columns(pl.col("close_clean").shift(1).over("security_id").alias("_pc"))
        .with_columns(
            pl.when(pl.col("ret").is_not_null() & (pl.col("open") > 0))
            .then((pl.col("open") * pl.col("split_factor") + pl.col("dividend")) / pl.col("_pc"))
            .alias("_on")
        )
        .select("security_id", "date", "_on")
        .collect()
    )
    dates = p.dates.astype("datetime64[D]")
    pos = {d: i for i, d in enumerate(dates.tolist())}

    def one(label):
        s = ser[label]
        with np.errstate(invalid="ignore", divide="ignore"):
            x, x15 = np.log1p(s["ret"]), np.log1p(s["r_1530"])
        xon = np.full(p.T, np.nan)
        b = bars.filter(pl.col("security_id") == lab[label])
        rows = np.array([pos.get(d, -1) for d in b["date"].to_list()], dtype=np.int64)
        ok = rows >= 0
        v = b["_on"].cast(pl.Float64).fill_null(np.nan).to_numpy()
        with np.errstate(invalid="ignore", divide="ignore"):
            xon[rows[ok]] = np.log(v[ok])
        return x, xon, x15

    out = {k: np.full((p.T, len(ETF15)), np.nan) for k in ("x", "xon", "x1530")}
    for j, k in enumerate(ETF15):
        if k == "VXX":
            old, new = one("VXX_old"), one("VXX_new")
            use_old = dates <= vx_end
            got = [np.where(use_old, a, b) for a, b in zip(old, new, strict=True)]
        else:
            got = one(k)
        for kind, v in zip(("x", "xon", "x1530"), got, strict=True):
            out[kind][:, j] = v
    out["x1530"][:, [_J15["IEF"], _J15["UUP"], _J15["VXX"], _J15["FXE"]]] = np.nan
    _ETF15_MEMO.clear()
    _ETF15_MEMO[key] = out
    return out


def _etf15(p, c: Ctx, kind: str) -> np.ndarray:
    return c.get(f"r2ma15_etf_{kind}", lambda: _etf15_load(p)[kind])


def _raw15(p, c: Ctx, kind: str, tag: str) -> np.ndarray:
    x = _etf15(p, c, kind)
    a, b = F15[tag]
    if a is None:
        return -x[:, _J15[b]]
    v = x[:, _J15[a]]
    return v - x[:, _J15[b]] if b else v


def fac15(p, c: Ctx, tag: str) -> np.ndarray:
    """(T,) daily factor ``tag`` purged of g_SPY (full-day data of the row: use through t-1)."""
    return c.get(
        f"r2ma15_f_{tag}",
        lambda: _purge(_raw15(p, c, "x", tag), [_etf15(p, c, "x")[:, _J15["SPY"]]]),
    )


def fac15_on(p, c: Ctx, tag: str) -> np.ndarray:
    """(T,) overnight factor shock of the row (known at its open): the overnight factor
    return purged of SPY's overnight return (slope from overnight returns through t-1),
    winsorised at +-3 of its trailing deviation."""

    def f():
        y = _raw15(p, c, "xon", tag)
        return _winsor(_purge(y, [_etf15(p, c, "xon")[:, _J15["SPY"]]]))

    return c.get(f"r2ma15_fon_{tag}", f)


def fac15_1530(p, c: Ctx, tag: str) -> np.ndarray:
    """(T,) factor move from the close of t-1 to 15:30 of t, purged of SPY's move with the
    daily slope (through t-1), winsorised at +-3 trailing deviations of the daily purged
    factor; the overnight shock for the factors without a 15:30 price."""
    if tag not in HAS_1530:
        return fac15_on(p, c, tag)

    def f():
        b = _roll_ols(_raw15(p, c, "x", tag), [_etf15(p, c, "x")[:, _J15["SPY"]]])[:, 0]
        s = _raw15(p, c, "x1530", tag) - b * _etf15(p, c, "x1530")[:, _J15["SPY"]]
        return _winsor(s, fac15(p, c, tag))

    return c.get(f"r2ma15_f1530_{tag}", f)


def expo15(p, c: Ctx, tags: tuple[str, ...] = J5) -> dict[str, np.ndarray]:
    """Joint shrunk exposures of ``e`` to the purged factors ``tags``, per refit block:
    ``B`` and ``med`` (its SIC2 median), (R, N, K) float32, block r = rows r*21 .. r*21+20
    (``Bw = B - med``). Block r uses data through row r*21 - EXPO_GAP - 1."""

    def f():
        e = _e(p, c)
        F = np.column_stack([fac15(p, c, t) for t in tags])
        e5 = ops.ts_sum(e, SUM, SUM)
        F5 = ops.ts_sum(F, SUM, SUM)
        T, N = e.shape
        K = len(tags)
        R = (T + EXPO_REFIT - 1) // EXPO_REFIT
        B = np.full((R, N, K), np.nan, dtype=np.float32)
        MED = np.full((R, N, K), np.nan, dtype=np.float32)
        sic, univ = c.sic, c.univ
        minn = int(0.6 * EXPO_WIN)
        eye = np.eye(K)
        for r, t0 in enumerate(range(0, T, EXPO_REFIT)):
            hi = t0 - EXPO_GAP
            lo = hi - EXPO_WIN
            if lo < 0:
                continue
            X = F5[lo:hi]
            xok = np.isfinite(X).all(axis=1)
            y = np.asarray(e5[lo:hi], dtype=np.float64)
            M = (np.isfinite(y) & xok[:, None]).astype(np.float64)
            X0 = np.where(xok[:, None], X, 0.0)
            y0 = np.where(M > 0, y, 0.0)
            n = M.sum(axis=0)
            good = n >= minn
            if good.sum() < 30:
                continue
            Mg, yg, ng = M[:, good], y0[:, good], n[good]
            sx = Mg.T @ X0
            sy = yg.sum(axis=0)
            sxx = np.empty((len(ng), K, K))
            for i in range(K):
                for j in range(i, K):
                    sxx[:, i, j] = sxx[:, j, i] = Mg.T @ (X0[:, i] * X0[:, j])
            Sxx = sxx - sx[:, :, None] * sx[:, None, :] / ng[:, None, None]
            Sxy = yg.T @ X0 - sx * sy[:, None] / ng[:, None]
            Syy = (yg * yg).sum(axis=0) - sy * sy / ng
            lam = 0.1 * np.diagonal(Sxx, axis1=1, axis2=2).mean(axis=1)
            Ainv = np.linalg.inv(Sxx + lam[:, None, None] * eye)
            b = np.einsum("gij,gj->gi", Ainv, Sxy)
            rss = Syy - 2 * (b * Sxy).sum(axis=1) + np.einsum("gi,gij,gj->g", b, Sxx, b)
            s2 = np.maximum(rss, 0) / np.maximum(ng - K - 1, 1)
            V = s2[:, None, None] * (Ainv @ Sxx @ Ainv)
            se = np.sqrt(np.maximum(np.diagonal(V, axis1=1, axis2=2), 0)) * np.sqrt(SUM)
            bf = np.full((N, K), np.nan)
            sef = np.full((N, K), np.nan)
            bf[good], sef[good] = b, se
            ok = good & np.isfinite(bf).all(axis=1) & (sef > 0).all(axis=1)
            m = ok & univ[t0]
            if m.sum() < 30:
                continue
            g = sic[t0].astype(np.int64)
            for k in range(K):
                bk, sek = bf[:, k], sef[:, k]
                mind = np.full(N, float(np.median(bk[m])))
                for s in np.unique(g[m]):
                    if s < 0:
                        continue
                    gm = m & (g == s)
                    if gm.sum() >= 5:
                        mind[g == s] = np.median(bk[gm])
                vb = float(np.var(bk[m]))
                tau2 = max(vb - float(np.mean(sek[m] ** 2)), 0.1 * vb)
                w = tau2 / (tau2 + sek**2)
                B[r, :, k] = np.where(ok, w * bk + (1 - w) * mind, np.nan)
                MED[r, :, k] = mind
        return {"B": B, "med": MED}

    return c.get("r2ma15_expo_" + "_".join(tags), f)


def imp15(p, c: Ctx, shocks: dict[str, np.ndarray], tags: tuple[str, ...] = J5,
          demean: bool = True) -> np.ndarray:  # fmt: skip
    """(T, N) implied move sum_F Bw_F(row's exposure block) x shock_F[row] over the factors
    in ``shocks`` ({tag: (T,) shock}); a missing shock counts 0 when at least one is there
    (NaN on rows with none). ``demean`` False: the un-demeaned B."""
    d = expo15(p, c, tags)
    T = p.T
    idx = np.arange(T) // EXPO_REFIT
    out = np.zeros(p.ret.shape, dtype=np.float32)
    have = np.zeros(T, dtype=bool)
    for tag, S in shocks.items():
        k = tags.index(tag)
        Bk = d["B"][idx, :, k]
        if demean:
            Bk = Bk - d["med"][idx, :, k]
        have |= np.isfinite(S)
        out += Bk * np.nan_to_num(S).astype(np.float32)[:, None]
    out[~have] = np.nan
    return out


def _coefs15(p, c: Ctx) -> tuple[np.ndarray, np.ndarray]:
    """(b, c) of ``px_risk.resid`` (no-intercept 252-session OLS of the stock's return on the
    market and industry-minus-market, fitted through s-1), float32 (T, N) each."""

    def f():
        r, ind, m = _pr._r(p, c), _pr._ind_loo(p, c), c.mkt
        cb_all = np.full(r.shape, np.nan, dtype=np.float32)
        cc_all = np.full(r.shape, np.nan, dtype=np.float32)
        x1 = np.broadcast_to(m[:, None], r.shape)
        fit, min_n = 252, 120
        for j0 in range(0, r.shape[1], _pr._BLOCK):
            sl = slice(j0, j0 + _pr._BLOCK)
            y = np.asarray(r[:, sl], dtype=np.float64)
            a = np.asarray(x1[:, sl], dtype=np.float64)
            b_ = np.asarray(ind[:, sl], dtype=np.float64) - a
            ok = np.isfinite(y) & np.isfinite(b_)
            yv, av, bv = (np.where(ok, v, 0.0) for v in (y, a, b_))
            n = ops._rolling_sum(ok.astype(np.float64), fit)
            saa = ops._rolling_sum(av * av, fit)
            sbb = ops._rolling_sum(bv * bv, fit)
            sab = ops._rolling_sum(av * bv, fit)
            say = ops._rolling_sum(av * yv, fit)
            sby = ops._rolling_sum(bv * yv, fit)
            det = saa * sbb - sab * sab
            with np.errstate(invalid="ignore", divide="ignore"):
                cb = (sbb * say - sab * sby) / det
                cc = (saa * sby - sab * say) / det
            bad = (n < min_n) | ~np.isfinite(cb) | ~np.isfinite(cc)
            cb[bad], cc[bad] = np.nan, np.nan
            cb_all[:, sl] = ops.delay(cb, 1)
            cc_all[:, sl] = ops.delay(cc, 1)
        return {"b": cb_all, "c": cc_all}

    d = c.get("r2ma15_coefs", f)
    return d["b"], d["c"]


def _e_now(p, c: Ctx, r: np.ndarray, key: str) -> np.ndarray:
    """(T, N) residual of a same-row partial return ``r`` (simple; overnight or to 15:30):
    r - b m - c (ind - m), m the equal-weighted mean of r over the members, ind its
    leave-one-out SIC2 mean (at least 5 others, else m), (b, c) from ``_coefs15``."""

    def f():
        cb, cc = _coefs15(p, c)
        sic, mem = c.sic, p.member
        out = np.full(r.shape, np.nan, dtype=np.float32)
        for t in range(r.shape[0]):
            rt = np.asarray(r[t], dtype=np.float64)
            ok = mem[t] & np.isfinite(rt) & (sic[t] >= 0)
            if ok.sum() < 30:
                continue
            m = float(rt[ok].mean())
            g = sic[t, ok].astype(np.int64)
            s = np.bincount(g, weights=rt[ok], minlength=100)
            n = np.bincount(g, minlength=100).astype(np.float64)
            gi = np.clip(sic[t].astype(np.int64), 0, None)
            si = np.where(ok, s[gi] - np.nan_to_num(rt), s[gi])
            ni = np.where(ok, n[gi] - 1, n[gi])
            with np.errstate(invalid="ignore", divide="ignore"):
                ind = np.where((sic[t] >= 0) & (ni >= 5), si / ni, m)
            out[t] = rt - cb[t] * m - cc[t] * (ind - m)
        return out

    return c.get(key, f)


def e_on15(p, c: Ctx) -> np.ndarray:
    """Overnight residual e_on of the row (known at its open)."""
    return _e_now(p, c, p.r_on, "r2ma15_e_on")


def e_1530_15(p, c: Ctx) -> np.ndarray:
    """Residual of the close(t-1) -> 15:30 return of t (known at the decision)."""
    return _e_now(p, c, c.r_1530, "r2ma15_e_1530")


def shocks_on(p, c: Ctx, tags: tuple[str, ...] = J5) -> dict[str, np.ndarray]:
    return {t: fac15_on(p, c, t) for t in tags}


def _ma15_size(p, c: Ctx) -> np.ndarray:
    """(T,) root-mean-square of the five overnight shocks in units of their trailing
    252-session deviations (through t-1)."""

    def f():
        z = [fac15_on(p, c, t) / _sd(fac15_on(p, c, t)) for t in J5]
        with np.errstate(invalid="ignore"):
            return np.sqrt(np.nanmean(np.column_stack(z) ** 2, axis=1))

    return c.get("r2ma15_size", f)


REL_ALL = (9, 10, 46, 50, 53)  # FRED release ids: retail sales, CPI, PPI, employment, GDP


def _ma15_release(p, c: Ctx, ids: tuple[int, ...] = REL_ALL) -> np.ndarray:
    """(T,) 1.0 on sessions with a pre-open (08:30) headline release known that day:
    by default employment, CPI, PPI, retail sales, GDP (``releases.parquet``, FRED release
    ids ``ids``)."""

    def f():
        import polars as pl

        from veyra import config

        last = p.dates[-1].astype("datetime64[D]").item()
        r = pl.read_parquet(config.DATA_DIR / "clean" / "macro" / "releases.parquet").filter(
            pl.col("release_id").is_in(list(ids))
            & (pl.col("time_et") == "08:30")
            & (pl.col("known") == pl.col("date"))
            & (pl.col("date") <= last)
        )
        kn = set(r["known"].to_list())
        return np.array([float(d in kn) for d in p.dates.astype("datetime64[D]").tolist()])

    key = "r2ma15_release" if ids == REL_ALL else "r2ma15_release_" + "_".join(map(str, ids))
    return c.get(key, f)


_MA15 = "r2_ma15_overnight_macro_gap"
_MA15_D = (
    "Overnight macro gap: the move a stock's within-industry joint exposures to market-purged "
    "DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own "
    "open"
)


def _reg15(suffix: str, desc: str, horizon: str = "1-3d", **kw):
    name = _MA15 + (f"__{suffix}" if suffix else "")
    return alpha(name, FAMILY, "MA15", f"{_MA15_D}: {desc}", horizon=horizon, **kw)


def _ma15_imp_on(p, c, tags=J5, demean=True):
    return imp15(p, c, shocks_on(p, c, tags), J6 if "vol" in tags else J5, demean)


@_reg15("", "IMPon orthogonal to the stock's overnight residual e_on (the catalogue's main)")
def _ma15_main(p, c):
    return _orth(_ma15_imp_on(p, c), [e_on15(p, c)], c.univ)


@_reg15("o1530", "IMPon orthogonal to the stock's residual move from the close to 15:30 "
        "(what it has done by the decision)")  # fmt: skip
def _ma15_o1530(p, c):
    return _orth(_ma15_imp_on(p, c), [e_1530_15(p, c)], c.univ)


@_reg15("plain", "IMPon, not orthogonalised (benchmark)")
def _ma15_plain(p, c):
    return _ma15_imp_on(p, c)


@_reg15("nocrd", "IMPon without the CRD term (HYG's opening print), orthogonal to e_on")
def _ma15_nocrd(p, c):
    v = imp15(p, c, shocks_on(p, c, ("dur", "oil", "gld", "usd")))
    return _orth(v, [e_on15(p, c)], c.univ)


def _ma15_single(tag: str):
    @_reg15(tag, f"the {tag.upper()} term alone (joint exposure), orthogonal to e_on")
    def f(p, c):
        v = imp15(p, c, shocks_on(p, c, (tag,)))
        return _orth(v, [e_on15(p, c)], c.univ)

    return f


for _t in J5:
    _ma15_single(_t)


@_reg15("k3", "sum of the last three sessions' IMPon (today's exposures), orthogonal to the "
        "stock's residual move from the close of t-3 to the open of t")  # fmt: skip
def _ma15_k3(p, c):
    sh = {}
    for t in J5:
        s = fac15_on(p, c, t)[:, None]
        sh[t] = (s + ops.delay(s, 1) + ops.delay(s, 2))[:, 0]
    own3 = ops.delay(ops.ts_sum(_e(p, c), 2, 2), 1) + e_on15(p, c)
    return _orth(imp15(p, c, sh), [own3], c.univ)


@_reg15("big", "main only on sessions whose overnight shocks are large (root-mean-square "
        "of the five standardised shocks > 1); flat otherwise", gated=True)  # fmt: skip
def _ma15_big(p, c):
    return _day_gate(_ma15_main(p, c), _ma15_size(p, c) > 1, c)


@_reg15("mon", "main only on Mondays and sessions after a holiday (more than one calendar "
        "day since the previous session); flat otherwise", gated=True)  # fmt: skip
def _ma15_mon(p, c):
    d = p.dates.astype("datetime64[D]").astype(np.int64)
    gap = np.r_[False, np.diff(d) > 1]
    return _day_gate(_ma15_main(p, c), gap, c)


@_reg15("rel", "main only on sessions with an 08:30 headline release (employment, CPI, PPI, "
        "retail sales, GDP); flat otherwise", gated=True)  # fmt: skip
def _ma15_rel(p, c):
    return _day_gate(_ma15_main(p, c), _ma15_release(p, c) > 0, c)


@_reg15("vol", "VOL (VXX's overnight return) added to the joint exposures and the sum")
def _ma15_vol(p, c):
    return _orth(_ma15_imp_on(p, c, J6), [e_on15(p, c)], c.univ)


@_reg15("small", "main in half S only (the less liquid half)", gated=True)
def _ma15_small(p, c):
    return ops.gate(_ma15_main(p, c), _half_s(c))


@_reg15("mkt", "main with the un-demeaned exposures B, market (and style) neutral, so "
        "industries that load on the factors can lag too", neutral="market+style")  # fmt: skip
def _ma15_mkt(p, c):
    return _orth(_ma15_imp_on(p, c, demean=False), [e_on15(p, c)], c.univ)


@_reg15("f1530", "the factors' moves to 15:30 where the ETF has a 15:30 price (TLT, USO, "
        "GLD; overnight for CRD and USD), orthogonal to the stock's residual move to 15:30")  # fmt: skip
def _ma15_f1530(p, c):
    sh = {t: fac15_1530(p, c, t) for t in J5}
    return _orth(imp15(p, c, sh), [e_1530_15(p, c)], c.univ)


# ---- MA15, second round: after the first results and the pass-through diagnostic

FIN = ("dur", "crd", "usd")  # rates, credit and the dollar: exposures stock investors do not watch
COMM = ("oil", "gld")  # commodities: exposures the stock's own investors watch


def _ma15_on_orth(p, c, terms, tags=J5, demean=True, own=None):
    v = imp15(p, c, shocks_on(p, c, terms), tags, demean)
    return _orth(v, [e_on15(p, c) if own is None else own], c.univ)


@_reg15("fin", "the DUR, CRD and USD terms only (exposures the stock's investors do not "
        "watch), orthogonal to e_on")  # fmt: skip
def _ma15_fin(p, c):
    return _ma15_on_orth(p, c, FIN)


@_reg15("comm", "the OIL and GLD terms only (exposures the stock's investors watch), "
        "orthogonal to e_on")  # fmt: skip
def _ma15_comm(p, c):
    return _ma15_on_orth(p, c, COMM)


@_reg15("fin_mkt", "the DUR, CRD and USD terms with the un-demeaned exposures, market (and "
        "style) neutral", neutral="market+style")  # fmt: skip
def _ma15_fin_mkt(p, c):
    return _ma15_on_orth(p, c, FIN, demean=False)


@_reg15("usd_mkt", "the USD term alone with the un-demeaned exposure, market (and style) "
        "neutral", neutral="market+style")  # fmt: skip
def _ma15_usd_mkt(p, c):
    return _ma15_on_orth(p, c, ("usd",), demean=False)


@_reg15("usd_o1530", "the USD term alone, orthogonal to the stock's residual move to 15:30")
def _ma15_usd_o1530(p, c):
    return _ma15_on_orth(p, c, ("usd",), own=e_1530_15(p, c))


@_reg15("usdx", "the dollar as minus the euro trust's (FXE) overnight return, joint "
        "exposures with FXE in place of UUP, orthogonal to e_on")  # fmt: skip
def _ma15_usdx(p, c):
    return _ma15_on_orth(p, c, ("usdx",), J5X)


def _ma15_kn(p, c, k: int, terms=J5):
    """Sum of the last k sessions' IMPon (today's exposures), orthogonal to the stock's
    residual move from the close of t-k to the open of t."""
    sh = {}
    for t in terms:
        s = fac15_on(p, c, t)[:, None]
        sh[t] = ops.ts_sum(s, k, k)[:, 0]
    own_k = e_on15(p, c)
    if k > 1:
        own_k = ops.delay(ops.ts_sum(_e(p, c), k - 1, k - 1), 1) + own_k
    return _orth(imp15(p, c, sh), [own_k], c.univ)


@_reg15("k10", "sum of the last 10 sessions' IMPon, orthogonal to the own residual move "
        "over the same span", horizon="1-4w")  # fmt: skip
def _ma15_k10(p, c):
    return _ma15_kn(p, c, 10)


@_reg15("k21", "sum of the last 21 sessions' IMPon, orthogonal to the own residual move "
        "over the same span", horizon="1-4w")  # fmt: skip
def _ma15_k21(p, c):
    return _ma15_kn(p, c, 21)


@_reg15("usd_k3", "the USD term summed over the last 3 sessions' overnight moves, "
        "orthogonal to the own residual move over the same span")  # fmt: skip
def _ma15_usd_k3(p, c):
    return _ma15_kn(p, c, 3, ("usd",))


@_reg15("rel_fin", "``__fin`` only on sessions with an 08:30 headline release; flat "
        "otherwise", gated=True)  # fmt: skip
def _ma15_rel_fin(p, c):
    return _day_gate(_ma15_fin(p, c), _ma15_release(p, c) > 0, c)


@_reg15("rel_a", "main only on payroll and CPI release sessions; flat otherwise", gated=True)
def _ma15_rel_a(p, c):
    return _day_gate(_ma15_main(p, c), _ma15_release(p, c, (10, 50)) > 0, c)


@_reg15("rel_mkt", "``__mkt`` only on sessions with an 08:30 headline release; flat "
        "otherwise", gated=True, neutral="market+style")  # fmt: skip
def _ma15_rel_mkt(p, c):
    return _day_gate(_ma15_mkt(p, c), _ma15_release(p, c) > 0, c)


@_reg15("gap_ctrl", "control: the raw gap IMPon minus the stock's residual move to 15:30 (the "
        "catalogue warns it is mostly own-move reversal)", horizon="1d")  # fmt: skip
def _ma15_gap(p, c):
    return _ma15_imp_on(p, c) - e_1530_15(p, c)


# ---- MA15, third round: the USD and FIN terms' robustness, release days at 15:30


@_reg15("usd_level_ctrl", "control: the within-industry joint USD exposure Bw(USD) alone, no "
        "shock (the book the USD term times)", horizon="")  # fmt: skip
def _ma15_usd_level(p, c):
    d = expo15(p, c, J5)
    idx = np.arange(p.T) // EXPO_REFIT
    k = J5.index("usd")
    return d["B"][idx, :, k] - d["med"][idx, :, k]


@_reg15("usd_big", "the USD term only on sessions with a large overnight dollar shock (|z| > "
        "1); flat otherwise", gated=True)  # fmt: skip
def _ma15_usd_big(p, c):
    s = fac15_on(p, c, "usd")
    return _day_gate(_ma15_on_orth(p, c, ("usd",)), np.abs(s / _sd(s)) > 1, c)


@_reg15("usd_small", "the USD term in half S only (the less liquid half)", gated=True)
def _ma15_usd_small(p, c):
    return ops.gate(_ma15_on_orth(p, c, ("usd",)), _half_s(c))


@_reg15("fin_o1530", "the DUR, CRD and USD terms, orthogonal to the stock's residual move to "
        "15:30")  # fmt: skip
def _ma15_fin_o1530(p, c):
    return _ma15_on_orth(p, c, FIN, own=e_1530_15(p, c))


@_reg15("fin_plain", "the DUR, CRD and USD terms, not orthogonalised")
def _ma15_fin_plain(p, c):
    return imp15(p, c, shocks_on(p, c, FIN))


@_reg15("fin_k3", "the DUR, CRD and USD terms summed over the last 3 sessions' overnight "
        "moves, orthogonal to the own residual move over the same span")  # fmt: skip
def _ma15_fin_k3(p, c):
    return _ma15_kn(p, c, 3, FIN)


@_reg15("rel_f1530", "``__f1530`` (factor moves to 15:30 where available, orthogonal to the "
        "move to 15:30) only on 08:30 headline release sessions; flat otherwise", gated=True)  # fmt: skip
def _ma15_rel_f1530(p, c):
    return _day_gate(_ma15_f1530(p, c), _ma15_release(p, c) > 0, c)


@_reg15("rel_o1530", "``__o1530`` only on 08:30 headline release sessions; flat otherwise",
        gated=True)  # fmt: skip
def _ma15_rel_o1530(p, c):
    return _day_gate(_ma15_o1530(p, c), _ma15_release(p, c) > 0, c)


# ---- MA15, fourth round: robustness of the release-day 15:30 form


def _ma15_f1530_score(p, c, demean=True, orth=True):
    v = imp15(p, c, {t: fac15_1530(p, c, t) for t in J5}, J5, demean)
    return _orth(v, [e_1530_15(p, c)], c.univ) if orth else v


@_reg15("rel_f1530_mkt", "``__rel_f1530`` with the un-demeaned exposures, market (and style) "
        "neutral", gated=True, neutral="market+style")  # fmt: skip
def _ma15_rel_f1530_mkt(p, c):
    return _day_gate(_ma15_f1530_score(p, c, demean=False), _ma15_release(p, c) > 0, c)


@_reg15("rel_f1530_plain", "``__rel_f1530`` not orthogonalised to the move to 15:30",
        gated=True)  # fmt: skip
def _ma15_rel_f1530_plain(p, c):
    return _day_gate(_ma15_f1530_score(p, c, orth=False), _ma15_release(p, c) > 0, c)


@_reg15("rel_f1530_a", "``__rel_f1530`` on payroll and CPI sessions only", gated=True)
def _ma15_rel_f1530_a(p, c):
    return _day_gate(_ma15_f1530_score(p, c), _ma15_release(p, c, (10, 50)) > 0, c)


@_reg15("rel_f1530_b", "``__rel_f1530`` on PPI, retail sales and GDP sessions only",
        gated=True)  # fmt: skip
def _ma15_rel_f1530_b(p, c):
    return _day_gate(_ma15_f1530_score(p, c), _ma15_release(p, c, (9, 46, 53)) > 0, c)


@_reg15("rel_f1530_small", "``__rel_f1530`` in half S only (the less liquid half)",
        gated=True)  # fmt: skip
def _ma15_rel_f1530_small(p, c):
    rows = (_ma15_release(p, c) > 0)[:, None] & c.univ & _half_s(c)
    return ops.gate(_ma15_f1530_score(p, c), rows)


# --------------------------------------------------------------------------- MA16
#
# MA16 ``foreign_overnight_gap``: Asia and Europe trade while the US is closed; US-listed
# country ETFs open at the foreign sessions' result. A US firm that behaves like a foreign
# stock should gap with them, but its own open may under-reflect this. Report:
# docs/alpha_research/reports/macro_etf/MA16.md.
#
# Inputs, through ``Ctx.get`` keys so the look-ahead checks can seed them: ``r2ma16_etf_x``
# (full-day log total return of the row: known after its close) and ``r2ma16_etf_xon``
# (previous close to the open of the row, with split and dividend: known at 09:30), columns
# ``ETF16``, ETFs selected by security_id (one security per ticker over 2004-2021). None of
# the country ETFs has a 15:30 price, so the day's foreign move enters through the open only.
#
# Factors: country c's log return purged of g_SPY with the trailing 252-session slope through
# s-1 (daily on daily; overnight on SPY's overnight, winsorised at +-3 trailing deviations).
# ``ems`` = EEM - EFA and ``emb`` = EMB - IEF (the catalogue's EM-stress form).
#
# Exposure ``[joint]``: as MA15 (ridge of 5-session sums of ``e`` on the purged factors'
# 5-sums, 504 sessions ending EXPO_GAP + 1 before the refit row, refit every 21, shrunk to the
# SIC2 median), on the country factors. ``IMPon = sum_c Bw(c) g_c^on_perp[t]``, orthogonal
# to the stock's overnight residual ``e_on`` (MA15's ``e_on15``).
#
# Look-back: 20 (refit hold) + 5 (gap) + window + 4 (5-sums) + 252 (purge slope and the
# residual fit of the oldest row): 785 sessions at the 504 window, 981 at ``W16_LONG``.

ETF16 = ("SPY", "EFA", "EEM", "EWJ", "EWG", "FXI", "EWZ", "EMB", "IEF", "EWY", "EWT", "EWH",
         "EWA")  # fmt: skip
_J16 = {k: j for j, k in enumerate(ETF16)}
F16 = {
    "efa": ("EFA", None), "eem": ("EEM", None), "ewj": ("EWJ", None), "ewg": ("EWG", None),
    "fxi": ("FXI", None), "ewz": ("EWZ", None), "ewy": ("EWY", None), "ewt": ("EWT", None),
    "ewh": ("EWH", None), "ewa": ("EWA", None),
    "ems": ("EEM", "EFA"), "emb": ("EMB", "IEF"),
}  # fmt: skip
C6 = ("efa", "eem", "ewj", "ewg", "fxi", "ewz")  # the catalogue's six countries
ASIA = ("ewj", "fxi", "ewy", "ewt", "ewh", "ewa")  # home sessions over before the US open
# composite factors: the equal-weighted mean of the countries' log returns
F16_MEAN = {"for6": C6, "asia6": ASIA}
W16_LONG = 700  # the catalogue's [756] window, capped so the look-back stays under 1,008
_ETF16_MEMO: dict[tuple, dict[str, np.ndarray]] = {}


def _etf16_load(p) -> dict[str, np.ndarray]:
    """(T, len(ETF16)) log returns ``x`` (close to close, total) and ``xon`` (previous close
    to open, with split and dividend) of ``ETF16`` on the panel's sessions."""
    key = (p.T, str(p.dates[0]), str(p.dates[-1]))
    if key in _ETF16_MEMO:
        return _ETF16_MEMO[key]
    import polars as pl

    from veyra.clean import prices
    from veyra.research import snapshot

    ids = snapshot.etf_ids(ETF16)
    missing = [k for k in ETF16 if k not in ids]
    if missing:
        raise KeyError(f"ETFs without a security_id: {missing}")
    first = p.dates[0].astype("datetime64[D]").item()
    last = p.dates[-1].astype("datetime64[D]").item()
    sel = pl.Series(sorted(set(ids.values())), dtype=pl.String).implode()
    bars = (
        prices.scan_research()
        .filter(pl.col("security_id").is_in(sel) & pl.col("date").is_between(first, last))
        .sort("security_id", "date")
        .with_columns(pl.col("close_clean").shift(1).over("security_id").alias("_pc"))
        .with_columns(
            pl.when(pl.col("ret").is_not_null() & (pl.col("open") > 0))
            .then((pl.col("open") * pl.col("split_factor") + pl.col("dividend")) / pl.col("_pc"))
            .alias("_on")
        )
        .select("security_id", "date", "ret", "_on")
        .collect()
    )
    pos = {d: i for i, d in enumerate(p.dates.astype("datetime64[D]").tolist())}
    out = {k: np.full((p.T, len(ETF16)), np.nan) for k in ("x", "xon")}
    for j, k in enumerate(ETF16):
        b = bars.filter(pl.col("security_id") == ids[k])
        rows = np.array([pos.get(d, -1) for d in b["date"].to_list()], dtype=np.int64)
        ok = rows >= 0
        r = b["ret"].cast(pl.Float64).fill_null(np.nan).to_numpy()
        v = b["_on"].cast(pl.Float64).fill_null(np.nan).to_numpy()
        with np.errstate(invalid="ignore", divide="ignore"):
            out["x"][rows[ok], j] = np.log1p(r[ok])
            out["xon"][rows[ok], j] = np.log(v[ok])
    _ETF16_MEMO.clear()
    _ETF16_MEMO[key] = out
    return out


def _etf16(p, c: Ctx, kind: str) -> np.ndarray:
    return c.get(f"r2ma16_etf_{kind}", lambda: _etf16_load(p)[kind])


def _raw16(p, c: Ctx, kind: str, tag: str) -> np.ndarray:
    x = _etf16(p, c, kind)
    if tag in F16_MEAN:
        return np.mean([_raw16(p, c, kind, t) for t in F16_MEAN[tag]], axis=0)
    a, b = F16[tag]
    v = x[:, _J16[a]]
    return v - x[:, _J16[b]] if b else v


def fac16(p, c: Ctx, tag: str) -> np.ndarray:
    """(T,) daily factor ``tag`` purged of g_SPY (full-day data of the row: use through t-1)."""
    return c.get(
        f"r2ma16_f_{tag}",
        lambda: _purge(_raw16(p, c, "x", tag), [_etf16(p, c, "x")[:, _J16["SPY"]]]),
    )


def fac16_on(p, c: Ctx, tag: str) -> np.ndarray:
    """(T,) overnight factor shock of the row (known at its open): the overnight return
    purged of SPY's overnight return (slope from overnight returns through t-1), winsorised
    at +-3 of its trailing deviation."""

    def f():
        y = _raw16(p, c, "xon", tag)
        return _winsor(_purge(y, [_etf16(p, c, "xon")[:, _J16["SPY"]]]))

    return c.get(f"r2ma16_fon_{tag}", f)


def _joint_fit(c: Ctx, e: np.ndarray, F: np.ndarray, win: int = EXPO_WIN, ridge: float = 0.1):
    """MA15's joint shrunk exposure (``expo15``) for a given (T, K) factor matrix ``F``:
    ``B`` and ``med`` (R, N, K) float32, block r = rows r*21 .. r*21+20, fitted on the
    ``win`` rows ending EXPO_GAP + 1 before r*21. ``ridge`` x the mean diagonal of the
    centred X'X is the ridge penalty (0: OLS, the standard single-factor exposure)."""
    e5 = ops.ts_sum(e, SUM, SUM)
    F5 = ops.ts_sum(F, SUM, SUM)
    T, N = e.shape
    K = F.shape[1]
    R = (T + EXPO_REFIT - 1) // EXPO_REFIT
    B = np.full((R, N, K), np.nan, dtype=np.float32)
    MED = np.full((R, N, K), np.nan, dtype=np.float32)
    sic, univ = c.sic, c.univ
    minn = int(0.6 * win)
    eye = np.eye(K)
    for r, t0 in enumerate(range(0, T, EXPO_REFIT)):
        hi = t0 - EXPO_GAP
        lo = hi - win
        if lo < 0:
            continue
        X = F5[lo:hi]
        xok = np.isfinite(X).all(axis=1)
        y = np.asarray(e5[lo:hi], dtype=np.float64)
        M = (np.isfinite(y) & xok[:, None]).astype(np.float64)
        X0 = np.where(xok[:, None], X, 0.0)
        y0 = np.where(M > 0, y, 0.0)
        n = M.sum(axis=0)
        good = n >= minn
        if good.sum() < 30:
            continue
        Mg, yg, ng = M[:, good], y0[:, good], n[good]
        sx = Mg.T @ X0
        sy = yg.sum(axis=0)
        sxx = np.empty((len(ng), K, K))
        for i in range(K):
            for j in range(i, K):
                sxx[:, i, j] = sxx[:, j, i] = Mg.T @ (X0[:, i] * X0[:, j])
        Sxx = sxx - sx[:, :, None] * sx[:, None, :] / ng[:, None, None]
        Sxy = yg.T @ X0 - sx * sy[:, None] / ng[:, None]
        Syy = (yg * yg).sum(axis=0) - sy * sy / ng
        lam = ridge * np.diagonal(Sxx, axis1=1, axis2=2).mean(axis=1)
        Ainv = np.linalg.inv(Sxx + lam[:, None, None] * eye)
        b = np.einsum("gij,gj->gi", Ainv, Sxy)
        rss = Syy - 2 * (b * Sxy).sum(axis=1) + np.einsum("gi,gij,gj->g", b, Sxx, b)
        s2 = np.maximum(rss, 0) / np.maximum(ng - K - 1, 1)
        V = s2[:, None, None] * (Ainv @ Sxx @ Ainv)
        se = np.sqrt(np.maximum(np.diagonal(V, axis1=1, axis2=2), 0)) * np.sqrt(SUM)
        bf = np.full((N, K), np.nan)
        sef = np.full((N, K), np.nan)
        bf[good], sef[good] = b, se
        ok = good & np.isfinite(bf).all(axis=1) & (sef > 0).all(axis=1)
        m = ok & univ[t0]
        if m.sum() < 30:
            continue
        g = sic[t0].astype(np.int64)
        for k in range(K):
            bk, sek = bf[:, k], sef[:, k]
            mind = np.full(N, float(np.median(bk[m])))
            for s in np.unique(g[m]):
                if s < 0:
                    continue
                gm = m & (g == s)
                if gm.sum() >= 5:
                    mind[g == s] = np.median(bk[gm])
            vb = float(np.var(bk[m]))
            tau2 = max(vb - float(np.mean(sek[m] ** 2)), 0.1 * vb)
            w = tau2 / (tau2 + sek**2)
            B[r, :, k] = np.where(ok, w * bk + (1 - w) * mind, np.nan)
            MED[r, :, k] = mind
    return {"B": B, "med": MED}


def expo16(p, c: Ctx, tags: tuple[str, ...] = C6, win: int = EXPO_WIN) -> dict:
    """Joint shrunk exposures of ``e`` to the purged country factors ``tags`` (``_joint_fit``:
    ridge for several factors, OLS for one)."""

    def f():
        F = np.column_stack([fac16(p, c, t) for t in tags])
        return _joint_fit(c, _e(p, c), F, win, ridge=0.1 if len(tags) > 1 else 0.0)

    key = "r2ma16_expo_" + "_".join(tags) + ("" if win == EXPO_WIN else f"_w{win}")
    return c.get(key, f)


def imp16(p, c: Ctx, shocks: dict[str, np.ndarray], tags: tuple[str, ...] = C6,
          demean: bool = True, win: int = EXPO_WIN) -> np.ndarray:  # fmt: skip
    """(T, N) implied move sum_c Bw_c(row's exposure block) x shock_c[row] over the factors
    in ``shocks``; a missing shock counts 0 when at least one is there (NaN on rows with
    none). ``demean`` False: the un-demeaned B."""
    d = expo16(p, c, tags, win)
    idx = np.arange(p.T) // EXPO_REFIT
    out = np.zeros(p.ret.shape, dtype=np.float32)
    have = np.zeros(p.T, dtype=bool)
    for tag, S in shocks.items():
        k = tags.index(tag)
        Bk = d["B"][idx, :, k]
        if demean:
            Bk = Bk - d["med"][idx, :, k]
        have |= np.isfinite(S)
        out += Bk * np.nan_to_num(S).astype(np.float32)[:, None]
    out[~have] = np.nan
    return out


def shocks16_on(p, c: Ctx, tags: tuple[str, ...] = C6) -> dict[str, np.ndarray]:
    return {t: fac16_on(p, c, t) for t in tags}


def shocks16_close(p, c: Ctx, tags: tuple[str, ...] = C6, k: int = 1) -> dict[str, np.ndarray]:
    """Daily purged, winsorised country moves summed over t-k .. t-1 (closes through t-1)."""
    return {t: _past_sum(_winsor(fac16(p, c, t)), k) for t in tags}


def own16(p, c: Ctx, k: int) -> np.ndarray:
    """The stock's residual move from the close of t-k to the open of t: e over t-k+1 .. t-1
    plus e_on of t (k = 1: e_on alone)."""
    o = e_on15(p, c)
    return o if k == 1 else ops.delay(ops.ts_sum(_e(p, c), k - 1, k - 1), 1) + o


def shocks16_span(p, c: Ctx, tags: tuple[str, ...], k: int) -> dict[str, np.ndarray]:
    """The foreign move from the close of t-k to the open of t: the daily purged moves of
    t-k+1 .. t-1 plus the overnight shock of t."""
    on = shocks16_on(p, c, tags)
    if k == 1:
        return on
    cl = shocks16_close(p, c, tags, k - 1)
    return {t: on[t] + cl[t] for t in tags}


_MA16 = "r2_ma16_foreign_overnight_gap"
_MA16_D = (
    "Foreign overnight gap: the move a stock's within-industry exposures to market-purged "
    "country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), "
    "the part not in its own open"
)


def _reg16(suffix: str, desc: str, horizon: str = "1-3d", **kw):
    name = _MA16 + (f"__{suffix}" if suffix else "")
    return alpha(name, FAMILY, "MA16", f"{_MA16_D}: {desc}", horizon=horizon, **kw)


def _ma16_on(p, c, terms=C6, tags=C6, own=None, demean=True, win=EXPO_WIN, k=1):
    """IMPon over ``terms`` (exposures fitted jointly on ``tags``), orthogonal to ``own``
    (default: the stock's residual move over the same span as the shocks)."""
    v = imp16(p, c, shocks16_span(p, c, terms, k), tags, demean, win)
    return _orth(v, [own16(p, c, k) if own is None else own], c.univ)


@_reg16("", "joint exposures to EFA, EEM, EWJ, EWG, FXI and EWZ times their overnight shocks, "
        "orthogonal to the stock's overnight residual e_on (the catalogue's main)")  # fmt: skip
def _ma16_main(p, c):
    return _ma16_on(p, c)


@_reg16("o1530", "main orthogonal to the stock's residual move from the close to 15:30 (what "
        "it has done by the decision) instead of e_on")  # fmt: skip
def _ma16_o1530(p, c):
    return _ma16_on(p, c, own=e_1530_15(p, c))


@_reg16("plain", "IMPon of the six countries, not orthogonalised (benchmark)")
def _ma16_plain(p, c):
    return imp16(p, c, shocks16_on(p, c))


@_reg16("dev", "the EFA and EEM terms only (six-country joint exposures), orthogonal to e_on")
def _ma16_dev(p, c):
    return _ma16_on(p, c, ("efa", "eem"))


@_reg16("asia", "the EWJ and FXI terms only (their home sessions are over before the US "
        "open), six-country joint exposures, orthogonal to e_on")  # fmt: skip
def _ma16_asia(p, c):
    return _ma16_on(p, c, ("ewj", "fxi"))


@_reg16("k3", "the foreign move from the close of t-3 to the open of t (daily moves of t-2 and "
        "t-1 plus today's overnight), orthogonal to the stock's residual move over the same "
        "span")  # fmt: skip
def _ma16_k3(p, c):
    return _ma16_on(p, c, k=3)


@_reg16("w700", "main with exposures fitted over 700 sessions (the catalogue's three-year "
        "form, capped by the look-back rule)")  # fmt: skip
def _ma16_w700(p, c):
    return _ma16_on(p, c, win=W16_LONG)


@_reg16("mkt", "main with the un-demeaned exposures B, market (and style) neutral, so "
        "industries with foreign exposure can lag too", neutral="market+style")  # fmt: skip
def _ma16_mkt(p, c):
    return _ma16_on(p, c, demean=False)


@_reg16("ems", "EM-stress form: joint exposures to EEM - EFA and EMB - IEF (purged) times "
        "their overnight shocks, orthogonal to e_on")  # fmt: skip
def _ma16_ems(p, c):
    return _ma16_on(p, c, ("ems", "emb"), ("ems", "emb"))


@_reg16("small", "main in half S only (the less liquid half)", gated=True)
def _ma16_small(p, c):
    return ops.gate(_ma16_main(p, c), _half_s(c))


# ---- MA16 after the pass-through diagnosis: single composite exposures (the six-country
# joint exposures are noisy: persistence 0.47, contemporaneous slope 0.20)

FOR = ("for6",)


@_reg16("for", "one composite foreign factor (mean of the six countries' log returns, purged "
        "of SPY), OLS exposure, times its overnight shock, orthogonal to e_on")  # fmt: skip
def _ma16_for(p, c):
    return _ma16_on(p, c, FOR, FOR)


@_reg16("for_o1530", "``__for`` orthogonal to the stock's residual move to 15:30")
def _ma16_for_o1530(p, c):
    return _ma16_on(p, c, FOR, FOR, own=e_1530_15(p, c))


@_reg16("for_small", "``__for`` in half S only (the less liquid half)", gated=True)
def _ma16_for_small(p, c):
    return ops.gate(_ma16_for(p, c), _half_s(c))


@_reg16("asia6", "one composite Asian factor (mean of EWJ, FXI, EWY, EWT, EWH and EWA, purged), "
        "OLS exposure, times its overnight shock, orthogonal to e_on")  # fmt: skip
def _ma16_asia6(p, c):
    return _ma16_on(p, c, ("asia6",), ("asia6",))


@_reg16("fxi", "FXI alone (OLS exposure to purged FXI) times its overnight shock, orthogonal "
        "to e_on")  # fmt: skip
def _ma16_fxi(p, c):
    return _ma16_on(p, c, ("fxi",), ("fxi",))


@_reg16("eem", "EEM alone (OLS exposure to purged EEM) times its overnight shock, orthogonal "
        "to e_on")  # fmt: skip
def _ma16_eem(p, c):
    return _ma16_on(p, c, ("eem",), ("eem",))


@_reg16("c1", "close form: six-country joint exposures times the purged country moves of t-1 "
        "(closes), orthogonal to the stock's residual return of t-1")  # fmt: skip
def _ma16_c1(p, c):
    v = imp16(p, c, shocks16_close(p, c, C6, 1))
    return _orth(v, [own(p, c, 1)], c.univ)


@_reg16("for_c5", "close form over a week: the composite exposure times the purged foreign "
        "moves of t-5 .. t-1, orthogonal to the stock's residual return over t-5 .. t-1",
        horizon="1-2w")  # fmt: skip
def _ma16_for_c5(p, c):
    v = imp16(p, c, shocks16_close(p, c, FOR, 5), FOR)
    return _orth(v, [own(p, c, 5)], c.univ)


@_reg16("gap_ctrl", "control: the raw gap IMPon minus the stock's residual move to 15:30 "
        "(mostly own-move reversal)", horizon="1d")  # fmt: skip
def _ma16_gap(p, c):
    return imp16(p, c, shocks16_on(p, c)) - e_1530_15(p, c)


@_reg16("for_level_ctrl", "control: the within-industry composite foreign exposure Bw alone, "
        "no shock (the book the ``__for`` score times)", horizon="")  # fmt: skip
def _ma16_for_level(p, c):
    d = expo16(p, c, FOR)
    idx = np.arange(p.T) // EXPO_REFIT
    return d["B"][idx, :, 0] - d["med"][idx, :, 0]


# ---- MA16, second round: the close forms (yesterday's foreign moves) and the 3-session span


def fac16_id(p, c: Ctx, tag: str) -> np.ndarray:
    """(T,) the country move of the row's US session (open to close: full-day minus overnight
    log return), purged of SPY's open-to-close move (slope through s-1), winsorised. Full-day
    data of the row: use through t-1."""

    def f():
        spy = _etf16(p, c, "x")[:, _J16["SPY"]] - _etf16(p, c, "xon")[:, _J16["SPY"]]
        y = _raw16(p, c, "x", tag) - _raw16(p, c, "xon", tag)
        return _winsor(_purge(y, [spy]))

    return c.get(f"r2ma16_fid_{tag}", f)


def _lag1(s: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    return {t: ops.delay(v[:, None], 1)[:, 0] for t, v in s.items()}


def _ma16_close(p, c, k=1, terms=C6, tags=C6, orth=True, demean=True):
    v = imp16(p, c, shocks16_close(p, c, terms, k), tags, demean)
    return _orth(v, [own(p, c, k)], c.univ) if orth else v


@_reg16("c1_plain", "``__c1`` not orthogonalised to the stock's residual return of t-1")
def _ma16_c1_plain(p, c):
    return _ma16_close(p, c, orth=False)


@_reg16("c1on", "close form split: six-country exposures times the overnight shocks of t-1 "
        "(the foreign sessions before t-1's US open), orthogonal to the stock's residual return "
        "of t-1")  # fmt: skip
def _ma16_c1on(p, c):
    v = imp16(p, c, _lag1(shocks16_on(p, c)))
    return _orth(v, [own(p, c, 1)], c.univ)


@_reg16("c1id", "close form split: six-country exposures times the country ETFs' open-to-close "
        "moves of t-1 (US hours, purged of SPY's), orthogonal to the stock's residual return of "
        "t-1")  # fmt: skip
def _ma16_c1id(p, c):
    v = imp16(p, c, _lag1({t: fac16_id(p, c, t) for t in C6}))
    return _orth(v, [own(p, c, 1)], c.univ)


@_reg16("c2", "close form over t-2 .. t-1, orthogonal to the stock's residual return over the "
        "same sessions")  # fmt: skip
def _ma16_c2(p, c):
    return _ma16_close(p, c, 2)


@_reg16("c3", "close form over t-3 .. t-1, orthogonal to the stock's residual return over the "
        "same sessions")  # fmt: skip
def _ma16_c3(p, c):
    return _ma16_close(p, c, 3)


@_reg16("k2", "the foreign move from the close of t-2 to the open of t, orthogonal to the "
        "stock's residual move over the same span")  # fmt: skip
def _ma16_k2(p, c):
    return _ma16_on(p, c, k=2)


@_reg16("k5", "the foreign move from the close of t-5 to the open of t, orthogonal to the "
        "stock's residual move over the same span", horizon="1-5d")  # fmt: skip
def _ma16_k5(p, c):
    return _ma16_on(p, c, k=5)


def _own16_1530(p, c: Ctx, k: int) -> np.ndarray:
    """The stock's residual move from the close of t-k to 15:30 of t."""
    o = e_1530_15(p, c)
    return o if k == 1 else ops.delay(ops.ts_sum(_e(p, c), k - 1, k - 1), 1) + o


@_reg16("k3_o1530", "``__k3`` orthogonal to the stock's residual move from the close of t-3 to "
        "15:30 of t (what it has done by the decision)")  # fmt: skip
def _ma16_k3_o1530(p, c):
    return _ma16_on(p, c, k=3, own=_own16_1530(p, c, 3))


@_reg16("k3_small", "``__k3`` in half S only (the less liquid half)", gated=True)
def _ma16_k3_small(p, c):
    return ops.gate(_ma16_k3(p, c), _half_s(c))


@_reg16("k3_mkt", "``__k3`` with the un-demeaned exposures B, market (and style) neutral",
        neutral="market+style")  # fmt: skip
def _ma16_k3_mkt(p, c):
    return _ma16_on(p, c, k=3, demean=False)


@_reg16("k3_w700", "``__k3`` with exposures fitted over 700 sessions")
def _ma16_k3_w700(p, c):
    return _ma16_on(p, c, k=3, win=W16_LONG)


@_reg16("for_k3", "``__k3`` with the composite foreign factor (OLS exposure)")
def _ma16_for_k3(p, c):
    return _ma16_on(p, c, FOR, FOR, k=3)


@_reg16("fxi_k3", "``__k3`` with FXI alone (OLS exposure)")
def _ma16_fxi_k3(p, c):
    return _ma16_on(p, c, ("fxi",), ("fxi",), k=3)


# ---- MA16, third round: which countries carry the 3-session form, and the attention test
# (the pass-through is absorbed by 15:30 on days with large foreign moves; the next-day
# continuation comes from ordinary days)


@_reg16("k3_dev", "``__k3`` with the EFA and EEM terms only (six-country joint exposures)")
def _ma16_k3_dev(p, c):
    return _ma16_on(p, c, ("efa", "eem"), k=3)


@_reg16("k3_asia", "``__k3`` with the EWJ and FXI terms only (six-country joint exposures)")
def _ma16_k3_asia(p, c):
    return _ma16_on(p, c, ("ewj", "fxi"), k=3)


def _ma16_span_size(p, c: Ctx, k: int = 3) -> np.ndarray:
    """(T,) root-mean-square over the six countries of the span shock (close of t-k to the
    open of t) in units of its trailing deviation (daily deviation x sqrt k, through t-1)."""

    def f():
        sp = shocks16_span(p, c, C6, k)
        z = [sp[t] / (_sd(fac16(p, c, t)) * np.sqrt(k)) for t in C6]
        with np.errstate(invalid="ignore"):
            return np.sqrt(np.nanmean(np.column_stack(z) ** 2, axis=1))

    return c.get(f"r2ma16_span_size{k}", f)


def _trailing_q(x: np.ndarray, q: float, w: int = 252, minp: int = 126) -> np.ndarray:
    """(T,) the q-quantile of x over the ``w`` rows through t-1."""
    out = np.full(len(x), np.nan)
    for t in range(minp, len(x)):
        v = x[max(0, t - w) : t]
        v = v[np.isfinite(v)]
        if len(v) >= minp:
            out[t] = np.quantile(v, q)
    return out


@_reg16("k3_calm", "``__k3`` on sessions whose span shock is not large (root-mean-square "
        "standardised size at or below its trailing 252-session two-thirds quantile); flat on "
        "the others (large foreign moves are attended to and absorbed by 15:30)",
        gated=True)  # fmt: skip
def _ma16_k3_calm(p, c):
    z = _ma16_span_size(p, c, 3)
    return _day_gate(_ma16_k3(p, c), z <= _trailing_q(z, 2 / 3), c)


# --------------------------------------------------------------------------- MA21
#
# MA21 ``release_morning_gap``: an 08:30 release moves bonds and index futures before the
# open; TLT's overnight return that morning is the market's own measure of the surprise. Each
# stock has a typical response to that kind of surprise, measured on release days. Where the
# stock's own move falls short of it, the rest should follow over the next sessions. Report:
# docs/alpha_research/reports/macro_etf/MA21.md.
#
# Events (``r2ma21_rel``, (T, 5), seedable): the headline days of payrolls, CPI, PPI, retail
# sales and the advance GDP estimate (``REL21``): for each observation period of the series,
# the ``known`` session of its first vintage (ALFRED, non-backfill rows only). All five are
# 08:30 ET releases, so ``known`` is the release day (a release on a holiday, such as payrolls
# on Good Friday, counts on the next session, whose open holds it).
#
# Shocks (MA15's helpers, ETFs by security_id): TLT's overnight return purged of SPY's
# overnight return (``fac15_on``), its close-to-15:30 move purged with the daily slope
# (``fac15_1530``), and the full-day purged return of past days (``fac15``), each winsorised.
#
# Event exposure ``B^E``: per stock, the OLS slope of the event day's residual ``e`` on the
# event day's TLT shock over the last ``EV21_N`` event days before t (at least ``EV21_MIN``
# valid, none older than ``EV21_SPAN`` sessions), shrunk to its SIC2 median by its standard
# error as the standard exposure; ``Bw^E = B^E - median``. Only full-day data of earlier event
# days enters, so row t's exposure uses closes through t-1.
#
# Look-back: ``EV21_SPAN`` (600) + 252 for the residual fit and the purge slope of the oldest
# event: about 852 sessions; the per-type form (30 events of one kind, span 680) about 932.

REL21 = ("PAYEMS", "CPIAUCSL", "PPIACO", "RSAFS", "GDPC1")  # payrolls, CPI, PPI, retail, GDP
REL21_A = (0, 1)  # payrolls and CPI (the catalogue's A-days without the FOMC)
EV21_N = 100  # event days in the exposure window (about 20 months)
EV21_MIN = 60
EV21_SPAN = 600  # sessions: no event older than this enters an exposure
EV21_N_TYPE = 30  # per release type (the catalogue's 36, capped by the look-back rule)
EV21_SPAN_TYPE = 680


def _rel21_load(p) -> np.ndarray:
    """(T, len(REL21)) 1.0 on the session at whose 15:30 the first print of an observation
    period of each series was public (``known`` of its first vintage; periods whose first
    vintage is a backfill are skipped)."""
    import polars as pl

    from veyra import config

    last = p.dates[-1].astype("datetime64[D]").item()
    v = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "macro" / "vintages.parquet")
        .filter(pl.col("series_id").is_in(list(REL21)))
        .select("series_id", "date", "realtime_start", "known", "backfill")
        .collect()
        .sort("series_id", "date", "realtime_start")
        .group_by("series_id", "date", maintain_order=True)
        .first()
        .filter(~pl.col("backfill") & (pl.col("known") <= last))
    )
    dates = p.dates.astype("datetime64[D]")
    out = np.zeros((p.T, len(REL21)))
    for j, s in enumerate(REL21):
        kn = v.filter(pl.col("series_id") == s)["known"].to_numpy().astype("datetime64[D]")
        r = np.searchsorted(dates, kn)
        out[r[r < p.T], j] = 1.0
    return out


def ev21(p, c: Ctx, types: tuple[int, ...] | None = None) -> np.ndarray:
    """(T,) bool: a headline release of one of ``types`` (indexes into ``REL21``; default
    all) is known at the 15:30 decision of the row."""
    r = c.get("r2ma21_rel", lambda: _rel21_load(p))
    cols = list(range(r.shape[1])) if types is None else list(types)
    return (r[:, cols] > 0).any(axis=1)


def tlt21(p, c: Ctx, kind: str) -> np.ndarray:
    """(T,) TLT shock of the row: ``on`` overnight (known at the open), ``1530`` close of t-1
    to 15:30 of t, ``day`` full-day (known after the close: use through t-1); each purged of
    SPY and winsorised. ``id``: open to 15:30 (15:30 minus overnight); ``split``: the open-to-
    15:30 move minus the overnight move. ``spy_on``: SPY's overnight log return, winsorised."""
    if kind == "on":
        return fac15_on(p, c, "dur")
    if kind == "1530":
        return fac15_1530(p, c, "dur")
    if kind == "day":
        return c.get("r2ma21_tlt_day", lambda: _winsor(fac15(p, c, "dur")))
    if kind == "spy_on":
        return c.get("r2ma21_spy_on", lambda: _winsor(_etf15(p, c, "xon")[:, _J15["SPY"]]))
    if kind == "id":  # TLT's purged move from the open to 15:30 of t: 15:30 minus overnight
        return fac15_1530(p, c, "dur") - fac15_on(p, c, "dur")
    if kind == "split":  # the open-to-15:30 move minus the overnight move
        return fac15_1530(p, c, "dur") - 2 * fac15_on(p, c, "dur")
    raise KeyError(kind)


def expo21(p, c: Ctx, x: str = "on", types: tuple[int, ...] | None = None,
           n_ev: int = EV21_N, span: int = EV21_SPAN, y: str = "e") -> dict[str, np.ndarray]:  # fmt: skip
    """Event exposure on the event rows of ``types`` (NaN on other rows): ``B`` and ``med``
    (its SIC2 median), (T, N) float32. Row t: OLS slope of ``y`` (``e``, the full-day
    residual; ``on``, the overnight residual) on the TLT shock ``x`` (``tlt21`` kind) over the
    last ``n_ev`` event rows before t within ``span`` sessions."""

    def f():
        ev = ev21(p, c, types)
        Y = _e(p, c) if y == "e" else e_on15(p, c)
        X = tlt21(p, c, x)
        T, N = Y.shape
        B = np.full((T, N), np.nan, dtype=np.float32)
        MED = np.full((T, N), np.nan, dtype=np.float32)
        rows = np.where(ev)[0]
        sic, univ = c.sic, c.univ
        minn = int(round(0.6 * n_ev))
        for j, t in enumerate(rows):
            past = rows[max(0, j - n_ev) : j]
            past = past[past >= t - span]
            if len(past) < minn:
                continue
            yy = np.asarray(Y[past], dtype=np.float64)
            xx = X[past]
            ok = np.isfinite(yy) & np.isfinite(xx)[:, None]
            n = ok.sum(axis=0).astype(np.float64)
            xv = np.where(ok, xx[:, None], 0.0)
            yv = np.where(ok, yy, 0.0)
            with np.errstate(invalid="ignore", divide="ignore"):
                sx, sy = xv.sum(0), yv.sum(0)
                sxx = (xv * xv).sum(0) - sx * sx / n
                sxy = (xv * yv).sum(0) - sx * sy / n
                syy = (yv * yv).sum(0) - sy * sy / n
                b = sxy / sxx
                s2 = (syy - b * sxy) / (n - 2)
                se = np.sqrt(np.maximum(s2, 0) / sxx)
            good = (n >= minn) & np.isfinite(b) & np.isfinite(se) & (se > 0)
            m = good & univ[t]
            if m.sum() < 30:
                continue
            g = sic[t].astype(np.int64)
            mind = np.full(N, float(np.median(b[m])))
            for s in np.unique(g[m]):
                if s < 0:
                    continue
                gm = m & (g == s)
                if gm.sum() >= 5:
                    mind[g == s] = np.median(b[gm])
            vb = float(np.var(b[m]))
            tau2 = max(vb - float(np.mean(se[m] ** 2)), 0.1 * vb)
            w = tau2 / (tau2 + se**2)
            B[t] = np.where(good, w * b + (1 - w) * mind, np.nan)
            MED[t] = mind
        return {"B": B, "med": MED}

    tt = "all" if types is None else "".join(map(str, types))
    return c.get(f"r2ma21_expo_{x}_{y}_{tt}_{n_ev}_{span}", f)


def expo21_dur(p, c: Ctx, demean: bool = True) -> np.ndarray:
    """(T, N) the standard all-day exposure to DUR (OLS of 5-session sums of ``e`` on the
    purged TLT return's, 504 sessions, refit every 21; MA16's ``_joint_fit`` with one factor),
    ``Bw`` or ``B``."""
    d = c.get("r2ma21_expo_dur", lambda: _joint_fit(c, _e(p, c), fac15(p, c, "dur")[:, None],
                                                    ridge=0.0))  # fmt: skip
    idx = np.arange(p.T) // EXPO_REFIT
    B = d["B"][idx, :, 0]
    return B - d["med"][idx, :, 0] if demean else B


def imp21(p, c: Ctx, shock: str = "on", demean: bool = True, **kw) -> np.ndarray:
    """(T, N) the implied move Bw^E x TLT shock on the event rows (NaN elsewhere). ``kw`` go to
    ``expo21``; ``x="dur"`` uses the standard all-day exposure instead (on every row: gate it
    with ``_hold21``)."""
    S = tlt21(p, c, shock)
    if kw.get("x") == "dur":
        return expo21_dur(p, c, demean) * S[:, None].astype(np.float32)
    d = expo21(p, c, **kw)
    B = d["B"] - d["med"] if demean else d["B"]
    return B * S[:, None].astype(np.float32)


def _hold21(p, c: Ctx, v: np.ndarray, hold: int = 1, types: tuple[int, ...] | None = None):
    """``v`` on the event rows of ``types`` for the universe names with a finite value, carried
    for ``hold`` - 1 more sessions (``ops.gate``); NaN elsewhere: no position between events."""
    rows = ev21(p, c, types)[:, None] & c.univ & np.isfinite(v)
    return ops.gate(v, rows, hold=hold - 1)


def _ma21(p, c, shock="on", own="on", hold=1, types=None, demean=True, **kw):
    """IMP (``imp21``) orthogonal to the stock's own residual move (``own``: ``on`` overnight,
    ``1530`` to 15:30, None not orthogonalised), on the event rows of ``types``, held ``hold``
    sessions."""
    v = imp21(p, c, shock, demean, **kw)
    if own is not None:
        v = _orth(v, [e_on15(p, c) if own == "on" else e_1530_15(p, c)], c.univ)
    return _hold21(p, c, v, hold, types)


_MA21 = "r2_ma21_release_morning_gap"
_MA21_D = (
    "Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, "
    "retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock "
    "times this morning's TLT shock, the part not in its own move"
)


def _reg21(suffix: str, desc: str, horizon: str = "1-2d", **kw):
    name = _MA21 + (f"__{suffix}" if suffix else "")
    return alpha(name, FAMILY, "MA21", f"{_MA21_D}: {desc}", horizon=horizon, gated=True, **kw)


@_reg21("", "event exposure (slope of the event day's e on the TLT overnight shock over the "
        "last 100 event days) x TLT's overnight shock, orthogonal to e_on, hold 2 (the "
        "catalogue's main)")  # fmt: skip
def _ma21_main(p, c):
    return _ma21(p, c, hold=2)


@_reg21("h1", "the catalogue's main held 1 session (the decision only)", horizon="1d")
def _ma21_h1(p, c):
    return _ma21(p, c)


@_reg21("plain", "the catalogue's main not orthogonalised to e_on (doubt test: own-gap "
        "reversal)")  # fmt: skip
def _ma21_plain(p, c):
    return _ma21(p, c, own=None, hold=2)


@_reg21("o1530", "the catalogue's main orthogonal to the stock's residual move to 15:30 "
        "instead of e_on, hold 1", horizon="1d")  # fmt: skip
def _ma21_o1530(p, c):
    return _ma21(p, c, own="1530")


@_reg21("f1530", "event exposure x TLT's move to 15:30 (the whole release-day repricing known "
        "at the decision), orthogonal to the stock's residual move to 15:30, hold 1",
        horizon="1d")  # fmt: skip
def _ma21_f1530(p, c):
    return _ma21(p, c, "1530", "1530")


@_reg21("xday_f1530", "event exposure fitted on the event day's full-day TLT return (not its "
        "overnight part) x TLT's move to 15:30, orthogonal to the move to 15:30, hold 1",
        horizon="1d")  # fmt: skip
def _ma21_xday_f1530(p, c):
    return _ma21(p, c, "1530", "1530", x="day")


@_reg21("dur", "the standard all-day exposure Bw(DUR) in place of the event exposure x TLT's "
        "overnight shock, orthogonal to e_on, hold 1 (catalogue doubt test)", horizon="1d")  # fmt: skip
def _ma21_dur(p, c):
    return _ma21(p, c, x="dur")


@_reg21("dur_f1530", "Bw(DUR) x TLT's move to 15:30, orthogonal to the move to 15:30, hold 1",
        horizon="1d")  # fmt: skip
def _ma21_dur_f1530(p, c):
    return _ma21(p, c, "1530", "1530", x="dur")


# controls on the same release days, hold 1: MA15's main score, overnight reversal and
# 1-month reversal (for P&L correlations and the residual after them)


@_reg21("ma15_ctrl", "control: MA15's main score (joint five-factor exposures x factor moves "
        "to 15:30, orthogonal to the move to 15:30) on these release days, hold 1",
        horizon="1d")  # fmt: skip
def _ma21_ma15_ctrl(p, c):
    return _hold21(p, c, _ma15_f1530(p, c))


@_reg21("onrev_ctrl", "control: minus the stock's industry-relative overnight return of t "
        "on these release days, hold 1", horizon="1d")  # fmt: skip
def _ma21_onrev_ctrl(p, c):
    return _hold21(p, c, -_rel(c, c.lr_on))


@_reg21("rev21_ctrl", "control: minus the 21-session log return through t-1 (1-month "
        "reversal) on these release days, hold 1", horizon="1d")  # fmt: skip
def _ma21_rev21_ctrl(p, c):
    return _hold21(p, c, -_past_sum(c.lr, 21))


# ---- MA21, second round: after the first results and the pass-through split (diag2). On
# release days the next day's residual loads negatively on the overnight TLT-implied move
# (stocks over-react to the bond market's opening read) and positively on TLT's open-to-15:30
# move (they under-react to its intraday revision). On other days the overnight term is
# positive. The all-day exposure Bw(DUR) separates the two better than the event exposure.


@_reg21("dur_id", "Bw(DUR) x TLT's purged move from the open to 15:30 (the bond market's "
        "intraday revision of the release), orthogonal to the stock's residual move to 15:30, "
        "hold 1", horizon="1d")  # fmt: skip
def _ma21_dur_id(p, c):
    return _ma21(p, c, "id", "1530", x="dur")


@_reg21("dur_split", "Bw(DUR) x (TLT's open-to-15:30 move minus its overnight move): follow "
        "the intraday revision, fade the opening read; orthogonal to the stock's residual move "
        "to 15:30, hold 1", horizon="1d")  # fmt: skip
def _ma21_dur_split(p, c):
    return _ma21(p, c, "split", "1530", x="dur")


@_reg21("dur_split_h2", "``__dur_split`` held 2 sessions (the split predicts over two days)")
def _ma21_dur_split_h2(p, c):
    return _ma21(p, c, "split", "1530", hold=2, x="dur")


@_reg21("dur_id_h2", "``__dur_id`` held 2 sessions")
def _ma21_dur_id_h2(p, c):
    return _ma21(p, c, "id", "1530", hold=2, x="dur")


@_reg21("id", "event exposure (fitted on the event days' full-day TLT return) x TLT's "
        "open-to-15:30 move, orthogonal to the move to 15:30, hold 1", horizon="1d")  # fmt: skip
def _ma21_id(p, c):
    return _ma21(p, c, "id", "1530", x="day")


@_reg21("split", "event exposure (full-day fit) x (TLT's open-to-15:30 move minus its "
        "overnight move), orthogonal to the move to 15:30, hold 1", horizon="1d")  # fmt: skip
def _ma21_split(p, c):
    return _ma21(p, c, "split", "1530", x="day")


@_reg21("dur_split_plain", "``__dur_split`` not orthogonalised", horizon="1d")
def _ma21_dur_split_plain(p, c):
    return _ma21(p, c, "split", None, x="dur")


@_reg21("dur_split_a", "``__dur_split`` on payroll and CPI days only", horizon="1d")
def _ma21_dur_split_a(p, c):
    return _ma21(p, c, "split", "1530", types=REL21_A, x="dur")


@_reg21("dur_split_small", "``__dur_split`` in half S only (the less liquid half)",
        horizon="1d")  # fmt: skip
def _ma21_dur_split_small(p, c):
    v = _ma21(p, c, "split", "1530", x="dur")
    return ops.gate(v, _half_s(c))


@_reg21("dur_split_mkt", "``__dur_split`` with the un-demeaned exposure B(DUR), market (and "
        "style) neutral", horizon="1d", neutral="market+style")  # fmt: skip
def _ma21_dur_split_mkt(p, c):
    return _ma21(p, c, "split", "1530", demean=False, x="dur")


# --------------------------------------------------------------------------- macro calendar
#
# Shared, reusable calendar of scheduled macro events (first written for MA25). One column per
# kind in ``CAL_KINDS``; the stored table (``Ctx.get`` key ``r2ma_cal_eve``, (T, K), seedable)
# is the *eve* table: 1.0 on row t when an event of the kind falls on session t + 1. Every
# kind is scheduled and its date public weeks ahead, so row t may know it at its 15:30.
# ``macro_days`` gives the event sessions themselves (the eve table shifted down one row).
#
# - ``fomc``: scheduled FOMC meeting statements (``fomc.parquet``, ``type == "meeting"``,
#   a statement date, not in ``calendar.UNSCHEDULED_TIMES``). ``fomc_sep``: those with a
#   Summary of Economic Projections. ``minutes``: the minutes of those meetings (14:00 ET).
# - ``payrolls`` (PAYEMS), ``cpi`` (CPIAUCSL), ``ppi`` (PPIACO), ``retail`` (RSAFS), ``gdp``
#   (GDPC1: the advance estimate): the catalogue's ``REL`` rule, as in MA21: for each
#   observation period, the ``known`` session of its first ALFRED vintage (periods whose
#   first vintage is a backfill are skipped). One day per period: FRED's extra publication
#   rows in ``releases.parquet`` are not used. A release on a market holiday (payrolls on Good
#   Friday) counts on the next session.
# - An event session is the first session on or after its date, also on the session right after
#   the panel's last one (the NYSE calendar), so the last row can be an eve. The dates above are
#   known only once a figure is out: later ones come from the agencies' published schedule
#   (``releases.parquet``; for GDP the advance estimates, January, April, July and October).

CAL_KINDS = ("fomc", "fomc_sep", "minutes", "payrolls", "cpi", "ppi", "retail", "gdp")
_CAL_SERIES = {
    "payrolls": "PAYEMS", "cpi": "CPIAUCSL", "ppi": "PPIACO", "retail": "RSAFS", "gdp": "GDPC1",
}  # fmt: skip
_CAL_RELEASES = {"payrolls": 50, "cpi": 10, "ppi": 46, "retail": 9, "gdp": 53}  # FRED release ids
A_DAYS = ("fomc", "payrolls", "cpi")  # the catalogue's A-days


def _cal_dates() -> dict[str, np.ndarray]:
    """Event dates (datetime64[D]) per kind, all years (filter before printing)."""
    import polars as pl

    from veyra import config
    from veyra.macro.calendar import UNSCHEDULED_TIMES

    d = config.DATA_DIR / "clean" / "macro"
    f = pl.read_parquet(d / "fomc.parquet").filter(
        (pl.col("type") == "meeting") & pl.col("statement_date").is_not_null()
    )
    f = f.filter(~pl.col("statement_date").is_in(list(UNSCHEDULED_TIMES)))
    out = {
        "fomc": f["statement_date"].to_numpy(),
        "fomc_sep": f.filter(pl.col("sep"))["statement_date"].to_numpy(),
        "minutes": f["minutes_released"].drop_nulls().to_numpy(),
    }
    v = (
        pl.scan_parquet(d / "vintages.parquet")
        .filter(pl.col("series_id").is_in(list(_CAL_SERIES.values())))
        .select("series_id", "date", "realtime_start", "known", "backfill")
        .collect()
        .sort("series_id", "date", "realtime_start")
        .group_by("series_id", "date", maintain_order=True)
        .first()
        .filter(~pl.col("backfill"))
    )
    r = pl.read_parquet(d / "releases.parquet", columns=["release_id", "date"])
    for k, s in _CAL_SERIES.items():
        x = v.filter(pl.col("series_id") == s)["known"].to_numpy().astype("datetime64[D]")
        due = r.filter(pl.col("release_id") == _CAL_RELEASES[k])
        if k == "gdp":
            due = due.filter(pl.col("date").dt.month().is_in([1, 4, 7, 10]))
        due = due["date"].to_numpy().astype("datetime64[D]")
        out[k] = np.concatenate([x, due[due > x.max()]]) if len(x) else due
    return {k: np.unique(x.astype("datetime64[D]")) for k, x in out.items()}


def _cal_load(p) -> np.ndarray:
    """(T, len(CAL_KINDS)) eve table: 1.0 on row t if an event of the kind is on row t + 1."""
    cal = _cal_dates()
    out = np.zeros((p.T, len(CAL_KINDS)), dtype=np.float32)
    for j, k in enumerate(CAL_KINDS):
        r = np.unique(ahead.rows(p, cal[k]))
        r = r[(r >= 1) & (r <= p.T)]
        out[r - 1, j] = 1.0
    return out


def _cal_cols(kinds: tuple[str, ...] | None) -> list[int]:
    return list(range(len(CAL_KINDS))) if kinds is None else [CAL_KINDS.index(k) for k in kinds]


def macro_eve(p, c: Ctx, kinds: tuple[str, ...] | None = None) -> np.ndarray:
    """(T,) bool: an event of one of ``kinds`` (default: any kind) is on the next session."""
    e = c.get("r2ma_cal_eve", lambda: _cal_load(p))
    return (e[:, _cal_cols(kinds)] > 0).any(axis=1)


def macro_days(p, c: Ctx, kinds: tuple[str, ...] | None = None) -> np.ndarray:
    """(T,) bool: the row is an event session of one of ``kinds`` (default: any kind)."""
    eve = macro_eve(p, c, kinds)
    out = np.zeros_like(eve)
    out[1:] = eve[:-1]
    return out


# --------------------------------------------------------------------------- MA25
#
# MA25 ``release_day_return_seasonality``: hedging and positioning around a scheduled event
# repeat, so a stock's mean residual return on past events of one kind should predict its
# return on the next one (Keloharju, Linnainmaa & Nyberg's return seasonalities moved to the
# macro calendar). Report: docs/alpha_research/reports/macro_etf/MA25.md.
#
# ``s^R`` (``_stat25``): over the last ``n`` events of kind R on rows <= t - 1 within ``span``
# sessions, the mean of the stock's event-session residual (``e`` by default) divided by its
# standard error (at least ``minn`` present). On the eve of an R session (row t, the event on
# t + 1), score = s^R; two kinds on the same session are averaged. Hold 1: the position earns
# the event session's close-to-close return. Other rows are NaN (no position).
#
# Look-back (decision 12): ``e`` of an event row reads 252 sessions before it (its residual
# fit), so events are taken within ``SPAN25`` = 750 sessions: 750 + 252 = 1,002 <= 1,008.
# The catalogue's 24 FOMC meetings are about 3 years (756 sessions): within 750 sessions the
# window holds 22-24 of them. 48 monthly events (4 years) and 48 FOMC meetings (6 years) do
# not fit with ``e``; the ``__long`` form uses the industry-relative return (no fit) over all
# events within 1,000 sessions instead (about 47 monthly events and 31 FOMC meetings).

SPAN25 = 750
SPAN25_LONG = 1000


def _y25(p, c: Ctx, y: str) -> np.ndarray:
    """Event-session measure: ``e`` (full-day residual), ``on`` (overnight residual e_on),
    ``xind`` (return minus its leave-one-out SIC2 mean: no fitted coefficients)."""
    if y == "e":
        return _e(p, c)
    if y == "on":
        return e_on15(p, c)
    if y == "xind":
        return c.get("r2ma25_xind", lambda: _pr._r(p, c) - _pr._ind_loo(p, c))
    raise KeyError(y)


def _stat25(p, c: Ctx, kinds: tuple[str, ...], n: int = 24, minn: int = 16,
            span: int = SPAN25, y: str = "e", stat: str = "t", skip: int = 0) -> np.ndarray:  # fmt: skip
    """(T, N) float32 on every row t: the mean (``stat="m"``), its t-statistic (``"t"``) or
    its standard error (``"se"``) of ``y`` over the last ``n`` event sessions of ``kinds``
    (pooled) on rows <= t - 1, leaving out the latest ``skip``, none before t - ``span``; NaN
    with fewer than ``minn`` present."""

    def f():
        rows = np.flatnonzero(macro_days(p, c, kinds))
        Y = _y25(p, c, y)
        T, N = Y.shape
        out = np.full((T, N), np.nan, dtype=np.float32)
        prev, v = None, None
        for t in range(T):
            hi = int(np.searchsorted(rows, t - 1, side="right")) - skip
            lo = max(hi - n, int(np.searchsorted(rows, t - span, side="left")), 0)
            if hi - lo < minn:
                continue
            if (lo, hi) != prev:
                yy = np.asarray(Y[rows[lo:hi]], dtype=np.float64)
                ok = np.isfinite(yy)
                k = ok.sum(axis=0).astype(np.float64)
                with np.errstate(invalid="ignore", divide="ignore"):
                    m = np.where(ok, yy, 0.0).sum(axis=0) / k
                    if stat in ("t", "se"):
                        ss = np.where(ok, (yy - m) ** 2, 0.0).sum(axis=0)
                        se = np.sqrt(ss / (k - 1) / k)
                        m = np.where(se > 0, m / se, np.nan) if stat == "t" else se
                v = np.where(k >= minn, m, np.nan).astype(np.float32)
                prev = (lo, hi)
            out[t] = v
        return out

    key = f"r2ma25_s_{'_'.join(kinds)}_{n}_{minn}_{span}_{y}_{stat}_{skip}"
    return c.get(key, f)


def _on_eves25(p, c: Ctx, parts: dict[tuple[str, ...], np.ndarray]) -> np.ndarray:
    """Per row, the mean of ``parts[kinds]`` over the entries whose event is on the next
    session; NaN on rows with none of them and outside the universe."""
    num, den = None, None
    for kinds, s in parts.items():
        on = macro_eve(p, c, kinds)[:, None] & np.isfinite(s)
        a = np.where(on, s, np.float32(0))
        num = a if num is None else num + a
        den = on.astype(np.float32) if den is None else den + on
    with np.errstate(invalid="ignore", divide="ignore"):
        v = (num / den).astype(np.float32)
    return ops.gate(v, (den > 0) & c.univ)


def _ctrl25(p, c: Ctx, parts: dict[tuple[str, ...], np.ndarray]) -> np.ndarray:
    """The built-in control: the same scores (mean over ``parts``) on the eves of sessions
    with no calendar event of any kind; NaN elsewhere."""
    with np.errstate(invalid="ignore"):
        v = np.nanmean(np.stack(list(parts.values())), axis=0)
    quiet = ~macro_eve(p, c)
    return ops.gate(v, quiet[:, None] & c.univ & np.isfinite(v))


def _parts25(p, c: Ctx, kinds: tuple[str, ...] = A_DAYS, **kw) -> dict:
    """{(kind,): s^kind} for each kind (``_stat25`` arguments in ``kw``)."""
    return {(k,): _stat25(p, c, (k,), **kw) for k in kinds}


def _gate_eves25(p, c: Ctx, v: np.ndarray, kinds: tuple[str, ...] = A_DAYS) -> np.ndarray:
    """``v`` on the eves of ``kinds`` (universe names with a finite value); NaN elsewhere."""
    return ops.gate(v, macro_eve(p, c, kinds)[:, None] & c.univ & np.isfinite(v))


_MA25 = "r2_ma25_release_day_return_seasonality"
_MA25_D = (
    "Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, "
    "payrolls, CPI), the stock's mean residual return on past events of the same kind (the "
    "same stocks win on each event day of a kind), held over the event session"
)


def _reg25(suffix: str, desc: str, horizon: str = "1d", **kw):
    name = _MA25 + (f"__{suffix}" if suffix else "")
    return alpha(name, FAMILY, "MA25", f"{_MA25_D}: {desc}", horizon=horizon, gated=True, **kw)


def _ma25_pair(suffix: str, desc: str, parts) -> None:
    """Register a variant (``parts(p, c)``: {kinds: score}, each on the eves of its kinds) and
    its built-in control (the same scores on the eves of sessions without an event)."""

    def main(p, c):
        return _on_eves25(p, c, parts(p, c))

    def ctrl(p, c):
        return _ctrl25(p, c, parts(p, c))

    _reg25(suffix, desc)(main)
    _reg25(f"{suffix}_ctrl" if suffix else "ctrl", "control: the same score on the eves of "
           f"sessions with no macro calendar event of any kind ({desc})")(ctrl)  # fmt: skip


def _excess25(p, c: Ctx, kinds: tuple[str, ...] = A_DAYS) -> dict:
    """{(kind,): (mean event e - mean e over all of the last ``SPAN25`` sessions) / the event
    mean's standard error}: the seasonal part beyond the stock's persistent alpha."""

    def mall():
        return ops.delay(ops.ts_mean(_e(p, c), SPAN25, 250), 1)

    m_all = c.get("r2ma25_mall", mall)
    out = {}
    for k in kinds:
        m = _stat25(p, c, (k,), stat="m")
        se = _stat25(p, c, (k,), stat="se")
        with np.errstate(invalid="ignore", divide="ignore"):
            out[(k,)] = ((m - m_all) / se).astype(np.float32)
    return out


def _ext25(p, c: Ctx) -> dict:
    """The A-days plus PPI, retail sales and the advance GDP estimate, each its own kind (GDP:
    the last 12 within 750 sessions, at least 8: four a year)."""
    d = _parts25(p, c, A_DAYS + ("ppi", "retail"))
    d[("gdp",)] = _stat25(p, c, ("gdp",), n=12, minn=8)
    return d


_ma25_pair("", "t-statistic of the mean event-session residual e over the last 24 events of "
           "each kind within 750 sessions (at least 16), kinds averaged when they coincide, "
           "hold 1 (the catalogue's main)", _parts25)  # fmt: skip
_ma25_pair("fomc", "the main on FOMC statement eves only",
           lambda p, c: _parts25(p, c, ("fomc",)))  # fmt: skip
_ma25_pair("payrolls", "the main on payroll eves only",
           lambda p, c: _parts25(p, c, ("payrolls",)))  # fmt: skip
_ma25_pair("cpi", "the main on CPI eves only", lambda p, c: _parts25(p, c, ("cpi",)))
_ma25_pair("mean", "the plain mean of e over the past events (not its t-statistic)",
           lambda p, c: _parts25(p, c, stat="m"))  # fmt: skip
_ma25_pair("n12", "the last 12 events of each kind (at least 8)",
           lambda p, c: _parts25(p, c, n=12, minn=8))  # fmt: skip
_ma25_pair("pool", "one pooled t-statistic over the last 72 A-day events of any kind (at "
           "least 48), on every A-day eve", lambda p, c: {A_DAYS: _stat25(p, c, A_DAYS, n=72,
                                                                           minn=48)})  # fmt: skip
_ma25_pair("on", "the event morning's overnight residual e_on in place of e (the premium may "
           "accrue at the open; the trade is the same)", lambda p, c: _parts25(p, c, y="on"))  # fmt: skip
_ma25_pair("skip1", "leaving out the most recent event of the kind",
           lambda p, c: _parts25(p, c, skip=1))  # fmt: skip
_ma25_pair("excess", "the event mean minus the stock's mean e over all of the last 750 "
           "sessions, over the event mean's standard error (seasonal part only)", _excess25)  # fmt: skip
_ma25_pair("long", "the return minus its leave-one-out SIC2 mean (no fitted residual) over all "
           "events of the kind within 1,000 sessions (at least 20; about 47 monthly events, 31 "
           "FOMC meetings), t-statistic", lambda p, c: _parts25(p, c, n=48, minn=20,
                                                            span=SPAN25_LONG, y="xind"))  # fmt: skip
_ma25_pair("ext", "PPI, retail sales and the advance GDP estimate as further kinds, on their "
           "eves too", _ext25)  # fmt: skip
_ma25_pair("sep", "FOMC meetings with projections only: the last 12 of them within 750 sessions "
           "(at least 8), on their eves", lambda p, c: _parts25(p, c, ("fomc_sep",), n=12,
                                                                minn=8))  # fmt: skip
_ma25_pair("minutes", "FOMC minutes days as the kind (their own history), on their eves",
           lambda p, c: _parts25(p, c, ("minutes",)))  # fmt: skip


@_reg25("pmean_ctrl", "control (persistent alpha): t-statistic of the stock's mean residual e "
        "over all of the last 750 sessions through t-1, on the main's eves")  # fmt: skip
def _ma25_pmean_ctrl(p, c):
    def f():
        e = _e(p, c)
        k = ops.ts_sum(np.isfinite(e).astype(np.float32), SPAN25, 1)
        m = ops.ts_mean(e, SPAN25, 250)
        sd = ops.ts_std(e, SPAN25, 250)
        with np.errstate(invalid="ignore", divide="ignore"):
            return ops.delay((m / (sd / np.sqrt(k))).astype(np.float32), 1)

    return _gate_eves25(p, c, c.get("r2ma25_pmean", f))


@_reg25("beta_ctrl", "control (dx_aday_beta_gate shape): 252-session market beta through t-1 "
        "on the main's eves")  # fmt: skip
def _ma25_beta_ctrl(p, c):
    return _gate_eves25(p, c, ops.delay(c.beta, 1))


@_reg25("rev1_ctrl", "control (1-day reversal): minus the stock's industry-relative log "
        "return of t-1, on the main's eves")  # fmt: skip
def _ma25_rev1_ctrl(p, c):
    return _gate_eves25(p, c, -ops.delay(c.rel_lr, 1))


# ---- MA25, second round (after the first three batches and the event study, diag1): the
# 1,000-session industry-relative form ``__long`` beat the main, and ``__excess`` (the event
# mean less the stock's everyday mean) beat the plain t-statistic. These separate the two
# changes in ``__long`` (more events; a measure without fitted coefficients), combine it with
# the excess form, and show it per kind.

_LONG25 = dict(n=48, minn=20, span=SPAN25_LONG, y="xind")


def _excess25_y(p, c: Ctx, kinds: tuple[str, ...] = A_DAYS, **kw) -> dict:
    """``_excess25`` for any measure and window (``_stat25`` arguments in ``kw``): (event mean
    - the measure's mean over all of the last ``span`` sessions through t-1) / the event
    mean's standard error."""
    span, y = kw.get("span", SPAN25), kw.get("y", "e")
    m_all = c.get(f"r2ma25_mall_{y}_{span}",
                  lambda: ops.delay(ops.ts_mean(_y25(p, c, y), span, 250), 1))  # fmt: skip
    out = {}
    for k in kinds:
        m = _stat25(p, c, (k,), stat="m", **kw)
        se = _stat25(p, c, (k,), stat="se", **kw)
        with np.errstate(invalid="ignore", divide="ignore"):
            out[(k,)] = ((m - m_all) / se).astype(np.float32)
    return out


_ma25_pair("n36", "the last 36 events of each kind within 750 sessions (at least 16; FOMC: the "
           "22-24 meetings that fit)", lambda p, c: _parts25(p, c, n=36))  # fmt: skip
_ma25_pair("xind", "the return minus its leave-one-out SIC2 mean in place of e (no fitted "
           "coefficients), the main's window", lambda p, c: _parts25(p, c, y="xind"))  # fmt: skip
_ma25_pair("long_excess", "``__long`` as an excess: the event mean of the industry-relative "
           "return minus its mean over all of the last 1,000 sessions, over the event mean's "
           "standard error", lambda p, c: _excess25_y(p, c, **_LONG25))  # fmt: skip
_ma25_pair("long_fomc", "``__long`` on FOMC statement eves only",
           lambda p, c: _parts25(p, c, ("fomc",), **_LONG25))  # fmt: skip
_ma25_pair("long_payrolls", "``__long`` on payroll eves only",
           lambda p, c: _parts25(p, c, ("payrolls",), **_LONG25))  # fmt: skip
_ma25_pair("long_cpi", "``__long`` on CPI eves only",
           lambda p, c: _parts25(p, c, ("cpi",), **_LONG25))  # fmt: skip

# ---- MA25, robustness of ``__long_excess``: the same excess form over the main's shorter
# window (750 sessions, the last 24 events of each kind)

_ma25_pair("xind_excess", "``__long_excess`` over the main's window (the last 24 events of each "
           "kind within 750 sessions, everyday mean over 750 sessions)",
           lambda p, c: _excess25_y(p, c, y="xind"))  # fmt: skip

# --------------------------------------------------------------------------- MA26
#
# MA26 ``aday_beta_spread``: market beta is paid on announcement days (Savor & Wilson 2014), so
# what should count is a stock's beta on those days. ``S = beta_A - beta_N``: the slope of the
# stock's log return x on the market (the log of the evaluator's equal-weighted member return)
# on A-days (the macro calendar's ``A_DAYS``: FOMC statements, payrolls, CPI) minus the slope on
# the other sessions, both over the ``win`` sessions t - win .. t - 1 (at least ``mina`` A-day
# observations), shrunk to the SIC2 median with the standard rule, using the standard error of
# the difference sqrt(se_A^2 + se_N^2). On an A-day eve (row t, the event on t + 1: a published
# schedule) the score is S; hold 1 (the position earns the A-day's close-to-close return). Other
# rows are NaN (no position). Report: docs/alpha_research/reports/macro_etf/MA26.md.
#
# Look-back (decision 12): the window reads rows t - win .. t - 1, win <= 1,000 (the catalogue's
# 1,260-session window runs as ``__w1000``). The ``__e`` form uses the residual e (its fit reads
# the 252 sessions before each row) over 750 sessions: 750 + 252 = 1,002.

W26 = 756
MIN26_A = 60
_K26 = ("bA", "bN", "seA", "seN", "nA")


def _y26(p, c: Ctx, y: str) -> np.ndarray:
    """Stock-side series: ``x`` (log return, suspect bars NaN) or ``e`` (``px_risk.resid``)."""
    if y == "x":
        return c.get("r2ma26_x", lambda: np.log1p(_pr._r(p, c)))
    if y == "e":
        return _e(p, c)
    raise KeyError(y)


def _mkt26(c: Ctx) -> np.ndarray:
    """(T,) float64 log market return of the row (equal-weighted members of t - 1)."""
    return np.log1p(np.asarray(c.mkt, dtype=np.float64))


def _betas26(p, c: Ctx, win: int = W26, kinds: tuple[str, ...] = A_DAYS, mina: int = MIN26_A,
             neg: bool = False, y: str = "x") -> dict:  # fmt: skip
    """{bA, bN, seA, seN, nA}: (T, N) float32 OLS slopes (with intercept) of ``y`` on the market
    over the event sessions of ``kinds`` (A) and over the other sessions (N) among rows
    t - win .. t - 1, with their OLS standard errors; NaN with fewer than ``mina`` A or
    win / 2 N observations. ``neg``: the A slope from A-days with a negative market only."""

    def f():
        m = _mkt26(c)
        ev = macro_days(p, c, kinds)
        sets = {"A": ev & (m < 0) if neg else ev, "N": ~ev}
        Y = _y26(p, c, y)
        T, N = Y.shape
        out = {k: np.full((T, N), np.nan, dtype=np.float32) for k in _K26}
        mins = {"A": mina, "N": win // 2}
        for j0 in range(0, N, _pr._BLOCK):
            sl = slice(j0, j0 + _pr._BLOCK)
            yy = np.asarray(Y[:, sl], dtype=np.float64)
            for tag, d in sets.items():
                ok = np.isfinite(yy) & (d & np.isfinite(m))[:, None]
                yv = np.where(ok, yy, 0.0)
                mv = np.where(ok, m[:, None], 0.0)

                def rs(v):  # sum over rows t - win .. t - 1, on row t
                    s = np.full(v.shape, np.nan)
                    s[1:] = ops._rolling_sum(v, win)[:-1]
                    return s

                n = rs(ok.astype(np.float64))
                sx, sy = rs(mv), rs(yv)
                with np.errstate(invalid="ignore", divide="ignore"):
                    sxx = rs(mv * mv) - sx * sx / n
                    sxy = rs(mv * yv) - sx * sy / n
                    syy = rs(yv * yv) - sy * sy / n
                    b = sxy / sxx
                    se = np.sqrt(np.maximum(syy - b * sxy, 0.0) / (n - 2) / sxx)
                bad = (n < mins[tag]) | ~np.isfinite(b) | ~np.isfinite(se) | (se <= 0)
                b[bad], se[bad] = np.nan, np.nan
                out["b" + tag][:, sl] = b
                out["se" + tag][:, sl] = se
                if tag == "A":
                    out["nA"][:, sl] = n
        return out

    key = f"r2ma26_b_{win}_{'_'.join(kinds)}_{mina}_{int(neg)}_{y}"
    return c.get(key, f)


def _shrink26(c: Ctx, b: np.ndarray, se: np.ndarray) -> np.ndarray:
    """The catalogue's standard shrinkage, row by row: ``w b + (1 - w) m_ind``, ``m_ind`` the
    SIC2 median of b over the universe (at least 5 names, else the universe median),
    ``w = tau^2 / (tau^2 + se^2)``, ``tau^2`` the cross-sectional variance of b less the mean
    se^2, floored at 10% of that variance. Rows with fewer than 30 names stay NaN."""
    T, N = b.shape
    out = np.full((T, N), np.nan, dtype=np.float32)
    sic, univ = c.sic, c.univ
    for t in range(T):
        bt = np.asarray(b[t], dtype=np.float64)
        st = np.asarray(se[t], dtype=np.float64)
        good = np.isfinite(bt) & np.isfinite(st) & (st > 0)
        m = good & univ[t]
        if m.sum() < 30:
            continue
        g = sic[t].astype(np.int64)
        gs, bs = g[m], bt[m]
        o = np.lexsort((bs, gs))
        gs, bs = gs[o], bs[o]
        u, i0, cnt = np.unique(gs, return_index=True, return_counts=True)
        med = 0.5 * (bs[i0 + (cnt - 1) // 2] + bs[i0 + cnt // 2])
        med_all = float(np.median(bt[m]))
        lut = np.full(100, med_all)
        keep = (cnt >= 5) & (u >= 0) & (u < 100)
        lut[u[keep]] = med[keep]
        mind = np.where((g >= 0) & (g < 100), lut[np.clip(g, 0, 99)], med_all)
        vb = float(np.var(bt[m]))
        tau2 = max(vb - float(np.mean(st[m] ** 2)), 0.1 * vb)
        w = tau2 / (tau2 + st**2)
        out[t] = np.where(good, w * bt + (1 - w) * mind, np.nan)
    return out


def _s26(p, c: Ctx, form: str = "shr", **kw) -> np.ndarray:
    """(T, N) float32 on every row: the spread S = bA - bN, shrunk (``shr``), raw (``raw``) or
    as a t-statistic (``t``); ``lvl``: bA alone, shrunk with se_A (the level control)."""

    def f():
        d = _betas26(p, c, **kw)
        if form == "lvl":
            return _shrink26(c, d["bA"], d["seA"])
        s = d["bA"] - d["bN"]
        with np.errstate(invalid="ignore"):
            se = np.sqrt(d["seA"].astype(np.float64) ** 2 + d["seN"].astype(np.float64) ** 2)
        if form == "raw":
            return s
        if form == "t":
            with np.errstate(invalid="ignore", divide="ignore"):
                return (s / se).astype(np.float32)
        return _shrink26(c, s, se)

    key = "r2ma26_s_" + form + "_" + "_".join(f"{k}{v}" for k, v in sorted(kw.items()))
    return c.get(key, f)


def _eves26(p, c: Ctx, v: np.ndarray, kinds: tuple[str, ...] = A_DAYS) -> np.ndarray:
    """``v`` on the eves of ``kinds`` (universe names with a value); NaN elsewhere."""
    return ops.gate(v, macro_eve(p, c, kinds)[:, None] & c.univ & np.isfinite(v))


_MA26 = "r2_ma26_aday_beta_spread"
_MA26_D = (
    "Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the "
    "stock's market beta on past A-days minus its beta on the other sessions, shrunk to the "
    "SIC2 median, held over the A-day"
)


def _reg26(suffix: str, desc: str, horizon: str = "1d", gated: bool = True, **kw):
    name = _MA26 + (f"__{suffix}" if suffix else "")
    return alpha(name, FAMILY, "MA26", f"{_MA26_D}: {desc}", horizon=horizon, gated=gated, **kw)


_EXT26 = A_DAYS + ("ppi", "gdp")


@_reg26("", "756-session window, at least 60 A-days, hold 1 (the catalogue's main)")
def _ma26_main(p, c):
    return _eves26(p, c, _s26(p, c))


@_reg26("w504", "504-session window (at least 40 A-days: about 63 in 504 sessions)")
def _ma26_w504(p, c):
    return _eves26(p, c, _s26(p, c, win=504, mina=40))


@_reg26("w1000", "1,000-session window (the catalogue's 1,260 capped by the 4-year rule)")
def _ma26_w1000(p, c):
    return _eves26(p, c, _s26(p, c, win=1000))


@_reg26("ext", "PPI and the advance GDP estimate added to the A-days, in the beta and as eves")
def _ma26_ext(p, c):
    return _eves26(p, c, _s26(p, c, kinds=_EXT26), _EXT26)


@_reg26("neg", "beta_A from A-days with a negative market only (at least 25)")
def _ma26_neg(p, c):
    return _eves26(p, c, _s26(p, c, neg=True, mina=25))


@_reg26("daily", "every session: the spread as a standing characteristic", horizon="1d-1m",
        gated=False)  # fmt: skip
def _ma26_daily(p, c):
    v = _s26(p, c)
    return ops.gate(v, c.univ & np.isfinite(v))


@_reg26("raw", "the raw spread, not shrunk")
def _ma26_raw(p, c):
    return _eves26(p, c, _s26(p, c, form="raw"))


@_reg26("t", "the spread over its standard error (t-statistic), not shrunk")
def _ma26_t(p, c):
    return _eves26(p, c, _s26(p, c, form="t"))


@_reg26("e", "the slope of the residual e (market and SIC2 industry removed, 252-session fit "
        "through s-1) on the market, A-days minus other sessions, 750-session window")  # fmt: skip
def _ma26_e(p, c):
    return _eves26(p, c, _s26(p, c, win=750, y="e"))


@_reg26("z", "the main with a winsorised z-score in place of the rank (the size of the spread "
        "sizes the bet)", transform="z")  # fmt: skip
def _ma26_z(p, c):
    return _eves26(p, c, _s26(p, c))


@_reg26("quiet_ctrl", "control (placebo): the main's spread on the eves of sessions with no "
        "macro calendar event of any kind")  # fmt: skip
def _ma26_quiet_ctrl(p, c):
    v = _s26(p, c)
    return ops.gate(v, (~macro_eve(p, c))[:, None] & c.univ & np.isfinite(v))


@_reg26("lvl_ctrl", "control (level): the A-day beta beta_A alone, shrunk with its own "
        "standard error, on the main's eves")  # fmt: skip
def _ma26_lvl_ctrl(p, c):
    return _eves26(p, c, _s26(p, c, form="lvl"))


# ---- MA26, second round (after the first two batches and diag1): the spread does not persist
# (rank correlation between non-overlapping 756-session windows about 0), the longest window
# (``__w1000``) and the unshrunk t-statistic (``__t``) did best, the score's IC is larger on the
# session after the A-day than on the A-day itself, and the same score earns on quiet eves. These
# combine the two gains, give each kind its own spread, use every calendar event to estimate the
# event-day beta, and extend the holding window past the A-day. (A pre-announcement form, entered
# two sessions ahead, was not built: the shared eve table knows the schedule one session ahead.)


def _win26(p, c: Ctx, v: np.ndarray, length: int = 1) -> np.ndarray:
    """Positions on each A-day eve and the ``length`` - 1 rows after it, at the eve's value (2:
    the position earns the A-day and the session after it); NaN elsewhere."""
    eve = macro_eve(p, c, A_DAYS)
    return ops.gate(v, eve[:, None] & c.univ & np.isfinite(v), hold=length - 1)


@_reg26("w1000_t", "1,000-session window, the spread over its standard error (t-statistic)")
def _ma26_w1000_t(p, c):
    return _eves26(p, c, _s26(p, c, form="t", win=1000))


@_reg26("w1000_kind", "each kind its own spread: beta on that kind's days (at least 20 in the "
        "1,000-session window) minus beta on the other sessions, shrunk, on its eves")  # fmt: skip
def _ma26_w1000_kind(p, c):
    return _on_eves25(p, c, {(k,): _s26(p, c, win=1000, kinds=(k,), mina=20) for k in A_DAYS})


@_reg26("w1000_estx", "the event-day beta from every macro calendar event (FOMC, minutes, "
        "payrolls, CPI, PPI, retail, GDP), 1,000-session window, on the A-day eves only")  # fmt: skip
def _ma26_w1000_estx(p, c):
    return _eves26(p, c, _s26(p, c, win=1000, kinds=CAL_KINDS))


@_reg26("w1000_daily", "1,000-session window, every session (standing characteristic)",
        horizon="1d-1m", gated=False)  # fmt: skip
def _ma26_w1000_daily(p, c):
    v = _s26(p, c, win=1000)
    return ops.gate(v, c.univ & np.isfinite(v))


@_reg26("h2", "the main held over the A-day and the session after it", horizon="2d")
def _ma26_h2(p, c):
    return _win26(p, c, _s26(p, c), 2)


@_reg26("post", "the main's eve score held over the session after the A-day only")
def _ma26_post(p, c):
    s = _win26(p, c, _s26(p, c), 2)
    s[macro_eve(p, c, A_DAYS) & ~macro_days(p, c, A_DAYS)] = np.nan
    return s


# ---- MA26, third round (after diag2: the session after the A-day earns more than the A-day, on
# all three kinds): the two-session hold over the windows of the first round (plateau check).


@_reg26("w1000_h2", "1,000-session window, held over the A-day and the session after it",
        horizon="2d")  # fmt: skip
def _ma26_w1000_h2(p, c):
    return _win26(p, c, _s26(p, c, win=1000), 2)


@_reg26("w504_h2", "504-session window (at least 40 A-days), held over the A-day and the "
        "session after it", horizon="2d")  # fmt: skip
def _ma26_w504_h2(p, c):
    return _win26(p, c, _s26(p, c, win=504, mina=40), 2)


# ---- MA26, control for the main (``__h2``), added after its ``cf`` run: the level beta_A with the
# same two-session hold, to see whether the session after the A-day is specific to the spread.


@_reg26("lvl_h2_ctrl", "control (level): beta_A alone, shrunk with its own standard error, held "
        "over the A-day and the session after it", horizon="2d")  # fmt: skip
def _ma26_lvl_h2_ctrl(p, c):
    return _win26(p, c, _s26(p, c, form="lvl"), 2)


# --------------------------------------------------------------------------- MA31
#
# MA31 ``homebuilt_surprise_index_cyclical``: without consensus forecasts, a surprise index can
# still be built from first prints against real-time trends. Runs of surprises persist, and the
# economy's momentum reaches cyclical firms' earnings over the next quarter, so stocks with a
# cyclical exposure within their industry should drift with the index. Report:
# docs/alpha_research/reports/macro_etf/MA31.md.
#
# Surprises (``_events31``; strict ALFRED vintages, never a revised value): for each series in
# ``SER31`` and each observation period P whose first vintage is not a backfill, the event
# session s is the ``known`` of P's first vintage. y(P) is read from the vintage valid at s
# (the release's own vintage); the trend is the mean of y over the previous 3 periods (4 for
# the weekly claims) as they stood in the vintage valid on the session before s. ``SURP =
# sign * (y(P) - trend)``; y is the level (``lvl``: unemployment rate, claims, the two regional
# surveys), the change (``chg``: payrolls, thousands) or the monthly percentage change (``pct``);
# the ``lvl`` form of the index uses 100 * log level for the ``pct`` series. Backfilled values
# (published with a series' first vintage) are history for later trends from that vintage's
# ``known`` on, never events. GDPNow (``surveys.parquet``): the change of the nowcast for the
# same target quarter, on its ``known`` session (the session after the forecast date), from
# 2014-08 (public from 2014-07-31; earlier rows were produced later). Several events of one
# series known on the same session: the latest period (GDPNow: the sum).
#
# Stored (``Ctx.get`` keys, seedable): ``r2ma31_surp_<form>`` (T, K31) raw surprise on the row of
# its ``known`` session, NaN elsewhere; ``r2ma31_alt`` (T, 3) the latest first print known at the
# row of CFNAIMA3, WEI and RECPROUSM156N; ``r2ma31_etf_x`` (T, 7) log returns of ``ETF31``.
#
# In the alpha: each surprise is divided by the standard deviation of the series' previous
# surprises (the last ``SD31_N`` known within ``SD31_SPAN`` sessions, at least ``SD31_MIN``) and
# clipped at +-3; ``S[s]`` = their sum on session s; ``ESI[t] = sum_{j < KER} S[t-j]
# exp(-j/decay)`` with KER = min(5 decay, ``KER31_MAX``); ``zESI = zt(ESI; ZT31_W)`` clipped at
# +-3. Score = ``Bw(CYC) * zESI[t]`` (rank): ``CYC = (XLI + XLY + XLB)/3 - (XLP + XLU + XLV)/3``
# purged of SPY, the standard shrunk exposure of e (504 sessions, refit every 21; MA16's
# ``_joint_fit``). Releases known by 15:30 of t enter row t (class [R]).
#
# Look-back (decision 12): the catalogue's zt over 1,260 sessions exceeds the cap. Chain of the
# index: trend values read from the vintage of s - 1 (at most 4 periods back: at most 103
# sessions in 2008-2021, PERMIT) + scale 360 + kernel 150 + zt window 360 = at most 973 sessions
# (``__chg21``: + 21 = 994). Exposure:
# 252 (residual fit) + 504 + 5 + 6 + 21 = 788. Own-response exposure (``__own``): release rows
# in the 504 + 5 + 6 + 21 sessions before t, each read with its own 360 + 103 chain: about 999.

SER31 = (
    ("PAYEMS", "chg", 1.0, "lab"),
    ("UNRATE", "lvl", -1.0, "lab"),
    ("ICSA", "lvl", -1.0, "lab"),
    ("RSAFS", "pct", 1.0, "dem"),
    ("INDPRO", "pct", 1.0, "prod"),
    ("NEWORDER", "pct", 1.0, "prod"),
    ("HOUST", "pct", 1.0, "dem"),
    ("PERMIT", "pct", 1.0, "dem"),
    ("HSN1F", "pct", 1.0, "dem"),
    ("GACDFSA066MSFRBPHI", "lvl", 1.0, "prod"),
    ("GACDISA066MSFRBNY", "lvl", 1.0, "prod"),
)
GDPN31 = len(SER31)  # column of the GDPNow revisions
K31 = len(SER31) + 1
SURV31 = (9, 10)  # the two regional surveys
ALT31 = ("CFNAIMA3", "WEI", "RECPROUSM156N")
GDPN31_FROM = "2014-08-01"
ALT31_HOLD = 63  # sessions a first print of an ``ALT31`` series is carried
OBS31_FROM = "2005-01-01"  # observation periods read (the panel starts 2008)
SD31_SPAN = 360
SD31_N = 36
SD31_MIN = 12
ZT31_W = 360
KER31_MAX = 150
ETF31 = ("SPY", "XLI", "XLY", "XLB", "XLP", "XLU", "XLV")


def _vint31(series: list[str], last, cut=None):
    """Vintage rows of ``series`` known by ``last`` (and by ``cut``: the table as it stood at
    that date, later replacements not yet known)."""
    import polars as pl

    from veyra import config

    lim = last if cut is None else min(last, cut)
    v = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "macro" / "vintages.parquet")
        .filter(pl.col("series_id").is_in(series) & (pl.col("known") <= lim)
                & (pl.col("date") >= pl.lit(OBS31_FROM).str.to_date()))
        .select("series_id", "date", "value", "realtime_start", "known", "known_end", "backfill")
        .collect()
    )  # fmt: skip
    return v.with_columns(
        pl.when(pl.col("known_end") > lim).then(None).otherwise(pl.col("known_end"))
        .alias("known_end")
    ).sort("series_id", "date", "realtime_start")  # fmt: skip


def _ser_events31(v, form: str, sign: float, weekly: bool) -> list[tuple]:
    """(obs, known, surprise, oldest_known_read) per event of one series' vintage rows."""
    obs = v["date"].to_numpy().astype("datetime64[D]")
    val = v["value"].cast(float).fill_null(np.nan).to_numpy()
    kn = v["known"].to_numpy().astype("datetime64[D]")
    ke = v["known_end"].to_numpy().astype("datetime64[D]")
    bf = v["backfill"].to_numpy()
    ou = np.unique(obs)
    oi = np.searchsorted(ou, obs)
    open_end = np.isnat(ke)
    first_kn = np.full(len(ou), np.datetime64("NaT"), dtype="datetime64[D]")
    first_bf = np.zeros(len(ou), dtype=bool)
    order = np.lexsort((kn, oi))  # by period, then known
    seen = np.zeros(len(ou), dtype=bool)
    for r in order:
        if not seen[oi[r]]:
            seen[oi[r]] = True
            first_kn[oi[r]] = kn[r]
            first_bf[oi[r]] = bf[r]
    ntr = 4 if weekly else 3
    nb = ntr + (1 if form in ("chg", "pct") else 0)
    ev = {}
    for j in np.flatnonzero(~first_bf & ~np.isnat(first_kn)):
        s = first_kn[j]
        if j < nb:
            continue
        ev[s] = j  # several periods first known on one session: the latest
    out = []
    for s, j in sorted(ev.items()):
        ma = (kn <= s) & (open_end | (ke > s))
        mb = (kn < s) & (open_end | (ke >= s))
        va = np.full(len(ou), np.nan)
        vb = np.full(len(ou), np.nan)
        kb = np.full(len(ou), np.datetime64("NaT"), dtype="datetime64[D]")
        va[oi[ma]] = val[ma]
        vb[oi[mb]] = val[mb]
        kb[oi[mb]] = kn[mb]
        if form == "lvl":
            y = va[j]
            tr = vb[j - ntr : j]
        elif form == "chg":
            y = va[j] - va[j - 1]
            tr = np.diff(vb[j - nb : j])
        elif form == "pct":
            y = 100 * (va[j] / va[j - 1] - 1)
            tr = 100 * (vb[j - nb + 1 : j] / vb[j - nb : j - 1] - 1)
        elif form == "log":
            y = 100 * np.log(va[j])
            tr = 100 * np.log(vb[j - ntr : j])
        else:
            raise KeyError(form)
        if not (np.isfinite(y) and np.isfinite(tr).all()):
            continue
        out.append((ou[j], s, sign * (y - tr.mean()), kb[j - nb : j].min()))
    return out


def _events31(last, form: str = "cat", cut=None):
    """Events of every column of ``SER31`` plus GDPNow: polars frame (col, obs, known,
    surp, oldest). ``form`` ``cat``: the catalogue's transforms; ``lvl``: 100 x log level
    against its 3-period trend for the ``pct`` series. ``cut``: build on the data known by
    that date only (truncation check)."""
    import polars as pl

    from veyra import config

    names = [s for s, *_ in SER31]
    v = _vint31(names, last, cut)
    rows = []
    for k, (s, f, sign, _g) in enumerate(SER31):
        ff = "log" if (form == "lvl" and f == "pct") else f
        for o, kn, x, old in _ser_events31(v.filter(pl.col("series_id") == s), ff, sign,
                                           s == "ICSA"):  # fmt: skip
            rows.append((k, o, kn, float(x), old))
    lim = last if cut is None else min(last, cut)
    g = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "macro" / "surveys.parquet")
        .filter((pl.col("source") == "GDPNow") & (pl.col("series") == "GDP Nowcast")
                & (pl.col("known") >= pl.lit(GDPN31_FROM).str.to_date())
                & (pl.col("known") <= lim))
        .select("period", "value", "released", "known")
        .collect()
        .sort("period", "released")
        .with_columns(pl.col("value").diff().over("period").alias("rev"))
        .filter(pl.col("rev").is_not_null())
        .group_by("known")
        .agg(pl.col("rev").sum(), pl.col("period").max(), pl.col("released").min())
        .sort("known")
    )  # fmt: skip
    for o, kn, x, rel in zip(g["period"].to_list(), g["known"].to_list(), g["rev"].to_list(),
                             g["released"].to_list(), strict=True):  # fmt: skip
        rows.append((GDPN31, np.datetime64(o, "D"), np.datetime64(kn, "D"), float(x),
                     np.datetime64(rel, "D")))  # fmt: skip
    return pl.DataFrame(
        {
            "col": [r[0] for r in rows],
            "obs": np.array([r[1] for r in rows], dtype="datetime64[D]"),
            "known": np.array([r[2] for r in rows], dtype="datetime64[D]"),
            "surp": [r[3] for r in rows],
            "oldest": np.array([r[4] for r in rows], dtype="datetime64[D]"),
        }
    ).sort("col", "known")


def _surp31_load(p, form: str = "cat", cut=None) -> np.ndarray:
    """(T, K31) raw surprise on the row of its ``known`` session (first session on or after
    it), NaN on rows without one."""
    dates = p.dates.astype("datetime64[D]")
    ev = _events31(dates[-1].item(), form, cut)
    out = np.full((p.T, K31), np.nan)
    r = np.searchsorted(dates, ev["known"].to_numpy().astype("datetime64[D]"))
    col, x = ev["col"].to_numpy(), ev["surp"].to_numpy()
    for rr, k, v in zip(r, col, x, strict=True):
        if rr < p.T:
            out[rr, k] = v if np.isnan(out[rr, k]) else out[rr, k] + v
    return out


def _alt31_load(p, cut=None) -> np.ndarray:
    """(T, 3) the latest first print (strict: periods whose first vintage is not a backfill)
    of each ``ALT31`` series known at the row, carried at most ``ALT31_HOLD`` rows; NaN
    before the first."""
    import polars as pl

    dates = p.dates.astype("datetime64[D]")
    v = _vint31(list(ALT31), dates[-1].item(), cut)
    first = v.group_by("series_id", "date", maintain_order=True).first().filter(~pl.col("backfill"))
    out = np.full((p.T, len(ALT31)), np.nan)
    for j, s in enumerate(ALT31):
        f = first.filter(pl.col("series_id") == s).sort("known", "date")
        r = np.searchsorted(dates, f["known"].to_numpy().astype("datetime64[D]"))
        o = f["date"].to_numpy().astype("datetime64[D]")
        val = f["value"].to_numpy()
        best = np.datetime64("1900-01-01")
        col = np.full(p.T, np.nan)
        for rr, oo, vv in zip(r, o, val, strict=True):
            if rr < p.T and oo >= best:  # a later period, or the same period's same-day row
                best = oo
                col[rr] = vv
        out[:, j] = ops.ffill(col[:, None], ALT31_HOLD)[:, 0]
    return out


def _etf31_load(p) -> np.ndarray:
    """(T, len(ETF31)) full-day log total returns of the ETFs (by security_id)."""
    from veyra.research import snapshot

    ids = snapshot.etf_ids(ETF31)
    missing = [k for k in ETF31 if k not in ids]
    if missing:
        raise KeyError(f"ETFs without a security_id: {missing}")
    ser = snapshot.etf_series(p, {k: ids[k] for k in ETF31})
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.column_stack([np.log1p(ser[k]["ret"]) for k in ETF31])


def surp31(p, c: Ctx, form: str = "cat") -> np.ndarray:
    return c.get(f"r2ma31_surp_{form}", lambda: _surp31_load(p, form))


def alt31(p, c: Ctx) -> np.ndarray:
    return c.get("r2ma31_alt", lambda: _alt31_load(p))


def cyc31(p, c: Ctx) -> np.ndarray:
    """(T,) CYC = cyclical minus defensive sector SPDRs, purged of SPY (full-day: use through
    t - 1)."""

    def f():
        x = c.get("r2ma31_etf_x", lambda: _etf31_load(p))
        j = {k: i for i, k in enumerate(ETF31)}
        cyc = (x[:, j["XLI"]] + x[:, j["XLY"]] + x[:, j["XLB"]]) / 3
        dfn = (x[:, j["XLP"]] + x[:, j["XLU"]] + x[:, j["XLV"]]) / 3
        return _purge(np.asarray(cyc - dfn, np.float64), [np.asarray(x[:, j["SPY"]], np.float64)])

    return c.get("r2ma31_cyc", f)


def expo31(p, c: Ctx, demean: bool = True) -> np.ndarray:
    """(T, N) the standard shrunk exposure of e to CYC: ``Bw`` (minus the SIC2 median) or
    ``B``."""
    d = c.get("r2ma31_expo_cyc", lambda: _joint_fit(c, _e(p, c), cyc31(p, c)[:, None],
                                                    ridge=0.0))  # fmt: skip
    idx = np.arange(p.T) // EXPO_REFIT
    B = d["B"][idx, :, 0]
    return B - d["med"][idx, :, 0] if demean else B


def std31(raw: np.ndarray) -> np.ndarray:
    """(T, K) each surprise over the standard deviation of the same column's previous
    surprises (the last ``SD31_N`` on rows t - SD31_SPAN .. t - 1, at least ``SD31_MIN``),
    clipped at +-3; NaN where none."""
    out = np.full(raw.shape, np.nan)
    for k in range(raw.shape[1]):
        rows = np.flatnonzero(np.isfinite(raw[:, k]))
        v = raw[rows, k]
        for j, t in enumerate(rows):
            lo = max(0, j - SD31_N)
            past = v[lo:j][rows[lo:j] >= t - SD31_SPAN]
            if len(past) < SD31_MIN:
                continue
            sd = past.std(ddof=1)
            if sd > 0:
                out[t, k] = np.clip(v[j] / sd, -3, 3)
    return out


def _wts31(z: np.ndarray, cols: tuple[int, ...] | None, eq: bool) -> np.ndarray:
    """(T, K) column weights: 1 on ``cols`` (default all), 0 elsewhere; ``eq``: divided by the
    column's releases per 21 sessions over the last 63 (at least 1), so each series counts
    about once a month."""
    K = z.shape[1]
    w = np.zeros((z.shape[0], K))
    w[:, list(range(K)) if cols is None else list(cols)] = 1.0
    if eq:
        n = ops.ts_sum(np.isfinite(z).astype(np.float64), 63, 1)
        w = w / np.maximum(n / 3.0, 1.0)
    return w


def esi31(p, c: Ctx, decay: int = 30, cols: tuple[int, ...] | None = None, form: str = "cat",
          eq: bool = False) -> np.ndarray:  # fmt: skip
    """(T,) ESI: the decayed sum of the standardised surprises known by row t (inclusive),
    kernel truncated at min(5 decay, ``KER31_MAX``) rows; NaN until the first full kernel
    after the first standardised surprise."""
    z = std31(surp31(p, c, form))
    S = np.nansum(np.where(np.isfinite(z), z, 0.0) * _wts31(z, cols, eq), axis=1)
    ker = min(5 * decay, KER31_MAX)
    w = np.exp(-np.arange(ker) / decay)
    out = np.convolve(S, w)[: len(S)]
    have = np.flatnonzero(np.isfinite(z).any(axis=1))
    first = have[0] + ker if len(have) else len(S)
    out[:first] = np.nan
    return out


def zt31(x: np.ndarray, w: int = ZT31_W, demean: bool = True) -> np.ndarray:
    """(T,) time-series z-score of x against its last ``w`` rows (inclusive; all valid),
    clipped at +-3. ``demean`` False: x over the window's root mean square."""
    xx = np.asarray(x, np.float64)[:, None]
    if demean:
        m = ops.ts_mean(xx, w, w)[:, 0]
        sd = ops.ts_std(xx, w, w)[:, 0]
    else:
        m = 0.0
        sd = np.sqrt(ops.ts_mean(xx * xx, w, w)[:, 0])
    with np.errstate(invalid="ignore", divide="ignore"):
        z = np.where(sd > 0, (x - m) / sd, np.nan)
    return np.clip(z, -3, 3)


def zesi31(p, c: Ctx, chg: int = 0, demean: bool = True, **kw) -> np.ndarray:
    """(T,) zt(ESI) (``chg`` > 0: of ESI[t] - ESI[t - chg])."""
    e = esi31(p, c, **kw)
    if chg:
        e = e - ops.delay(e[:, None], chg)[:, 0]
    return zt31(e, demean=demean)


def _sc31(p, c: Ctx, z: np.ndarray, B: np.ndarray | None = None) -> np.ndarray:
    """(T, N) exposure x the row's index value (NaN on rows without one)."""
    B = expo31(p, c) if B is None else B
    return B * np.asarray(z, np.float32)[:, None]


_MA31 = "r2_ma31_homebuilt_surprise_index_cyclical"
_MA31_D = (
    "Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, "
    "claims, retail sales, industrial production, capital-goods orders, housing starts, permits, "
    "new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow "
    "revisions, each against its real-time trend, standardised, summed and decayed; the index's "
    "time-series z-score times the stock's within-industry exposure to cyclical minus defensive "
    "sectors"
)


def _reg31(suffix: str, desc: str, horizon: str = "1-3m", **kw):
    name = _MA31 + (f"__{suffix}" if suffix else "")
    return alpha(name, FAMILY, "MA31", f"{_MA31_D}: {desc}", horizon=horizon, **kw)


@_reg31("", "decay 30 sessions, z-score over 360 sessions (the catalogue's main; its 1,260 "
        "capped by the look-back rule)")  # fmt: skip
def _ma31_main(p, c):
    return _sc31(p, c, zesi31(p, c))


@_reg31("d15", "decay 15 sessions")
def _ma31_d15(p, c):
    return _sc31(p, c, zesi31(p, c, decay=15))


@_reg31("d60", "decay 60 sessions (kernel truncated at 150 sessions)")
def _ma31_d60(p, c):
    return _sc31(p, c, zesi31(p, c, decay=60))


@_reg31("chg21", "the 21-session change of the index in place of its level")
def _ma31_chg21(p, c):
    return _sc31(p, c, zesi31(p, c, chg=21))


@_reg31("nodm", "the index over its trailing root mean square, not demeaned (its own sign)")
def _ma31_nodm(p, c):
    return _sc31(p, c, zesi31(p, c, demean=False))


@_reg31("cyc_ctrl", "control: the cyclical exposure alone, always long")
def _ma31_cyc_ctrl(p, c):
    return expo31(p, c)


@_reg31("cycmom_ctrl", "control: the exposure signed by the purged CYC factor's return over "
        "the 63 sessions through t-1 (factor momentum in place of the index)")  # fmt: skip
def _ma31_cycmom_ctrl(p, c):
    m = _past_sum(cyc31(p, c), 63)
    return _sc31(p, c, np.sign(m))


def _cols31(group: str) -> tuple[int, ...]:
    return tuple(k for k, (_s, _f, _sg, g) in enumerate(SER31) if g == group)


def own31(p, c: Ctx) -> np.ndarray:
    """(T, N) ``Bw`` of the stock's own response to past surprises: per refit row t0 (every 21),
    the OLS slope of the 5-session sum of e starting on a release session s (s .. s + 4) on
    ``S[s]`` over the release sessions with s + 4 <= t0 - EXPO_GAP - 1 within the 504 sessions
    before, shrunk to the SIC2 median by its standard error (x sqrt 5) and minus that median."""

    def f():
        z = std31(surp31(p, c))
        S = np.nansum(np.where(np.isfinite(z), z, 0.0), axis=1)
        rel = np.isfinite(z).any(axis=1)
        e5 = ops.ts_sum(_e(p, c), SUM, SUM)
        T, N = e5.shape
        y = np.full((T, N), np.nan, dtype=np.float32)
        y[: T - SUM + 1] = e5[SUM - 1 :]  # y[s] = e[s] + ... + e[s + 4]
        Bw = np.full((T, N), np.nan, dtype=np.float32)
        sic, univ = c.sic, c.univ
        for t0 in range(0, T, EXPO_REFIT):
            hi = t0 - EXPO_GAP
            lo = hi - EXPO_WIN
            if lo < 0:
                continue
            rows = np.flatnonzero(rel[lo : hi - SUM + 1]) + lo
            if len(rows) < 30:
                continue
            yy = np.asarray(y[rows], dtype=np.float64)
            xx = S[rows]
            ok = np.isfinite(yy)
            n = ok.sum(axis=0).astype(np.float64)
            xv = np.where(ok, xx[:, None], 0.0)
            yv = np.where(ok, yy, 0.0)
            with np.errstate(invalid="ignore", divide="ignore"):
                sx, sy = xv.sum(0), yv.sum(0)
                sxx = (xv * xv).sum(0) - sx * sx / n
                sxy = (xv * yv).sum(0) - sx * sy / n
                syy = (yv * yv).sum(0) - sy * sy / n
                b = sxy / sxx
                s2 = (syy - b * sxy) / (n - 2)
                se = np.sqrt(np.maximum(s2, 0) / sxx) * np.sqrt(SUM)
            good = (n >= 0.6 * len(rows)) & np.isfinite(b) & np.isfinite(se) & (se > 0)
            m = good & univ[t0]
            if m.sum() < 30:
                continue
            g = sic[t0].astype(np.int64)
            mind = np.full(N, float(np.median(b[m])))
            for s in np.unique(g[m]):
                if s < 0:
                    continue
                gm = m & (g == s)
                if gm.sum() >= 5:
                    mind[g == s] = np.median(b[gm])
            vb = float(np.var(b[m]))
            tau2 = max(vb - float(np.mean(se[m] ** 2)), 0.1 * vb)
            w = tau2 / (tau2 + se**2)
            Bw[t0 : t0 + EXPO_REFIT] = np.where(good, w * b + (1 - w) * mind - mind, np.nan)
        return Bw

    return c.get("r2ma31_own", f)


@_reg31("lab", "labour releases only (payrolls, unemployment rate, claims)")
def _ma31_lab(p, c):
    return _sc31(p, c, zesi31(p, c, cols=_cols31("lab")))


@_reg31("prod", "production releases only (industrial production, capital-goods orders, the "
        "Philadelphia and Empire surveys)")  # fmt: skip
def _ma31_prod(p, c):
    return _sc31(p, c, zesi31(p, c, cols=_cols31("prod")))


@_reg31("dem", "demand releases only (retail sales, housing starts, permits, new home sales)")
def _ma31_dem(p, c):
    return _sc31(p, c, zesi31(p, c, cols=_cols31("dem")))


@_reg31("nosurv", "without the two regional surveys (strict vintages only from 2014-15)")
def _ma31_nosurv(p, c):
    return _sc31(p, c, zesi31(p, c, cols=tuple(k for k in range(K31) if k not in SURV31)))


@_reg31("nogdpn", "without the GDPNow revisions (the same releases over the whole window)")
def _ma31_nogdpn(p, c):
    return _sc31(p, c, zesi31(p, c, cols=tuple(k for k in range(K31) if k != GDPN31)))


@_reg31("gdpn", "GDPNow revisions only (from 2014-08)")
def _ma31_gdpn(p, c):
    return _sc31(p, c, zesi31(p, c, cols=(GDPN31,)))


@_reg31("lvl", "activity series as 100 x log level against the mean of the previous three "
        "(in place of the monthly change against the previous three changes)")  # fmt: skip
def _ma31_lvl(p, c):
    return _sc31(p, c, zesi31(p, c, form="lvl"))


@_reg31("eq", "each series weighted to count about once a month (claims and GDPNow down)")
def _ma31_eq(p, c):
    return _sc31(p, c, zesi31(p, c, eq=True))


@_reg31("own", "exposure from the stock's own response to past surprises (slope of the "
        "5-session residual return from the release day on the day's surprise sum)")  # fmt: skip
def _ma31_own(p, c):
    return _sc31(p, c, zesi31(p, c), own31(p, c))


@_reg31("cfnai", "the latest first print of CFNAIMA3 (z-scored over 360 sessions) in place "
        "of the index")  # fmt: skip
def _ma31_cfnai(p, c):
    return _sc31(p, c, zt31(alt31(p, c)[:, 0]))


@_reg31("wei", "the latest first print of the weekly economic index (from 2020-04; z-scored "
        "over 120 sessions) in place of the index")  # fmt: skip
def _ma31_wei(p, c):
    return _sc31(p, c, zt31(alt31(p, c)[:, 1], w=120))


@_reg31("recpro", "minus the latest first print of the smoothed recession probability "
        "(z-scored over 360 sessions) in place of the index")  # fmt: skip
def _ma31_recpro(p, c):
    return _sc31(p, c, -zt31(alt31(p, c)[:, 2]))


@_reg31("small", "the main in half S only (ranks 1,001-2,000 by liquidity)", gated=True)
def _ma31_small(p, c):
    return ops.gate(_sc31(p, c, zesi31(p, c)), _half_s(c) & c.univ)


@_reg31("mkt", "the un-demeaned exposure, neutralised to the market (and styles) only, so "
        "cyclical industries rotate with the index too", neutral="market+style")  # fmt: skip
def _ma31_mkt(p, c):
    return _sc31(p, c, zesi31(p, c), expo31(p, c, demean=False))


@_reg31("strong", "only on sessions with |zESI| >= 1 (no position otherwise)", gated=True)
def _ma31_strong(p, c):
    z = zesi31(p, c)
    return ops.gate(_sc31(p, c, z), (np.abs(z) >= 1)[:, None] & c.univ)


# ---- MA31, second round (after the first three batches, diag1 and diag2): the book is sign(zESI)
# times a fixed cross-section, so its P&L is close to sign(z) x the cyclical-exposure book's. That
# book loses when z < 0 and is flat when z > 0; the change form has the opposite sign to the level;
# the release groups disagree; the market-neutral form (industries rotate too) is the strongest.
# Here: the plateau of ``__mkt`` and of ``__lab``, and the asymmetric reading (``__neg``, chosen
# after the sign split: see the report).


@_reg31("mkt_d15", "``__mkt`` with decay 15", neutral="market+style")
def _ma31_mkt_d15(p, c):
    return _sc31(p, c, zesi31(p, c, decay=15), expo31(p, c, demean=False))


@_reg31("mkt_d60", "``__mkt`` with decay 60 (kernel truncated at 150)", neutral="market+style")
def _ma31_mkt_d60(p, c):
    return _sc31(p, c, zesi31(p, c, decay=60), expo31(p, c, demean=False))


@_reg31("mkt_chg21", "``__mkt`` with the 21-session change of the index", neutral="market+style")
def _ma31_mkt_chg21(p, c):
    return _sc31(p, c, zesi31(p, c, chg=21), expo31(p, c, demean=False))


@_reg31("mkt_lab", "``__mkt`` with the labour-only index", neutral="market+style")
def _ma31_mkt_lab(p, c):
    return _sc31(p, c, zesi31(p, c, cols=_cols31("lab")), expo31(p, c, demean=False))


@_reg31("lab_d15", "labour-only index, decay 15")
def _ma31_lab_d15(p, c):
    return _sc31(p, c, zesi31(p, c, decay=15, cols=_cols31("lab")))


@_reg31("lab_d60", "labour-only index, decay 60 (kernel truncated at 150)")
def _ma31_lab_d60(p, c):
    return _sc31(p, c, zesi31(p, c, decay=60, cols=_cols31("lab")))


@_reg31("neg", "only on sessions with zESI < 0 (short the cyclical exposure after weak data; no "
        "position otherwise)", gated=True)  # fmt: skip
def _ma31_neg(p, c):
    z = zesi31(p, c)
    return ops.gate(_sc31(p, c, z), (z < 0)[:, None] & c.univ)


@_reg31("mkt_cyc_ctrl", "control: the un-demeaned cyclical exposure alone, always long, market "
        "(and style) neutral", neutral="market+style")  # fmt: skip
def _ma31_mkt_cyc_ctrl(p, c):
    return expo31(p, c, demean=False)


# --------------------------------------------------------------------------- MA56
#
# MA56 ``slope_x_bank_slope_beta``: lenders' margins follow the slope of the curve with a lag of
# several quarters, as assets and deposits reprice; reported margins and analysts' estimates
# adjust slowly. Within financials (SIC2 60-67), the stocks most exposed to the slope should
# drift in the direction of its recent change and level. Report:
# docs/alpha_research/reports/macro_etf/MA56.md.
#
# Yields (FRED ``DGS10``, ``DGS3MO``, ``DGS2``, class [C]): per observation date the first
# published value; an observation counts from its ``known`` session (``known_est`` for backfilled
# rows, none after 2005-06). Stored (``Ctx.get`` keys, seedable):
# - ``r2ma56_yk`` (T, 3): the three yields of the latest observation date known by 15:30 of the row
#   (all three published; usually the observation of t-1, sometimes t-2);
# - ``r2ma56_ych`` (T, 3): the daily change (bp) on the observation's own row (session r against
#   session r-1, both observed), NaN where the change was not known within ``LAG56`` sessions of r;
# - ``r2ma56_ykr`` (T, 1): the row at which the change on row r became known.
#
# Factors: ``LVL`` = change of DGS10, ``SLP3`` = change of DGS10 - DGS3MO, ``SLP2`` = change of
# DGS10 - DGS2 (bp), purged of g_SPY with the trailing 252-session slope through s-1. Exposures:
# ``[joint]`` ridge on (LVL, SLP3) (MA16's ``_joint_fit``), the catalogue's [756] window capped at
# ``W16_LONG`` = 700 sessions (ending EXPO_GAP + 1 = 6 sessions before the refit row, refit every
# 21; the changes in it are known by the refit row since LAG56 = 6). ``B`` is used un-demeaned
# within the set (the catalogue's rule; the evaluator's industry neutraliser demeans by SIC2).
#
# State, from ``r2ma56_yk`` only (rows through t): ``S = DGS10 - DGS3MO``; ``c = (S[t] - S[t-k]) /
# std of k-session changes over ZW56 rows``; ``l = zt(S; ZW56)``; state = c + 0.5 l. Score =
# ``B(SLP3) x state`` within SIC2 60-67 (gated: other names hold no position). The evaluator
# ranks and scales each row to gross 1, so the score is sign(state) x rank(B): a timing bet on
# one book (see the report).
#
# Look-back (decision 12): exposure 252 (residual fit and purge slope) + 700 + 4 + 6 + 20 = 982;
# state: the catalogue's 2,520-session windows capped at ZW56 = 720: k + 720 + the publication
# lag (at most 6) = at most 978 sessions (k = 252).

YLD56 = ("DGS10", "DGS3MO", "DGS2")
LAG56 = EXPO_GAP + 1  # a change is used in an exposure only if known within this many sessions
ZW56 = 720
FIN56 = (60, 67)
W56 = W16_LONG
OBS56_FROM = "2005-01-01"


def _yld56_load(p, cut=None) -> dict[str, np.ndarray]:
    """The three stored yield arrays (see the block header). ``cut``: the vintage table as it
    stood at that date (rows known after it removed), for the truncation check."""
    import datetime as _dt

    import polars as pl

    from veyra import config

    dates = p.dates.astype("datetime64[D]")
    last = dates[-1].item()
    lim = last if cut is None else min(last, cut)
    v = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "macro" / "vintages.parquet")
        .filter(
            pl.col("series_id").is_in(list(YLD56))
            & pl.col("date").is_between(_dt.date.fromisoformat(OBS56_FROM), last)
        )
        .with_columns(
            pl.when(pl.col("backfill")).then(pl.col("known_est")).otherwise(pl.col("known"))
            .alias("kn")
        )
        .filter(pl.col("kn") <= lim)
        .collect()
        .sort("series_id", "date", "realtime_start")
        .group_by("series_id", "date", maintain_order=True)
        .first()
        .drop_nulls("value")
    )  # fmt: skip
    w = None
    for j, s in enumerate(YLD56):
        f = v.filter(pl.col("series_id") == s).select(
            "date", pl.col("value").alias(f"v{j}"), pl.col("kn").alias(f"k{j}")
        )
        w = f if w is None else w.join(f, on="date", how="inner")
    w = w.sort("date")
    obs = w["date"].to_numpy().astype("datetime64[D]")
    kn = np.max([w[f"k{j}"].to_numpy().astype("datetime64[D]") for j in range(3)], axis=0)
    val = np.column_stack([w[f"v{j}"].cast(pl.Float64).to_numpy() for j in range(3)])
    T = p.T
    orow = np.searchsorted(dates, obs)
    krow = np.searchsorted(dates, kn)  # first session on or after the known date
    on = (orow < T) & (dates[np.minimum(orow, T - 1)] == obs)
    # known-at levels: the latest observation (largest date) with krow <= t
    yk = np.full((T, 3), np.nan)
    best = np.full(T, -1, dtype=np.int64)
    for i in range(len(obs)):
        if krow[i] < T:
            best[krow[i]] = max(best[krow[i]], i)
    run = -1
    for t in range(T):
        run = max(run, best[t])
        if run >= 0:
            yk[t] = val[run]
    # daily changes on the observation's own row (consecutive sessions both observed)
    lev = np.full((T, 3), np.nan)
    kr_row = np.full(T, np.nan)
    lev[orow[on]] = val[on]
    kr_row[orow[on]] = krow[on]
    ych = (lev - ops.delay(lev, 1)) * 100.0
    kr = np.fmax(kr_row, ops.delay(kr_row[:, None], 1)[:, 0])
    kr[~np.isfinite(ych).all(axis=1)] = np.nan
    late = ~(kr - np.arange(T) <= LAG56)
    ych[late] = np.nan
    return {"yk": yk, "ych": ych, "ykr": kr[:, None]}


def _y56(p, c: Ctx, kind: str) -> np.ndarray:
    return c.get(f"r2ma56_{kind}", lambda: _yld56_load(p)[kind], double=True)


def fac56(p, c: Ctx, tag: str) -> np.ndarray:
    """(T,) daily yield factor ``tag`` (bp) on its observation row, purged of g_SPY (full-day
    data of the row: used through t - 6 in the exposures)."""

    def f():
        ch = np.asarray(_y56(p, c, "ych"), np.float64)
        raw = {
            "lvl": ch[:, 0], "slp3": ch[:, 0] - ch[:, 1], "slp2": ch[:, 0] - ch[:, 2],
            "sht": ch[:, 2],
        }[tag]  # fmt: skip
        return _purge(raw, [np.asarray(_x(p, c, "SPY"), np.float64)])

    return c.get(f"r2ma56_f_{tag}", f)


def expo56(p, c: Ctx, tags: tuple[str, ...] = ("lvl", "slp3"), tag: str = "slp3",
           win: int = W56, demean: bool = False) -> np.ndarray:  # fmt: skip
    """(T, N) the joint shrunk exposure of e to factor ``tag`` among ``tags`` (``B``, or ``Bw``
    = B minus its SIC2 median)."""

    def f():
        F = np.column_stack([fac56(p, c, t) for t in tags])
        return _joint_fit(c, _e(p, c), F, win, ridge=0.1 if len(tags) > 1 else 0.0)

    d = c.get("r2ma56_expo_" + "_".join(tags) + f"_w{win}", f)
    idx = np.arange(p.T) // EXPO_REFIT
    k = tags.index(tag)
    B = d["B"][idx, :, k]
    return B - d["med"][idx, :, k] if demean else B


def slope56(p, c: Ctx, ser: str = "slp3") -> np.ndarray:
    """(T,) the series known at row t: ``slp3`` DGS10 - DGS3MO, ``slp2`` DGS10 - DGS2, ``lvl``
    DGS10 (percent)."""
    yk = np.asarray(_y56(p, c, "yk"), np.float64)
    return {"slp3": yk[:, 0] - yk[:, 1], "slp2": yk[:, 0] - yk[:, 2], "lvl": yk[:, 0]}[ser]


def state56(p, c: Ctx, form: str = "cat", ser: str = "slp3", k: int = 126,
            w: int = ZW56) -> np.ndarray:  # fmt: skip
    """(T,) the catalogue's state on the known-at series: ``chg`` c = k-session change over the
    std of k-session changes in the last ``w`` rows; ``lvl`` l = zt(S; w); ``cat`` c + 0.5 l."""
    S = slope56(p, c, ser)
    ch = S - ops.delay(S[:, None], k)[:, 0]
    sd = ops.ts_std(ch[:, None], w, w)[:, 0]
    with np.errstate(invalid="ignore", divide="ignore"):
        cc = np.where(sd > 0, ch / sd, np.nan)
    if form == "chg":
        return cc
    lv = zt31(S, w)
    return lv if form == "lvl" else cc + 0.5 * lv


def _known_sum56(p, c: Ctx, F: np.ndarray, k: int) -> np.ndarray:
    """(T,) sum of the daily factor F over rows t-k .. t-1 whose change was known by row t."""
    kr = np.asarray(_y56(p, c, "ykr"), np.float64)[:, 0]
    rows = np.arange(p.T)
    out = np.zeros(p.T)
    for j in range(1, k + 1):
        Fj = ops.delay(F[:, None], j)[:, 0]
        kj = ops.delay(kr[:, None], j)[:, 0]
        out += np.where(np.isfinite(Fj) & (kj <= rows), Fj, 0.0)
    out[:k] = np.nan
    return out


def fin56(c: Ctx, lo: int = FIN56[0], hi: int = FIN56[1]) -> np.ndarray:
    """(T, N) universe members with a 2-digit SIC in lo..hi."""
    s = c.sic
    return c.univ & (s >= lo) & (s <= hi)


def _sc56(p, c: Ctx, st: np.ndarray, B: np.ndarray | None = None,
          mask: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """(T, N) exposure x the row's state, within ``mask`` (default the SIC2 60-67 set)."""
    B = expo56(p, c) if B is None else B
    m = fin56(c) if mask is None else mask
    return ops.gate(B * np.asarray(st, np.float32)[:, None], m)


_MA56 = "r2_ma56_slope_x_bank_slope_beta"
_MA56_D = (
    "Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to "
    "daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; "
    "both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change "
    "over the deviation of such changes plus half its z-score, over 720 sessions, from yields "
    "known by t)"
)


def _reg56(suffix: str, desc: str, horizon: str = "3-12m", **kw):
    name = _MA56 + (f"__{suffix}" if suffix else "")
    return alpha(name, FAMILY, "MA56", f"{_MA56_D}: {desc}", horizon=horizon, gated=True, **kw)


@_reg56("", "the catalogue's main: B(SLP3) x (c + 0.5 l), ranked within SIC2 60-67 (its 2,520 "
        "and 756 windows capped by the look-back rule)")  # fmt: skip
def _ma56_main(p, c):
    return _sc56(p, c, state56(p, c))


@_reg56("chg126", "the 126-session change of the slope only")
def _ma56_chg126(p, c):
    return _sc56(p, c, state56(p, c, "chg", k=126))


@_reg56("chg63", "the 63-session change of the slope only")
def _ma56_chg63(p, c):
    return _sc56(p, c, state56(p, c, "chg", k=63))


@_reg56("chg252", "the 252-session change of the slope only")
def _ma56_chg252(p, c):
    return _sc56(p, c, state56(p, c, "chg", k=252))


@_reg56("lvl", "the level of the slope only (its z-score over 720 sessions)")
def _ma56_lvl(p, c):
    return _sc56(p, c, state56(p, c, "lvl"))


@_reg56("perp126", "the state is the sum of the SPY-purged daily slope changes over the last "
        "126 sessions (the part of the slope's move the equity market does not explain)")  # fmt: skip
def _ma56_perp126(p, c):
    return _sc56(p, c, _known_sum56(p, c, fac56(p, c, "slp3"), 126))


@_reg56("b_ctrl", "control: B(SLP3) alone within SIC2 60-67, always long")
def _ma56_b_ctrl(p, c):
    return ops.gate(expo56(p, c), fin56(c))


# ---- MA56, second batch (planned before the first results): the catalogue's other variants
# (the 2s10s slope, banks only, insurers with the level, an all-stock version), the exposure
# window, size, letting SIC2 groups rotate (MA31's lesson), the size of the state (the
# evaluator keeps only its sign), and MA2 built minimally as the doubt test's control.


@_reg56("2s10", "the 2s10s slope (DGS10 - DGS2) in place of the 3-month slope, for the "
        "exposure (joint with LVL) and the state")  # fmt: skip
def _ma56_2s10(p, c):
    B = expo56(p, c, ("lvl", "slp2"), "slp2")
    return _sc56(p, c, state56(p, c, ser="slp2"), B)


@_reg56("w504", "exposure window 504 sessions (the standard one) in place of 700")
def _ma56_w504(p, c):
    return _sc56(p, c, state56(p, c), expo56(p, c, win=EXPO_WIN))


@_reg56("bank", "banks only (SIC2 60)")
def _ma56_bank(p, c):
    return _sc56(p, c, state56(p, c), mask=fin56(c, 60, 60))


@_reg56("ins", "insurers only (SIC2 63): B(LVL) from the same joint fit x the 126-session "
        "change of DGS10 over the deviation of such changes (reinvestment yields)")  # fmt: skip
def _ma56_ins(p, c):
    B = expo56(p, c, tag="lvl")
    return _sc56(p, c, state56(p, c, "chg", ser="lvl"), B, fin56(c, 63, 63))


@_reg56("all", "all stocks, with the within-industry exposure Bw (B minus its SIC2 median)")
def _ma56_all(p, c):
    return _sc56(p, c, state56(p, c), expo56(p, c, demean=True), c.univ)


@_reg56("mkt", "the main neutralised to the market (and styles) only, so the SIC2 groups of "
        "the set (banks, brokers, insurers) rotate with the state too", neutral="market+style")  # fmt: skip
def _ma56_mkt(p, c):
    return _sc56(p, c, state56(p, c))


@_reg56("small", "the main in half S only (the less liquid half by 63-session dollar volume)")
def _ma56_small(p, c):
    return _sc56(p, c, state56(p, c), mask=fin56(c) & _half_s(c))


@_reg56("strong", "the main only on sessions with |state| >= 1 (no position otherwise)")
def _ma56_strong(p, c):
    st = state56(p, c)
    return _sc56(p, c, st, mask=fin56(c) & (np.abs(st) >= 1)[:, None])


def ma2_56(p, c: Ctx, k: int = 10, mask: np.ndarray | None = None) -> np.ndarray:
    """MA2's main, built minimally as a control: ``[joint]`` exposures on LVL and SLP (2s10s),
    504 sessions; IMP = Bw(SLP) x the winsorised purged slope changes of t-k .. t-1 known by t;
    orthogonal to OWN(k) over ``mask`` (default the universe) and gated to it."""
    m = c.univ if mask is None else mask
    S = _known_sum56(p, c, _winsor(fac56(p, c, "slp2")), k)
    v = expo56(p, c, ("lvl", "slp2"), "slp2", EXPO_WIN, demean=True) * S[:, None].astype(np.float32)
    return ops.gate(_orth(v, [own(p, c, k)], m), m)


@_reg56("ma2_ctrl", "control: MA2's main (IMP_orth(SLP; 10) over the universe), built here "
        "because MA2 has no run on this panel", horizon="1-4w")  # fmt: skip
def _ma56_ma2_ctrl(p, c):
    return ma2_56(p, c)


@_reg56("ma2fin_ctrl", "control: MA2's main within SIC2 60-67 only (orthogonalised within the "
        "set)", horizon="1-4w")  # fmt: skip
def _ma56_ma2fin_ctrl(p, c):
    return ma2_56(p, c, mask=fin56(c))


# ---- MA56, round 2 (after the first batch): the book is exactly sign(state) x the B(SLP3) book,
# and that book loses after the slope has steepened: the timing is the wrong way round, and most of
# it is not the same-session factor move. Here: the drift read as an under-reaction (the move the
# exposure implies over the last k sessions, orthogonal to the stock's own move: MA2 at the
# thesis's horizons), and the single-factor slope exposure (not joint with the level).


def imp56(p, c: Ctx, k: int, B: np.ndarray | None = None, mask: np.ndarray | None = None):
    """(T, N) B(SLP3) x the purged slope changes of t-k .. t-1 known by t, orthogonal to OWN(k)
    within ``mask`` (default the SIC2 60-67 set) and gated to it."""
    m = fin56(c) if mask is None else mask
    B = expo56(p, c) if B is None else B
    S = _known_sum56(p, c, fac56(p, c, "slp3"), k)
    return ops.gate(_orth(B * S[:, None].astype(np.float32), [own(p, c, k)], m), m)


@_reg56("imp126", "under-reaction form: B(SLP3) x the purged slope move of the last 126 "
        "sessions, orthogonal to the stock's own residual move over them")  # fmt: skip
def _ma56_imp126(p, c):
    return imp56(p, c, 126)


@_reg56("imp63", "under-reaction form over 63 sessions")
def _ma56_imp63(p, c):
    return imp56(p, c, 63)


@_reg56("imp21", "under-reaction form over 21 sessions", horizon="1-3m")
def _ma56_imp21(p, c):
    return imp56(p, c, 21)


@_reg56("single", "the main with the single-factor slope exposure (SLP3 alone, not joint with "
        "the level)")  # fmt: skip
def _ma56_single(p, c):
    return _sc56(p, c, state56(p, c), expo56(p, c, ("slp3",)))


@_reg56("single_ctrl", "control: the single-factor B(SLP3) alone within SIC2 60-67, always long")
def _ma56_single_ctrl(p, c):
    return ops.gate(expo56(p, c, ("slp3",)), fin56(c))


# ---- MA56, round 3 (after the persistence diagnostic): with the 3-month yield at the floor, daily
# changes of the 10y-3m slope and of the 10-year level correlate 0.96-0.99 in 2009-2015, so the joint
# fit cannot separate them and the joint B(SLP3) barely persists across windows (rank correlation
# 0.11 at 700 sessions; the single-factor B(SLP3) 0.41). Here: the single-factor exposure for banks
# and for the 2s10s slope, and the shortest change of the state (21 sessions) to complete its grid.


@_reg56("chg21", "the 21-session change of the slope only", horizon="1-3m")
def _ma56_chg21(p, c):
    return _sc56(p, c, state56(p, c, "chg", k=21))


@_reg56("bank_single", "banks only (SIC2 60), single-factor B(SLP3)")
def _ma56_bank_single(p, c):
    return _sc56(p, c, state56(p, c), expo56(p, c, ("slp3",)), fin56(c, 60, 60))


@_reg56("2s10_single", "the 2s10s slope with the single-factor exposure B(SLP2) and the 2s10s "
        "state")  # fmt: skip
def _ma56_2s10_single(p, c):
    return _sc56(p, c, state56(p, c, ser="slp2"), expo56(p, c, ("slp2",), "slp2"))


# --------------------------------------------------------------------------- MA63
#
# MA63 ``subindustry_etf_momentum``: industry momentum is strong, but the evaluator's industry
# neutraliser removes it at the 2-digit SIC level. Industry ETFs define groups finer than SIC2 or
# cutting across it (semiconductors, biotech, regional banks, oil services, homebuilders, gold
# miners ...). A stock's residual return after its SIC2 industry (``e``) still loads on these
# groups' ETF spreads, and the groups have momentum of their own. Report:
# docs/alpha_research/reports/macro_etf/MA63.md.
#
# ETF set (fixed from names before any return was seen): every security the security master types
# ``ETF`` whose name, on the ticker segment covering the date of use (``ticker_map``: the name
# changes with the ticker, so a fund renamed into or out of an industry counts only while its name
# says so), matches one of the industry patterns ``IND63`` and none of the exclusions ``EXCL63``
# (leveraged or inverse, not US-only, not plain equity, factor or size screens, the sector SPDRs,
# a company or its preferred, cross-industry themes). An ETF is used at a refit row t0 only once
# it has ``BARS63`` = 756 valid daily returns in the 756 sessions through t0-1 (95%), its
# 63-session median dollar volume through t0-1 is above $5M and its name qualifies at t0; dead
# funds count while they traded (no list from today).
#
# Inputs (``Ctx.get`` keys, seedable): ``r2ma63_x`` (T, 12 + J) log total returns (SPY, the 11
# sector SPDRs, then the J name-selected ETFs; full-day data of the row), ``r2ma63_dv`` (T, 12 + J)
# dollar volume (same), ``r2ma63_lab`` (T, J) the industry code of the name on the row (NaN: name
# does not qualify), ``r2ma63_card`` (T, J) 1 for the card's eleven (SMH, IBB, XBI, OIH, XOP, KBE,
# KRE, XHB, ITB, XRT, GDX) on every row.
#
# Spread ``s_j[u]`` = g_j[u] - a g_SPY[u] - b g_SEC[u]: OLS (with intercept, slopes applied)
# over the 252 sessions through u-1 on SPY and the sector SPDR whose correlation with g_j over
# those sessions is highest (at least 200 joint observations; XLRE and XLC enter once they have
# them). Loadings ``L``: ``[joint]`` ridge (penalty 0.1 x the mean diagonal of the centred X'X)
# of 5-session sums of ``e`` on the 5-sums of the available spreads, 504 sessions ending
# EXPO_GAP + 1 = 6 sessions before the refit row (every 21), shrunk to the SIC2 median by the
# sandwich standard error x sqrt 5 (MA15's estimator; the set of spreads changes by block).
# Score: ``raw_i[t] = sum_j L_ij sum_{u=t-w}^{t-1} s_j[u]`` (w = 126 for the main), ranked.
#
# Look-back (decision 12): refit hold 20 + gap 6 + window 504 + 4 (5-sums) + 252 (purge and
# sector choice of the oldest spread, and the residual fit of the oldest e) = 786 sessions; the
# availability rule reads 756 + 20 = 776. Inside the 1,008 cap.

SEC63 = ("SPY", "XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY", "XLRE", "XLC")
CARD63 = ("SMH", "IBB", "XBI", "OIH", "XOP", "KBE", "KRE", "XHB", "ITB", "XRT", "GDX")
NS63 = len(SEC63)
IND63 = (  # (label, pattern); the first match wins
    ("reit", r"\breits?\b|real estate"),
    ("internet", r"internet|online retail|e-commerce|social media"),
    ("software", r"software|cloud computing|cyber"),
    ("semis", r"semicond"),
    ("hardware", r"networking|technology hardware|telecom|wireless"),
    ("biotech", r"biotech"),
    ("pharma", r"pharma"),
    ("meddev", r"medical device|health ?care equipment"),
    ("hcserv", r"health ?care (?:provider|serv|svcs)"),
    ("regbank", r"regional bank|community bank"),
    ("bank", r"\bbank|banking"),
    ("insur", r"insur"),
    ("capmkt", r"capital market|broker|securities exchange"),
    ("homebuild", r"homebuild|home construction"),
    ("construct", r"building & construction|construction"),
    ("restaurant", r"restaurant"),
    ("retail", r"\bretail"),
    ("food", r"\bfood|beverage"),
    ("leisure", r"leisure|entertainment|\bmedia\b|gaming|casino|lodging|hotel"),
    ("aero", r"aerospace|defen[cs]e"),
    ("airline", r"airline|\bjets\b"),
    ("transport", r"transport|shipping|trucking|railroad"),
    ("oilserv", r"oil (?:& gas )?(?:services|equipment)|oil service|oil & gas equipment"),
    ("refiner", r"refiner"),
    ("midstream", r"\bmlp\b|midstream|pipeline|energy infrastructure"),
    ("eandp", r"oil & gas|exploration|natural gas|unconventional oil|oil equities"),
    ("gold", r"gold miners|gold explorers|silver miners|precious metals miners"),
    (
        "metals",
        r"metals (?:&|and) mining|\bmining\b|\bsteel\b|\bcoal\b|uranium|aluminum|copper|"
        r"lithium|rare earth",
    ),
    ("solar", r"\bsolar\b"),
    ("agri", r"agribusiness|fertili[sz]er|potash|farming"),
    ("chem", r"chemical"),
    ("auto", r"\bauto\b|automobile"),
)
BRAND63 = r"global x(?: fds| funds)?|u\.s\. global (?=jets)"  # fund brands, not a region
EXCL63 = "|".join((
    r"\b[23]x\b|ultra|\bbull\b|\bbear\b|inverse|\bshort\b|leverag|decline of",
    r"global|international|\bintl\b|world|emerging|\bem\b|europe|china|asia|japan|ex-u\.?s|ex us|"
    r"developed|canada|india|brazil|latin|pacific|israel|far east|frontier|gems|acwi|eafe|"
    r"north americ|mexico|africa|russia|korea",
    r"bond|treasury|\bmuni|income|preferred|mortgage-backed|futures|commodit|crude|strategy|"
    r"covered call|buywrite|k-1|\bnotes\b|\betns?\b|physical|currency|hedged|dividend|yield|"
    r"greenhaven",
    r"alphadex|multifactor|multi-factor|momentum|equal weight|smallcap|small cap|small-cap|midcap|"
    r"mid cap|revenue|quality|\besg\b|sustainab|low vol|minimum vol",
    r"select sector",
    r"\binc\b|\bcorp\b|\bpfd\b|series [a-z]\b|%|redeemable|\bshs\b",
    r"contra|us-1|credit|\bsri\b|green|big data|new tech|real estate tech|disrupt",
    r"natural resources|water|robot|artificial intelligence|\bai\b|innovat|blockchain|next gen|"
    r"nextg|disruptive|autonomous|future|internet of things|fintech|millennial|aging|wellness|"
    r"fitness|founder|guru|activist|brands|digital|clean|low carbon|progressive|breakthrough|"
    r"revolution|healthtech|smart|(?<!energy )infrastructure|\b5g\b|nuclear energy",
))  # fmt: skip
BARS63 = 756
DV63 = 5e6
SPAN63 = 252  # spread regression and sector choice
SPMIN63 = 200
_ETF63_MEMO: dict[tuple, dict[str, np.ndarray]] = {}


def ind63_code(name: str | None) -> int:
    """Index into ``IND63`` of a fund name's industry, -1 when it is not a single US industry
    fund under the rule (block comment)."""
    import re

    n = re.sub(BRAND63, " ", (name or "").lower())
    if re.search(EXCL63, n):
        return -1
    for k, (_, pat) in enumerate(IND63):
        if re.search(pat, n):
            return k
    return -1


def etf63_segments(first, last):
    """The qualifying ticker segments (security_id, ticker, start_date, end_date, name, code) of
    ETF-typed securities that overlap [first, last]."""
    import polars as pl

    from veyra import config

    sm = pl.read_parquet(config.DATA_DIR / "clean" / "security_master.parquet",
                         columns=["security_id", "type"])  # fmt: skip
    etf = sm.filter(pl.col("type") == "ETF")["security_id"].implode()
    seg = pl.read_parquet(
        config.DATA_DIR / "clean" / "ticker_map.parquet",
        columns=["security_id", "ticker", "start_date", "end_date", "name"],
    ).filter(
        pl.col("security_id").is_in(etf)
        & (pl.col("start_date") <= last)
        & (pl.col("end_date") >= first)
    )
    code = [ind63_code(n) for n in seg["name"].to_list()]
    seg = seg.with_columns(pl.Series("code", code, dtype=pl.Int64))
    return seg.filter(pl.col("code") >= 0).sort("security_id", "start_date")


def _etf63_load(p) -> dict[str, np.ndarray]:
    """The four stored arrays of the block comment."""
    key = (p.T, str(p.dates[0]), str(p.dates[-1]))
    if key in _ETF63_MEMO:
        return _ETF63_MEMO[key]
    import polars as pl

    from veyra.clean import prices
    from veyra.research import snapshot

    dates = p.dates.astype("datetime64[D]")
    first, last = dates[0].item(), dates[-1].item()
    seg = etf63_segments(first, last)
    sec = snapshot.etf_ids(SEC63)
    missing = [k for k in SEC63 if k not in sec]
    if missing:
        raise KeyError(f"ETFs without a security_id: {missing}")
    ind = sorted(set(seg["security_id"].to_list()) - set(sec.values()))
    ids = [sec[k] for k in SEC63] + ind
    col = {s: j for j, s in enumerate(ids)}
    bars = (
        prices.scan_research()
        .filter(
            pl.col("security_id").is_in(pl.Series(ids, dtype=pl.String).implode())
            & pl.col("date").is_between(first, last)
        )
        .select("security_id", "date", "ret", "dollar_volume")
        .collect()
    )
    T, K, J = p.T, len(ids), len(ind)
    bd = bars["date"].to_numpy().astype("datetime64[D]")
    rows = np.searchsorted(dates, bd)
    ok = (rows < T) & (dates[np.minimum(rows, T - 1)] == bd)
    cols = np.array([col[s] for s in bars["security_id"].to_list()], dtype=np.int64)
    x = np.full((T, K), np.nan)
    dv = np.full((T, K), np.nan)
    ret = bars["ret"].cast(pl.Float64).fill_null(np.nan).to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        x[rows[ok], cols[ok]] = np.log1p(ret[ok])
    dv[rows[ok], cols[ok]] = bars["dollar_volume"].cast(pl.Float64).fill_null(np.nan).to_numpy()[ok]
    lab = np.full((T, J), np.nan)
    for sid, s0, s1, cd in seg.select("security_id", "start_date", "end_date", "code").iter_rows():
        if sid not in col or col[sid] < NS63:
            continue
        r0 = np.searchsorted(dates, np.datetime64(s0, "D"))
        r1 = np.searchsorted(dates, np.datetime64(s1, "D"), side="right")
        lab[r0:r1, col[sid] - NS63] = cd
    card_ids = set(snapshot.etf_ids(CARD63).values())
    card = np.tile(np.array([[1.0 if s in card_ids else 0.0 for s in ind]]), (T, 1))
    out = {"x": x, "dv": dv, "lab": lab, "card": card, "ids": np.array(ind)}
    _ETF63_MEMO.clear()
    _ETF63_MEMO[key] = out
    return out


def _etf63(p, c: Ctx, kind: str) -> np.ndarray:
    return c.get(f"r2ma63_{kind}", lambda: _etf63_load(p)[kind], double=True)


def _win63(v: np.ndarray, w: int, skip: int = 0) -> np.ndarray:
    """Sum of v over rows t-w .. t-1-skip on row t (float64; partial windows at the start)."""
    cs = np.zeros((v.shape[0] + 1,) + v.shape[1:])
    np.cumsum(v, axis=0, out=cs[1:])
    T = v.shape[0]
    hi = np.arange(T) - skip
    lo = np.maximum(np.arange(T) - w, 0)
    return cs[np.maximum(hi, 0)] - cs[np.minimum(lo, np.maximum(hi, 0))]


def spread63(p, c: Ctx) -> np.ndarray:
    """(T, J) spread s_j of the row's own day (full-day data: used through t-1)."""

    def f():
        X = np.asarray(_etf63(p, c, "x"), np.float64)
        spy, y = X[:, 0], X[:, NS63:]
        best = np.full(y.shape, -np.inf)
        s = np.full(y.shape, np.nan)
        for k in range(1, NS63):
            b = X[:, k]
            m = (np.isfinite(spy) & np.isfinite(b))[:, None] & np.isfinite(y)
            a0 = np.where(m, spy[:, None], 0.0)
            b0 = np.where(m, b[:, None], 0.0)
            y0 = np.where(m, y, 0.0)
            n = _win63(m.astype(np.float64), SPAN63)
            sa, sb, sy = (_win63(v, SPAN63) for v in (a0, b0, y0))
            with np.errstate(invalid="ignore", divide="ignore"):
                caa = _win63(a0 * a0, SPAN63) - sa * sa / n
                cbb = _win63(b0 * b0, SPAN63) - sb * sb / n
                cyy = _win63(y0 * y0, SPAN63) - sy * sy / n
                cab = _win63(a0 * b0, SPAN63) - sa * sb / n
                cay = _win63(a0 * y0, SPAN63) - sa * sy / n
                cby = _win63(b0 * y0, SPAN63) - sb * sy / n
                det = caa * cbb - cab * cab
                ba = (cay * cbb - cby * cab) / det
                bb = (cby * caa - cay * cab) / det
                corr = cby / np.sqrt(cbb * cyy)
                res = y - ba * spy[:, None] - bb * b[:, None]
            okk = (n >= SPMIN63) & np.isfinite(corr) & (det > 0)
            upd = okk & (corr > best)
            best[upd] = corr[upd]
            s[upd] = res[upd]
        return s

    return c.get("r2ma63_s", f, double=True)


def dvmed63(p, c: Ctx) -> np.ndarray:
    """(T, J) median dollar volume of the name-selected ETFs over rows t-63 .. t-1 (0 where
    fewer than 50 of them have a bar)."""

    def f():
        import warnings

        from numpy.lib.stride_tricks import sliding_window_view

        dv = np.asarray(_etf63(p, c, "dv"), np.float64)[:, NS63:]
        med = np.zeros(dv.shape)
        v = sliding_window_view(dv, 63, axis=0)  # (T-62, J, 63): rows r .. r+62
        with np.errstate(invalid="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            mm = np.nanmedian(v, axis=2)
        mm[~(np.isfinite(v).sum(axis=2) >= 50)] = 0.0
        med[63:] = mm[:-1]  # row t: rows t-63 .. t-1
        return med

    return c.get("r2ma63_dvmed", f, double=True)


def avail63(p, c: Ctx) -> np.ndarray:
    """(T, J) bool: the ETF may be used on row t (name qualifies at t; BARS63 sessions of bars
    and a 63-session median dollar volume above DV63, both through t-1)."""

    def f():
        X = np.asarray(_etf63(p, c, "x"), np.float64)[:, NS63:]
        lab = np.asarray(_etf63(p, c, "lab"))
        nb = _win63(np.isfinite(X).astype(np.float64), BARS63)
        return np.isfinite(lab) & (nb >= 0.95 * BARS63) & (dvmed63(p, c) > DV63)

    return c.get("r2ma63_av", f)


def _cols63(p, c: Ctx, t0: int, mode: str) -> np.ndarray:
    """Spreads used by the block starting at row t0: ``all`` the available ones, ``card`` the
    card's eleven among them, ``ind1`` the most liquid (63-session median dollar volume through
    t0-1) of each industry code."""
    cols = np.flatnonzero(avail63(p, c)[t0])
    if mode == "card":
        cols = cols[np.asarray(_etf63(p, c, "card"))[t0, cols] > 0]
    elif mode == "ind1" and len(cols):
        lab = np.asarray(_etf63(p, c, "lab"))[t0, cols]
        dvm = dvmed63(p, c)[t0, cols]
        keep = [cols[m][np.argmax(dvm[m])] for g in np.unique(lab) for m in [lab == g]]
        cols = np.sort(np.array(keep, dtype=np.int64))
    return cols


def _ridge63(X: np.ndarray, Y: np.ndarray, M: np.ndarray, ridge: float):
    """Per column of Y (W, G), the ridge fit of Y on X (W, K) over the rows where M (W, G) is
    true, with intercept: slopes and their sandwich standard errors x sqrt(SUM), (G, K) each.
    Columns observed on every row share one inverse."""
    W, K = X.shape
    G = Y.shape[1]
    b = np.full((G, K), np.nan)
    se = np.full((G, K), np.nan)
    eye = np.eye(K)
    full = M.all(axis=0)
    if full.any():
        f = np.flatnonzero(full)
        sx = X.sum(axis=0)
        Sxx = X.T @ X - np.outer(sx, sx) / W
        Ainv = np.linalg.inv(Sxx + ridge * np.diagonal(Sxx).mean() * eye)
        Yf = Y[:, f]
        sy = Yf.sum(axis=0)
        Sxy = X.T @ Yf - np.outer(sx, sy) / W
        Syy = (Yf * Yf).sum(axis=0) - sy * sy / W
        bf = (Ainv @ Sxy).T
        rss = Syy - 2 * (bf * Sxy.T).sum(axis=1) + np.einsum("fi,ij,fj->f", bf, Sxx, bf)
        s2 = np.maximum(rss, 0) / max(W - K - 1, 1)
        dg = ((Ainv @ Sxx) * Ainv).sum(axis=1)
        b[f] = bf
        se[f] = np.sqrt(s2[:, None] * np.maximum(dg, 0)[None, :]) * np.sqrt(SUM)
    part = np.flatnonzero(~full)
    XX = (X[:, :, None] * X[:, None, :]).reshape(W, K * K) if len(part) else None
    for a in range(0, len(part), 400):
        q = part[a : a + 400]
        Mq = M[:, q].astype(np.float64)
        Yq = np.where(M[:, q], Y[:, q], 0.0)
        nq = Mq.sum(axis=0)
        sx = Mq.T @ X
        Sxx = (Mq.T @ XX).reshape(-1, K, K) - sx[:, :, None] * sx[:, None, :] / nq[:, None, None]
        sy = Yq.sum(axis=0)
        Sxy = Yq.T @ X - sx * sy[:, None] / nq[:, None]
        Syy = (Yq * Yq).sum(axis=0) - sy * sy / nq
        lam = ridge * np.diagonal(Sxx, axis1=1, axis2=2).mean(axis=1)
        with np.errstate(invalid="ignore", divide="ignore"):
            Ainv = np.linalg.inv(Sxx + lam[:, None, None] * eye)
        bq = np.einsum("gij,gj->gi", Ainv, Sxy)
        rss = Syy - 2 * (bq * Sxy).sum(axis=1) + np.einsum("gi,gij,gj->g", bq, Sxx, bq)
        s2 = np.maximum(rss, 0) / np.maximum(nq - K - 1, 1)
        dg = ((Ainv @ Sxx) * Ainv).sum(axis=2)
        b[q] = bq
        se[q] = np.sqrt(s2[:, None] * np.maximum(dg, 0)) * np.sqrt(SUM)
    return b, se


def fit63(p, c: Ctx, mode: str = "all", ridge: float = 0.1, win: int = EXPO_WIN,
          gap: int = EXPO_GAP) -> list:  # fmt: skip
    """Per refit block r (rows r*21 .. r*21+20): None, or (cols, idx, B, med, sd): the spreads
    used (indexes into J), the stocks with a loading (indexes into N), the shrunk loadings B and
    their SIC2 medians, (len(idx), len(cols)) float32, and each spread's daily standard deviation
    over the fit window. Block r uses e and spreads through row r*21 - gap - 1 (``gap`` = w + 1
    for the ``oos`` forms: the fit ends before the momentum window starts)."""

    def f():
        e5 = ops.ts_sum(_e(p, c), SUM, SUM)
        s = spread63(p, c)
        sv = np.isfinite(s)
        S5 = ops.ts_sum(np.where(sv, s, 0.0), SUM, SUM)
        V5 = ops.ts_sum(sv.astype(np.float64), SUM, SUM)
        T = e5.shape[0]
        univ, sic = c.univ, c.sic
        out = []
        for t0 in range(0, T, EXPO_REFIT):
            hi = t0 - gap
            lo = hi - win
            blk = None
            cols = _cols63(p, c, t0, mode) if lo >= 0 else np.zeros(0, dtype=np.int64)
            if len(cols):
                cols = cols[(V5[lo:hi, cols] == SUM).mean(axis=0) >= 0.9]
            inu = np.flatnonzero(univ[t0 : t0 + EXPO_REFIT].any(axis=0))
            if len(cols) and len(inu) >= 30:
                X = np.where(V5[lo:hi, cols] == SUM, S5[lo:hi, cols], 0.0)
                y = np.asarray(e5[lo:hi, inu], np.float64)
                M = np.isfinite(y)
                g = M.sum(axis=0) >= int(0.6 * win)
                stocks = inu[g]
                b, se = _ridge63(X, y[:, g], M[:, g], ridge)
                ok = np.isfinite(b).all(axis=1) & np.isfinite(se).all(axis=1) & (se > 0).all(axis=1)
                m = ok & univ[t0, stocks]
                if m.sum() >= 30:
                    gs = sic[t0, stocks].astype(np.int64)
                    med = np.tile(np.median(b[m], axis=0), (len(stocks), 1))
                    for s_ in np.unique(gs[m]):
                        gm = m & (gs == s_)
                        if s_ >= 0 and gm.sum() >= 5:
                            med[gs == s_] = np.median(b[gm], axis=0)
                    vb = np.var(b[m], axis=0)
                    tau2 = np.maximum(vb - np.mean(se[m] ** 2, axis=0), 0.1 * vb)
                    w = tau2 / (tau2 + se**2)
                    B = w * b + (1 - w) * med
                    with np.errstate(invalid="ignore"):
                        sd = np.nanstd(s[lo:hi, cols], axis=0)
                    blk = (cols, stocks[ok], B[ok].astype(np.float32),
                           med[ok].astype(np.float32), sd)  # fmt: skip
            out.append(blk)
        return out

    return c.get(f"r2ma63_fit_{mode}_{ridge}_{win}_{gap}", f)


def mom63(p, c: Ctx, w: int = 126, skip: int = 0, z: bool = False) -> np.ndarray:
    """(T, J) spread j summed over rows t-w .. t-1-skip (a missing day counts 0); ``z``: over
    its 252-session daily standard deviation through t-1 x sqrt(w - skip)."""

    def f():
        s = spread63(p, c)
        ok = np.isfinite(s)
        m = _win63(np.where(ok, s, 0.0), w, skip)
        if z:
            n = _win63(ok.astype(np.float64), SPAN63)
            s1 = _win63(np.where(ok, s, 0.0), SPAN63)
            s2 = _win63(np.where(ok, s * s, 0.0), SPAN63)
            with np.errstate(invalid="ignore", divide="ignore"):
                sd = np.sqrt(np.maximum(s2 - s1 * s1 / n, 0) / (n - 1))
                m = np.where(n >= SPMIN63, m / (sd * np.sqrt(w - skip)), np.nan)
        return m

    return c.get(f"r2ma63_mom_{w}_{skip}_{int(z)}", f, double=True)


def score63(p, c: Ctx, fit: list, mom: np.ndarray, kind: str = "B") -> np.ndarray:
    """(T, N) sum_j L_ij mom_j[t] over the block's spreads: ``B`` the shrunk loadings, ``Bw`` minus
    their SIC2 median, ``top1`` only the spread with the largest |B| x its standard deviation."""
    T = p.T
    out = np.full(p.ret.shape, np.nan, dtype=np.float32)
    for r, blk in enumerate(fit):
        if blk is None:
            continue
        cols, idx, B, med, sd = blk
        rows = slice(r * EXPO_REFIT, min((r + 1) * EXPO_REFIT, T))
        Mm = np.nan_to_num(np.asarray(mom[rows][:, cols], np.float64))
        if kind == "top1":
            j = np.argmax(np.abs(B) * sd[None, :], axis=1)
            out[rows, idx] = Mm[:, j] * B[np.arange(len(idx)), j][None, :]
        else:
            L = B - med if kind == "Bw" else B
            out[rows, idx] = Mm @ np.asarray(L, np.float64).T
    return out


_MA63 = "r2_ma63_subindustry_etf_momentum"
_MA63_D = (
    "Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual "
    "5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), "
    "times each spread's recent sum"
)


def _reg63(suffix: str, desc: str, horizon: str = "1-3m", **kw):
    name = _MA63 + (f"__{suffix}" if suffix else "")
    return alpha(name, FAMILY, "MA63", f"{_MA63_D}: {desc}", horizon=horizon, **kw)


def _sc63(p, c, w: int = 126, skip: int = 0, mode: str = "all", ridge: float = 0.1,
          kind: str = "B", z: bool = False, oos: bool = False,
          win: int = EXPO_WIN) -> np.ndarray:  # fmt: skip
    fit = fit63(p, c, mode, ridge, win, w + 1 if oos else EXPO_GAP)
    return score63(p, c, fit, mom63(p, c, w, skip, z), kind)


@_reg63("", "every available industry ETF, spread sums over rows t-126 .. t-1 (the catalogue's "
        "main)")  # fmt: skip
def _ma63_main(p, c):
    return _sc63(p, c)


@_reg63("w21", "spread sums over 21 sessions")
def _ma63_w21(p, c):
    return _sc63(p, c, 21)


@_reg63("w63", "spread sums over 63 sessions")
def _ma63_w63(p, c):
    return _sc63(p, c, 63)


@_reg63("w252s21", "spread sums over rows t-252 .. t-22 (skip the last month)")
def _ma63_w252s21(p, c):
    return _sc63(p, c, 252, 21)


@_reg63("top1", "only the spread with the largest standardised loading (|L| x the spread's sd)")
def _ma63_top1(p, c):
    return _sc63(p, c, kind="top1")


@_reg63("card11", "the card's eleven industry ETFs only (as available)")
def _ma63_card11(p, c):
    return _sc63(p, c, mode="card")


@_reg63("ind1", "one ETF per industry code, the most liquid at the refit (fewer, less collinear "
        "spreads)")  # fmt: skip
def _ma63_ind1(p, c):
    return _sc63(p, c, mode="ind1")


@_reg63("ridge1", "ridge penalty 1.0 x the mean diagonal (ten times the standard)")
def _ma63_ridge1(p, c):
    return _sc63(p, c, ridge=1.0)


@_reg63("bw", "loadings minus their SIC2 median (Bw)")
def _ma63_bw(p, c):
    return _sc63(p, c, kind="Bw")


@_reg63("zmom", "each spread's sum over its 252-session sd x sqrt 126 (risk-adjusted trend)")
def _ma63_zmom(p, c):
    return _sc63(p, c, z=True)


@_reg63("mkt", "the main neutralised to market and style instead of industry (keeps the SIC2 "
        "mean of the score)", neutral="market+style")  # fmt: skip
def _ma63_mkt(p, c):
    return _sc63(p, c)


@_reg63("orth", "the main orthogonal to the stock's own residual momentum (e summed over rows "
        "t-126 .. t-1), each day over the universe")  # fmt: skip
def _ma63_orth(p, c):
    return _orth(_sc63(p, c), [own(p, c, 126)], c.univ)


@_reg63("indmom_ctrl", "control: SIC2 industry momentum, the members' mean log return summed "
        "over rows t-126 .. t-1; market+style neutral (industry neutralisation removes it)",
        neutral="market+style")  # fmt: skip
def _ma63_indmom_ctrl(p, c):
    return c.group_mean(ops.delay(ops.ts_sum(c.lr, 126, 100), 1))


@_reg63("mom61_ctrl", "control: 6-1 stock momentum, log returns summed over rows t-126 .. t-22 "
        "over the 252-session sd through t-1")  # fmt: skip
def _ma63_mom61_ctrl(p, c):
    return ops.delay(ops.ts_sum(c.lr, 105, 84), 22) / ops.delay(ops.ts_std(c.lr, 252, 200), 1)


@_reg63("own_ctrl", "control: the stock's own SIC2-residual momentum, e summed over rows t-126 .. "
        "t-1")  # fmt: skip
def _ma63_own_ctrl(p, c):
    return own(p, c, 126)


# ---- MA63, round 2 (after the first batch: the main's P&L is 59% explained by the 12-1 momentum
# book, beta 0.39, residual -0.58 at h0). The loadings are fitted on a window that contains the
# momentum window, so sum_j L_ij sum s_j is largely the in-sample fitted part of the stock's OWN
# residual return over those sessions (40-odd collinear spreads overfit: in-window weekly R2 4-13%,
# out-of-sample daily R2 0.16%). Here the loadings are fitted on the 504 sessions that end before
# the momentum window starts (``oos``: gap = w + 1), so the score holds only the groups' moves.


@_reg63("oos", "loadings fitted on the 504 sessions before the momentum window (no overlap with "
        "the stock's own returns in it), spread sums over rows t-126 .. t-1")  # fmt: skip
def _ma63_oos(p, c):
    return _sc63(p, c, oos=True)


@_reg63("oos_w21", "as __oos, spread sums over 21 sessions")
def _ma63_oos_w21(p, c):
    return _sc63(p, c, 21, oos=True)


@_reg63("oos_w63", "as __oos, spread sums over 63 sessions")
def _ma63_oos_w63(p, c):
    return _sc63(p, c, 63, oos=True)


@_reg63("oos_w252s21", "as __oos, spread sums over rows t-252 .. t-22; the fit window is 470 "
        "sessions so the look-back stays inside the cap")  # fmt: skip
def _ma63_oos_w252s21(p, c):
    return _sc63(p, c, 252, 21, oos=True, win=470)


@_reg63("oos_ind1", "as __oos, one ETF per industry code (the most liquid at the refit)")
def _ma63_oos_ind1(p, c):
    return _sc63(p, c, mode="ind1", oos=True)


@_reg63("oos_card11", "as __oos, the card's eleven industry ETFs only")
def _ma63_oos_card11(p, c):
    return _sc63(p, c, mode="card", oos=True)


@_reg63("oos_top1", "as __oos, only the spread with the largest standardised loading")
def _ma63_oos_top1(p, c):
    return _sc63(p, c, kind="top1", oos=True)


# ---- MA63, round 3 (after round 2: with out-of-window loadings the 126-session form is flat, 0.04
# at h0, and the short windows are negative (21 sessions -0.42, 63 sessions -0.37); only the
# 12-1 form is positive, 0.32 at h0). Here: the plateau around 12-1 (6-1, 9-1, 12-0), and the 12-1
# form with fewer spreads, the card's eleven, a heavier ridge, risk-adjusted sums and market+style
# neutralisation. Fits ending before a 252-session window use 470 sessions (look-back cap).


@_reg63("oos_w126s21", "as __oos, spread sums over rows t-126 .. t-22 (6-1)")
def _ma63_oos_w126s21(p, c):
    return _sc63(p, c, 126, 21, oos=True)


@_reg63("oos_w189s21", "as __oos, spread sums over rows t-189 .. t-22 (9-1)")
def _ma63_oos_w189s21(p, c):
    return _sc63(p, c, 189, 21, oos=True)


@_reg63("oos_w252", "as __oos, spread sums over rows t-252 .. t-1 (no skip), fit over 470 sessions")
def _ma63_oos_w252(p, c):
    return _sc63(p, c, 252, oos=True, win=470)


@_reg63("oos_w252s21_ind1", "as __oos_w252s21, one ETF per industry code")
def _ma63_oos_w252s21_ind1(p, c):
    return _sc63(p, c, 252, 21, mode="ind1", oos=True, win=470)


@_reg63("oos_w252s21_card11", "as __oos_w252s21, the card's eleven industry ETFs only")
def _ma63_oos_w252s21_card11(p, c):
    return _sc63(p, c, 252, 21, mode="card", oos=True, win=470)


@_reg63("oos_w252s21_ridge1", "as __oos_w252s21, ridge penalty 1.0 x the mean diagonal")
def _ma63_oos_w252s21_ridge1(p, c):
    return _sc63(p, c, 252, 21, ridge=1.0, oos=True, win=470)


@_reg63("oos_w252s21_z", "as __oos_w252s21, each spread's sum over its 252-session sd x sqrt 231")
def _ma63_oos_w252s21_z(p, c):
    return _sc63(p, c, 252, 21, z=True, oos=True, win=470)


@_reg63("oos_w252s21_mkt", "as __oos_w252s21, neutralised to market and style instead of industry",
        neutral="market+style")  # fmt: skip
def _ma63_oos_w252s21_mkt(p, c):
    return _sc63(p, c, 252, 21, oos=True, win=470)


# ---- MA63, round 3b (after __oos_ind1, 0.34 at h0: one spread per industry is the best 126-session
# form): its window plateau.


@_reg63("oos_ind1_w63", "as __oos_ind1, spread sums over 63 sessions")
def _ma63_oos_ind1_w63(p, c):
    return _sc63(p, c, 63, mode="ind1", oos=True)


@_reg63("oos_ind1_w126s21", "as __oos_ind1, spread sums over rows t-126 .. t-22 (6-1)")
def _ma63_oos_ind1_w126s21(p, c):
    return _sc63(p, c, 126, 21, mode="ind1", oos=True)


@_reg63("oos_ind1_w189s21", "as __oos_ind1, spread sums over rows t-189 .. t-22 (9-1)")
def _ma63_oos_ind1_w189s21(p, c):
    return _sc63(p, c, 189, 21, mode="ind1", oos=True)
