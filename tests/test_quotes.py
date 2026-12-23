"""NBBO spread measures: time-weighting, bucket assignment, locked/crossed quotes, the
effective-spread match and the streaming reducer. No network: synthetic data only."""

from __future__ import annotations

import gzip
import io
from datetime import UTC, date, datetime, time

import polars as pl
import pytest

from veyra import config
from veyra.intraday import quotes as Q
from veyra.intraday import trades_features as TF

D = date(2019, 3, 5)
S = TF.Session.of(D, early=False)
RULES = {
    12: (True, False, False),  # form T
    8: (True, True, True),  # closing prints
    37: (True, False, False),  # odd lot
}


def ns(h: int, m: int, s: float = 0.0) -> int:
    base = datetime.combine(D, time(h, m), tzinfo=config.NY).timestamp()
    return int(round((base + s) * 1e9))


def quotes(rows: list[tuple], sid: str = "X@1") -> pl.DataFrame:
    """rows: (ts, bid, ask[, bid_size, ask_size, conditions])."""
    out = []
    for r in rows:
        ts, bid, ask = r[:3]
        bs, asz = (r[3], r[4]) if len(r) > 3 else (100.0, 100.0)
        cond = r[5] if len(r) > 5 else "1"
        out.append(
            {
                "security_id": sid,
                "ts": ts,
                "bid": bid,
                "ask": ask,
                "bid_size": bs,
                "ask_size": asz,
                "conditions": cond,
            }
        )
    return pl.DataFrame(out, schema=Q.QUOTE_SCHEMA)


def trades(rows: list[tuple], sid: str = "X@1") -> pl.DataFrame:
    """rows: (ts, price, size[, exchange, conditions])."""
    out = []
    for i, r in enumerate(rows):
        ts, price, size = r[:3]
        ex = r[3] if len(r) > 3 else 12
        cond = r[4] if len(r) > 4 else None
        out.append(
            {
                "security_id": sid,
                "ticker": "X",
                "ts": ts,
                "seq": i,
                "price": price,
                "size": float(size),
                "exchange": ex,
                "correction": 0,
                "flags": TF.combo_flags(cond, RULES),
            }
        )
    return pl.DataFrame(out, schema=TF.TRADE_SCHEMA)


def hs(bid: float, ask: float) -> float:
    return (ask - bid) / 2 / ((ask + bid) / 2) * 1e4


def run(q: pl.DataFrame, t: pl.DataFrame | None = None) -> pl.DataFrame:
    t = t if t is not None else pl.DataFrame(schema=TF.TRADE_SCHEMA)
    return Q.reduce_frames(q, t, S)


def row(df: pl.DataFrame, k: int, sid: str = "X@1") -> dict:
    return df.filter((pl.col("bucket") == k) & (pl.col("security_id") == sid)).row(0, named=True)


# --------------------------------------------------------------------------- quotes


def test_time_weighting_within_and_across_buckets():
    q = quotes(
        [
            (ns(9, 30), 10.00, 10.02, 100.0, 300.0),
            (ns(9, 32), 10.00, 10.04, 200.0, 100.0),
            (ns(9, 34), 10.01, 10.02, 100.0, 100.0),  # in force 09:34-16:00
        ]
    )
    df = run(q)
    b0 = row(df, 0)
    want = (2 * hs(10.00, 10.02) + 2 * hs(10.00, 10.04) + 1 * hs(10.01, 10.02)) / 5
    assert b0["quoted_hs_bps"] == pytest.approx(want, rel=1e-5)
    assert b0["bid_depth"] == pytest.approx((2 * 100 + 2 * 200 + 100) / 5)
    assert b0["ask_depth"] == pytest.approx((2 * 300 + 2 * 100 + 100) / 5)
    assert b0["n_quotes"] == 3
    assert b0["mid_end"] == pytest.approx(10.015)
    assert b0["mid_tw"] == pytest.approx((2 * 10.01 + 2 * 10.02 + 10.015) / 5)
    assert b0["valid_share"] == pytest.approx(1.0)
    # the 09:34 quote carries into bucket 1 and to the close
    b1, b77 = row(df, 1), row(df, 77)
    assert b1["quoted_hs_bps"] == pytest.approx(hs(10.01, 10.02), rel=1e-5)
    assert b1["n_quotes"] == 0 and b77["n_quotes"] == 0
    day = row(df, -1)
    total = 390
    want_day = 2 * hs(10.00, 10.02) + 2 * hs(10.00, 10.04) + (total - 4) * hs(10.01, 10.02)
    assert day["quoted_hs_bps"] == pytest.approx(want_day / total, rel=1e-5)
    assert day["n_quotes"] == 3
    assert day["mid_end"] == pytest.approx(10.015)
    assert set(df["bucket"].to_list()) == {-1, *range(78)}


def test_pre_open_quote_is_in_force_from_the_open_and_after_close_ignored():
    q = quotes(
        [
            (ns(9, 0), 20.00, 20.10),
            (ns(9, 15), 20.00, 20.04),  # last pre-open quote
            (ns(9, 31), 20.00, 20.02),
            (ns(16, 5), 1.0, 99.0),  # after the close: ignored
        ]
    )
    b0 = row(run(q), 0)
    want = (1 * hs(20.00, 20.04) + 4 * hs(20.00, 20.02)) / 5
    assert b0["quoted_hs_bps"] == pytest.approx(want, rel=1e-5)
    assert b0["n_quotes"] == 1  # the carried quote is not an update
    assert row(run(q), -1)["mid_end"] == pytest.approx(20.01)


def test_locked_kept_crossed_dropped_and_shares():
    q = quotes(
        [
            (ns(9, 30), 10.00, 10.02),
            (ns(9, 31), 10.01, 10.01),  # locked: spread 0, kept
            (ns(9, 32), 10.03, 10.01),  # crossed: dropped from the spread
            (ns(9, 33), 10.00, 199999.99),  # stub ask: absurd, dropped
            (ns(9, 34), 0.0, 10.02),  # one-sided: dropped
        ]
    )
    b0 = row(run(q), 0)
    assert b0["quoted_hs_bps"] == pytest.approx((hs(10.00, 10.02) + 0.0) / 2, rel=1e-5)
    assert b0["locked_share"] == pytest.approx(1 / 5)
    assert b0["crossed_share"] == pytest.approx(1 / 5)
    assert b0["valid_share"] == pytest.approx(2 / 5)
    assert b0["mid_end"] is None  # one-sided quote in force at 09:35
    assert row(run(q), 1)["quoted_hs_bps"] is None


def test_irregular_condition_codes_are_not_valid():
    q = quotes([(ns(9, 30), 10.0, 10.02, 100.0, 100.0, "1,82"), (ns(9, 32), 10.0, 10.5, 1, 1, "3")])
    b0 = row(run(q), 0)
    assert b0["quoted_hs_bps"] == pytest.approx(hs(10.0, 10.02), rel=1e-5)
    assert b0["valid_share"] == pytest.approx(2 / 5)
    # CTA quotes carry "1,81" from November 2017
    q = quotes([(ns(9, 30), 10.0, 10.02, 100.0, 100.0, "1,81")])
    assert row(run(q), 0)["valid_share"] == pytest.approx(1.0)
    # no codes at all (early years) is regular
    q = quotes([(ns(9, 30), 10.0, 10.02, 100.0, 100.0, None)])
    assert row(run(q), 0)["quoted_hs_bps"] == pytest.approx(hs(10.0, 10.02), rel=1e-5)


def test_time_before_the_first_quote_is_not_counted():
    q = quotes([(ns(9, 33), 10.0, 10.02)])
    b0 = row(run(q), 0)
    assert b0["valid_share"] == pytest.approx(1.0)
    assert b0["quoted_hs_bps"] == pytest.approx(hs(10.0, 10.02), rel=1e-5)


# --------------------------------------------------------------------------- trades


def test_bucket_assignment_of_trades():
    q = quotes([(ns(9, 30), 10.00, 10.02)])
    t = trades(
        [
            (ns(9, 34, 59.999), 10.01, 100),
            (ns(9, 35), 10.01, 200),
            (ns(15, 59, 59.9), 10.01, 300),
            (ns(16, 0), 10.01, 400),  # at the close: outside the session
            (ns(9, 29, 59.9), 10.01, 500),  # before the open
        ]
    )
    df = run(q, t)
    assert row(df, 0)["volume"] == 100
    assert row(df, 1)["volume"] == 200
    assert row(df, 77)["volume"] == 300
    assert row(df, -1)["volume"] == 600
    assert row(df, -1)["n_trades"] == 3


def test_effective_spread_uses_the_quote_in_force_before_the_trade():
    q = quotes(
        [
            (ns(9, 30), 10.00, 10.02),
            (ns(9, 31), 10.10, 10.12),  # new quote at the trade's own timestamp
        ]
    )
    t = trades([(ns(9, 31), 10.02, 100)])
    b0 = row(run(q, t), 0)
    # with the 1 ms lag the 09:30 quote (mid 10.01) is in force
    assert b0["eff_hs_bps"] == pytest.approx(0.01 / 10.01 * 1e4, rel=1e-5)
    # at the trade's own timestamp the new quote (mid 10.11) is matched
    assert b0["eff_hs_bps_lag0"] == pytest.approx(0.09 / 10.11 * 1e4, rel=1e-5)


def test_effective_spread_is_volume_weighted_and_excludes_trf_and_auctions():
    q = quotes([(ns(9, 30), 10.00, 10.02)])
    t = trades(
        [
            (ns(9, 31), 10.02, 100),  # at the ask: 0.01 / 10.01
            (ns(9, 32), 10.01, 300),  # at the mid: 0
            (ns(9, 33), 10.00, 1000, TF.TRF_EXCHANGE),  # TRF: volume only
            (ns(9, 34), 10.05, 500, 12, "8"),  # closing-auction condition: not continuous
        ]
    )
    b0 = row(run(q, t), 0)
    assert b0["eff_hs_bps"] == pytest.approx(100 * (0.01 / 10.01 * 1e4) / 400, rel=1e-5)
    assert b0["eff_volume"] == 400
    assert b0["volume"] == 1400
    assert b0["n_trades"] == 3


def test_effective_spread_skips_trades_against_crossed_or_missing_quotes():
    q = quotes([(ns(9, 31), 10.03, 10.01), (ns(9, 33), 10.00, 10.02)])
    t = trades([(ns(9, 30, 30), 10.0, 100), (ns(9, 32), 10.0, 100), (ns(9, 34), 10.02, 100)])
    b0 = row(run(q, t), 0)
    assert b0["eff_volume"] == 100
    assert b0["eff_hs_bps"] == pytest.approx(0.01 / 10.01 * 1e4, rel=1e-5)
    assert b0["volume"] == 300


def test_several_securities_are_kept_apart():
    q = pl.concat(
        [quotes([(ns(9, 30), 10.0, 10.02)], "A@1"), quotes([(ns(9, 30), 50.0, 50.5)], "B@1")]
    )
    t = pl.concat(
        [trades([(ns(9, 31), 10.02, 100)], "A@1"), trades([(ns(9, 31), 50.5, 10)], "B@1")]
    )
    df = run(q, t)
    assert row(df, 0, "A@1")["quoted_hs_bps"] == pytest.approx(hs(10.0, 10.02), rel=1e-5)
    assert row(df, 0, "B@1")["quoted_hs_bps"] == pytest.approx(hs(50.0, 50.5), rel=1e-5)
    assert row(df, 0, "B@1")["volume"] == 10


# --------------------------------------------------------------------------- streaming


QHEAD = (
    "ticker,ask_exchange,ask_price,ask_size,bid_exchange,bid_price,bid_size,conditions,"
    "indicators,participant_timestamp,sequence_number,sip_timestamp,tape,trf_timestamp"
)
THEAD = (
    "ticker,conditions,correction,exchange,id,participant_timestamp,price,sequence_number,"
    "sip_timestamp,size,tape,trf_id,trf_timestamp"
)


def qline(tk: str, ts: int, bid: float, ask: float, cond: str = "1") -> str:
    return f'{tk},12,{ask},100,11,{bid},200,"{cond}",,{ts},1,{ts},3,'


def gz(lines: list[str]) -> io.BytesIO:
    return io.BytesIO(gzip.compress(("\n".join(lines) + "\n").encode()))


def test_reduce_day_streams_trades_then_quotes():
    q = gz(
        [
            QHEAD,
            qline("AAA", ns(9, 30), 10.0, 10.02),
            qline("BBB", ns(9, 30), 20.0, 20.1),
            qline("BBB", ns(9, 40), 20.0, 20.02),
            qline("BBB", ns(9, 50), 20.0, 20.5, "1,3"),  # slow ask: not valid
            qline("CCC", ns(9, 30), 5.0, 5.01),  # out of scope
        ]
    )
    t = gz(
        [
            THEAD,  # not in the quotes file's ticker order
            f"BBB,,0,12,1,{ns(9, 31)},20.1,1,{ns(9, 31)},50,3,,",
            f"BBB,,0,4,1,{ns(9, 32)},20.05,1,{ns(9, 32)},70,3,,",
            f"AAB,,0,12,1,{ns(9, 31)},1.0,1,{ns(9, 31)},100,3,,",  # out of scope
            f"AAA,,0,12,1,{ns(9, 31)},10.02,1,{ns(9, 31)},100,3,,",
            f"AAA,,0,12,1,{ns(16, 1)},10.02,1,{ns(16, 1)},100,3,,",  # after the close
        ]
    )
    allowed = pl.DataFrame(
        {"ticker": ["AAA", "BBB"], "security_id": ["A@1", "B@1"], "is_etf": [False, True]}
    )
    res = Q.reduce_day(q, t, D, allowed, RULES, flush_rows=1)
    df = res.frame
    assert df is not None and df.schema == pl.Schema(Q.SPREAD_SCHEMA)
    a, b = row(df, 0, "A@1"), row(df, 0, "B@1")
    assert a["ticker"] == "AAA" and not a["is_etf"] and b["is_etf"]
    assert a["eff_hs_bps"] == pytest.approx(0.01 / 10.01 * 1e4, rel=1e-5)
    assert b["volume"] == 120 and b["eff_volume"] == 50
    assert row(df, 1, "B@1")["quoted_hs_bps"] == pytest.approx(hs(20.0, 20.1), rel=1e-5)
    assert row(df, 2, "B@1")["quoted_hs_bps"] == pytest.approx(hs(20.0, 20.02), rel=1e-5)
    assert df["session_date"].unique().to_list() == [D]
    assert res.q.scope == 4
    assert res.t.scope == 3 and res.t.rows == 5
    assert res.bad == {"1,3": 1}


def test_ungrouped_quotes_raise():
    q = gz([QHEAD, *(qline(x, ns(9, 30), 1, 2) for x in ("BBB", "AAA", "BBB"))])
    t = gz([THEAD])
    allowed = pl.DataFrame({"ticker": ["AAA", "BBB"], "security_id": ["A@1", "B@1"]})
    with pytest.raises(Q.NotGroupedError):
        Q.reduce_day(q, t, D, allowed, RULES)


# --------------------------------------------------------------------------- sample


def test_sample_sessions():
    days = pl.date_range(date(2012, 1, 1), date(2013, 12, 31), eager=True).to_list()
    sessions = [d for d in days if d.weekday() < 5]
    a = Q.sample_sessions(sessions, years=(2012, 2013))
    b = Q.sample_sessions(sessions, years=(2012, 2013))
    assert a == b and len(a) == 24
    assert [(d.year, d.month) for d in a] == [(y, m) for y in (2012, 2013) for m in range(1, 13)]
    early = Q.M.early_closes(2012, 2013)
    assert not set(a) & early


def test_holdout_is_refused():
    assert Q.sample_sessions([date(2023, 3, 1)], years=(2023,)) == [date(2023, 3, 1)]
    with pytest.raises(PermissionError):
        Q.sample_sessions([date(2024, 3, 1)], years=(2024,))
    allowed = pl.DataFrame({"ticker": ["AAA"], "security_id": ["A@1"]})
    with pytest.raises(PermissionError):
        Q.reduce_day(gz([QHEAD]), gz([THEAD]), date(2024, 3, 1), allowed, RULES)


def test_only_a_file_that_may_still_come_is_asked_for_again(tmp_path, monkeypatch):
    d = date(2019, 3, 8)
    w = pl.DataFrame({"security_id": ["A@1"], "ticker": ["AAA"], "start": [d], "end": [d]})
    plan = Q.Plan(w, [d], set(), {d: {"A@1"}}, RULES)
    calls = []

    def absent(s3, day, allowed, rules):
        calls.append(day)
        return Q.DayResult(day, None)

    monkeypatch.setattr(Q, "load_plan", lambda days: plan)
    monkeypatch.setattr(Q, "process_day", absent)
    Q.run([d], workers=1, root=tmp_path, s3=object())
    Q.run([d], workers=1, root=tmp_path, s3=object())
    assert len(calls) == 1  # asked years after the session: it will not come
    rec = Q.read_manifest(tmp_path).row(0, named=True)
    rec["fetched_at"] = datetime(2019, 3, 9, tzinfo=UTC)
    Q._write_manifest({d: rec}, tmp_path)
    Q.run([d], workers=1, root=tmp_path, s3=object())
    assert len(calls) == 2
