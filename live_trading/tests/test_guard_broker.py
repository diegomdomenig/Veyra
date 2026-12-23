"""The hard limits, and what the Alpaca client makes of each kind of answer."""

import json
import sys
from dataclasses import replace
from datetime import UTC, date, datetime
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import broker as B  # noqa: E402
from veyra_live import guard  # noqa: E402
from veyra_live.broker import Account, Alpaca, BrokerError, Order, Rejected, Unknown, Unsent  # noqa: E402
from veyra_live.guard import Guard, Refused  # noqa: E402
from veyra_live.settings import LIMITS, NY  # noqa: E402
from veyra_live.sim import Sim  # noqa: E402

D = date(2021, 3, 2)


@pytest.fixture
def sim(monkeypatch, tmp_path):
    monkeypatch.setattr(guard, "KILL", tmp_path / "KILL")
    at = datetime(2021, 3, 2, 11, 0, tzinfo=NY)
    monkeypatch.setattr(guard, "now", lambda: at.astimezone(UTC))
    return Sim(lambda s: 100.0, {D: at.replace(hour=16)}, lambda: at)


def test_limits(sim):
    g = Guard(sim, fresh=0.0)
    g.submit(Order("a", "AAA", 1, 400, price=100.0))
    for o, why in (
        (Order("b", "AAA", 1, 101, price=100.0), "position would be"),
        (Order("c", "BBB", 1, 501, price=100.0), "in one order"),
        (Order("d", "AAA", -1, 401, price=100.0), "would turn"),
        (Order("e", "AAA", 1, 0, price=100.0), "sensible"),
        (Order("f", "AAA", 1, 1), "sensible"),
        (Order("g", "SPY", -1, 5001, price=100.0), "in one order"),
    ):
        with pytest.raises(Refused, match=why):
            g.submit(o)
    g.submit(Order("h", "SPY", -1, 4000, price=100.0))
    g.submit(Order("i", "AAA", -1, 400, price=100.0))
    assert sim.held == {"SPY": -4000}


def test_an_exit_sent_twice_is_refused_while_the_first_is_on_its_way(sim):
    g = Guard(sim, fresh=0.0)
    g.submit(Order("a", "AAA", 1, 400, price=100.0))
    g.submit(Order("b", "AAA", -1, 400, "close", 100.0))
    with pytest.raises(Refused, match="would turn"):
        g.submit(Order("c", "AAA", -1, 400, "close", 100.0))


def test_an_exit_is_not_refused_because_the_picture_is_old(sim, monkeypatch):
    clock = [0.0]
    monkeypatch.setattr(guard.time, "monotonic", lambda: clock[0])
    g = Guard(sim)
    g.check(Order("a", "AAA", 1, 1, price=100.0))  # looks: nothing held
    sim.held = {"AAA": 600}
    clock[0] = 5.0
    g.submit(Order("b", "AAA", -1, 600, price=80.0))
    assert sim.held == {}


def test_the_total_counts_open_orders_and_shorts(sim):
    g = Guard(sim, replace(LIMITS, stock_total=100_000), fresh=1e9)
    g.submit(Order("a", "AAA", 1, 500, price=100.0))
    g.submit(Order("b", "BBB", -1, 400, "close", 100.0))
    with pytest.raises(Refused, match="stock positions"):
        g.submit(Order("c", "CCC", 1, 101, price=100.0))
    g.submit(Order("d", "CCC", 1, 100, price=100.0))


def test_orders_a_minute(sim):
    g = Guard(sim, replace(LIMITS, orders_per_minute=2))
    for k in "ab":
        g.submit(Order(k, "SPY", 1, 1, price=100.0))
    with pytest.raises(Unsent, match="last minute"):  # it waits, it is not refused
        g.submit(Order("c", "SPY", 1, 1, price=100.0))
    g.submit(Order("d", "SPY", -1, 1, price=100.0))  # an exit still may
    with pytest.raises(Unsent, match="last minute"):
        g.submit(Order("e", "SPY", -1, 1, price=100.0))


def test_after_a_bad_day_positions_can_only_get_smaller(sim, monkeypatch):
    sim.held = {"AAA": 100}
    monkeypatch.setattr(sim, "account", lambda: Account(979_000, 1e6, 0, 0, False, True))
    g = Guard(sim, fresh=0.0)
    with pytest.raises(Refused, match="lost today"):
        g.submit(Order("a", "AAA", 1, 1, price=100.0))
    g.submit(Order("b", "AAA", -1, 60, price=100.0))
    assert sim.held == {"AAA": 40}


def test_an_order_without_an_answer_still_counts(sim, monkeypatch):
    g = Guard(sim, fresh=1e9)

    def lost(o):
        raise Unknown("timeout")

    monkeypatch.setattr(sim, "submit", lost)
    with pytest.raises(Unknown):
        g.submit(Order("a", "AAA", 1, 500, price=100.0))
    with pytest.raises(Refused, match="position would be"):
        g.submit(Order("b", "AAA", 1, 1, price=100.0))


def test_the_kill_switch(sim):
    g = Guard(sim, fresh=0.0)
    guard.kill(sim)
    assert sim.halted
    with pytest.raises(Refused, match="kill switch"):
        g.submit(Order("a", "AAA", 1, 1, price=100.0))
    guard.release(sim)
    g.submit(Order("a", "AAA", 1, 1, price=100.0))


# --------------------------------------------------------------------------- Alpaca's answers

ANSWER = {"client_order_id": "x", "symbol": "AAA", "side": "buy", "qty": "5", "time_in_force": "opg",
          "status": "accepted", "filled_qty": "0", "filled_avg_price": None, "id": "1"}  # fmt: skip


def alpaca(monkeypatch, post, get=lambda r: httpx.Response(404)):
    monkeypatch.setattr(B.time, "sleep", lambda s: None)
    seen = []

    def answer(r):
        seen.append(r)
        assert r.url.host == "paper-api.alpaca.markets"
        x = post if r.method == "POST" else get(r)
        if isinstance(x, Exception):
            raise x
        return x

    return Alpaca(httpx.MockTransport(answer), ("PKTEST", "s")), seen


ORDER = Order("x", "AAA", 1, 5, B.OPEN, 10.0)


def test_an_accepted_order(monkeypatch):
    a, seen = alpaca(monkeypatch, httpx.Response(200, json=ANSWER))
    s = a.submit(ORDER)
    body = json.loads(seen[0].content)
    assert (s.status, s.kind, s.over) == ("accepted", B.OPEN, False)
    assert (body["time_in_force"], body["type"], body["client_order_id"]) == ("opg", "market", "x")


def test_a_lost_answer_is_looked_up(monkeypatch):
    lost = httpx.ReadTimeout("t")
    a, seen = alpaca(monkeypatch, lost, lambda r: httpx.Response(200, json=ANSWER))
    assert a.submit(ORDER).broker_id == "1"
    assert [r.method for r in seen] == ["POST", "GET"]
    with pytest.raises(Unsent):
        alpaca(monkeypatch, lost)[0].submit(ORDER)
    with pytest.raises(Unknown):
        alpaca(monkeypatch, lost, lambda r: httpx.Response(500))[0].submit(ORDER)


def test_refusals(monkeypatch):
    with pytest.raises(Rejected, match="wash"):
        alpaca(monkeypatch, httpx.Response(403, json={"message": "potential wash trade"}))[0].submit(ORDER)
    with pytest.raises(Unsent):
        alpaca(monkeypatch, httpx.Response(429))[0].submit(ORDER)
    twice = httpx.Response(422, json={"message": "client_order_id must be unique"})
    a, _ = alpaca(monkeypatch, twice, lambda r: httpx.Response(200, json=ANSWER))
    assert a.submit(ORDER).broker_id == "1"


def test_only_paper_keys():
    with pytest.raises(BrokerError, match="paper"):
        Alpaca(keys=("AKLIVE", "s"))
