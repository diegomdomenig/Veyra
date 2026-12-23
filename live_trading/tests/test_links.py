"""The links of a session: reading them (``links.py``) and making them (``build_links.py``), without research's tables."""

import gzip
import json
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import httpx
import numpy as np
import polars as pl
import pytest
from veyra_live import build_links as B
from veyra_live import links as L

DAY = date(2026, 12, 24)


@pytest.fixture(autouse=True)
def no_two_lines_of_one_company(monkeypatch):
    monkeypatch.setattr(B.common, "company_pairs", lambda ids=None: pl.DataFrame(schema={"a": pl.String, "b": pl.String}))


def write(folder: Path, day: date = DAY, rows=None, failed=(), **last) -> None:
    lists = {k: {"last": str(last.get(k, DAY + timedelta(days=60)))} for k in L.KINDS if last.get(k, 1)}
    rows = rows or [("A", "B", 0.5, True, ["text", "corr"]), ("A", "C", 0.4, False, ["news", "corr"]), ("A", "D", 0.3, True, ["text"])]
    x = pl.DataFrame(rows, orient="row", schema={"src": pl.String, "dst": pl.String, "beta": pl.Float32, "text": pl.Boolean,
                                                 "kinds": pl.List(pl.String)})  # fmt: skip
    folder.mkdir(exist_ok=True)
    x.write_parquet(L.path(day, folder), metadata={"session": str(day), "lists": json.dumps(lists), "failed": json.dumps(failed)})


def peers(x) -> dict:
    return {k: [q.peer for q in v] for k, v in x.items()}


# ---- reading


def test_load_gives_peers_by_text_and_pairs_in_two_lists(tmp_path):
    write(tmp_path)
    x = L.load(DAY, tmp_path)
    assert peers(x.text) == {"A": ["B", "D"]} and peers(x.both) == {"A": ["B", "C"]}
    assert x.session == DAY and x.alerts == () and x.text["A"][0].beta == 0.5


def test_an_expired_list_does_not_count_and_says_so(tmp_path):
    write(tmp_path, text=DAY - timedelta(days=1))
    x = L.load(DAY, tmp_path)
    assert not x.text and peers(x.both) == {"A": ["C"]}
    assert len(x.alerts) == 1 and "no LL25, no LL21" in x.alerts[0]
    write(tmp_path, text=DAY)  # its last session
    assert L.load(DAY, tmp_path).text


def test_a_list_that_was_never_there_does_not_count(tmp_path):
    write(tmp_path, corr=None)
    x = L.load(DAY, tmp_path)
    assert not x.both and x.text and "(corr) is not there" in x.alerts[0]


def test_alert_ten_days_before_a_list_expires(tmp_path):
    write(tmp_path, owners=DAY + timedelta(days=10), cover=DAY + timedelta(days=11))
    x = L.load(DAY, tmp_path)
    assert len(x.alerts) == 1 and "(owners) expires after 2027-01-03" in x.alerts[0]


def test_fewer_than_two_lists_is_no_l04(tmp_path):
    gone = {k: DAY - timedelta(days=1) for k in L.KINDS if k != "text"}
    write(tmp_path, **gone)
    x = L.load(DAY, tmp_path)
    assert not x.both and x.text and "no L-04" in x.alerts[-1]


def test_what_the_build_could_not_do_is_an_alert(tmp_path):
    write(tmp_path, failed=["the list 'cover' was not made"])
    assert L.load(DAY, tmp_path).alerts == ("the list 'cover' was not made",)


def test_an_older_file_for_a_few_days_then_none(tmp_path):
    write(tmp_path, DAY - timedelta(days=L.OLD))
    x = L.load(DAY, tmp_path)
    assert x.text and x.session == DAY and "were not made" in x.alerts[0]
    with pytest.raises(L.NoLinks):
        L.load(DAY + timedelta(days=1), tmp_path)


def test_a_broken_file_or_one_of_another_day_is_passed_over(tmp_path):
    write(tmp_path, DAY - timedelta(days=1))
    L.path(DAY, tmp_path).write_bytes(b"half a file")
    x = L.load(DAY, tmp_path)
    assert x.text and "cannot be read" in x.alerts[0]
    L.path(DAY - timedelta(days=1), tmp_path).replace(L.path(DAY, tmp_path))
    with pytest.raises(L.NoLinks, match="holds the links of"):
        L.load(DAY, tmp_path)


def test_reading_does_not_need_veyra():
    code = "import sys, veyra_live.links, veyra_live.decide_peers; sys.exit('veyra' in sys.modules)"
    assert subprocess.run([sys.executable, "-c", code], cwd=Path(L.__file__).parents[1]).returncode == 0


# ---- which links hold on a session

NEW_YEAR = date(2026, 1, 1)


def table(*rows, period=None, known=date(2025, 12, 1)) -> pl.DataFrame:
    x = pl.DataFrame(rows, orient="row", schema={"src_id": pl.String, "dst_id": pl.String, "weight": pl.Float64})
    return x.with_columns(period=pl.lit(period or known - timedelta(days=1)), known=pl.lit(known))


def world(n=30, **edges) -> B.Lists:
    days = B._sessions(date(2025, 1, 2), date(2026, 3, 31))
    ids = [f"N{k:02}" for k in range(n)]
    members = {date(2025, 11, 28): frozenset(ids), date(2025, 12, 31): frozenset(ids[1:])}
    resid = np.random.default_rng(1).normal(0, 0.02, (len(days), n)).astype(np.float32)
    none = table().clear()
    tables = {k: none for k in ("tenk", "news_bz", "own13f", "customer", "cover", "tech")} | edges
    return B.Lists(days, "tenk", tables, members, np.array(days, "datetime64[D]"), resid, ids)


def test_lists_are_looked_at_every_fifth_session_as_of_the_one_before():
    x = world()
    year = [d for d in x.days if d >= NEW_YEAR]
    assert [x.looks(d) for d in year[:6]] == [(date(2025, 12, 31), year[0])] * 5 + [(year[4], year[0])]
    assert x.looks(year[20])[1] == year[0] and x.looks(year[21])[1] == year[21]


def test_a_new_list_counts_from_the_next_look_and_an_old_one_until_it_is_too_old():
    x = world(tenk=pl.concat([table(("N01", "N02", 1.0)), table(("N01", "N03", 1.0), known=date(2026, 1, 2))]))
    year = [d for d in x.days if d >= NEW_YEAR]

    def text(d):
        return x.pairs(d).filter("text")["dst"].to_list()

    assert text(year[4]) == ["N02"] and text(year[5]) == ["N03"]
    last = x.last("text", year[5], [d for d in x.days if d >= year[5]])
    assert text(last) == ["N03"] and text(x.days[x.days.index(last) + 1]) == []


def test_members_of_the_day_the_ten_nearest_by_text_and_the_fifteen_of_a_list():
    near = [("N01", f"N{k:02}", 1.0 - k / 100) for k in range(30) if k != 1]
    x = world(tenk=table(*near), news_bz=table(*near))
    rows = x.rows(x.days[-60]).filter(pl.col("src") == "N01")
    day = x.days[-60]
    assert x.looks(day)[0] <= date(2025, 12, 31) or "N00" not in rows["dst"].to_list()
    assert rows.filter("text").height == 10
    assert rows.filter(pl.col("kinds").list.contains("news")).height == 15


def test_suppliers_are_the_customers_the_other_way_round():
    x = world(customer=table(("N01", "N02", 0.2)), news_bz=table(("N02", "N01", 1.0)))
    day = next(d for d in x.days if d >= NEW_YEAR)
    rows = {(a, b): k for a, b, k in x.rows(day).select("src", "dst", "kinds").iter_rows()}
    assert {"news", "supplier"} <= set(rows["N02", "N01"])


def test_cover_and_patents_are_dropped_when_no_new_ones_came():
    x = world(cover=table(("N01", "N02", 1.0), known=date(2026, 1, 1)), tech=table(("N01", "N02", 1.0), known=date(2026, 1, 1)))
    assert x.known("cover", date(2026, 2, 15)) and not x.known("cover", date(2026, 2, 16))
    assert x.last("cover", date(2026, 2, 1), []) == date(2026, 2, 15)
    assert x.known("tech", date(2026, 4, 16)) and not x.known("tech", date(2026, 4, 17))


def test_slopes_need_thirty_sessions():
    r = np.random.default_rng(0).normal(size=(60, 3)).astype(np.float32)
    r[:, 1] = 2 * r[:, 0]
    r[30:, 2] = np.nan
    both = B.slopes(r, np.array([1, 0, 2]), np.array([0, 1, 0]))
    assert both[:2] == pytest.approx([2.0, 0.5]) and np.isfinite(both[2])
    r[29, 2] = np.nan
    assert np.isnan(B.slopes(r, np.array([2]), np.array([0]))[0])


# ---- making the month's lists


@pytest.fixture
def home(tmp_path, monkeypatch):
    """Our folder, and research's, which has the annual reports filed until 16 December."""
    monkeypatch.setattr(B, "LINKS", tmp_path / "links")
    monkeypatch.setattr(B, "BASE", tmp_path / "data")
    f = tmp_path / "data/clean/sec/text/split_status/year=2026/10-K.parquet"
    f.parent.mkdir(parents=True)
    pl.DataFrame({"accn": ["0000000009-26-000009"], "filed": [date(2026, 12, 16)]}).write_parquet(f)
    return tmp_path / "links"


BUSINESS = "<p>" + "</p><p>".join(f"We build engines and pumps for ships of kind {k}, with gears, valves and shafts." for k in range(60)) + "</p>"
REPORT = f"""<html><body><p>PART I</p><p>Item 1. Business</p>{BUSINESS}<p>Item 1A. Risk Factors</p><p>Many things can go wrong.</p>
<p>Item 2. Properties</p><p>None.</p></body></html>"""


class Sec:
    """The SEC as ``SecClient`` sees it."""

    def __init__(self, reports):
        from veyra.sec.client import SecClient

        self.reports, self.asked, self.lost = reports, [], "none"
        self.client = SecClient(user_agent="test", max_rps=1000, max_retries=0, transport=httpx.MockTransport(self.answer))

    def answer(self, request) -> httpx.Response:
        url = str(request.url)
        self.asked.append(url)
        if url.endswith("form.gz"):
            lines = [f"{f:12}{'SOME COMPANY INC':62}{int(c):<12}{d}  edgar/data/{int(c)}/{a}.txt" for a, c, f, d in self.reports]
            return httpx.Response(200, content=gzip.compress("\n".join(["Form Type   Company Name", *lines]).encode()))
        if "submissions" in url:
            mine = [r for r in self.reports if r[1] in url]
            return httpx.Response(200, json={"filings": {"recent": {
                "accessionNumber": [r[0] for r in mine], "filingDate": [r[3] for r in mine], "form": [r[2] for r in mine],
                "reportDate": ["2026-10-31"] * len(mine), "acceptanceDateTime": [f"{r[3]}T18:00:00.000Z" for r in mine],
                "items": [""] * len(mine), "primaryDocument": ["a.htm"] * len(mine), "size": [1000] * len(mine)}}})  # fmt: skip
        return httpx.Response(404) if self.lost in url else httpx.Response(200, text=REPORT)


def test_new_annual_reports_are_read_once(home):
    reports = [("0000000001-26-000001", "0000000011", "10-K", "2026-12-18"), ("0000000002-26-000002", "0000000022", "10-K", "2026-12-18"),
               ("0000000003-26-000003", "0000000011", "10-K/A", "2026-12-18"), ("0000000004-26-000004", "0000000011", "10-K", "2027-01-05"),
               ("0000000009-26-000009", "0000000011", "10-K", "2026-12-16")]  # fmt: skip
    sec = Sec(reports)
    got = B.new_reports({"0000000011"}, date(2026, 12, 31), client=sec.client)
    assert (got["filed since"], got["new"], got["read"], got["failed"]) == ("2026-12-11", 1, 1, [])
    assert len(sec.asked) == 3
    words = pl.read_parquet(home / "words" / "2026.parquet")
    assert words["accn"].to_list() == ["0000000001-26-000001"] and words["known"].to_list() == [date(2026, 12, 18)]
    assert "engines" in words["words"][0]
    assert not list(home.rglob("*.gz")), "no document is kept"
    # the next month: only the report of a company that has joined the universe since
    got = B.new_reports({"0000000011", "0000000022"}, date(2026, 12, 31), client=Sec(reports).client)
    assert (got["new"], got["read"]) == (1, 1)
    assert pl.read_parquet(home / "reports" / "2026.parquet").height == 2


def test_more_reports_than_allowed_is_said(home):
    sec = Sec([(f"0000000001-26-00000{k}", "0000000011", "10-K", "2026-12-18") for k in range(3)])
    got = B.new_reports({"0000000011"}, date(2026, 12, 31), most=0, client=sec.client)
    assert got["read"] == 0 and "3 more than 0" in got["failed"][0] and len(sec.asked) == 1


def test_a_report_that_cannot_be_read_leaves_the_others(home):
    sec = Sec([("0000000001-26-000001", "0000000011", "10-K", "2026-12-18"), ("0000000002-26-000002", "0000000022", "10-K", "2026-12-18")])
    sec.lost = "22/"
    got = B.new_reports({"0000000011", "0000000022"}, date(2026, 12, 31), client=sec.client)
    assert (got["new"], got["read"]) == (2, 1) and "0000000002-26-000002" in got["failed"][0]


def test_an_article_is_kept_without_its_text_and_not_asked_for_twice(home, monkeypatch):
    asked = []

    def pages(path, params):
        asked.append(params)
        return [
            {"benzinga_id": 7, "published": "2026-12-20T12:00:00Z", "tickers": ["AAA"], "channels": ["analyst ratings"],
             "title": "Some Broker Maintains Example Corp at Hold"},
            {"benzinga_id": 8, "published": "2026-12-20T13:00:00Z", "tickers": ["AAA", "BBB"], "channels": ["News"], "title": "Two names"},
        ]  # fmt: skip

    monkeypatch.setattr(B.px, "pages", pages)
    utc = pl.Datetime("us", "UTC")
    a, z = (datetime.fromisoformat(f"2026-12-{d}T00:00:00+00:00") for d in (19, 21))
    for _ in range(2):
        x = B.new_articles(a, z).sort("id")
    assert len(asked) == 1 and x["published"].dtype == utc
    assert x.select("id", "tickers", "broker").rows() == [(7, ["AAA"], "somebrok"), (8, ["AAA", "BBB"], "")]


def test_month_reports_what_fails_and_makes_the_rest(home, monkeypatch):
    monkeypatch.setattr(B, "formations", lambda: {date(2026, 12, 31): frozenset("AB")})
    monkeypatch.setattr(B, "edges", lambda k: table(("A", "B", 1.0), known=date(2027, 1, 1) if k == "tech" else date(2026, 12, 1)))
    m = B.Month(date(2027, 1, 4), pl.DataFrame())
    assert m.end == date(2026, 12, 31)
    assert m.due() == {"tenk": date(2027, 1, 4), "news_bz": date(2027, 1, 4), "cover": date(2027, 1, 1), "tech": date(2027, 1, 1)}
    monkeypatch.setattr(m, "_tenk", lambda known: 1 / 0)
    for k in ("_news_bz", "_cover"):
        monkeypatch.setattr(m, k, lambda known: table(("A", "B", 1.0), known=known))
    monkeypatch.setattr(m, "_tech", lambda known: pytest.fail("it is there already"))
    notes = m.make()
    assert len(notes["failed"]) == 1 and "'tenk' of 2027-01-04" in notes["failed"][0] and not m.whole
    assert sorted(f.parent.name for f in home.rglob("*.parquet")) == ["cover", "news_bz"]


def test_no_list_is_made_with_the_members_of_the_month_before(home, monkeypatch):
    monkeypatch.setattr(B, "formations", lambda: {date(2026, 11, 30): frozenset("AB")})  # it is the evening of the 31st
    monkeypatch.setattr(B, "edges", lambda k: table(("A", "B", 1.0), known=date(2026, 12, 1)))
    m = B.Month(date(2027, 1, 4), pl.DataFrame())
    for k in ("tenk", "news_bz", "cover", "tech", "customer"):
        monkeypatch.setattr(m, f"_{k}", lambda known: pytest.fail("made too early"))
    assert "2026-12-31" in m.make()["failed"][0] and not m.whole and not [*home.rglob("*.parquet")]


def test_research_keeps_the_lists_it_has_and_ours_follow(home, monkeypatch):
    theirs = B.BASE / "theirs.parquet"
    table(("A", "B", 1.0)).write_parquet(theirs)
    monkeypatch.setitem(B.TABLES, "news_bz", theirs)
    B._put("news_bz", date(2025, 12, 1), table(("A", "X", 1.0)))
    B._put("news_bz", date(2026, 1, 2), table(("A", "C", 1.0), known=date(2026, 1, 2)))
    assert B.edges("news_bz")["dst_id"].to_list() == ["B", "C"]


def test_no_customer_named_in_the_new_reports_is_an_empty_list(home):
    f = home / "customers" / "2026.parquet"
    f.parent.mkdir(parents=True)
    pl.DataFrame(schema={"accn": pl.String}).write_parquet(f)
    m = B.Month.__new__(B.Month)
    x = m._customer(date(2027, 1, 4))
    assert x.height == 0 and x.columns == B.EDGE
