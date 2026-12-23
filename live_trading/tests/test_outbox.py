"""The sender: what goes first, what waits, and that no order is lost or sent twice, whatever the broker does."""

import random
import threading
import time
from collections import Counter
from datetime import UTC, datetime, timedelta

import pytest

from veyra_live import model, outbox
from veyra_live.broker import Order, Rejected, State, Unknown, Unsent
from veyra_live.outbox import AT_ONCE, ENTRY, EXIT, HEDGE, Outbox, TooLate

NOW = datetime(2021, 3, 2, 14, 25, 10, tzinfo=UTC)


class Broker:
    """Takes every order after ``secs``; ``errors``: what it answers instead, one after the other."""

    def __init__(self, secs=0.0, errors=()):
        self.secs, self.errors, self.ids, self.used, self.at_once, self.most = secs, list(errors), [], 0, 0, 0
        self.lock = threading.Lock()

    def submit(self, o):
        with self.lock:
            self.ids.append(o.id)
            self.used += 1
            self.at_once += 1
            self.most = max(self.most, self.at_once)
            e = self.errors.pop(0) if self.errors else None
        time.sleep(self.secs)
        with self.lock:
            self.at_once -= 1
        if e:
            raise e
        return State(o.id, o.symbol, o.side, o.qty, o.kind, "accepted")


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    at = [NOW]
    monkeypatch.setattr(model, "now", lambda: at[0])
    monkeypatch.setattr(outbox, "AGAIN", 0.0)
    return at


def order(k, symbol="AAA"):
    return Order(str(k), symbol, 1, 5, "open", 10.0)


def until(f, secs=10.0):
    """Waits until ``f`` is true."""
    end = time.monotonic() + secs
    while not f():
        assert time.monotonic() < end, "it took too long"
        time.sleep(0.005)


# ---- without threads


def test_exits_then_hedges_then_entries_by_what_they_are_worth():
    b = Broker()
    x = Outbox(b, threads=0)
    for k, what, worth in (("e1", ENTRY, 1.0), ("e9", ENTRY, 9.0), ("h", HEDGE, 0.0), ("e9b", ENTRY, 9.0), ("x", EXIT, 0.0)):
        x.put(order(k), what, worth)
    x.pump()
    assert b.ids == ["x", "h", "e9", "e9b", "e1"] and [r.order.id for r in x.results()] == b.ids
    assert len(x) == 0 and x.results() == []


def test_some_requests_are_kept_for_what_cannot_wait():
    b = Broker()
    x = Outbox(b, requests=10, keep=4, threads=0)
    for i in range(9):
        x.put(order(f"e{i}"), ENTRY, -i)
    x.pump()
    assert b.ids == [f"e{i}" for i in range(6)] and len(x) == 3
    x.put(order("late"), ENTRY, -99.0, urgent=True)
    x.put(order("h"), HEDGE)
    x.put(order("x"), EXIT)
    x.pump()
    assert b.ids[6:] == ["x", "h", "late"]  # past the entries that are worth more, for these must wait
    b.used = 10
    x.put(order("x2"), EXIT)
    x.pump()
    assert b.ids[9:] == []  # all are used up: Alpaca would refuse it
    b.used = 0
    x.pump()
    assert b.ids[9:] == ["x2", "e6", "e7", "e8"]


def test_what_is_too_late_is_not_sent_even_behind_others(clock):
    b = Broker()
    x = Outbox(b, threads=0)
    x.put(order("a"), ENTRY, 1.0, NOW + timedelta(seconds=5))
    x.put(order("b"), ENTRY, 2.0, NOW + timedelta(seconds=60))
    clock[0] += timedelta(seconds=6)
    b.used = 10**6  # and nothing may be sent
    x.pump()
    (r,) = x.results()
    assert r.order.id == "a" and isinstance(r.said, TooLate) and b.ids == [] and "b" in x and "a" not in x


def test_what_did_not_arrive_is_sent_again_until_its_time_is_over(clock):
    b = Broker(errors=[Unsent("429")] * 5)
    x = Outbox(b, threads=0)
    x.put(order("a"), ENTRY, 1.0, NOW + timedelta(seconds=5))
    x.pump()
    x.pump()
    assert b.ids == ["a", "a"] and x.results() == [] and "a" in x
    clock[0] += timedelta(seconds=6)
    x.pump()
    (r,) = x.results()
    assert isinstance(r.said, TooLate) and len(b.ids) == 2


def test_it_waits_a_moment_before_it_sends_again(monkeypatch):
    monkeypatch.setattr(outbox, "AGAIN", 60.0)
    b = Broker(errors=[Unsent("429")])
    x = Outbox(b, threads=0)
    x.put(order("a"), ENTRY, 9.0, NOW + timedelta(seconds=60))
    x.put(order("b"), ENTRY, 1.0, NOW + timedelta(seconds=60))
    x.pump()
    x.pump()
    assert b.ids == ["a", "b"] and "a" in x  # and it holds up nobody


@pytest.mark.parametrize("error", [Rejected("no"), Unknown("no answer"), KeyError("odd")])
def test_any_other_answer_ends_the_matter_here(error):
    """An order of which nothing is known may have arrived: only the loop, which can look, may send it again."""
    b = Broker(errors=[error])
    x = Outbox(b, threads=0)
    x.put(order("a"), EXIT, 0.0, NOW + timedelta(seconds=60))
    x.pump()
    x.pump()
    (r,) = x.results()
    assert r.said is error and b.ids == ["a"]


def test_taking_back():
    b = Broker(errors=[Unsent("429")])
    x = Outbox(b, threads=0)
    x.put(order("a"), ENTRY, 0.0, NOW + timedelta(seconds=60))
    assert x.take_back("a") and not x.take_back("a") and "a" not in x
    x.put(order("b"), ENTRY, 0.0, NOW + timedelta(seconds=60))
    x.pump()
    assert x.take_back("b")  # it had not arrived
    x.pump()
    assert b.ids == ["b"] and x.results() == []


# ---- with threads


@pytest.fixture
def running():
    boxes = []

    def make(b, **kw):
        boxes.append(Outbox(b, **kw))
        return boxes[-1]

    yield make
    for x in boxes:
        x.close()


def test_a_slow_broker_gets_several_at_a_time_and_putting_never_waits(running):
    b = Broker(0.05)
    x = running(b)
    t = time.monotonic()
    for i in range(40):
        x.put(order(i))
    assert time.monotonic() - t < 0.1
    until(lambda: len(x) == 0)
    assert time.monotonic() - t < 1.0 and 1 < b.most <= AT_ONCE  # one after the other it would be two seconds
    assert Counter(b.ids) == {str(i): 1 for i in range(40)} == Counter(r.order.id for r in x.results())


def test_an_exit_overtakes_the_queue(running):
    b = Broker(0.05)
    x = running(b, threads=2)
    for i in range(12):
        x.put(order(i))
    time.sleep(0.02)
    x.put(order("exit"), EXIT)
    until(lambda: len(x) == 0)
    assert b.ids.index("exit") <= 4


def test_what_is_being_sent_cannot_be_taken_back_and_is_still_known(running):
    b = Broker(0.1)
    x = running(b, threads=1)
    x.put(order("a"))
    x.put(order("b"))
    until(lambda: b.ids == ["a"])
    assert not x.take_back("a") and "a" in x and x.take_back("b") and "b" not in x
    until(lambda: len(x) == 0)
    assert "a" in x  # nobody has read its answer yet
    assert [r.order.id for r in x.results()] == ["a"] and "a" not in x and b.ids == ["a"]


def test_the_budget_holds_with_many_threads(running):
    b = Broker(0.01)
    x = running(b, requests=30, keep=10)
    for i in range(100):
        x.put(order(i))
    until(lambda: b.used >= 20)
    time.sleep(0.3)
    assert b.used <= 20
    for i in range(100):
        x.put(order(f"x{i}"), EXIT)
    until(lambda: b.used >= 30)
    time.sleep(0.3)
    assert b.used <= 30


def test_after_the_end_nothing_is_sent(running):
    b = Broker(0.05)
    x = running(b, threads=2)
    for i in range(10):
        x.put(order(i))
    until(lambda: b.ids)
    x.close()
    time.sleep(0.2)
    n = len(b.ids)
    x.put(order("z"))
    time.sleep(0.3)
    assert len(b.ids) == n <= 4


@pytest.mark.parametrize("seed", range(4))
def test_no_id_is_lost_and_none_sent_twice(running, seed, clock):
    """Orders come and are taken back from the loop's thread while a bad broker answers in others."""
    rng, arrived, lost = random.Random(seed), Counter(), threading.Lock()

    class Bad:
        used = 0

        def submit(self, o):
            time.sleep(rng.random() / 200)
            r = rng.random()
            if r < 0.3:
                raise Unsent("429")
            with lost:
                arrived[o.id] += 1
            if r < 0.4:
                raise Unknown("no answer")
            return State(o.id, o.symbol, o.side, o.qty, o.kind, "accepted")

    x, back, heard = running(Bad()), set(), Counter()
    ids = [str(i) for i in range(250)]
    for i in ids:
        x.put(order(i), rng.choice([EXIT, HEDGE, ENTRY]), rng.random(), NOW + timedelta(seconds=60))
        if rng.random() < 0.3 and x.take_back(k := rng.choice(ids)):
            back.add(k)
        heard.update(r.order.id for r in x.results())
        time.sleep(rng.random() / 1000)
    until(lambda: len(x) == 0)
    heard.update(r.order.id for r in x.results())
    assert set(heard) | back == set(ids) and not set(heard) & back and set(heard.values()) == {1}
    assert all(n == 1 for n in arrived.values()) and not set(arrived) & back and set(arrived) == set(heard)
