"""Per-5-minute trade features on hand-built trades."""

from __future__ import annotations

from datetime import date, datetime, time

import polars as pl
import pytest

from veyra import config
from veyra.intraday import trade_buckets as B
from veyra.intraday import trades as T
from veyra.intraday import trades_features as TF

D = date(2019, 3, 5)
RULES = {
    8: (True, True, True),  # closing prints
    12: (True, False, False),  # form T
    14: (True, True, True),  # ISO
    17: (True, True, True),  # opening trade
    28: (True, True, True),  # re-opening prints
    37: (True, False, False),  # odd lot
    52: (True, False, False),  # contingent
    53: (True, False, False),  # qualified contingent
}


def ns(h: int, m: int, s: float = 0.0) -> int:
    base = datetime.combine(D, time(h, m), tzinfo=config.NY).timestamp()
    return int(round((base + s) * 1e9))


def frame(rows: list[tuple], sid: str = "X@1") -> pl.DataFrame:
    """rows: (ts, price, size, exchange, conditions[, correction])."""
    out = []
    for i, r in enumerate(rows):
        ts, price, size, ex, cond = r[:5]
        out.append(
            {
                "security_id": sid,
                "ticker": sid[0],
                "ts": ts,
                "seq": i,
                "price": price,
                "size": float(size),
                "exchange": ex,
                "correction": r[5] if len(r) > 5 else 0,
                "flags": TF.combo_flags(cond, RULES),
            }
        )
    return pl.DataFrame(out, schema=TF.TRADE_SCHEMA)


@pytest.fixture
def out() -> pl.DataFrame:
    rows = [
        (ns(8, 0), 10.00, 100, 11, "12"),  # pre-market form T: not price-eligible, unsigned
        (ns(9, 30, 0.5), 10.00, 5000, 12, "17"),  # opening auction: excluded
        (ns(9, 31, 0.5), 10.00, 200, 12, None),  # first continuous trade: sign 0
        (ns(9, 32, 10), 10.02, 300, 12, "14"),  # ISO up-tick: buy
        (ns(9, 33, 10), 10.02, 100, 12, None),  # zero tick: carries buy
        (ns(9, 34, 10), 10.03, 50, 12, "37"),  # odd lot above last: buy, not price-eligible
        (ns(9, 34, 30.5), 10.0151, 400, 4, None),  # TRF, down-tick sell; sub-penny 0.51: not retail
        (ns(9, 35, 1), 10.01, 20000, 4, None),  # TRF block, down-tick: sell
        (ns(9, 36, 5), 10.0177, 150, 4, None),  # TRF sub-penny 0.77: retail buy, up-tick
        (ns(9, 37, 5), 10.00, 1000, 12, "53,52"),  # QCT below last: sell-signed, unsigned vol
        (ns(9, 38, 5), 10.00, 100, 12, None, 1),  # corrected: dropped
        (ns(10, 0, 0), 10.05, 100, 12, "28"),  # reopening print, up-tick
        (ns(15, 59, 59), 10.10, 100, 12, None),  # last bucket
        (ns(16, 0, 1), 10.12, 7000, 12, "8"),  # closing auction: excluded
        (ns(17, 15), 10.20, 100, 4, "12"),  # after hours
    ]
    return B.bucket_features(frame(rows), TF.Session.of(D, False))


def row(df: pl.DataFrame, b: int) -> dict:
    r = df.filter(pl.col("bucket") == b)
    assert r.height == 1
    return r.row(0, named=True)


def test_buckets_and_exclusions(out):
    assert out.columns == list(B.SCHEMA)
    assert out["bucket"].to_list() == [-1, 0, 1, 6, 77, 78]
    assert out["session_date"].unique().to_list() == [D]
    # auctions and the corrected trade are nowhere
    assert out["volume"].sum() == pytest.approx(
        100 + 200 + 300 + 100 + 50 + 400 + 20000 + 150 + 1000 + 100 + 100 + 100
    )
    pre = row(out, -1)
    assert pre["n_trades"] == 1 and pre["first"] is None and pre["vwap"] is None
    assert pre["buy_vol"] == 0 and pre["sell_vol"] == 0


def test_signs_and_mix(out):
    b0 = row(out, 0)  # 09:30-09:35: trades at 09:31, 09:32 (ISO), 09:33, 09:34 odd, 09:34:30 TRF
    assert b0["n_trades"] == 5
    assert b0["first"] == pytest.approx(10.00) and b0["last"] == pytest.approx(10.0151)
    assert b0["high"] == pytest.approx(10.02) and b0["low"] == pytest.approx(10.00)
    # price-eligible: 200 sign 0, 300 buy, 100 buy (zero tick), 400 TRF down-tick sell
    assert b0["buy_vol"] == 400 and b0["sell_vol"] == 400
    assert b0["iso_buy_vol"] == 300 and b0["iso_sell_vol"] == 0
    assert b0["odd_n"] == 1 and b0["odd_vol"] == 50 and b0["odd_buy_vol"] == 50
    # 10.0151: sub-penny fraction 51 hundredths -> neither (between 0.4 and 0.6)
    assert b0["retail_buy_n"] == 0 and b0["retail_sell_n"] == 0
    assert b0["trf_n"] == 1 and b0["trf_vol"] == 400
    assert b0["sec01_vol"] == 200 and b0["sec3031_vol"] == 400  # 09:31:00.5, 09:34:30.5
    vw = (10.00 * 200 + 10.02 * 300 + 10.02 * 100 + 10.0151 * 400) / 1000
    assert b0["vwap"] == pytest.approx(vw, rel=1e-6)
    assert b0["max_size"] == 400

    b1 = row(out, 1)  # 09:35-09:40: block sell, retail buy, QCT
    assert b1["block_n"] == 1 and b1["block_sell_vol"] == 20000 and b1["block_trf_vol"] == 20000
    assert b1["sell_vol"] == 20000 and b1["buy_vol"] == 150
    assert b1["retail_buy_n"] == 1 and b1["retail_buy_vol"] == 150
    assert b1["qct_vol"] == 1000 and b1["n_trades"] == 3
    assert b1["sec01_vol"] == 20000  # 09:35:01
    assert b1["dollar_volume"] == pytest.approx(
        10.01 * 20000 + 10.0177 * 150 + 10.00 * 1000, rel=1e-6
    )

    b6 = row(out, 6)  # 10:00 reopening print
    assert b6["n_reopen"] == 1 and b6["buy_vol"] == 100
    assert row(out, 77)["buy_vol"] == 100
    post = row(out, 78)
    assert post["trf_vol"] == 100 and post["n_trades"] == 1


def test_two_securities_and_empty():
    a = frame([(ns(9, 40), 5.0, 100, 12, None), (ns(9, 41), 5.1, 100, 12, None)], "A@1")
    b = frame([(ns(9, 40), 7.0, 100, 12, None), (ns(9, 41), 6.9, 100, 12, None)], "B@1")
    df = B.bucket_features(pl.concat([b, a]), TF.Session.of(D, False))
    got = {r["security_id"]: (r["buy_vol"], r["sell_vol"]) for r in df.iter_rows(named=True)}
    assert got == {"A@1": (100, 0), "B@1": (0, 100)}  # the sign does not leak across names
    assert B.bucket_features(frame([]), TF.Session.of(D, False)).is_empty()


def test_early_close_bucket():
    early = date(2019, 11, 29)
    s = TF.Session.of(early, True)
    t1 = s.close_ns - 60 * 10**9  # 12:59
    df = B.bucket_features(
        frame([(t1, 5.0, 100, 12, None), (s.close_ns + 10**9, 5.0, 100, 12, None)]), s
    )
    assert df["bucket"].to_list() == [41, 78]


def test_product_wiring(tmp_path):
    assert B.PRODUCT.version == B.VERSION and B.PRODUCT.root == B.OUT_DIR
    plan = T.Plan(
        pl.DataFrame(
            {"ticker": ["X"], "security_id": ["X@1"], "start": [D], "end": [D]},
            schema={
                "ticker": pl.String,
                "security_id": pl.String,
                "start": pl.Date,
                "end": pl.Date,
            },
        ),
        [D],
        {},
        RULES,
    )
    assert plan.spec(D, B.VERSION) != plan.spec(D)  # its own spec, own manifest
    df = B.bucket_features(frame([(ns(9, 40), 5.0, 100, 12, None)]), TF.Session.of(D, False))
    T.write_parquet_atomic(df, T.day_path(D, tmp_path))
    p = T._finish_month(2019, 3, [D], plan, tmp_path, B.PRODUCT)
    assert p is not None and pl.read_parquet(p).columns == list(B.SCHEMA)
    assert B.scan(root=tmp_path).collect().height == 1


def test_a_default_run_reaches_the_year_of_the_last_session(monkeypatch):
    from veyra.intraday import minute as M

    got = []
    monkeypatch.setattr(T, "run", lambda years, **kw: got.extend(years))
    monkeypatch.setattr(M, "trading_sessions", lambda: [date(2026, 12, 31), date(2027, 1, 4)])
    B.main(["run"])
    assert got == [*B.PRIORITY_YEARS, 2027]
