"""Pseudo-holdout ports of the auction finalists (group A of ``reports/intraday/ph_plan.md``).

One function per book, each with one ``window`` argument: ``"is"`` (default) reproduces the
in-sample 2012-2019 number of ``reports/intraday/finalists.md`` from the in-sample auction
dataset; ``"ph"`` (needs ``allow_ph=True``) runs the frozen definition on 2020-01-02 ..
2021-12-31 from the PH auction dataset (``_auction_data.build_ph``: sessions 2018-2021, so
every trailing window - 252-session overnight means, 63-session scales, the 252-session event
pool of A1, the 60-session LOO scale - is filled from data before each date, as in-sample).
Every threshold, quantile level, weight and cost model is a code constant frozen in-sample;
nothing is estimated on 2020-21.

- **A3** (:func:`a3`): auction composite B (1% tails, both legs, the MOC decision before the
  cut-off) and tug of war A (``auction.run_candidate``; ``bundle_auction/baseline.py``).
- **A1** (:func:`a1`): dividend pay date, long MOC the session before the pay date -> pay-date
  MOO, top quintile of retail-weighted reinvestment intensity against the previous 252
  sessions' events (``r2_flows.paydate_events``; ``r2_flows/m13.py`` M13A_retail_q5).
- **A2** (:func:`a2`): S&P 500 deletions, sell the 15:30-15:35 VWAP -> MOC on the trade day
  (``r2_flows/m9a.py``: the add + continuing-delete base book, deletions kept).
- **A4** (:func:`a4`): LOO ladder k = 2, opening print -> 10:00-10:05 VWAP
  (``r2_auction_orders/s_m2.py``); the PH minute reductions come from
  ``r2_auction_orders.build_ph``.
- **N7 + N8** (:func:`n7_n8`): earnings gap |z| > 4 MOO -> MOC (``earnings_gap_z4``) and the
  same restricted to bmo/amc path events with at least 30 pre-open trades (08:55-09:25;
  ``r2_earnings`` ``c_tape30``, post hoc in-sample). The PH path table is built from
  ``news.earnings_releases`` for 2019-12-01 .. 2021-12-31 and the 2019-2021 extended-hours
  minute bars, under the PH root.
"""

from __future__ import annotations

import logging
import subprocess
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ph
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import auction as A

log = logging.getLogger(__name__)

# --------------------------------------------------------------------------- frozen definitions

A3_FROZEN = {
    "composite_1pct": "on leg: 1% tails of the mean pct rank of [t_on 252 (lag 1) +, mom 231 "
                      "lag 22 +, rofi_1530 d-1 +, bvc l15 at the MOC decision -, l15 return / "
                      "sig_cc -] (min 3 parts); id leg: 1% tails of -[t_on, dev_last, ivol] (min 2)",
    "tug_of_war_1pct": "1% tails of the 252-session mean overnight auction return: buy top "
                       "overnight, sell top intraday (and the reverse)",
    "q": 0.01, "min_names": 50, "cut": "safe (15:40 for NYSE listings before 2019-04-01)",
    "sig_cc": "63-session std through d-1", "auction_bps": 1.0, "hedge": "SPY, same auctions",
}  # fmt: skip
A1_FROZEN = {
    "q": 0.8, "pit_window": 252, "pit_min_n": 200, "retail": True,
    "intensity": "yield (amount / close before ex) x mcap / 21-session ADV (through dec) x "
                 "21-session mean BJZZ retail share through dec-2",
    "entry": "MOC of the session before the pay date", "exit": "pay-date MOO",
    "known": "declaration date (else ex-date) <= decision session", "special_dividends": "out",
    "max_abs": 0.25, "auction_bps": 1.0, "hedge": "SPY, same auctions",
}  # fmt: skip
A2_FROZEN = {
    "events": "events_sp500.parquet, pit (known <= trade day), deletions that continue (a close "
              "5 sessions after the trade day)",
    "entry": "15:30-15:35 VWAP (bucket 71)", "exit": "MOC", "side": -1,
    "base_book": "adds + continuing deletes (as in-sample; the hedge cost recomputed for the "
                 "deletions)",
    "cost": "quote spread model, close_exit auto", "hedge": "SPY",
}  # fmt: skip
A4_FROZEN = {
    "k": 2.0, "p0": "09:20-09:26 pre-market VWAP, >= 500 shares", "scale": "1.4826 MAD of "
    "log(open print / P0) over d-60..d-1 (>= 20 obs)", "decision": "09:27",
    "excluded": "non-members, listings other than NYSE/Nasdaq, earnings since the previous close, "
                "Benzinga article prev close-20m .. 09:25",
    "fill": "print at least one tick through the limit", "exit": "10:00-10:05 VWAP (bucket 6)",
    "cost": "1 bp auction + quote-calibrated half-spread (b5 hs1) + impact + fee",
    "hedge": "SPY from its opening print to its 10:00-10:05 VWAP",
}  # fmt: skip
N78_FROZEN = {
    "z": 4.0, "gap": "pre-market gap at 09:25 (prev close -> last pre-market trade, per-day "
    "median demeaned) / 63-session std of the overnight auction return",
    "earnings": "release known_best = d, not inside d's session", "leg": "MOO d -> MOC d",
    "N8_min_trades": 30, "N8_window": "08:55-09:25 of d (minute bars starting in it)",
    "N8_events": "bmo/amc releases of the ix_news earnings table (path events)",
    "MIN_TRADES": 3, "auction_bps": 1.0, "hedge": "SPY, same auctions",
}  # fmt: skip


# --------------------------------------------------------------------------- helpers


def stats(res: E.Result) -> dict:
    s = res.summary
    return {"n": s["n_trades"], "per_day": s["trades_per_day"], "gross_bps": s["gross_bps"],
            "t": s["t_gross"], "cost_bps": s["cost_bps"], "net_bps": s["net_bps"],
            "hit": s["hit_rate"], "sharpe_gross": s["sharpe_gross"],
            "sharpe_net": s["sharpe_net"], "capped": s["capped_share"]}  # fmt: skip


def year_stats(res: E.Result) -> dict[int, dict]:
    """Per calendar year of the trade's session: trades, gross / net bp per trade and the t of
    gross (per-session mean gross over the sessions with trades, as ``events.summarise``)."""
    t = res.trades
    out: dict[int, dict] = {}
    if t.is_empty():
        return out
    t = t.with_columns(pl.col("session").dt.year().alias("_y"))
    for (y,), g in t.group_by(["_y"], maintain_order=True):
        gm = g.group_by("session").agg(pl.col("gross").mean())["gross"].to_numpy()
        tt = float(gm.mean() / (gm.std(ddof=1) / np.sqrt(gm.size))) if gm.size > 2 else np.nan
        out[int(y)] = {"n": g.height, "gross_bps": float(g["gross"].mean() * 1e4),
                       "net_bps": float(g["net"].mean() * 1e4), "t": tt}  # fmt: skip
    return dict(sorted(out.items()))


def save_code_diff(book: str) -> str:
    """Write ``git diff HEAD -- src`` plus every untracked file under ``src`` to
    ``reports/pseudo_holdout/code/<book>.diff``; returns ``ph.commit()``."""

    def git(*a: str) -> str:
        return subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8",
                              errors="replace", cwd=config.PROJECT_ROOT).stdout  # fmt: skip

    parts = [git("diff", "HEAD", "--", "src")]
    for f in git("ls-files", "--others", "--exclude-standard", "--", "src").splitlines():
        p = config.PROJECT_ROOT / f
        if p.is_file():
            parts.append(f"\n=== untracked: {f}\n{p.read_text(encoding='utf-8', errors='replace')}")
    out = ph.reports_dir() / "code" / f"{book}.diff"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"# code of the PH run '{book}', commit {ph.commit()}\n" + "".join(parts),
                   encoding="utf-8")  # fmt: skip
    return ph.commit()


def view(window: str = "is", allow_ph: bool = False) -> A.View:
    """The auction view of the window (the PH one maps the PH dataset)."""
    return A.View(window=window, allow_ph=allow_ph)


def _check(v: A.View, window: str, allow_ph: bool) -> None:
    ph.require(window, allow_ph)
    if v.window != window:
        raise ValueError(f"a {v.window!r} view for a {window!r} run")


def _clip(res: E.Result, window: str) -> E.Result:
    """Every trade session inside the window (a guard; the evaluators already cut)."""
    a0, a1 = ph.window(window)
    if res.trades.height:
        s = res.trades["session"]
        ph.guard(s, res.name)
        if s.min() < a0 or s.max() > a1:
            raise ValueError(f"{res.name}: trades outside the {window!r} window")
    return res


# --------------------------------------------------------------------------- A3


def a3(window: str = "is", allow_ph: bool = False, v: A.View | None = None,
       log: bool = False) -> dict[str, E.Result]:  # fmt: skip
    """A3 auction composite B (``composite_1pct``, headline) and tug of war A
    (``tug_of_war_1pct``), both legs combined."""
    v = v or view(window, allow_ph)
    _check(v, window, allow_ph)
    w = {"window": window, "allow_ph": allow_ph, "log": log}
    return {k: _clip(A.run_candidate(v, k, **w), window)
            for k in ("composite_1pct", "tug_of_war_1pct")}  # fmt: skip


# --------------------------------------------------------------------------- N7 + N8


def n8_path_table(v: A.View, window: str = "is", build: bool = False) -> pl.DataFrame:
    """The earnings path table of the window: in-sample the cached
    ``r2_earnings/path_table.parquet`` (as the in-sample driver read it); PH: built from
    ``news.earnings_releases(2019-12-01, 2021-12-31)`` and the extended-hours bars into
    ``ph/r2_earnings/paths.parquet`` (``build`` or when missing), then ``path_table`` on the
    PH view (no open-book join: ``in_book`` is unused by N8)."""
    from veyra.research.intraday.alphas import news as NW
    from veyra.research.intraday.alphas import r2_earnings as RE

    if window == "is":
        return pl.read_parquet(RE.ROOT / "path_table.parquet")
    if window != "ph" or v.window != "ph":
        raise ValueError(f"window {window!r} with a {v.window!r} view")
    root = ph.cache_root(RE.ROOT, "ph")
    fp = root / "paths.parquet"
    if build or not fp.exists():
        earn = NW.earnings_releases(date(2019, 12, 1), ph.PH_END)
        earn = earn.filter(pl.col("session") < ph.HARD_STOP)
        RE.build_paths(ph.years("ph"), root, earn=earn)
    paths = RE.load_paths(root)
    ph.guard(paths["session"], "PH paths")
    book = pl.DataFrame(schema={"session": pl.Date, "security_id": pl.String,
                                "book_side": pl.Int8, "book_leg": pl.String})  # fmt: skip
    return RE.path_table(v, paths, book=book)


def n7_n8(window: str = "is", allow_ph: bool = False, v: A.View | None = None,
          log: bool = False, build: bool = False) -> dict[str, E.Result]:  # fmt: skip
    """N7 (``earnings_gap_z4``) and N8 (N7 on path events with >= 30 pre-open trades)."""
    from veyra.research.intraday.alphas import r2_earnings as RE

    v = v or view(window, allow_ph)
    _check(v, window, allow_ph)
    n7 = A.run_candidate(v, "earnings_gap_z4", log=log, window=window, allow_ph=allow_ph)
    t = n8_path_table(v, window, build)
    df, prm = RE.earnings_sets(t)["c_tape30"]
    n8 = RE.evaluate_set(v, df, "c_tape30", "N8 earnings gap, active pre-open tape", prm,
                         RE.CM1, log=log, window=window, allow_ph=allow_ph)  # fmt: skip
    return {"N7 earnings_gap_z4": _clip(n7, window), "N8 c_tape30": _clip(n8, window)}


# --------------------------------------------------------------------------- A1


def a1(window: str = "is", allow_ph: bool = False, v: A.View | None = None,
       log: bool = False) -> dict[str, E.Result]:  # fmt: skip
    """A1: ``M13A_retail_q5_moc_moo_payday``."""
    from veyra.research.intraday.alphas import r2_flows as R

    v = v or view(window, allow_ph)
    _check(v, window, allow_ph)
    s = R.paydate_events(v, A1_FROZEN["q"], A1_FROZEN["retail"], window=window).filter("top")
    tl = A.hold_log(v, s["dec"].to_numpy(), s["r_pay"].to_numpy(), s["col"].to_numpy(),
                    np.ones(s.height), "close", "open", window=window,
                    allow_ph=allow_ph)  # fmt: skip
    name = "M13A_retail_q5_moc_moo_payday"
    params = {"leg": "A", "score": "retail_q5"}
    res = R.summarise(name, tl, R.window_sessions(v.dates, window), "M13", params, log=False)
    if log:
        E.log_run(res, R.FAMILY, "M13", params, window=window)
    return {name: _clip(res, window)}


# --------------------------------------------------------------------------- A2


def a2(window: str = "is", allow_ph: bool = False, v: A.View | None = None,
       log: bool = False) -> dict[str, E.Result]:  # fmt: skip
    """A2: ``M9a_delete_1530_moc`` (the deletions of the M9a base book)."""
    from veyra.research.intraday.alphas import r2_flows as R

    v = v or view(window, allow_ph)
    _check(v, window, allow_ph)
    y = ph.years(window)
    e = R.sp500_events(v, window).filter(
        pl.col("pit") & pl.col("trade_day").dt.year().is_between(min(y), max(y))
    )
    e = e.filter((pl.col("action") == "add") | pl.col("continues"))
    tbl = e.select(pl.col("trade_day").alias("session"), "security_id",
                   pl.col("flow").alias("side"), "action")  # fmt: skip
    base = R.run_bucket(tbl, 71, "M9a base 15:30->MOC with flow", window=window,
                        allow_ph=allow_ph)  # fmt: skip
    k = tbl.filter(pl.col("action") == "delete")
    params = {"leg": "a", "action": "delete", "entry": "15:30-15:35 vwap", "exit": "MOC",
              "cost": "quote"}  # fmt: skip
    res = R.subset_result(base, k, "M9a_delete_1530_moc", "M9", params, log=log, window=window)
    return {"M9a_delete_1530_moc": _clip(res, window)}


# --------------------------------------------------------------------------- A4


def a4(window: str = "is", allow_ph: bool = False, ctx=None, log: bool = False
       ) -> dict[str, E.Result]:  # fmt: skip
    """A4: the LOO ladder at k = 2 held to the 10:00-10:05 VWAP."""
    from veyra.research.intraday.alphas import r2_auction_orders as O

    ph.require(window, allow_ph)
    ctx = ctx or O.Ctx(window=window, allow_ph=allow_ph)
    if ctx.window != window:
        raise ValueError(f"a {ctx.window!r} context for a {window!r} run")
    res = O.run_loo(ctx, A4_FROZEN["k"], "vwap6", cm=C.CostModel(), log_it=log)
    return {"M2 LOO ladder k=2 exit=vwap6": _clip(res, window)}


BOOKS = {
    "A3 auction composite B": (a3, A3_FROZEN, "auction"),
    "A1 dividend pay date": (a1, A1_FROZEN, "r2_flows"),
    "A2 S&P 500 deletions into the close": (a2, A2_FROZEN, "r2_flows"),
    "A4 LOO ladder": (a4, A4_FROZEN, "r2_auction_orders"),
    "N7 + N8 earnings gap at the auctions": (n7_n8, N78_FROZEN, "auction / r2_earnings"),
}
