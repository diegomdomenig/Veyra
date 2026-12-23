"""``news.py`` on invented items: what becomes which event, and a feed that loses nothing."""

import math
import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import news  # noqa: E402
from veyra_live.model import Norm  # noqa: E402

DAY = datetime(2026, 11, 10, 13, 0, tzinfo=UTC)  # a Tuesday, 08:00 in New York
SESSIONS = [date(2026, 11, d) for d in (2, 3, 4, 5, 6, 9, 10, 11, 12, 13)]
NAMES = {"AAA": "id-a", "BBB": "id-b", "BR.B": "id-br"}


def stamp(t):
    return f"{t.astimezone(UTC):%Y-%m-%dT%H:%M:%SZ}"


def raw(i, minutes=0.0, tickers=("AAA",), channels=("news",), title="Something", revised=0.0):
    at = DAY + timedelta(minutes=minutes)
    return {"benzinga_id": i, "published": stamp(at), "title": title, "tickers": list(tickers),
            "last_updated": stamp(at + timedelta(minutes=revised)), "channels": list(channels)}  # fmt: skip


def told(*raws, kind=None):
    e = news.article_events([news.read_article(r) for r in raws], lambda t, _: NAMES.get(t))
    return [x for x in e if kind in (None, x.kind)]


# ---- articles


def test_story_and_article_count_all_tickers_but_only_known_names_have_events():
    e = told(raw(1, tickers=["AAA", "TSX:AAA"], channels=["guidance", "earnings"]))
    assert [(x.kind, x.security_id, x.value) for x in e] == [("article", "id-a", 2), ("story", "id-a", 2)]
    assert e[1].tag == "guidance" and e[1].flag and e[1].ref == "1" and e[1].at == DAY
    assert [x.kind for x in told(raw(1, tickers=["AAA", "X", "Y"]))] == ["article"]  # a round-up


def test_share_classes_are_written_like_massive_and_count_once():
    assert [x.security_id for x in told(raw(1, tickers=["BR-B", "br.b"]), kind="article")] == ["id-br"]


def test_first_story_in_24_hours():
    e = told(raw(1), raw(2, 24 * 60), raw(3, 48 * 60 + 1), raw(4, 48 * 60 + 1), kind="story")
    assert [x.flag for x in e] == [True, False, True, False]
    # analyst items and lists are no stories, so they do not count as an earlier one either
    e = told(raw(1, channels=["markets"]), raw(2, 5, channels=["price target"]), raw(3, 9), kind="story")
    assert [(x.ref, x.flag) for x in e] == [("3", True)]


def test_late_revision_is_no_trigger_but_an_earlier_story():
    e = told(raw(1, revised=31), raw(2, 60), raw(3, 70, ["BBB"], revised=30))
    assert [(x.kind, x.ref) for x in e] == [
        ("article", "1"), ("article", "2"), ("story", "2"), ("article", "3"), ("story", "3")]  # fmt: skip
    assert [x.flag for x in e if x.kind == "story"] == [False, True]


def test_lists_are_news_but_no_stories():
    e = told(raw(1, channels=["movers", "fda"]))
    assert [(x.kind, x.tag) for x in e] == [("article", ""), ("list", "fda")]
    assert [x.kind for x in told(raw(1, channels=["markets"]))] == ["article"]


def test_escaped_channel():
    assert told(raw(1, channels=["m&amp;a"]), kind="story")[0].tag == "m&a"


@pytest.mark.parametrize(
    "title, want",
    [
        ("Foo & Co. Securities Downgrades Acme to Sell", (-1, "foo")),
        ("UPDATE: F.O.O. Bar Upgrades Acme to Buy", (1, "foobar")),
        ("Foo Maintains Acme at Buy, Raises PT to $5", (0, "foo")),
        ("Acme shares fall after a downgrade", (0, "")),
    ],
)
def test_ratings_come_from_the_headline(title, want):
    assert news.rating(title) == want
    e = told(raw(1, channels=["analyst ratings"], title=title), kind="rating")
    assert [(x.side, x.tag) for x in e] == ([want] if want[0] else [])


def test_ratings_need_the_channel_and_a_single_ticker():
    t = "Foo Upgrades Acme to Buy"
    assert not told(raw(1, title=t), kind="rating")
    assert not told(raw(1, channels=["analyst color"], title=t), kind="rating")
    assert not told(raw(1, tickers=["AAA", "ZZZ"], channels=["upgrades"], title=t), kind="rating")


def test_one_rating_per_broker_and_session():
    def r(i, m, broker="Foo", what="Upgrades"):
        return raw(i, m, channels=["upgrades"], title=f"{broker} {what} Acme to Hold")

    e = told(r(1, 0), r(2, 5), r(3, 6, "Bar"), r(4, 7, what="Downgrades"), r(5, 8 * 60), kind="rating")
    # the fifth is of 16:00, so of the next session
    assert [x.ref for x in news.once(e, SESSIONS)] == ["1", "3", "4", "5"]


# ---- filings


def entry(accn, cik, at, form="8-K", items=("2.02", "9.01")):
    lines = "".join(f"&lt;br&gt;Item {i}: Some words\n" for i in items)
    return (f'<entry><title>{form} - ACME (000) (Filer)</title><link href="https://www.sec.gov/Archives/edgar'
            f'/data/{cik}/1/{accn}-index.htm"/><summary type="html">{lines}</summary>'
            f'<updated>{at.isoformat()}</updated><category term="{form}"/>'
            f"<id>urn:tag:sec.gov,2008:accession-number={accn}</id></entry>")  # fmt: skip


def atom(entries, made):
    return f"<feed><updated>{made.isoformat()}</updated>{''.join(entries)}</feed>"


def test_filing_events():
    text = atom([entry("0-26-1", 11, DAY), entry("0-26-2", 11, DAY, "8-K/A"),
                 entry("0-26-3", 11, DAY, "8-K12B"), entry("0-26-4", 99, DAY)], DAY)  # fmt: skip
    made, f = news.read_filings(text)
    e = news.filing_events(f, {"0000000011": ["id-a", "id-b"]}, ["0000000011"])
    assert made == DAY
    assert [(x.kind, x.security_id, x.ref) for x in e] == [
        ("article", "id-a", "0-26-1"), ("8-K", "id-a", "0-26-1"),
        ("article", "id-b", "0-26-1"), ("8-K", "id-b", "0-26-1"),
        ("article", "id-a", "0-26-2"), ("article", "id-b", "0-26-2")]  # fmt: skip
    assert e[1].flag and e[1].tag == "2.02,9.01"
    with pytest.raises(ValueError, match="layout"):
        news.read_filings("<feed><entry>new design</entry></feed>")


def test_joint_filing_counts_for_the_main_company():
    f = [news.Filing("0000000033-26-1", c, "8-K", DAY, ()) for c in ("0000000011", "0000000022")]
    ciks = {"0000000011": ["sub"], "0000000022": ["parent"]}
    assert {x.security_id for x in news.filing_events(f, ciks, ["0000000022"])} == {"parent"}
    assert {x.security_id for x in news.filing_events(f, ciks, [])} == {"sub"}


# ---- results


def result(i="r1", ticker="AAA", day="2026-11-10", time="08:00:00", x=5.0):
    return {"benzinga_id": i, "ticker": ticker, "date": day, "time": time, "eps_surprise_percent": x}


def releases(raws, filings=()):
    return news.release_events([news.read_release(r) for r in raws], filings,
                               lambda t, _: NAMES.get(t), {"0000000011": ["id-a"]})  # fmt: skip


def test_release_is_at_new_york_time():
    (e,) = releases([result(x=-2.5)])
    assert (e.at, e.side, e.value, e.tag) == (DAY, -1, -2.5, "bz")
    (e,) = releases([result(day="2026-07-01", x=None)])  # daylight saving; no numbers yet
    assert e.at == datetime(2026, 7, 1, 12, tzinfo=UTC) and e.side == 0 and math.isnan(e.value)


def test_release_without_a_time_takes_that_of_the_8k():
    def f(at, items=("2.02",)):
        return news.Filing("0-26-1", "0000000011", "8-K", at, items)

    near, far = f(DAY - timedelta(hours=20)), f(DAY + timedelta(days=3))
    (e,) = releases([result(time="00:00:00")], [far, near, f(DAY, ("9.01",))])
    assert (e.at, e.tag) == (near.at, "sec")
    assert not releases([result(time="00:00:00")], [far])
    assert not releases([result(time=None)])


# ---- the feed


class World:
    """Massive and EDGAR, with a clock of their own."""

    def __init__(self):
        self.now = DAY
        self.articles, self.results = [raw(1, -600), raw(2, -5)], [result(day="2026-11-09")]
        self.filings = [entry("0-26-1", 11, DAY - timedelta(hours=30))]  # newest first
        self.down: set[str] = set()
        self.asked = []

    def fetch(self, path, params):
        self.asked.append((path, params))
        if path in self.down:
            raise ConnectionError("Massive is down")
        if "earnings" in path:
            return self.results
        return [r for r in self.articles if r["published"] >= params["published.gte"]]

    def sec(self, request):
        if "sec" in self.down:
            return httpx.Response(503)
        a = int(request.url.params["start"])
        return httpx.Response(200, text=atom(self.filings[a : a + 100], self.now))


@pytest.fixture
def world(monkeypatch):
    w = World()
    monkeypatch.setattr(news, "now", lambda: w.now)
    monkeypatch.setattr(news, "SEC_WAIT", 0.0)
    return w


def feed(w, folder):
    a = Norm("id-a", "AAA", "AAA", "0000000011", True, 1, 1.0, 0.0, None, 1.0, 1.0, 1.0, 1.0, 1.0, False)
    since = datetime(2026, 11, 9, 15, 59, tzinfo=news.NY)
    return news.NewsFeed(since, {"id-a": a}, {"0000000011": [a]}, SESSIONS, folder, w.fetch,
                         httpx.Client(transport=httpx.MockTransport(w.sec)))  # fmt: skip


def refs(events, kind="article"):
    return [e.ref for e in events if e.kind == kind]


def test_catch_up_then_only_new_items(world, tmp_path):
    with feed(world, tmp_path) as f:
        assert f.fresh_at is None and "not been read" in f.health().problem()
        assert refs(f.poll()) == ["1", "2"]
        assert f.poll() == []
        assert f.fresh_at == DAY and f.health().problem() is None
        world.now += timedelta(minutes=1)
        world.articles.append(raw(3, 0.5))
        world.filings.insert(0, entry("0-26-2", 11, world.now))
        (a, k) = (e for e in f.poll() if e.kind in ("story", "8-K"))
        assert (a.ref, a.seen, a.flag) == ("3", world.now, False) and k.ref == "0-26-2"
        assert f.health().delay == 30.0


def test_late_article_and_late_filing_are_found(world, tmp_path):
    world.filings = [entry(f"0-26-{i}", 99, DAY - timedelta(minutes=i)) for i in range(250)]
    with feed(world, tmp_path) as f:
        f.poll()
        world.now += timedelta(seconds=30)
        world.articles.append(raw(3, -90))
        # accepted in the evening, published now: far down in the list
        world.filings.insert(220, entry("0-26-900", 11, DAY - timedelta(hours=10)))
        assert refs(f.poll()) == ["3"]
        assert f.health().late == 1
        assert refs(f.poll()) == ["0-26-900"]
        # older than two hours: found when the whole window is read again
        world.articles.append(raw(4, -300))
        assert refs(f.poll()) == []
        world.now += timedelta(minutes=5)
        assert refs(f.poll()) == ["4"]


def test_catch_up_of_filings_goes_back_to_since_and_reports_a_gap(world, tmp_path):
    since = DAY - timedelta(hours=16)
    world.filings = [entry(f"0-26-{i}", 11, DAY - timedelta(minutes=2 * i)) for i in range(600)]
    with feed(world, tmp_path) as f:
        got = [e for e in f.poll() if e.kind == "8-K"]
        assert len(got) == 1 + (DAY - since).total_seconds() // 120
    world.filings = world.filings[:150]
    with feed(world, tmp_path / "b") as f:
        f.poll()
        assert "may be missing" in f.health().problem()


def test_failure_is_visible_and_made_up_for(world, tmp_path):
    with feed(world, tmp_path) as f:
        f.poll()
        world.down = {"/benzinga/v2/news", "sec"}
        world.articles.append(raw(3, 1))
        world.now += timedelta(hours=3)
        assert f.poll() == []
        h = f.health()
        assert h.failing == {"articles": "Massive is down", "filings": "HTTP 503"}
        assert h.last_poll == DAY and "10800 s ago" in h.problem(world.now)
        world.down = set()
        assert refs(f.poll()) == ["3"]
        assert f.health().failing == {} and f.fresh_at == world.now
        assert f.health().late == 0  # we were away, it was not late


def test_a_broken_record_does_not_cost_the_others(world, tmp_path):
    world.articles.append(raw(3) | {"published": "yesterday"})
    with feed(world, tmp_path) as f:
        assert refs(f.poll()) == ["1", "2"]
        assert f.health().unreadable == 1 and f.health().problem() is None
        world.articles = [{"id": 1, "published": "2099"}]
        world.now += timedelta(minutes=5)
        f.poll()
        assert f.health().failing == {"articles": "unknown layout"}


def test_restart_remembers_when_something_was_seen(world, tmp_path):
    with feed(world, tmp_path) as f:
        f.poll()
    world.now += timedelta(hours=1)
    with feed(world, tmp_path) as f:
        e = f.poll()
        assert refs(e) == ["1", "2"] and {x.seen for x in e if x.kind != "release"} == {DAY}


def test_a_changed_article(world, tmp_path):
    with feed(world, tmp_path) as f:
        f.poll()
        world.now += timedelta(minutes=1)
        world.articles[1] = raw(2, -5, channels=["fda"], revised=5)
        assert f.poll() == []  # the same event, with a new meaning
        (e,) = (x for x in f.events() if x.kind == "story" and x.ref == "2")
        assert e.tag == "fda" and e.seen == world.now
        assert f.revised() == set()
        world.articles[1] = raw(2, -5, channels=["fda"], revised=45)
        f.poll()
        assert f.revised() == {"2"} and refs(f.events(), "story") == ["1"]


def test_results_wait_for_their_time_and_follow_the_calendar(world, tmp_path):
    world.results = [result(time="08:30:00", x=None), result("r2", day="2026-11-04")]
    with feed(world, tmp_path) as f:
        assert refs(f.poll(), "release") == []
        assert refs(f.events(DAY - timedelta(days=9)), "release") == ["r2"]
        world.now += timedelta(minutes=31)
        (e,) = f.poll()
        assert e.ref == "r1" and math.isnan(e.value)
        world.results[0] = result(time="16:05:00", x=None)  # put off
        world.now += timedelta(minutes=1)
        f.poll()
        assert refs(f.events(), "release") == []


def test_silence_on_a_weekday_morning_is_a_problem(world, tmp_path):
    with feed(world, tmp_path) as f:
        world.now += timedelta(minutes=9)
        f.poll()
        assert f.health().problem() is None
        world.now += timedelta(minutes=2)  # the trades of the morning must not rest on a silent feed
        f.poll()
        assert "no article since 07:55" in f.health().problem()
        saturday = datetime(2026, 11, 14, 14, tzinfo=UTC)
        assert f.health().problem(saturday, max_age=math.inf) is None
