"""The loop against the simulated broker, with a clock that the tests move."""

import sqlite3
import sys
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import engine, guard, model  # noqa: E402
from veyra_live.broker import CLOSE, OPEN, Asset, Rejected, Unknown, Unsent  # noqa: E402
from veyra_live.engine import Engine  # noqa: E402
from veyra_live.guard import Guard  # noqa: E402
from veyra_live.journal import Journal, share_out  # noqa: E402
from veyra_live.model import InsiderBuy, Norm  # noqa: E402
from veyra_live.settings import ETFS, LIMITS, NY  # noqa: E402
from veyra_live.sim import Sim  # noqa: E402

DAYS = [date(2021, 3, d) for d in (1, 2, 3, 4, 5, 8, 9, 10)]
SESSIONS = {d: datetime(d.year, d.month, d.day, 16, tzinfo=NY) for d in DAYS}
PX = {"AAA": 50.0, "BBB": 20.0, **{e: 100.0 for e in ETFS}}


def norm(symbol, cik="", sector=None, **kw):
    return Norm(symbol, symbol, symbol, cik, bool(cik), 900 if cik else -1, PX[symbol], 0.0, sector, 1.0,
                1.0, 0.02, 0.01, 5e7, False, open_vol20=1e6, **kw)  # fmt: skip


NORMS = {"AAA": norm("AAA", "0000000001", "XLF"), "BBB": norm("BBB", "0000000002", "XLF"),
         **{e: norm(e) for e in ETFS}}  # fmt: skip


NAMES = {n.cik: [n] for n in NORMS.values() if n.cik}


def ny(d, h, m, s=0):
    return datetime(d.year, d.month, d.day, h, m, s, tzinfo=NY)


class World:
    """Feed, prices, broker and clock in one."""

    def __init__(self, monkeypatch, tmp_path):
        self.at, self.buys, self.said, self.stale = ny(DAYS[1], 9, 0), [], [], False
        monkeypatch.setattr(model, "now", lambda: self.at.astimezone(UTC))
        monkeypatch.setattr(guard, "now", lambda: self.at.astimezone(UTC))
        for m in (guard, engine):
            monkeypatch.setattr(m, "KILL", tmp_path / "KILL")
        self.kill, self.path = tmp_path / "KILL", tmp_path / "j.sqlite"
        self.px = dict(PX)
        self.sim = Sim(self.px.__getitem__, SESSIONS, lambda: self.at, known={s: Asset(s, True, True) for s in PX})
        self.journal = Journal(self.path)

    # feed
    def poll(self): ...
    def events(self, since):
        return [b for b in self.buys if since < b.accepted <= self.at]

    @property
    def fresh_at(self):
        return self.at - timedelta(minutes=30 if self.stale else 0)

    # prices
    def premarket_last(self, symbols, session):
        return {s: (self.px[s], self.at) for s in symbols}

    def latest(self, symbols):
        return {s: (self.px[s], self.at) for s in symbols}

    def recent_volume(self, symbol, at):
        return 10_000.0

    def engine(self, session=DAYS[1], broker=None):
        """A fresh start of the program: only the journal file and the broker survive."""
        self.journal.db.close()
        self.journal = Journal(self.path)
        self.journal.db.execute("pragma synchronous=off")  # no power cuts here
        lim = replace(LIMITS, orders_per_minute=1000)
        self.e = Engine(broker or Guard(self.sim, lim, fresh=0.0), self.journal, self, self, NORMS, NAMES, session,
                        SESSIONS, self.said.append)  # fmt: skip
        return self.e

    def run(self, a, b, step=20, restart=False):
        self.at = a
        while self.at <= b:
            (self.engine(self.e.session) if restart else self.e).step(self.at)
            self.at += timedelta(seconds=step)


@pytest.fixture
def w(monkeypatch, tmp_path):
    return World(monkeypatch, tmp_path)


def buy(when, cik="0000000001", value=1e5, accn="a1"):
    return InsiderBuy(accn, cik, "9", when.astimezone(UTC), value, "cxo")


def held(w):
    return {s: p.qty for s, p in w.sim.positions().items()}


@pytest.mark.parametrize("restart", [False, True])
def test_a_night_trade_goes_in_at_the_open_and_out_at_the_close(w, restart):
    d = DAYS[1]
    w.buys = [buy(ny(DAYS[0], 18, 0))]
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 29), restart=restart)
    (o,) = w.journal.orders(d)
    assert (o["symbol"], o["side"], o["qty"], o["kind"]) == ("AAA", 1, 500, OPEN)
    w.run(ny(d, 9, 30), ny(d, 10, 0), restart=restart)
    assert held(w) == {"AAA": 500, "XLF": -250}
    w.run(ny(d, 15, 30), ny(d, 15, 59), restart=restart)
    assert [o["kind"] for o in w.journal.orders(d) if o["made_at"] > "2021-03-02T20"] == [CLOSE, CLOSE]
    w.run(ny(d, 16, 0), ny(d, 16, 5), restart=restart)
    assert held(w) == {} and w.journal.lots() == [] and w.said == []


@pytest.mark.parametrize("restart", [False, True])
def test_a_session_trade_leaves_in_two_halves(w, restart):
    d = DAYS[1]
    w.buys = [buy(ny(d, 11, 0, 30))]
    w.engine(d)
    w.run(ny(d, 10, 55), ny(d, 11, 1, 50), restart=restart)
    assert held(w) == {}  # known at 11:02 only
    w.run(ny(d, 11, 2), ny(d, 11, 10), restart=restart)
    assert held(w) == {"AAA": 500, "XLF": -250}
    w.run(ny(d, 15, 39), ny(d, 16, 5), restart=restart)
    assert held(w) == {"AAA": 250, "XLF": -125}
    for x in DAYS[2:4]:
        w.engine(x)
        w.run(ny(x, 9, 20), ny(x, 9, 50), restart=restart)
        w.run(ny(x, 15, 39), ny(x, 16, 5), restart=restart)
        assert held(w) == {"AAA": 250, "XLF": -125}
    x = DAYS[4]  # three sessions after the entry
    w.engine(x)
    w.run(ny(x, 15, 39), ny(x, 16, 5), restart=restart)
    assert held(w) == {} and w.said == []


@pytest.mark.parametrize(("sec", "trades"), [(0, 0), (1, 1)])
def test_the_last_minute_of_a_day_belongs_to_the_next(w, sec, trades):
    d = DAYS[1]
    w.buys = [buy(ny(DAYS[0], 15, 59, sec))]
    w.engine(d)
    w.run(ny(d, 9, 25), ny(d, 9, 26))
    assert len(w.journal.orders(d)) == trades


def test_both_trades_in_one_name_stay_under_the_name_limit(w):
    d = DAYS[1]
    w.buys = [buy(ny(DAYS[0], 18, 0)), buy(ny(d, 11, 0), accn="a2")]
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    w.px["AAA"] = 52.0
    w.run(ny(d, 11, 0), ny(d, 11, 10))
    assert 900 < held(w)["AAA"] <= 50_000 / 52
    w.run(ny(d, 15, 39), ny(d, 16, 5))
    (left,) = w.journal.lots()
    assert left.label == "EV110 3d" and held(w)["AAA"] == left.left and w.said == []


def test_nothing_is_opened_on_stale_filings(w):
    d = DAYS[1]
    w.buys, w.stale = [buy(ny(DAYS[0], 18, 0))], True
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    assert held(w) == {} and any("stale" in x for x in w.said)
    (r,) = w.journal._all("select * from decisions")
    assert r["status"] == "missed" and "stale" in r["why"]


def test_the_kill_switch_stops_everything(w):
    d = DAYS[1]
    w.buys = [buy(ny(DAYS[0], 18, 0)), buy(ny(d, 11, 0), accn="a2")]
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    guard.kill(w.sim)
    before = held(w)
    w.run(ny(d, 11, 0), ny(d, 15, 59), step=60)
    assert held(w) == before


def test_a_refused_opening_order_is_bought_after_the_open(w, monkeypatch):
    d, real = DAYS[1], w.sim.submit

    def submit(o):
        if o.kind == OPEN:
            raise Rejected("no such orders here")
        return real(o)

    monkeypatch.setattr(w.sim, "submit", submit)
    w.buys = [buy(ny(DAYS[0], 18, 0))]
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    assert held(w) == {"AAA": 500, "XLF": -250}
    w.run(ny(d, 15, 39), ny(d, 16, 5))
    assert held(w) == {} and w.journal.lots() == []


def test_a_refused_closing_order_goes_to_the_market(w, monkeypatch):
    d, real = DAYS[1], w.sim.submit

    def submit(o):
        if o.kind == CLOSE:
            raise Rejected("no such orders here")
        return real(o)

    monkeypatch.setattr(w.sim, "submit", submit)
    w.buys = [buy(ny(DAYS[0], 18, 0))]
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    w.run(ny(d, 15, 39), ny(d, 15, 59))
    assert held(w) == {}


@pytest.mark.parametrize("arrived", [True, False])
@pytest.mark.parametrize("error", [Unknown, Unsent])
def test_a_lost_answer_never_trades_twice(w, monkeypatch, arrived, error):
    d, real, n = DAYS[1], w.sim.submit, []

    def submit(o):
        n.append(o.id)
        if len(n) == 1:
            if arrived:
                real(o)
            raise error("timeout")
        return real(o)

    monkeypatch.setattr(w.sim, "submit", submit)
    w.buys = [buy(ny(DAYS[0], 18, 0))]
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 29))
    w.engine(d)  # and a restart on top
    w.run(ny(d, 9, 30), ny(d, 9, 40))
    assert held(w) == {"AAA": 500, "XLF": -250}


def test_a_position_we_do_not_know_stops_new_trades(w):
    d = DAYS[1]
    w.sim.held["BBB"] = 7
    w.buys = [buy(ny(DAYS[0], 18, 0))]
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    assert held(w) == {"BBB": 7} and any("differ" in x for x in w.said)


def test_a_missed_exit_leaves_on_the_next_session(w):
    d = DAYS[1]
    w.buys = [buy(ny(DAYS[0], 18, 0))]
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 40))  # and then the PC was off
    x = DAYS[2]
    w.engine(x)
    w.run(ny(x, 9, 20), ny(x, 9, 50))
    assert held(w) == {} and any("before today" in s for s in w.said)


def test_an_early_close_opens_nothing_and_leaves_at_the_market(w, monkeypatch):
    d, x = DAYS[1], DAYS[4]
    monkeypatch.setitem(SESSIONS, x, ny(x, 13, 0))
    w.buys = [buy(ny(d, 11, 0))]
    w.engine(d)
    w.run(ny(d, 11, 0), ny(d, 11, 10))
    w.run(ny(d, 15, 39), ny(d, 16, 5))
    w.buys.append(buy(ny(x, 11, 0), "0000000002", accn="b"))
    w.engine(x)
    w.run(ny(x, 9, 20), ny(x, 12, 45), step=60)
    assert held(w) == {"AAA": 250, "XLF": -125}
    w.run(ny(x, 12, 46), ny(x, 12, 59))
    assert held(w) == {}


def test_partial_fills_are_shared_out(w):
    assert share_out(0, [3, 3]) == [0, 0]
    assert share_out(5, [3, 3]) == [3, 2]
    assert share_out(7, [10, 0, 4]) == [5, 0, 2]
    d, real = DAYS[1], w.sim._settle

    def settle():
        real()
        for k, s in w.sim.all.items():
            if s.symbol == "AAA" and s.kind == OPEN and s.filled == 500:
                w.sim.all[k] = replace(s, status="canceled", filled=301)
                w.sim.held["AAA"] = 301

    w.sim._settle = settle
    w.buys = [buy(ny(DAYS[0], 18, 0))]
    w.engine(d)
    w.run(ny(d, 9, 20), ny(d, 9, 31), step=5)
    assert held(w) == {"AAA": 301, "XLF": -150}
    w.run(ny(d, 9, 31, 5), ny(d, 9, 40))  # the rest at the market
    assert held(w) == {"AAA": 500, "XLF": -250}
    w.run(ny(d, 15, 39), ny(d, 16, 5))
    assert held(w) == {}


@pytest.mark.parametrize("ratio", [2, 3, 0.1])
def test_a_split_during_a_hold_changes_the_shares_and_nothing_else(w, ratio):
    w.buys.append(buy(ny(DAYS[1], 11, 0)))
    w.engine()
    w.run(ny(DAYS[1], 11, 2), ny(DAYS[1], 16, 5))
    (lot,), n = w.journal.lots(), held(w)["AAA"]
    w.sim.held["AAA"], w.px["AAA"] = int(n * ratio), 50.0 / ratio
    w.at = ny(DAYS[2], 9, 0)
    w.e = Engine(Guard(w.sim, fresh=0.0), w.journal, w, w, NORMS, NAMES, DAYS[2], SESSIONS, w.said.append,
                 splits=lambda: [(DAYS[2], "AAA", ratio)])  # fmt: skip
    etf = held(w)["XLF"]
    w.run(ny(DAYS[2], 9, 0), ny(DAYS[2], 16, 5))
    (after,) = w.journal.lots()
    assert after.left == int(n * ratio) and not w.e.halted
    assert after.price * after.bought == pytest.approx(lot.price * lot.bought) and held(w)["XLF"] == etf
    w.engine(DAYS[4])
    w.run(ny(DAYS[4], 9, 0), ny(DAYS[4], 16, 5))
    assert held(w) == {} and w.journal.lots() == []


def test_a_split_of_the_hedge(w):
    w.buys.append(buy(ny(DAYS[1], 11, 0)))
    w.engine()
    w.run(ny(DAYS[1], 11, 2), ny(DAYS[1], 16, 5))
    n = held(w)["XLF"]
    w.sim.held["XLF"], w.px["XLF"] = 2 * n, 50.0
    w.engine(DAYS[2]).splits = lambda: [(DAYS[2], "XLF", 2.0)]
    w.run(ny(DAYS[2], 9, 0), ny(DAYS[2], 16, 5))
    assert held(w)["XLF"] == 2 * n and not w.e.halted


def test_an_impossible_gap_is_a_wrong_reference_price(w):
    w.px["AAA"] = 30.0  # the norms still say 50
    w.buys.append(buy(ny(DAYS[1], 8, 0)))
    w.engine()
    w.run(ny(DAYS[1], 9, 20), ny(DAYS[1], 9, 40))
    (r,) = w.journal._all("select * from decisions")
    assert r["status"] == "skipped" and "reference" in r["why"] and held(w) == {}


def test_a_name_without_a_quote_holds_up_nobody_else(w):
    w.sim.price = lambda s: {k: v for k, v in w.px.items() if k != "BBB"}[s]
    w.buys += [buy(ny(DAYS[1], 8, 0)), buy(ny(DAYS[1], 8, 0), cik="0000000002", accn="b1")]
    w.engine()
    w.run(ny(DAYS[1], 9, 20), ny(DAYS[1], 9, 40))
    assert held(w)["AAA"] and "BBB" not in held(w) and not any("failed" in x for x in w.said)


# ---- outages and late data


def down(*a):
    raise ConnectionError("Massive does not answer")


def decisions(w):
    return {r["id"].split("-", 1)[1]: (r["status"], r["why"]) for r in w.journal._all("select * from decisions")}


@pytest.mark.parametrize("restart", [False, True])
@pytest.mark.parametrize("since", [(15, 30), (15, 45)])
def test_without_prices_everything_still_gets_out(w, restart, since):
    d = DAYS[1]
    w.buys.append(buy(ny(d, 8, 0)))
    w.engine()
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    assert set(held(w)) == {"AAA", "XLF"}
    w.latest = down
    w.run(ny(d, *since), ny(d, 16, 5), restart=restart)
    assert held(w) == {} and w.journal.lots() == []


def test_without_an_auction_and_prices_it_leaves_at_the_market(w, monkeypatch):
    d = DAYS[1]
    w.buys.append(buy(ny(d, 8, 0)))
    w.engine()
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    w.latest = down
    w.run(ny(d, 15, 52), ny(d, 15, 59))
    assert held(w) == {}


def test_a_position_that_doubled_can_leave(w):
    d = DAYS[1]
    w.buys += [buy(ny(d, 8, 0)), buy(ny(d, 11, 0), accn="b")]
    w.engine()
    w.run(ny(d, 9, 20), ny(d, 11, 5))
    w.px["AAA"] *= 3
    w.run(ny(d, 15, 39), ny(d, 16, 5))
    assert [x.exit_session for x in w.journal.lots()] == [DAYS[4]]


def test_a_start_after_the_open_writes_down_what_it_missed(w):
    w.buys.append(buy(ny(DAYS[1], 8, 0)))
    w.engine()
    w.run(ny(DAYS[1], 9, 31), ny(DAYS[1], 9, 40))
    assert decisions(w)["EV111-AAA"][0] == "missed" and held(w) == {} and any("missed" in x for x in w.said)


def test_the_opening_waits_for_a_look_at_the_filings_after_0925(w, monkeypatch):
    d, seen = DAYS[1], {}
    monkeypatch.setattr(World, "fresh_at", property(lambda s: seen["at"]))
    w.engine()
    seen["at"] = ny(d, 9, 24, 50)
    w.run(ny(d, 9, 25, 10), ny(d, 9, 25, 30), step=5)
    assert not w.journal.did(d, "opening")
    w.buys.append(buy(ny(d, 9, 23, 40)))
    seen["at"] = ny(d, 9, 25, 31)
    w.run(ny(d, 9, 25, 35), ny(d, 9, 25, 40), step=5)
    assert decisions(w)["EV111-AAA"][0] == "traded"


def test_a_filing_seen_after_the_opening_trades_is_written_down(w):
    d = DAYS[1]
    w.engine()
    w.run(ny(d, 9, 20), ny(d, 9, 27))
    w.buys.append(replace(buy(ny(d, 9, 22, 30)), seen=ny(d, 9, 28).astimezone(UTC)))
    w.run(ny(d, 9, 28), ny(d, 9, 40))
    assert decisions(w) == {"EV111-AAA": ("missed", "its filing was seen after the opening trades")} and held(w) == {}


def test_one_name_without_an_answer_does_not_hold_up_the_others(w):
    d, asked, real = DAYS[1], [], w.premarket_last

    def some(symbols, session):
        asked.append(set(symbols))
        return real([s for s in symbols if s != "BBB"], session)

    w.premarket_last = some
    w.buys += [buy(ny(d, 8, 0)), buy(ny(d, 8, 0), cik="0000000002", accn="b")]
    w.engine()
    w.run(ny(d, 9, 25, 10), ny(d, 9, 27), step=5)
    assert asked[1] == {"BBB"}  # the good answers are kept
    assert decisions(w)["EV111-AAA"][0] == "traded" and decisions(w)["EV111-BBB"][0] == "missed"
    (o,) = [o for o in w.journal.orders(d) if o["symbol"] == "AAA"]
    assert o["made_at"] < ny(d, 9, 26, 40).astimezone(UTC).isoformat()


def test_requests_that_take_too_long_do_not_send_late_opening_orders(w):
    d, real = DAYS[1], w.latest

    def slow(symbols):
        if symbols != ["SPY"]:
            w.at = ny(d, 9, 27, 40)
        return real(symbols)

    w.latest = slow
    w.buys.append(buy(ny(d, 8, 0)))
    w.engine()
    w.run(ny(d, 9, 26, 20), ny(d, 9, 26, 20))
    assert decisions(w)["EV111-AAA"][0] == "missed" and w.journal.orders(d) == []


def test_nothing_is_skipped_for_want_of_the_asset_list(w):
    d = DAYS[1]
    known, w.sim.known = w.sim.known, {}
    w.buys.append(buy(ny(d, 8, 0)))
    w.engine()
    w.run(ny(d, 9, 25, 10), ny(d, 9, 25, 40), step=10)
    assert decisions(w) == {}
    w.sim.known = known
    w.run(ny(d, 9, 25, 50), ny(d, 9, 26, 10), step=10)
    assert decisions(w)["EV111-AAA"][0] == "traded"


def test_a_locked_journal_does_not_end_the_loop(w):
    d = DAYS[1]
    w.buys.append(buy(ny(d, 8, 0)))
    w.engine()
    w.journal.db.execute("pragma busy_timeout=20")
    other = sqlite3.connect(w.path, isolation_level=None)
    other.execute("begin immediate")
    w.run(ny(d, 9, 25, 10), ny(d, 9, 25, 30), step=10)
    other.execute("rollback")
    w.run(ny(d, 9, 25, 40), ny(d, 9, 40), step=10)
    assert held(w)["AAA"]


def test_one_failing_volume_costs_only_its_own_trade(w):
    d = DAYS[1]
    w.recent_volume = lambda s, at: down() if s == "BBB" else 1e4
    w.buys += [buy(ny(d, 11, 0)), buy(ny(d, 11, 0), cik="0000000002", accn="b")]
    w.engine()
    w.run(ny(d, 11, 0), ny(d, 11, 14))
    assert decisions(w)["EV110-AAA"][0] == "traded" and decisions(w)["EV110-BBB"][0] == "missed"


def test_no_session_trade_on_an_old_quote(w):
    d, real = DAYS[1], w.latest
    w.latest = lambda symbols: {s: (p, at - timedelta(hours=4) if s == "AAA" else at)
                                for s, (p, at) in real(symbols).items()}  # fmt: skip
    w.buys.append(buy(ny(d, 11, 0)))
    w.engine()
    w.run(ny(d, 11, 0), ny(d, 11, 14))
    assert decisions(w)["EV110-AAA"][0] == "missed" and held(w) == {}


def test_a_halt_outlasts_another_ones_end(w):
    w.engine().halts["clock"] = "the clock is off"
    w.sim.held["BBB"] = 5
    w.run(ny(DAYS[1], 10, 0), ny(DAYS[1], 10, 1))
    assert "positions" in w.e.halted
    w.sim.held.clear()
    w.run(ny(DAYS[1], 10, 2), ny(DAYS[1], 10, 3))
    assert w.e.halted == "the clock is off"


def test_a_hedge_above_the_order_limit_goes_in_pieces(w, monkeypatch):
    monkeypatch.setattr(engine, "LIMITS", replace(LIMITS, etf_order=10_000.0))
    d = DAYS[1]
    w.buys.append(buy(ny(d, 8, 0)))
    w.engine()
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    assert held(w)["XLF"] == -250 and len([o for o in w.journal.orders(d) if o["symbol"] == "XLF"]) == 3
