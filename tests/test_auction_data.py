import json
from datetime import date, datetime

import numpy as np
import polars as pl
import pytest
from scipy.special import ndtr

from veyra.research import ph
from veyra.research.intraday.alphas import _auction_data as AD


def test_load_refuses_another_version(tmp_path):
    (tmp_path / "meta.json").write_text(json.dumps({"version": AD.VERSION - 1}))
    with pytest.raises(FileNotFoundError):
        AD.load(tmp_path, build_missing=False)
    # sessions to the end of the in-sample window only
    assert date(2010, 1, 4) == AD.FIRST and AD.LAST == ph.IS_END


def test_bvc_matches_the_original_15_45_formula():
    rng = np.random.default_rng(0)
    cl = np.exp(np.cumsum(rng.normal(0, 0.002, (4, 78, 5)), axis=1)).astype(np.float32)
    vo = rng.uniform(100, 1000, (4, 78, 5)).astype(np.float32)
    k1530, k1545 = 71, 74
    lr = np.log(cl[:, k1530 + 1 : k1545 + 1] / cl[:, k1530:k1545])
    sd = np.nanstd(np.log(cl[:, 1 : k1530 + 1] / cl[:, :k1530]), axis=1, keepdims=True)
    old = (vo[:, k1530 + 1 : k1545 + 1] * (2 * ndtr(np.nan_to_num(lr / sd)) - 1)).sum(1)
    assert np.array_equal(AD._bvc(cl, vo, k1545), old)
    # the 15:40 version reads nothing after bucket 73 (15:40)
    cl2, vo2 = cl.copy(), vo.copy()
    cl2[:, 74:] *= 1.5
    vo2[:, 74:] *= 3
    assert np.array_equal(AD._bvc(cl, vo, 73), AD._bvc(cl2, vo2, 73))


def _bars(rows):
    tz = "America/New_York"
    df = pl.DataFrame(rows, schema=["security_id", "ts", "high", "low", "close", "volume", "vwap",
                                    "trades"], orient="row")  # fmt: skip
    return df.with_columns(
        pl.col("ts").dt.replace_time_zone(tz).dt.cast_time_unit("ms"),
        pl.col("ts").dt.date().alias("session_date"),
        pl.lit(False).alias("regular"),
        pl.lit(None, dtype=pl.String).alias("ticker"),
        pl.col("high", "low", "close", "vwap").cast(pl.Float32),
        pl.col("trades").cast(pl.Int32),
    )


def test_preopen_window_and_rest_first(tmp_path, monkeypatch):
    raw, flat = tmp_path / "minute", tmp_path / "minute" / "flat"
    (raw / "2015").mkdir(parents=True)
    (flat / "2015").mkdir(parents=True)
    monkeypatch.setattr(AD, "RAW_MIN", raw)
    monkeypatch.setattr(AD, "FLAT", flat)
    d = datetime(2015, 3, 2)
    at = lambda h, m: d.replace(hour=h, minute=m)  # noqa: E731
    rest = _bars([
        ("A", at(8, 54), 10, 10, 10, 100.0, 10.0, 5),  # before the window
        ("A", at(8, 55), 11, 9, 10, 100.0, 10.0, 3),
        ("A", at(9, 24), 13, 11, 12, 300.0, 12.0, 7),
        ("A", at(9, 25), 20, 20, 20, 100.0, 20.0, 9),  # starts at 09:25: after the window
    ])  # fmt: skip
    rest.write_parquet(raw / "2015" / "A.parquet")
    fl = _bars([
        ("A", at(9, 0), 50, 50, 50, 1000.0, 50.0, 99),  # REST has A that day: ignored
        ("B", at(9, 0), 6, 4, 5, 10.0, 9.0, 2),  # VWAP outside [low, high]: (h + l + c) / 3
    ])  # fmt: skip
    fl.write_parquet(flat / "2015" / "2015-03.parquet")
    out = AD._preopen(2015, ["A", "B"]).sort("security_id")
    a, b = out.row(0, named=True), out.row(1, named=True)
    assert a["po_n"] == 10 and a["po_vol"] == 400 and np.isclose(a["po_vwap"], 11.5)
    assert b["po_n"] == 2 and np.isclose(b["po_vwap"], 5.0)
