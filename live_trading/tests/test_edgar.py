"""Form 4 parsing and the EDGAR feed, on made-up filings and a made-up server."""

from __future__ import annotations

import http.server
import logging
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, date, datetime, timedelta
from email.utils import format_datetime
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import edgar  # noqa: E402
from veyra_live.edgar import UNREADABLE, Form4Feed, Sec, parse  # noqa: E402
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


DENIED = "<Error><Code>AccessDenied</Code></Error>"  # what the SEC's archive says of a missing file, with a 403


class Edgar:
    """A server with ``filings``: accession number -> (acceptance time, body)."""

    def __init__(self, now):
        self.now, self.filings, self.index = now, {}, {}
        self.hidden, self.broken, self.asked = set(), set(), []
        self.reach, self.down, self.made = 10**9, False, None
        self.all = []  # the lines of the list of all forms

    def add(self, n, at, form="4", body=None):
        accn = f"0000000001-26-{n:06d}"
        self.filings[accn] = (at, form, filing(accn, at, body))
        return accn

    def __call__(self, request):
        url = str(request.url)
        self.asked.append(url)
        if self.down:
            raise httpx.ConnectError("offline")
        if "type=&" in url:
            return httpx.Response(200, text=self.page(self.all))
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
                return httpx.Response(403, text=DENIED)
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


def way(server, rps=1e9):
    """A ``Sec`` to a mock. Its look at the list of all forms is left to the tests that are about it."""
    sec = Sec(lambda: httpx.Client(transport=httpx.MockTransport(server), headers={"User-Agent": "me@x"}), rps)
    sec.pulse.look = lambda: None
    return sec


@pytest.fixture
def feed(server, tmp_path):
    made = []

    def make(since=SINCE, sessions=()):
        made.append(Form4Feed(since, folder=tmp_path, sec=way(server), sessions=sessions))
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
def test_a_day_without_an_index_is_no_gap(server, feed, known):
    """25 December, whether the calendar is known or not: three days later the index would be there."""
    thursday = datetime(2026, 12, 24, 15, 59, tzinfo=NY)
    server.now = datetime(2026, 12, 28, 8, tzinfo=NY).astimezone(UTC)
    a = server.add(1, thursday + timedelta(minutes=30))
    server.add(2, datetime(2026, 12, 28, 6, 0, 20, tzinfo=NY))  # the list ends where EDGAR opened today
    server.reach, server.index["20261224"] = 2, [a]
    f = feed(thursday, [date(2026, 12, 24), date(2026, 12, 28)] if known else ())
    assert len(f.poll()) == 2
    assert f.health().problem(server.now) is None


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


# --------------------------------------------------------------------------- gaps


def test_edgar_closed_on_a_session_is_no_gap(server, feed, monkeypatch):
    """As on 24 December 2024 and 2025: the exchange was open, and there is no index."""
    monkeypatch.setattr(edgar, "CLOSED", set())  # nobody told us
    since = datetime(2026, 12, 23, 15, 59, tzinfo=NY)
    server.index["20261223"] = []
    server.now = datetime(2026, 12, 25, 8, tzinfo=NY).astimezone(UTC)
    server.add(1, datetime(2026, 12, 25, 6, 0, 20, tzinfo=NY))
    server.reach = 2
    f = feed(since, [date(2026, 12, d) for d in (23, 24, 25)])
    f.poll()
    assert f.health().gaps == (date(2026, 12, 24),)  # its index is only ten hours late
    server.now = datetime(2026, 12, 25, 22, 40, tzinfo=NY).astimezone(UTC)
    f.poll()
    assert date(2026, 12, 24) not in f.health().gaps


def test_no_answer_is_not_no_index(server, feed):
    """A holiday counts as covered because the SEC says that there is no index, not because nobody answers."""
    since = datetime(2026, 12, 24, 15, 59, tzinfo=NY)
    server.now = datetime(2026, 12, 28, 8, tzinfo=NY).astimezone(UTC)
    server.add(1, datetime(2026, 12, 28, 6, 0, 20, tzinfo=NY))
    server.reach, server.index["20261224"] = 2, []
    f, ok = feed(since, [date(2026, 12, 24), date(2026, 12, 28)]), Edgar.__call__
    f._sec = way(lambda r: httpx.Response(503) if "20261225" in str(r.url) else ok(server, r))
    f.poll()
    assert f.health().gaps == (date(2026, 12, 25),)
    f._sec = way(server)
    server.now += edgar.HOLE_EVERY
    f.poll()
    assert f.health().gaps == ()


def busy_morning(server, empty):
    """119 filings since 09:00; the requests numbered in ``empty`` find nothing on the second page."""
    server.now = datetime(2026, 12, 23, 15, tzinfo=NY).astimezone(UTC)
    server.index["20261222"] = []
    for i in range(1, 120):
        server.add(i, server.now - timedelta(minutes=i * 3))
    page, asked = server.page, []

    def some_empty(rows):
        if "start=90&" in server.asked[-1]:
            asked.append(1)
            if len(asked) in empty:
                rows = []
        return page(rows)

    server.page = some_empty


def test_an_empty_page_is_asked_for_again(server, feed):
    busy_morning(server, {1, 2})
    f = feed()
    f._workers = 1
    f.poll()
    assert f.health().problem(server.now) is None and f.health().newest


def test_a_gap_closes_with_the_next_good_list(server, feed):
    busy_morning(server, {1, 2, 3})
    f = feed()
    f._workers = 1
    n = len(f.poll())
    assert "may be missing" in f.health().problem(server.now)
    server.now += timedelta(seconds=70)
    assert n + len(f.poll()) == 119 and f.health().problem(server.now) is None


def test_an_empty_page_has_a_time_of_its_own_kind():
    assert edgar.made("<feed><updated>2026-12-23T11:36:5-05:00</updated></feed>") == datetime(2026, 12, 23, 16, 36, 5, tzinfo=UTC)
    assert edgar.made("<feed><updated>2026-12-23T11:06:15-05:00</updated></feed>") == datetime(2026, 12, 23, 16, 6, 15, tzinfo=UTC)
    assert edgar.made("<feed><updated>2026-12-24T0:44:34-05:00</updated></feed>") == datetime(2026, 12, 24, 5, 44, 34, tzinfo=UTC)
    assert edgar.made("<feed><updated>2026-12-24T9:7:5-05:00</updated></feed>") == datetime(2026, 12, 24, 14, 7, 5, tzinfo=UTC)


# --------------------------------------------------------------------------- old and frozen lists


def test_the_stamp_is_that_of_the_page_or_of_the_request(server, feed):
    server.add(1, SINCE)
    f, start = feed(), server.now
    server.made = start - timedelta(seconds=50)
    f.poll()
    assert f.health().last_poll == start - timedelta(seconds=50)
    server.made, page = None, server.page

    def slow(rows):
        server.now += timedelta(seconds=20)
        return page(rows)

    server.page = slow
    f.poll()
    assert f.health().last_poll == start  # when it was asked for, not when it was read


def test_a_page_older_than_a_minute_is_refused(server, feed):
    server.add(1, SINCE)
    f = feed()
    f.poll()
    last, server.made = f.health().last_poll, server.now
    server.now += timedelta(seconds=61)
    n = len(server.asked)
    f.poll()
    assert f.health().last_poll == last and "old" in f.health().failing
    assert len(server.asked) == n + 2  # it was asked for twice


NOON = datetime(2026, 12, 23, 12, tzinfo=NY).astimezone(UTC)


def watched(server, feed, sessions=()):
    server.now, server.index["20261222"] = NOON, []
    f = feed(sessions=sessions)
    f.poll()
    f._sec.pulse.ask()
    return f


def test_a_list_that_stands_still_is_noticed(server, feed):
    server.all = [("0-26-9", NOON - timedelta(minutes=21), "424B2", "5")]
    f = watched(server, feed)
    why, since = f.health().doubt
    assert "stands still" in why and since == NOON - timedelta(minutes=21)
    assert "stands still" in f.health().problem(server.now)
    server.all = [("0-26-10", NOON - timedelta(minutes=19), "424B2", "5")]
    f._sec.pulse.ask()
    assert f.health().problem(server.now) is None


def test_a_filing_that_only_the_list_of_all_forms_has(server, feed):
    a = server.add(7, NOON - timedelta(minutes=5))
    server.hidden = {a}
    server.all = [("0-26-9", NOON, "424B2", "5"), ("0-26-8", NOON - timedelta(minutes=1), "4", "5"),
                  (a, NOON - timedelta(minutes=5), "4", "777")]  # fmt: skip
    f = watched(server, feed)
    assert a in f.health().doubt[0] and f.health().doubt[1] == NOON - timedelta(minutes=5)
    server.hidden = set()
    f.poll()
    assert f.health().doubt is None


def test_quiet_hours_and_closed_days_are_no_standstill(server, feed):
    server.all = [("0-26-9", NOON - timedelta(hours=9), "424B2", "5")]
    f = watched(server, feed, [NOON.date()])
    assert f.health().doubt
    server.now = NOON + timedelta(hours=5)
    f._sec.pulse.ask()
    assert f.health().doubt is None
    f._sessions = ()
    server.now = datetime(2026, 11, 11, 12, tzinfo=NY).astimezone(UTC)  # Veterans Day: a session, and EDGAR is closed
    f._sec.pulse.ask()
    assert f.health().doubt is None


def test_the_check_itself_must_not_fail_silently(server, feed):
    server.all = [("0-26-9", NOON, "424B2", "5")]
    f = watched(server, feed)
    server.now += timedelta(minutes=6)
    assert "last read at 12:00" in f.health().doubt[0]


def test_the_list_of_all_forms_is_read_once_a_minute(server):
    sec = Sec(lambda: httpx.Client(transport=httpx.MockTransport(server)), 1e9)
    server.all = [("0-26-9", server.now, "424B2", "5")]
    done = threading.Event()
    sec.pulse.ask = done.set
    for want in (True, False):
        sec.pulse.look()
        assert done.wait(0.2 if want else 0.05) == want
        done.clear()
    server.now += timedelta(minutes=1)
    sec.pulse.look()
    assert done.wait(0.2)


@pytest.mark.parametrize(("day", "want"), [
    (date(2026, 11, 11), True), (date(2026, 10, 12), True), (date(2028, 11, 10), True), (date(2029, 11, 12), True),
    (date(2026, 10, 5), False), (date(2026, 11, 12), False), (date(2026, 12, 26), True), (date(2026, 12, 23), False),
    (date(2026, 12, 24), True),
])  # fmt: skip
def test_days_on_which_edgar_is_closed(day, want):
    assert edgar.shut(day) == want


# --------------------------------------------------------------------------- requests


def ok(text="fine"):
    return httpx.Response(200, text=text)


@pytest.mark.parametrize("part", ["headers", "body"])
def test_an_answer_that_trickles_is_given_up(part):
    class Slow(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            try:
                if part == "body":
                    self.send_response(200)
                    self.send_header("Content-Length", "1000")
                    self.end_headers()
                for _ in range(30):
                    self.wfile.write(b"H")
                    self.wfile.flush()
                    time.sleep(0.05)
            except OSError: ...

        def log_message(self, *a): ...

    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Slow)
    s.daemon_threads = True
    threading.Thread(target=s.serve_forever, daemon=True).start()
    try:
        began = time.monotonic()
        with pytest.raises(httpx.ReadTimeout):
            Sec(lambda: httpx.Client(timeout=5), 1e9).get(f"http://127.0.0.1:{s.server_port}/", longest=0.4)
        assert time.monotonic() - began < 1
    finally:
        s.shutdown()
        s.server_close()


def test_a_second_request_goes_out_when_the_first_hangs(monkeypatch):
    monkeypatch.setattr(edgar, "HEDGE", 0.05)
    asked, let_go = [], threading.Event()

    def server(r):
        asked.append(r)
        if len(asked) == 1:
            let_go.wait(2)
        return ok()

    began = time.monotonic()
    assert way(server).get("https://x/").text == "fine"
    assert len(asked) == 2 and time.monotonic() - began < 1
    let_go.set()


def test_a_failure_is_asked_again_at_once_but_not_a_plain_no():
    for codes, want in (([503, 200], 2), ([200], 1), ([404], 1), ([400], 1), ([503, 503], 2)):
        asked, left = [], list(codes)

        def server(r, asked=asked, left=left):
            asked.append(r)
            return httpx.Response(left.pop(0), text="fine")

        if codes[-1] == 200:
            assert way(server).get("https://x/").text == "fine"
        else:
            with pytest.raises(httpx.HTTPError):
                way(server).get("https://x/")
        assert len(asked) == want


def test_after_a_total_timeout_the_connections_are_new(monkeypatch):
    made, let_go = [], threading.Event()

    def client():
        made.append(1)
        old = len(made) == 1
        return httpx.Client(transport=httpx.MockTransport(lambda r: (old and let_go.wait(2), ok())[1]))

    sec = Sec(client, 1e9)
    with pytest.raises(httpx.ReadTimeout):
        sec.get("https://x/", longest=0.1)
    assert sec.get("https://x/").text == "fine" and len(made) == 2
    let_go.set()


def test_all_requests_together_keep_to_the_limit(monkeypatch):
    monkeypatch.setattr(edgar, "HEDGE", 0.02)  # second requests count as well
    asked = []

    def server(r):
        asked.append(time.monotonic())
        return ok()

    sec = way(server, rps=50)
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(sec.get, ["https://x/"] * 12))
    asked.sort()
    assert len(asked) > 12
    assert (len(asked) - 1) / (asked[-1] - asked[0]) < 55


def test_after_a_refusal_nothing_is_asked_for_a_while():
    codes, asked = [403, 429, 429, 429, 429, 429, 200], []

    def server(r):
        asked.append(r)
        return httpx.Response(codes[len(asked) - 1])

    sec, pauses = way(server), []
    for _ in range(6):
        with pytest.raises(edgar.Refused):
            sec.get("https://x/")
        pauses.append(round(sec._shut - time.monotonic()))
        n = len(asked)
        with pytest.raises(edgar.Refused, match="silent until"):
            sec.get("https://x/")
        assert len(asked) == n and "HTTP 4" in sec.refused  # not even asked
        sec._shut = 0.0
    assert pauses == [10, 20, 40, 80, 120, 120]
    sec.get("https://x/")
    assert sec.refused == "" and sec._pause == 10


@pytest.mark.parametrize("retry", ["600", "date"])
def test_the_sec_says_how_long(retry):
    if retry == "date":
        retry = format_datetime(datetime.now(UTC) + timedelta(seconds=600), usegmt=True)
    sec = way(lambda r: httpx.Response(429, headers={"retry-after": retry}))
    with pytest.raises(edgar.Refused):
        sec.get("https://x/")
    assert 590 < sec._shut - time.monotonic() <= 600


def test_a_missing_file_is_no_refusal():
    sec = way(lambda r: httpx.Response(403, text=DENIED))
    with pytest.raises(edgar.Absent):
        sec.get("https://x/")
    assert sec.refused == "" and sec._shut == 0


def test_a_feed_that_was_replaced_writes_nothing(server, feed):
    server.add(1, SINCE)
    f = feed()
    f.drop()
    with pytest.raises(RuntimeError, match="replaced"):
        f.poll()
    assert f._db.execute("SELECT COUNT(*) FROM filings").fetchone() == (0,)
