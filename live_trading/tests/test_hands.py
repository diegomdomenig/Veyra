"""What the owner does by hand: the kill switch taken off, our book brought in line with the broker, a look at both."""

from datetime import UTC
from types import SimpleNamespace

import pytest
from veyra_live import guard, hands, run
from veyra_live.model import Exit
from world import DAYS, World, ny, trade


@pytest.fixture
def w(monkeypatch, tmp_path):
    """The day after AAA was bought for one night more."""
    w = World(monkeypatch, tmp_path)
    monkeypatch.setattr(hands, "Alpaca", lambda: w.sim)
    monkeypatch.setattr(hands, "journal", lambda shadow: w.journal)
    monkeypatch.setattr(hands, "now", lambda: w.at.astimezone(UTC))
    monkeypatch.setattr(hands, "KILL", guard.KILL)
    w.trades = [trade(exits=(Exit("X", 1.0, 2),))]
    w.day()
    assert w.held == w.journal.book() == {"AAA": 50, "XLF": -25}
    w.at = ny(DAYS[2], 8, 0)
    return w


def test_release(w):
    guard.block()
    hands.release()
    assert not guard.KILL.exists() and not w.sim.halted


def test_release_waits_for_adopt_and_adopt_takes_over_less_but_never_more(w, capsys):
    guard.block()
    w.sim.held["AAA"] = 40
    w.sim.held["DDD"] = 5
    with pytest.raises(SystemExit, match="not released"):
        hands.release()
    assert guard.KILL.exists()
    hands.adopt()
    assert w.journal.book() == {"AAA": 40, "XLF": -25} and [x.left for x in w.journal.lots()] == [40]
    assert "DDD" in capsys.readouterr().out.split("closed by hand:")[1]
    with pytest.raises(SystemExit, match="DDD"):
        hands.release()
    del w.sim.held["DDD"]
    hands.release()
    assert not guard.KILL.exists()


def test_status_without_a_time_server(w, monkeypatch, capsys):
    monkeypatch.setattr(hands.timing, "offset", lambda: 1 / 0)
    hands.status()
    out = capsys.readouterr().out
    assert "clock offset unknown" in out and "'AAA': 50" in out


def test_splits_of_what_we_hold_only(w, monkeypatch):
    rows = [{"ticker": t, "execution_date": f"{DAYS[2]}", "split_to": n, "split_from": 1} for t, n in (("AAA", 4), ("ZZZ", 2))]
    monkeypatch.setattr(run.prices, "pages", lambda path, params: rows)
    assert run.splits(w.journal, SimpleNamespace(ticker={}), DAYS[2]) == [(DAYS[2], "AAA", 4.0)]
