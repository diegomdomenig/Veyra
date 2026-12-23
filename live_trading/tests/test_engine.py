"""The loop against the simulated broker, with a clock that the tests move."""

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
                1.0, 0.02, 0.01, 5e7, False, **kw)  # fmt: skip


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

    def open_volume(self, symbol):
        return 1e6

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
    assert held(w) == {} and any("stale" in x for x in w.said) and any("too late" in x for x in w.said)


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
    w.run(ny(d, 9, 20), ny(d, 9, 40))
    assert held(w) == {"AAA": 301, "XLF": -150}
    w.run(ny(d, 15, 39), ny(d, 16, 5))
    assert held(w) == {}
