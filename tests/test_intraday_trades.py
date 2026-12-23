"""Trades flat-file features: condition flags, auctions, VWAPs, tick rule, retail flow, the
streaming reducer and the month layout. No network: synthetic trades only."""

from __future__ import annotations

import gzip
import io
from datetime import date, datetime, time

import polars as pl
import pytest

from veyra import config
from veyra.intraday import trades as T
from veyra.intraday import trades_features as TF

D = date(2019, 3, 5)
S = TF.Session.of(D, early=False)

# (id, volume, high/low, open/close): the consolidated rules of the codes used below
RULES = {
    2: (True, False, False),  # average price
    8: (True, True, True),  # closing prints
    9: (True, True, True),  # cross
    12: (True, False, False),  # form T
    14: (True, True, True),  # ISO
    15: (False, False, False),  # official close
    16: (False, False, False),  # official open
    17: (True, True, True),  # opening trade
    32: (True, True, False),  # sold out of sequence
    37: (True, False, False),  # odd lot
    41: (True, True, True),  # trade thru exempt
    28: (True, True, True),  # re-opening prints
    52: (True, False, False),  # contingent
    53: (True, False, False),  # qualified contingent
}


def ns(h: int, m: int, s: float = 0.0) -> int:
    base = datetime.combine(D, time(h, m), tzinfo=config.NY).timestamp()
    return int(round((base + s) * 1e9))


def trades(rows: list[tuple]) -> pl.DataFrame:
    """rows: (ts, price, size, exchange, conditions[, correction]) for one security."""
    out = []
    for i, r in enumerate(rows):
        ts, price, size, ex, cond = r[:5]
        corr = r[5] if len(r) > 5 else 0
        out.append(
            {
                "security_id": "X@1",
                "ticker": "X",
                "ts": ts,
                "seq": i,
                "price": price,
                "size": float(size),
                "exchange": ex,
                "correction": corr,
                "flags": TF.combo_flags(cond, RULES),
            }
        )
    return pl.DataFrame(out, schema=TF.TRADE_SCHEMA)


# --------------------------------------------------------------------------- flags


def test_combo_flags():
    reg = TF.VOL | TF.PX | TF.LAST
    assert TF.combo_flags(None, RULES) == reg
    assert TF.combo_flags("", RULES) == reg
    assert TF.combo_flags("37", RULES) == TF.VOL
    assert TF.combo_flags("12,37", RULES) == TF.VOL
    assert TF.combo_flags("8,9,41", RULES) == reg | TF.CLOSE_X
    assert TF.combo_flags("17,9", RULES) == reg | TF.OPEN_X
    assert TF.combo_flags("15", RULES) == TF.OFF_CLOSE
    assert TF.combo_flags("16", RULES) == TF.OFF_OPEN
    assert TF.combo_flags("32", RULES) == TF.VOL  # out of sequence: volume only
    assert TF.combo_flags("2", RULES) == TF.VOL
    assert TF.combo_flags("14,41", RULES) == reg | TF.ISO
    assert TF.combo_flags("53,52,41", RULES) == TF.VOL | TF.QCT
    assert TF.combo_flags("28", RULES) & TF.REOPEN
    assert TF.combo_flags("999", RULES) & TF.UNKNOWN
    assert not TF.combo_flags("999", RULES) & TF.VOL


def test_condition_rules_from_table():
    tbl = pl.DataFrame(
        {
            "id": [37, 1],
            "is_trade": [True, False],
            "cons_volume": [True, True],
            "cons_high_low": [False, False],
            "cons_open_close": [False, True],
        }
    )
    assert TF.condition_rules(tbl) == {37: (True, False, False)}


def test_session_clock():
    assert S.close_ns - S.open_ns == 390 * TF.MIN
    assert S.close_ns - S.cutoff_ns == 30 * TF.MIN
    e = TF.Session.of(date(2019, 11, 29), early=True)
    assert e.close_ns - e.open_ns == 210 * TF.MIN
    assert TF.early_close_day(date(2019, 11, 29)) and not TF.early_close_day(D)


# --------------------------------------------------------------------------- features


@pytest.fixture
def day() -> pl.DataFrame:
    return trades(
        [
            (ns(8, 0), 9.90, 50, 11, "12"),  # pre-market, form T
            (ns(9, 30, 0.1), 10.00, 5000, 12, "17,9"),  # opening cross (listing = 12)
            (ns(9, 30, 0.2), 10.00, 5000, 12, "16"),  # official open record
            (ns(9, 31), 10.02, 100, 10, None),  # first continuous trade: unsigned
            (ns(9, 32), 10.02, 200, 10, None),  # zero-tick after it: still unsigned
            (ns(9, 33), 10.01, 300, 4, None),  # down-tick: sell (TRF)
            (ns(10, 0), 10.0137, 400, 4, None),  # TRF 0.37 cent: retail sell; up-tick
            (ns(10, 1), 10.0182, 50, 4, "37"),  # TRF odd lot 0.82: retail buy; not priced
            (ns(15, 0), 10.05, 1000, 12, None, 1),  # corrected: dropped
            (ns(15, 10), 10.10, 10000, 10, None),  # block; up-tick
            (ns(15, 20), 10.20, 32, 4, "32"),  # out of sequence: volume only
            (ns(15, 40), 10.08, 300, 12, None),  # after cutoff: down-tick sell
            (ns(15, 50), 10.08, 20000, 4, None),  # block; zero tick; TRF 0.00 cent
            (ns(16, 0, 0.5), 10.06, 50000, 12, "8,9"),  # closing cross
            (ns(16, 0, 0.6), 10.06, 50000, 12, "15"),  # official close
            (ns(16, 0, 0.7), 10.07, 300, 11, "8"),  # Arca closing print (not listing)
            (ns(17, 0), 10.10, 100, 4, "12"),  # after hours
        ]
    )


def test_session_features(day):
    f = TF.session_features(day, S)
    assert f.height == 1
    r = f.row(0, named=True)
    assert r["listing_exchange"] == 12 and r["listing_source"] == "auction"
    assert r["open_auction_price"] == 10.0 and r["open_auction_volume"] == 5000
    assert r["open_auction_source"] == "print" and r["open_official"] == 10.0
    assert r["close_auction_price"] == 10.06 and r["close_auction_volume"] == 50000
    assert r["close_auction_source"] == "print" and r["close_official"] == 10.06
    assert r["close_auction_time"].hour == 16
    # session volume: regular-hours volume-eligible trades + the listing closing cross
    reg = 5000 + 100 + 200 + 300 + 400 + 50 + 10000 + 32 + 300 + 20000
    assert r["volume"] == reg + 50000
    assert r["close_auction_share"] == pytest.approx(50000 / (reg + 50000))
    assert r["volume_all"] == reg + 50000 + 50 + 300 + 100
    assert r["volume_pre"] == 50 and r["volume_post"] == 400
    # price-eligible VWAP excludes the odd lot and the out-of-sequence print
    px = [(10.0, 5000), (10.02, 100), (10.02, 200), (10.01, 300), (10.0137, 400),
          (10.10, 10000), (10.08, 300), (10.08, 20000), (10.06, 50000)]  # fmt: skip
    assert r["vwap"] == pytest.approx(sum(p * v for p, v in px) / sum(v for _, v in px))
    assert r["high"] == 10.10 and r["low"] == 10.0
    assert r["last_regular"] == 10.08
    # 15:30-16:00 continuous, then with the auction
    assert r["vwap_last30"] == pytest.approx(10.08)
    assert r["volume_last30"] == 20300
    assert r["vwap_last30_auction"] == pytest.approx((10.08 * 20300 + 10.06 * 50000) / 70300)
    assert r["volume_last30_auction"] == 70300
    # tick rule (auction prints are not in the sequence, so the first continuous trade has no
    # reference): 0 0 -300 +400 +10000 (15:10) | -300 -20000 after the cutoff
    assert r["ofi_tick"] == pytest.approx((-300 + 400 + 10000 - 300 - 20000) / 31300)
    assert r["ofi_tick_first30"] == pytest.approx(-300 / 600)
    assert r["ofi_tick_1500_1530"] == pytest.approx(1.0)
    assert r["ofi_tick_last30"] == pytest.approx(-1.0)
    assert r["ofi_tick_1530"] == pytest.approx((-300 + 400 + 10000) / 11000)
    # sizes: continuous, volume-eligible regular-hours trades (9 of them)
    assert r["n_trades"] == 9
    assert r["odd_lot_trade_share"] == pytest.approx(2 / 9)  # 50 and 32 shares
    assert r["n_block"] == 2
    assert r["block_volume_share"] == pytest.approx(30000 / (reg - 5000))
    # off-exchange and retail
    trf = 300 + 400 + 50 + 32 + 20000
    assert r["trf_volume_share"] == pytest.approx(trf / reg)
    assert r["retail_sell_volume"] == 400 and r["retail_buy_volume"] == 50
    assert r["retail_oib"] == pytest.approx((50 - 400) / 450)
    assert r["retail_buy_volume_1530"] == 50 and r["retail_sell_trades_1530"] == 1
    # snapshot at 15:30
    assert r["last_1530"] == 10.10
    assert r["high_1530"] == 10.10 and r["low_1530"] == 10.0
    assert r["volume_1530"] == 5000 + 100 + 200 + 300 + 400 + 50 + 10000 + 32
    assert r["n_corrected"] == 1 and r["n_unknown_cond"] == 0
    assert f.columns == list(TF.FEATURE_SCHEMA)


def test_listing_fallbacks():
    # an NYSE name in 2005: no auction-coded prints at all
    t = trades(
        [
            (ns(9, 30, 8), 92.64, 54400, 10, None),
            (ns(9, 31), 92.70, 300, 12, None),
            (ns(15, 59, 30), 92.80, 200, 10, None),
            (ns(16, 0, 20), 92.90, 80000, 10, None),
        ]
    )
    r = TF.session_features(t, S, primary={"X@1": 10}).row(0, named=True)
    assert r["listing_exchange"] == 10 and r["listing_source"] == "primary"
    assert r["open_auction_source"] == "first_print" and r["open_auction_price"] == 92.64
    assert r["close_auction_source"] == "last_print" and r["close_auction_price"] == 92.90
    assert r["close_auction_volume"] == 80000
    # no primary and no listing venue: the exchange of the largest official record
    t2 = trades([(ns(10, 0), 5.0, 100, 11, None), (ns(16, 1), 5.1, 4000, 3, "15")])
    r2 = TF.session_features(t2, S).row(0, named=True)
    assert r2["listing_source"] == "official" and r2["listing_exchange"] == 3
    assert r2["close_auction_source"] == "official" and r2["close_auction_price"] == 5.1
    assert r2["close_auction_volume"] == 4000


def test_empty_and_next_sessions():
    assert TF.session_features(pl.DataFrame(schema=TF.TRADE_SCHEMA), S).columns == list(
        TF.FEATURE_SCHEMA
    )
    cal = [date(2019, 3, 4), date(2019, 3, 5), date(2019, 3, 6)]
    assert TF.next_sessions([date(2019, 3, 5), date(2019, 3, 6)], cal) == {
        date(2019, 3, 5): date(2019, 3, 6),
        date(2019, 3, 6): None,
    }


# --------------------------------------------------------------------------- streaming


HEADER = (
    "ticker,conditions,correction,exchange,id,participant_timestamp,price,sequence_number,"
    "sip_timestamp,size,tape,trf_id,trf_timestamp"
)


def csv_gz(rows: list[tuple]) -> bytes:
    lines = [HEADER]
    for i, (tk, cond, ex, ts, price, size) in enumerate(rows):
        c = f'"{cond}"' if cond and "," in cond else (cond or "")
        lines.append(f"{tk},{c},0,{ex},{i},{ts},{price},{i},{ts},{size},1,0,0")
    return gzip.compress(("\n".join(lines) + "\n").encode())


def stream_rows() -> list[tuple]:
    rows = []
    for tk in ("AAA", "BBB", "CCC"):
        rows.append((tk, "17,9", 12, ns(9, 30, 0.1), 10.0, 1000))
        for k in range(20):
            rows.append((tk, None, 10, ns(10, k), 10.0 + 0.01 * (k % 3), 100))
        rows.append((tk, "8,9", 12, ns(16, 0, 0.5), 10.05, 2000))
    return rows


ALLOWED = pl.DataFrame({"ticker": ["AAA", "CCC"], "security_id": ["A@1", "C@1"]})


@pytest.mark.parametrize("flush", [1, 10_000])
def test_reduce_stream(flush, monkeypatch):
    monkeypatch.setattr(T, "BLOCK_SIZE", 1 << 10)  # many small batches
    raw = io.BytesIO(csv_gz(stream_rows()))
    res = T.reduce_stream(raw, D, ALLOWED, RULES, flush_rows=flush)
    f = res.frame.sort("security_id")
    assert res.n_rows == 66 and res.n_scope == 44
    assert f["security_id"].to_list() == ["A@1", "C@1"]
    assert f["close_auction_price"].to_list() == [10.05, 10.05]
    assert f["volume"].to_list() == [5000.0, 5000.0]
    assert f["open_auction_volume"].to_list() == [1000.0, 1000.0]


def test_reduce_stream_not_grouped(monkeypatch):
    monkeypatch.setattr(T, "BLOCK_SIZE", 1 << 10)
    rows = stream_rows()
    rows.append(("AAA", None, 10, ns(11, 0), 10.0, 100))  # AAA comes back at the end
    with pytest.raises(T.NotGroupedError):
        T.reduce_stream(io.BytesIO(csv_gz(rows)), D, ALLOWED, RULES, flush_rows=1)


class _Body:
    def __init__(self, data: bytes, fail_at: int | None):
        self.buf, self.fail_at, self.pos = io.BytesIO(data), fail_at, 0

    def read(self, n: int) -> bytes:
        if self.fail_at is not None and self.pos >= self.fail_at:
            raise OSError("connection reset")
        out = self.buf.read(n if self.fail_at is None else min(n, self.fail_at - self.pos))
        self.pos += len(out)
        return out

    def close(self) -> None:
        pass


class _S3:
    def __init__(self, data: bytes, fail_at: int):
        self.data, self.fail_at, self.ranges = data, fail_at, []

    def get_object(self, Bucket: str, Key: str, Range: str | None = None):  # noqa: N803
        start = int(Range.split("=")[1].rstrip("-")) if Range else 0
        self.ranges.append(start)
        fail = self.fail_at if len(self.ranges) == 1 else None
        return {"ContentLength": len(self.data) - start, "Body": _Body(self.data[start:], fail)}


def test_s3_stream_resumes(monkeypatch):
    monkeypatch.setattr(T.time, "sleep", lambda s: None)
    data = bytes(range(256)) * 400
    s3 = _S3(data, fail_at=5000)
    st = T.S3Stream(s3, "k")
    got = io.BufferedReader(st, 1024).read()
    assert got == data and s3.ranges == [0, 5000] and st.pos == len(data)


# --------------------------------------------------------------------------- layout


def _plan(sessions: list[date]) -> T.Plan:
    w = pl.DataFrame(
        {
            "security_id": ["A@1", "B@1"],
            "ticker": ["AAA", "BBB"],
            "start": [date(2004, 1, 1), date(2019, 3, 6)],
            "end": [date(2030, 1, 1), date(2030, 1, 1)],
        }
    )
    return T.Plan(w, sessions, {}, RULES)


def test_plan_allowed_and_spec():
    p = _plan([D])
    assert p.allowed(D)["ticker"].to_list() == ["AAA"]
    assert p.spec(D) != p.spec(date(2019, 3, 6))
    assert p.spec(D).startswith(f"v{T.FEATURE_VERSION}:")


def _feature_row(d: date, sid: str) -> pl.DataFrame:
    f = TF.session_features(trades([(ns(10, 0), 10.0, 100, 10, None)]), TF.Session.of(d, False))
    return f.with_columns(pl.lit(d).alias("session_date"), pl.lit(sid).alias("security_id"))


def test_finish_month_and_holdout(tmp_path):
    days = [date(2019, 3, 4), date(2019, 3, 5)]
    plan = _plan([*days, date(2019, 4, 1)])
    for d in days:
        T.write_parquet_atomic(_feature_row(d, "A@1"), T.day_path(d, tmp_path))
    path = T._finish_month(2019, 3, days, plan, tmp_path)
    assert path == tmp_path / "parts" / "2019" / "2019-03.parquet"
    df = pl.read_parquet(path)
    assert df["known"].to_list() == [date(2019, 3, 5), date(2019, 4, 1)]
    assert not any((tmp_path / "_days").iterdir())
    # redoing one day replaces only that day
    T.write_parquet_atomic(_feature_row(days[0], "Z@1"), T.day_path(days[0], tmp_path))
    df = pl.read_parquet(T._finish_month(2019, 3, days, plan, tmp_path))
    assert df.sort("session_date")["security_id"].to_list() == ["Z@1", "A@1"]
    # 2022+ is stored under parts_holdout/; 2022-2023 are research years, 2024+ is sealed
    for d in (date(2022, 3, 1), date(2024, 3, 1)):
        T.write_parquet_atomic(_feature_row(d, "A@1"), T.day_path(d, tmp_path))
        p = T._finish_month(d.year, 3, [d], _plan([d]), tmp_path)
        assert p == tmp_path / "parts_holdout" / str(d.year) / f"{d.year}-03.parquet"
    seen = T.scan(root=tmp_path).collect()["session_date"].dt.year().unique().sort().to_list()
    assert seen == [2019, 2022]
    assert T.scan([2022], root=tmp_path).collect().height == 1
    assert T.scan([2024], root=tmp_path).collect().is_empty()
    sealed = T.scan_holdout(tmp_path).collect()["session_date"].dt.year().unique().to_list()
    assert sealed == [2024]


def test_run_resumes(tmp_path, monkeypatch):
    days = [date(2019, 3, 4), date(2019, 3, 5)]
    plan = _plan(days)
    calls: list[date] = []

    def fake(s3, d, allowed, rules, primary=None, product=None):
        calls.append(d)
        if d == days[1] and len(calls) <= 2:
            raise RuntimeError("boom")
        return T.DayResult(d, _feature_row(d, "A@1"), n_rows=10, n_scope=5, gz_bytes=100)

    monkeypatch.setattr(T, "process_day", fake)
    s1 = T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())
    assert s1["errors"] == 1 and not T.month_path(2019, 3, tmp_path).exists()
    s2 = T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())
    assert s2["days"] == 1 and calls == [days[0], days[1], days[1]]
    assert T.month_path(2019, 3, tmp_path).exists()
    assert T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())["remaining"] == 0
    man = T.read_manifest(tmp_path)
    assert man["status"].to_list() == ["ok", "ok"]


def test_listing_from_official_records_and_venues():
    # 2005 Nasdaq name: the cross is only in the official records (no volume), while Arca
    # prints small opening trades; NSX (3) prints are never a listing venue
    t = trades(
        [
            (ns(9, 30), 25.19, 600, 11, "17"),
            (ns(9, 30, 4), 25.19, 251985, 12, "16"),
            (ns(9, 30, 5), 25.20, 900, 3, "17"),
            (ns(11, 0), 25.25, 1000, 12, None),
            (ns(16, 1), 25.27, 483324, 12, "15"),
        ]
    )
    r = TF.session_features(t, S).row(0, named=True)
    assert r["listing_exchange"] == 12 and r["listing_source"] == "auction"
    assert r["open_auction_source"] == "official" and r["open_auction_price"] == 25.19
    assert r["open_auction_volume"] == 251985
    assert r["close_auction_source"] == "official" and r["close_auction_volume"] == 483324
    t2 = trades([(ns(9, 30), 62.97, 100, 3, "17"), (ns(16, 0, 5), 62.1, 9000, 10, None)])
    r2 = TF.session_features(t2, S, primary={"X@1": 10}).row(0, named=True)
    assert r2["listing_exchange"] == 10 and r2["listing_source"] == "primary"
    assert r2["close_auction_price"] == 62.1


def test_a_republished_official_close_does_not_move_the_listing():
    """Arca sent each NYSE name's official close several times from 2016-03-30 to 2016-04-22."""
    nyse, arca = 10, 11
    copies = [(ns(16, 5 + i), 149.63, 218_362, arca, "15") for i in range(4)]
    df = trades([
        (ns(9, 30, 1), 149.61, 55_729, nyse, "17"),
        (ns(9, 30, 2), 149.60, 100, arca, "16"),
        (ns(16, 0, 5), 149.63, 218_362, nyse, "8"),
        (ns(16, 0, 6), 149.63, 218_362, nyse, "15"),
        *copies,
    ])  # fmt: skip
    got = TF.listing_exchanges(df, S)
    assert got["listing_exchange"].to_list() == [nyse]
    # equal records: the venue that printed the auctions, whatever the exchange codes' order
    df = trades([
        (ns(16, 0, 5), 149.63, 218_362, 12, "8"),
        (ns(16, 0, 6), 149.63, 218_362, arca, "15"),
    ])  # fmt: skip
    assert TF.listing_exchanges(df, S)["listing_exchange"].to_list() == [12]
