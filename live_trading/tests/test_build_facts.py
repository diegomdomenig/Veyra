"""The nightly tables of the event trades, and what the session makes of them. No request is made; names are invented."""

import json
from datetime import UTC, date, datetime, timedelta
from math import nan
from types import SimpleNamespace

import polars as pl
import pytest
from veyra_live import build_facts as B
from veyra_live import facts_pinned as P
from veyra_live import facts_tables as T

DAY = date(2026, 3, 11)


@pytest.fixture(autouse=True)
def folder(monkeypatch, tmp_path):
    monkeypatch.setattr(T, "FOLDER", tmp_path / "facts")
    monkeypatch.setattr(P, "HERE", tmp_path / "pinned")
    monkeypatch.setattr(B.N, "MARKET", tmp_path / "market")
    monkeypatch.setattr(B.N, "NORMS", tmp_path / "norms")
    monkeypatch.setattr(B, "ROOT", tmp_path)
    monkeypatch.setattr(B, "PAUSE", 0.0)


def put(part, x):
    f = T.path(part, DAY)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(x)) if part == "papers" else x.write_parquet(f)


# --------------------------------------------------------------------------- the loader


def test_all_parts():
    P.HERE.mkdir()
    x = {"security_id": ["A"], "s10": [0.001], "paper": [True], "tape": [False], "lean": [nan]}
    pl.DataFrame(x).write_parquet(P.HERE / f"{DAY}.parquet")
    put("brokers", pl.DataFrame({"security_id": ["A", "A", "B"], "broker": ["oak", "elm", "oak"]}))
    put("paid", pl.DataFrame([("A", date(2026, 1, 5), 0.5)], schema=T.PAID, orient="row"))
    put("papers", {"lacks": ""})
    t = T.load(DAY)
    assert t.pins["A"].why == "paper" and t.brokers == {"A": {"oak", "elm"}, "B": {"oak"}}
    assert t.paid == [("A", date(2026, 1, 5), 0.5)] and t.papers and t.remarks == ()


def test_what_is_missing_costs_only_its_trade():
    put("brokers", pl.DataFrame({"security_id": ["A"], "broker": ["oak"]}))
    put("papers", {"lacks": "300 companies not read"})
    t = T.load(DAY)
    assert t.pins is None and t.paid is None and t.papers is False and t.brokers
    assert [r.split(":")[0] for r in t.remarks] == [
        "no UD-03", "EV34 goes by the amounts in the headline alone", "no LW-01 and no FI-13"]  # fmt: skip
    assert "300 companies not read" in t.remarks[-1] and T.load(date(2026, 3, 12)).brokers is None


def test_a_broken_file_is_a_remark():
    T.path("paid", DAY).parent.mkdir(parents=True)
    T.path("paid", DAY).write_bytes(b"cut")
    assert T.load(DAY).paid is None and len(T.load(DAY).remarks) == 4


# --------------------------------------------------------------------------- the build

DAYS = [DAY - timedelta(days=k) for k in range(300, 0, -1)]


def night(dividends=(), of=DAY, ciks=("0000000001",)):
    """Two names, "A" (ticker AAA) and "B" (BBB), with a bar a day."""
    paid = {(i, d): usd for i, d, usd in dividends}
    bars = [(i, 2 * i + i, d, paid.get((i, d), 0.0)) for i in "AB" for d in DAYS]
    schema = {"security_id": pl.String, "ticker": pl.String, "date": pl.Date, "dividend": pl.Float64}
    B.N._write(pl.DataFrame(bars, schema=schema, orient="row"), B.N.MARKET / "clean.parquet", {"session": str(of)})
    names = {"security_id": ["A", "B", "SPY"], "ticker": ["AAA", "BBB", "SPY"], "rank": [0, 1, -1], "dps": [0.0, 0.3, 1.0],
             "ciks": [list(ciks), [], []]}  # fmt: skip
    B.N._write(pl.DataFrame(names), B.N.norms_path(DAY))
    return B.Night(DAY)


def test_bars_of_another_session():
    with pytest.raises(ValueError, match="build the norms"):
        night(of=date(2026, 3, 10))


def test_a_part_that_fails_leaves_the_others(monkeypatch):
    def bad(_):
        raise ConnectionError("no answer")

    monkeypatch.setattr(B, "PARTS", {"pins": bad, "paid": lambda _: "3 rows"})
    said, good = B.build(SimpleNamespace(session=DAY))
    assert not good and "FAILED: ConnectionError: no answer" in said["pins"] and said["paid"].startswith("3 rows")


def test_last_dividends():
    folder = B.ROOT / "data" / "clean" / "bars" / "2024"
    folder.mkdir(parents=True)
    old = [("A", date(2024, 2, 1), 0.1), ("A", date(2024, 5, 1), 0.2), ("Z", date(2024, 5, 1), 9.0)]
    pl.DataFrame(old, schema=["security_id", "date", "dividend"], orient="row").write_parquet(folder / "part-1.parquet")
    night([("A", DAYS[0], 7.0), ("A", DAYS[5], 0.25), ("A", DAYS[90], 0.26)]).paid()
    assert T.load(DAY).paid == [  # the last one before the bars, those in them, and what goes ex today
        ("A", date(2024, 5, 1), 0.2), ("A", DAYS[5], 0.25), ("A", DAYS[90], 0.26), ("B", DAY, 0.3)]  # fmt: skip


def told(monkeypatch, old, new=()):
    """``old``: research's (security, New York time, broker); ``new``: Massive's (time, tickers, broker)."""
    B.N._write(pl.DataFrame(old, schema=["security_id", "ny", "broker"], orient="row"), file := B.ROOT / "ratings.parquet")
    monkeypatch.setattr(B.L, "RATINGS", file)
    monkeypatch.setattr(B.L, "BASE", B.ROOT)
    end = datetime(2026, 3, 1, tzinfo=UTC)
    B.N._write(pl.DataFrame({"published": [end]}), B.ROOT / "clean" / "benzinga" / "news_tickers.parquet")
    asked = []

    def articles(after, until):
        asked.append((after, until))
        return pl.DataFrame(new, schema={"published": pl.Datetime("us", "UTC"), "tickers": pl.List(pl.String), "broker": pl.String},
                            orient="row")  # fmt: skip

    monkeypatch.setattr(B.L, "new_articles", articles)
    spans = [("AAA", "B", date(2020, 1, 1), date(2026, 3, 4)), ("AAA", "A", date(2026, 3, 5), date.max)]
    monkeypatch.setattr(B.L, "tickers", lambda _: pl.DataFrame(spans, orient="row", schema=[
        "ticker", "security_id", "start_date", "end_date"]))  # fmt: skip
    night().brokers()
    return asked, T.load(DAY).brokers


def test_the_year_of_a_broker(monkeypatch):
    first = datetime.combine(DAYS[-253], B.clock(16))  # the close 252 sessions before the last one
    last = datetime.combine(DAYS[-1], B.clock(16))
    second = timedelta(seconds=1)
    asked, got = told(monkeypatch, [
        ("A", first - 60 * second, "early"), ("A", first - 59 * second, "oak"), ("A", last - 60 * second, "elm"),
        ("A", last - 59 * second, "late"), ("A", last - 60 * second, ""), ("Z", last - 60 * second, "ash")])  # fmt: skip
    assert got == {"A": {"oak", "elm"}} and asked == [(datetime(2026, 3, 1, tzinfo=UTC), last.replace(tzinfo=B.NY))]


def test_new_articles_go_by_the_ticker_of_their_day(monkeypatch):
    new = [(datetime(2026, 3, 4, 15, tzinfo=UTC), ["AAA"], "oak"), (datetime(2026, 3, 5, 15, tzinfo=UTC), ["AAA"], "elm"),
           (datetime(2026, 3, 5, 15, tzinfo=UTC), ["AAA", "BBB"], ""), (datetime(2026, 3, 5, 15, tzinfo=UTC), ["NEW"], "ash")]  # fmt: skip
    _, got = told(monkeypatch, [("A", datetime(2026, 2, 2, 9), "fir")], new)
    assert got == {"A": {"fir", "elm"}, "B": {"oak"}}


class Store:
    """``FilingFacts`` with so many unread, of which each poll reads ten; ``stuck`` never come."""

    left, stuck, failed, reports_there = 25, 0, [], 250

    def __init__(self, ciks, at_once):
        self.unread_now, self.polls = self.left, 0
        Store.last = self

    def catch_up(self, again):
        return self.failed

    def wanted(self):
        return self.unread_now

    def poll(self, budget):
        self.polls += 1
        self.unread_now = max(self.stuck, self.unread_now - 10)

    def releases(self):
        return [None] * 100

    def reports(self):
        return [SimpleNamespace(c=0.1)] * self.reports_there + [SimpleNamespace(c=None)]

    def close(self):
        pass


@pytest.mark.parametrize(("change", "polls", "lacks"), [
    ({}, 3, ""), ({"stuck": 2}, 4, ""), ({"stuck": 12}, 3, "12 filings are not read"),
    ({"failed": ["0000000001"]}, 3, "1 of 1 companies"), ({"reports_there": 249}, 3, "only 249 reports")])  # fmt: skip
def test_the_papers(monkeypatch, change, polls, lacks):
    monkeypatch.setattr(B, "FilingFacts", type("S", (Store,), change))
    if lacks:
        with pytest.raises(ValueError, match=lacks):
            night().papers()
    else:
        night().papers()
    assert Store.last.polls == polls and T.load(DAY).papers is not bool(lacks)
    assert not lacks or lacks in T.load(DAY).remarks[-1]
