"""The one-share tests must not run beside the strategy."""

import os

import pytest
from veyra_live import hands, probe
from veyra_live.broker import MARKET, Order
from veyra_live.journal import STOCK
from world import D


@pytest.fixture
def paper(monkeypatch, tmp_path):
    for m in (hands, probe):
        monkeypatch.setattr(m, "LIVE", tmp_path)
    (tmp_path / "paper").mkdir()
    return tmp_path / "paper"


def test_the_account_is_free_until_the_strategy_uses_it(paper):
    assert probe.free()
    (sign := paper / "heartbeat").touch()
    assert not probe.free()  # it runs
    os.utime(sign, (1.0, 1.0))
    assert probe.free()
    hands.journal(False).order(Order("a", "AAA", 1, 5, MARKET, 10.0), D, STOCK, {})
    assert not probe.free()  # it has orders open
