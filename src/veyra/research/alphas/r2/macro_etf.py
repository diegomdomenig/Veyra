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

from veyra.research import ops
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
