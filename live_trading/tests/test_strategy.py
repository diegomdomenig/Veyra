"""The strategy: which rule gets what, what waits, and that one that fails does not hold up the others."""

import math
import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import strategy as S  # noqa: E402
from veyra_live.decide_peers import Evening  # noqa: E402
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

    def check(self, at):
        return self.said

    def close(self):
        self.closed = True


class Market:
    def __init__(self):
        self.px = {n.symbol: 100.0 for n in NAMES.values()}
        self.doubt, self.asked, self.warning, self.down, self.bar = {}, [], "", "", False
        self.at, self.vol, self.quote = ny(9, 25, 12), 1000.0, {}

    def opening(self, symbols, session, until=-5):
        self.asked.append((sorted(symbols), until))
        if self.down:
            raise Stale(self.down)
        return {s: OpeningPrice(self.px[s], self.at, self.px[s], self.doubt.get(s, "")) for s in symbols if s in self.px}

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
        self.stories.all.append(NewsEvent(kind, f"id-{symbol}", when.astimezone(UTC), tag=tag, ref=f"{kind}-{symbol}", **kw))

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
    assert set(d) == {"EV111-BUY"} and set(x.waits) == {"EV39", "LL25/LL21/L-04"}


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


