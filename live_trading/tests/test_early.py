"""How a name opened, from the trades of its listing exchange."""

import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from veyra_live import early as E

DAY = date(2021, 6, 15)  # New York is UTC-4
OPEN = datetime(2021, 6, 15, 13, 30, tzinfo=UTC)
NYSE, NASDAQ = 10, 12
LISTED = {"A": NYSE, "B": NYSE, "C": NYSE}


def ns(seconds):
    return int(OPEN.timestamp()) * 10**9 + round(seconds * 1e9)


def trade(seconds, price=10.0, size=100, codes=(), exchange=NYSE, **kw):
    seq = kw.pop("seq", round(seconds * 1000))
    return {"sip_timestamp": ns(seconds), "sequence_number": seq, "price": price, "size": size,
            "conditions": list(codes), "exchange": exchange, **kw}  # fmt: skip


class Massive:
    """The tape at ``now``; a ticker in ``down`` fails."""

    def __init__(self):
        self.tape, self.down = {}, set()
        self.now, self.asked = OPEN + timedelta(minutes=5, seconds=10), []

    def get(self, path, params=None, tries=3, longest=10.0):
        self.asked.append((path, params))
        name = path.split("/")[3]
        if name in self.down:
            raise ConnectionError("down")
        end = min(params["timestamp.lt"], int(self.now.timestamp() * 1e9))
        x = [q for q in self.tape.get(name, []) if params["timestamp.gte"] <= q["sip_timestamp"] < end]
        x.sort(key=lambda q: (q["sip_timestamp"], q["sequence_number"]))
        more = {"next_url": "x"} if len(x) > params["limit"] else {}
        return {"results": x[: params["limit"]], **more}


@pytest.fixture
def m(monkeypatch):
    x = Massive()
    monkeypatch.setattr(E.px, "get", x.get)
    monkeypatch.setattr(E, "now", lambda: x.now)
    monkeypatch.setattr(E.px, "_venue", lambda t: LISTED.get(t, 0))
    monkeypatch.setattr(E, "_known", {})
    return x


def test_an_opening_is_all_prints_of_the_listing_exchange(m):
    m.tape["A"] = [
        trade(0.3, 9.0, 5, [17], NASDAQ), trade(0.3, 9.0, 5, [16], NASDAQ),
        trade(90.0, 10.0, 100, [17, 41]), trade(90.001, 11.0, 300, [17]), trade(90.002, 10.75, 400, [16]),
        trade(90.003, 50.0, 1000, [17], correction=1), trade(91, 10.5),
    ]  # fmt: skip
    assert E.opened(["A"], DAY) == {"A": E.Opened(10.75, 2, 400.0, True)}


def test_the_minute_of_a_print_is_rounded_up_from_milliseconds(m):
    m.tape = {"A": [trade(-0.01, codes=[17])], "B": [trade(60.0004, codes=[25])], "C": [trade(60.001, codes=[17])]}
    assert {t: o.t for t, o in E.opened("ABC", DAY).items()} == {"A": 1, "B": 1, "C": 2}


def test_not_open_yet_is_an_answer_and_is_asked_again(m):
    m.tape["A"] = [trade(5, exchange=NASDAQ), trade(-0.5), trade(311, codes=[17])]
    assert E.opened(["A", "B"], DAY) == {"A": E.Opened(), "B": E.Opened()}
    m.now += timedelta(seconds=2)
    assert E.opened(["A"], DAY)["A"].auction
    assert not E._known  # a second piece of the auction may follow for a moment
    m.now += timedelta(seconds=5)
    a = E.opened(["A"], DAY)
    n = len(m.asked)
    assert E.opened(["A"], DAY) == a and len(m.asked) == n and a["A"].t == 6


def test_an_opening_without_a_print(m):
    first = trade(302, 10.5, 200, [14])
    m.tape["A"] = [trade(301, 7.0, 10, [37]), trade(301, 7.0, 10, [32]), first]
    m.tape["B"] = [trade(0.5, 10.0, 700, [16]), first]
    m.tape["C"] = [trade(0.5, 10.0, 700, [16])]
    m.now = OPEN + timedelta(seconds=306)
    assert set(E.opened("ABC", DAY).values()) == {E.Opened()}  # the print may be under way
    m.now += timedelta(seconds=2)
    got = E.opened("ABC", DAY)
    assert got["A"] == E.Opened(10.5, 6, 200.0, False)
    assert got["B"] == E.Opened(10.0, 6, 700.0, True)  # the official open, known from the first trade
    assert got["C"] == E.Opened()
    assert not E._known
    m.tape["A"].append(trade(309, 10.6, 5000, [17]))  # it did come later
    m.now += timedelta(seconds=9)
    assert E.opened(["A"], DAY)["A"] == E.Opened(10.6, 6, 5000.0, True)


def test_a_failed_name_and_one_without_a_venue_are_missing(m):
    m.tape = {t: [trade(1, codes=[17])] for t in "ABCD"}
    m.down = {"B"}
    assert set(E.opened("ABCD", DAY)) == {"A", "C"}


def test_pages_lose_and_double_nothing(m):
    """Also where a page ends between trades with one time stamp."""
    m.now += timedelta(hours=1)
    m.tape["A"] = [trade(i // 7, seq=i) for i in range(2500)]
    assert E._tape("A", ns(0), ns(9999), lambda r: False) == m.tape["A"] and len(m.asked) == 3


def test_an_auction_in_pieces_across_two_pages(m):
    m.tape["A"] = [trade(1 + i / 1e4, size=10, codes=[17], seq=i) for i in range(330)] + [trade(2, seq=999)]
    assert E.opened(["A"], DAY)["A"].shares == 3300
