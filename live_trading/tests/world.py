"""A small market for the tests of the engine: feed, rules, prices, broker and clock in one, with a clock that the test moves."""

import sys
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import engine, guard, model, outbox, settings, sim  # noqa: E402
from veyra_live.broker import CLOSE, MARKET, Asset, Order  # noqa: E402
from veyra_live.engine import Engine, Found  # noqa: E402
from veyra_live.guard import Guard  # noqa: E402
from veyra_live.journal import Journal  # noqa: E402
from veyra_live.model import LAST_OPEN, Decision, Exit, Norm  # noqa: E402
from veyra_live.outbox import Outbox  # noqa: E402
from veyra_live.settings import ETFS, LIMITS, NY, SIZING  # noqa: E402
from veyra_live.sim import Sim  # noqa: E402

DAYS = [date(2021, 3, d) for d in (1, 2, 3, 4, 5, 8, 9, 10)]
SESSIONS = {d: datetime(d.year, d.month, d.day, 16, tzinfo=NY) for d in DAYS}
D = DAYS[1]
PX = {"AAA": 50.0, "BBB": 20.0, "CCC": 10.0, "DDD": 125.0, **{e: 100.0 for e in ETFS}}
CLOSE_TODAY = (Exit("X", 1.0, 0),)


def norm(symbol, sector="XLF", **kw):
    return Norm(symbol, symbol, symbol, "", symbol not in ETFS, 900, PX[symbol], 0.0, sector, 1.0, 1.0, 0.02, 0.01, 5e7,
                False, open_vol20=1e6, **kw)  # fmt: skip


NORMS = {s: norm(s) for s in PX}


def ny(d, h, m, s=0):
    return datetime(d.year, d.month, d.day, h, m, s, tzinfo=NY)


def trade(symbol="AAA", side=1, t=LAST_OPEN, entry="open", exits=CLOSE_TODAY, name="T", session=D, hedge="XLF", **kw):
    return Decision(name, symbol, symbol, session, side, t, entry, hedge, exits, kw.pop("inputs", {"edge": 20.0}), **kw)


def capped(*a, **kw):
    """An order as the engine sends them, never without a limit: here one that any price of the test is within."""
    o = Order(*a, **kw)
    return replace(o, limit=o.price * (1 + 0.9 * o.side)) if o.limit is None and o.price > 0 else o


class World:
    def __init__(self, monkeypatch, tmp_path, auctions=False):
        """``auctions``: what leaves at the close, and its hedge, goes through the auction, as for real money. Without it the times are
        those of the paper account: stocks at limits from 15:50, ETFs at 15:57. :meth:`auction` sends the stocks there all the same."""
        self._times = lambda **kw: [monkeypatch.setattr(m, "TIMES", replace(m.TIMES, **kw)) for m in (engine, sim)]
        self._times(hedges_close=None if auctions else settings.Times.hedges_close)
        self.hedge_kind = CLOSE if auctions else MARKET
        self.auction() if auctions else self._times(exits_auction=False)
        self.exit_kind = self.hedge_kind
        self.at, self.trades, self.said, self.waits = ny(D, 9, 0), [], [], {}
        self.openings: dict[str, float] = {}  # first prices of the session, where they are not the price of now
        self.known_from: dict[str, datetime] = {}  # when the rules see a decision, if not at once
        self.gone: set[str] = set()  # lots whose exit event came
        self.weight: dict[str, float] = {}
        self.vol = 1e6
        monkeypatch.setattr(model, "now", lambda: self.at.astimezone(UTC))
        monkeypatch.setattr(guard, "now", lambda: self.at.astimezone(UTC))
        monkeypatch.setattr(guard, "AGAIN", 0.0)
        monkeypatch.setattr(guard, "MONEY_OLD", 0.0)
        monkeypatch.setattr(outbox, "AGAIN", 0.0)
        for m in (guard, engine):
            monkeypatch.setattr(m, "KILL", tmp_path / "KILL")
        self.path, self.px = tmp_path / "j.sqlite", dict(PX)
        self.sim = Sim(self.px.__getitem__, SESSIONS, lambda: self.at, known={s: Asset(s, True, True) for s in PX})
        self.journal, self.sizing, self.limits = Journal(self.path), SIZING, LIMITS

    def auction(self):
        """What leaves at the close goes into the auction: for the tests that are about its orders."""
        self._times(exits_auction=True)
        self.exit_kind = CLOSE

    # ---- the rules
    def _found(self, entry):
        ds = [d for d in self.trades if d.entry == entry and d.session == self.e.session
              and self.known_from.get(d.id, self.at) <= self.at]  # fmt: skip
        return Found(ds, dict(self.waits), {d.symbol: self.px[d.symbol] for d in ds}, {d.symbol: self.vol for d in ds})

    def opening(self, at):
        x = self._found("open")
        x.later = [d for d in self._found("market").trades if d.t < 0]
        return x

    def session(self, at):
        x = self._found("market")
        t = (at - ny(at.date(), 9, 30)).total_seconds() / 60
        x.trades = [d for d in x.trades if d.t <= t]
        return x

    def closing(self, at):
        return self._found("close")

    def leaving(self, lots, at):
        return {x.id for x in lots if x.id in self.gone}

    def missed(self, at):
        return []

    # ---- prices
    def latest(self, symbols):
        return {s: (self.px[s], self.at) for s in symbols}

    def opened(self, symbol):
        return self.openings.get(symbol, self.px[symbol])

    # ---- the program
    def engine(self, session=D, broker=None, **kw):
        """A fresh start of the program: only the journal file and the broker survive."""
        self.journal.db.close()
        self.journal = Journal(self.path)
        self.journal.db.execute("pragma synchronous=off")  # no power cuts here
        g = Guard(broker or self.sim, self.limits)
        self.e = Engine(g, self.journal, self, self, NORMS, session, SESSIONS, self.said.append, self.sizing, self.limits,
                        outbox=Outbox(g, threads=0), **kw)  # fmt: skip
        return self.e

    def step(self):
        self.e.step(self.at)
        self.e.out.pump()

    def run(self, a, b, step=20, restart=False):
        self.at = a
        while self.at <= b:
            if restart:
                self.engine(self.e.session)
            self.step()
            self.at += timedelta(seconds=step)

    def day(self, session=D, **kw):
        """A whole session."""
        self.at = ny(session, 9, 20)
        self.engine(session)
        self.run(ny(session, 9, 20), ny(session, 9, 50), **kw)
        self.run(ny(session, 15, 38), ny(session, 16, 5), **kw)

    @property
    def held(self):
        return {s: p.qty for s, p in self.sim.positions().items()}

    def decisions(self):
        return {r["id"].split("-", 1)[1]: (r["status"], r["why"]) for r in self.journal._all("select * from decisions")}


__all__ = ["CLOSE_TODAY", "D", "DAYS", "NORMS", "PX", "SESSIONS", "World", "ny", "replace", "trade"]
