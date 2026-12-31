"""No order goes out without a limit: what the opening auction leaves, entries over three minutes, exits and hedges that are sent again."""

from dataclasses import replace

import httpx
import pytest
from veyra_live import engine
from veyra_live.broker import DEAD, MARKET, OPEN, Alpaca, Order, Rejected
from veyra_live.model import Exit
from veyra_live.settings import PAYING
from world import DAYS, D, World, ny, trade


@pytest.fixture
def w(monkeypatch, tmp_path):
    return World(monkeypatch, tmp_path)


def auction_gives(w, symbol, n, then=None):
    """The opening auction fills ``n`` shares of the stock and sends the rest back; ``then``: the price after it."""
    real = w.sim._trade

    def trade_():
        real()
        for k, s in list(w.sim.all.items()):
            if s.symbol == symbol and s.kind == OPEN and s.status == "filled" and s.filled > n:
                w.sim.held[symbol] = w.sim.held.get(symbol, 0) - s.side * (s.filled - n)
                w.sim.all[k] = replace(s, status="expired", filled=n)
                w.openings[symbol], w.px[symbol] = w.px[symbol], then or w.px[symbol]

    w.sim._trade = trade_


def of(w, symbol, day=D):
    return [o for o in w.journal.orders(day) if o["symbol"] == symbol]


def test_alpaca_is_never_asked_for_an_order_without_a_limit():
    asked = []
    a = Alpaca(httpx.MockTransport(lambda r: asked.append(r) or httpx.Response(200)), ("PKTEST", "s"))
    with pytest.raises(Rejected, match="without a limit"):
        a.submit(Order("x", "AAA", 1, 5, MARKET, 10.0))
    assert asked == []


@pytest.mark.parametrize("side", [1, -1])
def test_what_the_auction_leaves_is_wanted_at_the_same_limit_and_then_not_at_all(w, side):
    w.trades = [trade(side=side)]
    auction_gives(w, "AAA", 10, then=50.0 * (1 + 0.02 * side))  # it runs away
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 45), step=5)
    first, rest = of(w, "AAA")
    assert (first["kind"], rest["kind"], rest["qty"]) == (OPEN, MARKET, 40)
    assert first["lim"] == pytest.approx(50 * (1 + side * 0.02)) and rest["lim"] == 50.0  # as it opened: not dearer
    assert rest["status"] == "canceled" and rest["filled"] == 0
    assert w.held == {"AAA": 10 * side, "XLF": -5 * side}  # the hedge of what was had
    w.run(ny(D, 15, 38), ny(D, 16, 5))
    assert w.held == {}


def test_an_auction_beyond_the_limit_leaves_the_same_limit_in_the_market(w):
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 29), step=5)
    w.px["AAA"] = 52.0  # 4% dearer
    w.run(ny(D, 9, 29, 5), ny(D, 9, 45), step=5)
    first, rest = of(w, "AAA")
    assert first["lim"] == rest["lim"] == pytest.approx(51.0) and w.held == {} and rest["status"] == "canceled"


def test_what_the_auction_leaves_fills_if_the_price_comes_back(w):
    w.trades = [trade()]
    auction_gives(w, "AAA", 0, then=51.0)
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 32), step=5)
    assert w.held == {}
    w.px["AAA"] = 49.9
    w.run(ny(D, 9, 32, 5), ny(D, 9, 40), step=5)
    assert w.held == {"AAA": 50, "XLF": -25}


@pytest.mark.parametrize("opened, n", [(49.9, 50), (50.4, 0), (None, 0)])
def test_a_trade_with_its_own_limit_goes_on_only_if_the_auction_was_within_it(w, opened, n):
    w.trades = [trade(limit=50.0)]
    auction_gives(w, "AAA", 0, then=49.8)
    w.opened = lambda s: opened
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40), step=5)
    assert w.held.get("AAA", 0) == n
    assert [o["lim"] for o in of(w, "AAA")] == ([50.0, opened] if n else [50.0])


def test_an_entry_of_the_session_goes_out_in_three_parts_and_is_not_sent_after_the_price(w):
    w.trades = [trade(entry="market", t=60)]
    w.engine()
    w.run(ny(D, 10, 29), ny(D, 10, 31, 50), step=5)
    w.px["AAA"] = 51.0
    w.run(ny(D, 10, 31, 55), ny(D, 10, 45), step=5)
    os = of(w, "AAA")
    assert [(o["qty"], o["filled"]) for o in os] == [(17, 17), (17, 17), (16, 0)]
    assert len({o["lim"] for o in os}) == 1 and os[2]["status"] == "canceled"
    assert w.held == {"AAA": 34, "XLF": -17}


def test_an_exit_of_the_session_takes_three_minutes_too(w):
    w.trades = [trade(entry="market", t=30, exits=(Exit("M", 1.0, 0, 60),))]
    w.engine()
    w.run(ny(D, 9, 58), ny(D, 10, 45), step=5)
    out = [o for o in of(w, "AAA") if o["side"] < 0]
    assert [o["qty"] for o in out] == [17, 17, 16] and w.held == {}
    assert [o["made_at"][11:16] for o in out] == ["15:30", "15:31", "15:32"]


@pytest.mark.parametrize("side", [1, -1])
def test_an_exit_follows_the_price_until_it_is_done(w, side):
    w.trades = [trade(side=side, entry="market", t=30, exits=(Exit("M", 1.0, 0, 60),))]
    w.engine()
    w.run(ny(D, 9, 58), ny(D, 10, 29, 55), step=5)
    assert w.held["AAA"] == 50 * side
    real, ago = w.latest, []

    def falls(symbols):  # the price is worse with every look, so each limit is behind it at first
        ago.append(1)
        w.px["AAA"] = 50.0 * (1 - side * min(0.0004 * len(ago), 0.008))
        return real(symbols)

    w.latest = falls
    before = w.sim._price
    w.sim._price = lambda s: before(s) * (1 - side * 0.003) if s == "AAA" else before(s)  # and the buyers a little lower still
    w.run(ny(D, 10, 30), ny(D, 10, 45), step=5)
    out = [o for o in of(w, "AAA") if o["side"] == -side]
    assert w.held == {} and len(out) > 1 and all(o["lim"] for o in out)
    assert all(o["status"] in {"filled", *DEAD} for o in out)


def test_a_hedge_is_sent_again_when_the_price_has_left_its_limit(w):
    w.trades = [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 30, 5), step=5)
    before, far = w.sim._price, [0.005]
    w.sim._price = lambda s: before(s) * (1 - far[0]) if s == "XLF" else before(s)
    w.seen = lambda s: (w.px[s] * (1 - far[0]), w.px[s], w.at) if s == "XLF" else None
    w.run(ny(D, 9, 30, 10), ny(D, 9, 31), step=5)
    assert w.held["XLF"] == -25 and all(o["lim"] for o in of(w, "XLF"))


def test_a_limit_stays_near_the_price_whatever_the_quote_says(w):
    w.engine()
    w.at = w.e.at = ny(D, 11, 0)
    w.seen = lambda s: (w.px[s] * 0.5, w.px[s] * 1.5, w.at)
    w.e.latest(["AAA", "XLF"])
    assert w.e._leave("AAA", 1, MARKET) == pytest.approx(50 * 1.02) and w.e._leave("AAA", -1, MARKET) == pytest.approx(50 * 0.98)
    assert w.e._leave("XLF", 1, MARKET) == pytest.approx(100 * (1 + PAYING.hedge_most))


def test_every_order_of_a_day_has_a_limit(w):
    w.trades = [trade(), trade("BBB", -1, entry="market", t=10, exits=(Exit("M", 1.0, 0, 15),)),
                trade("CCC", entry="close", exits=(Exit("N", 1.0, 1),), session=D)]  # fmt: skip
    w.day()
    w.day(DAYS[2])
    os = [*w.journal.orders(D), *w.journal.orders(DAYS[2])]
    assert len(os) > 6 and all(o["lim"] for o in os) and w.held == {}
    assert engine.PAYING is PAYING


def test_an_exit_shortly_before_the_close_goes_out_at_once(w):
    w.trades = [trade(entry="market", t=30, exits=(Exit("M", 1.0, 0, 371),))]
    w.engine()
    w.run(ny(D, 9, 58), ny(D, 10, 5), step=5)
    w.run(ny(D, 15, 41), ny(D, 15, 41, 30), step=5)
    assert [o["qty"] for o in of(w, "AAA") if o["side"] < 0] == [50] and "AAA" not in w.held
