"""What is wanted against what is there, for one stock: every case with small numbers, and random ones with large."""

import itertools
import random

import pytest

from veyra_live.plan import Want, plan


def firm(lot, qty, out=False, worth=1.0):
    return Want(lot, qty, out, None, worth)


def limit(lot, qty, worth=1.0, at=50.0):
    return Want(lot, qty, False, at, worth)


def legs(p):
    return [(g.qty, g.limit) for g in p.legs]


# ---- by hand


def test_nothing_wanted_nothing_done():
    p = plan([], 5, [3])
    assert not p.legs and not p.buys and not p.waits and not p.dropped
    assert not plan([firm("a", 0)], 5).legs


def test_one_side_is_one_order_whatever_it_is_for():
    p = plan([firm("a", 30), firm("b", 20, out=True, worth=5.0)], -20)  # b covers its short, a waits
    assert legs(p) == [(20, None)] and p.legs[0].parts == {"b": 20} and p.legs[0].out
    assert [(w.lot, w.qty) for w in p.waits] == [("a", 30)]
    p = plan([firm("a", 30), firm("b", 20, worth=5.0)], 0)
    assert legs(p) == [(50, None)] and p.legs[0].parts == {"a": 30, "b": 20}
    assert not p.legs[0].out and p.legs[0].worth == 6.0


@pytest.mark.parametrize(("buy", "sell", "net"), [(30, 20, 10), (20, 30, -10), (20, 20, 0)])
def test_opposite_wants_meet_inside(buy, sell, net):
    p = plan([firm("a", buy), firm("b", -sell)], 0)
    n = min(buy, sell)
    assert (p.buys, p.sells) == ({"a": n}, {"b": n}) and legs(p) == ([(net, None)] if net else []) and not p.waits


def test_what_leaves_changes_hands_first():
    p = plan([firm("in", 30), firm("out", 30, out=True), firm("s", -40)], 10)
    assert p.buys == {"out": 30, "in": 10} and p.sells == {"s": 40} and p.legs[0].parts == {"in": 20}


@pytest.mark.parametrize(("held", "way", "leg", "waits"), [
    (50, [], -50, -30),  # as far as zero
    (50, [-50], None, -80),  # zero is ordered, not reached
    (50, [-20], -30, -50),
    (100, [], -80, None),
    (-10, [], -80, None),  # it grows
    (0, [-10], -80, None),
    (50, [10], None, -80),  # refused while an order the other way is open
])  # fmt: skip
def test_through_zero_takes_two_orders(held, way, leg, waits):
    p = plan([firm("a", -80, out=True)], held, way)
    assert legs(p) == ([(leg, None)] if leg else []) and [w.qty for w in p.waits] == ([waits] if waits else [])


def test_limit_orders_stay_apart_and_the_best_one_decides_the_side():
    p = plan([limit("a", 30, 1.0, 49.0), limit("b", -20, 3.0), limit("c", -10, 2.0, 51.0)], 0)
    assert legs(p) == [(-20, 50.0), (-10, 51.0)] and [w.lot for w, _ in p.dropped] == ["a"]


@pytest.mark.parametrize(("wants", "held", "way"), [
    ([firm("m", -10), limit("a", 30)], 0, []),  # against an order of now
    ([firm("m", -80, out=True), limit("a", 30)], 50, [-50]),  # against one that still waits
    ([limit("a", 30)], 0, [-5]),  # against one on its way
    ([limit("a", 30)], -5, []),  # against what another trade holds
])  # fmt: skip
def test_a_limit_order_that_cannot_go_is_dropped(wants, held, way):
    p = plan(wants, held, way)
    assert [w.lot for w, _ in p.dropped] == ["a"] and all(g.limit is None for g in p.legs)


def test_a_limit_order_beside_one_that_nets_to_nothing():
    p = plan([firm("a", 20), firm("b", -20), limit("c", -7)], 0)
    assert legs(p) == [(-7, 50.0)] and p.buys == {"a": 20}


# ---- every case


def check(wants, held, way):
    """What must be true of any plan."""
    p, on = plan(wants, held, way), sum(way)
    case = (wants, held, way, p)
    by = {w.lot: w for w in wants}
    # a buy inside for every sale, of lots that want it, and no lot on both sides
    assert sum(p.buys.values()) == sum(p.sells.values()), case
    assert all(by[k].qty >= q > 0 and by[k].limit is None for k, q in p.buys.items()), case
    assert all(-by[k].qty >= q > 0 and by[k].limit is None for k, q in p.sells.items()), case
    # nothing is lost and nothing invented
    inside = p.buys | p.sells
    for w in wants:
        sent = sum(g.parts.get(w.lot, 0) for g in p.legs)
        waits = sum(abs(q.qty) for q in p.waits if q.lot == w.lot)
        gone = sum(q.lot == w.lot for q, _ in p.dropped)
        if w.limit is None:
            assert inside.get(w.lot, 0) + sent + waits == abs(w.qty) and not gone, case
        else:
            assert (sent, gone) in ((abs(w.qty), 0), (0, 1)) and not waits, case
    assert all((q.qty > 0) == (by[q.lot].qty > 0) for q in p.waits), case
    # what Alpaca takes: one side at a time, and never more than is there on the way to zero
    assert len({g.qty > 0 for g in p.legs} | {q > 0 for q in way}) <= 1, case
    for g in p.legs:
        assert sum(g.parts.values()) == abs(g.qty) > 0, case
        assert all((by[k].qty > 0) == (g.qty > 0) and by[k].limit == g.limit for k in g.parts), case
        assert g.out == any(by[k].out for k in g.parts), case
    total = on + sum(g.qty for g in p.legs)
    if held * total < 0 and p.legs:
        assert abs(total) <= abs(held), case
    assert sum(g.limit is None for g in p.legs) <= 1, case
    # who leaves comes before who enters
    for g in p.legs:
        if any(not by[k].out for k in g.parts) and g.limit is None:
            assert not any(q.out for q in p.waits), case
    # and something happens whenever it can
    net = sum(w.qty for w in wants if w.limit is None)
    if net and not way:
        assert any(g.limit is None for g in p.legs), case
    return p


KINDS = [(q, out, lim) for q in (-3, -1, 1, 2) for out, lim in ((True, None), (False, None), (False, 9.0))]


@pytest.mark.parametrize("held", [-3, -1, 0, 1, 2])
def test_every_case_of_up_to_three_lots(held):
    ways = [w for w in ([], [1], [-1], [2], [-1, -2]) if held * sum(w) >= 0 or abs(sum(w)) <= abs(held)]
    for n in (1, 2, 3):
        for ks in itertools.combinations_with_replacement(KINDS, n):
            wants = [Want(f"l{i}", q, out, lim, i) for i, (q, out, lim) in enumerate(ks)]
            for way in ways:
                check(wants, held, way)


@pytest.mark.parametrize("seed", range(6))
def test_plan_after_plan_everything_wanted_is_done(seed):
    """When each order fills, a few plans in a row bring the position to where the trades want it."""
    rng = random.Random(seed)
    for _ in range(1500):
        held = rng.choice([0, rng.randrange(-500, 500)])
        wants = [firm(f"l{i}", rng.randrange(-400, 400) or 7, rng.random() < 0.5, rng.random()) for i in range(rng.randrange(1, 7))]
        goal, got, at = held + sum(w.qty for w in wants), {w.lot: 0 for w in wants}, held
        for _ in range(3):
            left = [firm(w.lot, w.qty - got[w.lot], w.out) for w in wants if w.qty != got[w.lot]]
            p = check(left, at, [])
            for k, q in p.buys.items():
                got[k] += q
            for k, q in p.sells.items():
                got[k] -= q
            for g in p.legs:
                at += g.qty
                for k, q in g.parts.items():
                    got[k] += q if g.qty > 0 else -q
        assert at == goal and got == {w.lot: w.qty for w in wants}
