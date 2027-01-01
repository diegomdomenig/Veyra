"""The loop against the simulated broker."""

import random
import sqlite3
from dataclasses import replace
from datetime import timedelta

import pytest
from veyra_live import guard
from veyra_live.broker import CLOSE, MARKET, OPEN, Asset, Rejected, Unknown, Unsent
from veyra_live.journal import CROSS, Journal, share_out
from veyra_live.model import LAST_OPEN, Exit
from veyra_live.settings import Limits, Sizing
from world import DAYS, NORMS, PX, SESSIONS, D, World, ny, trade

IN3 = (Exit("X", 1.0, 3),)
NEXT_OPEN = (Exit("X", 1.0, 1, LAST_OPEN),)


@pytest.fixture(params=["paper", "auctions"])
def w(monkeypatch, tmp_path, request):
    return World(monkeypatch, tmp_path, request.param == "auctions")


# ---- the normal day


@pytest.mark.parametrize("restart", [False, True])
def test_in_at_the_open_and_out_at_the_close(w, restart):
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 29), restart=restart)
    (o,) = w.journal.orders(D)
    assert (o["symbol"], o["side"], o["qty"], o["kind"]) == ("AAA", 1, 50, OPEN)
    w.run(ny(D, 9, 30), ny(D, 10, 0), restart=restart)
    assert w.held == {"AAA": 50, "XLF": -25}
    w.run(ny(D, 15, 30), ny(D, 15, 59), restart=restart)
    assert [o["kind"] for o in w.journal.orders(D)][2:] == [w.exit_kind, w.hedge_kind]
    w.run(ny(D, 16, 0), ny(D, 16, 5), restart=restart)
    assert w.held == {} and w.journal.lots() == [] and w.said == []


@pytest.mark.parametrize("restart", [False, True])
def test_two_exits_of_one_trade(w, restart):
    w.trades = [trade(t=90, entry="market", exits=(Exit("A", 0.5, 0), Exit("B", 0.5, 3)))]
    w.engine()
    w.run(ny(D, 10, 58), ny(D, 11, 5), restart=restart)
    assert w.held == {"AAA": 50, "XLF": -25}
    w.run(ny(D, 15, 39), ny(D, 16, 5), restart=restart)
    assert w.held["AAA"] == 25 and w.held["XLF"] in (-12, -13)
    for x in DAYS[2:4]:
        w.day(x, restart=restart)
        assert w.held["AAA"] == 25
    w.day(DAYS[4], restart=restart)
    assert w.held == {} and w.said == []


def test_in_at_the_close_with_its_hedge_and_out_at_the_next_open(w):
    w.trades = [trade(entry="close", t=370, exits=NEXT_OPEN, side=-1)]
    w.day()
    assert w.held == {"AAA": -50, "XLF": 25}
    assert {o["kind"] for o in w.journal.orders(D)} == {CLOSE, w.hedge_kind}
    w.day(DAYS[2])
    assert w.held == {}
    assert [o["kind"] for o in w.journal.orders(DAYS[2])] == [OPEN, MARKET] and w.said == []


def test_an_exit_by_event_and_one_at_a_minute(w):
    w.trades = [trade(entry="market", t=30, name="E"), trade("BBB", entry="market", t=30, exits=(Exit("M", 1.0, 0, 60),))]
    w.engine()
    w.run(ny(D, 9, 58), ny(D, 10, 29))
    assert w.held == {"AAA": 50, "BBB": 125, "XLF": -50}
    w.run(ny(D, 10, 30), ny(D, 10, 40))
    assert w.held == {"AAA": 50, "XLF": -25}
    w.gone = {x.id for x in w.journal.lots()}
    w.run(ny(D, 10, 41), ny(D, 10, 45))  # over three minutes
    assert w.held == {} and w.said == []


def test_no_hedge_and_a_hedge_by_beta(w):
    w.trades = [trade(hedge=""), trade("BBB", side=-1, ratio=1.5)]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert w.held == {"AAA": 50, "BBB": -125, "XLF": 38}


# ---- limit orders


@pytest.mark.parametrize(("limit", "fills"), [(50.2, True), (49.8, False)])
def test_a_limit_order_fills_or_is_not_wanted_any_more(w, limit, fills):
    w.trades = [trade(limit=limit)]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 50))
    (o,) = [o for o in w.journal.orders(D) if o["symbol"] == "AAA"]  # no second attempt at the market
    assert o["lim"] == limit and (w.held.get("AAA") == 50) is fills
    assert w.said == []


def test_a_limit_survives_a_crash_before_the_order_was_sent(w):
    w.trades = [trade(limit=49.8)]
    w.engine()
    w.at = ny(D, 9, 25, 20)
    w.e.step(w.at)  # written down, and then the program ends
    w.engine()
    w.run(ny(D, 9, 25, 40), ny(D, 9, 45))
    (o,) = w.journal.orders(D)
    assert o["lim"] == 49.8 and w.sim.all[o["id"]].limit == 49.8 and w.held == {}


# ---- sizes


def test_sizes_follow_volatility_weight_and_room(w):
    w.sizing = Sizing(capital=200_000.0)
    w.weight = {"X": 0.5}
    w.trades = [trade(), trade("BBB", name="U", exits=(Exit("Y", 1.0, 0),))]
    w.engine()
    w.run(ny(D, 9, 25), ny(D, 9, 26))
    assert [o["qty"] for o in w.journal.orders(D)] == [50, 250]
    w.vol = 100  # five shares are 5% of the auction
    w.trades = [trade("CCC", name="V"), trade("DDD", name="V")]
    w.run(ny(D, 9, 26), ny(D, 9, 27))
    assert [o["qty"] for o in w.journal.orders(D)][2:] == [5, 5]


def test_when_the_money_is_used_up_all_orders_of_a_moment_shrink_alike(w):
    w.sizing = Sizing(capital=20_000.0)
    w.weight = {"X": 1.0}
    w.trades = [trade(s, name=f"T{i}", exits=(Exit(f"X{i}", 1.0, 0),)) for i in range(60) for s in ("AAA", "BBB", "CCC", "DDD")]
    w.engine()
    w.run(ny(D, 9, 25), ny(D, 9, 26))
    by = {o["symbol"]: o["qty"] * NORMS[o["symbol"]].ref for o in w.journal.orders(D)}
    assert max(by.values()) <= 1_000 * 1.2  # 5% of the capital a name


def test_what_is_bought_after_the_bell_keeps_its_share_of_the_money(w):
    class Large(Sizing):  # four of these want more than there is
        unit = property(lambda s: 0.4 * s.capital)
        name = property(lambda s: 0.5 * s.capital)

    w.sizing, w.limits = Large(capital=20_000.0), Limits(1e6)
    w.trades = [*(trade(s) for s in ("AAA", "BBB", "CCC")), trade("DDD", entry="market")]
    w.engine()
    w.run(ny(D, 9, 25), ny(D, 9, 32))
    assert {s: round(n * PX[s], -3) for s, n in w.held.items() if s != "XLF"} == dict.fromkeys(("AAA", "BBB", "CCC", "DDD"), 5_000)


def test_limits_scale_with_the_capital(w):
    assert Limits(1e6).day_loss == 20_000 and Limits(1e5).stock_order == pytest.approx(5_500)


# ---- the late pass


def test_news_of_0927_still_makes_the_auction(w):
    late = trade("BBB", name="N", inputs={"edge": 30.0})
    w.trades, w.known_from = [trade(), late], {late.id: ny(D, 9, 27, 5)}
    w.engine()
    w.run(ny(D, 9, 25), ny(D, 9, 29), step=5)
    (o,) = [o for o in w.journal.orders(D) if o["symbol"] == "BBB"]
    assert o["kind"] == OPEN and "092705" <= o["id"].split("-")[1] <= "092715"
    w.run(ny(D, 9, 30), ny(D, 9, 40))
    assert w.held == {"AAA": 50, "BBB": 125, "XLF": -50}


def test_what_comes_after_the_last_moment_is_missed(w):
    w.trades, w.known_from = [trade()], {trade().id: ny(D, 9, 27, 45)}
    w.engine()
    w.run(ny(D, 9, 25), ny(D, 9, 40), step=5)
    assert w.decisions()["T-AAA"] == ("missed", "too late for the opening auction") and w.held == {}


def test_the_first_pass_waits_for_a_feed_but_not_for_ever(w):
    w.trades, w.waits = [trade()], {"L-04": "links are missing"}
    w.engine()
    w.run(ny(D, 9, 25, 10), ny(D, 9, 25, 40), step=5)
    assert w.journal.orders(D) == []
    w.run(ny(D, 9, 25, 45), ny(D, 9, 25, 50), step=5)
    assert len(w.journal.orders(D)) == 1


# ---- two trades in one stock


def test_the_same_side_makes_one_order(w):
    w.trades = [trade(name="T"), trade(name="U")]
    w.day()
    assert [o["qty"] for o in w.journal.orders(D) if o["symbol"] == "AAA"] == [100, 100] and w.held == {}


def test_opposite_trades_meet_inside_our_book(w):
    w.trades = [trade(name="T"), trade(name="U", side=-1, exits=(Exit("Y", 1.0, 1),))]
    w.weight = {"Y": 0.4}
    w.auction()
    w.day()
    real = [o for o in w.journal.orders(D) if o["symbol"] == "AAA" and o["purpose"] != CROSS]
    # through zero in two orders, the first at the market so that the second still makes the auction
    assert [(o["side"], o["qty"], o["kind"]) for o in real] == [(1, 30, OPEN), (-1, 30, MARKET), (-1, 20, CLOSE)]
    (x,) = w.journal.lots()
    assert x.side == -1 and x.left == 20 and w.held == {"AAA": -20, "XLF": 10}
    w.day(DAYS[2])
    assert w.held == {} and w.said == []


def test_one_leaves_while_another_enters_the_same_way(w):
    w.trades = [trade(entry="close", t=370, exits=NEXT_OPEN, side=-1),
                trade(name="N", session=DAYS[2])]  # buys what the first one buys back  # fmt: skip
    w.day()
    w.at = ny(DAYS[2], 9, 20)
    w.engine(DAYS[2])
    w.run(ny(DAYS[2], 9, 20), ny(DAYS[2], 9, 29))
    assert [(o["side"], o["qty"]) for o in w.journal.orders(DAYS[2])] == [(1, 50)]  # as far as zero
    w.run(ny(DAYS[2], 9, 30), ny(DAYS[2], 9, 50))
    assert w.held == {"AAA": 50, "XLF": -25}
    w.run(ny(DAYS[2], 15, 38), ny(DAYS[2], 16, 5))
    assert w.held == {}


def test_a_limit_order_against_another_trade_is_dropped(w):
    w.trades = [trade(name="T"), trade(name="L", side=-1, limit=50.0)]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 50))
    assert w.held == {"AAA": 50, "XLF": -25} and w.said == []


# ---- refusals, lost answers, halts


def refuse(w, monkeypatch, kinds, until=None):
    real = w.sim.submit

    def submit(o):
        if o.kind in kinds and (until is None or w.at < until):
            raise Rejected("no such orders here")
        return real(o)

    monkeypatch.setattr(w.sim, "submit", submit)


def test_a_refused_opening_order_is_bought_after_the_open(w, monkeypatch):
    refuse(w, monkeypatch, {OPEN})
    w.trades = [trade()]
    w.day()
    assert w.held == {} and w.journal.lots() == []
    assert [o["kind"] for o in w.journal.orders(D) if o["filled"] and o["symbol"] == "AAA"] == [MARKET, w.exit_kind]


@pytest.mark.parametrize("until", [None, ny(D, 15, 44, 30)])
def test_a_refused_closing_order_is_tried_again_and_goes_to_the_market_at_the_end(w, monkeypatch, until):
    w.auction()
    refuse(w, monkeypatch, {CLOSE}, until)
    w.trades = [trade()]
    w.day()
    out = [o for o in w.journal.orders(D) if o["symbol"] == "AAA" and o["filled"]][-1]
    assert w.held == {} and out["kind"] == (MARKET if until is None else CLOSE)
    assert out["id"].split("-")[1] >= ("1550" if until is None else "1544")


@pytest.mark.parametrize("arrived", [True, False])
@pytest.mark.parametrize("error", [Unknown, Unsent])
def test_a_lost_answer_never_trades_twice(w, monkeypatch, arrived, error):
    real, n = w.sim.submit, []

    def submit(o):
        n.append(o.id)
        if len(n) == 1:
            if arrived:
                real(o)
            raise error("timeout")
        return real(o)

    monkeypatch.setattr(w.sim, "submit", submit)
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 29))
    w.engine()  # and a restart on top
    w.run(ny(D, 9, 30), ny(D, 9, 40))
    assert w.held == {"AAA": 50, "XLF": -25}


def test_a_fill_that_is_reported_before_its_price_is_hedged(w, monkeypatch):
    real = w.sim.orders
    monkeypatch.setattr(w.sim, "orders", lambda a: [replace(s, price=None) if w.at < ny(D, 9, 45) else s for s in real(a)])
    w.trades = [trade()]
    w.px["AAA"] = 52.0
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert w.held["XLF"] == -25
    w.run(ny(D, 9, 45), ny(D, 9, 46))
    assert w.journal.lots()[0].price == 52.0


def test_a_halted_stock_is_given_up_and_a_held_one_keeps_its_hedge(w, monkeypatch):
    w.trades = [trade(), trade("BBB", entry="market", t=60)]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    monkeypatch.setattr(w.sim, "price", lambda s: {k: v for k, v in w.px.items() if k not in ("AAA", "BBB")}[s])
    w.run(ny(D, 10, 30), ny(D, 10, 40))
    assert [s.status for s in w.sim.all.values() if s.symbol == "BBB"] == ["canceled"] * 3  # a third each minute
    w.run(ny(D, 15, 38), ny(D, 16, 5))
    assert w.held["AAA"] == 50


def test_partial_fills(w):
    assert share_out(0, [3, 3]) == [0, 0] and share_out(5, [3, 3]) == [3, 2] and share_out(7, [10, 0, 4]) == [5, 0, 2]
    real = w.sim._settle

    def settle():
        real()
        for k, s in w.sim.all.items():
            if s.symbol == "AAA" and s.kind == OPEN and s.filled == 50:
                w.sim.all[k], w.sim.held["AAA"] = replace(s, status="canceled", filled=30), 30

    w.sim._settle = settle
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 31, 10), step=5)
    assert w.held["AAA"] == 30 and -15 <= w.held["XLF"] <= -15
    w.run(ny(D, 9, 31, 15), ny(D, 9, 40))  # the rest in the market, at the same limit
    assert w.held == {"AAA": 50, "XLF": -25}
    w.run(ny(D, 15, 38), ny(D, 16, 5))
    assert w.held == {}


# ---- what we cannot see


def test_getting_out_needs_neither_the_account_nor_prices(w, monkeypatch):
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))

    def down(*a):
        raise Unsent("HTTP 500")

    monkeypatch.setattr(w.sim, "account", down)
    monkeypatch.setattr(w, "latest", lambda s: (_ for _ in ()).throw(ConnectionError("down")))
    w.run(ny(D, 15, 38), ny(D, 16, 5))
    assert w.held == {}


def test_getting_out_works_on_the_last_known_positions(w, monkeypatch):
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 15, 39), step=60)

    def down(*a):
        raise Unsent("HTTP 500")

    monkeypatch.setattr(w.sim, "positions", down)
    w.run(ny(D, 15, 40), ny(D, 15, 59))
    out = {(s.symbol, s.kind) for s in w.sim.all.values() if s.submitted >= ny(D, 15, 40).isoformat()}
    assert out == {("AAA", w.exit_kind), ("XLF", w.hedge_kind)}


def test_nothing_new_while_the_broker_is_not_seen(w, monkeypatch):
    def down(*a):
        raise Unsent("HTTP 500")

    monkeypatch.setattr(w.sim, "positions", down)
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 29))
    assert w.sim.all == {} and any("not known" in x for x in w.said)


def test_a_strange_position_stops_only_its_own_stock(w):
    w.sim.held["BBB"] = 7
    w.trades = [trade(), trade("BBB")]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert w.held == {"AAA": 50, "BBB": 7, "XLF": -25} and any("differ" in x for x in w.said)
    w.sim.held["DDD"] = 1000  # that is another matter
    w.run(ny(D, 9, 41), ny(D, 9, 43))
    assert "positions" in w.e.halted
    del w.sim.held["DDD"], w.sim.held["BBB"]
    w.run(ny(D, 9, 44), ny(D, 9, 46))
    assert not w.e.halted


def test_a_halt_outlasts_another_ones_end(w):
    w.engine().halts["clock"] = "the clock is off"
    w.sim.held["BBB"] = 5000
    w.run(ny(D, 10, 0), ny(D, 10, 1))
    assert "positions" in w.e.halted
    w.sim.held.clear()
    w.run(ny(D, 10, 2), ny(D, 10, 3))
    assert w.e.halted == "the clock is off"


def test_the_kill_switch(w):
    late = trade("BBB", entry="market", t=90)
    w.trades = [trade(), late]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    guard.kill(w.sim, pause=0)
    before = w.held
    w.run(ny(D, 11, 0), ny(D, 12, 0), step=60)
    assert w.held == before
    guard.release(w.sim)
    w.run(ny(D, 12, 1), ny(D, 12, 5))
    assert w.held == before and w.decisions()["T-BBB"][0] == "missed"


def test_killed_at_the_open_nothing_is_bought_again_after_the_release(w):
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 27))
    guard.kill(w.sim, pause=0)
    w.run(ny(D, 9, 27, 20), ny(D, 9, 31))
    guard.release(w.sim)
    w.run(ny(D, 9, 31), ny(D, 9, 40))
    assert w.held == {}


def test_nothing_is_skipped_for_want_of_the_asset_list(w):
    known, w.sim.known = w.sim.known, {}
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 25, 10), ny(D, 9, 25, 40), step=10)
    assert w.decisions() == {}
    w.sim.known = known
    w.run(ny(D, 9, 25, 50), ny(D, 9, 26, 10), step=10)
    assert w.decisions()["T-AAA"][0] == "traded"


def test_a_short_that_cannot_be_borrowed_is_skipped(w):
    w.sim.known["AAA"] = Asset("AAA", True, False)
    w.trades = [trade(side=-1)]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 29))
    assert w.decisions()["T-AAA"] == ("skipped", "not easy to borrow")


def test_a_locked_journal_does_not_end_the_loop(w):
    w.trades = [trade()]
    w.engine()
    w.journal.db.execute("pragma busy_timeout=20")
    other = sqlite3.connect(w.path, isolation_level=None)
    other.execute("begin immediate")
    w.run(ny(D, 9, 25, 10), ny(D, 9, 25, 30), step=10)
    other.execute("rollback")
    w.run(ny(D, 9, 25, 40), ny(D, 9, 40), step=10)
    assert w.held["AAA"] == 50


def test_with_a_full_disk_we_still_get_out(w, monkeypatch):
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 15, 39), step=60)

    def full(*a, **k):
        raise sqlite3.OperationalError("database or disk is full")

    monkeypatch.setattr(w.journal, "order", full)
    w.run(ny(D, 15, 43), ny(D, 16, 5))
    assert w.held.get("AAA", 0) == 0 and any("cannot be written" in x for x in w.said)


# ---- days that are different


def test_a_missed_exit_leaves_on_the_next_session(w):
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))  # and then the PC was off
    w.day(DAYS[2])
    assert w.held == {}


def test_an_early_close_opens_nothing_and_leaves_at_the_market(w, monkeypatch):
    x = DAYS[4]
    w.trades = [trade(exits=IN3), trade("BBB", session=x), trade("CCC", entry="market", t=30, session=x)]
    w.day()
    monkeypatch.setitem(SESSIONS, x, ny(x, 13, 0))
    w.engine(x)
    w.run(ny(x, 9, 20), ny(x, 12, 49), step=60)
    assert w.held == {"AAA": 50, "XLF": -25}
    w.run(ny(x, 12, 50), ny(x, 12, 59))
    assert w.held == {}


def test_the_practice_of_an_early_close_trades_until_half_an_hour_before(w, monkeypatch):
    x = DAYS[4]
    monkeypatch.setitem(SESSIONS, x, ny(x, 13, 0))
    w.trades = [trade(session=x), trade("BBB", entry="market", t=60, session=x), trade("CCC", entry="market", t=195, session=x),
                trade("DDD", entry="close", t=370, session=x)]  # fmt: skip
    w.at = ny(x, 9, 20)
    w.engine(x).practice = True
    w.run(ny(x, 9, 20), ny(x, 12, 49))
    assert {s for s in w.held if s in ("AAA", "BBB", "CCC", "DDD")} == {"AAA", "BBB"}
    w.run(ny(x, 12, 50), ny(x, 16, 20))
    assert w.held == {} and w.journal.lots() == []


def test_a_stray_etf_is_taken_over_and_gives_way_to_a_hedge(w):
    w.trades = [trade()]
    w.sim.held["XLF"] = 1
    w.day()
    assert w.held == {} and any("follows the broker" in x for x in w.said) and not w.e.halted


def test_limit_orders_that_the_auction_does_not_fill_are_told(w):
    w.trades = [trade(limit=52.0), trade("BBB", limit=19.0)]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 28))
    w.sim.all = {k: replace(o, status="expired") for k, o in w.sim.all.items()}  # as the paper account does
    w.run(ny(D, 9, 29), ny(D, 9, 40))
    (x,) = [x for x in w.said if "limit orders" in x]
    assert x.startswith("2 of 2") and "1 of them" in x and "AAA" in x
    assert w.held == {"AAA": 50, "XLF": -25}  # it opened within the limit, so it is had in the minutes after; BBB is not


@pytest.mark.parametrize("price", [950.0, 1600.0, 3000.0])
def test_two_exits_in_a_dear_stock_stay_within_what_a_name_may_have(w, monkeypatch, price):
    monkeypatch.setitem(NORMS, "AAA", replace(NORMS["AAA"], ref=price))
    w.px["AAA"], w.weight = price, {"A": 2.0, "B": 2.0}
    w.trades = [trade(exits=(Exit("A", 0.5, 0), Exit("B", 0.5, 3)))]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 32))
    assert 0.5 * w.sizing.name < w.held["AAA"] * price <= w.sizing.name


@pytest.mark.parametrize("ratio", [2, 3, 0.1])
def test_a_split_during_a_hold_changes_the_shares_and_nothing_else(w, ratio):
    w.trades = [trade(exits=IN3)]
    w.day()
    (lot,) = w.journal.lots()
    w.sim.held["AAA"], w.px["AAA"] = int(50 * ratio), 50.0 / ratio
    w.at = ny(DAYS[2], 9, 0)
    w.engine(DAYS[2], splits=lambda: [(DAYS[2], "AAA", ratio)])
    w.run(ny(DAYS[2], 9, 0), ny(DAYS[2], 16, 5))
    (after,) = w.journal.lots()
    assert after.left == int(50 * ratio) and not w.e.halted
    assert after.price * after.bought == pytest.approx(lot.price * lot.bought) and w.held["XLF"] == -25
    w.day(DAYS[4])
    assert w.held == {} and w.journal.lots() == []


def test_a_split_of_the_hedge(w):
    w.trades = [trade(exits=IN3)]
    w.day()
    w.sim.held["XLF"], w.px["XLF"] = -50, 50.0
    w.engine(DAYS[2]).splits = lambda: [(DAYS[2], "XLF", 2.0)]
    w.run(ny(DAYS[2], 9, 0), ny(DAYS[2], 16, 5))
    assert w.held["XLF"] == -50 and not w.e.halted


def test_stray_shares_of_an_etf_do_not_undo_a_split_of_the_same_look(w):
    w.trades = [trade(exits=IN3)]
    w.day()
    w.sim.held["AAA"], w.px["AAA"], w.sim.held["XLF"] = 200, 12.5, -24
    w.engine(DAYS[2], splits=lambda: [(DAYS[2], "AAA", 4.0)])
    w.run(ny(DAYS[2], 9, 0), ny(DAYS[2], 9, 45))
    assert w.held == w.journal.book() == {"AAA": 200, "XLF": -25}
    w.day(DAYS[4])
    assert w.held == {} and w.journal.lots() == []


def test_a_split_of_the_hedge_that_the_list_lacks_is_not_taken_for_stray_shares(w):
    w.trades = [trade(exits=IN3)]
    w.day()
    w.sim.held["XLF"], w.px["XLF"], known = -50, 50.0, []
    w.engine(DAYS[2], splits=lambda: known)
    w.run(ny(DAYS[2], 9, 0), ny(DAYS[2], 10, 0))
    assert w.held["XLF"] == -50 and w.journal.book()["XLF"] == -25
    known.append((DAYS[2], "XLF", 2.0))
    w.run(ny(DAYS[2], 10, 0), ny(DAYS[2], 10, 5))
    assert w.held["XLF"] == w.journal.book()["XLF"] == -50


@pytest.mark.parametrize("answer", [True, False])
def test_stray_shares_late_in_the_day_do_not_cost_a_new_trade_its_hedge(monkeypatch, tmp_path, answer):
    w = World(monkeypatch, tmp_path)
    w.trades = [trade(entry="close", t=370, exits=IN3)]
    w.engine(splits=tuple if answer else lambda: 1 / 0)
    w.run(ny(D, 15, 30), ny(D, 15, 36))
    w.sim.held["XLF"] = 2
    w.run(ny(D, 15, 36), ny(D, 16, 3), step=5)
    assert w.held == {"AAA": 50, "XLF": -25}


def test_positions_that_come_after_the_fills_are_not_taken_over(monkeypatch, tmp_path):
    w = World(monkeypatch, tmp_path)
    w.trades = [trade(exits=IN3), trade("BBB", entry="market", t=60, exits=IN3)]
    w.engine()
    seen, now_ = [], w.sim.positions

    def late():
        seen.append((w.at, now_()))
        return next((p for t, p in reversed(seen) if t <= w.at - timedelta(seconds=25)), seen[0][1])

    w.sim.positions = late
    w.run(ny(D, 9, 24), ny(D, 9, 40), step=5)
    w.run(ny(D, 10, 29), ny(D, 10, 36), step=5)
    assert {s: p.qty for s, p in now_().items()} == w.journal.book() == {"AAA": 50, "BBB": 125, "XLF": -50}
    assert not any("follows the broker" in x for x in w.said)


def test_an_order_to_zero_that_is_refused_is_not_sent_every_round(w, monkeypatch):
    w.trades = [trade(), trade(name="S", side=-1, entry="close", t=370, exits=NEXT_OPEN)]
    w.engine()
    w.run(ny(D, 9, 24), ny(D, 9, 40))
    submit = w.sim.submit

    def refuse(o):
        if o.symbol == "AAA" and o.kind == MARKET:
            raise Rejected("no")
        return submit(o)

    monkeypatch.setattr(w.sim, "submit", refuse)
    w.run(ny(D, 15, 39), ny(D, 15, 54), step=5)
    assert sum(o["symbol"] == "AAA" and o["kind"] == MARKET for o in w.journal.orders(D)) <= 90  # not 180
    monkeypatch.setattr(w.sim, "submit", submit)
    w.run(ny(D, 15, 54), ny(D, 16, 3), step=5)
    assert w.held == {}


def test_an_impossible_gap_is_a_wrong_reference_price(w):
    w.px["AAA"] = 20.0  # the norms still say 50
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert w.decisions()["T-AAA"][0] == "skipped" and w.held == {}


def test_a_price_far_above_the_norms_is_one_too(w):
    w.px["AAA"] = 110.0
    w.trades = [trade()]
    w.day()
    assert "wrong" in w.decisions()["T-AAA"][1] and w.held == {}


def test_what_cannot_be_judged_is_skipped_alone(w):
    w.trades = [trade(exits=IN3), trade("BBB", exits=IN3), trade("CCC", exits=IN3), trade("DDD", exits=IN3)]
    w.sim.known = w.sim.known | {"AAA": Asset("AAA", False, False)}
    w.sim.held["CCC"] = 7  # nobody knows where it is from
    found = w._found

    def unknown(entry):
        x = found(entry)
        return replace(x, volume=x.volume | {"BBB": float("nan")})

    w._found = unknown
    w.day()
    why = {k: v[1] for k, v in w.decisions().items()}
    assert why == {"T-AAA": "not tradable", "T-BBB": "normal volume unknown", "T-CCC": "our book and the broker differ in this stock", "T-DDD": ""}
    assert w.held["DDD"] == 20 and w.held["CCC"] == 7 and set(w.e.odd) == {"CCC"}


def test_a_journal_of_an_earlier_version_is_not_written_to(tmp_path):
    p = tmp_path / "old.sqlite"
    db = sqlite3.connect(p)
    db.execute("create table orders(id text)")
    db.close()
    with pytest.raises(RuntimeError, match="version 0"):
        Journal(p)
    Journal(tmp_path / "new.sqlite")
    Journal(tmp_path / "new.sqlite")


# ---- anything at any time


class Rough:
    """The simulated broker on a bad day."""

    def __init__(self, w, rng, bad):
        self.w, self.rng, self.bad = w, rng, bad

    def __getattr__(self, k):
        return getattr(self.w.sim, k)

    def _maybe(self, *errors):
        if self.rng.random() < self.bad:
            raise self.rng.choice(errors)("on purpose")

    def orders(self, a):
        self._maybe(Unsent)
        return self.w.sim.orders(a)

    def positions(self):
        self._maybe(Unsent)
        return self.w.sim.positions()

    def account(self):
        self._maybe(Unsent)
        return self.w.sim.account()

    def find(self, k):
        self._maybe(Unsent)
        return self.w.sim.find(k)

    def submit(self, o):
        self._maybe(Rejected, Unsent, Unknown)
        s = self.w.sim.submit(o)
        self._maybe(Unknown)
        return s


@pytest.mark.parametrize("seed", range(24))
def test_random_trades_failures_and_restarts(tmp_path, seed, monkeypatch):
    w = World(monkeypatch, tmp_path, auctions=seed % 2 == 1)
    if seed % 4 == 2:
        w.auction()
    rng = random.Random(seed)
    bad = rng.choice([0.0, 0.0, 0.05, 0.2])
    exits = [(Exit("a", 1.0, 0),), (Exit("b", 1.0, 1),), (Exit("c", 0.5, 0), Exit("d", 0.5, 2)),
             NEXT_OPEN, (Exit("e", 1.0, 0, 200),)]  # fmt: skip
    for i, day in enumerate(DAYS[1:5]):
        for k in range(rng.randrange(4, 25)):
            entry = rng.choice(["open", "open", "market", "close"])
            t = {"open": -5, "market": rng.randrange(5, 180), "close": 370}[entry]
            s = rng.choice(["AAA", "BBB", "CCC", "DDD"])
            ex = rng.choice(exits if entry != "close" else exits[1:2] + exits[3:4])
            lim = w.px[s] * rng.choice([0.99, 1.01]) if entry == "open" and rng.random() < 0.3 else None
            d = trade(s, rng.choice([1, -1]), t, entry, ex, f"R{i}{k}", day, rng.choice(["XLF", "XLE", ""]),
                      limit=lim, ratio=rng.choice([1.0, 0.5, 1.7]))  # fmt: skip
            w.trades.append(d)
            if entry == "open" and rng.random() < 0.3:
                w.known_from[d.id] = ny(day, 9, 26, rng.randrange(60))
    real = w.sim._settle

    def settle():
        real()
        for k, s in list(w.sim.all.items()):  # an auction or a market order that gives only a part
            if s.status == "filled" and k not in cut and rng.random() < bad:
                n = rng.randrange(s.qty)
                w.sim.held[s.symbol] = w.sim.held.get(s.symbol, 0) - s.side * (s.qty - n)
                w.sim.all[k] = replace(s, status="canceled", filled=n, price=s.price if n else None)
            cut.add(k) if s.over else None
        w.sim.held = {s: q for s, q in w.sim.held.items() if q}

    cut: set[str] = set()
    monkeypatch.setattr(w.sim, "_settle", settle)
    for day in DAYS[1:8]:
        w.at = ny(day, 9, 20)
        w.engine(day, Rough(w, rng, bad))
        while w.at < ny(day, 16, 6):
            if rng.random() < bad / 5:
                w.engine(day, Rough(w, rng, bad))
            w.e.step(w.at)
            quiet = 9 * 60 + 45 < w.at.hour * 60 + w.at.minute < 15 * 60 + 37
            if quiet or rng.random() > 0.2:  # sending may lag a round behind
                w.e.out.pump()
            w.at += timedelta(seconds=rng.choice([60, 120]) if quiet else rng.choice([5, 7, 20]))
        w.engine(day)
        w.run(ny(day, 16, 6), ny(day, 16, 8))
        book, held = w.journal.book(), w.held
        assert book == held, (seed, day)
        lots = w.journal.lots()
        for s in ("AAA", "BBB", "CCC", "DDD"):
            assert sum(x.side * x.left for x in lots if x.symbol == s) == held.get(s, 0)
        assert all(0 <= x.left <= x.want for x in lots)
        if not bad:
            assert not [x for x in lots if x.exit_session <= day], (seed, day)
            assert not any("not placed" in x or "differ" in x for x in w.said), [x for x in w.said if "placed" in x][:3]
            for e in ("XLF", "XLE"):
                goal = -sum(x.side * x.ratio * x.left * x.price / 100.0 for x in lots if x.hedge == e)
                assert abs(held.get(e, 0) - goal) <= 1, (seed, day, e)
    if bad:  # two quiet days, and all is gone
        assert not w.held, w.held
