"""What reviews found: positions that vanish, orders that come back, days that go wrong."""

import math
import sqlite3
import threading
from contextlib import suppress
from dataclasses import replace
from datetime import datetime, time, timedelta

import httpx
import pytest
from veyra_live import broker, engine, guard, hands
from veyra_live.broker import (
    CLOSE,
    MARKET,
    OPEN,
    Account,
    Alpaca,
    Asset,
    BrokerError,
    Rejected,
    State,
    Unknown,
    Unsent,
)
from veyra_live.guard import Guard, Refused
from veyra_live.journal import HEDGE, STOCK
from veyra_live.model import LAST_OPEN, Decision, Exit
from veyra_live.outbox import Outbox
from veyra_live.settings import NY
from veyra_live.sim import Sim
from world import DAYS, NORMS, PX, SESSIONS, D, World, capped, norm, ny, trade

X = DAYS[2]
SLEEP = guard.time.sleep  # the real one
HALVES = (Exit("A", 0.5, 0), Exit("B", 0.5, 3))


@pytest.fixture(params=["paper", "auctions"])
def w(monkeypatch, tmp_path, request):
    monkeypatch.setattr(guard.time, "sleep", lambda s: None)
    return World(monkeypatch, tmp_path, request.param == "auctions")


def night(w, *more):
    """AAA bought at the open of ``D`` and hedged, the time is 10:00."""
    w.trades += [trade(), *more]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 10, 0))
    assert w.held == {"AAA": 50, "XLF": -25}


def day(w, d, a=(9, 20), b=(16, 5), step=30):
    w.engine(d)
    w.run(ny(d, *a), ny(d, *b), step=step)


def slow(w, secs=8):
    """Market orders fill some seconds after they were accepted, as at a real broker."""
    sim, old = w.sim, w.sim._trade

    def settle():
        wait = {k: s for k, s in sim.all.items() if not s.over and s.kind == MARKET
                and (w.at - datetime.fromisoformat(s.submitted)).total_seconds() < secs}  # fmt: skip
        for k in wait:
            del sim.all[k]
        old()
        sim.all.update(wait)

    sim._trade = settle


def refuse(w, bad):
    """The broker refuses the orders for which ``bad`` is true. Returns how to end that."""
    real = w.sim.submit

    def submit(o):
        if bad(o):
            raise Rejected("no")
        return real(o)

    w.sim.submit = submit
    return lambda: setattr(w.sim, "submit", real)


# ---- positions that are gone


@pytest.mark.parametrize("how", ["flatten", "by hand"])
def test_what_is_gone_is_not_sold_again(w, how):
    night(w)
    if how == "flatten":
        guard.kill(w.sim, flatten=True)
        w.run(ny(D, 10, 0), ny(D, 10, 5))
        guard.release(w.sim)
    else:
        w.sim.held.clear()
    w.run(ny(D, 10, 5), ny(D, 16, 5))
    for d in DAYS[2:4]:
        day(w, d, step=60)
    assert w.held == {} and set(w.e.odd) == {"AAA"}  # the ETF is taken over at once
    done, rest = w.journal.adopt(d, {})
    assert len(done) == 1 and not rest and w.journal.lots() == [] and w.journal.book() == {}
    day(w, DAYS[4], step=60)
    assert w.held == {} and not w.e.odd and not w.e.halted


def test_only_what_is_there_is_sold(w):
    night(w)
    w.sim.held["AAA"] = 30
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    day(w, X, step=60)
    assert w.held.get("AAA", 0) == 0 and w.held.get("XLF", 0) == 0


def test_adopting_keeps_the_lots_and_their_hedge_in_step(w):
    w.trades.append(trade(entry="market", t=90, exits=HALVES))
    day(w, D, (11, 0), (11, 10))
    assert w.held["AAA"] == 50
    w.sim.held["AAA"], w.sim.held["BBB"] = 40, 7
    done, rest = w.journal.adopt(D, w.held)
    assert done == ["AAA: 50 -> 40"] and rest == ["BBB: ours 0, the broker's 7"]
    assert sum(x.left for x in w.journal.lots()) == 40
    del w.sim.held["BBB"]
    for d in DAYS[1:5]:
        day(w, d, (9, 20) if d != D else (11, 20), step=60)
    assert w.held == {}


# ---- hedges that stay behind


@pytest.mark.parametrize("d, a", [(D, (15, 41)), (D, (15, 51)), (X, (9, 40))])
@pytest.mark.parametrize("lag", [0, 3, 8])
def test_a_long_outage_leaves_no_hedge_behind(w, d, a, lag):
    if lag:
        slow(w, lag)
    w.trades.append(trade())
    day(w, D, (9, 20), (9, 28), step=20)
    day(w, d, a, step=5)
    assert w.held == {}


def test_a_late_etf_price_leaves_no_hedge_behind(w):
    slow(w, 3)
    real = w.latest
    w.latest = lambda s: {k: v for k, v in real(s).items() if k != "XLF"}
    w.trades.append(trade())
    day(w, D, (9, 20), (15, 50))
    w.latest = real
    w.run(ny(D, 15, 50), ny(D, 16, 5), step=5)
    assert w.held == {}


def test_the_hedge_stays_as_long_as_its_stock_cannot_leave(w):
    night(w)
    end = refuse(w, lambda o: o.symbol == "AAA")
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert w.held == {"AAA": 50, "XLF": -25}
    end()
    day(w, X)
    assert w.held == {}


# ---- orders that are not what they seem


def test_an_exit_that_arrives_between_two_looks_is_sent_once(w):
    w.auction()
    night(w)
    real, find, late = w.sim.submit, w.sim.find, []

    def submit(o):
        if o.kind == CLOSE and o.symbol == "AAA" and not late:
            late.append(o)
            raise Unknown("no answer")
        return real(o)

    def look(i):
        r = find(i)
        if r is None and late and i == late[0].id:
            real(late[0])  # arrives just after this answer
        return r

    w.sim.submit, w.sim.find = submit, look
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert len([k for k in w.sim.all if "-close-AAA" in k]) == 1
    day(w, X)
    assert w.held == {}


def test_an_id_that_is_taken_is_never_called_rejected(monkeypatch):
    monkeypatch.setattr(broker.time, "sleep", lambda s: None)
    a = Alpaca(httpx.MockTransport(lambda r: httpx.Response(422, json={"message": "client_order_id must be unique"})
                                   if r.method == "POST" else httpx.Response(404)), ("PKTEST", "s"))  # fmt: skip
    with pytest.raises(Unknown):
        a.submit(capped("x", "AAA", 1, 5, OPEN, 10.0))


def test_a_suspended_order_is_not_replaced_while_it_can_come_back(w):
    w.auction()
    night(w)
    w.run(ny(D, 15, 39), ny(D, 15, 44))
    k = next(k for k in w.sim.all if "-close-AAA" in k)
    w.sim.cancel = lambda s: None  # nor can it be cancelled
    w.sim.all[k] = replace(w.sim.all[k], status="suspended")
    w.run(ny(D, 15, 45), ny(D, 15, 47))
    w.sim.all[k] = replace(w.sim.all[k], status="accepted")
    w.run(ny(D, 15, 48), ny(D, 16, 5))
    assert w.held == {} and any("suspended" in x for x in w.said)


def test_a_fill_reported_after_the_cancel_is_noticed(w):
    w.trades.append(trade())
    day(w, D, (9, 20), (9, 29))
    (k,) = w.sim.all
    w.sim.all[k] = replace(w.sim.all[k], status="canceled")
    w.run(ny(D, 9, 30), ny(D, 9, 31, 40))
    assert w.held["AAA"] == 50  # bought at the market already
    w.sim.all[k] = replace(w.sim.all[k], status="canceled", filled=30, price=50.0)
    w.sim.held["AAA"] += 30
    w.run(ny(D, 9, 32), ny(D, 9, 40))
    assert w.held == {"AAA": 80, "XLF": -40} and not w.e.halted
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert w.held == {}


def test_yesterdays_orders_are_not_sent_today(w):
    real = w.sim.submit

    def lost(o):
        raise Unsent("no network")

    w.sim.submit = lost
    w.trades.append(trade())
    day(w, D, (9, 25, 20), (9, 26))
    assert len(w.journal.orders(D)) == 1
    w.sim.submit, w.trades = real, []
    day(w, X)
    assert w.held == {} and w.sim.all == {}


def test_yesterdays_unsent_exit_leaves_in_the_morning(w):
    w.auction()
    night(w)
    real = w.sim.submit

    def lost(o):
        raise Unsent("no network")

    w.sim.submit = lost
    w.run(ny(D, 15, 43), ny(D, 15, 44))
    assert len(w.journal.orders(D)) > 2
    w.sim.submit = real
    day(w, X, (9, 0), (9, 45))
    assert w.held == {}


def test_a_stale_entry_into_a_halt_is_withdrawn(w):
    real, w.sim._trade = w.sim._trade, lambda: None
    w.trades.append(trade(entry="market", t=90))
    day(w, D, (11, 0), (11, 20))
    assert len(w.sim.all) == 3 and all(s.over for s in w.sim.all.values())
    w.sim._trade = real
    w.run(ny(D, 14, 0), ny(D, 14, 5))
    assert w.held == {}


@pytest.mark.parametrize("bad", ["none", "error"])
def test_one_order_that_cannot_be_cancelled_stops_no_exit(w, bad):
    night(w)
    w.trades.append(trade("BBB", entry="market", t=359))
    real, submit = w.sim._trade, w.sim.submit

    def halted():
        b = {i: s for i, s in w.sim.all.items() if s.symbol == "BBB"}
        for i in b:
            del w.sim.all[i]
        real()
        w.sim.all.update(b)

    def busy(o):
        if o.symbol == "BBB":
            raise Unsent("429")
        return submit(o)

    def cancel(s):
        raise BrokerError("cancel: HTTP 500")

    w.sim._trade = halted
    if bad == "error":
        w.sim.cancel = cancel
    else:
        w.sim.submit = busy
    w.run(ny(D, 15, 28), ny(D, 16, 5))
    assert w.decisions()["T-BBB"][0] == "traded" and "AAA" not in w.held


# ---- limits


def test_orders_that_reduce_pass_every_dollar_limit():
    class B:
        def __init__(self, **k): self.q = k
        def orders(self, after): return []
        def positions(self): return {s: broker.Position(s, q, 100.0) for s, q in self.q.items()}
        def account(self): return Account(90_000, 1e5, 0, False)
        def submit(self, o): return State(o.id, o.symbol, o.side, o.qty, o.kind, "filled", o.qty)
        def find(self, i): return None

    g = Guard(B(XLF=-6000, AAA=700))
    g.look()
    assert g.submit(capped("a", "XLF", 1, 6000, CLOSE, 100.0, True)).qty == 6000
    assert g.submit(capped("b", "AAA", -1, 900, CLOSE, 100.0, True)).qty == 700
    for o in (capped("c", "BBB", -1, 5, CLOSE, 100.0, True), capped("d", "AAA", 1, 5, CLOSE, 100.0, True)):
        with pytest.raises(Refused, match="nothing left"):
            g.submit(o)


def test_the_loss_stop_lets_hedges_through(w, monkeypatch):
    w.trades.append(trade())
    day(w, D, (9, 20), (9, 29))
    monkeypatch.setattr(w.sim, "account", lambda: Account(97_900, 1e5, 4e5, False))
    w.trades.append(trade("BBB", entry="market", t=90))
    w.run(ny(D, 9, 30), ny(D, 11, 10), step=30)
    assert w.held == {"AAA": 50, "XLF": -25} and any("lost today" in x for x in w.said)


def many(w, monkeypatch, n, **kw):
    """``n`` trades in as many stocks."""
    for i in range(n):
        s = f"N{i:02}"
        monkeypatch.setitem(PX, s, 50.0)
        w.px[s], w.sim.known[s] = 50.0, Asset(s, True, True)
        monkeypatch.setitem(NORMS, s, norm(s))
        w.trades.append(trade(s, **kw))


def test_forty_trades_against_one_etf_are_hedged(w, monkeypatch):
    many(w, monkeypatch, 40)
    day(w, D, (9, 20), (10, 0))
    h = w.held
    stock = sum(q * 50 for s, q in h.items() if s != "XLF")
    assert stock > 95_000 and h["XLF"] * 100 == pytest.approx(-stock, rel=0.01)
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert w.held == {}


def test_a_full_book_of_limit_orders_passes_the_guard(w, monkeypatch):
    """They count with 80% when the room is shared out, so together they are more than the capital."""
    many(w, monkeypatch, 60, limit=50.0)
    day(w, D, (9, 20), (9, 29))
    assert len(w.sim.all) == 60 and not any("not placed" in x for x in w.said)


# ---- starting in a bad state


@pytest.mark.parametrize("how", [
    "differ",
    "no answer"])  # fmt: skip
def test_no_trade_before_the_positions_were_compared(w, how):
    w.trades.append(trade())
    if how == "differ":
        w.sim.held["AAA"] = 7
    else:
        w.sim.positions = lambda: (_ for _ in ()).throw(BrokerError("no answer"))
    w.engine()
    w.run(ny(D, 9, 26), ny(D, 9, 29))
    assert w.sim.all == {}


def test_the_market_instead_of_the_auction_is_for_the_first_minutes(w):
    refuse(w, lambda o: o.kind == OPEN)
    w.trades.append(trade())
    day(w, D, (9, 25), (9, 26))
    day(w, D, (15, 0), (15, 5))
    assert w.held == {} and any("not placed" in x for x in w.said)


@pytest.mark.parametrize("where", ["before", "after"])
def test_a_crash_between_decision_and_order_loses_neither(w, monkeypatch, where):
    class Dead(BaseException): ...

    def die(*a, **k):
        if where == "after":
            real(*a, **k)
        raise Dead

    w.trades.append(trade())
    w.engine()
    real = w.e._send
    with monkeypatch.context() as m:
        m.setattr(w.e, "_send", die)
        with pytest.raises(Dead):
            w.run(ny(D, 9, 25, 10), ny(D, 9, 26))
    w.engine()
    w.run(ny(D, 9, 26), ny(D, 9, 40))
    assert w.held == {"AAA": 50, "XLF": -25}


# ---- the kill switch


def test_flatten_goes_on_past_failures(w):
    night(w)
    n = []

    def cancel_all():
        n.append(1)
        if len(n) < 3:
            raise BrokerError("1 of 2 failed")
        return 0

    w.sim.cancel_all = cancel_all
    text = guard.kill(w.sim, flatten=True)
    assert w.held == {} and "no positions" in text and "PROBLEMS" not in text


def test_a_fraction_hides_nothing_else():
    x = [{"symbol": "AAA", "qty": "500", "current_price": "50", "avg_entry_price": "50"},
         {"symbol": "ZZZ", "qty": "0.5", "current_price": "9", "avg_entry_price": "9"}]  # fmt: skip
    a = Alpaca(httpx.MockTransport(lambda r: httpx.Response(200, json=x)), ("PKTEST", "s"))
    assert {s: p.qty for s, p in a.positions().items()} == {"AAA": 500, "ZZZ": 0}


def test_a_cancel_without_an_answer_is_a_broker_error():
    def f(r):
        raise httpx.ReadTimeout("t")

    with pytest.raises(BrokerError):
        Alpaca(httpx.MockTransport(f), ("PKTEST", "s")).cancel(State("x", "A", 1, 1, MARKET, "new"))


def lot(w, name, symbol, side, q, leaves, hedge="XLF", ratio=1.0, at=None):
    """A lot that is held, as if it had been bought at 09:35."""
    j, x = w.journal, Exit(name, 1.0, 0, at)
    d = Decision(name, symbol, symbol, D, side, 5, "market", hedge, (x,), {}, None, ratio)
    j.decide(d, "traded", "", [leaves], [q], w.at, [1.0])
    o = capped("o" + name, symbol, side, q, MARKET, w.px[symbol])
    j.order(o, D, STOCK, {f"{d.id}/{name}": q})
    w.sim.held[symbol] = w.sim.held.get(symbol, 0) + side * q
    s = State(o.id, symbol, side, q, MARKET, "filled", q, w.px[symbol], "b")
    j.heard(s)
    w.sim.all[o.id] = s


def both_ways(w, long_leaves, short_leaves, q=2000):
    """AAA held long and BBB short, both hedged with XLF."""
    w.engine()
    w.at = ny(D, 9, 39)
    lot(w, "L", "AAA", 1, 500, long_leaves)
    lot(w, "S", "BBB", -1, q, short_leaves)
    w.run(ny(D, 9, 40), ny(D, 9, 50))
    assert w.held.get("XLF", 0) == q // 5 - 250


def test_a_long_and_a_short_lot_share_one_hedge(w):
    both_ways(w, DAYS[3], D)
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert w.held == {"AAA": 500, "XLF": -250}


def test_a_loop_that_lags_the_clock_does_not_miss_the_auction(w):
    """The closing auction is judged by the time of sending, not of the round's start."""
    night(w)
    w.at = ny(D, 15, 50, 30)
    w.e.step(ny(D, 15, 49, 0))
    w.e.out.pump()
    assert not [s for s in w.sim.all.values() if s.kind == CLOSE]
    w.run(ny(D, 15, 50, 40), ny(D, 16, 5))
    assert w.held == {}


def test_a_stock_that_leaves_after_the_closing_orders_takes_its_hedge_along(w):
    w.auction()
    w.trades += [trade(), trade("BBB")]
    day(w, D, (9, 20), (9, 40))
    assert w.held == {"AAA": 50, "BBB": 125, "XLF": -50}
    refuse(w, lambda o: o.symbol == "BBB" and o.kind == CLOSE)
    w.run(ny(D, 15, 39), ny(D, 15, 56))
    assert w.held == {"AAA": 50, "XLF": -25}  # the rest waits for the auction
    w.run(ny(D, 15, 57), ny(D, 16, 5))
    assert w.held == {}


def test_a_stray_share_on_the_wrong_side_does_not_block_the_hedge(w):
    night(w)
    w.journal._enter("stray", D, "fix", "XLF", 26)
    w.sim.held["XLF"] = 1
    w.run(ny(D, 10, 1), ny(D, 10, 5))
    assert w.held == {"AAA": 50, "XLF": -25}


def test_a_hedge_in_the_auction_is_taken_back_when_it_became_wrong(w):
    w.auction()
    both_ways(w, D, D)
    # AAA is in the auction and 250 XLF with it, then BBB goes at the market
    refuse(w, lambda o: o.symbol == "BBB" and o.kind == CLOSE)
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert w.held == {}


def test_a_trade_that_waits_for_a_price_until_the_close_is_written_down(w):
    w.missed = lambda at: [(trade(entry="market", t=330), "its price came too late")]
    w.engine()
    w.run(ny(D, 15, 1), ny(D, 16, 2))
    assert w.decisions() == {"T-AAA": ("missed", "its price came too late")} and w.held == {}
    assert len([x for x in w.said if "missed" in x]) == 1


def test_a_journal_that_cannot_be_written_does_not_keep_us_in(w):
    w.auction()
    night(w)
    w.e.j.db.execute("pragma query_only=on")  # as with a full disk: reading works
    w.run(ny(D, 15, 39), ny(D, 15, 45))
    assert [k for k in w.sim.all if "-close-AAA" in k] and any("journal" in x for x in w.said)
    w.e.j.db.execute("pragma query_only=off")
    w.run(ny(D, 15, 46), ny(D, 16, 5))
    assert "AAA" not in w.held


def test_kill_reaches_the_broker_without_its_file(w, monkeypatch, tmp_path):
    night(w)
    (tmp_path / "file").write_text("")
    monkeypatch.setattr(guard, "KILL", tmp_path / "file" / "KILL")
    text = guard.kill(w.sim, flatten=True)
    assert w.held == {} and "COULD NOT BE WRITTEN" in text


def test_an_etf_at_zero_with_an_order_in_the_auction_is_looked_at(w):
    """Long and short cancel out in XLF; the short leaves at the market, after the hedge went into the auction."""
    w.auction()
    both_ways(w, D, D, q=1250)
    assert "XLF" not in w.held
    refuse(w, lambda o: o.symbol == "BBB" and o.kind == CLOSE)
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert w.held == {} and w.journal.book() == {}


def test_the_hedge_of_a_halted_stock_stays_until_it_leaves(w):
    night(w)
    w.journal.db.execute("update lots set exit_at=60")
    price, w.sim.price = w.sim.price, lambda s: (_ for _ in ()).throw(LookupError()) if s == "AAA" else price(s)
    w.run(ny(D, 10, 30), ny(D, 11, 0))
    assert w.held == {"AAA": 50, "XLF": -25}
    w.sim.price = price
    w.run(ny(D, 11, 0, 20), ny(D, 11, 3))
    assert w.held == {}


def test_a_stock_left_over_by_the_auction_is_hedged_again(w):
    w.auction()
    night(w)
    w.run(ny(D, 15, 39), ny(D, 15, 55))
    (k,) = [k for k in w.sim.all if "-close-AAA" in k]
    w.sim.all[k] = replace(w.sim.all[k], status="canceled")
    w.run(ny(D, 16, 1), ny(D, 16, 5))
    assert w.held == {"AAA": 50} | ({} if w.hedge_kind == CLOSE else {"XLF": -25})  # at the market it is seen in time
    w.engine(X)
    end = refuse(w, lambda o: o.symbol == "AAA")
    w.run(ny(X, 9, 20), ny(X, 9, 45))
    assert w.held == {"AAA": 50, "XLF": -25} and any("unfilled" in x or "shares filled" in x for x in w.said)
    end()
    w.run(ny(X, 9, 46), ny(X, 9, 50))
    assert w.held == {}


def test_without_a_hedge_nothing_new_is_opened(w):
    end = refuse(w, lambda o: o.symbol == "XLF")
    w.trades += [trade(), trade("BBB", entry="market", t=90)]
    day(w, D, (9, 20), (9, 59))
    w.run(ny(D, 10, 0), ny(D, 11, 5))
    assert set(w.held) == {"AAA"} and "hedge" in w.e.halted
    end()
    w.run(ny(D, 11, 6), ny(D, 11, 9))
    assert not w.e.halted and {"AAA", "BBB", "XLF"} == set(w.held)


def test_trades_are_cut_to_the_buying_power(w):
    a = w.sim.account()
    w.sim.account = lambda: replace(a, buying_power=2_000.0)
    w.trades.append(trade())
    day(w, D, (9, 20), (9, 29))
    (o,) = w.sim.all.values()
    assert o.qty == 19  # 95% of $2,000, half of it for the hedge


def test_kill_goes_on_without_the_network(w, monkeypatch):
    night(w)
    w.sim.submit(capped("open", "BBB", 1, 5, CLOSE, 20.0))
    n = []

    def suspend(on):
        n.append(on)
        if len(n) < 3:
            raise httpx.ConnectTimeout("no network")

    monkeypatch.setattr(w.sim, "suspend", suspend)
    real, w.sim.cancel_all = w.sim.cancel_all, lambda: real() if len(n) > 1 else (_ for _ in ()).throw(ValueError("odd"))
    text = guard.kill(w.sim)
    assert "PROBLEMS" not in text and w.sim.all["open"].status == "canceled"


def test_flatten_after_kill_and_an_order_that_arrives_late(w, monkeypatch):
    night(w)
    guard.kill(w.sim)
    assert w.sim.halted and w.held
    looks, orders = [], w.sim.orders

    def late(after):
        looks.append(1)
        if len(looks) == 5:  # it passed the guard just before the switch
            w.sim._submit(capped("late", "BBB", 1, 100, MARKET, 20.0))
        return orders(after)

    monkeypatch.setattr(w.sim, "orders", late)
    guard.kill(w.sim, flatten=True)
    assert w.held == {}


def test_a_fill_that_came_while_the_program_was_off_stays_with_its_lot(w):
    w.trades.append(trade())
    day(w, D, (9, 20), (9, 27))
    (k,) = w.sim.all
    w.journal.db.execute("update orders set status='canceled' where id=?", (k,))  # what we heard last
    w.at = ny(D, 9, 32)
    w.sim.orders(w.at)
    assert w.sim.held == {"AAA": 50}
    w.trades = []
    day(w, X, b=(9, 50))
    assert w.held == {} and w.journal.book() == {}


def test_orders_that_wait_for_the_request_budget_are_not_looked_up(w):
    w.trades = [trade(), trade("BBB")]
    w.sim.used, asked, find = 200, [], w.sim.find
    w.sim.find = lambda i: asked.append(i) or find(i)
    day(w, D, (9, 25), (9, 26), step=5)
    assert not asked and not w.sim.all and len(w.e.out) == 2 and w.said == []
    w.sim.used = 0
    w.run(ny(D, 9, 26, 5), ny(D, 9, 26, 10), step=5)
    assert len(w.sim.all) == 2


def test_a_hedge_that_changes_sides_does_not_wait_behind_the_auction(w):
    """AAA stays (hedge -250 is wanted), BBB leaves in two steps: part of its hedge is in the auction already."""
    both_ways(w, DAYS[3], D)  # XLF +150
    w.sim.submit(capped("x", "XLF", -1, 60, CLOSE, 100.0))
    w.journal.order(capped("x", "XLF", -1, 60, CLOSE, 100.0), D, HEDGE)
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert w.held == {"AAA": 500, "XLF": -250}


def test_a_start_minutes_before_the_close_gets_everything_out(w):
    both_ways(w, D, D)
    w.engine()
    w.run(ny(D, 15, 58, 30), ny(D, 16, 5), step=5)
    assert w.held == {}


def test_a_hedge_is_sized_with_an_earlier_price_when_there_are_none_now(w, monkeypatch):
    w.trades.append(trade())
    e = w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 29, 30))
    assert "XLF" not in e._last

    def down(symbols):
        raise ConnectionError("no prices")

    monkeypatch.setattr(e.px, "latest", down)
    w.run(ny(D, 9, 30), ny(D, 9, 45))
    assert w.held == {"AAA": 50, "XLF": -25}


def test_the_halt_for_a_missing_hedge_ends_with_the_positions(w):
    e = w.engine()
    e.halts["hedge"], e._bare = "a hedge is missing", {"XLF": ny(D, 10, 0)}
    w.run(ny(D, 11, 0), ny(D, 11, 1))
    assert not e.halted


def test_a_stock_in_a_halt_keeps_its_hedge_over_night(w, monkeypatch):
    night(w)
    w.journal.db.execute("update lots set exit_at=60")
    old = w.sim._price
    monkeypatch.setattr(w.sim, "_price", lambda s: None if s == "AAA" else old(s))
    w.run(ny(D, 10, 29), ny(D, 16, 5), step=20)
    assert w.held == {"AAA": 50, "XLF": -25}


def test_a_refused_hedge_is_told_once_and_not_every_five_seconds(w):
    night(w)
    refuse(w, lambda o: o.symbol == "XLF")
    before = len(w.said)
    w.run(ny(D, 15, 50), ny(D, 15, 59), step=5)
    assert len(w.said) - before < 12


def test_a_lot_below_zero_can_be_put_right(w):
    """The same 50 shares left twice in our book: by ``adopt`` and by the fill of an exit."""
    night(w)
    lots = [x for x in w.journal.lots() if x.left]
    w.journal.order(capped("out", "AAA", -1, 50, MARKET, 100.0, True), D, STOCK, {x.id: x.left for x in lots})
    w.journal.adopt(D, {"XLF": -25})
    w.journal.db.execute("update orders set status='filled', filled=qty where id='out'")
    assert w.journal.book()["AAA"] == -50
    w.at += timedelta(minutes=1)
    w.journal.adopt(D, {"XLF": -25})
    assert w.journal.book() == {"XLF": -25} and not any(x.left for x in w.journal.lots())


@pytest.mark.parametrize("n, back", [(0, "expired"), (12, "canceled")])
def test_what_the_opening_auction_leaves_is_bought_at_the_market(w, n, back):
    """Alpaca's paper account has no auction: it fills at the quote for 30 seconds and gives back the rest."""
    old = w.sim._trade

    def settle():
        for k, s in w.sim.all.items():
            if s.kind == OPEN and not s.over and w.at >= ny(D, 9, 31):
                w.sim.all[k] = replace(s, status=back, filled=n, price=50.0 if n else None)
                if n:
                    w.sim.held[s.symbol] = n
        old()

    w.sim._trade = settle
    w.trades.append(trade())
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 10, 0), step=5)
    assert w.held == {"AAA": 50, "XLF": -25}
    assert [r["qty"] for r in w.journal.orders(D) if r["purpose"] == STOCK] == [50, 50 - n]
    w.engine()
    w.run(ny(D, 10, 0), ny(D, 16, 5))
    assert w.held == {}


def test_an_opening_order_taken_back_before_the_bell_stays_away(w):
    w.trades.append(trade())
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 27))
    for s in [s for s in w.sim.all.values() if s.kind == OPEN]:
        w.sim.cancel(s)
    w.run(ny(D, 9, 27, 20), ny(D, 10, 0))
    assert w.held == {}


def test_shares_without_a_trade_are_told(w):
    night(w)
    w.journal.db.execute("update lots set closed_at='x'")
    w.run(ny(D, 10, 1), ny(D, 10, 3))
    assert any("no trade" in x for x in w.said)


# ---- a broker that is stricter than ``Sim``, as Alpaca is


class Strict(Sim):
    """What ``Sim`` leaves out: a market order fills seconds after it was accepted and expires at the close, an auction
    without a price gives the order back, and from the cut-off on nothing can be taken out of an auction."""

    lag = 2.0  # seconds from accepted to filled

    def _trade(self):
        at, early = self._clock().astimezone(NY), self.all
        shut = self._sessions[at.date()]
        wait = {k: s for k, s in early.items() if not s.over and s.kind == MARKET
                and (at - datetime.fromisoformat(s.submitted)).total_seconds() < self.lag}  # fmt: skip
        self.all = {k: s for k, s in early.items() if k not in wait}
        super()._trade()
        for k, s in (self.all | wait).items():
            gone = {MARKET: shut, OPEN: ny(at.date(), 9, 31), CLOSE: shut + timedelta(minutes=1)}[s.kind]
            self.all[k] = replace(s, status="expired") if not s.over and at >= gone else s

    def cancel(self, state):
        t = self._clock().astimezone(NY).time()
        if (state.kind == OPEN and time(9, 28) <= t < time(9, 31)) or (state.kind == CLOSE and t >= time(15, 50)):
            return  # HTTP 422, which ``Alpaca.cancel`` takes for "over already"
        super().cancel(state)


@pytest.fixture
def strict(w, monkeypatch):
    w.sim = Strict(w.px.__getitem__, SESSIONS, lambda: w.at, known=w.sim.known)
    return w


NEXT_OPEN = (Exit("X", 1.0, 1, LAST_OPEN),)


def test_a_closing_entry_that_expires_leaves_a_hedge_for_one_night_only(strict, monkeypatch):
    w = strict
    w.trades.append(trade(entry="close", t=370, exits=NEXT_OPEN, side=-1))
    price = w.sim.price
    w.engine()
    w.run(ny(D, 15, 38), ny(D, 15, 59))
    assert {s.kind for s in w.sim.all.values()} == {CLOSE, w.hedge_kind}
    w.sim.price = lambda s: (_ for _ in ()).throw(LookupError()) if s == "AAA" else price(s)
    w.run(ny(D, 16, 0), ny(D, 16, 5))
    assert w.held == {"XLF": 25} and any("shares filled" in x for x in w.said)
    w.sim.price = price
    day(w, X, b=(9, 35))
    assert w.held == {} and len([s for s in w.sim.all.values() if s.symbol == "AAA"]) == 1


def test_a_closing_entry_that_comes_too_late_takes_its_hedge_along(strict):
    """Hedges are sent before entries. When the broker is slow, the entry can miss the auction that its hedge is in already,
    and from 15:50 on that can't be taken back."""
    w = strict
    w.trades.append(trade(entry="close", t=370, exits=NEXT_OPEN, side=-1))
    real = w.sim.submit

    def submit(o):
        if o.symbol == "AAA":
            w.at += timedelta(seconds=30)
            raise Rejected("too late for the auction")
        return real(o)

    w.sim.submit = submit
    day(w, D, (15, 49, 35), step=5)
    assert w.held == {}


def test_an_exit_and_an_entry_of_the_same_stock_in_the_opening_auction(strict):
    """A short leaves, another trade goes long in the same auction: as far as zero in it, the rest after the bell."""
    w = strict
    w.trades += [trade(entry="close", t=370, exits=NEXT_OPEN, side=-1),
                 trade(name="N", session=X), trade("BBB", name="L", session=X, limit=20.0)]  # fmt: skip
    w.day()
    day(w, X, b=(9, 29), step=10)
    assert sorted((s.symbol, s.side * s.qty) for s in w.sim.all.values() if s.kind == OPEN) == [("AAA", 50), ("BBB", 125)]
    w.run(ny(X, 9, 30), ny(X, 9, 40), step=5)
    assert w.held == {"AAA": 50, "BBB": 125, "XLF": -50}


@pytest.mark.parametrize("ratio", [0.0, -0.5, 0.3])
def test_a_hedge_of_zero_or_on_the_same_side(strict, ratio):
    w = strict
    w.trades += [trade(ratio=ratio), trade("BBB", side=-1, ratio=ratio, entry="close", t=370, exits=NEXT_OPEN)]
    day(w, D, b=(9, 40), step=10)
    assert w.held.get("XLF", 0) == round(-25 * ratio)
    w.run(ny(D, 15, 38), ny(D, 16, 5), step=10)
    assert w.held["BBB"] == -125 and w.held.get("XLF", 0) in (math.floor(25 * ratio), math.ceil(25 * ratio))
    day(w, X, b=(9, 40), step=10)
    assert w.held == {}


def test_two_lots_the_other_way_leave_and_enter_through_zero_at_the_close(strict):
    w = strict
    w.trades += [trade(), *(trade(name=k, side=-1, entry="close", t=370, exits=NEXT_OPEN) for k in ("S", "U"))]
    day(w, D, step=10)
    assert w.held == {"AAA": -100, "XLF": 50}
    day(w, X, b=(9, 40), step=10)
    assert w.held == {}


def test_giving_up_while_the_order_is_on_its_way_keeps_what_fills(strict):
    w = strict
    w.sim.lag = 9.0
    w.trades.append(trade(entry="market", t=90))
    w.engine()
    w.run(ny(D, 11, 0), ny(D, 11, 0, 5), step=5)
    w.journal.give_up([x.id for x in w.journal.lots()])
    w.run(ny(D, 11, 0, 10), ny(D, 11, 5), step=5)
    assert w.held == {"AAA": 17, "XLF": -8}  # the first of three orders was on its way, the others are not sent
    w.run(ny(D, 15, 38), ny(D, 16, 5), step=20)
    assert w.held == {}


# ---- faults of the core


def test_a_start_during_the_session_compares_before_it_trades(w):
    """After a restart somebody may have closed everything by hand."""
    night(w)
    w.sim.held.clear()
    w.trades.append(trade("BBB", entry="market", t=30))
    w.sim.held["DDD"] = 1000
    w.engine()
    w.run(ny(D, 10, 0, 5), ny(D, 10, 1), step=5)
    assert "positions" in w.e.halted and "BBB" not in w.held


def test_a_lookup_that_fails_does_not_hide_the_fills_of_others(w):
    """One order without an answer that cannot be looked up, and the fills of all orders after it stay unknown: no hedge, no
    exit."""
    real = w.sim.submit

    def submit(o):
        if o.symbol == "AAA" and o.kind == OPEN:
            raise Unknown("no answer")
        return real(o)

    w.sim.submit = submit
    w.sim.find = lambda i: (_ for _ in ()).throw(BrokerError("HTTP 500"))
    w.trades += [trade(), trade("BBB")]
    w.day()
    assert "BBB" not in w.held and "XLF" not in w.held


def full(w, monkeypatch):
    for name in ("order", "cross"):
        monkeypatch.setattr(w.journal, name, lambda *a, **k: (_ for _ in ()).throw(sqlite3.OperationalError("disk is full")))


def test_with_a_full_disk_two_trades_in_one_stock_keep_nobody_in(w, monkeypatch):
    """What changes hands inside is written down first, and if that fails nothing at all is sold."""
    w.engine()
    w.at = ny(D, 9, 39)
    lot(w, "L", "AAA", 1, 50, D)
    lot(w, "S", "AAA", -1, 20, D)
    lot(w, "B", "BBB", 1, 125, D)
    w.run(ny(D, 9, 40), ny(D, 9, 45))
    full(w, monkeypatch)
    w.run(ny(D, 15, 43), ny(D, 16, 5))
    assert "BBB" not in w.held and "AAA" not in w.held


def test_with_a_full_disk_the_hedge_leaves_with_its_stock(w, monkeypatch):
    night(w)
    full(w, monkeypatch)
    w.run(ny(D, 15, 43), ny(D, 16, 5))
    assert w.held == {}


def test_an_exit_against_an_exit_in_the_auction_does_not_stay_over_night(strict):
    """The long lot is in the closing auction when the event comes on which the short one leaves."""
    w = strict
    w.engine()
    w.at = ny(D, 9, 39)
    lot(w, "L", "AAA", 1, 50, D)
    lot(w, "S", "AAA", -1, 20, D)
    w.journal.db.execute("update lots set exit_session=? where side=-1", (DAYS[4].isoformat(),))
    w.run(ny(D, 9, 40), ny(D, 9, 41))
    w.run(ny(D, 15, 42), ny(D, 15, 45))
    w.gone = {x.id for x in w.journal.lots() if x.side < 0}
    w.run(ny(D, 15, 45, 5), ny(D, 16, 5), step=5)
    assert w.held == {} and not w.journal.lots()


def test_an_exit_at_a_minute_after_an_early_close_leaves_before_it(w, monkeypatch):
    w.trades.append(trade(exits=(Exit("X", 1.0, 1, 330),)))
    w.day()
    monkeypatch.setitem(SESSIONS, X, ny(X, 13, 0))
    w.engine(X)
    w.run(ny(X, 9, 20), ny(X, 13, 5), step=60)
    assert w.held == {}


def test_requests_are_kept_for_late_news_when_the_first_pass_had_to_wait(w, monkeypatch):
    """After 09:25:45 every order counts as late, the many of a first pass that waited for a feed too."""
    many(w, monkeypatch, 30)
    w.waits = {"L-04": "links are missing"}
    w.engine()
    w.e.out = Outbox(w.e.b, 25, 10, threads=0)
    used = []
    real = w.sim.submit
    w.sim.submit = lambda o: (used.append(1), setattr(w.sim, "used", len(used)), real(o))[2]
    w.run(ny(D, 9, 25, 12), ny(D, 9, 25, 55), step=5)
    assert len(used) == 15
    w.trades.append(trade(name="N"))
    w.run(ny(D, 9, 26, 55), ny(D, 9, 27), step=5)
    assert len(used) == 16 and [s for s in w.sim.all.values() if s.symbol == "AAA"]


def test_a_restart_in_the_busy_minutes_spends_no_requests_on_looking_up(w, monkeypatch):
    """The list of all orders is there, and the program that wrote these down is gone: what is not listed was not sent."""
    many(w, monkeypatch, 40)
    w.engine()
    w.at = ny(D, 9, 25, 10)
    w.e.step(w.at)  # all written down, none sent
    asked, find = [], w.sim.find
    w.sim.find = lambda i: asked.append(i) or find(i)
    w.engine()
    w.run(ny(D, 9, 25, 40), ny(D, 9, 25, 55), step=5)
    assert len(w.sim.all) == 40 and len(asked) <= 10


@pytest.mark.parametrize("bad", ["edge", "ratio", "no norm"])
def test_one_odd_decision_stops_only_itself(w, bad):
    odd = {"edge": trade(inputs={"edge": math.nan}), "ratio": trade(ratio=math.nan), "no norm": trade("ZZZ")}[bad]
    w.px["ZZZ"], w.sim.known["ZZZ"] = 9.0, Asset("ZZZ", True, True)
    w.trades += [odd, trade("BBB")]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert w.held["BBB"] == 125 and w.held["XLF"] <= -25
    w.run(ny(D, 15, 38), ny(D, 16, 5))
    assert w.held == {}


def test_a_hedge_at_the_market_does_not_wait_for_the_one_in_the_auction(strict):
    """AAA and its hedge are in the closing auction when BBB leaves at the market: the hedge of BBB must follow at once, for
    after the auction it is too late."""
    w = strict
    w.trades += [trade(), trade("BBB", exits=(Exit("M", 1.0, 0, 383),))]
    w.day()
    assert w.held == {}


def test_a_hedge_in_the_auction_that_becomes_wrong_after_the_cut_off(strict):
    """The long lot is in the auction with its hedge. The short one was refused there and leaves at 15:55."""
    w = strict
    both_ways(w, D, D)
    refuse(w, lambda o: o.symbol == "BBB" and o.kind == CLOSE)
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert w.held == {}


@pytest.mark.parametrize("what", ["market order at the close", "auction without a price", "cancel after the cut-off"])
def test_the_simulated_broker_ends_orders_as_alpaca_does(w, what):
    """A shadow day is only as good as this. ``Strict`` above has all three."""
    price, w.sim.price = w.sim.price, lambda s: (_ for _ in ()).throw(LookupError())
    kind = MARKET if "market" in what else CLOSE
    w.at = ny(D, 15, 49)
    o = w.sim.submit(capped("a", "AAA", 1, 5, kind, 50.0))
    if "cancel" in what:
        w.sim.price, w.at = price, ny(D, 15, 50, 30)
        w.sim.cancel(o)
    w.at = ny(D, 16, 5)
    w.sim.orders(w.at)
    w.sim.price = price
    w.at = ny(X, 10, 0) if kind == MARKET else ny(X, 16, 5)
    assert w.held == ({"AAA": 5} if "cancel" in what else {})


def test_nobody_is_asked_for_splits_while_the_orders_for_the_close_go_out(w):
    """Asking can take half a minute when the price service is down, and the round waits for it."""
    night(w)
    w.sim.held["BBB"], asked = 1, []
    w.e.splits = lambda: asked.append(w.at.time()) or ()
    w.run(ny(D, 10, 0), ny(D, 10, 5))
    assert asked
    w.run(ny(D, 15, 38), ny(D, 15, 59))
    assert not [t for t in asked if t > time(15, 40)]


# ---- the guard with several threads and a slow broker


class Lazy(Sim):
    """Each request takes a while."""

    secs, looks, broken = 0.05, 0, False

    def _wait(self):
        SLEEP(self.secs)
        if self.broken:
            raise BrokerError("HTTP 500")

    def orders(self, after):
        self.looks += 1
        self._wait()
        return super().orders(after)

    def positions(self):
        self._wait()
        return super().positions()

    def submit(self, o):
        SLEEP(4 * self.secs)
        return super().submit(o)


@pytest.fixture
def lazy(w, monkeypatch):
    monkeypatch.setattr(guard.time, "sleep", SLEEP)
    monkeypatch.setattr(guard, "AGAIN", 0.4)
    w.at = ny(D, 11, 0)
    w.sim = Lazy(w.px.__getitem__, SESSIONS, lambda: w.at, known=w.sim.known)
    g = Guard(w.sim)
    g.look()
    return g


def test_an_order_under_way_counts_however_long_it_takes(lazy):
    """A look that begins while an order is being sent must not forget it."""
    lazy.broker.held["AAA"] = 50
    lazy.look()
    lazy.broker.secs = 0.4  # sending takes 1.6 seconds
    t = threading.Thread(target=lazy.submit, args=(capped("a", "AAA", -1, 50, CLOSE, 50.0, True),))
    t.start()
    SLEEP(1.1)
    lazy.broker.secs = 0.0
    lazy.look()
    with pytest.raises(Refused, match="nothing left"):
        lazy.check(capped("b", "AAA", -1, 50, MARKET, 50.0, True))
    t.join()


@pytest.mark.parametrize("broken", [False, True])
def test_refused_orders_do_not_queue_up_for_a_look_each(lazy, broken):
    """Eight orders that look wrong at once need one new look, not one each: the loop waits behind them for its own."""
    SLEEP(0.45)
    lazy.broker.looks, lazy.broker.broken = 0, broken
    if broken:
        lazy.picture = replace(lazy.picture, at=lazy.picture.at - 2 * guard.OLD)
    out = [threading.Thread(target=lambda i=i: _quiet(lazy.check, capped(f"o{i}", "AAA", 1, 1000, MARKET, 50.0))) for i in range(8)]
    for t in out:
        t.start()
    for t in out:
        t.join()
    assert lazy.broker.looks <= 4


def _quiet(f, *a):
    with suppress(BrokerError):
        f(*a)


# ---- what the audit of 23 December found


@pytest.mark.parametrize("lag", [2.0, 9.0])
def test_a_closing_entry_through_zero_is_not_taken_back_on_its_way(strict, lag):
    w = strict
    w.sim.lag = lag
    w.trades = [trade(name="L", exits=(Exit("L", 1.0, 3),)), *(trade(name=k, side=-1, entry="close", t=370, exits=NEXT_OPEN) for k in "SU")]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 45), step=5)
    w.run(ny(D, 15, 38), ny(D, 16, 5), step=5)
    assert w.held == {"AAA": -50, "XLF": 25} and all(x.left == x.want for x in w.journal.lots())


def test_a_hedge_that_changes_sides_at_the_close(strict):
    """A long leaves and a short in another stock enters in the same auction, seen a little later."""
    w = strict
    w.trades = [trade(), trade("BBB", name="S", side=-1, entry="close", t=370, exits=NEXT_OPEN)]
    w.known_from = {w.trades[1].id: ny(D, 15, 43, 10)}
    w.waits = {"FI-13": "filings"}
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 45), step=5)
    w.run(ny(D, 15, 38), ny(D, 16, 5), step=5)
    assert w.held == {"BBB": -125, "XLF": 25}


def test_a_closing_entry_that_an_exit_in_the_auction_shuts_out_is_told(strict):
    w = strict
    w.auction()
    w.trades = [trade(side=-1), trade(name="S", side=-1, entry="close", t=370, exits=NEXT_OPEN)]
    w.known_from, w.waits = {w.trades[1].id: ny(D, 15, 45)}, {"FI-13": "filings"}
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 45), step=5)
    w.run(ny(D, 15, 38), ny(D, 16, 5), step=5)
    assert len([x for x in w.said if "is not opened" in x]) == 1 and w.held == {}


def test_what_left_half_bought_does_not_begin_again(strict):
    w = strict
    w.trades = [trade(entry="market", t=30)]
    old, cut = w.sim._trade, []

    def settle():
        old()
        for k, s in list(w.sim.all.items()):
            if s.symbol == "AAA" and s.side > 0 and s.status == "filled" and not cut:
                w.sim.all[k] = replace(s, status="partially_filled", filled=10)
                w.sim.held["AAA"] -= 7
                cut.append(k)

    w.sim._trade = settle
    w.engine()
    w.run(ny(D, 9, 58), ny(D, 10, 0, 20), step=5)
    w.gone = {x.id for x in w.journal.lots()}
    w.run(ny(D, 10, 0, 25), ny(D, 10, 6), step=5)
    assert w.held == {}
    assert [o["side"] for o in w.journal.orders(D) if o["symbol"] == "AAA"] == [1, -1, -1, -1]  # one of three bought, then out


def test_adopt_leaves_alone_what_the_running_program_has_still_to_send(w, monkeypatch):
    monkeypatch.setattr(hands, "now", lambda: w.at)
    w.trades = [trade()]
    w.sim.used = 200  # requests: nothing goes out for now
    w.engine()
    w.run(ny(D, 9, 25), ny(D, 9, 26), step=5)
    hands.differences(w.sim, w.journal)
    w.run(ny(D, 9, 26, 5), ny(D, 9, 26, 30), step=5)
    w.sim.used = 0
    w.run(ny(D, 9, 26, 35), ny(D, 9, 40), step=5)
    assert w.held["AAA"] == 50
    w.trades.append(trade("BBB", entry="market", t=60))
    w.sim.used = 200
    w.run(ny(D, 10, 29), ny(D, 10, 30, 10), step=5)
    w.at = ny(D, 10, 45)
    hands.differences(w.sim, w.journal)
    assert not w.journal.open_orders()  # after so long it is lost


def test_a_decision_that_comes_twice_costs_nothing(w):
    w.trades = [trade(), trade(), trade("BBB")]
    day(w, D, b=(9, 40))
    assert w.held["AAA"] == 50 and w.held["BBB"] == 125


def test_one_stock_that_breaks_keeps_no_other_from_leaving(w, monkeypatch):
    w.trades = [trade(), trade("BBB")]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 45))
    real = engine.plan
    monkeypatch.setattr(engine, "plan", lambda ws, *a: 1 / 0 if "AAA" in ws[0].lot else real(ws, *a))
    w.run(ny(D, 15, 38), ny(D, 16, 5))
    assert "BBB" not in w.held and w.held["AAA"] == 50 and any("no order in AAA" in x for x in w.said)
