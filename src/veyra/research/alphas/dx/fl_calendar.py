"""Calendar-driven daily-idea alphas (docs/daily_ideas/market_relations.md, themes F and R).

- F7 ``tom_cash_reversal``: around each turn of the month, short names held most by
  mutual-fund advisers (Form ADV class of their 13F filers) before the turn and long them
  after it (cash needs ahead of month-end, reinvestment after).
- R5 ``aday_beta_gate``: + beta rank at the close before a scheduled macro announcement
  (FOMC statement, employment report, CPI, PPI), zero on other days. The bet is on beta
  itself, so it is neutralised by industry only (style neutralisation would remove beta):
  stated before evaluation.
- R3 ``fomc_constrained_lag``: after an FOMC statement, minus the 2-year Treasury yield
  change on the statement day (as published: known the next session) x a financial
  constraint rank (small, levered, no dividend, low cash flow), for h sessions.

Return-day convention: the score on row t is the position held from close t to close t+1.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _fl_data as D
from veyra.research.panel import LOOKBACK_SESSIONS

GRIDS: dict[str, dict] = {}
MACRO = config.DATA_DIR / "clean" / "macro"


# --------------------------------------------------------------------------- F7

T2_SETTLEMENT = np.datetime64("2017-09-05")


def month_first_rows(p) -> np.ndarray:
    d = p.dates.astype("datetime64[D]")
    m = d.astype("datetime64[M]")
    return np.flatnonzero(np.r_[False, m[1:] != m[:-1]])


def fund_share(p) -> np.ndarray:
    """(T, N) share of market cap held by 13F filers whose adviser is a mutual-fund adviser
    (Form ADV ``mutual_fund``), latest quarter public at t."""

    def f():
        from veyra.links import ownership
        from veyra.research.alphas.dx import _fl_own as O
        from veyra.research.alphas.rx import _own_build as b

        pos, _ = b.load()
        d = pl.read_parquet(O.ADV_CLASS, columns=["filer_cik", "period", "known",
                                                  "adviser_type"])  # fmt: skip
        cls = (d.filter(pl.col("adviser_type").is_not_null()).sort("known")
               .group_by("filer_cik", "period")
               .agg((pl.col("adviser_type").last() == "mutual_fund").alias("mf")))  # fmt: skip
        x = pos.join(cls, on=["filer_cik", "period"], how="left").with_columns(
            pl.col("mf").fill_null(False)
        )
        agg = x.group_by("security_id", "period").agg(
            pl.col("value").filter(pl.col("mf")).sum().alias("mfv"),
            pl.col("value").sum().alias("inst"))  # fmt: skip
        agg = O.with_mcap_q(agg, ownership.quarter_mcaps())
        agg = agg.with_columns((pl.col("mfv") / pl.col("mcap")).clip(0.0, 1.0).alias("fs"))
        return O.lay_quarters(p, agg, "fs")

    return D.cached(p, "fund_share", f)


def _f7(p, c, k):
    fs = c.get("fl_fund_share", lambda: fund_share(p))
    sc = np.where(c.univ, np.where(np.isfinite(fs), fs, 0.0), np.nan)
    out = np.where(c.univ, 0.0, np.nan)
    for T in month_first_rows(p):
        s = 1 if p.dates[T] >= T2_SETTLEMENT else 0
        neg = slice(max(T - k - 1 + s, 0), max(T - 1 + s, 0))  # returns of T-k .. T-1
        pos = slice(max(T - 1 + s, 0), min(T + k - 1 + s, p.T))  # returns of T .. T+k-1
        out[neg] = -sc[neg]
        out[pos] = sc[pos]
    return out


GRIDS["tom_cash_reversal"] = D.grid(
    "tom_cash_reversal", "F7",
    lambda k: "Turn-of-month cash cycle: short the mutual-fund-adviser 13F ownership share "
    f"over the {k} sessions before the month's first session, long it over the {k} from it "
    "(one session later after the move to T+2 settlement, 2017-09-05); zero otherwise",
    _f7, (2, 4, 8), 4, "k", horizon="1-2w")  # fmt: skip


# --------------------------------------------------------------------------- R5

ADAY_RELEASES = ("FOMC statement (meeting)", "Employment Situation", "Consumer Price Index",
                 "Producer Price Index")  # fmt: skip


def aday_rows(p) -> np.ndarray:
    """Rows of sessions with a scheduled FOMC statement, employment, CPI or PPI release
    (dates are published weeks ahead)."""
    r = pl.read_parquet(MACRO / "releases.parquet").filter(pl.col("release").is_in(ADAY_RELEASES))
    d = np.unique(r["date"].to_numpy().astype("datetime64[D]"))
    dates = p.dates.astype("datetime64[D]")
    i = np.searchsorted(dates, d)
    ok = (i < p.T) & (dates[np.minimum(i, p.T - 1)] == d)
    return np.unique(i[ok])


def _r5(p, c, w):
    beta = c.get(f"fl_beta_{w}", lambda: ops.delay(ops.ts_beta(p.ret, c.mkt, w, w // 2), 0))
    out = np.where(c.univ & np.isfinite(beta), 0.0, np.nan)
    rows = aday_rows(p) - 1  # the close before the announcement session
    rows = rows[rows >= 0]
    out[rows] = beta[rows]
    return out


GRIDS["aday_beta_gate"] = D.grid(
    "aday_beta_gate", "R5",
    lambda w: f"Announcement-day beta: {w}-session market beta at the close before a FOMC "
    "statement, employment, CPI or PPI release session, zero otherwise (industry-neutral "
    "only)",
    _r5, (126, 252, 504), 252, "w", horizon="1d", neutral="industry")  # fmt: skip


# --------------------------------------------------------------------------- R3


def fomc_shock(p) -> np.ndarray:
    """(T,) 2-year Treasury yield change (bp) on each FOMC statement day, placed on the session
    it is known (the day after: FRED daily closes), NaN otherwise."""
    from veyra.macro import asof as A

    f = pl.read_parquet(MACRO / "fomc.parquet").filter(pl.col("statement_date").is_not_null())
    sd = set(f["statement_date"].to_list())
    dates = p.dates.astype("datetime64[D]")
    ch = A.asof_change("DGS2", list(dates.astype(object)), how="diff")
    obs = ch["obs_date"].to_list()
    val = ch["change"].to_numpy()
    out = np.full(p.T, np.nan)
    seen = set()
    for r in range(p.T):
        o = obs[r]
        if o is not None and o in sd and o not in seen and o < dates[r].item():
            seen.add(o)  # first session whose known 2-year yield includes the statement day
            out[r] = 100 * float(val[r])
    return out


def constraint_rank(p, c) -> np.ndarray:
    """Mean of cross-sectional ranks: small size, high liabilities/assets, no dividend in the
    trailing year, low cash flow over assets (all known at t)."""

    def f():
        mc = c.fund("mcap")
        lev = c.fund("liabilities") / c.fund("assets")
        cfo = c.fund("cfo_ttm") / c.fund("assets")
        div = ops.ts_sum(np.where(np.isfinite(p.div), p.div, 0.0), 252, 1)
        parts = [-c.rank(np.log(np.where(mc > 0, mc, np.nan))), c.rank(lev),
                 c.rank((div <= 0).astype(float)), -c.rank(cfo)]  # fmt: skip
        with np.errstate(invalid="ignore"):
            return np.nanmean(np.stack(parts), axis=0)

    return c.get("fl_constraint", f)


def _r3(p, c, h):
    sh = c.get("fl_fomc_shock", lambda: fomc_shock(p))
    sd = np.nanstd(sh[: p.index(np.datetime64("2012-01-03", "D").item())])
    z = sh / sd if sd > 0 else sh
    cr = constraint_rank(p, c)
    out = np.where(c.univ & np.isfinite(cr), 0.0, np.nan)
    for r in np.flatnonzero(np.isfinite(z)):
        out[r : r + h] = -z[r] * cr[r : r + h]
    return out


GRIDS["fomc_constrained_lag"] = D.grid(
    "fomc_constrained_lag", "R3",
    lambda h: "After an FOMC statement: minus the statement-day 2-year yield change "
    "(standardised on pre-2012 statements, known the next session) x financial-constraint "
    f"rank (small, levered, no dividend, low cash flow), held {h} sessions",
    _r3, (3, 5, 10), 5, "h", horizon="1w")  # fmt: skip


# --------------------------------------------------------------------------- F2

SP500 = config.DATA_DIR / "clean" / "sec" / "events_sp500.parquet"


def _row_on_or_after(p, d) -> int:
    return int(np.searchsorted(p.dates.astype("datetime64[D]"), np.datetime64(d, "D")))


def _f2(p, c, h):
    def f():
        e = pl.read_parquet(SP500).filter(pl.col("security_id").is_not_null()
                                          & pl.col("known").is_not_null())  # fmt: skip
        pos = {s: i for i, s in enumerate(p.ids)}
        out = np.zeros((p.T, p.N))
        for r in e.iter_rows(named=True):
            j = pos.get(r["security_id"])
            if j is None:
                continue
            k = _row_on_or_after(p, r["known"])
            td = r["trade_day"] or r["effective"] or r["known"]
            t = _row_on_or_after(p, td)
            if k >= p.T:
                continue
            merger = any(w in (r["reason"] or "").lower() for w in ("acquir", "merg", "spin"))
            if r["action"] == "delete" and not merger:
                out[k : min(t, p.T), j] -= 1.0  # short from known to the trade-day close
                out[t : t + h, j] += 1.0  # long after
            elif r["action"] == "add":
                out[t : t + max(h // 3, 1), j] -= 1.0  # short after the addition is traded
        return out

    x = c.get(f"fl_f2_{h}", f)
    return np.where(c.univ, x, np.nan)


GRIDS["sp500_event_path"] = D.grid(
    "sp500_event_path", "F2",
    lambda h: "S&P 500 event path: non-merger deletions short from `known` to the trade-day "
    f"close and long {h} sessions after; additions short {max(h // 3, 1)} sessions after the "
    "trade day",
    _f2, (21, 42, 84), 42, "h", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- F5


def period_to_date(lr: np.ndarray, first: np.ndarray) -> np.ndarray:
    """(T, N) float64 sum of the finite ``lr`` from the start of each period (``first``: the
    sorted first rows of the periods) through each row; NaN before the first period. Summed
    per period in double precision: a running sum over the whole panel, differenced, loses
    precision in float32 and carries every earlier row."""
    out = np.full(lr.shape, np.nan)
    bounds = np.r_[first, lr.shape[0]]
    for f0, f1 in zip(bounds[:-1], bounds[1:], strict=True):
        x = np.asarray(lr[f0:f1], dtype=np.float64)
        out[f0:f1] = np.cumsum(np.where(np.isfinite(x), x, 0.0), axis=0)
    return out


def quarter_bounds(p) -> tuple[np.ndarray, np.ndarray]:
    """(first, last) rows of each calendar quarter."""
    d = p.dates.astype("datetime64[D]")
    q = d.astype("datetime64[M]").astype(int) // 3
    first = np.flatnonzero(np.r_[True, q[1:] != q[:-1]])
    last = np.flatnonzero(np.r_[q[1:] != q[:-1], False])
    return first, last


def _f5(p, c, k):
    from veyra.research.alphas.dx import _fl_own as O

    act = c.get("fl_active_share", lambda: O.owner_share(p, "active"))
    first, last = quarter_bounds(p)
    qtd = period_to_date(c.lr, first)
    sc = c.rank(qtd) * np.where(np.isfinite(act), act, 0.0)
    out = np.where(c.univ, 0.0, np.nan)
    for L in last:
        out[max(L - k, 0) : L] = sc[max(L - k, 0) : L]  # into the quarter end: dress up
        # first k sessions of the next quarter: the reverse, on the last quarter's ranks
        out[L : L + k] = -sc[L][None, :] * np.ones((min(k, p.T - L), 1))
    return np.where(np.isfinite(out), out, np.where(c.univ, 0.0, np.nan))


GRIDS["qend_window_dressing"] = D.grid(
    "qend_window_dressing", "F5",
    lambda k: f"Window dressing: over the last {k} sessions of a quarter long quarter-to-date "
    "winners / short losers (rank x active 13F ownership share); the reverse (frozen at the "
    f"quarter-end ranks) over the first {k} of the next",
    _f5, (3, 5, 10), 5, "k", horizon="1-2w")  # fmt: skip


# --------------------------------------------------------------------------- R8


def _r8(p, c, w):
    def f():
        v = pl.read_parquet(MACRO / "cboe.parquet").filter(pl.col("index").is_in(["VIX", "VVIX"]))
        dates = p.dates.astype("datetime64[D]")
        res = c.lr - c.beta * np.log1p(c.mkt)[:, None]
        parts = []
        for ix in ("VIX", "VVIX"):
            x = v.filter(pl.col("index") == ix).sort("date")
            dd = x["date"].to_numpy().astype("datetime64[D]")
            lv = np.log(x["close"].to_numpy())
            s = np.full(p.T, np.nan)
            i = np.searchsorted(dates, dd)
            ok = (i < p.T) & (dates[np.minimum(i, p.T - 1)] == dd)
            s[i[ok]] = lv[ok]
            ds = np.diff(s, prepend=np.nan)
            # the index's close of day t is published after the close: betas use data to t-1
            b = ops.delay(ops.ts_beta(res, ds, w, w // 2), 1)
            parts.append(ops.cs_zscore(-b, c.univ, clip=3.0))
        with np.errstate(invalid="ignore"):
            return np.nanmean(np.stack(parts), axis=0)

    return c.get(f"fl_r8_{w}", lambda: D.cached(p, f"r8_{w}", f))


GRIDS["vix_vov_beta"] = D.grid(
    "vix_vov_beta", "R8",
    lambda w: f"Minus the {w}-session beta of the market-residual return on daily log changes "
    "of VIX and of VVIX (z-scored, averaged)",
    _r8, (63, 126, 252), 126, "w", horizon="1m")  # fmt: skip


# --------------------------------------------------------------------------- R7


def _series_on_rows(p, sid: str, backfill: bool | None = None) -> np.ndarray:
    """(T,) latest value of FRED series ``sid`` known at each session (ALFRED vintages)."""
    from veyra.macro import asof as A

    d = A.asof(sid, list(p.dates.astype("datetime64[D]").astype(object)), backfill=backfill)
    return d["value"].cast(pl.Float64).to_numpy()


def _r7(p, c, w):
    def f():
        epu = _series_on_rows(p, "USEPUINDXD", backfill=None)
        with np.errstate(invalid="ignore", divide="ignore"):
            d = np.diff(np.log(np.where(epu > 0, epu, np.nan)), prepend=np.nan)
        # value known at t is the previous day's index: its change pairs with day t-1's
        # return, so regress the previous session's residual return on it
        res = c.lr - c.beta * np.log1p(c.mkt)[:, None]
        b = ops.ts_beta(ops.delay(res, 1), d, w, w // 2)
        return -b

    return c.get(f"fl_r7_{w}", lambda: D.cached(p, f"r7_{w}", f))


GRIDS["uncertainty_beta"] = D.grid(
    "uncertainty_beta", "R7",
    lambda w: f"Minus the {w}-session beta of the market-residual return on daily log changes "
    "in the economic policy uncertainty index (USEPUINDXD, as published; ALFRED backfill "
    "before 2014)",
    _r7, (126, 252, 504), 252, "w", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- R9


def _r9(p, c, w):
    def f():
        from veyra.research.alphas.dx import fl_flow

        e = fl_flow.etf_returns(p)
        infl = np.log1p(e["TIP"]) - np.log1p(e["IEF"])  # breakeven proxy (same-day)
        return ops.ts_beta(c.rel_lr, infl, w, w // 2)

    beta = c.get(f"fl_r9_beta_{w}", lambda: D.cached(p, f"r9_beta_{w}_{price_tag(p)}", f))
    sb = c.get("fl_stock_bond_corr", lambda: _stock_bond_corr(p))
    return beta * (-np.sign(sb))[:, None]


def _stock_bond_corr(p) -> np.ndarray:
    from veyra.research.alphas.dx import fl_flow

    e = fl_flow.etf_returns(p)
    s, b = np.log1p(e["SPY"]), np.log1p(e["TLT"])
    return ops.ts_corr(s[:, None], b[:, None], 63, 42)[:, 0]


GRIDS["inflation_beta_signed"] = D.grid(
    "inflation_beta_signed", "R9",
    lambda w: f"{w}-session beta of the SIC2-relative return on a breakeven proxy (TIP minus "
    "IEF ETF return) x the sign of minus the 63-session SPY-TLT correlation",
    _r9, (126, 252, 504), 252, "w", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- F6


def _f6(p, c, k):
    fs = c.get("fl_fund_share", lambda: fund_share(p))
    ist = c.get("fl_inst_share", lambda: _inst_share_cal(p, c))
    d = p.dates.astype("datetime64[D]")
    yr = d.astype("datetime64[Y]")
    first_row = np.flatnonzero(np.r_[True, yr[1:] != yr[:-1]])
    ytd = period_to_date(c.lr, first_row)
    loser = -c.rank(ytd) + 0.5  # 0 (winner) .. 1 (loser)
    retail = 1.0 - np.clip(np.nan_to_num(ist), 0, 1)
    fund = np.nan_to_num(fs)
    md = (d - d.astype("datetime64[M]")).astype(int) + 1  # day of month
    mo = d.astype("datetime64[M]").astype(int) % 12 + 1
    out = np.where(c.univ, 0.0, np.nan)
    oct_ = (mo == 10) & (md >= 15)
    dec = (mo == 12) & (md >= 10)
    out[oct_] = -(loser * fund)[oct_]
    out[dec] = -(loser * retail)[dec]
    # reversal legs: the first k sessions of November and of January, scores frozen at the
    # last session of October / December
    starts = np.flatnonzero(np.r_[False, (mo[1:] != mo[:-1])])
    for s in starts:
        if mo[s] == 11:
            out[s - 1 : s - 1 + k] = (loser * fund)[s - 1][None, :]
        elif mo[s] == 1:
            out[s - 1 : s - 1 + k] = (loser * retail)[s - 1][None, :]
    return np.where(c.univ, np.nan_to_num(out), np.nan)


def _inst_share_cal(p, c):
    from veyra.research.alphas.dx import _fl_own as O

    iv = O.inst_value(p)
    mc = c.fund("mcap")
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(mc > 0, np.clip(iv / mc, 0, 1.5), np.nan)


GRIDS["tax_loss_owner_calendar"] = D.grid(
    "tax_loss_owner_calendar", "F6",
    lambda k: "Tax-loss calendar: short year-to-date losers x mutual-fund-adviser 13F share "
    "from Oct 15, x retail share (1 - 13F share) from Dec 10; long the same scores (frozen at "
    f"the month's last close) for the first {k} sessions of November / January",
    _f6, (5, 10, 20), 10, "k", horizon="1-4w")  # fmt: skip


# --------------------------------------------------------------------------- R6


def fomc_cycle_week(p) -> np.ndarray:
    """(T,) FOMC-cycle week of the *return day* of each row (the next session), Cieslak-
    Morse-Vissing-Jorgensen style: week k covers days 7k-1 .. 7k+5 after the latest scheduled
    meeting's last day (day -1 is the eve of a meeting). Schedules are public in advance.
    -1 before the first meeting."""
    f = pl.read_parquet(MACRO / "fomc.parquet").filter(pl.col("type") == "meeting")
    sd = np.unique(f["meeting_end"].to_numpy().astype("datetime64[D]"))
    d = p.dates.astype("datetime64[D]")
    one = np.timedelta64(1, "D")
    r = np.r_[d[1:], d[-1] + one]  # return day of each row
    i = np.searchsorted(sd, r + one, side="right") - 1
    days = (r - sd[np.clip(i, 0, None)]).astype(int)
    return np.where(i >= 0, (days + 1) // 7, -1)


def _r6(p, c, w):
    vol = ops.ts_std(c.lr, w, w // 2)
    wk = fomc_cycle_week(p)
    sign = np.where(wk < 0, 0.0, np.where(wk % 2 == 0, 1.0, -1.0))
    return vol * sign[:, None]


GRIDS["fomc_cycle_xs"] = D.grid(
    "fomc_cycle_xs", "R6",
    lambda w: f"FOMC cycle: long speculative ({w}-session volatility) names in even weeks "
    "since the last FOMC meeting, short them in odd weeks (industry-neutral only: the bet "
    "is the volatility factor's timing)",
    _r6, (21, 63, 126), 63, "w", horizon="1w", neutral="industry")  # fmt: skip


# --------------------------------------------------------------------------- R4


def _r4(p, c, n):
    def f():
        from veyra.research.alphas.dx import fl_flow

        tlt = np.log1p(fl_flow.etf_returns(p)["TLT"])
        fo = pl.read_parquet(MACRO / "fomc.parquet").filter(pl.col("statement_date")
                                                            .is_not_null())  # fmt: skip
        sd = np.unique(fo["statement_date"].to_numpy().astype("datetime64[D]"))
        dates = p.dates.astype("datetime64[D]")
        rows = np.searchsorted(dates, sd)
        rows = rows[(rows < p.T)]
        rows = rows[np.isin(dates[rows], sd)]
        y = c.rel_lr
        out = np.full((p.T, p.N), np.nan)
        # row t uses the last n statements known at t (on rows before t) and within
        # LOOKBACK_SESSIONS of t (decision 12: FOMC spacing is irregular, so a count alone can
        # reach past the cap). The set changes only when a statement becomes known (row r + 1)
        # or leaves the window (row r + LOOKBACK_SESSIONS + 1): one fit per segment between
        # those rows
        cps = np.unique(np.r_[rows + 1, rows + LOOKBACK_SESSIONS + 1])
        cps = cps[(cps >= rows[n - 1] + 1) & (cps < p.T)] if rows.size >= n else cps[:0]
        for i, t in enumerate(cps):
            known = rows[rows < t][-n:]
            use = known[known >= t - LOOKBACK_SESSIONS]
            end = cps[i + 1] if i + 1 < cps.size else p.T
            if use.size == 0:
                continue
            x = tlt[use]
            Y = y[use]
            ok = np.isfinite(Y) & np.isfinite(x)[:, None]
            xm = np.where(ok, x[:, None], np.nan)
            with np.errstate(invalid="ignore", divide="ignore"):
                xc = xm - np.nanmean(xm, axis=0)
                yc = Y - np.nanmean(np.where(ok, Y, np.nan), axis=0)
                b = np.nansum(xc * yc, axis=0) / np.nansum(xc * xc, axis=0)
                b = np.where(ok.sum(axis=0) >= n // 2, b, np.nan)
            # held from the session after the latest statement to the next statement day
            # (inclusive) or the next row a statement leaves the window
            out[t:end] = b
        return -out

    return c.get(f"fl_r4_{n}", lambda: D.cached(p, f"r4_v3_{n}", f))


GRIDS["mp_exposure_premium"] = D.grid(
    "mp_exposure_premium", "R4",
    lambda n: "Monetary-policy exposure: minus the beta of the SIC2-relative return on the TLT "
    f"return over the last {n} FOMC statement days within 4 years (1,008 sessions)",
    _r4, (8, 16, 31), 31, "n", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- R10

SURVEYS = MACRO / "surveys.parquet"


def nowcast_revisions(p) -> np.ndarray:
    """(T,) sum of the day's GDPNow revisions (change of the nowcast for the same target
    quarter, in percentage points) on its ``known`` session; 0 on sessions without one, NaN
    before the first nowcast (2014-05)."""
    s = (pl.read_parquet(SURVEYS)
         .filter((pl.col("source") == "GDPNow") & (pl.col("series") == "GDP Nowcast"))
         .sort("period", "released")
         .with_columns(pl.col("value").diff().over("period").alias("rev"))
         .filter(pl.col("rev").is_not_null()))  # fmt: skip
    dates = p.dates.astype("datetime64[D]")
    kn = s["known"].to_numpy().astype("datetime64[D]")
    r = np.searchsorted(dates, kn)
    ok = r < p.T
    out = np.zeros(p.T)
    np.add.at(out, r[ok], s["rev"].to_numpy()[ok])
    first = s["known"].min()
    out[dates < np.datetime64(first, "D")] = np.nan
    return out


R10_RMS = LOOKBACK_SESSIONS  # sessions of revisions behind the RMS scale (with the sums' w)


def _r10(p, c, w):
    def f():
        from veyra.research.alphas.dx import fl_flow

        e = fl_flow.etf_returns(p)
        cyc = np.log1p(e["XLI"]) - np.log1p(e["XLP"])
        return ops.delay(ops.ts_beta(c.rel_lr, cyc, 252, 120), 1)

    beta = c.get("fl_r10_beta", lambda: D.cached(p, "r10_beta", f))
    rev = nowcast_revisions(p)
    s = ops.ts_sum(rev[:, None], w, w)[:, 0]
    # RMS over the last LOOKBACK - w sessions of sums (it was expanding from the first
    # nowcast): the oldest revision read is LOOKBACK - 1 sessions back (decision 12)
    sd = np.sqrt(ops.ts_mean((s**2)[:, None], R10_RMS - w, 1)[:, 0])
    with np.errstate(invalid="ignore", divide="ignore"):
        z = np.where(sd > 0, s / sd, np.nan)
    return beta * z[:, None]


GRIDS["nowcast_cyclical"] = D.grid(
    "nowcast_cyclical", "R10",
    lambda w: f"GDPNow revisions summed over {w} sessions (scaled by their RMS over the last "
    f"{R10_RMS - w} sessions) x "
    "252-session beta of the SIC2-relative return on XLI minus XLP (from 2014-05 only)",
    _r10, (10, 21, 42), 21, "w", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- R2


def release_gap(p, c, n: int = 40) -> np.ndarray:
    """(T, N) on each release session (``aday_rows``): the stock's implied move (its
    exposures to SPY and TLT, OLS over the previous ``n`` release sessions only, times the
    ETFs' returns that session) minus its actual log return; NaN elsewhere. Daily closes:
    under the panel's same-close execution the session's close is the information set."""

    def f():
        from veyra.research.alphas.dx import fl_flow

        e = fl_flow.etf_returns(p)
        spy, tlt = np.log1p(e["SPY"]), np.log1p(e["TLT"])
        lr = c.lr
        rows = aday_rows(p)
        out = np.full((p.T, p.N), np.nan)
        for k in range(n, rows.size):
            use = rows[k - n : k]
            X = np.column_stack([np.ones(n), spy[use], tlt[use]])
            if not np.isfinite(X).all():
                continue
            Y = lr[use]
            ok = np.isfinite(Y).all(axis=0)
            if not ok.any():
                continue
            B, *_ = np.linalg.lstsq(X, Y[:, ok], rcond=None)
            r = rows[k]
            if not (np.isfinite(spy[r]) and np.isfinite(tlt[r])):
                continue
            implied = B[1] * spy[r] + B[2] * tlt[r]
            out[r, np.flatnonzero(ok)] = implied - lr[r, ok]
        return out

    return c.get("fl_r2_gap", lambda: D.cached(p, f"r2_gap_{price_tag(p)}", f))


def _r2(p, c, h):
    g = ops.ffill(release_gap(p, c), limit=h - 1)
    return np.where(c.univ, np.nan_to_num(g), np.nan)


GRIDS["release_window_catchup"] = D.grid(
    "release_window_catchup", "R2",
    lambda h: "Release-day catch-up (FOMC statement, employment, CPI, PPI sessions): implied "
    "move from SPY/TLT exposures estimated on the previous 40 release days minus the actual "
    f"return, held {h} sessions (daily-close version)",
    _r2, (1, 2, 3), 2, "h", horizon="1-3d")  # fmt: skip
