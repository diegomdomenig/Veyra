"""Random trades over six sessions, with faults on purpose. What must hold at any time does not depend on the trades: our book
is the broker's, nothing is bought twice, every exit has left, and the hedge is what the shares held at night need."""

import random
from collections import Counter
from dataclasses import replace
from datetime import datetime, time, timedelta

import pytest
from veyra_live.broker import CLOSE, MARKET, OPEN, Rejected, Unknown, Unsent
from veyra_live.journal import share_out
from veyra_live.model import LAST_OPEN, Exit
from veyra_live.settings import ETFS, NY
from veyra_live.sim import Sim
from world import DAYS, PX, SESSIONS, World, ny, trade

HOURS = [((9, 24, 50), (9, 40)), ((9, 59, 50), (10, 4)), ((10, 29, 50), (10, 34)), ((10, 59, 50), (11, 4)), ((12, 49), (12, 52)),
         ((15, 37), (15, 51)), ((15, 54, 50), (16, 0)), ((16, 1), (16, 1, 20))]  # fmt: skip
WRITES = ("order", "decide", "heard", "do", "cross", "failed", "give_up", "hedge", "adopt", "took")


class Crash(BaseException):
    """The program ends at a write to the journal."""


class Broker(Sim):
    """Market orders fill after ``lag`` seconds; an order may be refused, or its answer lost, whether or not it arrived."""

    def arm(self, dice, refused=0.0, lost=0.0):
        self.dice, self.lag, self.refused, self.lost = dice, dice.choice([2, 9]), refused, lost

    def _trade(self):
        at = self._clock().astimezone(NY)
        young = {k: s for k, s in self.all.items() if not s.over and s.kind == MARKET
                 and (at - datetime.fromisoformat(s.submitted)).total_seconds() < self.lag}  # fmt: skip
        self.all = {k: s for k, s in self.all.items() if k not in young}
        super()._trade()
        shut = self._sessions[at.date()]
        gone = {MARKET: shut, OPEN: ny(at.date(), 9, 31), CLOSE: shut + timedelta(minutes=1)}
        for k, s in (self.all | young).items():
            self.all[k] = replace(s, status="expired") if not s.over and at >= gone[s.kind] else s
        self.held = {s: n for s, n in self.held.items() if n}

    def cancel(self, state):
        t = self._clock().astimezone(NY).time()
        if not (state.kind == OPEN and time(9, 28) <= t < time(9, 31) or state.kind == CLOSE and t >= time(15, 50)):
            super().cancel(state)

    def submit(self, order):
        x = self.dice.random()
        if x < self.refused:
            raise Rejected("no")
        if x < self.refused + self.lost:
            if self.dice.random() < 0.5:
                super().submit(order)
            raise self.dice.choice([Unknown, Unsent])("lost")
        return super().submit(order)


def random_trade(dice, i):
    entry, symbol, day = dice.choice(["open", "market", "close", "close"]), dice.choice(["AAA", "BBB"]), dice.choice(DAYS[1:4])
    exits, n = [], dice.choice([1, 1, 2])
    for k in range(n):
        days = dice.choice([1, 2] if entry == "close" else [0, 1, 2])
        exits.append(Exit(f"X{i}{k}", 1 / n, days, dice.choice([None, None, LAST_OPEN, 60] if days else [None, None, 200])))
    t = {"open": LAST_OPEN, "market": dice.choice([0, 30, 90, 368]), "close": 370}[entry]
    limit = PX[symbol] * dice.choice([0.99, 1.01]) if entry == "open" and dice.random() < 0.3 else None
    return trade(symbol, dice.choice([1, -1]), t, entry, tuple(exits), f"T{i}", day, dice.choice(["XLF", "XLK", ""]), limit=limit,
                 ratio=dice.choice([1.0, 1.0, 0.7, -0.3]))  # fmt: skip


def bought(journal):
    """Shares filled for each lot."""
    n = Counter()
    for o in journal._all("select * from orders where filled>0 and purpose in ('stock','cross')"):
        parts = journal._all("select lot, qty, side from parts join lots on lots.id=lot where order_id=? order by lot", o["id"])
        for p, filled in zip(parts, share_out(o["filled"], [p["qty"] for p in parts]), strict=True):
            n[p["lot"]] += filled * (p["side"] == o["side"])
    return n


CASES = {"calm": {}, "crashes": {"crash": 0.02}, "refused or lost": {"refused": 0.1, "lost": 0.1}, "events": {"event": 0.01},
         "real auctions": {"auctions": True, "crash": 0.02, "refused": 0.05}, "stray shares": {"stray": 0.01}}  # fmt: skip


@pytest.mark.parametrize("seed", range(3))
@pytest.mark.parametrize("case", CASES)
def test_random_days(monkeypatch, tmp_path, case, seed):
    how, dice = dict(CASES[case]), random.Random(seed)
    crash, event, stray = how.pop("crash", 0), how.pop("event", 0), how.pop("stray", 0)
    w = World(monkeypatch, tmp_path, how.pop("auctions", False))
    w.sim = Broker(w.px.__getitem__, SESSIONS, lambda: w.at, known=w.sim.known)
    w.sim.arm(dice, **how)
    w.trades = [random_trade(dice, i) for i in range(dice.randrange(2, 9))]

    def start(day):
        w.engine(day)

        def fragile(f):
            def g(*a, **k):  # after the close it is started again until it has read what became of its orders
                if (x := dice.random()) < crash and w.at.time() < time(16):
                    raise Crash
                got = f(*a, **k)
                if x > 1 - crash and w.at.time() < time(16):
                    raise Crash
                return got

            return g

        for name in WRITES if crash else ():
            setattr(w.journal, name, fragile(getattr(w.journal, name)))

    for day in DAYS[1:7]:
        w.at = ny(day, 9, 20)
        start(day)
        for a, b in HOURS:
            w.at = ny(day, *a)
            while w.at <= ny(day, *b):
                if time(9, 30) < w.at.time() < time(15, 40) and dice.random() < stray:
                    etf = dice.choice(["XLF", "XLK"])
                    w.sim.held[etf] = w.sim.held.get(etf, 0) + dice.choice([-3, -1, 1, 3])
                open_ = [x.id for x in w.journal.lots() if x.left]
                w.gone = {dice.choice(open_)} if open_ and dice.random() < event and w.at.time() < time(15, 50) else set()
                try:
                    w.step()
                except Crash:
                    while w.journal.db.in_transaction:
                        w.journal.db.execute("rollback")
                    start(day)
                w.at += timedelta(seconds=5)
        book, held, price, need = w.journal.book(), w.held, w.journal.hedges(), Counter()
        lots = [x for x in w.journal.lots() if x.left]
        for x in lots:
            if x.hedge:
                need[x.hedge] -= x.side * x.ratio * x.left * x.price / price.get(x.id, 100.0)
        assert {s: n for s, n in held.items() if s not in ETFS} == {s: n for s, n in book.items() if s not in ETFS}, day
        assert [x.id for x in lots if x.exit_session <= day] == []
        assert all(abs(held.get(s, 0) - need[s]) <= 1.6 for s in ("XLF", "XLK")), (day, held, need)
    assert w.held == w.journal.book() == {}
    n = bought(w.journal)
    assert all(n[r["id"]] <= r["want"] for r in w.journal._all("select id, want from lots"))
    assert not [x for x in w.said if " failed: " in x or "no order in" in x]
