"""Dividend-date daily-idea alphas (docs/daily_ideas/market_relations.md, S14 and F11).

Events: the clean daily bars' cash dividends (security_id, ex-date), matched on the ticker
of the ex-date to Massive's dividend records for the declaration and pay dates (as
``intraday/alphas/r2_flows.dividend_events``). An event is usable from the first session
*after* its declaration date (declarations often come after the close); events without a
declaration date are not used before their ex-date, so they never enter a pre-ex-date leg.

- S14 ``short_exdiv_cover``: yield x short pressure (rank of the S1 persistent SVR, known the
  next session): long on the k sessions before the ex-date, short on the k sessions after.
- F11 ``div_paydate_drip``: yield: long at the close before the pay date (the pay-date
  return), short for the k sessions after it.

Return-day convention: the score on row t is the position held from close t to close t+1.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _fl_data as D

GRIDS: dict[str, dict] = {}
DIVIDENDS = config.RAW_DIR / "dividends.parquet"


def dividend_events(p) -> pl.DataFrame:
    """(col, r_ex, r_pay, r_known, amount) per cash dividend of a panel security."""
    from veyra.clean import prices

    ids = list(p.ids)
    pos = {s: i for i, s in enumerate(ids)}
    d0 = p.dates[0].astype("datetime64[D]").item()
    d1 = p.dates[-1].astype("datetime64[D]").item()
    cb = (
        prices.scan().filter(pl.col("date").is_between(d0, d1), pl.col("dividend") > 0,
                             pl.col("security_id").is_in(ids))
        .select("date", "security_id", "ticker", "dividend").collect()
    )  # fmt: skip
    raw = pl.read_parquet(DIVIDENDS, columns=["ticker", "ex_dividend_date", "pay_date",
                                              "declaration_date"])  # fmt: skip
    raw = raw.with_columns([pl.col(c).str.to_date(strict=False) for c in
                            ("ex_dividend_date", "pay_date", "declaration_date")])  # fmt: skip
    raw = raw.unique(["ticker", "ex_dividend_date"], keep="first")
    e = cb.join(raw.rename({"ex_dividend_date": "date"}), on=["ticker", "date"], how="left")
    dates = p.dates.astype("datetime64[D]")
    ex = e["date"].to_numpy().astype("datetime64[D]")
    r_ex = np.searchsorted(dates, ex)
    pay = e["pay_date"].to_numpy().astype("datetime64[D]")
    r_pay = np.where(np.isnat(pay), -1, np.searchsorted(dates, np.where(np.isnat(pay), ex, pay)))
    dec = e["declaration_date"].to_numpy().astype("datetime64[D]")
    ok_dec = ~np.isnat(dec) & (dec < ex)
    # first session strictly after the declaration date; otherwise the ex-date itself
    r_known = np.where(ok_dec, np.searchsorted(dates, np.where(ok_dec, dec, ex), side="right"),
                       r_ex)  # fmt: skip
    out = pl.DataFrame({
        "col": [pos[s] for s in e["security_id"].to_list()], "r_ex": r_ex, "r_pay": r_pay,
        "r_known": r_known, "amount": e["dividend"].to_numpy(),
    })  # fmt: skip
    return out.filter((pl.col("r_ex") < p.T) & (dates[np.clip(r_ex, 0, p.T - 1)] == ex))


_EV: dict = {}


def _events(p):
    if "e" not in _EV:
        _EV["e"] = dividend_events(p)
    return _EV["e"]


def _yield(p, ev: pl.DataFrame) -> np.ndarray:
    """amount / close at the known row (the close of the session the event becomes usable;
    the score is first used at that row's close)."""
    r = np.clip(ev["r_known"].to_numpy(), 0, p.T - 1)
    px = p.close[r, ev["col"].to_numpy()].astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        y = ev["amount"].to_numpy() / px
    return np.where(np.isfinite(y) & (y > 0), np.minimum(y, 0.2), 0.0)


def _paint(p, rows_from, rows_to, cols, vals, known) -> np.ndarray:
    """Sum vals into rows [rows_from, rows_to) of each event's column, from its known row."""
    out = np.zeros((p.T, p.N))
    for a, b, c, v, k in zip(rows_from, rows_to, cols, vals, known, strict=True):
        a = max(int(a), int(k))
        if b > a:
            out[a : min(int(b), p.T), c] += v
    return out


def _s14(p, c, k):
    def f():
        from veyra.research.alphas.dx import fl_short as S

        ev = _events(p)
        y = _yield(p, ev)
        r_ex = ev["r_ex"].to_numpy()
        cols = ev["col"].to_numpy()
        kn = ev["r_known"].to_numpy()
        # pre: rows r_ex-k-1 .. r_ex-2 earn the k session returns before the ex-date
        pre = _paint(p, r_ex - k - 1, r_ex - 1, cols, y, kn)
        # post: rows r_ex .. r_ex+k-1 earn the k sessions after the ex-date
        post = _paint(p, r_ex, r_ex + k, cols, y, kn)
        pressure = c.rank(-S._s1(p, c, 63)) + 0.5  # 0..1, high = heavy persistent shorting
        return np.nan_to_num(pressure) * (pre - post)

    x = c.get(f"fl_s14_{k}", lambda: D.cached(p, f"s14_{k}", f))
    return np.where(c.univ, x, np.nan)


GRIDS["short_exdiv_cover"] = D.grid(
    "short_exdiv_cover", "S14",
    lambda k: "Declared dividends: yield x rank of persistent short volume (S1), long the "
    f"{k} sessions before the ex-date, short the {k} after (used from the session after the "
    "declaration)",
    _s14, (3, 5, 10), 5, "k", horizon="1-2w")  # fmt: skip


def _f11(p, c, k):
    def f():
        ev = _events(p).filter(pl.col("r_pay") > pl.col("r_ex"))
        y = _yield(p, ev)
        r_pay = ev["r_pay"].to_numpy()
        cols = ev["col"].to_numpy()
        kn = ev["r_known"].to_numpy()
        pre = _paint(p, r_pay - 1, r_pay, cols, y, kn)  # earns the pay-date return
        post = _paint(p, r_pay, r_pay + k, cols, y, kn)
        return pre - post

    x = c.get(f"fl_f11_{k}", lambda: D.cached(p, f"f11_{k}_{price_tag(p)}", f))
    return np.where(c.univ, x, np.nan)


GRIDS["div_paydate_drip"] = D.grid(
    "div_paydate_drip", "F11",
    lambda k: "Dividend pay date: yield, long at the close before the pay date, short for the "
    f"{k} sessions after it (pay date used from the session after the declaration)",
    _f11, (3, 5, 10), 5, "k", horizon="1w")  # fmt: skip
