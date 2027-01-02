"""The hard limits, and what the Alpaca client makes of each kind of answer."""

import json
import sys
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import httpx
import polars as pl
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import borrow_list, guard  # noqa: E402
from veyra_live import broker as B  # noqa: E402
from veyra_live.broker import Account, Alpaca, BrokerError, Rejected, Unknown, Unsent  # noqa: E402
from veyra_live.guard import Guard, Refused  # noqa: E402
from veyra_live.settings import NY  # noqa: E402
from veyra_live.sim import Sim  # noqa: E402
from world import capped  # noqa: E402

D = date(2021, 3, 2)


@pytest.fixture
def sim(monkeypatch, tmp_path):
    monkeypatch.setattr(guard, "KILL", tmp_path / "KILL")
    monkeypatch.setattr(guard, "AGAIN", 0.0)
    monkeypatch.setattr(guard, "MONEY_OLD", 0.0)
    at = datetime(2021, 3, 2, 11, 0, tzinfo=NY)
    monkeypatch.setattr(guard, "now", lambda: at.astimezone(UTC))
    return Sim(lambda s: 100.0, {D: at.replace(hour=16)}, lambda: at)


def test_limits(sim):
    g = Guard(sim)
    g.submit(capped("a", "AAA", 1, 50, price=100.0))
    for o, why in (
        (capped("b", "AAA", 1, 11, price=100.0), "position would be"),
        (capped("c", "BBB", 1, 56, price=100.0), "in one order"),
        (capped("d", "AAA", -1, 51, price=100.0), "would turn"),
        (capped("e", "AAA", 1, 0, price=100.0), "sensible"),
        (capped("f", "AAA", 1, 1), "sensible"),
        (capped("f", "AAA", 1, 1, price=100.0, limit=-1.0), "sensible"),
        (capped("g", "SPY", -1, 501, price=100.0), "in one order"),
    ):
        with pytest.raises(Refused, match=why):
            g.submit(o)
    g.submit(capped("h", "SPY", -1, 400, price=100.0))
    g.submit(capped("i", "AAA", -1, 50, price=100.0))
    assert sim.held == {"SPY": -400}


def test_an_exit_sent_twice_is_refused_while_the_first_is_on_its_way(sim):
    g = Guard(sim)
    g.submit(capped("a", "AAA", 1, 40, price=100.0))
    g.submit(capped("b", "AAA", -1, 40, "close", 100.0))
    with pytest.raises(Refused, match="would turn"):
        g.submit(capped("c", "AAA", -1, 40, "close", 100.0))
    with pytest.raises(Refused, match="nothing left"):  # at the market it would be the same shares again
        g.submit(capped("d", "AAA", -1, 40, "market", 100.0, reduce=True))


def test_an_exit_is_not_refused_because_the_picture_is_old(sim, monkeypatch):
    monkeypatch.setattr(guard, "AGAIN", 2.0)
    clock = [0.0]
    monkeypatch.setattr(guard.time, "monotonic", lambda: clock[0])
    g = Guard(sim)
    g.look()  # nothing held
    sim.held = {"AAA": 60}
    clock[0] = 5.0
    g.submit(capped("b", "AAA", -1, 60, price=80.0, reduce=True))
    assert sim.held == {}


def test_an_old_picture_is_good_enough_to_get_out_and_not_to_get_in(sim, monkeypatch):
    clock = [0.0]
    monkeypatch.setattr(guard.time, "monotonic", lambda: clock[0])
    sim.held = {"AAA": 60}
    g = Guard(sim)
    g.look()

    def down(*a):
        raise BrokerError("HTTP 500")

    monkeypatch.setattr(sim, "positions", down)
    clock[0] = guard.OLD + 1
    with pytest.raises(guard.Blind):
        g.submit(capped("a", "BBB", 1, 1, price=100.0))
    with pytest.raises(guard.Blind):  # nor a hedge: its size would be a guess
        g.submit(capped("a", "SPY", 1, 1, price=100.0))
    assert g.submit(capped("b", "AAA", -1, 90, price=100.0, reduce=True)).qty == 60
    assert sim.held == {}


def test_the_total_counts_open_orders_and_shorts(sim):
    g = Guard(sim)
    for i in range(int(g.limits.stock_total // 5_000 + 0.01)):  # $5,000 each, long and short, filled and on their way
        g.submit(capped(f"a{i}", f"S{i}", (-1) ** i, 50, "close" if i % 3 else "market", 100.0))
    with pytest.raises(Refused, match="stock positions"):
        g.submit(capped("b", "CCC", 1, 1, price=100.0))
    g.submit(capped("c", "S0", -1, 50, price=100.0))
    g.submit(capped("d", "CCC", 1, 50, price=100.0))


def test_orders_a_day(sim, monkeypatch):
    """Not a real day's number: it ends a loop that has gone wild."""
    monkeypatch.setattr(guard, "MOST_A_DAY", 3)
    g = Guard(sim)
    for k in "abc":
        g.submit(capped(k, "SPY", 1, 1, price=100.0))
    with pytest.raises(Refused, match="too many"):
        g.submit(capped("d", "XLF", 1, 1, price=100.0))
    assert g.submit(capped("e", "SPY", -1, 3, price=100.0, reduce=True)).over  # out it goes all the same


def test_after_a_bad_day_positions_can_only_get_smaller(sim, monkeypatch):
    sim.held = {"AAA": 40}
    monkeypatch.setattr(sim, "account", lambda: Account(97_900, 1e5, 0, False))
    g = Guard(sim)
    with pytest.raises(Refused, match="lost today"):
        g.submit(capped("a", "AAA", 1, 1, price=100.0))
    g.submit(capped("b", "AAA", -1, 30, price=100.0))
    g.submit(capped("c", "SPY", 1, 10, price=100.0))  # a hedge is wanted all the more
    assert sim.held == {"AAA": 10, "SPY": 10}


def test_an_order_without_an_answer_still_counts(sim, monkeypatch):
    g = Guard(sim)
    g.look()
    monkeypatch.setattr(guard, "AGAIN", 1e9)

    def lost(o):
        raise Unknown("timeout")

    monkeypatch.setattr(sim, "submit", lost)
    with pytest.raises(Unknown):
        g.submit(capped("a", "AAA", 1, 55, price=100.0))
    with pytest.raises(Refused, match="position would be"):
        g.submit(capped("b", "AAA", 1, 10, price=100.0))


@pytest.mark.parametrize("flatten", [False, True])
def test_kill_waits_for_an_auction_that_cannot_be_cancelled_any_more(sim, monkeypatch, flatten):
    at = [datetime(2021, 3, 2, 9, 27, tzinfo=NY)]
    monkeypatch.setattr(sim, "_clock", lambda: at[0])
    sim.submit(capped("a", "AAA", 1, 10, "open", price=100.0))
    at[0] += timedelta(seconds=65)
    monkeypatch.setattr(guard.time, "sleep", lambda s: at.__setitem__(0, at[0] + timedelta(seconds=s)))
    text = guard.kill(sim, flatten)
    assert "PROBLEMS" not in text and at[0] < datetime(2021, 3, 2, 9, 33, tzinfo=NY)
    assert all(o.over for o in sim.all.values()) and not sim.held


def answers(monkeypatch, answer):
    """The client in front of a broker that gives ``answer``, or what it makes of each request; and the requests."""
    seen = []

    def f(r):
        seen.append(r)
        return answer(r) if callable(answer) else answer

    monkeypatch.setattr(B.time, "sleep", lambda s: None)
    return Alpaca(httpx.MockTransport(f), ("PKx", "x")), seen


def record(**k):
    return {"client_order_id": "x", "symbol": "A", "side": "buy", "qty": "5", "time_in_force": "day", "status": "new", "filled_qty": "0",
            "filled_avg_price": None, "id": "b1", "submitted_at": "2021-03-02T14:39:00.123456789Z", "filled_at": None,
            "limit_price": None} | k  # fmt: skip


@pytest.mark.parametrize("side, kind, want", [(1, "market", ("buy", "day")), (-1, "open", ("sell", "opg")), (-1, "close", ("sell", "cls"))])
def test_side_and_kind_there_and_back(monkeypatch, side, kind, want):
    a, seen = answers(monkeypatch, httpx.Response(200, json=record(side=want[0], time_in_force=want[1])))
    s = a.submit(capped("x", "A", side, 5, kind, 10.0))
    sent = json.loads(seen[0].content)
    assert (sent["side"], sent["time_in_force"]) == want and (s.side, s.kind) == (side, kind)


def test_a_server_that_fails_has_not_refused(monkeypatch):
    a, _ = answers(monkeypatch, lambda r: httpx.Response(503) if r.method == "POST" else httpx.Response(200, json=record()))
    assert a.submit(capped("x", "A", 1, 5, price=10.0)).broker_id == "b1"  # it had arrived


def test_a_blocked_account(monkeypatch):
    good = {"equity": "1", "last_equity": "1", "buying_power": "1", "status": "ACTIVE", "trading_blocked": False, "account_blocked": False,
            "trade_suspended_by_user": False}  # fmt: skip
    for bad in ({}, {"status": "X"}, {"trading_blocked": True}, {"account_blocked": True}, {"trade_suspended_by_user": True}):
        a, _ = answers(monkeypatch, httpx.Response(200, json=good | bad))
        assert bool(a.account().blocked) == bool(bad)


def test_what_can_be_shorted(monkeypatch):
    x = {"tradable": True, "shortable": True, "easy_to_borrow": True}
    a, _ = answers(monkeypatch, httpx.Response(200, json=[
        x | {"symbol": "EASY"}, x | {"symbol": "HARD", "easy_to_borrow": False}, x | {"symbol": "NOW", "borrow_status": "hard_to_borrow"}]))  # fmt: skip
    assert [k for k, v in a.assets().items() if v.shortable] == ["EASY"]


def test_the_list_of_what_can_be_shorted_is_kept_once_a_day(monkeypatch, tmp_path):
    monkeypatch.setattr(borrow_list, "LIVE", tmp_path)
    rows = [{"symbol": f"S{i}", "tradable": True, "shortable": i % 2 == 0, "easy_to_borrow": False, "other": 1} for i in range(1200)]
    a, seen = answers(monkeypatch, httpx.Response(200, json=rows))
    x = pl.read_parquet(borrow_list.keep(D, a))
    assert x.height == 1200 and x["shortable"].sum() == 600 and x["borrow_status"].null_count() == 1200
    borrow_list.keep(D, a)
    assert len(seen) == 1
    a, _ = answers(monkeypatch, httpx.Response(200, json=rows[:5]))
    with pytest.raises(ValueError, match="only 5"):
        borrow_list.keep(date(2021, 3, 3), a)
    assert len(list(tmp_path.rglob("*.parquet"))) == 1


def test_the_calendar_knows_early_closes(monkeypatch):
    a, _ = answers(monkeypatch, httpx.Response(200, json=[{"date": "2021-03-02", "open": "09:30", "close": "13:00"}]))
    assert a.sessions(D, D) == {D: datetime(2021, 3, 2, 13, tzinfo=NY)}


def test_more_orders_than_one_page(monkeypatch):
    every = [record(id=f"b{i}", client_order_id=f"o{i}", submitted_at=f"2021-03-02T14:{i // 60:02d}:{i % 60:02d}.5Z") for i in range(700)]

    def page(r):
        after = datetime.fromisoformat(r.url.params["after"])
        return httpx.Response(200, json=[o for o in every if datetime.fromisoformat(o["submitted_at"]) > after][:500])

    a, _ = answers(monkeypatch, page)
    assert len(a.orders(datetime(2021, 3, 2, tzinfo=NY))) == 700


def test_a_kill_that_half_worked_is_no_success(monkeypatch):
    a, _ = answers(monkeypatch, httpx.Response(207, json=[{"status": 200}, {"status": 500}]))
    with pytest.raises(BrokerError):
        a.close_all()
    a, _ = answers(monkeypatch, httpx.Response(200, json={"suspend_trade": False}))
    with pytest.raises(BrokerError):
        a.suspend(True)


def test_limits_that_only_a_bad_day_reaches(sim, monkeypatch):
    g = Guard(sim)
    g.look()
    monkeypatch.setattr(g, "look", lambda: None)  # a second look, if the clock moved on, would take the shares away again
    g._held["XLF"] = 1150
    with pytest.raises(Refused, match="position would be"):
        g.check(capped("a", "XLF", 1, 100, price=100.0))
    g._held.clear()
    g._count["AAA"] = guard.MOST_A_NAME
    with pytest.raises(Refused, match="too many"):
        g.check(capped("b", "AAA", 1, 1, price=100.0))
    g._count.clear()
    monkeypatch.setattr(guard, "MONEY_OLD", 1e9)
    g._money_at -= guard.MONEY_DEAD + 5
    with pytest.raises(guard.Blind, match="account"):
        g.check(capped("c", "AAA", 1, 1, price=100.0))


def test_half_an_answer_is_asked_for_again(monkeypatch):
    n = []

    def answer(r):
        n.append(r)
        return httpx.Response(200, content=b'{"equity": "1' if len(n) == 1 else b"[]")

    monkeypatch.setattr(B.time, "sleep", lambda s: None)
    a = Alpaca(httpx.MockTransport(answer), ("PKx", "x"))
    assert a.positions() == {} and len(n) == 2


def test_the_kill_switch(sim):
    g = Guard(sim)
    guard.kill(sim, pause=0)
    assert sim.halted
    with pytest.raises(Refused, match="kill switch"):
        g.submit(capped("a", "AAA", 1, 1, price=100.0))
    guard.release(sim)
    g.submit(capped("a", "AAA", 1, 1, price=100.0))


def test_a_blocked_account_or_none_at_all_opens_nothing(sim, monkeypatch):
    ok = sim.account()
    monkeypatch.setattr(sim, "account", lambda: replace(ok, blocked=True))
    with pytest.raises(Refused, match="blocked"):
        Guard(sim).submit(capped("a", "AAA", 1, 1, price=100.0))

    def down():
        raise BrokerError("HTTP 500")

    monkeypatch.setattr(sim, "account", down)
    with pytest.raises(guard.Blind):
        Guard(sim).submit(capped("a", "AAA", 1, 1, price=100.0))
    sim.held = {"AAA": 5}
    Guard(sim).submit(capped("b", "AAA", -1, 5, price=100.0, reduce=True))
    assert sim.held == {}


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


ORDER = capped("x", "AAA", 1, 5, B.OPEN, 10.0)


def test_an_accepted_order(monkeypatch):
    a, seen = alpaca(monkeypatch, httpx.Response(200, json=ANSWER))
    s = a.submit(ORDER)
    body = json.loads(seen[0].content)
    assert (s.status, s.kind, s.over) == ("accepted", B.OPEN, False)
    assert (body["time_in_force"], body["type"], body["client_order_id"]) == ("opg", "limit", "x")


@pytest.mark.parametrize(("limit", "side", "sent"), [(10.019, 1, "10.01"), (10.011, -1, "10.02"), (10.02, 1, "10.02"),
                                                     (0.12345, 1, "0.1234"), (0.12341, -1, "0.1235")])  # fmt: skip
def test_a_limit_order_is_never_sent_at_a_worse_price(monkeypatch, limit, side, sent):
    a, seen = alpaca(monkeypatch, httpx.Response(200, json=ANSWER | {"limit_price": sent}))
    s = a.submit(replace(ORDER, limit=limit, side=side))
    body = json.loads(seen[0].content)
    assert (body["time_in_force"], body["type"], body["limit_price"]) == ("opg", "limit", sent)
    assert s.limit == float(sent)


def test_all_requests_count_and_a_429_stops_them_for_a_while(monkeypatch):
    clock = [100.0]
    monkeypatch.setattr(B.time, "monotonic", lambda: clock[0])
    a, _ = alpaca(monkeypatch, httpx.Response(200, json=ANSWER), lambda r: httpx.Response(200, json=[]))
    a.submit(ORDER)
    a.positions()
    assert a.used == 2
    clock[0] += 61
    assert a.used == 0
    b, _ = alpaca(monkeypatch, httpx.Response(429))
    with pytest.raises(Unsent):
        b.submit(ORDER)
    assert b.used > 1000
    clock[0] += 11
    assert b.used == 1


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
