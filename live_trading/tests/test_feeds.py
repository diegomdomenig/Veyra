"""The threads around the two feeds: nothing may be silent, nothing may wait, and the old must not disturb the new."""

import sys
import threading
import time
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from test_edgar import SINCE, Edgar, way  # noqa: E402
from veyra_live import edgar, feeds, news  # noqa: E402
from veyra_live.edgar import Form4Feed  # noqa: E402
from veyra_live.model import InsiderBuy, NewsEvent  # noqa: E402
from veyra_live.settings import NY  # noqa: E402


def ny(h, m, s=0):
    return datetime(2026, 12, 23, h, m, s, tzinfo=NY).astimezone(UTC)


class Clock:
    at = ny(11, 0)


@pytest.fixture
def clock(monkeypatch):
    c = Clock()
    for m in (feeds, news, edgar):
        monkeypatch.setattr(m, "now", lambda: c.at)
    monkeypatch.setattr(feeds.Filings, "every", (0.01, 0.01))
    monkeypatch.setattr(feeds.Stories, "every", (0.01, 0.01))
    return c


def until(f, seconds=2.0):
    end = time.monotonic() + seconds
    while not f():
        assert time.monotonic() < end, "it did not happen"
        time.sleep(0.005)


def buy(accn, at):
    return InsiderBuy(accn, "1", "2", at, 1e5, "cxo")


class Fake:
    """A feed that polls until ``how`` says otherwise. ``made``: all there were."""

    made: list = []
    how = "well"

    def __init__(self, *a, **k):
        self.n, self.dropped, self.woken = 0, False, threading.Event()
        self.missed, self.unreadable, self.late, self.ends = 0, 0, 0, []
        self.trouble, self.pending, self.failing, self.refused = {}, 0, {}, ""
        type(self).made.append(self)

    def __enter__(self):
        return self

    def __exit__(self, *a): ...

    def poll(self, budget=None):
        if type(self).how == "raises":
            raise OSError("disk I/O error")
        if type(self).how == "dies":
            raise SystemExit
        if type(self).how == "hangs":
            self.woken.wait(5)
        self.n += 1

    def drop(self):
        self.dropped = True


class Forms(Fake):
    made: list = []

    def health(self):
        x = self.trouble.get("filings")
        return edgar.Health(edgar.now(), None, self.pending, self.unreadable, self.missed, (), x, "", self.refused)

    def events(self):
        return [buy(f"{len(self.made)}-{self.n}", edgar.now())]

    def loose_ends(self):
        return self.ends


class News(Fake):
    made: list = []

    def health(self):
        at = news.now()
        good = {s: at for s in news.SOURCES if s not in self.failing}
        return news.Health(at, {"articles": at}, self.failing, self.late, 4.0, self.unreadable, self.missed, good,
                           self.trouble, self.refused)  # fmt: skip

    def events(self, back):
        return [NewsEvent("article", "id", back + timedelta(hours=1))]

    def results(self):
        return ["an 8-K"]

    def revised(self):
        return {"7"}


@pytest.fixture
def filings(clock, monkeypatch):
    monkeypatch.setattr(feeds, "Form4Feed", Forms)
    yield from start(Forms, lambda: feeds.Filings(SINCE, []))


@pytest.fixture
def stories(clock, monkeypatch):
    monkeypatch.setattr(feeds, "NewsFeed", News)
    yield from start(News, lambda: feeds.Stories(SINCE, SINCE - timedelta(days=9), {}, {}, []))


def start(kind, make):
    kind.made, kind.how = [], "well"
    f = make()
    until(lambda: f.fresh_at)
    yield f
    kind.how = "well"
    f.close()
    for x in kind.made:
        x.woken.set()


@pytest.fixture(params=["filings", "stories"])
def either(request, clock):
    return request.getfixturevalue(request.param), {"filings": Forms, "stories": News}[request.param]


# ---- threads


def test_all_is_well(either, clock):
    f, _ = either
    assert f.fresh_at == clock.at and f.check(clock.at) == "" and f.events(SINCE - timedelta(days=30))


@pytest.mark.parametrize("how", ["raises", "hangs", "dies"])
@pytest.mark.filterwarnings("ignore::pytest.PytestUnhandledThreadExceptionWarning")
def test_a_feed_that_stops_is_told(either, clock, how, caplog):
    f, kind = either
    kind.how = how
    time.sleep(0.05)
    first, clock.at = f.fresh_at, clock.at + timedelta(seconds=70)
    f.check(clock.at)
    assert "no complete picture for 70 s" in caplog.text and "not complete" not in f.check(clock.at)
    clock.at += timedelta(seconds=120)
    began = time.monotonic()
    said = f.check(clock.at)
    assert "not complete since 11:00:00" in said and f.fresh_at == first
    clock.at += timedelta(seconds=30)
    assert "not complete since 11:00:00" in f.check(clock.at)  # the same words, or the engine would tell each anew
    assert time.monotonic() - began < 0.5


@pytest.mark.parametrize(("at", "age", "told"), [
    ((9, 18), 60, False), ((9, 21), 44, False), ((9, 21), 46, True), ((9, 29), 60, False), ((9, 29), 181, True)])  # fmt: skip
def test_near_the_open_less_is_too_old(either, clock, at, age, told):
    f, kind = either
    clock.at = ny(*at)
    until(lambda: f.fresh_at == clock.at)
    kind.how = "raises"
    time.sleep(0.1)
    assert ("not complete" in f.check(clock.at + timedelta(seconds=age))) == told


@pytest.mark.filterwarnings("ignore::pytest.PytestUnhandledThreadExceptionWarning")
def test_a_dead_thread_is_replaced_at_once(either, clock):
    f, kind = either
    old, events = f._reader, f.events(SINCE - timedelta(days=30))
    kind.how = "dies"
    until(lambda: not old.is_alive())
    kind.how = "well"
    said = f.check(clock.at)
    assert "is dead: a new one started at 11:00:00" in said
    assert f.fresh_at and len(f.events(SINCE - timedelta(days=30))) == len(events)  # the last picture is still there
    clock.at += timedelta(seconds=30)
    until(lambda: f.fresh_at == clock.at)
    assert len(kind.made) == 2


def test_a_hanging_thread_is_replaced_without_waiting_and_cannot_disturb(either, clock, monkeypatch):
    f, kind = either
    monkeypatch.setattr(feeds, "HUNG", (0.15, 0.15))
    old, kind.how = kind.made[0], "hangs"
    time.sleep(0.05)
    assert f.check(clock.at) == ""  # it may just be slow
    time.sleep(0.2)
    kind.how = "well"
    began, said = time.monotonic(), f.check(clock.at)
    assert "has hung for" in said and time.monotonic() - began < 0.1
    clock.at += timedelta(seconds=30)
    until(lambda: f.fresh_at == clock.at)
    assert old.dropped and len(kind.made) == 2
    n, picture = old.n, f._reader.picture
    old.trouble["filings"] = "from the grave", clock.at - timedelta(hours=1)
    old.woken.set()
    until(lambda: old.n > n)  # it woke up, and ended
    until(lambda: f._reader.picture is not picture)
    assert "grave" not in f.warning and f.fresh_at == clock.at
    assert old.n == n + 1


def test_a_busy_feed_does_not_count_as_hanging(clock, monkeypatch):
    """Catching up can take minutes: what counts is that requests are answered."""
    monkeypatch.setattr(feeds, "HUNG", (0.15, 0.15))
    monkeypatch.setattr(feeds, "Form4Feed", Forms)
    monkeypatch.setattr(Forms, "moved", 0.0, raising=False)
    Forms.made, Forms.how = [], "hangs"
    f = feeds.Filings(SINCE, [])
    until(lambda: Forms.made)
    for _ in range(8):
        Forms.made[0].moved = time.monotonic()
        assert f.check(clock.at) == ""
        time.sleep(0.04)
    f.close()
    Forms.made[0].woken.set()
    assert len(Forms.made) == 1


def test_a_feed_that_cannot_even_start(clock, monkeypatch):
    def broken(*a, **k):
        raise OSError("database is locked")

    monkeypatch.setattr(feeds, "Form4Feed", broken)
    f = feeds.Filings(SINCE, [])
    assert f.fresh_at is None and f.check(clock.at) == ""
    assert "filings not read yet" in f.check(clock.at + timedelta(seconds=181))
    f.close()


def test_a_closed_feed_is_not_started_again(either, clock):
    f, kind = either
    f.close()
    until(lambda: not f._reader.is_alive())
    assert f.check(clock.at) == "" and len(kind.made) == 1


def test_near_the_open_it_looks_more_often(monkeypatch):
    c = Clock()
    monkeypatch.setattr(feeds, "now", lambda: c.at)
    paces = {}
    for name, every in (("filings", feeds.POLL), ("news", feeds.POLL_NEWS)):
        r = feeds.Reader(name, None, None, every, feeds.Picture())
        for at in (ny(9, 19, 59), ny(9, 20), ny(9, 27, 59), ny(9, 28)):
            c.at = at
            paces.setdefault(name, []).append(r._pause())
    assert paces == {"filings": [15, 3, 3, 15], "news": [5, 1, 1, 5]}


# ---- what is said


def test_filings_that_are_in_doubt_were_not_fresh_before_either(filings, clock):
    clock.at += timedelta(minutes=1)
    until(lambda: filings.fresh_at == clock.at)
    since = clock.at - timedelta(minutes=12)
    Forms.made[0].trouble["filings"] = "EDGAR stands still", since
    until(lambda: filings.fresh_at == since)
    assert "EDGAR stands still" in filings.check(clock.at) and "not complete since" in filings.check(clock.at)


def test_counts_are_told_once_each(filings, stories, clock, monkeypatch):
    a, b = Forms.made[0], News.made[0]
    a.missed, a.ends = 2, ["0-26-5 (unreadable: broken)"]
    b.missed, b.late, b.unreadable = 1, 1, 3
    until(lambda: "2 Forms 4 were never" in filings.warning and "3 news records" in stories.warning)
    assert "0-26-5" in filings.check(clock.at)
    said = stories.check(clock.at)
    assert "1 8-Ks were never" in said and "1 articles reached us more than 5 minutes" in said
    b.late, a.ends = 2, ["0-26-5 (unreadable: broken)", "0-26-6 (lost: HTTP 404)"]
    until(lambda: "2 articles" in stories.warning and "0-26-6" in filings.warning)
    monkeypatch.setattr(feeds, "TOLD", 0)
    assert filings.check(clock.at) == stories.check(clock.at) == ""  # not all day long
    monkeypatch.setattr(feeds, "TOLD", 315)
    b.late = 3  # with 2 that is told already: the next time it is at 4
    time.sleep(0.05)
    assert "3 articles" not in stories.check(clock.at)


def test_trouble_and_loose_ends_are_both_told(filings, clock):
    x = Forms.made[0]
    x.ends, x.refused = ["0-26-5 (pending: HTTP 503)"], "the SEC refuses our requests"
    x.trouble["filings"] = "EDGAR stands still", clock.at
    until(lambda: all(t in filings.warning for t in ("0-26-5", "refuses", "stands still")))


def test_too_many_filings_on_the_way_are_not_a_complete_picture(filings, clock):
    Forms.made[0].pending = feeds.PENDING + 1
    time.sleep(0.05)
    first, clock.at = filings.fresh_at, clock.at + timedelta(minutes=1)
    time.sleep(0.05)
    assert filings.fresh_at == first


def test_each_source_of_the_news_has_its_own_age(stories, clock):
    x, first = News.made[0], clock.at
    x.failing = {"filings": "HTTP 503"}
    x.trouble = {"earnings": ("the earnings calendar has 90 records, it had 100", clock.at)}
    time.sleep(0.05)
    clock.at += timedelta(minutes=4)
    until(lambda: stories.fresh("articles") == clock.at)
    assert stories.fresh("filings") == stories.fresh("earnings") == first == stories.fresh_at
    said = stories.check(clock.at)
    assert "news not complete since 11:00:00 (filings: HTTP 503)" in said and "it had 100" in said
    assert stories.revised() == {"7"} and stories.delay == 4.0


# ---- with the real feed


def test_the_real_feed_behind_a_dead_server(clock, monkeypatch, tmp_path):
    """The server goes silent in the middle of the session, and comes back."""
    server = Edgar(clock.at)
    server.add(1, clock.at - timedelta(minutes=5))
    server.add(9, clock.at - timedelta(days=4))
    down = threading.Event()

    def answer(r):
        server.now = clock.at
        if down.is_set():
            raise httpx.ReadTimeout("silent")
        return server(r)

    sec = way(answer)
    monkeypatch.setattr(feeds, "Form4Feed", lambda since, sessions: Form4Feed(since, tmp_path, sec, sessions=sessions))
    f = feeds.Filings(SINCE, [date(2026, 12, 22), date(2026, 12, 23)])
    until(lambda: f.fresh_at)
    assert len(f.events(SINCE)) == 1
    down.set()
    time.sleep(0.05)
    clock.at += timedelta(minutes=5)
    time.sleep(0.1)
    assert "filings not complete since 11:00:00 (ReadTimeout)" in f.check(clock.at)
    server.add(2, clock.at - timedelta(minutes=1))
    down.clear()
    until(lambda: len(f.events(SINCE)) == 2 and f.fresh_at == clock.at)
    assert f.check(clock.at) == ""
    f.close()


# ------------------------------------------------------------------- releases and reports


class Store:
    """In place of ``FilingFacts``, with research's nothing in it."""

    made: list = []

    def __init__(self, ciks):
        self.noted, self.polls, self.asked, self.down = [], 0, 0, False
        type(self).made.append(self)

    def __enter__(self):
        return self

    def __exit__(self, *a): ...

    def drop(self): ...

    def note(self, filings):
        self.noted = list(filings)

    def note_reports(self, since):
        self.asked += 1
        if self.down:
            raise ValueError("unknown layout")

    def poll(self, budget):
        self.polls += 1

    releases = reports = lambda self: [self.polls]

    def unread(self, since):
        return frozenset({("1", True)})


@pytest.fixture
def papers(clock, monkeypatch):
    Store.made = []
    monkeypatch.setattr(feeds, "_Papers", Store)
    monkeypatch.setattr(feeds.Papers, "every", (0.01, 0.01))
    told = SimpleNamespace(at=clock.at, fresh=lambda s: told.at, filings=lambda: ("an 8-K",))
    p = feeds.Papers(ny(16, 0) - timedelta(days=1), {"1"}, told)
    p.told = told
    yield p
    p.close()


def test_papers_are_as_fresh_as_the_list_of_8ks(papers, clock):
    until(lambda: papers.releases)
    assert papers.fresh_at == clock.at and papers.unread == {("1", True)} and Store.made[0].noted == ["an 8-K"]
    assert papers.check(clock.at) == ""
    papers.told.at = ny(10, 50)
    until(lambda: papers.fresh_at == ny(10, 50))
    assert "releases and reports not complete since 10:50" in papers.check(clock.at)


def test_papers_leave_edgar_alone_near_the_open(papers, clock):
    until(lambda: papers.releases)
    clock.at = papers.told.at = ny(9, 25)
    until(lambda: papers.fresh_at == clock.at)
    n = Store.made[0].polls
    time.sleep(0.05)
    assert Store.made[0].polls == n and papers.check(clock.at) == ""


def test_a_list_of_reports_that_fails_makes_papers_old(papers, clock, monkeypatch):
    until(lambda: papers.releases)
    Store.made[0].down = True
    monkeypatch.setattr(feeds, "REPORTS_EVERY", 0)
    clock.at = papers.told.at = ny(11, 5)
    until(lambda: papers._reader.picture.failing)
    time.sleep(0.03)
    assert papers.fresh_at < ny(11, 5) and "unknown layout" in papers.check(clock.at)
