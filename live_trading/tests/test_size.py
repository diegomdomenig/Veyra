"""Dollars by trade: the unit, the weight, and what happens when a stock or the capital is full."""

import math
import random

import pytest

from veyra_live.settings import Sizing
from veyra_live.size import Ask, shared, wanted

S = Sizing(100_000.0)


@pytest.mark.parametrize(("sigma", "usd"), [(0.02, 2500), (0.01, 2500), (0.04, 1250), (0.10, 500), (1.0, 500),
                                            (math.nan, 2500 * 2 / 3), (0.0, 2500 * 2 / 3), (-1.0, 2500 * 2 / 3)])  # fmt: skip
def test_a_wild_stock_gets_less_and_an_unknown_one_the_usual(sigma, usd):
    assert wanted(S, sigma, 1.0, 1.0) == pytest.approx(usd)


def test_weight_and_share_and_never_more_than_the_unit():
    assert wanted(S, 0.02, 0.5, 2.0) == 2500 and wanted(S, 0.02, 1.0, 2.0) == 2500  # EV110 with weight 2: each half a unit
    assert wanted(S, 0.10, 1.0, 0.5) == 250  # the floor comes before the weight
    assert wanted(S, 0.02, 1.0, 0.0) == 0


def test_all_scales_with_the_capital():
    big = Sizing(1e6)
    for v in (0.01, 0.03, 0.2):
        assert wanted(big, v, 0.5, 1.3) == pytest.approx(10 * wanted(S, v, 0.5, 1.3))
    assert (big.unit, big.least, big.name) == (25_000, 5_000, 50_000)


def test_first_the_stock_is_cut_and_then_all_alike():
    asks = [Ask("a", "A", 1, 3000), Ask("b", "A", 1, 1000), Ask("c", "A", -1, 1000), Ask("d", "B", 1, 1000)]
    got = shared(asks, {("A", 1): 3000.0}, 1e9, 5000)
    assert got == {"a": 1500, "b": 500, "c": 1000, "d": 1000}  # the other side of A has room of its own
    assert shared(asks, {("A", 1): 3000.0}, 2000, 5000) == {"a": 750, "b": 250, "c": 500, "d": 500}


def test_orders_that_will_not_all_fill_count_for_less():
    asks = [Ask("a", "A", 1, 1000, 0.8), Ask("b", "B", 1, 1000)]
    assert shared(asks, {}, 1800, 5000) == {"a": 1000, "b": 1000}
    assert shared(asks, {}, 900, 5000) == {"a": 500, "b": 500}


@pytest.mark.parametrize("room", [0.0, -5.0])
def test_without_room_nobody_gets_anything(room):
    assert set(shared([Ask("a", "A", 1, 1000), Ask("b", "B", 1, 0)], {}, room, 5000).values()) == {0.0}


def test_nothing_asked_and_zeros_are_no_error():
    assert shared([], {}, 100, 100) == {}
    assert shared([Ask("a", "A", 1, 0.0)], {}, 100, 100) == {"a": 0.0}


def test_any_mixture_stays_in_its_limits():
    rng = random.Random(1)
    for _ in range(3000):
        asks = [Ask(f"l{i}", rng.choice("ABC"), rng.choice([1, -1]), rng.uniform(0, 3000), rng.choice([1.0, 0.8]))
                for i in range(rng.randrange(1, 12))]  # fmt: skip
        held = {(s, d): rng.uniform(0, 7000) for s in "ABC" for d in (1, -1) if rng.random() < 0.5}
        room = rng.uniform(-1000, 30_000)
        got = shared(asks, held, room, 5000)
        assert all(0 <= got[a.lot] <= a.dollars + 1e-6 for a in asks)
        assert sum(got[a.lot] * a.counts for a in asks) <= max(room, 0) + 1e-6
        by: dict = {}
        for a in asks:
            by.setdefault((a.symbol, a.side), []).append(a)
        cuts = set()
        for k, group in by.items():
            assert sum(got[a.lot] for a in group) <= max(5000 - held.get(k, 0), 0) + 1e-6
            shares = {round(got[a.lot] / a.dollars, 9) for a in group if a.dollars}
            assert len(shares) <= 1  # alike within a stock
            if sum(a.dollars for a in group) <= 5000 - held.get(k, 0):
                cuts |= shares
        assert len(cuts) <= 1  # and alike between stocks that had room
