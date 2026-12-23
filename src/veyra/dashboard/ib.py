"""The intraday strategy (``#ib`` tab): 17 trades in one $1M book, 2012-2026, as JSON.

Display only: it reads what ``veyra.research.intraday.book17`` wrote (``ROOT``) and prices no trade. Those files hold 2024-2026: they
are results of looks the owner ordered and that are logged in ``docs/alpha_research/holdout_log.md``.

Three periods: 2012-2021, where the trades were found; 2022-2023, used to choose them; 2024-2026, used to take five out of 22.
None of them is untouched any more, and the page says so.
"""

from __future__ import annotations

import json
import math
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.dashboard.s1 import DAYS, _f, _mdd, _sr

ROOT = config.PROJECT_ROOT / "data" / "ho_book" / "research" / "intraday" / "book17"
CAPITAL = 1e6
SIZINGS = {"vol": "By volatility", "equal": "Equal dollars"}
PERIODS = {"is": (2012, 2021), "cf": (2022, 2023), "ho": (2024, 2026), "all": (2012, 2026)}
MEANS = ("trades", "names", "n_long", "n_short", "alphas", "n_overnight", "etfs", "p10", "p50", "p90", "bought", "long", "short",
         "overnight", "peak", "max_pos", "top10", "turnover", "hedge_turnover")  # fmt: skip
MONEY = ("gross", "net", "cost", "pnl_long", "pnl_short", "bought", "long", "short", "overnight", "peak", "max_pos", "top10",
         "turnover", "hedge_turnover")  # fmt: skip
COUNTS = ("trades", "names", "n_long", "n_short", "alphas", "n_overnight")
ABOUT = {
    "L-04": ("Peers of a company with overnight news", "Limit order in the opening auction, in the direction of the news; out at the close"),
    "LL25": ("Smaller peers of an evening reporter", "Results last evening moved the reporter: its closest smaller peers, open to close"),
    "LL21": ("Peers of a large stock that moved after hours", "One of the 300 largest moved 4% or more after hours: its closest peers, open to close"),
    "EV111": ("Insider purchase filed overnight", "Officer or director bought at least $50,000: bought at the open, out at the close"),
    "EV110": ("Insider purchase filed during the day", "Bought the minute after the form appears, out at the same close"),
    "EV110 3d": ("Insider purchase during the day, held 3 sessions", "Second half of the insider trade, out at the close three sessions later"),
    "EV39": ("Overnight change of guidance", "Company changes its outlook without results: with the gap, open to the next close"),
    "EV12": ("Overnight news the pre-market barely traded", "With the gap when the first 15 minutes agree, 09:45 to the close"),
    "EV34": ("Dividend raised, started or cut", "With the news from the open, held 3 sessions"),
    "EV129": ("First rating at hold or sell", "Short stocks few brokers cover, open to the close 3 sessions later"),
    "LW-01": ("Results or a conference call today", "Holds the day's move from the close to the next open"),
    "E-01 up": ("Into the dividend payment date", "Bought at the close six sessions before a larger dividend is paid, sold in the payment day's opening auction"),
    "LD-12": ("Risers without news", "Short stocks up 5% since the open with nothing published"),
    "FI-13": ("Results that left out the cash flow table", "The later 10-Q shows it: buys the best fifth and shorts the worst, held 3 sessions; few trades"),
    "ST-02": ("Deepest opening gaps in household names", "Short the day's 20 deepest gaps down where the public trades a lot, open to close"),
    "SH-02": ("Late fallers of a falling industry", "Buys the fourth or later stock of an industry to fall 8% in a day, out at the close"),
    "UD-03": ("Takeover targets at the open", "Bids slightly under the fair opening price of a stock with an agreed offer"),
}  # fmt: skip

_cache: dict = {}


def stats(d: pl.DataFrame) -> dict:
    """Summary of the sessions ``d``: money as a share of the capital a year, counts as means a session."""
    g, n, spy = (d[c].to_numpy() for c in ("gross", "net", "spy"))
    if len(n) < 3:
        return {}
    mdd, under = _mdd(n)
    bought = d["bought"].to_numpy()
    out = {
        "days": len(n), "sr_gross": _sr(g), "sr_net": _sr(n), "ret_gross": g.mean() * DAYS, "ret_net": n.mean() * DAYS,
        "vol": n.std(ddof=1) * math.sqrt(DAYS), "mdd": mdd, "under": under, "hit": float((n > 0).mean()), "best": n.max(), "worst": n.min(),
        "cost_ann": d["cost"].mean() * DAYS, "trades_year": d["trades"].mean() * DAYS, "trades_max": d["trades"].max(),
        "auction_share": d["auction"].sum() / bought.sum() if bought.sum() > 0 else None,
        "ret_long": d["pnl_long"].mean() * DAYS, "ret_short": d["pnl_short"].mean() * DAYS,
        "sr_long": _sr(d["pnl_long"].to_numpy()), "sr_short": _sr(d["pnl_short"].to_numpy()),
        "beta": float(np.cov(g, spy)[0, 1] / spy.var(ddof=1)) if spy.std() > 0 else None,
        "corr_spy": float(np.corrcoef(g, spy)[0, 1]) if spy.std() > 0 and g.std() > 0 else None,
    }  # fmt: skip
    for c in ("gross", "cost", "net"):  # basis points per dollar of stock bought or shorted
        out[f"bp_{c}"] = d[c].sum() / bought.sum() * 1e4 if bought.sum() > 0 else None
    for bp in (5, 10):
        x = n - bought * bp / 1e4
        out[f"plus{bp}"] = {"ret_net": _f(x.mean() * DAYS, 6), "sr_net": _f(_sr(x), 4), "mdd": _f(_mdd(x)[0], 6)}
    out |= {c: d[c].mean() for c in MEANS}
    out["order_mean"] = CAPITAL * bought.sum() / d["trades"].sum() if d["trades"].sum() else None
    return {k: _f(v, 6) if isinstance(v, float | np.floating) else v for k, v in out.items()}


def _years(d: pl.DataFrame, a: int, b: int) -> pl.DataFrame:
    return d.filter(pl.col("date").dt.year().is_between(a, b))


def strategy(root: Path, how: str) -> dict:
    d = pl.read_parquet(root / f"daily_{how}.parquet").sort("date")
    a = pl.read_parquet(root / f"alphas_{how}.parquet")
    table = json.loads((root / f"table_{how}.json").read_text(encoding="utf-8"))
    names = [r["trade"] for r in table]
    net, gross = (a.pivot(on="trade", index="date", values=c).sort("date").select("date", *names) for c in ("net", "gross"))
    if not np.allclose(net.drop("date").to_numpy().sum(axis=1), d["net"].to_numpy()):
        raise ValueError(f"{how}: the trades don't add up to the strategy")
    series = {"date": [str(x) for x in d["date"]]}
    series |= {c: [int(v) for v in d[c]] for c in COUNTS}
    series |= {c: [_f(v, 7) for v in d[c]] for c in MONEY}
    series |= {c: [_f(v, 0) for v in d[c]] for c in ("p10", "p50", "p90")}
    years = {str(y): (y, y) for y in d["date"].dt.year().unique().sort()}
    corr = {}
    for k in ("is", "ho"):
        x = _years(net, *PERIODS[k]).drop("date").to_numpy()
        with np.errstate(invalid="ignore", divide="ignore"):
            corr[k] = [[_f(v, 3) for v in row] for row in np.atleast_2d(np.corrcoef(x.T))]
    for r in table:
        r["title"], r["about"] = ABOUT.get(r["trade"], (r["trade"], ""))
    return {
        "key": how, "label": SIZINGS[how], "stats": {k: s for k, (y0, y1) in (PERIODS | years).items() if (s := stats(_years(d, y0, y1)))},
        "daily": series, "alphas": table, "corr": corr,
        "alpha_net": {k: [_f(v, 7) for v in net[k]] for k in names}, "alpha_gross": {k: [_f(v, 7) for v in gross[k]] for k in names},
    }  # fmt: skip


def build(root: Path = ROOT) -> dict:
    got = [k for k in SIZINGS if all((root / f).exists() for f in (f"daily_{k}.parquet", f"alphas_{k}.parquet", f"table_{k}.json"))]
    if not got:
        return {"error": "the strategy has not been built: run `python -m veyra.research.intraday.book17 vol` (and `equal`) in open mode"}
    out = [strategy(root, k) for k in got]
    dates = out[0]["daily"]["date"]
    return {
        "built": datetime.now(UTC).isoformat(timespec="seconds"), "capital": CAPITAL, "first": dates[0], "last": dates[-1],
        "holdout": "2024-01-01", "check": "2022-01-01", "strategies": out,
    }  # fmt: skip


def load() -> dict:
    """The payload, rebuilt when a file changes."""
    key = tuple((p.name, p.stat().st_mtime_ns) for p in sorted(ROOT.glob("*_*.*"))) if ROOT.exists() else ()
    if _cache.get("key") != key:
        _cache["key"], _cache["data"] = key, build()
    return _cache["data"]
