"""The strategy: which rule gets what, what waits, and that one that fails does not hold up the others."""

import math
import sys
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import strategy as S  # noqa: E402
from veyra_live.decide_market import Path as Path_  # noqa: E402
from veyra_live.decide_market import Seen  # noqa: E402
from veyra_live.decide_peers import Evening  # noqa: E402
from veyra_live.early import Opened  # noqa: E402
from veyra_live.facts_pinned import Pin  # noqa: E402
from veyra_live.facts_tables import Tables  # noqa: E402
from veyra_live.flow import Flow  # noqa: E402
from veyra_live.links import Link, Links  # noqa: E402
from veyra_live.market import Stale  # noqa: E402
from veyra_live.model import InsiderBuy, NewsEvent, Norm  # noqa: E402
from veyra_live.prices import OpeningPrice  # noqa: E402
from veyra_live.settings import NY  # noqa: E402

DAYS = [date(2021, 2, d) for d in (18, 19, 22, 23, 24, 25, 26)] + [date(2021, 3, 1)]
D = DAYS[-1]


def ny(h, m, s=0, d=D):
    return datetime(d.year, d.month, d.day, h, m, s, tzinfo=NY)


def norm(s, member=True, sector="XLF", rank=10, **kw):
    return Norm(f"id-{s}", s, s, f"cik-{s}", member, rank, 100.0, 0.0, sector, 1.0, 1.0, 0.02, 0.01, 1e8, False,
                open_vol20=1e5, mcap=1e9 / (rank + 1), **kw)  # fmt: skip


NAMES = {n.security_id: n for n in (norm("BUY"), norm("GUI"), norm("REP"), norm("PEER", rank=50), norm("XLF", False, None),
                                    norm("SPY", False, None))}  # fmt: skip


class Feed:
    def __init__(self):
        self.fresh_at, self.all, self.said, self.closed = ny(9, 25, 5), [], "", False

    def events(self, since=None):
        at = "accepted" if self.all and isinstance(self.all[0], InsiderBuy) else "at"
        return [e for e in self.all if since is None or getattr(e, at) > since]

    def fresh(self, source):
        return self.fresh_at

    def check(self, at):
        return self.said

    def close(self):
        self.closed = True


class Market:
    def __init__(self):
        self.px = {n.symbol: 100.0 for n in NAMES.values()}
        self.doubt, self.asked, self.warning, self.down, self.bar = {}, [], "", "", False
        self.at, self.vol, self.quote = ny(9, 25, 12), 1000.0, {}
        self.mid = {}  # quotes that say something else than the last bar

    def opening(self, symbols, session, until=-5):
        self.asked.append((sorted(symbols), until))
        if self.down:
            raise Stale(self.down)
        return {s: OpeningPrice(self.px[s], self.at, self.mid.get(s, self.px[s]), self.doubt.get(s, "")) for s in symbols if s in self.px}

    def latest(self, symbols):
        return {s: (self.px[s], self.at) for s in symbols}

    def recent_volume(self, symbol, at):
        if self.vol is None:
            raise LookupError("not known")
        return self.vol

    def barred(self, symbol):
        return self.bar

    def seen(self, symbol):
        return self.quote.get(symbol)

    def snapshot(self, age=0.0):
        return SimpleNamespace(names={s: SimpleNamespace(before=100.0) for s in self.px})


class World:
    def __init__(self):
        self.filings, self.stories, self.market, self.taken = Feed(), Feed(), Market(), set()
        by_cik = {n.cik: [n] for n in NAMES.values() if n.member}
        near = {"id-REP": (Link("id-PEER", 0.5, ("text", "corr")),)}
        self.evening = {"BUY": Evening(100, 100, 0), "GUI": Evening(100, 100, 0), "REP": Evening(100, 100, 0),
                        "PEER": Evening(100, 100, 0)}  # fmt: skip
        self.s = S.Strategy(NAMES, by_cik, D, DAYS, self.market, {}, self.filings, self.stories,
                            SimpleNamespace(of=lambda close: self.evening, close=lambda: None), Links(D, near, near))  # fmt: skip
        self.s.known = self.taken.__contains__

    def bought(self, when=None, symbol="BUY"):
        when = when or ny(7, 0)
        self.filings.all.append(InsiderBuy(f"a-{symbol}", f"cik-{symbol}", "o", when.astimezone(UTC), 1e5, "cxo"))

    def told(self, symbol="GUI", when=None, kind="story", tag="guidance", **kw):
        when = when or ny(7, 0)
        self.stories.all.append(NewsEvent(kind, f"id-{symbol}", when.astimezone(UTC), tag=tag, ref=str(len(self.stories.all)), **kw))

    def open(self, h=9, m=25, s=12):
        self.stories.fresh_at = ny(h, m, s) - timedelta(seconds=5) if self.stories.fresh_at else None
        x = self.s.opening(ny(h, m, s))
        return x, {d.id.split("-", 1)[1]: d for d in x.trades}


@pytest.fixture
def w():
    return World()


def test_all_trades_of_the_opening_are_decided_together(w):
    w.bought()
    w.told()
    w.told("REP", ny(17, 0, d=DAYS[-2]), "release", "")
    w.market.px |= {"GUI": 104.0, "REP": 90.0}
    x, d = w.open()
    assert set(d) == {"EV111-BUY", "EV39-GUI", "LL25-PEER", "L-04-PEER"} and not x.waits and not x.skipped
    assert [d[k].side for k in ("EV111-BUY", "EV39-GUI", "LL25-PEER", "L-04-PEER")] == [1, 1, -1, -1]
    assert x.price["GUI"] == 104.0 and x.volume["GUI"] == 1e5 and all(k.inputs["edge"] > 0 for k in d.values())
    assert sorted(s for a, _ in w.market.asked for s in a) == ["BUY", "GUI", "REP", "SPY", "XLF"]  # each once
    w.taken |= {k.id for k in d.values()}
    w.market.px |= {"GUI": 90.0, "REP": 120.0, "BUY": 150.0}
    assert w.open(9, 26)[1] == d  # by the prices of 09:25, not asked for again
    assert len(w.market.asked) == 1


def test_a_name_that_never_traded_before_the_open(w):
    w.bought()
    w.market.px["BUY"] = math.nan
    x, d = w.open()
    assert set(d) == {"EV111-BUY"} and x.price["BUY"] == 100.0  # its size by the previous close
    for bid, ask, price in ((99, 101, 100), (102, 103, 102), (9.9, 10.1, 10.1), (0, 0, 100), (math.nan, 98, 98)):
        w.market.quote = {"BUY": (bid, ask, None)}
        assert w.open()[0].price["BUY"] == price  # after a split the norms missed it is far off, and the engine skips it


@pytest.mark.parametrize("how", ["missing", "doubtful"])
def test_a_price_that_is_missing_holds_up_its_own_trade_only(w, how):
    w.bought()
    w.told()
    w.market.px["GUI"] = 104.0
    p = w.market.px.pop("BUY") if how == "missing" else w.market.px["BUY"]
    w.market.doubt = {"BUY": "far from the quote"}
    x, d = w.open()
    assert set(d) == {"EV39-GUI"} and "BUY" in x.waits["EV111"]
    assert how == "missing" or "far from the quote" in x.waits["EV111"]
    w.market.px["BUY"], w.market.doubt = p, {}
    x, d = w.open(9, 25, 20)
    assert set(d) == {"EV39-GUI", "EV111-BUY"} and not x.waits


def test_without_news_the_insider_trades_go_on(w):
    w.bought()
    w.told()
    w.stories.fresh_at = None
    x, d = w.open()
    assert set(d) == {"EV111-BUY"} and set(x.waits) == {"EV39", "LL25/LL21/L-04", "EV34"}


def test_a_rule_that_breaks_stops_itself(w, monkeypatch):
    w.bought()
    monkeypatch.setattr(w.s.desk, "decide", lambda *a: 1 / 0)
    x, d = w.open()
    assert set(d) == {"EV111-BUY"} and "ZeroDivisionError" in x.waits["EV39"]


def test_old_prices_decide_nothing(w):
    w.bought()
    w.market.down = "SPY's last pre-market bar ended at 08:10"
    x, d = w.open()
    assert not d and x.waits["prices"] == w.market.down and x.waits["EV111"]


def test_news_of_the_last_minutes_are_judged_by_prices_of_now(w):
    w.told()
    w.market.px["GUI"] = 100.0  # quiet at 09:25
    assert w.open()[1] == {}
    w.told("REP", ny(9, 26, 40))
    w.bought(ny(9, 26, 10))
    w.market.px |= {"REP": 107.0, "GUI": 107.0}
    x, d = w.open(9, 27, 5)
    assert set(d) == {"EV39-REP", "EV111-BUY"} | {"L-04-PEER"}  # GUI is still judged by its price of 09:25
    assert d["EV39-REP"].inputs["late"] and d["EV111-BUY"].inputs["late"]
    assert w.market.asked[-1][1] == -2


def test_late_news_are_judged_by_the_quote_and_not_by_a_bar_from_before_them(w):
    """Found on 2026-12-23: the bar was minutes old, so a stock that had jumped on the news waited until it was too late."""
    w.told("REP", ny(9, 26, 50))
    w.market.mid["REP"], w.market.doubt["REP"] = 107.0, "100 is far from the quote"
    x, d = w.open(9, 27, 5)
    assert "EV39-REP" in d and not x.waits
    w = World()
    w.told("REP", ny(9, 26, 50))
    w.market.px["REP"], w.market.mid["REP"] = 107.0, 100.0  # it was up before the news, and is not any more
    assert w.open(9, 27, 5)[1] == {}


def test_no_peers_of_large_movers_without_their_evening_but_the_others(w):
    w.told("REP", ny(17, 0, d=DAYS[-2]), "release", "")
    w.market.px["REP"] = 90.0
    w.market.snapshot = lambda age: 1 / 0
    x, d = w.open()
    assert set(d) == {"LL25-PEER", "L-04-PEER"} and "evening" in x.waits["LL25/LL21/L-04"]


def test_a_short_that_is_forbidden_or_not_known_to_be_allowed(w):
    w.told()
    w.market.px["GUI"], w.market.bar = 90.0, True
    x, d = w.open()
    assert not d and [k.id for k, _ in x.skipped] == ["20210301-EV39-GUI"]
    w.market.bar = None
    x, d = w.open()
    assert not d and not x.skipped and "GUI" in x.waits["EV39"]


def test_a_trade_of_the_session(w):
    w.bought(ny(10, 0, 30))
    w.market.at = ny(10, 1)
    assert not w.s.session(ny(10, 1)).trades  # known one minute later, rounded up
    x = w.s.session(ny(10, 2, 3))
    assert [d.id for d in x.trades] == ["20210301-EV110-BUY"] and x.volume["BUY"] == 3000 and x.price["BUY"] == 100.0
    w.taken.add("20210301-EV110-BUY")
    assert not w.s.session(ny(10, 2, 8)).trades


@pytest.mark.parametrize("lack", ["price", "volume"])
def test_a_halted_stock_waits(w, lack):
    w.bought(ny(10, 0, 30))
    w.market.at = ny(9, 58) if lack == "price" else ny(10, 2)
    w.market.vol = None if lack == "volume" else 1000.0
    x = w.s.session(ny(10, 2, 3))
    assert not x.trades and lack in x.waits["20210301-EV110-BUY"]


def test_what_came_too_late_is_found_after_the_close(w):
    w.bought()
    _, d = w.open()
    w.taken |= {k.id for k in d.values()}
    w.told()
    w.market.px["GUI"] = 104.0
    w.bought(ny(11, 0), "REP")
    w.stories.fresh_at = ny(16, 10)
    assert {d.id.split("-", 1)[1] for d, _ in w.s.missed(ny(16, 10))} == {"EV39-GUI", "EV110-REP"}


def test_a_list_of_missed_trades_that_is_not_whole_says_so(w, caplog):
    w.bought()
    w.market.px.pop("BUY")
    w.s.missed(ny(16, 10))
    assert "not known" in caplog.text and "BUY" in caplog.text


def test_troubles_and_the_end(w):
    w.filings.said, w.market.warning = "filings late", "no prices"
    assert w.s.check(ny(9, 0)) == "filings late; no prices"
    w.s.close()
    assert w.filings.closed and w.stories.closed


def test_a_missing_file_switches_off_its_trades_only(monkeypatch):
    monkeypatch.setattr(S, "Filings", lambda *a: Feed())
    monkeypatch.setattr(S, "Stories", lambda *a: Feed())
    monkeypatch.setattr(S.links, "load", lambda s: (_ for _ in ()).throw(S.links.NoLinks("no links")))
    s = S.start(NAMES, {}, D, [*DAYS, date(2021, 3, 2)], Market(), {"EV111": 1.0})
    assert s.links is None and "LL25" in s.remarks[0] and s.days[-1] == D and s.opening(ny(9, 25, 12)).waits == {}




# ------------------------------------------------------------------- the five event trades


class Papers:
    def __init__(self):
        self.fresh_at, self.releases, self.reports, self.unread, self.said = ny(15, 39, 50), [], [], frozenset(), ""

    def check(self, at):
        return self.said

    def close(self): ...


@pytest.fixture
def v(w):
    """With all tables; REP ranks too high for EV129."""
    w.s.tables = Tables({"id-BUY": Pin("tape", 0.001, 0.002)}, {}, [], True)
    w.papers = w.s.papers = Papers()
    w.s.names = {k: replace(n, rank=400, close_vol20=5e4) if n.member else n for k, n in NAMES.items()}
    w.s.norm = {n.symbol: n for n in w.s.names.values()}
    return w


def test_coverage_and_pinned_bids_join_the_opening(v):
    v.told("GUI", kind="coverage", tag="Broker", side=0, flag=True)
    x, d = v.open()
    assert set(d) == {"EV129-GUI", "UD-03-BUY"} and not x.waits
    assert d["EV129-GUI"].side == -1 and d["UD-03-BUY"].limit == pytest.approx(100 * 1.001 * (1 - 0.0012))
    assert not d["UD-03-BUY"].hedge and x.volume["BUY"] == 1e5
    v.told("BUY", kind="article", tag="")
    v.told("REP", ny(9, 26, 20), kind="coverage", tag="Other", side=-1, flag=True)
    x, d = v.open(9, 27, 0)
    assert set(d) == {"EV129-GUI", "EV129-REP"} and d["EV129-REP"].inputs["late"] and "late" not in d["EV129-GUI"].inputs


def test_without_their_tables_these_trades_are_off(w):
    w.told("GUI", kind="coverage", tag="Broker", side=0, flag=True)
    x, d = w.open()
    assert not d and not x.waits
    assert not w.s.closing(ny(15, 40, 1)).trades


def test_a_dividend_change_of_the_night_enters_after_the_bell(v):
    v.told("GUI", kind="dividend", tag="cut", side=-1, value=-0.5)
    v.told("REP", ny(11, 2, 20), kind="dividend", tag="raise", side=1, value=0.2)
    assert set(v.open()[1]) == {"UD-03-BUY"}
    v.market.at = v.stories.fresh_at = ny(9, 30, 1)
    v.market.vol = 0.0  # nothing is known of the minutes of today
    x = v.s.session(ny(9, 30, 2))
    assert [(d.trade, d.symbol, d.side, d.entry, d.t) for d in x.trades] == [("EV34", "GUI", -1, "market", -5)]
    assert x.volume["GUI"] == pytest.approx(3 * 1e8 / 100 / 390)
    v.taken.add(x.trades[0].id)
    v.market.at = v.stories.fresh_at = ny(11, 9, 59)
    assert not v.s.session(ny(11, 9, 59)).trades  # known at 11:04, five minutes, the next multiple of five
    v.market.at = v.stories.fresh_at = ny(11, 10, 1)
    assert [d.symbol for d in v.s.session(ny(11, 10, 2)).trades] == ["REP"]


def test_the_last_word_is_decided_at_1540_and_its_prices_are_kept(v):
    v.told("REP", ny(8, 0), kind="release", tag="bz", side=1, value=5.0)
    v.told("GUI", ny(8, 0), kind="release", tag="bz", side=1, value=5.0)
    v.stories.fresh_at = v.market.at = ny(15, 37, 58)
    x = v.s.closing(ny(15, 39, 59))
    assert not x.trades and "LW-01" in x.waits  # news until 15:39 count
    v.stories.fresh_at, v.papers.fresh_at = ny(15, 40, 1), ny(15, 40, 1)
    v.market.px |= {"REP": 90.0}
    x = v.s.closing(ny(15, 40, 2))
    assert [(d.trade, d.symbol, d.side, d.entry) for d in x.trades] == [("LW-01", "REP", -1, "close")] and not x.waits
    assert x.price["REP"] == 90.0 and x.volume["REP"] == 5e4
    v.market.px |= {"REP": 101.0, "GUI": 120.0}
    assert [d.symbol for d in v.s.closing(ny(15, 41)).trades] == ["REP"]


def test_old_prices_give_no_last_word(v):
    v.told("REP", ny(8, 0), kind="release", tag="bz", side=1, value=5.0)
    v.stories.fresh_at = v.papers.fresh_at = v.market.at = ny(15, 40, 1)
    v.market.px["REP"], v.market.warning = 90.0, "no prices"
    x = v.s.closing(ny(15, 40, 2))
    assert not x.trades and "REP" in x.waits["LW-01"]
    v.market.warning, v.market.at = "", ny(9, 29)  # it did not trade today
    x = v.s.closing(ny(15, 40, 8))
    assert not x.trades and not x.waits


def test_a_late_table_and_a_report_that_is_not_read_yet(v, monkeypatch):
    v.stories.fresh_at = v.papers.fresh_at = v.market.at = ny(15, 40, 1)
    told = NewsEvent("report", "id-GUI", ny(12, 0).astimezone(UTC), value=0.05, flag=False, tag="10-Q", ref="r")
    monkeypatch.setattr(S.facts_reports, "late_events", lambda *a: [told])
    v.papers.unread = frozenset({("cik-BUY", True), ("cik-else", True)})
    x = v.s.closing(ny(15, 40, 2))
    assert [(d.trade, d.symbol, d.side) for d in x.trades] == [("FI-13", "GUI", -1)]
    assert set(x.waits) == {"FI-13"} and "1 companies" in x.waits["FI-13"]
    v.papers.fresh_at = ny(15, 20)
    x = v.s.closing(ny(15, 40, 8))
    assert not x.trades and set(x.waits) == {"LW-01", "FI-13"}

# ---- the trades that go by prices alone


FLOW = Flow({f"id-{s}": 0.1 * k for k, s in enumerate(("BUY", "REP", "PEER", "GUI"))}, frozenset())


class Eye:
    """The scanner, with a picture that a test puts there."""

    def __init__(self):
        self.seen, self.asked = Seen(), []

    def ask(self, missing):
        self.asked += [(n.what, n.symbol) for n in missing]

    def check(self, at):
        return "the picture is old"

    def close(self):
        self.asked.append("closed")


def test_the_deepest_gap_of_a_household_name(w):
    w.s.flow = FLOW
    w.market.px |= {"GUI": 90.0, "BUY": 80.0}
    x, d = w.open()
    assert set(d) == {"ST-02-GUI"} and d["ST-02-GUI"].side == -1 and "ST-02" not in x.waits
    asked = len(w.market.asked)
    w.market.px["GUI"] = 120.0
    assert w.open(9, 26)[1] == d and len(w.market.asked) == asked


def test_names_whose_quote_is_far_from_the_deepest_are_not_asked_for(w):
    w.s.flow = FLOW
    w.market.px["GUI"] = 90.0
    now = ny(9, 25, 10)
    w.market.quote = {"BUY": (100.9, 101.1, now), "REP": (99.9, 100.1, now), "GUI": (89.9, 90.1, now),
                      "PEER": (80.0, 120.0, now)}  # fmt: skip
    x, d = w.open()
    assert set(d) == {"ST-02-GUI"} and not x.waits
    assert {s for a, _ in w.market.asked for s in a} == {"GUI", "PEER"}  # a quote as wide as that of PEER says nothing


def test_a_gap_that_is_not_known_waits(w):
    w.s.flow = FLOW
    w.market.px["GUI"] = 90.0
    p = w.market.px.pop("BUY")
    x, d = w.open()
    assert "BUY" in x.waits["ST-02"] and set(d) == {"ST-02-GUI"}  # it may be deeper, but nineteen places are left
    w.market.px["BUY"] = p
    assert "ST-02" not in w.open()[0].waits


def test_without_the_table_of_private_investors_or_the_list(w):
    for f in (Flow(FLOW.share), Flow(listed=frozenset())):
        w.s.flow = f
        w.market.px["GUI"] = 90.0
        x, d = w.open()
        assert not d and "ST-02" not in x.waits


@pytest.fixture
def v2(w):
    """A riser and its four peers, and the scanner's picture of them at 10:05."""
    peers = [norm(f"P{k}") for k in range(4)]
    w.s.names = NAMES | {n.security_id: n for n in peers}
    w.s.norm |= {n.symbol: n for n in peers}
    w.market.px |= {n.symbol: 100.0 for n in peers}
    w.s.links = Links(D, {"id-GUI": tuple(Link(n.security_id, 1.0, ("text",)) for n in peers)}, {})
    w.s.flow, w.s.scanner = FLOW, Eye()
    flat = [(m, 100.0, 100.0) for m in range(35)]
    up = [(m, 100.0, 100.0 if m < 28 else 109.0) for m in range(35)]
    ids = ["id-SPY", "id-GUI", *(n.security_id for n in peers)]
    w.s.scanner.seen = Seen(35, {i: Path_.of(up if i == "id-GUI" else flat, 35) for i in ids},
                            {i: Opened(100.0, 1, auction=True) for i in ids})  # fmt: skip
    w.stories.fresh_at = w.market.at = ny(10, 5, 20)
    return w


def test_a_riser_is_sold_and_leaves_on_news(v2):
    x = v2.s.session(ny(10, 5, 20))
    d = next(d for d in x.trades if d.trade == "LD-12")
    assert (d.symbol, d.side, d.t) == ("GUI", -1, 30) and d.inputs["lone"] and not x.waits
    lots = [SimpleNamespace(id="a", label="LD-12", symbol="GUI"), SimpleNamespace(id="b", label="L-04", symbol="GUI")]
    assert v2.s.leaving(lots, ny(10, 6)) == set()
    v2.told("GUI", ny(11, 0), "article", "")
    assert v2.s.leaving(lots, ny(10, 59)) == set() and v2.s.leaving(lots, ny(11, 2)) == {"a"}


def test_what_the_picture_lacks_is_asked_for_and_holds_up_its_own_trade_only(v2):
    v2.bought(ny(9, 50))
    seen = v2.s.scanner.seen
    v2.s.scanner.seen = replace(seen, opens={i: o for i, o in seen.opens.items() if i != "id-P2"})
    x = v2.s.session(ny(10, 5, 20))
    assert {d.trade for d in x.trades} == {"EV110"} and "P2" in x.waits["LD-12"] and ("open", "P2") in v2.s.scanner.asked
    v2.s.scanner.seen = replace(seen, until=20)  # it has stood still
    x = v2.s.session(ny(10, 5, 20))
    assert "last seen whole at minute 20" in x.waits["LD-12"] and "SH-02" in x.waits


def test_the_picture_is_watched_and_closed_with_the_feeds(v2):
    assert "the picture is old" in v2.s.check(ny(10, 0))
    v2.s.close()
    assert v2.s.scanner.asked == ["closed"]
