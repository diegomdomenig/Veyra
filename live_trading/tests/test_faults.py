"""What a review found: positions that vanish, orders that come back, days that go wrong."""

import sys
from dataclasses import replace
from datetime import datetime, timedelta
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import test_engine as T  # noqa: E402
from test_engine import DAYS, NAMES, NORMS, PX, World, buy, held, norm, ny  # noqa: E402
from veyra_live import broker, guard  # noqa: E402
from veyra_live.broker import (  # noqa: E402  # noqa: E402
    CLOSE,
    MARKET,
    OPEN,
    Account,
    Alpaca,
    Asset,
    BrokerError,
    Order,
    Rejected,
    State,
    Unknown,
    Unsent,
)
from veyra_live.guard import Guard, Refused  # noqa: E402
from veyra_live.model import Decision, Exit  # noqa: E402

D, X = DAYS[1], DAYS[2]


@pytest.fixture
def w(monkeypatch, tmp_path):
    monkeypatch.setattr(guard.time, "sleep", lambda s: None)
    return World(monkeypatch, tmp_path)


def night(w, *more):
    """AAA bought at the open of ``D`` and hedged, the time is 10:00."""
    w.buys += [buy(ny(DAYS[0], 18, 0)), *more]
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 10, 0))
    assert held(w) == {"AAA": 500, "XLF": -250}


def day(w, d, a=(9, 20), b=(16, 5), step=30):
    w.engine(d)
    w.run(ny(d, *a), ny(d, *b), step=step)


def slow(w, secs=8):
    """Market orders fill some seconds after they were accepted, as at a real broker."""
    sim, old = w.sim, w.sim._trade

    def trade():
        wait = {k: s for k, s in sim.all.items() if not s.over and s.kind == MARKET
                and (w.at - datetime.fromisoformat(s.submitted)).total_seconds() < secs}  # fmt: skip
        for k in wait:
            del sim.all[k]
        old()
        sim.all.update(wait)

    sim._trade = trade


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
    assert held(w) == {} and "positions" in w.e.halted
    done, rest = w.journal.adopt(d, {})
    assert len(done) == 2 and not rest and w.journal.lots() == [] and w.journal.book() == {}
    day(w, DAYS[4], step=60)
    assert held(w) == {} and not w.e.halted


def test_only_what_is_there_is_sold(w):
    night(w)
    w.sim.held["AAA"] = 300
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    day(w, X, step=60)
    assert held(w).get("AAA", 0) == 0 and held(w).get("XLF", 0) == 0


def test_adopting_keeps_the_lots_and_their_hedge_in_step(w):
    w.buys.append(buy(ny(D, 11, 0)))
    day(w, D, (11, 0), (11, 10))
    n = held(w)["AAA"]
    w.sim.held["AAA"], w.sim.held["BBB"] = n - 100, 7
    done, rest = w.journal.adopt(D, held(w))
    assert done == [f"AAA: {n} -> {n - 100}"] and rest == ["BBB: ours 0, the broker's 7"]
    assert sum(x.left for x in w.journal.lots()) == n - 100
    del w.sim.held["BBB"]
    for d in DAYS[1:5]:
        day(w, d, (9, 20) if d != D else (11, 20), step=60)
    assert held(w) == {}


# ---- hedges that stay behind


@pytest.mark.parametrize("d, a", [(D, (15, 41)), (D, (15, 51)), (X, (9, 40))])
@pytest.mark.parametrize("lag", [0, 3, 8])
def test_a_long_outage_leaves_no_hedge_behind(w, d, a, lag):
    if lag:
        slow(w, lag)
    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    day(w, D, (9, 20), (9, 28), step=20)
    day(w, d, a, step=5)
    assert held(w) == {}


def test_a_late_etf_price_leaves_no_hedge_behind(w):
    slow(w, 3)
    real = w.latest
    w.latest = lambda s: {k: v for k, v in real(s).items() if k != "XLF"}
    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    day(w, D, (9, 20), (15, 50))
    w.latest = real
    w.run(ny(D, 15, 50), ny(D, 16, 5), step=5)
    assert held(w) == {}


def test_the_hedge_stays_as_long_as_its_stock_cannot_leave(w):
    night(w)
    real = w.sim.submit

    def submit(o):
        if o.symbol == "AAA":
            raise Rejected("halted")
        return real(o)

    w.sim.submit = submit
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {"AAA": 500, "XLF": -250}
    w.sim.submit = real
    day(w, X)
    assert held(w) == {}


# ---- orders that are not what they seem


def test_an_exit_that_arrives_between_two_looks_is_sent_once(w):
    night(w)
    real, find, late = w.sim.submit, w.sim.find, []

    def submit(o):
        if o.kind == CLOSE and o.symbol == "AAA" and not late:
            late.append(o)
            raise Unsent("no answer, not found")
        return real(o)

    def look(i):
        r = find(i)
        if r is None and late and i == late[0].id:
            real(late[0])  # arrives just after this answer
        return r

    w.sim.submit, w.sim.find = submit, look
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    day(w, X)
    assert held(w) == {}


def test_an_id_that_is_taken_is_never_called_rejected(monkeypatch):
    monkeypatch.setattr(broker.time, "sleep", lambda s: None)
    a = Alpaca(httpx.MockTransport(lambda r: httpx.Response(422, json={"message": "client_order_id must be unique"})
                                   if r.method == "POST" else httpx.Response(404)), ("PKTEST", "s"))  # fmt: skip
    with pytest.raises(Unknown):
        a.submit(Order("x", "AAA", 1, 5, OPEN, 10.0))


def test_a_suspended_order_is_not_replaced_while_it_can_come_back(w):
    night(w)
    w.run(ny(D, 15, 39), ny(D, 15, 41))
    k = next(k for k in w.sim.all if "-close-AAA" in k)
    w.sim.cancel = lambda s: None  # nor can it be cancelled
    w.sim.all[k] = replace(w.sim.all[k], status="suspended")
    w.run(ny(D, 15, 42), ny(D, 15, 45))
    w.sim.all[k] = replace(w.sim.all[k], status="accepted")
    w.run(ny(D, 15, 46), ny(D, 16, 5))
    assert held(w) == {} and any("suspended" in x for x in w.said)


def test_a_fill_reported_after_the_cancel_is_noticed(w):
    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    day(w, D, (9, 20), (9, 29))
    (k,) = w.sim.all
    w.sim.all[k] = replace(w.sim.all[k], status="canceled")
    w.run(ny(D, 9, 30), ny(D, 9, 31))
    w.sim.all[k] = replace(w.sim.all[k], status="canceled", filled=300, price=50.0)
    w.sim.held["AAA"] = w.sim.held.get("AAA", 0) + 300
    w.run(ny(D, 9, 32), ny(D, 9, 40))
    assert held(w) == {"AAA": 800, "XLF": -400} and not w.e.halted  # the rest was bought at the market already
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {}


def test_yesterdays_orders_are_not_sent_today(w):
    real = w.sim.submit

    def lost(o):
        raise Unsent("no network")

    w.sim.submit = lost
    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    day(w, D, (9, 25), (9, 26))
    w.sim.submit, w.buys = real, []
    day(w, X)
    assert held(w) == {} and w.sim.all == {}


def test_yesterdays_unsent_exit_leaves_in_the_morning(w):
    night(w)
    real = w.sim.submit

    def lost(o):
        raise Unsent("no network")

    w.sim.submit = lost
    w.run(ny(D, 15, 40), ny(D, 15, 41))
    w.sim.submit = real
    day(w, X, (9, 0), (9, 45))
    assert held(w) == {}


def test_a_stale_entry_into_a_halt_is_withdrawn(w):
    real, w.sim._trade = w.sim._trade, lambda: None
    w.buys.append(buy(ny(D, 11, 0)))
    day(w, D, (11, 0), (11, 20))
    w.sim._trade = real
    w.run(ny(D, 14, 0), ny(D, 14, 5))
    assert held(w) == {}


@pytest.mark.parametrize("bad", ["none", "error"])
def test_one_order_that_cannot_be_cancelled_stops_no_exit(w, bad):
    night(w)
    w.buys.append(buy(ny(D, 15, 28, 30), cik="0000000002", accn="b"))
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
    assert "AAA" not in held(w)


# ---- limits


def test_orders_that_reduce_pass_every_dollar_limit():
    class B:
        def __init__(self, **k): self.q = k
        def orders(self, after): return []
        def positions(self): return {s: broker.Position(s, q, 100.0, 1.0) for s, q in self.q.items()}
        def account(self): return Account(900_000, 1e6, 0, 0, False, True)
        def submit(self, o): return State(o.id, o.symbol, o.side, o.qty, o.kind, "filled", o.qty)
        def find(self, i): return None

    g = Guard(B(XLF=-6000, AAA=700), fresh=0.0)
    assert g.submit(Order("a", "XLF", 1, 6000, CLOSE, 100.0, True)).qty == 6000
    assert g.submit(Order("b", "AAA", -1, 900, CLOSE, 100.0, True)).qty == 700
    for o in (Order("c", "BBB", -1, 5, CLOSE, 100.0, True), Order("d", "AAA", 1, 5, CLOSE, 100.0, True)):
        with pytest.raises(Refused, match="nothing left"):
            g.submit(o)


def test_the_loss_stop_lets_hedges_through(w, monkeypatch):
    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    day(w, D, (9, 20), (9, 29))
    monkeypatch.setattr(w.sim, "account", lambda: Account(979_000, 1e6, 0, 0, False, True))
    w.buys.append(buy(ny(D, 11, 0), cik="0000000002", accn="b"))
    w.run(ny(D, 9, 30), ny(D, 11, 10), step=30)
    assert held(w) == {"AAA": 500, "XLF": -250}


def test_forty_trades_against_one_etf_are_hedged(w, monkeypatch):
    norms, names = dict(NORMS), dict(NAMES)
    for i in range(40):
        s, c = f"N{i:02}", f"{100 + i:010}"
        monkeypatch.setitem(PX, s, 50.0)
        w.px[s], w.sim.known[s] = 50.0, Asset(s, True, True)
        norms[s] = norm(s, c, "XLF")
        names[c] = [norms[s]]
        w.buys.append(buy(ny(DAYS[0], 18, 0), c, accn=s))
    monkeypatch.setattr(T, "NORMS", norms)
    monkeypatch.setattr(T, "NAMES", names)
    day(w, D, (9, 20), (10, 0))
    h = held(w)
    stock = sum(q * 50 for s, q in h.items() if s != "XLF")
    assert stock > 900_000 and h["XLF"] * 100 == pytest.approx(-stock, rel=0.01)
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {}


# ---- starting in a bad state


@pytest.mark.parametrize("how", ["differ", "no answer"])
def test_no_trade_before_the_positions_were_compared(w, how):
    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    g = Guard(w.sim, fresh=0.0)
    if how == "differ":
        w.sim.held["BBB"] = 7
    else:
        def dead():
            raise BrokerError("no answer")

        g.positions = dead  # the engine's own look only
    w.engine(D, g)
    w.run(ny(D, 9, 26), ny(D, 9, 29))
    assert w.sim.all == {}


def test_the_fallback_is_for_the_first_minutes(w):
    real = w.sim.submit

    def submit(o):
        if o.kind == OPEN:
            raise Rejected("no")
        return real(o)

    w.sim.submit = submit
    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    day(w, D, (9, 25), (9, 26))
    day(w, D, (15, 0), (15, 5))
    assert held(w) == {} and any("too late to buy" in x for x in w.said)


def test_a_crash_between_decision_and_order_loses_neither(w, monkeypatch):
    class Dead(BaseException): ...

    def die(*a, **k):
        raise Dead

    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    w.engine(D)
    with monkeypatch.context() as m:
        m.setattr(w.e, "_write", die)
        with pytest.raises(Dead):
            w.run(ny(D, 9, 25, 10), ny(D, 9, 26))
    w.engine(D)
    w.run(ny(D, 9, 26), ny(D, 9, 40))
    assert held(w) == {"AAA": 500, "XLF": -250}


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
    assert held(w) == {} and "no positions" in text and "PROBLEMS" not in text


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


def both_ways(w, long_leaves, short_leaves, q=2000):
    """AAA held long and BBB short, both hedged with XLF."""
    j = w.engine(D).j

    def lot(i, sym, side, q, leaves):
        d = Decision(i, sym, sym, D, side, 5, "market", "XLF", (Exit(i, 1.0, 0),), {})
        j.decide(d, "traded", "", [leaves])
        o = Order("o" + i, sym, side, q, MARKET, w.px[sym])
        j.order(o, D, "in", {f"{d.id}/{i}": q})
        w.sim.held[sym] = side * q
        s = State(o.id, sym, side, q, MARKET, "filled", q, w.px[sym], "b")
        j.heard(s)
        w.sim.all[o.id] = s

    w.at = ny(D, 9, 39)
    lot("L", "AAA", 1, 500, long_leaves)
    lot("S", "BBB", -1, q, short_leaves)
    w.run(ny(D, 9, 40), ny(D, 9, 50))
    assert held(w).get("XLF", 0) == q // 5 - 250
    return j


def test_a_long_and_a_short_lot_share_one_hedge(w):
    both_ways(w, DAYS[3], D)
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {"AAA": 500, "XLF": -250}


def test_a_loop_that_lags_the_clock_does_not_miss_the_auction(w):
    """The closing auction is judged by the time of sending, not of the round's start."""
    night(w)
    w.at = ny(D, 15, 50, 30)
    w.e.step(ny(D, 15, 49, 0))
    w.run(ny(D, 15, 50, 40), ny(D, 15, 52) + timedelta(seconds=1))
    assert held(w) == {}


def test_a_stock_that_leaves_after_the_closing_orders_takes_its_hedge_along(w):
    w.buys += [buy(ny(DAYS[0], 18, 0)), buy(ny(DAYS[0], 18, 0), cik="0000000002", accn="b")]
    day(w, D, (9, 20), (9, 40))
    assert held(w) == {"AAA": 500, "BBB": 1250, "XLF": -500}
    real = w.sim.submit

    def submit(o):
        if o.symbol == "BBB" and o.kind == CLOSE:
            raise Rejected("no")
        return real(o)

    w.sim.submit = submit
    w.run(ny(D, 15, 39), ny(D, 15, 48))
    assert held(w) == {"AAA": 500, "XLF": -250}  # the rest waits for the auction
    w.run(ny(D, 15, 49), ny(D, 16, 5))
    assert held(w) == {}


def test_a_stray_share_on_the_wrong_side_does_not_block_the_hedge(w):
    night(w)
    w.journal._enter("stray", D, "fix", "XLF", 251)
    w.sim.held["XLF"] = 1
    w.run(ny(D, 10, 1), ny(D, 10, 5))
    assert held(w) == {"AAA": 500, "XLF": -250}


def test_a_hedge_in_the_auction_is_taken_back_when_it_became_wrong(w):
    both_ways(w, D, D)
    real = w.sim.submit

    def submit(o):
        if o.symbol == "BBB" and o.kind == CLOSE:
            raise Rejected("no")
        return real(o)

    w.sim.submit = submit  # AAA is in the auction and 250 XLF with it, then BBB goes at the market
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {}


def test_a_trade_that_waits_for_a_price_until_the_close_is_written_down(w):
    w.engine(D)
    w.buys.append(buy(ny(D, 15, 0)))
    w.latest = lambda symbols: {}
    w.run(ny(D, 15, 1), ny(D, 16, 2))
    (d,) = w.journal._all("select * from decisions")
    assert d["status"] == "missed" and held(w) == {}


def test_a_journal_that_cannot_be_written_does_not_keep_us_in(w):
    night(w)
    w.e.j.db.execute("pragma query_only=on")  # as with a full disk: reading works
    w.run(ny(D, 15, 39), ny(D, 15, 45))
    assert [k for k in w.sim.all if "-close-AAA" in k] and any("journal" in x for x in w.said)
    w.e.j.db.execute("pragma query_only=off")
    w.run(ny(D, 15, 46), ny(D, 16, 5))
    assert held(w) == {} and w.journal.book() == {} and len([k for k in w.sim.all if "AAA" in k]) == 2


def test_kill_reaches_the_broker_without_its_file(w, monkeypatch, tmp_path):
    night(w)
    (tmp_path / "file").write_text("")
    monkeypatch.setattr(guard, "KILL", tmp_path / "file" / "KILL")
    text = guard.kill(w.sim, flatten=True)
    assert held(w) == {} and "COULD NOT BE WRITTEN" in text


def test_an_etf_at_zero_with_an_order_in_the_auction_is_looked_at(w):
    """Long and short cancel out in XLF; the short leaves at the market, after the hedge went into the auction."""
    j = both_ways(w, D, D, q=1250)
    assert "XLF" not in held(w)
    real = w.sim.submit

    def submit(o):
        if o.symbol == "BBB" and o.kind == CLOSE:
            raise Rejected("no")
        return real(o)

    w.sim.submit = submit
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {} and j.book() == {}


def test_the_hedge_of_a_halted_stock_stays_until_it_leaves(w):
    night(w)
    lot = w.journal.lots()[0]
    w.journal.db.execute("update lots set exit_at=60 where id=?", (lot.id,))
    price, w.sim.price = w.sim.price, lambda s: (_ for _ in ()).throw(LookupError()) if s == "AAA" else price(s)
    w.run(ny(D, 10, 30), ny(D, 11, 0))
    assert held(w) == {"AAA": 500, "XLF": -250}
    w.sim.price = price
    w.run(ny(D, 11, 0, 20), ny(D, 11, 3))
    assert held(w) == {}


def test_a_stock_left_over_by_the_auction_is_hedged_again(w):
    night(w)
    w.run(ny(D, 15, 39), ny(D, 15, 55))
    (k,) = [k for k in w.sim.all if "-close-AAA" in k]
    w.sim.all[k] = replace(w.sim.all[k], status="canceled")
    w.run(ny(D, 16, 1), ny(D, 16, 5))
    assert held(w) == {"AAA": 500}
    w.engine(X)
    real, w.sim.submit = w.sim.submit, lambda o: (_ for _ in ()).throw(Rejected("halted")) if o.symbol == "AAA" else real(o)
    w.run(ny(X, 9, 20), ny(X, 9, 45))
    assert held(w) == {"AAA": 500, "XLF": -250} and any("hedging it again" in x for x in w.said)
    w.sim.submit = real
    w.run(ny(X, 9, 46), ny(X, 9, 50))
    assert held(w) == {}


def test_without_a_hedge_nothing_new_is_opened(w):
    real, w.sim.submit = w.sim.submit, lambda o: (_ for _ in ()).throw(Rejected("no buying power")) if o.symbol == "XLF" else real(o)
    night_(w)
    w.buys.append(buy(ny(D, 11, 0), cik="0000000002", accn="b"))
    w.run(ny(D, 10, 0), ny(D, 11, 5))
    assert set(held(w)) == {"AAA"} and "hedge" in w.e.halted
    w.sim.submit = real
    w.run(ny(D, 11, 6), ny(D, 11, 9))
    assert not w.e.halted and {"AAA", "XLF"} <= set(held(w))


def night_(w):
    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 59))


def test_trades_are_cut_to_the_buying_power(w):
    a = w.sim.account()
    w.sim.account = lambda: replace(a, buying_power=20_000.0)
    night_(w)
    assert held(w)["AAA"] == 190  # 95% of $20,000, half of it for the hedge


def test_kill_goes_on_without_the_network(w, monkeypatch):
    night(w)
    w.sim.submit(Order("open", "BBB", 1, 5, CLOSE, 20.0))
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
    assert w.sim.halted and held(w)
    looks, orders = [], w.sim.orders

    def late(after):
        looks.append(1)
        if len(looks) == 5:  # it passed the guard just before the switch
            w.sim._submit(Order("late", "BBB", 1, 100, MARKET, 20.0))
        return orders(after)

    monkeypatch.setattr(w.sim, "orders", late)
    guard.kill(w.sim, flatten=True)
    assert held(w) == {}


def test_a_fill_that_came_while_the_program_was_off_stays_with_its_lot(w):
    w.buys.append(buy(ny(DAYS[0], 18, 0)))
    day(w, D, (9, 20), (9, 27))
    (k,) = w.sim.all
    w.journal.db.execute("update orders set status='canceled' where id=?", (k,))  # what we heard last
    w.at = ny(D, 9, 32)
    w.sim.orders(w.at)
    assert w.sim.held == {"AAA": 500}
    w.buys = []
    w.engine(X)
    w.run(ny(X, 9, 20), ny(X, 9, 50))
    assert held(w) == {} and w.journal.book() == {}


def test_shares_without_a_trade_stop_new_trades(w):
    night(w)
    w.journal.db.execute("update lots set closed_at='x'")
    w.run(ny(D, 10, 1), ny(D, 10, 3))
    assert "no trade" in w.e.halted


def test_orders_our_own_limit_holds_back_are_not_looked_up(w):
    w.engine(D, Guard(w.sim, replace(guard.LIMITS, orders_per_minute=1), fresh=0.0))
    w.at, asked, find = ny(D, 10, 0), [], w.sim.find
    w.sim.find = lambda i: asked.append(i) or find(i)
    o = [(Order(f"o{i}", s, 1, 5, MARKET, w.px[s]), "in", {}) for i, s in enumerate(("AAA", "BBB", "XLF"))]
    w.e.send(o)
    w.e.hear(w.at)
    assert not asked and len(w.sim.all) == 1 and len(w.e._late) == 2


def test_a_hedge_that_changes_sides_does_not_wait_behind_the_auction(w):
    """AAA stays (hedge -250 is wanted), BBB leaves in two steps: part of its hedge is in the auction already."""
    both_ways(w, DAYS[3], D)  # XLF +150
    w.sim.submit(Order("x", "XLF", -1, 60, CLOSE, 100.0))
    w.journal.order(Order("x", "XLF", -1, 60, CLOSE, 100.0), D, "hedge")
    w.run(ny(D, 15, 39), ny(D, 16, 5))
    assert held(w) == {"AAA": 500, "XLF": -250}


def test_a_start_minutes_before_the_close_gets_everything_out(w):
    both_ways(w, D, D)
    w.engine(D)
    w.run(ny(D, 15, 58, 30), ny(D, 16, 5), step=5)
    assert held(w) == {}


def test_a_hedge_is_sized_with_an_earlier_price_when_there_are_none_now(w, monkeypatch):
    w.buys += [buy(ny(DAYS[0], 18, 0))]
    e = w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 29, 30))
    assert "XLF" not in e._last

    def down(symbols):
        raise ConnectionError("no prices")

    monkeypatch.setattr(e.px, "latest", down)
    w.run(ny(D, 9, 30), ny(D, 9, 45))
    assert held(w) == {"AAA": 500, "XLF": -250}


def test_the_halt_for_a_missing_hedge_ends_with_the_positions(w):
    e = w.engine(D)
    e.halts["hedge"] = "a hedge is missing"
    e.hedge(ny(D, 11, 0))
    assert not e.halted


def test_a_stock_in_a_halt_keeps_its_hedge_over_night(w, monkeypatch):
    night(w)
    w.journal.db.execute("update lots set exit_at=60")
    old = w.sim._price
    monkeypatch.setattr(w.sim, "_price", lambda s: None if s == "AAA" else old(s))
    w.run(ny(D, 10, 29), ny(D, 16, 5), step=20)
    assert held(w) == {"AAA": 500, "XLF": -250}


def test_a_refused_hedge_is_told_once_and_not_every_five_seconds(w, monkeypatch):
    night(w)
    old = w.sim.submit

    def submit(o):
        if o.symbol == "XLF":
            raise Rejected("no")
        return old(o)

    monkeypatch.setattr(w.sim, "submit", submit)
    before = len(w.said)
    w.run(ny(D, 15, 50), ny(D, 15, 59), step=5)
    assert len(w.said) - before < 12


def test_a_lot_below_zero_can_be_put_right(w):
    """The same 500 shares left twice in our book: by ``adopt`` and by the fill of an exit."""
    night(w)
    lots = [x for x in w.journal.lots() if x.left]
    w.journal.order(Order("out", "AAA", -1, 500, MARKET, 100.0, True), D, "out", {x.id: x.left for x in lots})
    w.journal.adopt(D, {"XLF": -250})
    w.journal.db.execute("update orders set status='filled', filled=qty where id='out'")
    assert w.journal.book()["AAA"] == -500
    w.at += timedelta(minutes=1)
    w.journal.adopt(D, {"XLF": -250})
    assert w.journal.book() == {"XLF": -250} and not any(x.left for x in w.journal.lots())


@pytest.mark.parametrize("n, back", [(0, "expired"), (120, "canceled")])
def test_what_the_opening_auction_leaves_is_bought_at_the_market(w, n, back):
    """Alpaca's paper account has no auction: it fills at the quote for 30 seconds and gives back the rest."""
    old = w.sim._trade

    def trade():
        for k, s in w.sim.all.items():
            if s.kind == OPEN and not s.over and w.at >= ny(D, 9, 31):
                w.sim.all[k] = replace(s, status=back, filled=n, price=50.0 if n else None)
                if n:
                    w.sim.held[s.symbol] = n
        old()

    w.sim._trade = trade
    w.buys += [buy(ny(DAYS[0], 18, 0))]
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 10, 0), step=5)
    assert held(w) == {"AAA": 500, "XLF": -250}
    assert [r["qty"] for r in w.journal.orders(D) if r["purpose"] == "in"] == [500, 500 - n]
    w.engine(D)
    w.run(ny(D, 10, 0), ny(D, 16, 5))
    assert held(w) == {}


def test_an_opening_order_taken_back_before_the_bell_stays_away(w):
    w.buys += [buy(ny(DAYS[0], 18, 0))]
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 28))
    for s in [s for s in w.sim.all.values() if s.kind == OPEN]:
        w.sim.cancel(s)
    w.run(ny(D, 9, 28, 30), ny(D, 10, 0))
    assert held(w) == {}
