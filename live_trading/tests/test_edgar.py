"""Form 4 parsing and the EDGAR feed, on made-up filings and a made-up server."""

from __future__ import annotations

import logging
import re
import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import edgar  # noqa: E402
from veyra_live.edgar import UNREADABLE, Form4Feed, parse  # noqa: E402
from veyra_live.settings import NY  # noqa: E402

AT = datetime(2026, 12, 22, 21, 5, 9, tzinfo=UTC)


def owner(cik="123", director="0", officer="0", ten="0", title=""):
    return f"""<reportingOwner><reportingOwnerId><rptOwnerCik>{cik}</rptOwnerCik></reportingOwnerId>
      <reportingOwnerRelationship><isDirector>{director}</isDirector><isOfficer>{officer}</isOfficer>
      <isTenPercentOwner>{ten}</isTenPercentOwner><officerTitle>{title}</officerTitle>
      </reportingOwnerRelationship></reportingOwner>"""


def line(shares="1000", price="60.5", code="P", day="2026-12-21", note="", tag="nonDerivative"):
    ref = f'<footnoteId id="{note}"/>' if note else ""
    value = f"<value>{price}</value>" if price is not None else ""
    return f"""<{tag}Transaction><transactionDate><value>{day}</value></transactionDate>
      <transactionCoding><transactionCode>{code}</transactionCode></transactionCoding>
      <transactionAmounts><transactionShares><value>{shares}</value></transactionShares>
      <transactionPricePerShare>{value}{ref}</transactionPricePerShare></transactionAmounts>
      </{tag}Transaction>"""


def xml(lines=None, owners=None, notes="", remarks="", form="4"):
    return f"""<?xml version="1.0"?><ownershipDocument><schemaVersion>X0508</schemaVersion>
      <documentType>{form}</documentType><issuer><issuerCik>0000000777</issuerCik></issuer>
      {owners or owner(director="1")}<aff10b5One>0</aff10b5One>
      <nonDerivativeTable>{line() if lines is None else lines}</nonDerivativeTable>
      <footnotes>{notes}</footnotes><remarks>{remarks}</remarks></ownershipDocument>"""


def filing(accn="0000000001-26-000001", accepted=AT, body=None):
    return f"""<SEC-DOCUMENT>{accn}.txt : 20261222
<ACCEPTANCE-DATETIME>{accepted.astimezone(NY):%Y%m%d%H%M%S}
ACCESSION NUMBER:\t\t{accn}
<DOCUMENT><TYPE>4<TEXT><XML>
{body or xml()}
</XML></TEXT></DOCUMENT></SEC-DOCUMENT>
"""


def judge(**kw):
    return parse(filing(body=xml(**kw)))


# --------------------------------------------------------------------------- parse


def test_one_purchase():
    b, why = parse(
        filing(body=xml(lines=line() + line("10", "50", day="2026-12-22") + line(code="S")))
    )
    assert why == "purchase"
    assert (b.accn, b.issuer_cik, b.owner_cik) == (
        "0000000001-26-000001",
        "0000000777",
        "0000000123",
    )
    assert b.accepted == AT and b.value == 61_000 and b.role == "director"
    assert b.trans_date == date(2026, 12, 22)


def test_bare_xml_needs_accession_number_and_time():
    b, _ = parse(xml(), accn="a", accepted=AT)
    assert b.accn == "a" and b.accepted == AT
    assert parse(xml())[1].startswith(UNREADABLE)


def test_acceptance_time_in_summer():
    doc = filing().replace("20261222160509", "20260701160509")
    assert parse(doc)[0].accepted == datetime(2026, 7, 1, 20, 5, 9, tzinfo=UTC)


@pytest.mark.parametrize(
    ("owners", "role"),
    [
        (owner(officer="1", title="EVP and Chief  Financial Officer"), "cxo"),
        (owner(officer="true", title="General Counsel"), "officer"),
        (owner(director="1", ten="1"), "director"),
        (owner(), "director"),  # no role at all: kept, as in the research
        (owner("1", ten="1") + owner("2", director="1"), "director"),  # any owner's role counts
        (owner("1", director="1") + owner("2", officer="1", title="CEO"), "cxo"),
        (owner(ten="1"), None),
        (owner("1", ten="1") + owner("2"), None),
    ],
)
def test_roles(owners, role):
    b, why = judge(owners=owners)
    assert (b.role if b else None) == role
    assert role or why == "10% owner only"


def test_joint_filing_is_one_event_of_the_first_owner():
    assert (
        judge(owners=owner("9", director="1") + owner("8", officer="1"))[0].owner_cik
        == "0000000009"
    )


def test_plan_counts_where_a_purchase_or_the_remarks_mention_it():
    note = '<footnote id="F1">Under a Rule 10b5-1 trading plan.</footnote>'
    assert judge(lines=line(note="F1"), notes=note)[1] == "10b5-1 plan"
    assert judge(lines=line() + line(note="F1"), notes=note)[1] == "10b5-1 plan"
    assert judge(remarks="see 10b-5-1 plan")[1] == "10b5-1 plan"
    assert judge(lines=line() + line(code="S", note="F1"), notes=note)[0]  # the sale's plan
    assert judge(notes=note)[0]


def test_what_is_not_an_open_market_purchase():
    assert judge(form="4/A") == (None, "form 4/A")
    assert judge(lines=line(code="A"))[1] == "no purchase"
    assert judge(lines=line(tag="derivative"))[1] == "no purchase"
    assert judge(lines="")[1] == "no purchase"


def test_missing_and_malformed_values():
    b, _ = judge(
        lines=line(price=None, note="F1") + line("1,000", "5") + line("2", "nan") + line("2", "3")
    )
    assert b.value == 6
    assert judge(lines=line(day="2026-12-21-05:00"))[0].trans_date == date(2026, 12, 21)
    assert judge(lines=line(day="soon"))[0].trans_date is None


def test_broken_documents_are_told_apart():
    assert parse(filing(body="<ownershipDocument><a>"))[1].startswith(UNREADABLE)
    assert parse("<html>busy</html>")[1].startswith(UNREADABLE)
    assert parse("")[1].startswith(UNREADABLE)
    bad = filing(body=xml(remarks="Caf\xe9 \x03")).encode("latin-1")
    assert parse(bad)[0].value == 60_500


def test_namespace_and_values_without_value_element():
    doc = xml().replace("<ownershipDocument>", '<ownershipDocument xmlns="http://x">')
    doc = doc.replace("<value>1000</value>", "1000")
    assert parse(filing(body=doc))[0].value == 60_500


# --------------------------------------------------------------------------- the feed


class Edgar:
    """A server with ``filings``: accession number -> (acceptance time, body)."""

    def __init__(self, now):
        self.now, self.filings, self.index = now, {}, {}
        self.hidden, self.broken, self.asked = set(), set(), []
        self.reach, self.down, self.made = 10**9, False, None

    def add(self, n, at, form="4", body=None):
        accn = f"0000000001-26-{n:06d}"
        self.filings[accn] = (at, form, filing(accn, at, body))
        return accn

    def __call__(self, request):
        url = str(request.url)
        self.asked.append(url)
        if self.down:
            raise httpx.ConnectError("offline")
        if "getcurrent" in url:
            start = int(re.search(r"start=(\d+)", url)[1])
            rows = sorted(((v[0], a, v[1]) for a, v in self.filings.items()), reverse=True)
            rows = [
                (a, t, f, c) for t, a, f in rows if a not in self.hidden for c in ("777", "123")
            ]
            return httpx.Response(200, text=self.page(rows[: self.reach][start : start + 100]))
        if "daily-index" in url:
            day = re.search(r"form\.(\d+)", url)[1]
            if day not in self.index:
                return httpx.Response(403)
            text = "".join(f"4    X  777  {day}  edgar/data/777/{a}.txt\n" for a in self.index[day])
            return httpx.Response(200, text="Form Type  Company\n" + text)
        accn = re.search(r"([\d-]+)\.txt", url)[1]
        if accn in self.broken:
            return httpx.Response(503)
        return httpx.Response(200, text=self.filings[accn][2],
                              headers={"last-modified": "Tue, 22 Dec 2026 21:05:30 GMT"})  # fmt: skip

    def page(self, rows):
        def stamp(t):
            return t.astimezone(NY).isoformat()

        entries = "".join(
            f'<entry><link href="https://www.sec.gov/Archives/edgar/data/{c}/x/{a}-index.htm"/>'
            f'<updated>{stamp(t)}</updated><category term="{f}"/>'
            f"<id>urn:accession-number={a}</id></entry>"
            for a, t, f, c in rows
        )
        return f"<feed><updated>{stamp(self.made or self.now)}</updated>{entries}</feed>"

    def downloads(self):
        return [u for u in self.asked if u.endswith(".txt")]


SINCE = datetime(2026, 12, 22, 16, tzinfo=NY)


@pytest.fixture
def server(monkeypatch):
    s = Edgar(datetime(2026, 12, 22, 20, tzinfo=NY).astimezone(UTC))
    s.add(999_999, s.now - timedelta(days=5))  # the real list reaches back about three days
    monkeypatch.setattr(edgar, "now", lambda: s.now)
    monkeypatch.setattr(edgar.time, "sleep", lambda s: None)
    return s


@pytest.fixture
def feed(server, tmp_path):
    made = []

    def make(since=SINCE, sessions=()):
        client = httpx.Client(transport=httpx.MockTransport(server), headers={"User-Agent": "me@x"})
        made.append(Form4Feed(since, folder=tmp_path, client=client, rps=1e9, sessions=sessions))
        return made[-1]

    yield make
    for f in made:
        f.close()


def test_catch_up_then_only_new_filings(server, feed):
    for i in range(300):  # 600 lines, 7 pages; the first 60 filings are from before 16:00
        server.add(i, SINCE + timedelta(seconds=30 * (i - 60)))
    server.add(900, SINCE + timedelta(hours=3), form="4/A")
    f = feed()
    got = f.poll()
    assert len(got) == len({b.accn for b in got}) == 240
    assert all(b.accepted >= SINCE and b.seen == server.now for b in got)
    assert len(server.downloads()) == 240  # once each, though issuer and owner both list it
    h = f.health()
    assert h.pending == h.missed == 0 and h.problem(server.now) is None
    assert h.newest == SINCE + timedelta(hours=3)

    assert f.poll() == []
    new = server.add(500, server.now - timedelta(seconds=20))
    assert [b.accn for b in f.poll()] == [new]
    assert len(server.downloads()) == 241


def test_failed_download_stays_pending(server, feed):
    a, b = server.add(1, SINCE), server.add(2, SINCE + timedelta(minutes=1))
    server.broken = {a}
    f = feed()
    assert [x.accn for x in f.poll()] == [b]
    assert f.health().pending == 1
    server.broken = set()
    assert [x.accn for x in f.poll()] == [a]
    assert f.health().pending == 0


def test_restart_returns_stored_events_without_downloads(server, feed):
    accn = server.add(1, SINCE + timedelta(minutes=5))
    first = feed().poll()
    server.now += timedelta(minutes=30)
    n = len(server.downloads())
    again = feed().poll()
    assert again == first and [b.accn for b in again] == [accn]
    assert len(server.downloads()) == n
    assert feed(SINCE + timedelta(hours=1)).poll() == []


def test_daily_index_finds_what_the_list_left_out(server, feed):
    a, b = server.add(1, SINCE - timedelta(hours=2)), server.add(2, SINCE + timedelta(minutes=1))
    server.hidden = {b}
    f = feed()
    assert f.poll() == []
    server.now = datetime(2026, 12, 22, 22, 20, tzinfo=NY).astimezone(UTC)
    server.index["20261222"] = [a, b]
    assert [x.accn for x in f.poll()] == [b]
    assert f.health().missed == 1  # a was listed, but is from before ``since``
    assert len(server.downloads()) == 1


def test_day_that_the_list_no_longer_reaches(server, feed):
    monday = datetime(2026, 12, 21, 16, tzinfo=NY)
    a = server.add(1, monday + timedelta(minutes=1))
    server.add(2, SINCE)
    server.reach = 2  # lines: only the newest filing
    f = feed(monday)
    assert len(f.poll()) == 1
    assert date(2026, 12, 21) in f.health().gaps
    assert "2026-12-21" in f.health().problem(server.now)
    server.index["20261221"] = [a]
    server.now += edgar.INDEX_EVERY
    assert [x.accn for x in f.poll()] == [a]
    assert date(2026, 12, 21) not in f.health().gaps


def test_pages_that_do_not_join_are_asked_for_again(server, feed):
    for i in range(200):
        server.add(i, SINCE + timedelta(seconds=30 * i))
    stale = [True]
    page = server.page

    def lagging(rows):  # the second page comes once from a server without the newest 20 filings
        if stale[0] and "start=90&" in server.asked[-1]:
            stale[0] = False
            rows = rows[40:]
        return page(rows)

    server.page = lagging
    f = feed()
    f._workers = 1
    assert len(f.poll()) == 200 and not stale[0]


@pytest.mark.parametrize("known", [True, False])
def test_a_holiday_in_between_is_no_gap(server, feed, known):
    thursday = datetime(2026, 12, 24, 15, 59, tzinfo=NY)
    server.now = datetime(2026, 12, 28, 8, tzinfo=NY).astimezone(UTC)
    a = server.add(1, thursday + timedelta(minutes=30))
    server.add(2, server.now - timedelta(minutes=30))
    server.reach, server.index["20261224"] = 2, [a]
    f = feed(thursday, [date(2026, 12, 24), date(2026, 12, 28)] if known else ())
    f.poll()
    assert (date(2026, 12, 25) in f.health().gaps) != known and date(2026, 12, 24) not in f.health().gaps


def test_a_list_that_fails_at_the_start_does_not_make_everything_new(server, feed):
    """Yesterday's index alone would have all of yesterday downloaded, also what came before ``since``."""
    server.now = datetime(2026, 12, 23, 9, tzinfo=NY).astimezone(UTC)
    old = [server.add(i, SINCE - timedelta(hours=1, seconds=i)) for i in range(50)]
    server.index["20261222"], server.made = old, server.now - timedelta(hours=1)
    f = feed()
    f.poll()
    server.made = None
    f.poll()
    assert server.downloads() == [] and f.health().problem(server.now) is None


def test_trouble_is_reported_not_raised(server, feed, caplog):
    caplog.set_level(logging.DEBUG)
    server.add(1, SINCE)
    f = feed()
    server.down = True
    assert f.poll() == []
    assert f.health().problem(server.now) == "EDGAR has not been read yet"
    server.down, server.made = False, server.now - timedelta(hours=1)  # an old copy of the page
    assert f.poll() == [] and f.health().last_poll is None
    server.made = None
    assert len(f.poll()) == 1
    assert "last read" in f.health().problem(server.now + timedelta(minutes=10))
    assert "me@x" not in caplog.text


def test_budget_leaves_the_rest_for_later(server, feed):
    for i in range(30):
        server.add(i, SINCE + timedelta(seconds=i))
    f = feed()
    assert f.poll(budget=-1) == [] and f.health().pending == 30
    assert len(f.poll()) == 30


def test_since_needs_a_time_zone(tmp_path):
    with pytest.raises(ValueError, match="time zone"):
        Form4Feed(datetime(2026, 12, 22, 16), folder=tmp_path)


def test_a_filing_that_never_comes_is_given_up_and_reported(server, feed):
    a = server.add(1, SINCE - timedelta(minutes=30))
    server.hidden = server.broken = {a}
    server.now = datetime(2026, 12, 22, 22, 20, tzinfo=NY).astimezone(UTC)
    server.index["20261222"] = [a]  # its acceptance time stays unknown
    f = feed()
    for _ in range(edgar.GIVE_UP + 2):
        f.poll()
    assert f.health().pending == 1 and a in f.loose_ends()[0]
    server.now += timedelta(days=1, hours=1)
    f.poll()
    assert f.health().pending == 0 and "lost" in f.loose_ends()[0]
