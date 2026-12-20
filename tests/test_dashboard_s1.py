"""The strategy-1 dashboard payload (``veyra.dashboard.s1``) on synthetic daily files: periods,
statistics, the smoothing rows and the missing-profile message."""

from __future__ import annotations

import json
import math
from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest

from veyra.dashboard import s1


def _days(a: date, b: date) -> list[date]:
    out, d = [], a
    while d <= b:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def _frame(name: str, dates: list[date], rng, profile: bool) -> pl.DataFrame:
    n = len(dates)
    gross = rng.normal(4e-4, 2e-3, n)
    cost = np.full(n, 4e-5)
    borrow = np.full(n, 2e-5)
    cols = {"date": dates, "gross": gross, "net": gross - cost - borrow, "cost": cost,
            "borrow": borrow, "turnover": np.full(n, 0.04), "names": np.full(n, 2000.0)}  # fmt: skip
    if profile:
        pl_long = gross * 0.7
        cols |= {
            "n_long": np.full(n, 1000.0), "n_short": np.full(n, 1000.0), "long": np.full(n, 0.5),
            "short": np.full(n, 0.5), "pnl_long": pl_long, "pnl_short": gross - pl_long,
            "traded": np.full(n, 1990.0), "traded_100": np.full(n, 900.0),
            "traded_500": np.full(n, 60.0), "traded_1000": np.full(n, 12.0),
            "traded_5000": np.full(n, 0.2), "trade_p50": np.full(n, 90.0),
            "trade_p90": np.full(n, 450.0), "n50": np.full(n, 430.0), "n90": np.full(n, 1250.0),
            "opened": np.full(n, 3.0), "closed": np.full(n, 3.0), "flipped": np.full(n, 18.0),
            "max_pos": np.full(n, 0.0013), "top10": np.full(n, 0.012),
            "htb_short": np.full(n, 0.08), "part_max": np.full(n, 0.005),
            "part_w": np.full(n, 3e-5), "mkt": rng.normal(0, 0.01, n),
        }  # fmt: skip
    return pl.DataFrame(cols).with_columns(name=pl.lit(name))


@pytest.fixture
def files(tmp_path):
    rng = np.random.default_rng(0)
    dates = _days(date(2015, 12, 24), date(2024, 3, 29))
    prof = _frame("s1_ew_h10", dates, rng, True)
    daily = pl.concat([prof.select("date", "gross", "net", "cost", "borrow", "turnover", "names",
                                   "name"),
                       *(_frame(f"diag_ew_h{h}", dates, rng, False) for h in (0, 2, 5, 20))])  # fmt: skip
    frozen = {"refit": "once", "frozen_utc": "2026-12-20T08:22:33+00:00", "strategies": [
        {"name": "s1_ew_h10", "spec": {"model": "ew", "horizon": 5, "params": {},
                                       "features": ["a", "b"]},
         "book": {"kind": "lib", "halflife": 10}, "is_sr_net": 1.0}]}  # fmt: skip
    paths = tmp_path / "p.parquet", tmp_path / "d.parquet", tmp_path / "f.json"
    prof.write_parquet(paths[0])
    daily.write_parquet(paths[1])
    paths[2].write_text(json.dumps(frozen), encoding="utf-8")
    return paths, prof


def test_payload_periods_and_statistics(files):
    paths, prof = files
    d = s1.build(*paths)
    assert d["first"] == "2016-01-01" and d["holdout"] == "2024-01-01" and d["last"] == "2024-03-29"
    (st,) = d["strategies"]
    assert st["key"] == "ew" and st["horizon"] is None and st["frozen_is_net"] == 1.0
    assert {"is", "ho", "all", "2016", "2023", "2024"} <= set(st["stats"])
    assert "2015" not in st["stats"] and st["daily"]["date"][0] == "2016-01-01"
    x = prof.filter((pl.col("date") >= date(2016, 1, 1)) & (pl.col("date") < date(2024, 1, 1)))
    n = x["net"].to_numpy()
    assert st["stats"]["is"]["sr_net"] == pytest.approx(
        n.mean() / n.std(ddof=1) * math.sqrt(252), abs=1e-5
    )
    assert st["stats"]["is"]["days"] == x.height
    c = np.cumsum(n)
    assert st["stats"]["is"]["mdd"] == pytest.approx(
        (c - np.maximum.accumulate(np.r_[0, c])[1:]).min(), abs=1e-6
    )
    assert st["stats"]["all"]["holding"] == pytest.approx(50.0)
    assert st["stats"]["all"]["traded_1000"] == pytest.approx(12.0)
    assert st["stats"]["all"]["htb_share"] == pytest.approx(0.16)
    assert len(d["smoothing"]) == 5 and {r["halflife"] for r in d["smoothing"]} == {0, 2, 5, 10, 20}
    assert d["corr"]["is"] == [[1.0]]
    assert len(st["daily"]["net"]) == len(st["daily"]["date"])


def test_missing_profile_says_how_to_make_it(tmp_path, files):
    paths, _ = files
    d = s1.build(tmp_path / "none.parquet", *paths[1:])
    assert "strategy_ml profile" in d["error"]
