"""Messages to the phone: few, whole, and nothing in them that is nobody's business."""

import json
from datetime import UTC, datetime, timedelta

import httpx
import pytest
from veyra_live import alerts as A


@pytest.fixture
def p(tmp_path, monkeypatch):
    """A phone with a clock of its own; ``p.got`` has what arrived, ``p.down`` makes the server fail."""
    t = [1000.0]

    def post(url, content, timeout, headers):
        assert url == "https://ntfy.sh/topic"
        if p.down:
            raise httpx.ConnectError("https://ntfy.sh/topic is down")
        p.got.append(content.decode())
        p.loud.append(headers.get("Priority") == "high")
        return httpx.Response(200, request=httpx.Request("POST", url))

    monkeypatch.setattr(A, "now", lambda: datetime(2026, 12, 28, 14, 0, tzinfo=UTC) + timedelta(seconds=t[0]))
    p = A.Phone(lambda: "topic", tmp_path, post, lambda: t[0], thread=False)
    p.got, p.loud, p.down, p.folder = [], [], False, tmp_path
    p.again = lambda: A.Phone(lambda: "topic", tmp_path, post, lambda: t[0], thread=False)  # another program

    def go(seconds, step=5):
        for _ in range(int(seconds / step)):
            t[0] += step
            p.pump()

    p.go = go
    return p


def test_many_of_one_kind_become_one(p):
    for s in "ABCDEFGHIJ":
        p.tell(f"order 20261228-0925{s}-open-{s}{s}-1 not placed: Rejected: no", False)
    p.go(120)
    (x,) = p.got
    assert x.startswith("10 messages like these") and x.count("\n") == A.FIRST


def test_a_critical_one_goes_at_once(p):
    p.tell("the program hangs: stopping it", True)
    p.pump()
    assert p.got == ["the program hangs: stopping it"]


def test_one_that_keeps_coming_comes_less_and_less_but_never_stops(p):
    for _ in range(120):  # an hour
        p.tell("positions differ in 7 names: no new trades at all", True)
        p.go(30)
    assert 8 <= len(p.got) <= 14 and "times" in p.got[-1]


def test_the_cap_stops_ordinary_messages_only(p):
    for i in range(A.MOST + 10):
        p.tell(f"{'x' * (i + 1)} went wrong", False)
    p.go(120)
    assert len(p.got) == A.MOST and "last ordinary message" in p.got[-1]
    p.tell("STILL HELD", True)
    p.pump()
    assert p.got[-1] == "STILL HELD"
    # another program of the same day goes on counting, the next day begins anew
    assert json.loads((p.folder / "count.json").read_text())["n"] > A.MOST
    p.go(86_400, step=3600)
    p.tell("something new", False)
    p.go(120)
    assert p.got[-1] == "something new"


def test_what_fails_is_sent_again(p, caplog):
    p.down = True
    p.tell("the program did not start", True)
    p.go(3600)
    assert not p.got and "ntfy.sh" not in caplog.text  # the topic is a secret
    p.down = False
    p.go(660)
    assert p.got == ["the program did not start\n(from 09:16)"]  # it may be over long since


def test_without_a_topic_nothing_happens(tmp_path):
    def missing():
        raise RuntimeError("NTFY_TOPIC is not set in .env")

    q = A.Phone(missing, tmp_path, lambda *a, **k: pytest.fail("sent"), thread=False)
    q.tell("anything", True)
    q.pump()
    q.finish(0)


def test_what_leaves_this_computer():
    x = A.public("positions differ (ours, broker's): {'AAA': (50, 0), 'BRK.B': (-1200, 0)}; no new trades in these")
    assert "AAA, BRK.B" in x and "50" not in x and "1200" not in x
    x = A.public('order x not placed: Rejected: HTTP 403 {"buying_power": "123456.78", "account": "PA3XYZ12345"}')
    assert "123456" not in x and "PA3" not in x
    for text, bad in (("AAA: $12,345.67 in one order", "12,345"), ("-$1,234 lost today", "1,234"),
                      ("AAA filled with 120 of 500 shares", "120"), ("AAA: 1,200 shares left", "1,200"),
                      ("account PA3XYZ12345 is blocked", "PA3XYZ")):  # fmt: skip
        assert bad not in A.public(text), text


def test_which_alerts_need_a_hand(monkeypatch):
    got = []
    monkeypatch.setattr(A, "_phone", type("", (), {"tell": lambda s, text, critical, loud=False: got.append(critical)})())
    for text in ("positions differ in 6 names: no new trades at all", "the clock is off by 3.0 s", "no norms for today (X)",
                 "the program ended with code 1: starting it again", "not get out", "orders failed: KeyError: 'x'",
                 "hedges failed: ValueError: y", "broker failed: BrokerError: GET /account: HTTP 401 no", "no order in AAA: KeyError: 'x'",
                 "shares that no trade of ours explains, nothing will sell them: {'AAA': 5}", "no price of XLK: X-1 is not hedged",
                 "the hedge in ['XLK'] is not what it should be for minutes: no new trades"):  # fmt: skip
        A.alert(text)
    A.alert("trades of the session wait")
    A.alert("broker failed: BrokerError: GET /account: ConnectTimeout")  # the next round asks again
    A.alert("ordinary words", critical=True)
    A.tell("done")
    assert got == [True] * 12 + [False, False, True, False]


def test_a_program_that_dies_again_and_again_does_not_flood_the_phone(p):
    """ntfy.sh takes 250 messages a day; the one that matters may be the next."""
    for _ in range(4 * 60 * 6):  # four hours, a new one every ten seconds
        q = p.again()
        q.tell("the program stops (run): KeyError: 'x'", True)
        q.finish()
        p.go(10)
    assert 25 <= len(p.got) <= 40
    p.go(2 * 3600)
    q = p.again()
    q.tell("the program stops (run): KeyError: 'x'", True)
    q.finish()
    assert len(p.got) <= 41 and "KeyError" in p.got[-1]


def test_a_moment_without_the_topic_loses_nothing(p):
    topic, p._topic = p._topic, lambda: (_ for _ in ()).throw(RuntimeError("NTFY_TOPIC is not set in .env"))
    p.tell("the program hangs: stopping it", True)
    p.go(20)
    assert not p.got
    p._topic = topic
    p.go(60)
    assert p.got == ["the program hangs: stopping it"]


def test_only_alerts_are_loud_and_all_are_written_down(p):
    p.tell("the clock is off", True, loud=True)
    p.tell("2026-12-28: done. Nothing left over.", True)
    p.pump()
    assert p.loud == [True, False]
    a, b = (p.folder / "alerts.log").read_text(encoding="utf8").splitlines()
    assert a.endswith("! the clock is off") and "Nothing left over" in b


def test_no_test_and_no_import_sends():
    assert A._phone is None
