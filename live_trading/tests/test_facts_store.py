"""The store of filings' facts against a small EDGAR in memory. All filings are invented."""

import json
from datetime import UTC, date, datetime, timedelta
from types import SimpleNamespace

import httpx
import pytest
from veyra_live import facts_reports as FP
from veyra_live import facts_store as FS

NOW = datetime(2019, 6, 14, 19, 0, tzinfo=UTC)  # 15:00 in New York
A, B = "0000000001", "0000000002"
CFO, NET = "NetCashProvidedByUsedInOperatingActivities", "NetIncomeLoss"


def ago(**kw) -> datetime:
    return NOW - timedelta(**kw)


def figures(accn: str, filed="2019-05-10") -> dict:
    def x(start, end, val):
        return {"accn": accn, "form": "10-Q", "filed": filed, "end": end, "val": val} | ({"start": start} if start else {})

    now, was = ("2019-01-01", "2019-03-31"), ("2018-01-01", "2018-03-31")
    tags = {CFO: [x(*now, 10), x(*was, 8)], NET: [x(*now, 4), x(*was, 3)], "Assets": [x(None, "2019-03-31", 100)]}
    return {"facts": {"us-gaap": {k: {"units": {"USD": v}} for k, v in tags.items()}}}


class Edgar:
    """``Sec.get``: pages by a part of their address. An exception is raised, a list gives its elements one by one."""

    def __init__(self, **pages):
        self.pages, self.asked = pages, []

    def get(self, url, read=lambda a: a, longest=None):
        self.asked.append(url)
        x = next((v for k, v in self.pages.items() if k in url), httpx.ConnectError("away"))
        if isinstance(x, list):
            x = x.pop(0) if len(x) > 1 else x[0]
        if isinstance(x, Exception):
            raise x
        body = json.dumps(x).encode() if isinstance(x, dict) else x
        return read(SimpleNamespace(body=body, text=body.decode()))


@pytest.fixture
def store(tmp_path, monkeypatch):
    monkeypatch.setattr(FS, "now", lambda: NOW)

    def make(ciks=(A, B), **pages):
        f = FS.FilingFacts(ciks, Edgar(**pages), tmp_path)
        made.append(f)
        return f

    made = []
    yield make
    for f in made:
        f.close()


def filed(accn, cik=A, form="8-K", items=("2.02", "9.01"), at=None):
    return SimpleNamespace(accn=accn, cik=cik, form=form, items=items, at=at or ago(hours=8))


RELEASE = (b"<DOCUMENT>\n<TYPE>EX-99.1\n<TEXT>\n<p>Conference call at 10:00 a.m. ET today.</p><p>" + b"word " * 200
           + b"</p></TEXT>\n</DOCUMENT>\n</SEC-DOCUMENT>\n")  # fmt: skip


def test_several_at_once_are_read_like_one_by_one(store):
    f = store(**{f"/1/r{i}.txt": RELEASE for i in range(5)} | {"/1/bad.txt": b"half a filing"})
    f.at_once = 3
    f.note([filed(f"r{i}") for i in range(5)] + [filed("bad")])
    f.poll()
    assert {r.accn for r in f.releases()} == {f"r{i}" for i in range(5)} and f.wanted() == 1 and f.unread(ago(days=1)) == {(A, False)}


def test_a_release_is_read_once_and_kept(store):
    f = store(**{"/1/r1.txt": RELEASE})
    f.note([filed("r1"), filed("x", items=("8.01",)), filed("y", form="8-K/A"), filed("z", cik="0000000009")])
    assert f.unread(ago(days=1)) == {(A, False)}
    f.poll()
    f.note([filed("r1")])
    f.poll()
    assert len(f._sec.asked) == 1 and not f.unread(ago(days=1))
    again = store()  # after a restart
    (r,) = again.releases()
    assert (r.accn, r.cik, r.at, r.start, r.sure) == ("r1", A, ago(hours=8), datetime(2019, 6, 14, 10), True)


def test_what_does_not_answer_stays_pending(store):
    f = store(**{"/1/r1.txt": [httpx.ConnectError("away"), RELEASE[:-30], RELEASE]})
    f.note([filed("r1")])
    f.poll()
    f.poll()
    assert f.releases() == [] and f.unread(ago(days=1)) == {(A, False)}  # half a filing is no answer either
    f.poll()
    assert len(f.releases()) == 1


def test_a_report_waits_for_its_figures(store):
    f = store(**{f"companyfacts/CIK{A}": [figures("older"), figures("q1")]})
    f._add([("q1", A, "10-Q", ago(hours=2))])
    f.poll()
    assert f.reports() == [] and f.unread(ago(days=1)) == {(A, True)}
    f.poll()
    (r,) = f.reports()
    assert (r.accn, r.form, r.at, r.end, r.c) == ("q1", "10-Q", ago(hours=2), date(2019, 3, 31), pytest.approx(0.01))


def company(*rows) -> dict:
    keys = ("accessionNumber", "form", "acceptanceDateTime", "items")
    return {"filings": {"recent": {k: [r[i] for r in rows] for i, k in enumerate(keys)}}}


def test_what_was_filed_before_we_started(store):
    t = "2019-05-10T20:05:11.000Z"
    page = company(("r1", "8-K", t, "2.02,9.01"), ("x", "8-K", t, "5.02"), ("q1", "10-Q", t, ""), ("4", "4", t, ""),
                   ("old", "8-K", "2019-03-01T20:05:11.000Z", "2.02"))  # fmt: skip
    f = store(**{f"submissions/CIK{A}": page, f"submissions/CIK{B}": [httpx.ConnectError("away"), company()]})
    assert f.catch_up() == [B]
    assert f.unread(ago(days=100)) == {(A, False), (A, True)}
    assert f.catch_up() == []  # only the one that is missing
    assert [u[-15:-5] for u in f._sec.asked] == [A, B, B]


def test_only_enough_of_the_old_reports_are_read(store, monkeypatch):
    monkeypatch.setattr(FS, "ENOUGH", 2)
    f = store(**{f"companyfacts/CIK{A}": figures("q")})
    monkeypatch.setattr(FP, "read", lambda accn, cik, form, at, table: FP.Report(accn, cik, form, at, date(2019, 3, 31), 0.0))
    f._add([(f"q{i}", A, "10-Q", ago(days=2 + i)) for i in range(5)])
    f.poll(budget=1e9)
    assert len(f.reports()) == 5  # in the first round nothing is known yet
    f._add([("new", A, "10-Q", ago(hours=1)), ("older", A, "10-Q", ago(days=9))])
    f.poll()
    assert {r.accn for r in f.reports()} >= {"new"} and f.unread(ago(days=30)) == {(A, True)}


def test_the_list_of_new_reports(monkeypatch):
    def line(i, form="10-Q"):
        return SimpleNamespace(accn=f"{form}{i}", cik="1", form=form, accepted=ago(minutes=i))

    pages = {("10-Q", 0): [line(i) for i in range(100)], ("10-Q", 90): [line(i) for i in range(90, 190)], ("10-K", 0): [line(5, "10-K/A")]}
    monkeypatch.setattr(FS.edgar, "page", lambda sec, url, start: (NOW, pages.get(("10-Q" if "type=10-Q" in url else "10-K", start), [])))
    got = FS.new_reports(None, ago(minutes=120))
    assert len(got) == 121 and got[0] == ("10-Q0", A, "10-Q", NOW)


def test_a_night_without_the_sec_loses_nothing(store):
    f = store(**{"/1/r1.txt": [httpx.ConnectError("away")] * 30 + [RELEASE]})
    f.note([filed("r1")])
    for _ in range(FS.TRIES + 10):
        f.poll()
    assert f.unread(ago(days=1)) == {(A, False)}
    f.poll()
    assert len(f.releases()) == 1


def test_a_report_that_never_gets_figures_is_settled_after_a_day(store):
    f = store(**{f"companyfacts/CIK{A}": figures("other"), f"companyfacts/CIK{B}": figures("other")})
    f._add([("old", A, "10-Q", ago(days=2)), ("new", B, "10-Q", ago(hours=2))])
    f.poll()
    assert [(r.accn, r.c) for r in f.reports()] == [("old", None)] and f.unread(ago(days=5)) == {(B, True)}


def test_one_odd_filing_does_not_keep_the_others_from_being_read(store, monkeypatch):
    read = FS.FR.read

    def odd(accn, *a):
        if accn == "r1":
            raise ZeroDivisionError
        return read(accn, *a)

    monkeypatch.setattr(FS.FR, "read", odd)
    f = store(**{"/1/r": RELEASE})
    f.note([filed("r1"), filed("r2")])
    f.poll()
    assert [r.accn for r in f.releases()] == ["r2"]
