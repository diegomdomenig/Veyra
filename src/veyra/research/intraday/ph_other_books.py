"""Pseudo-holdout ports of the finalist books that need no auction dataset (group C).

One function per book, each with one ``window`` argument (``"is"`` default: the in-sample
2012-2019 run that produced ``reports/intraday/finalists.md``; ``"ph"``: 2020-2021, which
needs ``allow_ph=True``). The in-sample drivers they replace are archived in
``research/drivers/`` (named per book below). Every threshold is a code constant frozen
in-sample; scales, peers and profiles are trailing and point in time.

- **L1 + L2** (:func:`liq_fades`): C2' / C1', ``r2_sharpen.overextension_r2`` (Jev no-news +
  no 8-K), with liq C2 / C1 for reference (``r2_sharpen/i4_e2e.py``). The ``window`` reaches
  the news filter (``r2_sharpen._year_items``), which otherwise stops at 2019 and would turn
  C1' / C2' into plain C1 / C2.
- **A6** (:func:`spy_momentum`): SPY 15:30-15:35 VWAP -> closing auction in the direction of
  SPY's previous-close -> 15:30 move when it is at least 1% (``ix_eod/s_spy2.py``,
  ``absrod_ge1pct``; the only finalist rule; the ``.quantile()`` variants of ``s_spy.py`` are
  not run). **A7** (:func:`close_seasonality`): ``eod.close_seasonal_signal()`` (``cs_full``,
  ``ix_eod/run_final.py``; quote costs as in ``recost.py``).
- **N5** (:func:`jc_books`): J-C held to the close, all and the "confirmed" cell (``m_z > 2``)
  (``r2_sharpen/i3.py`` + ``bundle_events/moc_rerun.py``). In the PH the J-C event log is
  rebuilt under the PH root (:func:`jc_event_log`, as ``jev/sweep.py``) and SPY's close for
  ``minute_close_trades`` comes from the trade summary, not the auction dataset.
- **N6** (:func:`earnings_open`): ``news.earnings_open_book`` to the next close
  (``recost.py``), on ``ix_news`` tables built for 2020-21 under the PH root.
"""

from __future__ import annotations

import logging
from pathlib import Path

import polars as pl

from veyra.research import panel as P
from veyra.research import ph
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday import minute_events as ME

log = logging.getLogger(__name__)

# frozen in-sample constants (logged with each PH run)
LIQ = {"tot": 2.0, "min_sd_c2": 0.018, "news": "jev_wide", "no_8k": True, "exit": "close",
       "hedge": "SPY", "close_exit": "auto", "cost": "quote"}  # fmt: skip
SPY_MOVE = 0.01  # A6: |SPY previous close -> 15:30| >= 1%
CS = {"frac": 0.05, "min_cons": 0.2, "min_amu": 0.057, "need_mu5": True, "need_eod": True,
      "zmin": 0.0, "max_liq": 3, "exit": "close", "hedge": "SPY", "cost": "quote"}  # fmt: skip
JC = {"conf": 0.8, "exclude": "earnings, price_commentary, clinical, macro", "p_max": 0.5,
      "event_log": "MSpec(delay=1, width=3, hold=60)", "entry": "+1 min 3-min VWAP",
      "exit": "close (auto)", "confirmed": "m_z > 2 (30-min pre-move / trailing 60-session "
      "time-of-day RMS)", "cost": "quote"}  # fmt: skip
OPEN_BOOK = {"big": 8.0, "vol": 6.0, "small": 4.0, "dec_bucket": 1, "zg_window": 60,
             "vs_open_window": 20, "exit": "next_close", "hedge": "SPY", "cost": "quote"}  # fmt: skip


def quote() -> C.CostModel:
    return C.CostModel(spread_model="quote")


def jev_coverage(window: str) -> tuple[int, int]:
    """(units, unscored) of the Jev anon scores on the window: Benzinga article-security links
    of universe names in articles with at most two tickers, as ``jev/full.py`` scored them. An
    unscored article counts as informative in ``r2_sharpen.article_flags``, so a PH run of a
    Jev book needs 0 unscored."""
    from veyra.news import jev, jev_aliases

    a, z = ph.window(window)
    ny = pl.col("published").dt.convert_time_zone("America/New_York").dt.date()
    nt = (
        pl.scan_parquet(jev.BZ / "news_tickers.parquet")
        .filter(pl.col("security_id").is_in(list(jev_aliases.load()))
                & (pl.col("n_tickers") <= 2) & ny.is_between(a, z))
        .select("id", "security_id").unique().collect()
    )  # fmt: skip
    done = jev.cached(False).select("id", "security_id")
    miss = nt.join(done, on=["id", "security_id"], how="anti").height
    return nt.height, miss


def by_year(r: E.Result) -> dict[int, dict]:
    """Per calendar year: trades, gross / net bp per trade, day-clustered t, Sharpe."""
    out = {}
    sess = r.daily["session"].to_numpy().astype("datetime64[D]")
    yrs = sess.astype("datetime64[Y]").astype(int) + 1970
    for y in sorted(set(yrs.tolist())):
        t = r.trades.filter(pl.col("session").dt.year() == y) if r.trades.height else r.trades
        s = E.summarise(f"{r.name} {y}", r.spec, t, sess[yrs == y], 0).summary
        out[y] = {"gross_bps": s["gross_bps"], "t_gross": s["t_gross"], "n": s["n_trades"],
                  "net_bps": s["net_bps"], "sharpe_gross": s["sharpe_gross"],
                  "sharpe_net": s["sharpe_net"]}  # fmt: skip
    return out


def row(r: E.Result) -> dict:
    """The reporting-rule columns of a result."""
    s = r.summary
    return {"book": r.name, "n": s["n_trades"], "per_day": s["trades_per_day"],
            "gross_bps": s["gross_bps"], "t_gross": s["t_gross"], "cost_bps": s["cost_bps"],
            "net_bps": s["net_bps"], "sharpe_gross": s["sharpe_gross"],
            "sharpe_net": s["sharpe_net"], "hit": s["hit_rate"]}  # fmt: skip


# --------------------------------------------------------------------------- L1 + L2


def liq_fades(window: str = "is", allow_ph: bool = False, p: P.Panel | None = None,
              books: tuple[str, ...] = ("C2'", "C1'", "C2", "C1")) -> dict[str, E.Result]:  # fmt: skip
    """L1 (C2'), L2 (C1') and the references liq C2 / C1, close exit, quote costs."""
    from veyra.research.intraday.alphas import liq as L
    from veyra.research.intraday.alphas import r2_sharpen as R

    ph.require(window, allow_ph)
    p = p or P.cached()
    fns = {
        "C2'": lambda: R.overextension_r2(LIQ["tot"], LIQ["min_sd_c2"], LIQ["news"], LIQ["no_8k"],
                                          window=window),
        "C1'": lambda: R.overextension_r2(LIQ["tot"], None, LIQ["news"], LIQ["no_8k"],
                                          window=window),
        "C2": lambda: L.overextension(LIQ["tot"], min_sd=LIQ["min_sd_c2"]),
        "C1": lambda: L.overextension(LIQ["tot"]),
    }  # fmt: skip
    spec = E.Spec(exit="close", cost=quote())
    return {k: E.run(fns[k](), spec, window, k, p=p, allow_ph=allow_ph) for k in books}


# --------------------------------------------------------------------------- A6 + A7


def spy_momentum(window: str = "is", allow_ph: bool = False) -> E.Result:
    """A6: SPY from the 15:30-15:35 VWAP to the closing auction in the direction of its move
    from the previous close to 15:30, on days when that move is at least ``SPY_MOVE``. Costs
    as ``eod.spy_timing`` (model entry half-spread + fee, ``auction_bps`` at the exit). Trade
    days per session of the window (early closes excluded, as in-sample)."""
    from veyra.research.intraday.alphas import eod

    a, z = ph.require(window, allow_ph)
    sd = eod.spy_days(ph.years(window)).filter(pl.col("session").is_between(a, z))
    ph.guard(sd["session"], "spy days")
    days = sd.filter(pl.col("rod").abs() >= SPY_MOVE)
    return eod.spy_timing(days, pl.col("rod").sign(), "absrod_ge1pct",
                          all_sessions=sd["session"].to_numpy())  # fmt: skip


def close_seasonality(window: str = "is", allow_ph: bool = False,
                      p: P.Panel | None = None) -> E.Result:  # fmt: skip
    """A7: ``eod.close_seasonal_signal()`` with its frozen defaults (``CS``), 15:30-15:35 VWAP
    -> close, SPY hedge, quote costs."""
    from veyra.research.intraday.alphas import eod

    ph.require(window, allow_ph)
    sig = eod.close_seasonal_signal(CS["frac"], CS["min_cons"], CS["min_amu"], CS["need_mu5"],
                                    CS["need_eod"], CS["zmin"], CS["max_liq"])  # fmt: skip
    return E.run(sig, E.Spec(exit="close", hedge="SPY", cost=quote()), window, "cs_full",
                 p=p, allow_ph=allow_ph)  # fmt: skip


def combined_daily(results: list[E.Result]) -> pl.DataFrame:
    """Session-level sum of several books' daily P&L (one position of $25k per trade)."""
    parts = [r.daily.select("session", "n", "gross", "net") for r in results]
    return (pl.concat(parts).group_by("session").agg(pl.col("n").sum(), pl.col("gross").sum(),
                                                     pl.col("net").sum()).sort("session"))  # fmt: skip


# --------------------------------------------------------------------------- N5


def jev_events(window: str) -> pl.DataFrame:
    """Jev anon scores published in the window (New York date) as minute events, as
    ``jev/sweep.py``: ``side`` = sign(P(up) - P(down)) when max(P(up), P(down)) >= 0.5."""
    from veyra.news import jev

    a = ph.clip(jev.cached(False), window, col="published")
    ph.guard(a["published"], "Jev articles")
    f = lambda c: pl.col(c).fill_null(0.0)  # noqa: E731
    return a.with_columns(
        pl.max_horizontal(f("direction_p_up"), f("direction_p_down")).alias("p_max"),
        (f("direction_p_up") - f("direction_p_down")).alias("s_dir"),
        (f("sentiment_p_positive") - f("sentiment_p_negative")).alias("s_sent"),
        pl.col("published").alias("ts"),
    ).with_columns(
        pl.when((pl.col("p_max") >= 0.5) & (pl.col("s_dir") > 0)).then(1)
        .when((pl.col("p_max") >= 0.5) & (pl.col("s_dir") < 0)).then(-1).otherwise(0)
        .alias("side")
    )  # fmt: skip


def jc_event_log(window: str = "is", allow_ph: bool = False, p: P.Panel | None = None,
                 rebuild: bool = False) -> Path:  # fmt: skip
    """The ``trades_d1_w3_h60`` Jev log J-C's events come from. In-sample: the existing
    ``jev_news`` file (never rewritten here). PH: built once under the PH root with
    ``minute_events.run(..., MSpec(delay=1, width=3, hold=60), window="ph")``."""
    from veyra.research.intraday.alphas import r2_sharpen as R

    ph.require(window, allow_ph)
    path = ph.cache_root(R.JEV_NEWS, window) / "trades_d1_w3_h60.parquet"
    if window == "is" or (path.exists() and not rebuild):
        return path
    r = ME.run(jev_events(window), ME.MSpec(delay=1, width=3, hold=60), window, "d1_w3_h60",
               p=p, allow_ph=allow_ph)  # fmt: skip
    ph.guard(r.trades["session"], "J-C log")
    path.parent.mkdir(parents=True, exist_ok=True)
    r.trades.write_parquet(path)
    return path


def jc_books(window: str = "is", allow_ph: bool = False, p: P.Panel | None = None
             ) -> tuple[E.Result, E.Result, pl.DataFrame]:  # fmt: skip
    """N5: (all J-C held to the close, the confirmed cell, the ``minute_close_trades`` log with
    ``m_z`` and ``cell``)."""
    from veyra.research.intraday.alphas import r2_sharpen as R

    ph.require(window, allow_ph)
    p = p or P.cached()
    path = jc_event_log(window, allow_ph, p)
    ev = R.jc_events(JC["conf"], window, None if window == "is" else path)
    t = R.minute_close_trades(ev, p, window=window).with_columns(R.i3_cell().alias("cell"))
    spec = ME.MSpec(delay=1.0, width=3, exit="close", cost=quote(), close_exit="auto")
    r = ME.run_many(t.select("id", "security_id", "ts", "side", "cell"), [spec], window,
                    ["I3 all J-C"], p=p, allow_ph=allow_ph)[0]  # fmt: skip
    conf = ME.subset(r, pl.col("cell") == "confirmed", "I3 confirmed")
    return r, conf, t


# --------------------------------------------------------------------------- N6


def earnings_open(window: str = "is", allow_ph: bool = False, build: bool = False,
                  log_runs: bool = False, save: bool = False) -> E.Result:  # fmt: skip
    """N6: ``news.earnings_open_book`` (frozen ``OPEN_BOOK``) to the next close, quote costs.
    The ``ix_news`` tables come from the window's cache root; ``build`` writes the PH ones
    (``news.build`` of the PH years into ``ph.cache_root(news.CACHE, "ph")``)."""
    from veyra.research.intraday.alphas import news as N

    ph.require(window, allow_ph)
    root = ph.cache_root(N.CACHE, window)
    yrs = ph.years(window)
    if build:
        if window == "is":
            raise PermissionError("earnings_open: the in-sample ix_news tables are not rebuilt")
        N.build(yrs, root)
    o = N.opens_with_context(yrs, root)
    ph.guard(o["session"], "opens")
    ev = N.earnings_open_book(o, OPEN_BOOK["big"], OPEN_BOOK["vol"], OPEN_BOOK["small"],
                              OPEN_BOOK["dec_bucket"])  # fmt: skip
    res = N.backtest({"A": ev}, exits=("next_close",), idea="earnings open book (PH)",
                     log_runs=log_runs, save=save, cost=quote(), window=window,
                     allow_ph=allow_ph)  # fmt: skip
    r = res[("A", "next_close")]
    r.name = "N6 earnings open book, next close"
    return r
