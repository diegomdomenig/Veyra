"""Round 2, batch 4: forced flows on known dates (ideas M7-M15 and M21 of
``reports/intraday/ideas_round2_mechanics.md``). Report: ``reports/intraday/r2_flows.md``.

In-sample window only (to ``ph.IS_END``). Every run is logged with ``events.log_run(family="r2_flows")``.

**Calendar** (:func:`calendar`, now ``intraday.calendar.calendar``): per session, monthly option expiry (third Friday, or the
session before when it is a holiday), quarterly expiry (= the S&P quarterly rebalance and share
true-up, effective after that close), month and quarter ends, the last two sessions of a month,
MSCI rebalances (last session of February, May, August, November), the Russell reconstitution
(``events_russell.parquet``) and S&P 500 change trade days (``events_sp500.parquet``).

**Evaluators.**

- :func:`hold_log` (now ``auction.hold_log``): auction-to-auction holds of any length (entry at the closing auction of
  session d0 or the opening auction of d0, exit at the closing or opening auction of d1), on the
  auction family's dataset (``auction.View``; sessions from 2010). Returns are with splits and
  dividends; the SPY hedge is SPY's auction prices over the same interval. Costs: two auction
  sides (``auction_bps``) plus the hedge's share of one SPY order per (d0, d1) batch. ``capped``:
  $25k above 10% of the smaller of the two auctions' dollar volume.
- Stock entries in continuous trading go through ``events.run`` (``CostModel(spread_model=
  "quote")``): :func:`bucket_signal` turns a (session, security_id, side) table into a signal.
- ETF trades: :func:`etf_days` (one row per ETF and session: auction prices, 5-minute prices,
  the model's half-spread at 15:30) and :func:`etf_result` (entry at the 15:30-15:35 VWAP, or
  the closing auction for overnight legs; exits at an auction). Spreads follow the quote model:
  SPY, QQQ, IWM and DIA at their measured values, other ETFs at the bar estimate.

**Decision times** (unit-tested in ``tests/test_r2_flows.py``):

- M9 index changes: an S&P change is used from its ``known`` session (the session after the
  17:15 announcement); trades on the trade day need ``known <= trade_day``.
- M7 share true-up: share counts are the latest cover-page count with ``avail`` on or before
  the decision session (the Friday a week before the true-up), compared with the count
  available at the previous quarter's decision session.
- M10/M11/M12/M14: ETF prices to 15:30 (15:55 for SPY's Arca MOC, cut-off 15:59) of the
  session; leveraged-ETF dollar volume through d-1; vol-control exposure from SPY closes
  through d-1 or d-2.
- M13 dividends: pay dates from ``data/raw/dividends.parquet``, used from the declaration date.
- M15: 13F holdings with ``known`` on or before the quarter's last session.
- M21: prices to 14:00 of the session.
"""

from __future__ import annotations

import warnings
from datetime import date, timedelta

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research import ph
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import auction as A
from veyra.research.intraday.alphas.auction import _cum, hold_log, hold_returns  # noqa: F401
from veyra.research.intraday.calendar import _on_or_before, calendar, third_friday  # noqa: F401

FAMILY = "r2_flows"
SP500 = config.DATA_DIR / "clean" / "sec" / "events_sp500.parquet"
RUSSELL = config.DATA_DIR / "clean" / "sec" / "events_russell.parquet"
LAST = ph.IS_END  # never read later sessions here
QUOTE = C.CostModel(spread_model="quote")


# --------------------------------------------------------------------------- calendar

# ``third_friday``, ``_on_or_before`` and ``calendar`` live in ``intraday.calendar`` (imported above).


def rows_of(dates: np.ndarray, days) -> np.ndarray:
    """Row of each date in ``dates`` (-1 where it is not a session)."""
    d = np.asarray(days, dtype="datetime64[D]")
    r = np.searchsorted(dates, d)
    rc = np.minimum(r, len(dates) - 1)
    return np.where((r < len(dates)) & (dates[rc] == d), r, -1)


# --------------------------------------------------------------------------- evaluators


# ``_cum``, ``hold_returns`` and ``hold_log`` live in ``auction`` (imported above).


def is_sessions(dates: np.ndarray) -> np.ndarray:
    a0, a1 = P.WINDOWS["is"]
    return dates[(dates >= np.datetime64(a0)) & (dates <= np.datetime64(a1))]


def summarise(name: str, tl: pl.DataFrame, sessions: np.ndarray, idea: str,
              params: dict | None = None, log: bool = True, spec: E.Spec | None = None
              ) -> E.Result:  # fmt: skip
    """``events.summarise`` plus one ``log_run`` row (family r2_flows)."""
    spec = spec or E.Spec(exit="auction", entry="auction", hedge="SPY")
    res = E.summarise(name, spec, tl, sessions, 0)
    if log:
        E.log_run(res, FAMILY, idea, params or {})
    return res


def cluster_t(tl: pl.DataFrame, col: str = "gross", by: str = "session") -> tuple[float, int]:
    """t-stat of the mean of per-cluster mean ``col`` (clusters = event days), and the number
    of clusters."""
    g = tl.group_by(by).agg(pl.col(col).mean())[col].to_numpy()
    if g.size < 3:
        return float("nan"), int(g.size)
    return float(g.mean() / (g.std(ddof=1) / np.sqrt(g.size))), int(g.size)


def table_row(res: E.Result, label: str = "") -> dict:
    s = res.summary
    by = res.by_year.filter(pl.col("n") > 0)
    tl = res.trades
    ev_days = tl["session"].n_unique() if tl.height else 0
    return {
        "candidate": label or res.name, "n": s["n_trades"], "event_days": ev_days,
        "days_per_year": ev_days / max(res.by_year.height, 1),
        "trades_per_event_day": s["n_trades"] / max(ev_days, 1),
        "gross_bps": s["gross_bps"], "t": s["t_gross"], "cost_bps": s["cost_bps"],
        "net_bps": s["net_bps"], "hit": s["hit_rate"], "sh_g": s["sharpe_gross"],
        "sh_n": s["sharpe_net"], "yrs_pos": int((by["gross_bps"] > 0).sum()),
        "yrs": by.height, "top5": s["top5pct_days_share"], "capped": s["capped_share"],
    }  # fmt: skip


def by_year(res: E.Result) -> dict:
    return {int(r["year"]): round(r["gross_bps"], 1) if r["n"] else None
            for r in res.by_year.iter_rows(named=True)}  # fmt: skip


# --------------------------------------------------------------------------- events.run glue


def bucket_signal(tbl: pl.DataFrame, bucket: int):
    """``events.run`` signal: +side at the end of ``bucket`` for each (session, security_id,
    side) row of ``tbl``; the first row wins when several share a (session, security)."""
    t = tbl.select("session", "security_id", "side")

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        out = np.zeros((b.D, B.NB, b.N), np.int8)
        pos = {s: i for i, s in enumerate(b.ids)}
        r = rows_of(b.dates, t["session"].to_numpy())
        c = np.array([pos.get(s, -1) for s in t["security_id"].to_list()], dtype=np.int64)
        ok = np.flatnonzero((r >= 0) & (c >= 0))
        ok = ok[E.first_per_cell((r[ok], c[ok]), (b.D, b.N))]
        out[r[ok], bucket, c[ok]] = t["side"].to_numpy()[ok].astype(np.int8)
        return out

    return fn


def run_bucket(tbl: pl.DataFrame, bucket: int, name: str, exit="close",
               cm: C.CostModel = QUOTE, hedge: str | None = "SPY", window: str = "is",
               allow_ph: bool = False) -> E.Result:  # fmt: skip
    spec = E.Spec(exit=exit, entry="vwap", hedge=hedge, cost=cm)
    return E.run(bucket_signal(tbl, bucket), spec, window, name, allow_ph=allow_ph)


def subset_result(base: E.Result, keep: pl.DataFrame, name: str, idea: str,
                  params: dict | None = None, log: bool = True,
                  window: str = "is") -> E.Result:  # fmt: skip
    """``base`` restricted to the (session, security_id) pairs of ``keep``; the SPY hedge cost
    is recomputed for the subset's batches (as ``eod.subset``)."""
    from veyra.research.intraday.alphas import eod

    t = base.trades.join(keep.select("session", "security_id").unique(),
                         on=["session", "security_id"])  # fmt: skip
    res = eod.subset(base, t.select("session", "bucket", "col"), name)
    if log:
        E.log_run(res, FAMILY, idea, params or {}, window=window)
    return res


# --------------------------------------------------------------------------- M9 index changes


def sp500_events(v: A.View, window: str = "is") -> pl.DataFrame:
    """S&P 500 adds and deletes whose trade day (the close index funds trade at) is in the
    auction dataset, with rows ``r_td`` (trade day) and ``r_kn`` (``known``: the session after
    the announcement), ``flow`` (+1 add, -1 delete), ``col`` in the dataset and
    ``continues`` (the security still has a close 5 sessions after the trade day; deletions that
    do not are acquisitions, which S&P's announcement states, so this stands in for the
    announced reason) and ``pit`` (known on or before the trade day). Trade days end at the
    window's last session."""
    pos = {s: i for i, s in enumerate(v.ad.ids)}
    last = ph.window(window)[1]
    e = pl.read_parquet(SP500).filter(pl.col("security_id").is_not_null(),
                                      pl.col("trade_day") <= last)  # fmt: skip
    e = e.with_columns(
        pl.col("security_id").replace_strict(pos, default=-1, return_dtype=pl.Int64).alias("col"),
        pl.Series("r_td", rows_of(v.dates, e["trade_day"].to_numpy())),
        pl.Series("r_kn", rows_of(v.dates, e["known"].to_numpy())),
        pl.when(pl.col("action") == "add").then(1).otherwise(-1).alias("flow"),
        (pl.col("known") <= pl.col("trade_day")).alias("pit"),
    ).filter((pl.col("col") >= 0) & (pl.col("r_td") >= 0))
    # renames (one security added and deleted on the same date) are not index flows
    ren = e.group_by("security_id", "effective").agg(pl.col("action").n_unique().alias("na"))
    e = e.join(ren, on=["security_id", "effective"]).filter(pl.col("na") == 1).drop("na")
    T = len(v.dates)
    r5 = np.minimum(e["r_td"].to_numpy() + 5, T - 1)
    cont = np.isfinite(v.close[r5, e["col"].to_numpy()])
    return e.with_columns(pl.Series("continues", cont))


# --------------------------------------------------------------------------- panel extras

# The top-1000 v6 panel file these round-2 modules were written against, pinned when the panel
# cache moved to v7 with an input stamp (2026-12-16) so their behaviour does not change. Note it
# is the top-1000 panel under ``data/research``, not the current universe's (``P.cache_path()``).
PANEL_NPZ = config.DATA_DIR / "research" / f"panel_v6_{P.DEV_END.isoformat()}.npz"


def _panel_rows(v: A.View) -> np.ndarray:
    z = np.load(PANEL_NPZ, allow_pickle=False)
    pd_ = z["dates"]
    r = np.searchsorted(pd_, v.dates)
    if not np.array_equal(pd_[np.minimum(r, len(pd_) - 1)], v.dates):
        raise ValueError("auction sessions missing from the panel")
    return r


def _panel_cols(v: A.View) -> np.ndarray:
    """(N,) column of each auction-dataset security in the cached panel file, matched by id
    (the dataset may have been built on another panel)."""
    z = np.load(PANEL_NPZ, allow_pickle=False)
    pos = {str(s): i for i, s in enumerate(z["ids"])}
    miss = sum(s not in pos for s in v.ad.ids)
    if miss:
        raise ValueError(f"{miss} auction-dataset securities are not in {PANEL_NPZ.name}: "
                         "rebuild the auction dataset")  # fmt: skip
    return np.array([pos[s] for s in v.ad.ids], dtype=np.int64)


def panel_slice(v: A.View, names: tuple[str, ...]) -> dict[str, np.ndarray]:
    """(T, N) arrays of the daily panel (``split``, ``div``, ``volume``, ...) on the auction
    dataset's sessions and securities, read one array at a time from the cached panel file
    (rows after the dataset's last session are discarded on read)."""
    z = np.load(PANEL_NPZ, allow_pickle=False)
    r, c = _panel_rows(v), _panel_cols(v)
    return {k: np.asarray(z[k][r][:, c], dtype=np.float64) for k in names}


def fund_slice(v: A.View, items: tuple[str, ...] = ("mcap",)) -> dict[str, np.ndarray]:
    """(T, N) fundamentals laid on the panel (``veyra.research.fund`` cache, e.g. ``mcap``:
    company market cap from point-in-time share counts), sliced like :func:`panel_slice`."""
    d = sorted((config.DATA_DIR / "research").glob(f"fund_v2_{P.DEV_END.isoformat()}_*"))
    if not d:
        raise FileNotFoundError("no fundamentals cache; run `veyra sec build`")
    r, c = _panel_rows(v), _panel_cols(v)
    return {it: np.asarray(np.load(d[-1] / f"{it}.npy", mmap_mode="r")[r][:, c],
                           dtype=np.float64) for it in items}  # fmt: skip


def adv(v: A.View, w: int = 21) -> np.ndarray:
    """(T, N) mean dollar volume over sessions d-w .. d-1."""
    return A._lag(A.ts_mean(np.asarray(v.ad.dv, dtype=np.float64), w, max(5, w // 4)))


# --------------------------------------------------------------------------- M7 share true-up


def shares_asof(v: A.View) -> tuple[np.ndarray, np.ndarray]:
    """(T, N) latest cover-page share count available on each session (``avail`` on or before
    it, so usable that session) and the session index it became available."""
    from veyra.sec import ciks as CK
    from veyra.sec import fundamentals as FU

    fund = pl.read_parquet(FU.FUND_PATH).filter(pl.col("item") == "shares_out")
    vals, since = FU.asof(fund, "shares_out", v.dates, CK.for_ids(list(v.ad.ids)),
                          stale=FU.SHARES_STALE_DAYS)  # fmt: skip
    return vals, since


def share_change(v: A.View, d_now: np.ndarray, d_prev: np.ndarray, shares: np.ndarray,
                 since: np.ndarray, split: np.ndarray) -> np.ndarray:  # fmt: skip
    """(len(d_now), N) relative change in the share count between the counts available at
    rows ``d_prev`` and ``d_now``, in the same split basis (a count is in the units of its
    availability session; splits in between are taken out, spin-offs are none)."""
    from veyra.sec import caps

    ls = np.cumsum(np.log(caps.share_splits(split, v.dates, list(v.ad.ids))), axis=0)
    N = shares.shape[1]
    cols = np.arange(N)
    a_now = np.clip(since[d_now], 0, None)
    a_prev = np.clip(since[d_prev], 0, None)
    with np.errstate(invalid="ignore", divide="ignore"):
        adj = np.exp(ls[a_now, cols[None, :]] - ls[a_prev, cols[None, :]])
        out = shares[d_now] / (shares[d_prev] * adj) - 1
    bad = (since[d_now] < 0) | (since[d_prev] < 0)
    return np.where(bad, np.nan, out)


def trueup_table(v: A.View, lead: int = 5) -> pl.DataFrame:
    """One row per (quarterly true-up, member security): the true-up session ``r_e`` (third
    Friday of March, June, September, December), the decision session ``r_d`` = ``lead``
    sessions before it, the share change ``ds`` between the counts available at ``r_d`` and at
    the previous true-up's decision session, ``score`` = ds x market cap / ADV (both as of
    ``r_d``), and the event-day outcomes used by the first stage: abnormal log closing-auction
    volume ``abn_cav`` (against the median of the previous 21 sessions, minus the event's
    cross-sectional median) and the close dislocation ``dev`` (close print over the last
    continuous trade). Members of ``r_d`` only."""
    cal = calendar(v.dates)
    q = cal.filter(pl.col("quad"))["session"].to_numpy()
    r_e = rows_of(v.dates, q)
    r_e = r_e[r_e - lead >= 0]
    r_d = r_e - lead
    shares, since = shares_asof(v)
    split = panel_slice(v, ("split",))["split"]
    mcap = fund_slice(v)["mcap"]
    av = adv(v)
    ca_vol = np.asarray(v.ad.ca_vol, dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        lca = np.log(np.where(ca_vol > 0, ca_vol, np.nan))
    out = []
    for i in range(1, len(r_e)):
        dn, dp, e = r_d[i], r_d[i - 1], r_e[i]
        ds = share_change(v, np.array([dn]), np.array([dp]), shares, since, split)[0]
        new = since[dn] > dp  # a count published since the previous decision
        base = np.nanmedian(lca[max(0, e - 21) : e], axis=0)
        ab = lca[e] - base
        mem = v.member[dn] & v.member[e] & np.isfinite(ab)
        ab = ab - np.nanmedian(np.where(mem, ab, np.nan))
        with np.errstate(invalid="ignore", divide="ignore"):
            dev = np.asarray(v.ad.ca)[e] / np.asarray(v.ad.last_reg)[e] - 1
            score = ds * mcap[dn] / av[dn]
        j = np.flatnonzero(mem)
        out.append(pl.DataFrame({
            "event": v.dates[e], "r_e": e, "r_d": dn, "r_dp": dp, "col": j,
            "ds": ds[j], "new_count": new[j], "score": score[j], "abn_cav": ab[j],
            "dev": dev[j].astype(np.float64), "mcap": mcap[dn, j], "adv": av[dn, j],
            "primary": np.asarray(v.ad.primary)[dn, j] > 0,
        }))  # fmt: skip
    return pl.concat(out)


# --------------------------------------------------------------------------- ETF days


def _clean_daily(tickers: list[str], first: date, last: date = LAST) -> pl.DataFrame:
    """(date, ticker, security_id, close, dollar_volume, dividend, split_factor) from the clean
    daily bars for ``tickers`` (as traded that day)."""
    from veyra.clean import prices

    return (
        prices.scan_research().filter(pl.col("ticker").is_in(tickers),
                             pl.col("date").is_between(first, last))
        .select("date", "ticker", "security_id", "close", "dollar_volume", "dividend",
                "split_factor", "ret")
        .collect()
    )  # fmt: skip


def etf_days(years: list[int], tickers: tuple[str, ...] | None = None) -> pl.DataFrame:
    """One row per (ETF, regular session) of ``years`` (in-sample): auction prices ``oa``,
    ``ca`` (closing auction print, else the last regular trade), 5-minute last prices ``c1000``,
    ``c1500``, ``c1530``, ``c1545``, ``c1555``, the 15:30-15:35 VWAP ``v1530`` and 09:35-09:40
    VWAP ``v0935``, the bar half-spread estimate at 15:30-16:00 ``hs_bar`` and the quote-model
    one ``hs`` (SPY, QQQ, IWM, DIA measured; others the bar estimate), the dividend going ex
    that session ``div``, ``early``. Derived: ``prev_ca`` and the next session's ``oa_next`` /
    ``ca_next`` / ``div_next`` / ``v0935_next`` (taken before any filtering, so filter early
    closes after calling this)."""
    from veyra.intraday import trades as T

    if max(years) > LAST.year:
        raise PermissionError(f"the research window ends on {LAST}")
    rows = []
    prev = B.load_year(years[0] - 1) if years[0] - 1 in B.years_built() else None
    ks = {k: B.bucket_of(k) for k in ("10:00", "15:00", "15:30", "15:45", "15:55")}
    for y in years:
        b = B.load_year(y)
        hs_all = C.half_spread(b, prev)
        want = [t for t in (tickers or tuple(b.etf)) if t in b.etf]
        for t in want:
            h = b.etf[t]
            c = np.asarray(b.close[:, :, h], dtype=np.float64)
            vw = np.asarray(b.vwap[:, :, h], dtype=np.float64)
            df = pl.DataFrame({
                "ticker": t, "security_id": b.ids[h], "session": b.dates, "early": b.early,
                **{f"c{k.replace(':', '')}": c[:, i] for k, i in ks.items()},
                "v1530": vw[:, ks["15:30"] + 1], "v0935": vw[:, 1],
                "hs_bar": np.asarray(hs_all[:, 12, h], dtype=np.float64),
            })  # fmt: skip
            rows.append(df)
        prev = b
    df = pl.concat(rows)
    tr = (
        T.scan(years).filter(pl.col("session_date").is_between(date(years[0], 1, 1), LAST))
        .select("security_id", pl.col("session_date").alias("session"),
                pl.col("open_auction_price").alias("oa"),
                pl.coalesce("close_auction_price", "last_regular").alias("ca"))
        .collect()
    )  # fmt: skip
    df = df.join(tr, on=["security_id", "session"], how="left")
    dv = _clean_daily(list(df["ticker"].unique()), date(years[0], 1, 1)).select(
        pl.col("date").alias("session"), "security_id", pl.col("dividend").fill_null(0.0)
        .alias("div"))  # fmt: skip
    df = df.join(dv, on=["security_id", "session"], how="left").with_columns(
        pl.col("div").fill_null(0.0)
    )
    fixed = pl.col("ticker").replace_strict(C.Q_ETF_FIXED, default=None, return_dtype=pl.Float64)
    df = df.sort("ticker", "session").with_columns(
        pl.coalesce(fixed, pl.col("hs_bar"), pl.lit(0.5e-4)).alias("hs"),
        pl.col("ca").shift(1).over("ticker").alias("prev_ca"),
        pl.col("oa").shift(-1).over("ticker").alias("oa_next"),
        pl.col("ca").shift(-1).over("ticker").alias("ca_next"),
        pl.col("div").shift(-1).over("ticker").alias("div_next"),
        pl.col("v0935").shift(-1).over("ticker").alias("v0935_next"),
    )
    return df


def etf_trades(days: pl.DataFrame, side: pl.Expr, leg: str, cm: C.CostModel = QUOTE,
               hedge: str | None = None) -> pl.DataFrame:  # fmt: skip
    """Trade log of ETF trades on ``days`` (rows with nonzero ``side``). ``leg``:
    ``"1530_close"`` (15:30-15:35 VWAP -> closing auction; entry half-spread ``hs`` + fee, exit
    ``auction_bps``), ``"close_open"`` (closing auction -> next opening auction, with the next
    session's dividend; two auction sides), ``"close_v0935"`` (closing auction -> next
    09:35-09:40 VWAP; auction side + half-spread + fee), ``"1555_close"`` (15:55 last price ->
    close, as a check). ``hedge``: a ticker whose same-leg return is subtracted (its cost
    charged in full; ``days`` must hold that ticker's rows)."""
    if leg not in ("1530_close", "1555_close", "close_open", "close_v0935"):
        raise ValueError(f"unknown leg {leg!r}")
    d = days.with_columns(side.alias("side")).filter(pl.col("side") != 0)
    r = {
        "1530_close": lambda x: x["ca"] / x["v1530"] - 1,
        "1555_close": lambda x: x["ca"] / x["c1555"] - 1,
        "close_open": lambda x: (x["oa_next"] + x["div_next"]) / x["ca"] - 1,
        "close_v0935": lambda x: (x["v0935_next"] + x["div_next"]) / x["ca"] - 1,
    }[leg](d)
    fee = cm.fee_bps / 1e4
    au = cm.auction_bps / 1e4
    if leg in ("1530_close", "1555_close"):
        cost = d["hs"] + fee + au
    elif leg == "close_open":
        cost = pl.Series([2 * au] * d.height)
    else:
        cost = au + d["hs"] + fee
    out = d.select("session", "ticker", "side").with_columns(
        pl.Series("ret", r), pl.Series("cost", cost).cast(pl.Float64)
    )
    if hedge:
        hd = days.filter(pl.col("ticker") == hedge)
        hd = hd.with_columns(pl.lit(1).alias("side"))
        hr = etf_trades(hd, pl.lit(1), leg, cm).select(
            "session", pl.col("ret").alias("hedge_ret"), pl.col("cost").alias("cost_hedge")
        )
        out = out.join(hr, on="session", how="left")
    else:
        out = out.with_columns(pl.lit(0.0).alias("hedge_ret"), pl.lit(0.0).alias("cost_hedge"))
    return (
        out.with_columns(
            (pl.col("side") * (pl.col("ret") - pl.col("hedge_ret"))).alias("gross"),
            (pl.col("cost") + pl.col("cost_hedge")).alias("cost"),
            pl.lit(False).alias("capped"),
        )
        .with_columns((pl.col("gross") - pl.col("cost")).alias("net"))
        .filter(pl.col("gross").is_finite())
    )


# --------------------------------------------------------------------------- M11 vol control


def ewma_vol(r: np.ndarray, lam: float, warm: int = 20) -> np.ndarray:
    """Annualised EWMA volatility through each row (inclusive): sqrt(252 * v_t),
    v_t = lam v_{t-1} + (1 - lam) r_t^2, started at the mean square of the first ``warm``
    returns (NaN before that)."""
    r = np.nan_to_num(np.asarray(r, dtype=np.float64))
    out = np.full(r.size, np.nan)
    if r.size < warm:
        return out
    v = float(np.mean(r[:warm] ** 2))
    for t in range(warm, r.size):
        v = lam * v + (1 - lam) * r[t] ** 2
        out[t] = v
    return np.sqrt(252 * out)


def vol_control_exposure(r: np.ndarray, lag: int = 2, target: float = 0.10,
                         lams: tuple[float, ...] = (0.94,), max_lev: float = 1.5) -> np.ndarray:  # fmt: skip
    """Equity exposure a daily risk-control index holds after the close of each session: the
    target volatility over the realised volatility (the largest of the EWMA vols with decay
    ``lams``) measured through session t - ``lag``, capped at ``max_lev``. Row t uses returns
    through t - lag only (the index methods lag the volatility one or two sessions; which one
    each index uses is not verified here)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        s = np.nanmax(np.vstack([ewma_vol(r, lam) for lam in lams]), axis=0)
    e = np.minimum(target / s, max_lev)
    out = np.full(r.size, np.nan)
    out[lag:] = e[:-lag] if lag else e
    return out


# --------------------------------------------------------------------------- M10 leveraged ETFs

#: underlying ETF -> {leveraged ETF ticker: leverage} (US-listed 2x/3x and inverse funds on the
#: same or a near index; SOXL/SOXS and USD/SSG track semiconductor indexes close to SMH's)
LEVERAGED = {
    "IWM": {"TNA": 3, "TZA": -3, "UWM": 2, "TWM": -2, "URTY": 3, "SRTY": -3, "RWM": -1},
    "QQQ": {"TQQQ": 3, "SQQQ": -3, "QLD": 2, "QID": -2, "PSQ": -1},
    "SPY": {"SPXL": 3, "SPXS": -3, "UPRO": 3, "SPXU": -3, "SSO": 2, "SDS": -2, "SH": -1},
    "XLF": {"FAS": 3, "FAZ": -3, "UYG": 2, "SKF": -2},
    "XLE": {"ERX": 3, "ERY": -3, "DIG": 2, "DUG": -2},
    "GDX": {"NUGT": 3, "DUST": -3},
    "XBI": {"LABU": 3, "LABD": -3},
    "SMH": {"SOXL": 3, "SOXS": -3, "USD": 2, "SSG": -2},
    "XOP": {"GUSH": 3, "DRIP": -3},
    "KRE": {"DPST": 3},
    "XLK": {"TECL": 3, "TECS": -3, "ROM": 2, "REW": -2},
}  # fmt: skip


def gearing(sessions: pl.Series, window: int = 21) -> pl.DataFrame:
    """(session, ticker, gearing): for each underlying in ``LEVERAGED``, the sum over its
    leveraged funds of |L (L - 1)| x the fund's mean dollar volume over the previous ``window``
    sessions, over the underlying's (both through d-1). Dollar volume stands in for assets,
    which we do not have."""
    lev = [(u, t, L) for u, m in LEVERAGED.items() for t, L in m.items()]
    tick = sorted({t for _, t, _ in lev} | set(LEVERAGED))
    first = sessions.min() - timedelta(days=60)
    df = _clean_daily(tick, first).select("date", "ticker", "dollar_volume")
    df = df.sort("ticker", "date").with_columns(
        pl.col("dollar_volume").shift(1).rolling_mean(window, min_samples=window // 2)
        .over("ticker").alias("dv"))  # fmt: skip
    m = pl.DataFrame({"u": [u for u, _, _ in lev], "ticker": [t for _, t, _ in lev],
                      "w": [abs(L * (L - 1)) for _, _, L in lev]})  # fmt: skip
    g = (
        df.join(m, on="ticker").group_by("date", "u")
        .agg((pl.col("w") * pl.col("dv").fill_null(0.0)).sum().alias("lev_dv"))
    )  # fmt: skip
    base = df.filter(pl.col("ticker").is_in(list(LEVERAGED))).select(
        "date", pl.col("ticker").alias("u"), pl.col("dv").alias("u_dv")
    )
    return (
        g.join(base, on=["date", "u"]).with_columns(
            (pl.col("lev_dv") / pl.col("u_dv")).alias("gearing"))
        .select(pl.col("date").alias("session"), pl.col("u").alias("ticker"), "gearing")
    )  # fmt: skip


# --------------------------------------------------------------------------- M13 dividends

DIVIDENDS = config.RAW_DIR / "dividends.parquet"


def dividend_events(v: A.View, window: str = "is") -> pl.DataFrame:
    """Cash dividends of the dataset's securities going ex from Jan 1 of the year before the
    window starts to the window's end (the clean bars' ``dividend``, matched to Massive's dividend records on the ticker of the ex-date for the
    pay and declaration dates): rows ``r_ex``, ``r_pay`` (first session on or after the pay
    date), ``r_known`` (declaration date, else the ex-date: the session from which the pay date
    may be used), ``amount`` and ``col``. Special dividends are kept, flagged."""
    from veyra.clean import prices

    ids = list(v.ad.ids)
    pos = {s: i for i, s in enumerate(ids)}
    w0, last = ph.window(window)
    first = date(w0.year - 1, 1, 1)  # in-sample: 2011-01-01
    cb = (
        prices.scan_research().filter(pl.col("date").is_between(first, last), pl.col("dividend") > 0,
                             pl.col("security_id").is_in(ids))
        .select("date", "security_id", "ticker", "dividend").collect()
    )  # fmt: skip
    raw = pl.read_parquet(
        DIVIDENDS,
        columns=["ticker", "ex_dividend_date", "pay_date", "declaration_date", "distribution_type"],
    )
    raw = raw.with_columns([pl.col(c).str.to_date(strict=False) for c in
                            ("ex_dividend_date", "pay_date", "declaration_date")])  # fmt: skip
    raw = raw.filter(pl.col("ex_dividend_date") <= last)  # ex-dates after the window unread
    raw = raw.unique(["ticker", "ex_dividend_date"], keep="first")
    e = cb.join(raw.rename({"ex_dividend_date": "date"}), on=["ticker", "date"], how="inner")
    e = e.filter(pl.col("pay_date").is_not_null() & (pl.col("pay_date") > pl.col("date")))
    pay = e["pay_date"].to_numpy().astype("datetime64[D]")
    r_pay = np.searchsorted(v.dates, pay)  # first session on or after the pay date
    known = e.select(pl.coalesce("declaration_date", "date")).to_series()
    r_known = np.searchsorted(v.dates, known.to_numpy().astype("datetime64[D]"))
    return e.with_columns(
        pl.Series("r_ex", rows_of(v.dates, e["date"].to_numpy())),
        pl.Series("r_pay", np.where(r_pay < len(v.dates), r_pay, -1)),
        pl.Series("r_known", r_known),
        pl.col("security_id").replace_strict(pos, return_dtype=pl.Int64).alias("col"),
        (pl.col("distribution_type") == "special").alias("special"),
        pl.col("dividend").alias("amount"),
    ).filter((pl.col("r_ex") >= 0) & (pl.col("r_pay") >= 0))


def retail_share(v: A.View, window: str = "is") -> np.ndarray:
    """(T, N) BJZZ retail share of volume per session (``trades``; known the next session),
    from the dataset's first year to the window's last."""
    from veyra.intraday import trades as T

    pos = {s: i for i, s in enumerate(v.ad.ids)}
    y0 = int(str(v.dates[0])[:4])  # the dataset's first year
    years = list(range(y0, ph.window(window)[1].year + 1))
    tr = (
        T.scan(years).filter(pl.col("security_id").is_in(list(pos)))
        .select("security_id", "session_date", "retail_volume_share").collect()
    )  # fmt: skip
    r = rows_of(v.dates, tr["session_date"].to_numpy())
    c = np.array([pos[s] for s in tr["security_id"].to_list()])
    out = np.full((len(v.dates), len(pos)), np.nan)
    ok = r >= 0
    out[r[ok], c[ok]] = tr["retail_volume_share"].to_numpy()[ok]
    return out


# --------------------------------------------------------------------------- M15 quarter end


def holdings_known(asof: date) -> pl.DataFrame:
    """(filer_cik, security_id, value) of each 13F filer's latest report public on ``asof``
    (``known <= asof``): the XML-era data sets (report periods from 2013-06-30) through
    ``holdings13f.holdings_asof``; before that the text-era filings (latest period per filer,
    leaving out ``partial`` / ``excess`` parses). Option and ``suspect`` rows are dropped."""
    from veyra.sec import holdings13f as H
    from veyra.sec import holdings13f_text as HT

    keep = ["filer_cik", "security_id", "value"]
    h = H.holdings_asof(asof)
    if h.height == 0 or h["period"].max() < date(2013, 6, 30) or asof < date(2013, 9, 1):
        f = pl.read_parquet(
            HT.FILINGS_PATH,
            columns=["accession", "filer_cik", "period", "known", "form", "parse_quality"],
        )
        f = f.filter((pl.col("known") <= asof) & pl.col("form").str.starts_with("13F-HR")
                     & ~pl.col("parse_quality").is_in(["partial", "excess"]))  # fmt: skip
        last = f.group_by("filer_cik").agg(pl.col("period").max())
        acc = f.join(last, on=["filer_cik", "period"]).select("accession")
        h = pl.scan_parquet(HT.HOLDINGS_PATH).join(acc.lazy(), on="accession", how="semi").collect()
    h = h.filter(pl.col("put_call").is_null() & ~pl.col("suspect").fill_null(False)
                 & pl.col("security_id").is_not_null())  # fmt: skip
    return h.group_by("filer_cik", "security_id").agg(pl.col("value").sum()).select(keep)


def top_holder_exposure(h: pl.DataFrame, k: int = 5, max_positions: int | None = None
                        ) -> pl.DataFrame:  # fmt: skip
    """(security_id, top_value, n_top): the dollar value held by filers for which the security
    is one of their ``k`` largest positions (optionally only filers with at most
    ``max_positions`` positions)."""
    h = h.with_columns(pl.len().over("filer_cik").alias("npos"),
                       pl.col("value").rank("ordinal", descending=True).over("filer_cik")
                       .alias("rk"))  # fmt: skip
    if max_positions:
        h = h.filter(pl.col("npos") <= max_positions)
    return (
        h.filter(pl.col("rk") <= k).group_by("security_id")
        .agg(pl.col("value").sum().alias("top_value"), pl.len().alias("n_top"))
    )  # fmt: skip


# --------------------------------------------------------------------------- M21 expiry pin


def pin_signal(days: set[date], at: str = "14:00", grid: float = 5.0, lo: float = 0.0015,
               hi: float = 0.0075, min_price: float = 10.0):  # fmt: skip
    """``events.run`` signal: on ``days``, at the end of the bucket ending ``at``, members whose
    last price is between ``lo`` and ``hi`` (relative) from the nearest multiple of ``grid``
    dollars trade toward it (+1 below the strike, -1 above). Uses prices to ``at`` only."""
    k = B.bucket_of(at)

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        out = np.zeros((b.D, B.NB, b.N), np.int8)
        rows = np.flatnonzero(np.isin(b.dates.astype(object), list(days)) & ~b.early)
        if not rows.size:
            return out
        px = np.asarray(b.close[rows, k, :], dtype=np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            strike = np.round(px / grid) * grid
            dist = strike / px - 1
        ok = np.isfinite(dist) & (np.abs(dist) >= lo) & (np.abs(dist) <= hi) & (px >= min_price)
        ok &= (b.col >= 0)[None, :]
        out[rows, k, :] = np.where(ok, np.sign(dist), 0).astype(np.int8)
        return out

    return fn


# --------------------------------------------------------------------------- M8 SPLV / SPHB


def sp500_members(dates: np.ndarray, ids: list[str], mcap: np.ndarray,
                  size: int = 500) -> np.ndarray:  # fmt: skip
    """(T, N) approximate S&P 500 membership of ``ids`` on ``dates``. The changes table
    (``events_sp500``, mapped from 2005) gives a security's status after its first event (in
    after an add, out after a delete) and before it (in if its first event is a delete). Names
    with no event at all (long-standing members never removed) are filled in by company market
    cap ``mcap`` (T, N; NaN for foreign filers, which also keeps most non-US companies out) up
    to ``size`` names in all. Membership itself is public at each date; only our
    reconstruction uses the later table."""
    e = pl.read_parquet(SP500).filter(pl.col("security_id").is_not_null()).sort("effective")
    pos = {s: i for i, s in enumerate(ids)}
    T, N = len(dates), len(ids)
    status = np.full((T, N), -1, np.int8)  # -1 unknown (no event yet), 0 out, 1 in
    first = {}
    for r in e.iter_rows(named=True):
        j = pos.get(r["security_id"])
        if j is None:
            continue
        k = np.searchsorted(dates, np.datetime64(r["effective"], "D"))
        status[k:, j] = 1 if r["action"] == "add" else 0
        first.setdefault(j, (k, r["action"]))
    for j, (k, act) in first.items():
        status[:k, j] = 0 if act == "add" else 1
    mem = status == 1
    noev = np.array([j not in first for j in range(N)])
    for t in range(T):
        need = size - int(mem[t].sum())
        cand = np.where(noev & np.isfinite(mcap[t]), mcap[t], -np.inf)
        if need > 0:
            top = np.argsort(-cand)[:need]
            top = top[np.isfinite(cand[top])]
            mem[t, top] = True
    return mem


def low_vol_targets(dates: np.ndarray, ret: np.ndarray, mem: np.ndarray, ref_rows: np.ndarray,
                    kind: str = "lowvol", n: int = 100, window: int = 252,
                    mkt: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """(len(ref_rows), N) index weights chosen at each reference row from data through it:
    ``lowvol``: the ``n`` members with the lowest standard deviation of daily returns over
    ``window`` sessions, weighted by inverse volatility (S&P 500 Low Volatility, SPLV);
    ``highbeta``: the ``n`` highest betas on ``mkt``, weighted by beta (S&P 500 High Beta,
    SPHB). Names need 90% of the window."""
    out = np.zeros((len(ref_rows), ret.shape[1]))
    for i, r in enumerate(ref_rows):
        x = ret[r - window + 1 : r + 1]
        ok = mem[r] & (np.isfinite(x).sum(0) >= 0.9 * window)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            if kind == "lowvol":
                s = np.nanstd(x, axis=0, ddof=1)
                s = np.where(ok & (s > 0), s, np.inf)
                pick = np.argsort(s)[:n]
                w = 1 / s[pick]
            else:
                m = mkt[r - window + 1 : r + 1][:, None]
                mm = np.where(np.isfinite(x), m, np.nan)
                cov = np.nanmean(x * mm, 0) - np.nanmean(x, 0) * np.nanmean(mm, 0)
                b = cov / np.nanvar(mm, 0)
                b = np.where(ok & np.isfinite(b), b, -np.inf)
                pick = np.argsort(-b)[:n]
                w = b[pick]
        out[i, pick] = w / w.sum()
    return out


def index_returns(ret: np.ndarray, eff_rows: np.ndarray, weights: np.ndarray) -> np.ndarray:
    """(T,) daily return of a portfolio set to ``weights[i]`` at the close of ``eff_rows[i]``
    and left to drift until the next rebalance (NaN before the first)."""
    T = ret.shape[0]
    out = np.full(T, np.nan)
    r = np.nan_to_num(ret)
    for i, e0 in enumerate(eff_rows):
        e1 = eff_rows[i + 1] if i + 1 < len(eff_rows) else T - 1
        w = weights[i].copy()
        for t in range(e0 + 1, e1 + 1):
            g = w * (1 + r[t])
            out[t] = g.sum() / w.sum() - 1
            w = g
    return out


# --------------------------------------------------------------------------- M9 Russell proxy


def russell_migrations(v: A.View, mcap: np.ndarray, brk: int = 900, band: tuple[int, int] = (
        750, 1080)) -> pl.DataFrame:  # fmt: skip
    """Predicted Russell 1000 / 2000 migrations at each June reconstitution: company market
    cap rank on the rank day among the dataset's securities (every security that was a
    universe member from 2011 on, member or not on that day; no REITs, so the 1000th US
    company sits near our rank ``brk``) on the rank day; a name stays in its index inside ``band`` and
    moves when it crosses it (the 2007+ banding, approximated in ranks). ``flow`` is the net
    index-fund demand: +1 for a move down to the Russell 2000 (index funds weight it far more
    there), -1 for a move up. Rank day and effective date from ``events_russell``; membership
    starts from the plain cut at the first rank day."""
    rc = pl.read_parquet(RUSSELL).filter(pl.col("effective").is_between(date(2010, 1, 1), LAST))
    # one line per company: members' secondary share classes are left out (non-members have no
    # primary flag; multi-class non-members are rare)
    second = v.member & ~(np.asarray(v.ad.primary) > 0)
    out, prev = [], None
    for r in rc.iter_rows(named=True):
        rd = int(np.searchsorted(v.dates, np.datetime64(r["rank_day"], "D"), side="right")) - 1
        ed = rows_of(v.dates, [r["effective"]])[0]
        m = np.where(
            ~second[rd] & np.isfinite(mcap[rd]) & np.isfinite(v.close[rd]), mcap[rd], np.nan
        )
        order = np.argsort(-np.nan_to_num(m, nan=-np.inf))
        rank = np.full(m.size, np.inf)
        k = int(np.isfinite(m).sum())
        rank[order[:k]] = np.arange(1, k + 1)
        if prev is None:
            cur = rank <= brk
        else:
            cur = np.where(prev, rank <= band[1], rank <= band[0])
            down = prev & ~cur & np.isfinite(rank)
            up = ~prev & cur & np.isfinite(rank)
            for j in np.flatnonzero(down | up):
                out.append((r["recon"], rd, ed, int(j), 1 if down[j] else -1, float(rank[j])))
        prev = cur
    return pl.DataFrame(out, schema=["recon", "r_rank", "r_eff", "col", "flow", "rank"],
                        orient="row")  # fmt: skip


# --------------------------------------------------------------------------- M13 candidate


def pit_top(dec: np.ndarray, x: np.ndarray, q: float = 0.8, window: int = 252,
            min_n: int = 200) -> np.ndarray:  # fmt: skip
    """True where ``x`` is at or above the ``q`` quantile of the values of events decided in
    the previous ``window`` sessions (strictly earlier decision rows ``dec``; at least
    ``min_n`` of them, else False)."""
    dec = np.asarray(dec)
    x = np.asarray(x, dtype=np.float64)
    order = np.argsort(dec, kind="stable")
    ds, xs = dec[order], x[order]
    out = np.zeros(x.size, bool)
    for i in range(x.size):
        lo = np.searchsorted(ds, dec[i] - window, side="left")
        hi = np.searchsorted(ds, dec[i], side="left")  # strictly earlier sessions
        past = xs[lo:hi]
        past = past[np.isfinite(past)]
        if past.size >= min_n and np.isfinite(x[i]):
            out[i] = x[i] >= np.quantile(past, q)
    return out


def paydate_events(v: A.View, q: float = 0.8, retail: bool = True,
                   window: str = "is") -> pl.DataFrame:  # fmt: skip
    """M13 leg A selection. For each regular (not special) cash dividend whose pay date is
    known by the close of the session before the pay date (``r_known <= dec``, ``dec`` = pay
    session - 1, a member then): reinvestment intensity = dividend yield (amount over the close
    before the ex-date) x market cap / 21-session ADV (both through ``dec``), times the
    21-session mean BJZZ retail share of volume through ``dec`` - 2 when ``retail`` (a
    session's share is known the next one, so ``dec`` - 1 would be allowed; one more session
    of margin). ``top``: intensity in the top 1 - ``q`` of
    the previous year's events (:func:`pit_top`)."""
    e = dividend_events(v, window)
    mcap = fund_slice(v)["mcap"]
    av = adv(v)
    rp, rx, c = e["r_pay"].to_numpy(), e["r_ex"].to_numpy(), e["col"].to_numpy()
    dec = rp - 1
    with np.errstate(invalid="ignore", divide="ignore"):
        yld = e["amount"].to_numpy() / v.close[np.maximum(rx - 1, 0), c]
        inten = yld * mcap[dec, c] / av[dec, c]
        if retail:
            rs = A._lag(A.ts_mean(retail_share(v, window), 21, 10), 1)  # row d: through d - 1
            inten = inten * rs[np.maximum(dec - 1, 0), c]  # mean through dec - 2
    e = e.with_columns(pl.Series("dec", dec), pl.Series("yld", yld), pl.Series("inten", inten),
                       pl.Series("known_ok", e["r_known"].to_numpy() <= dec),
                       pl.Series("mem", v.member[dec, c]))  # fmt: skip
    e = e.filter(pl.col("known_ok") & pl.col("mem") & ~pl.col("special")
                 & pl.col("inten").is_finite() & (pl.col("dec") >= 0))  # fmt: skip
    return e.with_columns(pl.Series("top", pit_top(e["dec"].to_numpy(), e["inten"].to_numpy(), q)))
