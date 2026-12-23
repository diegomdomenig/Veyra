"""The news trades in the loop: they run apart from the insider trades, and leave as they should."""

import math
import sys
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import test_engine as T  # noqa: E402
from test_engine import NAMES, PX, World, buy, held, norm, ny  # noqa: E402
from veyra_live import report  # noqa: E402
from veyra_live.broker import OPEN, Asset, Rejected  # noqa: E402
from veyra_live.decide_news import Need, Opened  # noqa: E402
from veyra_live.desk import Desk  # noqa: E402
from veyra_live.model import NewsEvent  # noqa: E402

DAYS = [date(2021, 2, d) for d in (19, 22, 23, 24, 25, 26)] + T.DAYS
D, X = T.DAYS[1], T.DAYS[2]
RATED, BIG, SMALL = "RRR", "GGG", "SSS"


class Market:
    """Both the feed and the prices. A name in ``dead`` does not answer."""

    def __init__(self, w):
        self.w, self.news, self.dead, self.stale, self.changed = w, [], set(), False, set()
        self.pre, self.open_, self.at_0945, self.lows, self.usd = {}, {}, {}, {}, {}

    fresh_at = property(lambda s: s.w.at - timedelta(minutes=30 if s.stale else 0))

    def events(self, since=None):
        return [e for e in self.news if e.at <= self.w.at]

    def revised(self): return self.changed
    def _of(self, x, keys, none): return {k: x.get(k, none) for k in keys if k not in self.dead}
    def last(self, symbols): return self._of(self.pre, symbols, 100.0)
    def dollars(self, keys): return self._of(self.usd, keys, 0.0)
    def before(self, symbols, minute): return self._of(self.at_0945, symbols, 100.0)
    def low(self, symbols, minute): return self._of(self.lows, symbols, 95.0)

    def opened(self, symbols):
        x = self._of(self.open_, symbols, Opened(100.0, 1, 1e6, True))
        now = (self.w.at - ny(self.w.at.date(), 9, 30)).total_seconds() / 60
        return {k: v if v.t <= now else Opened() for k, v in x.items()}

    def openings(self): return self.opened([BIG, "SPY", "XLF"])


@pytest.fixture
def w(monkeypatch, tmp_path):
    for s in (RATED, BIG, SMALL):
        monkeypatch.setitem(PX, s, 100.0)
    norms = {**T.NORMS, RATED: replace(norm(RATED, "0000000011", "XLF"), rank=1500),
             BIG: replace(norm(BIG, "0000000012", "XLF"), rank=10),
             SMALL: replace(norm(SMALL, "0000000013", "XLF"), rank=1200)}  # fmt: skip
    w = World(monkeypatch, tmp_path)
    w.m, w.norms = Market(w), norms
    monkeypatch.setattr(T, "NORMS", norms)
    monkeypatch.setattr(T, "NAMES", {**NAMES, **{n.cik: [n] for n in norms.values() if n.cik}})
    w.sim.known = {s: Asset(s, True, True) for s in PX}
    start = w.engine

    def engine(session=D, broker=None):
        e = start(session, broker)
        etf = {s: n for s, n in norms.items() if n.symbol.startswith(("XL", "SPY"))}
        i = DAYS.index(session)
        e.desk = Desk(w.m, w.m, norms, etf, DAYS[i - 6 : i + 1])
        return e

    w.engine = engine
    return w


def event(kind, symbol, when, **kw):
    return NewsEvent(kind, symbol, when.astimezone(UTC), **{"ref": f"{kind}-{symbol}", **kw})


def rating(w, side=1, pre=102.0):
    w.m.news.append(event("rating", RATED, ny(D, 7, 0), side=side))
    w.m.pre[RATED] = pre


def gap(w, price=90.0, shares=5e6):
    w.m.open_[BIG] = Opened(price, 1, shares, True)
    w.px[BIG] = price


def quiet(w, price=106.0, later=107.0):
    w.m.news.append(event("8-K", SMALL, ny(D, 7, 0), tag="8.01"))
    w.m.open_[SMALL], w.m.at_0945[SMALL], w.px[SMALL] = Opened(price, 1, 1e6, True), later, later


def status(w):
    return {r["id"].split("-", 1)[1]: (r["status"], r["why"]) for r in w.journal._all("select * from decisions")}


def test_a_rating_goes_in_at_the_open_and_out_at_the_close(w):
    rating(w)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert held(w)[RATED] == 245 and held(w)["XLF"] < 0  # $25,000 at 102
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {}


def test_a_short_is_hedged_with_a_long_etf(w):
    rating(w, side=-1, pre=98.0)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert held(w)[RATED] < 0 < held(w)["XLF"]
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {}


@pytest.mark.parametrize("restart", [False, True])
def test_a_faded_gap_leaves_at_1030(w, restart):
    gap(w)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 10, 29, 40), restart=restart)
    assert held(w)[BIG] == 277 and held(w)["XLF"] < 0
    w.run(ny(D, 10, 30), ny(D, 10, 33), restart=restart)
    assert held(w) == {}


def test_it_still_leaves_when_the_program_was_off_at_1030(w):
    gap(w)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 50))
    w.engine()
    w.run(ny(D, 13, 0), ny(D, 13, 3))
    assert held(w) == {}


def test_quiet_news_at_0945(w):
    quiet(w)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 44, 40))
    assert held(w) == {}
    w.run(ny(D, 9, 45), ny(D, 9, 50))
    assert held(w)[SMALL] > 0 > held(w)["SPY"]
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {}


def test_two_kinds_of_trades_in_one_stock_and_moment(w):
    """Each call has its own order ids: the second must not be taken for the first."""
    gap(w)
    w.buys.append(buy(ny(D, 9, 33, 30), cik="0000000012"))  # known at 09:35 as well
    w.engine()
    w.run(ny(D, 9, 30), ny(D, 9, 40))
    assert status(w) == {"LL58-GGG": ("traded", ""), "EV110-GGG": ("traded", "")}
    assert 500 < held(w)[BIG] <= 555  # cut to the limit for one name


def test_both_sides_of_one_stock_are_not_held(w):
    w.buys.append(buy(ny(D, 8, 0), cik="0000000011"))
    rating(w, side=-1, pre=98.0)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert status(w)["EV122-RRR"] == ("skipped", "opposite position") and held(w)[RATED] > 0


def test_old_news_stop_only_the_news_trades(w):
    rating(w)
    w.buys.append(buy(ny(D, 8, 0)))
    w.m.stale = True
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert held(w) == {"AAA": 500, "XLF": -250}
    assert any("news are stale" in x for x in w.said)


def test_old_filings_stop_only_the_insider_trades(w):
    rating(w)
    w.buys.append(buy(ny(D, 8, 0)))
    w.stale = True
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert set(held(w)) == {RATED, "XLF"}


def test_a_name_that_does_not_answer_costs_only_itself(w):
    gap(w)
    quiet(w)
    w.m.dead = {SMALL}
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 55))
    assert set(status(w)) == {"LL58-GGG"} and w.journal.did(D, "quiet")
    assert any("decided without" in x and SMALL in x for x in w.said)


def test_a_late_opening_is_asked_for_again(w):
    gap(w)
    w.m.open_[BIG] = Opened(90.0, 5, 5e6, True)  # opens at 09:34:30, on the tape at 09:35
    w.engine()
    w.run(ny(D, 9, 34), ny(D, 9, 40), step=10)
    assert status(w)["LL58-GGG"][0] == "traded"


def test_rule_201_forbids_the_short(w):
    gap(w, price=112.0)
    w.m.lows[BIG] = 89.0
    w.engine()
    w.run(ny(D, 9, 30), ny(D, 9, 45))
    assert status(w)["LL58-GGG"][0] == "skipped" and "201" in status(w)["LL58-GGG"][1] and held(w) == {}


def test_no_short_while_rule_201_is_not_known_to_allow_it(w):
    gap(w, price=112.0)
    low, w.m.low = w.m.low, lambda symbols, minute: {}
    w.engine()
    w.run(ny(D, 9, 30), ny(D, 9, 36))
    assert held(w) == {}
    w.m.low = low
    w.run(ny(D, 9, 36, 20), ny(D, 9, 38))
    assert held(w)[BIG] < 0


def test_a_stock_that_cannot_be_borrowed(w):
    gap(w, price=112.0)
    w.sim.known[BIG] = Asset(BIG, True, False)
    w.engine()
    w.run(ny(D, 9, 30), ny(D, 9, 40))
    assert status(w)["LL58-GGG"] == ("skipped", "not easy to borrow")


def test_an_unexplained_fall_too_large_to_be_true(w):
    gap(w, price=60.0)
    w.engine()
    w.run(ny(D, 9, 30), ny(D, 9, 40))
    assert "reference price" in status(w)["LL58-GGG"][1] and held(w) == {}


def test_a_late_start_writes_down_what_it_missed(w):
    rating(w)
    gap(w)
    quiet(w)
    w.engine()
    w.run(ny(D, 10, 0), ny(D, 10, 2))
    assert {k: v[0] for k, v in status(w).items()} == dict.fromkeys(("EV122-RRR", "LL58-GGG", "EV12-SSS"), "missed")
    assert held(w) == {}


def test_prices_that_stop_at_0935_are_waited_for_and_then_given_up(w):
    gap(w)
    real = w.m.openings

    def down():
        raise ConnectionError("down")

    w.m.openings = down
    w.engine()
    w.run(ny(D, 9, 35), ny(D, 9, 38))
    w.m.openings = real
    w.run(ny(D, 9, 42), ny(D, 9, 43))
    assert status(w)["LL58-GGG"][0] == "missed" and held(w) == {}


def test_the_day_is_looked_at_again_with_late_news(w):
    rating(w)
    gap(w)
    quiet(w)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 50))
    w.m.news.append(event("article", BIG, ny(D, 9, 20)))  # it came hours late
    w.m.changed = {"rating-RRR", "8-K-SSS"}
    w.run(ny(D, 16, 9), ny(D, 16, 12))
    assert any("without late news not" in x and "LL58-GGG" in x for x in w.said)
    assert any("changed later" in x and "EV12-SSS" in x and "RRR" not in x for x in w.said)


def test_nothing_on_a_short_day(w, monkeypatch):
    rating(w)
    gap(w)
    monkeypatch.setitem(T.SESSIONS, D, datetime(D.year, D.month, D.day, 13, tzinfo=T.NY))
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 50))
    assert held(w) == {} and status(w) == {}


def test_a_gap_of_nothing_is_no_gap(w):
    w.m.pre[RATED] = math.nan
    w.m.news.append(event("rating", RATED, ny(D, 7, 0), side=1))
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert status(w) == {}


def test_an_opening_that_only_serves_to_turn_a_name_down_serves_no_other_rule(w):
    """LL58 looks at 1,000 openings, most of them only roughly; EV12 needs the real one."""
    real = w.m.openings
    w.m.openings = lambda: real() | {SMALL: Opened(100.0)}
    quiet(w)
    w.engine()
    w.run(ny(D, 9, 34), ny(D, 9, 48))
    assert status(w) == {"EV12-SSS": ("traded", "")}


def test_an_auction_that_came_after_the_first_look_counts(w):
    w.engine()
    w.at, w.m.open_[SMALL] = ny(D, 9, 40), Opened(100.0, 8, 100, False)
    w.e.desk._ask([Need("opened", SMALL)])
    w.m.open_[SMALL] = Opened(106.0, 10, 1e6, True)
    w.m.news.append(event("8-K", SMALL, ny(D, 7, 0), tag="8.01"))
    w.m.at_0945[SMALL] = w.px[SMALL] = 107.0
    w.run(ny(D, 9, 45), ny(D, 9, 48))
    assert "EV12-SSS" in status(w)


def test_no_openings_at_all_is_not_an_answer(w):
    gap(w)
    real, w.m.openings = w.m.openings, dict
    w.engine()
    w.run(ny(D, 9, 35), ny(D, 9, 37))
    assert status(w) == {} and any("asking again" in x for x in w.said)
    w.m.openings = real
    w.run(ny(D, 9, 37, 20), ny(D, 9, 38))
    assert status(w)["LL58-GGG"][0] == "traded"


def test_the_report_shows_news_trades(w):
    w.m.news.append(event("rating", RATED, ny(D, 7, 0), side=1, seen=ny(D, 7, 2).astimezone(UTC)))
    w.m.pre[RATED] = 102.0
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    text = report.text(w.journal, D, held(w), None)
    assert "rating-RRR" in text and "2.0 min" in text
    (x,) = [r for r in w.journal._all("select * from log where what='inputs'")]
    assert "102.0" in x["detail"]


def test_quiet_news_do_not_need_the_feed_after_0925(w):
    quiet(w)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 41))
    at = w.at
    type(w.m).fresh_at, real = property(lambda s: at), type(w.m).fresh_at
    try:
        w.run(ny(D, 9, 45), ny(D, 9, 50))
    finally:
        type(w.m).fresh_at = real
    assert status(w)["EV12-SSS"][0] == "traded"


def test_a_trade_left_out_for_want_of_an_answer_is_written_down(w):
    gap(w, price=112.0)
    w.m.low = lambda symbols, minute: {}
    w.engine()
    w.run(ny(D, 9, 30), ny(D, 9, 42))
    assert status(w)["LL58-GGG"][0] == "missed"


def test_trades_never_decided_are_written_down_after_the_close(w):
    gap(w)
    quiet(w)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 30))
    desk = w.e.desk.decide

    def down(name):
        raise ConnectionError("down")

    w.e.desk.decide = down
    w.run(ny(D, 9, 32), ny(D, 9, 50))
    w.run(ny(D, 15, 58), ny(D, 16, 1))
    assert status(w) == {}
    w.e.desk.decide = desk
    w.run(ny(D, 16, 2), ny(D, 16, 12))
    assert {k: v[0] for k, v in status(w).items()} == {"LL58-GGG": "missed", "EV12-SSS": "missed"}
    assert w.journal.did(D, "audit") and held(w) == {}


def test_nothing_is_sent_into_a_halt(w):
    gap(w)
    real = w.latest
    w.latest = lambda symbols: {s: (p, at - timedelta(minutes=5 if s == BIG else 0)) for s, (p, at) in real(symbols).items()}
    w.engine()
    w.run(ny(D, 9, 30), ny(D, 9, 45))
    assert held(w) == {} and status(w)["LL58-GGG"][0] == "missed"


def test_a_refused_opening_order_of_the_news_does_not_wait_for_the_filings(w):
    rating(w)
    real = w.sim.submit

    def submit(o):
        if o.kind == OPEN:
            raise Rejected("no")
        return real(o)

    w.sim.submit = submit
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 28))
    w.stale = True
    w.run(ny(D, 9, 31), ny(D, 9, 35))
    assert held(w)[RATED] == 245


def test_two_trades_share_the_five_percent_of_one_auction(w, monkeypatch):
    rating(w)
    w.buys.append(buy(ny(D, 8, 0), cik="0000000011"))
    w.norms[RATED] = T.NORMS[RATED] = replace(w.norms[RATED], open_vol20=2000.0)  # 5%: 100 shares
    w.engine()
    w.e.names = {**w.e.names, "0000000011": [w.norms[RATED]]}
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert held(w)[RATED] == 100


def test_a_late_event_in_a_stock_already_ordered_does_not_undo_the_others(w):
    rating(w)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 26))
    w.journal.db.execute("delete from done where what='opening news'")  # it broke down before this was written
    w.journal.db.execute("delete from decisions")
    w.m.news.append(event("rating", SMALL, ny(D, 7, 0), side=1))
    w.m.pre[SMALL] = 102.0
    w.engine()
    w.run(ny(D, 9, 26, 20), ny(D, 9, 27))
    assert "there already" in status(w)["EV122-RRR"][1] and status(w)["EV122-SSS"][0] == "traded"
