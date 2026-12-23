"""The news trades of a session: which news and names reach the rule, and the look back after the close."""

import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live.decide_news import Need, Stale  # noqa: E402
from veyra_live.desk import Desk  # noqa: E402
from veyra_live.model import NewsEvent, Norm, minute_known  # noqa: E402
from veyra_live.settings import NY  # noqa: E402

DAYS = [date(2021, 2, d) for d in (19, 22, 23, 24, 25, 26)] + [date(2021, 3, 1)]
D = DAYS[-1]
LAST = {"GGG": 110.0, "XLF": 100.0, "SPY": 100.0}
ID = "20210301-EV39-GGG"


def ny(d, h, m, s=0):
    return datetime(d.year, d.month, d.day, h, m, s, tzinfo=NY)


def norm(s, sector="XLF", member=True):
    return Norm(f"id-{s}", s, s, "", member, 10, 100.0, 0.0, sector, 1.0, 1.0, 0.02, 0.01, 1e8, False)


NORMS = {n.security_id: n for n in (norm("GGG"), norm("HHH"), norm("OUT", member=False))}
ETF = {s: norm(s, None, False) for s in ("XLF", "SPY")}


class Feed:
    """The news reader at the time ``at``."""

    def __init__(self):
        self.at, self.news, self.changed = ny(D, 9, 25, 5), [], set()

    @property
    def fresh_at(self):
        return self.at

    def events(self, since=None):
        return [e for e in self.news if e.at <= self.at and (since is None or e.at > since)]

    def revised(self):
        return self.changed

    def add(self, when, symbol="GGG", kind="story", tag="guidance"):
        self.news.append(NewsEvent(kind, f"id-{symbol}", when.astimezone(UTC), tag=tag, ref=f"{kind}-{symbol}"))


@pytest.fixture
def feed():
    return Feed()


@pytest.fixture
def desk(feed):
    return Desk(feed, NORMS, ETF, DAYS)


def ids(x):
    return [d.id for d in x.trades]


def test_it_says_what_to_ask_for_and_then_decides(feed, desk):
    feed.add(ny(D, 7, 0))
    feed.add(ny(D, 7, 0), "OUT")  # not in the universe: no price needed
    x = desk.decide({})
    assert not x.trades and x.missing == {Need("last", s) for s in ("GGG", "XLF", "SPY")}
    x = desk.decide(LAST)
    assert ids(x) == [ID] and not x.missing


def test_results_five_sessions_back_reach_the_rule(feed, desk):
    feed.add(ny(D, 7, 0))
    feed.add(ny(DAYS[1], 12, 0), kind="release")
    assert not desk.decide(LAST).trades
    feed.news[1] = feed.news[0]
    feed.add(ny(DAYS[0], 12, 0), kind="release")  # one session further
    assert desk.decide(LAST).trades


def test_news_that_were_not_read_are_no_answer(feed, desk):
    feed.add(ny(D, 7, 0))
    feed.at = None
    with pytest.raises(Stale):
        desk.decide(LAST)
    feed.at = ny(D, 9, 20)
    with pytest.raises(Stale):
        desk.decide(LAST)


def test_the_later_looks_until_the_auction(feed, desk):
    """As the engine asks: the cut-off follows what the feed has read, up to an item of 09:27:00."""
    feed.add(ny(D, 7, 0))
    feed.add(ny(D, 9, 25, 40), "HHH")
    feed.add(ny(D, 9, 27, 0), "GGG")  # a second one: the first counts
    current, seen = {**LAST, "HHH": 90.0}, []
    for m, s in ((25, 30), (26, 0), (26, 30), (27, 5)):
        feed.at = ny(D, 9, m, s)
        x = desk.decide(LAST, min(minute_known(feed.fresh_at, D), -2), current)
        assert not x.missing
        seen.append([(d.symbol, d.side, d.inputs.get("late", False)) for d in x.trades])
    assert seen == [[("GGG", 1, False)]] + 3 * [[("GGG", 1, False), ("HHH", -1, True)]]


def test_the_look_back_after_the_close(feed, desk):
    feed.add(ny(D, 7, 0))
    feed.at = ny(D, 16, 10)
    ours = {ID: {"ref": "story-GGG"}, "20210301-EV111-AAA": {"accn": "1"}}
    assert desk.audit(LAST, ours) == []
    feed.add(ny(D, 7, 0) - timedelta(hours=1), kind="release")  # it came hours late
    feed.changed = {"story-GGG"}
    a, b = desk.audit(LAST, ours)
    assert "without late news not" in a and ID in a and "changed later" in b and ID in b
    feed.news.pop()
    feed.changed = set()
    (a,) = desk.audit(LAST, {})
    assert "with late news also" in a and ID in a
    (a,) = desk.audit({}, {})
    assert "not judged" in a and "GGG" in a


def test_the_look_back_leaves_late_trades_alone(feed, desk):
    feed.add(ny(D, 9, 26))
    feed.at = ny(D, 16, 10)
    assert desk.audit(LAST, {ID: {"ref": "story-GGG", "late": True}}) == []
