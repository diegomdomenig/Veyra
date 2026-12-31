"""A broker that takes its time, as the paper account did on 2026-12-31 (43 to 212 seconds in the busy minutes): a bid and an ask,
fills after a while and in part. What is to leave must be gone by the close all the same, and its hedge with it."""

import random
from dataclasses import replace
from datetime import datetime, timedelta

import pytest
from veyra_live import engine, settings
from veyra_live.broker import CLOSE, MARKET, OPEN, Asset, Order, Rejected, unlimited
from veyra_live.model import Exit
from veyra_live.settings import ETFS, NY
from veyra_live.sim import Sim
from world import DAYS, NORMS, SESSIONS, D, World, norm, ny, trade

SIXTY = (Exit("M", 1.0, 0, 60),)  # out sixty minutes after the bell
NAMES = ["AAA", *(f"N{i}" for i in range(11))]


class Slow(Sim):
    dice, lag, partial, half, gives, answers, refuses = random.Random(1), (0, 0), 0.0, 0.0002, None, None, ()

    def _trade(self):
        at, w = self._clock().astimezone(NY), self.w
        shut = self._sessions[at.date()]
        for k, s in list(self.all.items()):
            if s.over:
                continue
            n, p = s.qty - s.filled, w.px[s.symbol]
            if s.kind == MARKET:
                if at >= shut:
                    self.all[k] = replace(s, status="expired")
                    continue
                p *= 1 + s.side * self.half
                wait = self.waits.setdefault(k, self.dice.uniform(*self.lag))
                late = (at - datetime.fromisoformat(s.submitted)).total_seconds() < wait
                if late or s.limit and s.side * (p - round(s.limit, 2)) > 1e-9:
                    continue
                if n > 1 and self.dice.random() < self.partial:
                    n = self.dice.randrange(1, n)
            else:
                if at < (self.answers or ny(at.date(), 9, 31) if s.kind == OPEN else shut + timedelta(minutes=1)):
                    continue
                n = 0 if s.symbol in ETFS or s.side * (p - s.limit) > 0 else n if self.gives is None else min(self.gives, n)
                self.all[k] = replace(s, status="expired")
            if n:
                self.held[s.symbol] = self.held.get(s.symbol, 0) + s.side * n
                full = s.filled + n == s.qty
                self.all[k] = replace(self.all[k], filled=s.filled + n, price=p, filled_at=at.isoformat(),
                                      **({"status": "filled" if full else "partially_filled"} if full or s.kind == MARKET else {}))  # fmt: skip
        self.held = {s: q for s, q in self.held.items() if q}

    def _submit(self, o):
        if o.kind in self.refuses:
            raise Rejected("no")
        return super()._submit(o)


@pytest.fixture
def w(monkeypatch, tmp_path):
    w = World(monkeypatch, tmp_path)
    w.sim = Slow(w.px.__getitem__, SESSIONS, lambda: w.at, known=w.sim.known)
    w.sim.w, w.sim.waits = w, {}
    w.seen = lambda s: (w.px[s] * (1 - w.sim.half), w.px[s] * (1 + w.sim.half), w.at)
    return w


def test_an_exit_without_a_quote_does_not_hang_until_the_close(w):
    w.seen, w.trades = lambda s: None, [trade(entry="market", t=30, exits=SIXTY)]
    w.engine()
    w.run(ny(D, 9, 58), ny(D, 10, 10), step=5)
    assert w.held["AAA"] == 50
    w.sim.half = 0.004  # the bid is below our limit, and nobody tells us
    w.run(ny(D, 10, 29), ny(D, 10, 50), step=5)
    assert w.held == {}


def test_an_exit_that_does_not_fill_is_told_before_the_close(w):
    w.trades = [trade(entry="market", t=30, exits=SIXTY)]
    w.engine()
    w.run(ny(D, 9, 58), ny(D, 10, 10), step=5)
    w.sim.lag = (1e6, 1e6)
    w.run(ny(D, 10, 29), ny(D, 10, 34), step=5)
    assert not any("should have left" in x for x in w.said)
    w.run(ny(D, 10, 34), ny(D, 10, 37), step=5)
    assert sum("should have left" in x for x in w.said) == 1


def test_an_entry_against_shares_of_another_trade_is_not_sent_after_the_price(w):
    w.trades = [trade(exits=(Exit("X", 1.0, 2),), name="L"), trade(side=-1, name="S", session=DAYS[2])]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40), step=5)
    w.run(ny(D, 15, 38), ny(D, 16, 2), step=5)
    day, w.sim.gives = DAYS[2], 10
    w.engine(day)
    w.run(ny(day, 9, 20), ny(day, 9, 31), step=5)
    w.openings["AAA"], w.px["AAA"] = 50.0, 48.0
    w.run(ny(day, 9, 31, 5), ny(day, 9, 40), step=5)
    first, *rest = [o for o in w.journal.orders(day) if o["symbol"] == "AAA"]
    assert first["lim"] == pytest.approx(49.0) and [o["lim"] for o in rest] == [50.0]
    assert w.held["AAA"] == 40  # the ten of the auction, and no more


def test_what_the_opening_auction_leaves_is_over_at_0935_however_late_the_answer(w):
    w.sim.gives, w.sim.answers, w.trades = 0, ny(D, 9, 34, 20), [trade()]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 34, 20), step=5)
    w.px["AAA"] = 52.0
    w.run(ny(D, 9, 34, 25), ny(D, 9, 35, 15), step=5)
    assert not w.journal.open_orders() and w.held == {}


def test_a_broker_slow_to_cancel_is_not_asked_every_round(w, monkeypatch):
    asked = []
    w.trades = [trade(entry="market", t=30)]
    w.engine()
    monkeypatch.setattr(w.sim, "cancel", lambda s: asked.append(w.at))
    w.sim.lag = (1e6, 1e6)
    w.run(ny(D, 9, 58), ny(D, 10, 4), step=5)
    by = [(b - a).total_seconds() for a, b in zip(asked, asked[3:], strict=False)]  # three orders: each has its own clock
    assert asked and min(by) >= engine.ASKED.total_seconds() - 5


@pytest.mark.parametrize("seed", range(6))
@pytest.mark.parametrize("way", ["auction", "auction refuses", "no auction"])
def test_everything_is_out_by_the_close(w, monkeypatch, way, seed):
    monkeypatch.setattr(engine, "TIMES", replace(engine.TIMES, exits_auction=way != "no auction"))
    dice = random.Random(seed)
    w.px.update(dict.fromkeys(NAMES, 50.0))
    w.sim.known.update({s: Asset(s, True, True) for s in NAMES})
    for s in NAMES:
        monkeypatch.setitem(NORMS, s, replace(norm("AAA"), symbol=s))
    w.trades = [trade(s, side=1 if dice.random() < 0.6 else -1, hedge=("XLF", "XLK", "XLE")[i % 3]) for i, s in enumerate(NAMES)]
    w.engine()
    w.run(ny(D, 9, 25), ny(D, 9, 36), step=5)
    assert len([s for s in w.held if s in NAMES]) == len(NAMES), (w.said, w.held)
    w.sim.dice, w.sim.lag, w.sim.partial = dice, (30, 170), 0.1
    w.sim.refuses = (CLOSE,) if way == "auction refuses" else ()
    w.at = ny(D, 15, 42)
    while w.at <= ny(D, 16, 2):
        for s in w.px:
            w.px[s] *= 1 + dice.gauss(0, 0.00015 if s in ETFS else 0.0003)
        w.step()
        w.at += timedelta(seconds=5)
    assert w.held == {} == {s: q for s, q in w.journal.book().items() if q}
    late = ny(D, 15, 40)
    kinds = {o["kind"] for o in w.journal.orders(D) if o["symbol"] in NAMES and datetime.fromisoformat(o["made_at"]) > late}
    assert (CLOSE in kinds) == (way != "no auction")


def test_without_the_auction_a_stock_that_something_enters_there_still_leaves_through_it(w, monkeypatch):
    monkeypatch.setattr(engine, "TIMES", replace(engine.TIMES, exits_auction=False))
    w.trades = [trade(name="OUT"), trade(side=-1, name="IN", entry="close", t=370, exits=(Exit("N", 1.0, 1),))]
    w.engine()
    w.run(ny(D, 9, 20), ny(D, 9, 40), step=5)
    w.run(ny(D, 15, 38), ny(D, 16, 2), step=5)
    assert w.held["AAA"] == -50 and w.journal.book()["AAA"] == -50


@pytest.mark.parametrize("said", [True, False])
def test_what_is_left_at_1558_goes_at_the_market_on_a_day_the_owner_named_and_on_no_other(w, monkeypatch, said):
    monkeypatch.setattr(settings, "LAST_CALL_DAYS", frozenset({D} if said else ()))
    monkeypatch.setattr(engine, "TIMES", replace(engine.TIMES, exits_auction=False))
    w.trades = [trade(), trade("BBB", side=-1, hedge="XLK")]
    w.engine()
    w.run(ny(D, 9, 25), ny(D, 9, 40), step=5)
    assert set(w.held) == {"AAA", "XLF", "BBB", "XLK"}
    w.sim.half, w.sim.lag = 0.15, (5, 30)  # nobody pays what our limits ask
    w.run(ny(D, 15, 38), ny(D, 16, 2), step=5)
    free = [o for o in w.journal.orders(D) if o["lim"] is None]
    if not said:
        assert not free and w.held["AAA"] == 50
        return
    assert w.held == {} and {o["symbol"] for o in free} >= {"AAA", "BBB"}
    assert all(o["reduce"] and datetime.fromisoformat(o["made_at"]) >= ny(D, 15, 58) for o in free)
    assert not any(o["kind"] == CLOSE for o in w.journal.orders(D))


def test_an_order_without_a_limit_only_gets_out_and_only_in_the_last_two_minutes(monkeypatch):
    monkeypatch.setattr(settings, "LAST_CALL_DAYS", frozenset({D}))
    out = Order("x", "AAA", -1, 5, MARKET, 10.0, True)
    at = {}
    monkeypatch.setattr("veyra_live.model.now", lambda: at["now"])
    for hour, minute, day, o, right in ((15, 58, D, out, True), (15, 59, D, out, True), (15, 57, D, out, False), (16, 0, D, out, False),
                                        (15, 58, DAYS[2], out, False), (15, 58, D, replace(out, reduce=False), False),
                                        (15, 58, D, replace(out, kind=CLOSE), False), (15, 58, D, replace(out, limit=0.0), False)):  # fmt: skip
        at["now"] = ny(day, hour, minute, 30)
        assert unlimited(o) == right, (hour, minute, day, o)
