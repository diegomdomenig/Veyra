"""The readers of facts for the event trades. Every headline and text here is invented; expectations are what research's own
functions do (``r3_events_more._dividends``, ``r2_earnings.parse_rating``, ``r4_calls``, ``r4_ft_text``, ``_filings6b``, ``_open6``)."""

import gzip
import math
from datetime import UTC, date, datetime, timedelta
from types import SimpleNamespace

import polars as pl
import pytest
from veyra_live import facts as F
from veyra_live import facts_pinned as P
from veyra_live import facts_releases as FR
from veyra_live import facts_reports as FP
from veyra_live.settings import NY

DAY = date(2019, 6, 14)  # a Friday


def ny(clock: str, day: date = DAY) -> datetime:
    return datetime.combine(day, datetime.strptime(clock, "%H:%M:%S").time(), tzinfo=NY)


# --------------------------------------------------------------------------- headlines


def dividend(title: str, *channels: str) -> tuple:
    x = F.headline({"title": title, "channels": ["Dividends".lower(), *channels], "tickers": ["AAA"]})
    return x["dividend"], x["ratio"], x["amount"]


def test_classes_of_a_dividend():
    assert dividend("Acme Raises Quarterly Dividend From $0.20 To $0.25/Share") == ("raise", 0.25 / 0.20, 0.20)
    assert dividend("Acme Cuts Dividend To $0.10/Share") == ("cut", None, 0.10)
    assert dividend("Acme Initiates Quarterly Dividend Of $0.10/Share")[0] == "init"
    assert dividend("Acme Declares $0.30/Share Dividend") == ("same", None, 0.30)
    assert dividend("Acme Declares Special Dividend, Raises Regular Distribution")[0] == "special,raise"


def test_what_is_not_about_a_dividend_change():
    for title in ("Acme Sets Ex-Dividend Day", "Acme: A High Yield Dividend", "Acme Opens A Plant", "Acme Declares Stock Dividend"):
        assert dividend(title) == ("", None, None)
    x = F.headline({"title": "Acme Raises Dividend", "channels": ["news"], "tickers": ["AAA"]})
    assert x["dividend"] == ""  # another channel


def coverage(title: str, tickers=("AAA",)) -> tuple:
    x = F.headline({"title": title, "channels": ["Analyst Ratings".lower()], "tickers": list(tickers)})
    return x["action"], x["level"]


def test_ratings():
    assert coverage("Brown Oak Initiates Coverage On Acme with Neutral Rating") == (F.BEGINS, 0)
    assert coverage("Brown Oak Downgrades Acme From Buy to Sell") == (-1, -1)  # the rating after "to"
    assert coverage("Brown Oak Resumes Best Buy at Underperform") == (F.BEGINS, -1)  # the company is no rating
    assert coverage("Brown Oak Initiates Coverage On Acme") == (F.BEGINS, None)
    assert coverage("Brown Oak Initiates Acme, Beta at Buy", ("AAA", "BBB")) == (None, None)


def article(clock="08:00:00", day=DAY, **kw):
    at = ny(clock, day)
    x = dict(id=1, at=at, updated=at, tickers=("AAA",), n=1, analyst=False, listed=False, broker="", seen=None,
             dividend="", ratio=None, amount=None, action=None, level=None)  # fmt: skip
    return SimpleNamespace(**x | kw)


def who(ticker, _):
    return ticker


def change(paid=(), **kw):
    x = F.dividend_events([article(**kw)], who, F.paid_by(paid))
    return (x[0].tag, x[0].side, x[0].value) if x else None


def test_dividend_against_the_last_one_paid():
    paid = [("AAA", date(2010, 1, 5), 0.10), ("AAA", date(2019, 3, 1), 0.20), ("AAA", date(2019, 6, 14), 0.40)]
    assert change(paid, dividend="same", amount=0.25) == ("raise", 1, pytest.approx(0.25))  # today's counts from 13:00 UTC
    assert change(paid, dividend="same", amount=0.25, clock="09:30:00") == ("same", 1, pytest.approx(-0.375))
    assert change(paid, dividend="raise", ratio=1.1, amount=9.0) == ("raise", 1, pytest.approx(0.1))  # the headline first
    assert change(paid[:1], dividend="same", amount=0.10)[0] == "same"  # nine years old, and still the last one
    assert math.isnan(change((), dividend="raise", amount=0.10)[2])
    assert math.isnan(change(paid, dividend="raise", amount=10.0)[2])  # a misread number
    assert change(paid, dividend="special,cut", amount=0.1)[:2] == ("special", -1)


def test_articles_that_are_no_trigger():
    late = ny("08:31:00")
    for kw in ({"n": 3}, {"analyst": True}, {"listed": True}, {"updated": late}):
        assert change(dividend="raise", **kw) is None
    assert F.coverage_events([article(action=2, broker="oak", updated=late)], who) == []
    assert F.coverage_events([article(action=1, broker="oak")], who) == []
    (e,) = F.coverage_events([article(action=2, broker="oak")], who)
    assert (e.kind, e.tag, e.side, e.flag) == ("coverage", "oak", 0, False)  # no rating named


def test_brokers_of_the_last_year():
    days = [date(2018, 1, 1) + timedelta(days=i) for i in range(F.BACK + 2)]  # sessions, for this
    first, last = days[0], days[-2]
    a = [article("16:30:00", first, broker="oak", updated=ny("23:00:00", first)), article("15:59:00", last, broker="elm"),
         article("15:59:00", first, broker="before"), article("16:00:00", last, broker="after")]  # fmt: skip
    assert F.brokers(a, who, days) == {"AAA": {"oak", "elm"}}
    with pytest.raises(ValueError):
        F.brokers(a, who, days[1:])


# --------------------------------------------------------------------------- pinned stocks

A, B = "0000000001", "0000000002"


def filing(form: str, accn: str, cik: str = A, filed: date = DAY) -> dict:
    return {"cik": cik, "form": form, "filed": filed, "accn": accn}


def told(rows, at="12:00:00", subject=(), day=DAY, early=()) -> list[tuple]:
    index = pl.DataFrame(rows, schema=P.INDEX)
    h = [{"accn": a, "accepted": ny(at, day).astimezone(UTC), "subject": list(subject)} for a in index["accn"].unique()]
    return sorted(P.papers(index, pl.DataFrame(h, schema=P.HEADERS), early).iter_rows())


def test_the_index_of_a_day():
    text = ("Description: x\n\nCIK|Company Name|Form Type|Date Filed|File Name\n-----\n"
            "1|ACME INC|SC TO-T|20190614|edgar/data/1/0000000009-19-000001.txt\n"
            "2|BETA|DEFM14A|20190614|edgar/data/2/0000000009-19-000002.txt\n"
            "2|BETA|DEFM14A/A|20190614|edgar/data/2/0000000009-19-000003.txt\n3|C|4|20190614|edgar/data/3/0000000009-19-000004.txt\n")  # fmt: skip
    assert P.read_index(text).rows() == [(A, "SC TO-T", DAY, "0000000009-19-000001"), (B, "DEFM14A", DAY, "0000000009-19-000002")]
    with pytest.raises(ValueError):
        P.read_index("<html>come back later</html>")


def test_a_day_without_an_index_is_read_from_the_quarters(monkeypatch):
    """The SEC made no index of 29 December 2026, a day with 4,324 filings."""
    day, eve = date(2026, 12, 29), date(2026, 12, 24)
    text = ("CIK|Company Name|Form Type|Date Filed|Filename\n-----\n"
            "1|ACME INC|SC TO-T|2026-12-29|edgar/data/1/0000000009-26-000001.txt\n"
            "2|BETA|DEFM14A|2026-12-28|edgar/data/2/0000000009-26-000002.txt\n"
            "3|C|4|2026-12-30|edgar/data/3/0000000009-26-000004.txt\n")  # fmt: skip
    asked = []

    class Sec:
        def get(self, url, read, longest):
            asked.append(url.split("/")[-1])
            if "daily-index" in url:
                raise P.edgar.Absent("not there")
            return read(P.edgar.Answer(gzip.compress(text.encode()), None, None))

    monkeypatch.setattr(P.edgar, "shared", Sec)
    monkeypatch.setattr(P.edgar, "now", lambda: datetime(2026, 12, 31, 4, tzinfo=UTC))
    days = [eve, date(2026, 12, 28), day, date(2026, 12, 30)]
    assert P._index(day, days).rows() == [(A, "SC TO-T", day, "0000000009-26-000001")]
    assert asked == ["master.20261229.idx", "master.gz"]
    asked.clear()
    assert P._index(eve, days).is_empty() and asked == ["master.20261224.idx"]  # known to be closed
    with pytest.raises(P.edgar.Absent):  # late
        P._index(date(2026, 12, 30), days)
    with pytest.raises(ValueError, match="does not reach"):
        P.from_quarter(text, date(2026, 12, 31))


def test_a_header():
    x = P.read_header("a", "<ACCEPTANCE-DATETIME>20190614120000<SUBJECT-COMPANY><COMPANY-DATA><CIK>0000000001</CIK></COMPANY-DATA>"
                           "</SUBJECT-COMPANY><FILED-BY><CIK>0000000002</CIK></FILED-BY>")  # fmt: skip
    assert (x["accepted"], x["subject"]) == (ny("12:00:00"), [A])
    with pytest.raises(ValueError):
        P.read_header("a", "<html></html>")


def test_who_is_the_target():
    assert told([filing("DEFM14A", "x")]) == [(A, DAY)]
    assert told([filing("DEFM14A", "x"), filing("S-4/A", "y", filed=DAY - timedelta(days=180))]) == []  # it pays with shares
    assert told([filing("DEFM14A", "x"), filing("S-4", "y", filed=DAY - timedelta(days=181))]) == [(A, DAY)]
    assert told([filing("DEFM14A", "x"), filing("S-4", "y", filed=DAY + timedelta(days=1))]) == [(A, DAY)]  # not known then
    assert told([filing("SC TO-T", "x", A), filing("SC TO-T", "x", B)], subject=[A]) == [(A, DAY)]  # listed under both sides


def test_when_a_paper_is_known():
    after = DAY + timedelta(days=1)
    assert told([filing("DEFM14A", "x")], at="15:29:59") == [(A, DAY)]
    assert told([filing("DEFM14A", "x")], at="15:30:00") == [(A, after)]
    assert told([filing("DEFM14A", "x")], at="12:30:00", early=[DAY]) == [(A, after)]
    assert told([filing("DEFM14A", "x", filed=after)], at="12:00:00") == [(A, after)]


DAYS = [d for i in range(420) if (d := date(2018, 4, 20) + timedelta(days=i)).weekday() < 5]
TODAY = DAYS[-1]


def bars(ret=0.0001, **day) -> pl.DataFrame:
    """A quiet stock at $50. ``day``: what is different, by column: {sessions before today: value}."""
    n = len(DAYS) - 1
    cols = {"open": 50.0, "high": 50.1, "low": 50.0, "close": 50.0, "dollar_volume": 2e6, "split_factor": None}
    x = {k: [v] * n for k, v in cols.items()} | {"ret": [ret * (-1) ** i for i in range(n)]}
    for k, v in day.items():
        for back, value in v.items():
            x[k][n - back] = value
    return pl.DataFrame({"security_id": ["AAA"] * n, "ticker": ["AAA"] * n, "date": DAYS[:n], **x},
                        schema_overrides={"split_factor": pl.Float64})  # fmt: skip


def pins(b=None, paper=(), still=()) -> list[tuple]:
    p = pl.DataFrame([("AAA", d) for d in paper], schema={"security_id": pl.String, "known": pl.Date}, orient="row")
    s = pl.DataFrame([("AAA", d) for d in still], schema={"security_id": pl.String, "date": pl.Date}, orient="row")
    return P.pinned(bars() if b is None else b, p, s, DAYS, TODAY).select("paper", "tape").rows()


def test_pinned_by_paper():
    assert pins(paper=[DAYS[-2]]) == [(True, False)]
    assert pins(paper=[TODAY]) == []  # from the session after the day it is known
    assert pins(paper=[TODAY - timedelta(days=200)]) == [(True, False)]
    assert pins(paper=[TODAY - timedelta(days=204)]) == []
    assert pins(bars(ret=0.01), paper=[DAYS[-2]]) == []  # the price moves: no bid holds it
    assert pins() == []


def test_a_paper_of_a_weekend_counts_from_monday():
    saturday = next(d for d in DAYS[60:] if d.weekday() == 4) + timedelta(days=1)
    b = bars()
    session = saturday + timedelta(days=2)
    p = pl.DataFrame({"security_id": ["AAA"], "known": [saturday]})
    still = pl.DataFrame(schema={"security_id": pl.String, "date": pl.Date})
    assert P.pinned(b, p, still, DAYS, session).height == 0
    assert P.pinned(b, p, still, DAYS, session + timedelta(days=1)).height == 1


def test_pinned_by_tape():
    d0 = DAYS[-30]
    assert pins(still=[d0]) == [(False, True)]
    assert pins(bars(ret=0.01), still=[d0]) == [(False, True)]  # the returns do not matter here
    assert pins(bars(high={5: 51.5}), still=[d0]) == []  # a wide day since then
    assert pins(bars(high={29: 60.0}), still=[d0]) == [(False, True)]  # the day of the jump itself is wide
    assert pins(still=[TODAY - timedelta(days=251)]) == []


def test_too_small_to_be_pinned():
    for b in (bars(close={1: 5.0}), bars(dollar_volume=dict.fromkeys(range(1, 21), 1e6))):
        assert pins(b, paper=[DAYS[-2]], still=[DAYS[-30]]) == []


def test_jumps():
    def found(**day):
        return P.jumps(bars(**day)).rows()

    assert found(open={9: 55.0}) == [("AAA", "AAA", DAYS[-10])]
    assert found(open={9: 54.9}) == found(open={9: 126.0}) == found(open={9: 55.0}, split_factor={9: 0.5}) == []


def test_standing_still():
    assert P.stood_still([(50.1, 50.0)] * 5) and not P.stood_still([(50.1, 50.0)] * 4)
    assert not P.stood_still([(50.1, 50.0)] * 5 + [(50.31, 50.2)])


def test_the_last_half_hour():
    assert P.lean([(100, 49.0), (300, 51.0), (0, math.nan)], 50.0) == pytest.approx(0.01)
    assert math.isnan(P.lean([], 50.0))


def test_no_table_is_not_an_empty_one(tmp_path, monkeypatch):
    monkeypatch.setattr(P, "HERE", tmp_path)
    with pytest.raises(FileNotFoundError):
        P.load(DAY)


class Edgar:
    """EDGAR and Massive for ``build``: a paper on AAA filed two sessions ago."""

    def __init__(self, monkeypatch, tmp_path, missing=()):
        self.asked, self.missing = [], missing
        monkeypatch.setattr(P, "HERE", tmp_path)
        monkeypatch.setattr(P.edgar, "shared", lambda: self)
        monkeypatch.setattr(P.px, "get", self.massive)

    def get(self, url, read=lambda a: a, longest=None):
        self.asked.append(url)
        if any(d in url for d in self.missing):
            raise P.edgar.Absent("not there")
        if url.endswith("-index-headers.html"):
            return read(SimpleNamespace(text=f"<ACCEPTANCE-DATETIME>{DAYS[-3]:%Y%m%d}120000"))
        line = f"1|ACME|DEFM14A|{DAYS[-3]:%Y%m%d}|edgar/data/1/0000000009-19-000002.txt\n" if f"{DAYS[-3]:%Y%m%d}" in url else ""
        return read(SimpleNamespace(text="CIK|Company Name|Form Type|Date Filed|File Name\n" + line))

    def massive(self, path, params=None):
        self.asked.append(path)
        start = int(path.split("/")[-2])
        return {"results": [{"t": start + i * 60_000, "v": 100, "vw": 70.0, "h": 50.6, "l": 50.4, "c": 50.5} for i in range(30)]}


def test_a_table_is_built_once_and_read_back(tmp_path, monkeypatch):
    e = Edgar(monkeypatch, tmp_path)
    P.build(TODAY, bars(), DAYS, [], {"AAA": [A]})
    assert P.load(TODAY) == {"AAA": P.Pin("paper", pytest.approx(0.0001, rel=0.1), pytest.approx(0.01))}
    n = len(e.asked)
    P.build(TODAY, bars(), DAYS, [], {"AAA": [A]})
    assert len(e.asked) == n + 1  # indexes and headers are kept, only the half hour is asked for again


def test_no_last_half_hour_after_an_early_close(tmp_path, monkeypatch):
    Edgar(monkeypatch, tmp_path)
    P.build(TODAY, bars(), DAYS, [DAYS[-2]], {"AAA": [A]})
    assert math.isnan(P.load(TODAY)["AAA"].lean)


def test_a_missing_index_stops_the_table_unless_edgar_was_closed(tmp_path, monkeypatch):
    Edgar(monkeypatch, tmp_path, missing=["20190530"])
    monkeypatch.setattr(P.edgar, "no_index", lambda day, days: False)
    with pytest.raises(P.edgar.Absent):
        P.build(TODAY, bars(), DAYS, [], {"AAA": [A]})
    monkeypatch.setattr(P.edgar, "no_index", lambda day, days: True)
    monkeypatch.setattr(P.edgar, "shut", lambda day, days: True)
    assert P.build(TODAY, bars(), DAYS, [], {"AAA": [A]}).height == 1


# --------------------------------------------------------------------------- press releases


def call(text: str, at: str = "07:00:00"):
    return FR.call(text, ny(at))


def test_the_time_of_a_call():
    assert call("A conference call begins at 10:30 a.m. Eastern Time today.") == (datetime(2019, 6, 14, 10, 30), True)
    assert call("Webcast on June 18 at 1 p.m. PT.") == (datetime(2019, 6, 18, 16, 0), True)
    assert call("Join our conference call tomorrow at noon ET.") == (datetime(2019, 6, 15, 12, 0), True)
    assert call("Join our conference call today at 9:00 am.") == (datetime(2019, 6, 14, 9, 0), False)  # no zone
    assert call("Results were good.") == (None, False)


def test_a_replay_is_no_call():
    t = "Our conference call is over. A replay is available until 11:00 a.m. ET today."
    assert call(t) == (None, False)


def test_a_guessed_day():
    t = "Our conference call starts at 8:00 a.m. ET."
    assert call(t) == (datetime(2019, 6, 14, 8, 0), False)
    assert call(t, "09:00:00") == (datetime(2019, 6, 17, 8, 0), False)  # over already: Monday


def submission(*docs: tuple[str, str]) -> bytes:
    return "".join(f"<DOCUMENT>\n<TYPE>{k}\n<TEXT>\n{b}\n</TEXT>\n</DOCUMENT>\n" for k, b in docs).encode()


def test_the_exhibit_that_is_read():
    x = submission(("8-K", "form"), ("EX-99.2", "slides"), ("EX-99.1", "release"))
    assert FR.exhibit(x).strip() == "release"
    assert FR.exhibit(submission(("EX-99", "a"), ("EX-99.2", "b"))).strip() == "a"
    assert FR.exhibit(submission(("8-K", "form"))) is None


def test_text_of_html_and_of_plain_text():
    html = "<html><head><style>p{}</style></head><body><p>Net&nbsp;income <b>rose</b></p><table><tr><td>Sales</td><td>12</td></tr></table>7</body>"
    assert FR.text(html) == "Net income rose\nSales 12"  # one line a row, no page number
    assert FR.text("ACME REPORTS\nSales rose\nagain.\n\n  - 3 -\n\nMore") == "ACME REPORTS\nSales rose again.\nMore"


ROWS = "\n".join(f"{w} income  1.5  1.4" for w in ("net", "gross", "other", "total", "segment"))


def test_the_cash_flow_statement():
    assert FR.table("Consolidated cash flows\nNet cash from operating activities 5 4") is True
    assert FR.table(ROWS) is False
    assert FR.table(ROWS.replace("segment", "net")) is None  # four rows: hardly any table
    assert FR.table(ROWS + " " * FR.TABLE_CHARS) is None  # cut off


def test_a_release_is_read_as_a_whole():
    body = "<p>Conference call at 10:00 a.m. ET today.</p>" + "<p>" + "word " * 200 + "</p>" + f"<pre>{ROWS}</pre>"
    r = FR.read("x", A, ny("07:00:00"), submission(("EX-99.1", body)))
    assert (r.start, r.sure, r.table) == (datetime(2019, 6, 14, 10, 0), True, False)
    r = FR.read("x", A, ny("07:00:00"), submission(("EX-99.1", "<p>Conference call at 10:00 a.m. ET today.</p>")))
    assert r.start is None  # too short to be a release
    assert FR.read("x", A, ny("07:00:00"), submission(("8-K", "form"))).table is None


# --------------------------------------------------------------------------- quarterly reports


def company(**item) -> dict:
    """A company's table: {tag: [(accn, start, end, value)]}, the day of filing is in the number: "20190510-1"."""
    def day(a):
        return f"{a[:4]}-{a[4:6]}-{a[6:8]}"

    return {"facts": {"us-gaap": {k: {"units": {"USD": [
        {"accn": a, "filed": day(a), "form": "10-Q", "end": e, "val": v} | ({"start": s} if s else {}) for a, s, e, v in x]}}
        for k, x in item.items()}}}  # fmt: skip


CFO, NET = "NetCashProvidedByUsedInOperatingActivities", "NetIncomeLoss"
Q1, Q2 = ("2019-01-01", "2019-03-31"), ("2019-01-01", "2019-06-30")
P1, P2 = ("2018-01-01", "2018-03-31"), ("2018-01-01", "2018-06-30")


def test_the_quarter_out_of_the_year_to_date():
    x = company(**{
        CFO: [("20190510-1", *Q1, 10), ("20190510-1", *P1, 8), ("20190809-1", *Q2, 25), ("20190809-1", *P2, 16)],
        NET: [("20190510-1", *Q1, 4), ("20190510-1", *P1, 3), ("20190809-1", *Q2, 9), ("20190809-1", *P2, 7)],
        "Assets": [("20190510-1", None, "2019-03-31", 100), ("20190809-1", None, "2018-12-31", 50), ("20190809-1", None, "2019-06-30", 200)],
    })  # fmt: skip
    got = FP.accruals(x)
    assert got["20190510-1"] == (date(2019, 3, 31), pytest.approx(((10 - 4) - (8 - 3)) / 100))
    assert got["20190809-1"] == (date(2019, 6, 30), pytest.approx(((15 - 5) - (8 - 4)) / 200))


def test_figures_that_do_not_give_it():
    only = company(**{CFO: [("20190510-1", *Q1, 10)], NET: [("20190510-1", *Q1, 4)], "Assets": [("20190510-1", None, "2019-03-31", 100)]})
    assert FP.accruals(only) == {}  # no year before
    r = FP.read("20190510-1", A, "10-Q", ny("16:30:00"), only)
    assert r.c is None and r.end is None
    with pytest.raises(FP.NotYet):  # the SEC's table is behind: not the same as no figures
        FP.read("20190809-1", A, "10-Q", ny("16:30:00"), only)


def test_place():
    assert FP.place(1.0, [0.0, 1.0, 2.0, 3.0]) == 0.375


def report(c, at, accn="r", cik=A, end=date(2019, 3, 31)) -> FP.Report:
    return FP.Report(accn, cik, "10-Q", at, end, c)


def late(days: float = 20.0, table: bool | None = False, more: int = FP.BEFORE, c=-9.0, at="11:00:00"):
    x = [report(i / 1000, ny("09:00:00") - timedelta(days=30), f"{i:04}", B) for i in range(more)]
    t = ny(at)
    rel = [FR.Release("e", A, t - timedelta(days=days), None, False, table)]
    return FP.late_events([*x, report(c, t, end=date(2019, 3, 1))], rel, {A: ["AAA"], B: ["BBB"]})


def test_reports_that_come_late():
    (e,) = late()
    assert (e.kind, e.security_id, e.value, e.flag, e.ref) == ("report", "AAA", 0.0, False, "r")
    assert late(table=True)[0].flag
    assert late(days=9.9) == late(days=75.1) == late(table=None) == late(more=FP.BEFORE - 1) == []
    assert late(days=74.9)[0].value == 0.0
    assert late(c=None) == []


def test_only_the_last_release_counts():
    t = ny("11:00:00")
    x = [report(i / 1000, t - timedelta(days=30), f"{i:04}", B) for i in range(FP.BEFORE)] + [report(5.0, t)]
    rel = [FR.Release("a", A, t - timedelta(days=30), None, False, False), FR.Release("b", A, t - timedelta(days=2), None, False, False)]
    assert FP.late_events(x, rel, {A: ["AAA"], B: ["BBB"]}) == []
    assert FP.late_events(x, rel[:1], {A: ["AAA"], B: ["BBB"]})[0].value == 1.0


def test_a_release_before_the_end_of_the_quarter_is_the_one_before():
    t = ny("11:00:00", date(2019, 5, 1))
    x = [report(i / 1000, t - timedelta(days=30), f"{i:04}", B) for i in range(FP.BEFORE)] + [report(5.0, t)]
    rel = [FR.Release("a", A, ny("08:00:00", date(2019, 3, 31)), None, False, False)]
    assert FP.late_events(x, rel, {A: ["AAA"], B: ["BBB"]}) == []
