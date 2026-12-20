"""Strategy 1 (``#s1`` tab): the four frozen strategies' performance, costs, turnover and trades,
as JSON.

Display only: everything comes from what the strategy runs already wrote. Nothing is fitted
or evaluated here.

- ``reports/holdout/strategy1_profile_daily.parquet`` (``strategy_ml profile``): the four
  primary books, daily, with their trade profile (names held, traded, opened and closed,
  concentration, volume participation, long and short legs). It is checked equal to the
  holdout run's daily P&L when it is written.
- ``reports/holdout/strategy1_holdout_daily.parquet`` (``strategy_ml holdout``): every frozen
  entry's daily P&L, for the smoothing and seed views.
- ``docs/alpha_research/strategy1_frozen.json``: the frozen settings.

These run to 2026: they are the results of the one logged holdout look (decision 17, the
owner's approval of 2026-12-19). Showing them is not a new look. In-sample is 2016-2023 (the
walk-forward's test years); the holdout is 2024 on.

Timing (``backtest.run``): row t is session t's return, earned by the book bought at close
t-1; turnover, cost and the trade profile of row t are the trades made at that close.
"""

from __future__ import annotations

import json
import logging
import math
from datetime import UTC, date, datetime
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config

log = logging.getLogger(__name__)

HO_DIR = config.PROJECT_ROOT / "reports" / "holdout"
PROFILE = HO_DIR / "strategy1_profile_daily.parquet"
DAILY = HO_DIR / "strategy1_holdout_daily.parquet"
FROZEN = config.PROJECT_ROOT / "docs" / "alpha_research" / "strategy1_frozen.json"
FIRST = date(2016, 1, 1)  # the walk-forward's first test year
HOLDOUT = date(2024, 1, 1)
AUM = 10e6
DAYS = 252
MODELS = ("ew", "linear", "xgb", "lgbm")
LABELS = {"ew": "Equal weight", "linear": "Linear (ridge)", "xgb": "XGBoost", "lgbm": "LightGBM"}
HALFLIVES = (0, 2, 5, 10, 20)
COUNTS = ("names", "n_long", "n_short", "traded", "traded_100", "traded_500", "traded_1000",
          "traded_5000", "n50", "n90", "opened", "closed", "flipped")  # fmt: skip
WARMUP = 10  # first sessions of 2016, while the book is built from cash: left out of the charts
SERIES = ("gross", "net", "cost", "borrow", "turnover", "long", "short", "pnl_long",
          "pnl_short", "max_pos", "top10", "htb_short", "part_max", "part_w", "trade_p50",
          "trade_p90")  # fmt: skip

_cache: dict = {}


def _f(x, nd: int = 4) -> float | None:
    if x is None:
        return None
    x = float(x)
    return round(x, nd) if math.isfinite(x) else None


def _sr(x: np.ndarray) -> float:
    sd = x.std(ddof=1) if len(x) > 2 else 0.0
    return float(x.mean() / sd * math.sqrt(DAYS)) if sd > 0 else float("nan")


def _mdd(x: np.ndarray) -> tuple[float, int]:
    """Largest fall of the cumulative return (sum of daily returns on fixed capital) from its
    running peak, and the longest stretch in sessions spent below a peak."""
    if not len(x):
        return float("nan"), 0
    c = np.concatenate(([0.0], np.cumsum(x)))
    peak = np.maximum.accumulate(c)
    dd = c - peak
    under, longest = 0, 0
    for v in dd[1:]:
        under = under + 1 if v < -1e-12 else 0
        longest = max(longest, under)
    return float(dd.min()), longest


def stats(df: pl.DataFrame, profile: bool = True, ops_from: date | None = None) -> dict:
    """Summary of one strategy's daily rows ``df`` (one period). Returns, costs and turnover
    use every row; the trade profile (counts, sizes, concentration, participation) only rows
    from ``ops_from`` (after the warm-up, when the book is bought from cash)."""
    g, n = df["gross"].to_numpy(), df["net"].to_numpy()
    if len(n) < 3:
        return {}
    mdd, under = _mdd(n)
    to = df["turnover"].to_numpy()
    out = {
        "days": len(n), "sr_gross": _sr(g), "sr_net": _sr(n),
        "ret_gross": g.mean() * DAYS, "ret_net": n.mean() * DAYS,
        "vol": n.std(ddof=1) * math.sqrt(DAYS), "mdd": mdd, "under": under,
        "hit": float((n > 0).mean()), "best": n.max(), "worst": n.min(),
        "cost_ann": df["cost"].mean() * DAYS, "borrow_ann": df["borrow"].mean() * DAYS,
        "turnover": to.mean(), "holding": 2.0 / to.mean() if to.mean() > 0 else None,
        "cost_bps": df["cost"].sum() / to.sum() * 1e4 if to.sum() > 0 else None,
        "names": df["names"].mean(),
    }  # fmt: skip
    if profile:
        m = df["mkt"].to_numpy()
        vm = m.var(ddof=1)
        out["beta"] = float(np.cov(g, m)[0, 1] / vm) if vm > 0 else None
        out["corr_mkt"] = float(np.corrcoef(g, m)[0, 1]) if vm > 0 else None
        for leg in ("long", "short"):
            x = df[f"pnl_{leg}"].to_numpy()
            out[f"sr_{leg}"] = _sr(x)
            out[f"ret_{leg}"] = x.mean() * DAYS
        df = df.filter(pl.col("date") >= ops_from) if ops_from is not None else df
        if df.height < 3:
            return {
                k: _f(v, 6) if isinstance(v, float | np.floating) else v for k, v in out.items()
            }
        to = df["turnover"].to_numpy()
        for c in COUNTS:
            out[c] = df[c].mean()
        for leg in ("long", "short"):
            out[f"gross_{leg}"] = df[leg].mean()
        out["max_pos"] = df["max_pos"].mean()
        out["max_pos_max"] = df["max_pos"].max()
        out["top10"] = df["top10"].mean()
        out["htb_share"] = (
            df["htb_short"].sum() / df["short"].sum() if df["short"].sum() > 0 else None
        )
        out["part_w"] = df["part_w"].mean()
        out["part_p99"] = float(np.quantile(df["part_max"].to_numpy(), 0.99))
        out["part_max"] = df["part_max"].max()
        tr = df["traded"].to_numpy()
        out["trade_usd"] = float(np.mean(np.where(tr > 0, to * AUM / np.maximum(tr, 1), 0.0)))
        out["trade_p50"] = df["trade_p50"].median()
        out["trade_p90"] = df["trade_p90"].median()
        out["position_usd"] = float(np.mean(AUM * (df["long"] + df["short"]).to_numpy()
                                            / np.maximum(df["names"].to_numpy(), 1)))  # fmt: skip
    return {k: _f(v, 6) if isinstance(v, float | np.floating) else v for k, v in out.items()}


def periods(df: pl.DataFrame) -> list[tuple[str, pl.DataFrame]]:
    out = [("is", df.filter(pl.col("date") < HOLDOUT)), ("ho", df.filter(pl.col("date") >= HOLDOUT)),
           ("all", df)]  # fmt: skip
    for (y,), part in df.group_by(pl.col("date").dt.year(), maintain_order=True):
        out.append((str(y), part))
    return [(k, v) for k, v in out if v.height > 2]


def _entry(model: str, hl: int, seed: int = 0) -> str:
    if seed:
        return f"diag_{model}_seed{seed}_h{hl}"
    return f"s1_{model}_h{hl}" if hl == 10 else f"diag_{model}_h{hl}"


def build(
    profile_path: Path = PROFILE, daily_path: Path = DAILY, frozen_path: Path = FROZEN
) -> dict:
    t0 = datetime.now(UTC)
    if not profile_path.exists():
        return {"error": f"no trade profile ({profile_path.name}): run "
                "`strategy_ml profile --frozen docs/alpha_research/strategy1_frozen.json "
                "--allow-ho` in open mode"}  # fmt: skip
    prof = pl.read_parquet(profile_path).filter(pl.col("date") >= FIRST).sort("name", "date")
    daily = pl.read_parquet(daily_path).filter(pl.col("date") >= FIRST).sort("name", "date")
    frozen = json.loads(frozen_path.read_text(encoding="utf-8"))
    by_name = {e["name"]: e for e in frozen["strategies"]}
    strategies = []
    for m in MODELS:
        name = _entry(m, 10)
        df = prof.filter(pl.col("name") == name)
        if df.is_empty():
            continue
        e = by_name[name]
        sp = e["spec"]
        series = {"date": [str(d) for d in df["date"]]}
        for c in COUNTS:
            series[c] = [int(v) for v in df[c]]
        for c in SERIES:
            series[c] = [_f(v, 7) for v in df[c]]
        strategies.append({
            "key": m, "name": name, "label": LABELS[m], "model": sp["model"],
            "horizon": sp["horizon"] if sp["model"] != "ew" else None,
            "params": sp.get("params") or {}, "halflife": e["book"]["halflife"],
            "frozen_is_net": e.get("is_sr_net"),
            "stats": {k: stats(v, ops_from=df["date"][min(WARMUP, df.height - 1)])
                      for k, v in periods(df)},
            "daily": series,
        })  # fmt: skip
    # smoothing: every model at every half-life, from the holdout run's daily P&L
    smoothing = []
    for m in MODELS:
        for hl in HALFLIVES:
            df = daily.filter(pl.col("name") == _entry(m, hl))
            if df.is_empty():
                continue
            row = {"model": m, "halflife": hl}
            for k, v in periods(df)[:2]:
                st = stats(v, profile=False)
                row[k] = {x: st.get(x) for x in ("sr_gross", "sr_net", "turnover", "cost_ann",
                                                  "borrow_ann", "ret_net")}  # fmt: skip
            smoothing.append(row)
    seeds = []
    for s in (0, 1, 2):
        df = daily.filter(pl.col("name") == (_entry("xgb", 10, s)))
        if not df.is_empty():
            seeds.append({"seed": s, **{k: {x: stats(v, False).get(x) for x in ("sr_gross", "sr_net")}
                                        for k, v in periods(df)[:2]}})  # fmt: skip
    corr = {}
    for k, cut in (("is", pl.col("date") < HOLDOUT), ("ho", pl.col("date") >= HOLDOUT)):
        X = np.stack([prof.filter((pl.col("name") == s["name"]) & cut)["net"].to_numpy()
                      for s in strategies])  # fmt: skip
        corr[k] = [[_f(v, 3) for v in row] for row in np.atleast_2d(np.corrcoef(X))]
    feats = by_name[strategies[0]["name"]]["spec"]["features"] if strategies else []
    return {
        "built": t0.isoformat(timespec="seconds"),
        "aum": AUM, "first": str(prof["date"].min()), "holdout": str(HOLDOUT), "warmup": WARMUP,
        "last": str(prof["date"].max()), "refit": frozen.get("refit"),
        "frozen_utc": frozen.get("frozen_utc"), "features": feats,
        "strategies": strategies, "smoothing": smoothing, "seeds": seeds, "corr": corr,
        "labels": LABELS,
    }  # fmt: skip


def load() -> dict:
    """The payload, rebuilt when an input file changes."""
    key = tuple(p.stat().st_mtime_ns if p.exists() else 0 for p in (PROFILE, DAILY, FROZEN))
    if _cache.get("key") != key:
        _cache["key"], _cache["data"] = key, build()
    return _cache["data"]
