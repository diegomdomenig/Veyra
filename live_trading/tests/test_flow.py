"""The table of private investors and the threshold list: how they are made out of single trades and a web page, and what the
session makes of them. No request is made; names are invented."""

import gzip
import io
import json
from datetime import date, datetime, timedelta

import httpx
import polars as pl
import pytest
from veyra_live import build_flow as B
from veyra_live import flow as F
from veyra_live.settings import NY

DAY = date(2026, 3, 11)
OPEN = int(datetime(2026, 3, 10, 9, 30, tzinfo=NY).timestamp()) * 10**9
NAMES = pl.DataFrame({"security_id": ["A", "B"], "ticker": ["AA", "BB"], "rank": [0, 1]})
RULES = {0: (True, True, True), 1: (False, False, False)}


@pytest.fixture(autouse=True)
def folder(monkeypatch, tmp_path):
    monkeypatch.setattr(F, "FOLDER", tmp_path / "flow")
    monkeypatch.setattr(B.N, "NORMS", tmp_path / "norms")
    monkeypatch.setattr(B, "tickers", lambda names: names.select(
        "ticker", "security_id", start_date=pl.lit(date(2020, 1, 1)), end_date=pl.lit(date.max)))  # fmt: skip
    monkeypatch.setattr(B, "memory", lambda: 99.0)


# --------------------------------------------------------------------------- the loader


def put(session=DAY, of=None):
    f = F.path("share", session)
    B.N._write(pl.DataFrame({"security_id": ["A"], "share": [0.25]}), f, {"session": str(of or session)})
    f = F.path("listed", session)
    f.parent.mkdir(parents=True)
    f.write_text(json.dumps({"session": str(of or session), "listed": ["B"]}))


def test_both_parts():
    put()
    assert F.load(DAY) == F.Flow({"A": 0.25}, frozenset("B"), ())


def test_what_is_missing_is_none_and_said():
    x = F.load(DAY)
    assert x.share is None and x.listed is None
    assert x.remarks == (f"no ST-02: the table of private investors for {DAY}: not built",
                         f"no LD-12, no ST-02: the threshold list for {DAY}: not built")  # fmt: skip
    F.path("share", DAY).parent.mkdir(parents=True)
    F.path("share", DAY).write_bytes(b"cut")
    assert F.load(DAY).share is None and "not built" not in F.load(DAY).remarks[0]


def test_a_table_of_another_session_does_not_count():
    put(of=date(2026, 3, 10))
    x = F.load(DAY)
    assert x.share is None and x.listed is None and "2026-03-10" in x.remarks[0]


# --------------------------------------------------------------------------- a day of trades


def trade(ticker, seconds, price, size, exchange=4, codes="", seq=0):
    return f"{ticker},{codes},0,{exchange},{seq},{OPEN + round(seconds * 1e9)},{price},{size}"


class S3:
    """One day's file of single trades."""

    def __init__(self, *lines):
        head = "ticker,conditions,correction,exchange,sequence_number,sip_timestamp,price,size"
        self.body, self.asked = gzip.compress("\n".join([head, *lines, ""]).encode()), []

    def get_object(self, Key, **_):  # noqa: N803 - boto's name
        self.asked.append(Key)
        return {"ContentLength": len(self.body), "Body": io.BytesIO(self.body)}


TRADES = [
    trade("AA", -60, 10.0, 1000, 11), trade("AA", 1, 10.0, 100, 11), trade("AA", 2, 10.01, 200, 11),
    trade("AA", 3, 10.0199, 300), trade("AA", 4, 10.0101, 50), trade("AA", 5, 10.0, 70, codes="1"),
    trade("AA", 23_401, 9.0, 1000, 11),
    trade("BB", 1, 20.0, 10, 11), trade("BB", 2, 20.01, 10, 11), trade("XX", 1, 5.0, 10, 11),
]  # fmt: skip


def test_a_day_out_of_single_trades():
    x = B.day(date(2026, 3, 10), NAMES, B.tickers(NAMES), s3 := S3(*TRADES), RULES)
    a, b = x.sort("security_id").iter_rows(named=True)
    # bought at 10.01 and, by a private investor, at 10.0199; sold by one at 10.0101; before and after hours does not count
    assert (a["n_trades"], a["retail"], a["buy_vol"], a["sell_vol"]) == (4, 2, 500, 50)
    assert (a["retail_buy_vol"], a["retail_sell_vol"], b["n_trades"], b["retail"]) == (300, 50, 2, 0)
    B.day(date(2026, 3, 10), NAMES, B.tickers(NAMES), s3, RULES)
    assert len(s3.asked) == 1  # it is kept


def test_a_day_that_is_not_whole_is_not_kept():
    s3 = S3(*(t for t in TRADES if t[:2] != "BB"))
    for _ in range(2):
        with pytest.raises(ValueError, match="only 50%"):
            B.day(date(2026, 3, 10), NAMES, B.tickers(NAMES), s3, RULES)


def test_memory_is_left_free(monkeypatch):
    monkeypatch.setattr(B, "memory", lambda: 5.9)
    with pytest.raises(MemoryError):
        B.day(date(2026, 3, 10), NAMES, B.tickers(NAMES), None, RULES)


# --------------------------------------------------------------------------- the shares


def past(n=60, **kw):
    """``n`` sessions of two names before ``DAY``: 100 trades a day, 50 of private investors, who had a quarter of the volume."""
    days = B.sessions(DAY)[-n:]
    row = {"n_trades": 100.0, "retail": 50.0, "buy_vol": 60.0, "sell_vol": 40.0, "retail_buy_vol": 20.0, "retail_sell_vol": 5.0} | kw
    return pl.DataFrame([{"security_id": i, "session_date": d} | row for i in "AB" for d in days])


def test_the_share_of_twenty_sessions():
    days, x = B.sessions(DAY)[-20:], past()
    old = pl.col("session_date") < days[0]
    x = x.with_columns(pl.when(old).then(1e6).otherwise("buy_vol").alias("buy_vol"))
    assert dict(B.shares(DAY, days, x, x).iter_rows()) == {"A": 0.25, "B": 0.25}


def test_marks_that_cannot_be_trusted():
    days, x = B.sessions(DAY)[-20:], past()
    assert B.shares(DAY, days, past(59), x).is_empty()  # too short a history
    assert B.shares(DAY, days, past(retail=39.0), x).is_empty()  # too few trades a day
    fell = pl.when((pl.col("session_date") >= days[0]) & (pl.col("security_id") == "A")).then(15.0).otherwise(50.0)
    assert B.shares(DAY, days, x.with_columns(retail=fell), x)["security_id"].to_list() == ["B"]
    long = past(90)
    gone = long.filter((pl.col("security_id") == "B") | (pl.col("session_date") < days[-5]))
    assert B.shares(DAY, days, long, x).height == 2 and B.shares(DAY, days, gone, x)["security_id"].to_list() == ["B"]  # A has not traded for a week
    # of the session itself nothing is known yet
    now = past().with_columns(session_date=pl.lit(DAY), retail=pl.lit(0.0)).unique()
    assert B.shares(DAY, days, pl.concat([x, now]), x).height == 2


@pytest.fixture
def research(monkeypatch):
    """Its tables end three sessions before ``DAY``."""
    x = past(80)
    last = B.sessions(DAY)[-4]
    x = x.filter(pl.col("session_date") <= last)
    monkeypatch.setattr(B, "reach", lambda s: last)
    monkeypatch.setattr(B, "counts", lambda a, z, ids: x.select(*B.KEY, "n_trades", "retail"))
    monkeypatch.setattr(B, "_parts", lambda root, a, z: x.lazy())
    monkeypatch.setattr(B, "volumes", lambda a, z: x.filter(pl.col("session_date") >= a).select(*B.KEY, *B.VOLUMES))
    monkeypatch.setattr(B.flat, "s3_client", lambda n: None)
    monkeypatch.setattr(B.T, "load_conditions", lambda: None)
    monkeypatch.setattr(B.TF, "condition_rules", lambda t: RULES)
    return x


def test_the_days_after_researchs_last(research, monkeypatch):
    asked = []

    def day(d, names, scope, s3, rules):
        asked.append(d)
        return past(1).with_columns(session_date=pl.lit(d), retail_buy_vol=pl.lit(95.0)).select(list(B.SCHEMA))

    monkeypatch.setattr(B, "day", day)
    days = B.sessions(DAY)
    assert "3 of our own" in B.share(DAY, NAMES, days) and asked == days[-3:]
    assert F._share(DAY) == {i: pytest.approx((17 * 25 + 3 * 100) / 2000) for i in "AB"}


def test_a_day_that_is_not_there_makes_no_table(research, monkeypatch):
    def day(d, *_):
        raise B.NotThere("not yet")

    monkeypatch.setattr(B, "day", day)
    with pytest.raises(B.NotThere):
        B.share(DAY, NAMES, B.sessions(DAY))
    assert not F.path("share", DAY).exists()


def test_the_program_waits_for_the_file(monkeypatch):
    B.N._write(NAMES, B.N.norms_path(DAY))
    slept, tries = [], []

    def share(session, names, days):
        tries.append(days[-1])
        if len(tries) < 3:
            raise B.NotThere("not yet")
        return "well"

    def listed(*_):
        raise OSError("no net")

    monkeypatch.setattr(B, "share", share)
    monkeypatch.setattr(B, "listed", listed)
    monkeypatch.setattr(B.time, "sleep", slept.append)
    soon = datetime.now(NY) + timedelta(minutes=5)
    said, good = B.build(DAY, soon)
    assert said == {"listed": "FAILED: OSError: no net", "share": "well"} and not good
    assert slept == [B.AGAIN] * 2 and tries[0] == date(2026, 3, 10)
    tries.clear()
    assert B.build(DAY, soon - timedelta(hours=1))[0]["share"] == "FAILED: not yet" and len(tries) == 1


def test_a_part_that_waits_keeps_no_other_waiting(monkeypatch):
    B.N._write(NAMES, B.N.norms_path(DAY))
    done = []

    def listed(*_):
        done.append("listed")
        if done.count("listed") < 3:
            raise B.NotThere("not yet")
        return "late"

    monkeypatch.setattr(B, "listed", listed)
    monkeypatch.setattr(B, "share", lambda *_: done.append("share") or "well")
    monkeypatch.setattr(B.time, "sleep", lambda _: done.append("sleep"))
    said, good = B.build(DAY, datetime.now(NY) + timedelta(minutes=5))
    assert said == {"listed": "late", "share": "well"} and good
    assert done == ["listed", "share", "sleep", "listed", "sleep", "listed"]


def test_a_closure_nobody_planned_is_no_session():
    assert date(2026, 3, 10) in B.sessions(DAY) and DAY not in B.sessions(DAY)
    f = B.N.norms_path(DAY).with_suffix(".json")
    f.parent.mkdir(parents=True)
    f.write_text(json.dumps({"closed_unplanned": ["2026-03-10"]}))
    assert B.sessions(DAY)[-1] == date(2026, 3, 9)


# --------------------------------------------------------------------------- the threshold list


def page(*symbols):
    head = "Symbol|Security Name|Market Category|Reg SHO Threshold Flag|Rule 3210|Filler"
    return "\r\n".join([head, *(f"{s}|Name|Q|Y|N|" for s in symbols), "20260310230000"])


def listed(answer):
    asked = []

    def handle(r):
        asked.append(r)
        return answer

    return B.listed(DAY, NAMES, B.sessions(DAY), httpx.MockTransport(handle)), asked


def test_the_threshold_list_of_the_day_before():
    said, (r,) = listed(httpx.Response(200, text=page("BB", "ZZZZ")))
    assert F._listed(DAY) == {"B"} and said == "2 securities, 1 of them ours"
    assert r.url.path.endswith("nasdaqth20260310.txt") and "veyra" not in r.headers["User-Agent"].lower()


def test_no_threshold_list_is_not_an_empty_one():
    with pytest.raises(B.NotThere):
        listed(httpx.Response(302))
    with pytest.raises(ValueError, match="empty"):
        listed(httpx.Response(200, text=page()))
    assert not F.path("listed", DAY).exists()
