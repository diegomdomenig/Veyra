"""The intraday strategy's dashboard payload (``veyra.dashboard.ib``) on small synthetic files."""

from __future__ import annotations

import json
import math
from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest

from veyra.dashboard import ib


@pytest.fixture
def root(tmp_path):
    rng = np.random.default_rng(0)
    dates = [d for i in range(1200) if (d := date(2021, 6, 1) + timedelta(days=i)).weekday() < 5]
    n = len(dates)
    legs = {k: rng.normal(5e-4, 2e-3, n) for k in ("L-04", "ZZ")}
    gross, cost = sum(legs.values()), np.full(n, 3e-4)
    d = {c: np.full(n, 0.5) for c in ib.MEANS} | {
        "date": dates, "gross": gross, "net": gross - cost, "cost": cost, "auction": np.full(n, 0.3), "spy": rng.normal(0, 0.01, n),
        "pnl_long": legs["L-04"], "pnl_short": legs["ZZ"], "sold": np.full(n, 0.5)}  # fmt: skip
    d |= {c: np.full(n, 40) for c in ib.COUNTS}
    pl.DataFrame(d).write_parquet(tmp_path / "daily_vol.parquet")
    pl.concat([pl.DataFrame({"date": dates, "trade": k, "gross": v, "net": v - cost / 2}) for k, v in legs.items()]).write_parquet(tmp_path / "alphas_vol.parquet")  # fmt: skip
    (tmp_path / "table_vol.json").write_text(json.dumps([{"trade": k} for k in legs]), encoding="utf-8")
    return tmp_path, np.array(dates), gross - cost


def test_periods_statistics_and_labels(root):
    path, dates, net = root
    d = ib.build(path)
    (s,) = d["strategies"]  # the sizing without files is left out
    assert s["key"] == "vol" and {"is", "cf", "ho", "all", "2021", "2024"} <= set(s["stats"])
    v = net[(dates >= date(2022, 1, 1)) & (dates < date(2024, 1, 1))]
    q = s["stats"]["cf"]
    assert q["days"] == v.size and q["trades"] == 40
    assert q["sr_net"] == pytest.approx(v.mean() / v.std(ddof=1) * math.sqrt(252), abs=1e-5)
    # 5 bp more on every dollar entered
    assert q["plus5"]["ret_net"] == pytest.approx(q["ret_net"] - 0.5 * 5e-4 * 252, abs=1e-5)
    assert q["bp_gross"] - q["bp_cost"] == pytest.approx(q["bp_net"], abs=1e-4)
    assert [r["title"] for r in s["alphas"]] == [ib.ABOUT["L-04"][0], "ZZ"]
    json.dumps(d, allow_nan=False)


def test_trades_must_add_up_to_the_strategy(root):
    path, *_ = root
    a = pl.read_parquet(path / "alphas_vol.parquet")
    a.with_columns(pl.col("net") * 1.1).write_parquet(path / "alphas_vol.parquet")
    with pytest.raises(ValueError, match="add up"):
        ib.build(path)


def test_missing_files_give_a_message(tmp_path):
    assert "intraday.strategy" in ib.build(tmp_path)["error"]
