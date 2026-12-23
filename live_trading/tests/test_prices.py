"""Prices: the bar that counts as the last pre-market price, stale data, opening auctions."""

import math
import sys
from datetime import UTC, date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import httpx
import pytest
from veyra_live import prices as P

DAY = date(2021, 6, 15)  # New York is UTC-4


def ms(h, m):
    return int(datetime(2021, 6, 15, h + 4, m, tzinfo=UTC).timestamp() * 1000)


@pytest.fixture
def api(monkeypatch):
    """Answers by path; an exception is raised. Records what was asked."""
    answers, asked = {}, []

    def get(path, params=None, tries=3):
        asked.append((path, params))
        a = next(v for k, v in answers.items() if k in path)
        a = a(params) if callable(a) else a
        if isinstance(a, Exception):
            raise a
        return a

    monkeypatch.setattr(P, "get", get)
    monkeypatch.setattr(P, "TRADES", Path("nowhere"))
    P._venue.cache_clear()
    return answers, asked


def test_premarket_last_uses_the_bar_that_ends_by_0925(api):
    answers, asked = api
    answers["/AAA/"] = {"results": [{"t": ms(9, 24), "c": 10.5}]}
    answers["/BBB/"] = {"results": []}
    answers["/CCC/"] = ConnectionError("down")
    got = P.premarket_last(["AAA", "BBB", "CCC"], DAY)
    assert got["AAA"] == P.Price(10.5, datetime(2021, 6, 15, 13, 25, tzinfo=UTC))
    assert math.isnan(got["BBB"].price) and got["BBB"].at is None  # no trade
    assert "CCC" not in got  # not the same as no trade
    path, params = next(a for a in asked if "/AAA/" in a[0])
    assert path.endswith(f"/{ms(4, 0)}/{ms(9, 25) - 1}") and params["adjusted"] == "false"


def test_latest_takes_the_mid_and_falls_back_to_the_minute_bar(api):
    t = ms(10, 0)
    quote = {"p": 99.9, "P": 100.1, "t": t * 10**6}
    bar = {"c": 98.0, "t": t}
    api[0]["/v3/quotes/"] = {"results": []}
    api[0]["snapshot"] = {"tickers": [
        {"ticker": "A", "lastQuote": quote, "min": bar},
        {"ticker": "B", "lastQuote": {**quote, "P": 120.0}, "min": bar},  # too wide
        {"ticker": "C", "lastQuote": {}, "min": {"t": 0, "c": 0}},  # nothing usable
    ]}  # fmt: skip
    got = P.latest(["A", "B", "C", "D"])
    assert set(got) == {"A", "B"}
    assert got["A"].price == pytest.approx(100.0) and got["A"].source == "quote"
    assert got["A"].at == datetime(2021, 6, 15, 14, 0, tzinfo=UTC)
    assert (got["B"].price, got["B"].source) == (98.0, "minute")
    assert got["B"].at == datetime(2021, 6, 15, 14, 1, tzinfo=UTC)  # the bar's end
    assert P.latest([]) == {}


def test_latest_asks_for_the_quote_itself_when_the_snapshot_is_empty(api):
    t = ms(10, 0) * 10**6
    api[0]["snapshot"] = {"tickers": [{"ticker": "A", "lastQuote": {"p": 0, "P": 0, "t": 0}, "min": {"t": 0, "c": 0}}]}
    api[0]["/v3/quotes/A"] = {"results": [{"bid_price": 9.99, "ask_price": 10.01, "sip_timestamp": t}]}
    api[0]["/v3/quotes/B"] = ConnectionError("down")
    got = P.latest(["A", "B"])
    assert set(got) == {"A"} and got["A"].price == pytest.approx(10.0)
    assert got["A"].at == datetime(2021, 6, 15, 14, 0, tzinfo=UTC)


def test_minute_volume_is_half_open(api):
    api[0]["/A/"] = {"results": [{"t": ms(10, 0), "v": 5}, {"t": ms(10, 1), "v": 7}]}
    a = datetime(2021, 6, 15, 14, 0, tzinfo=UTC)
    assert P.minute_volume("A", a, a.replace(minute=1)) == {a: 5.0}


def trade(exchange, codes, size, minute=30, price=10.0):
    return {"exchange": exchange, "conditions": codes, "size": size, "price": price,
            "sip_timestamp": ms(9, minute) * 10**6}  # fmt: skip


def test_opening_is_the_listing_exchanges_print(api):
    answers, _ = api
    answers["/v3/reference/tickers/A"] = {"results": {"primary_exchange": "XNYS"}}
    answers["/v3/trades/A"] = {"results": [
        trade(11, [17], 100), trade(12, [16], 5), trade(10, [16], 900), trade(10, [17], 900, price=11.0),
    ]}  # fmt: skip
    o = P._opening("A", DAY, P._venue("A"))
    assert (o.price, o.shares) == (11.0, 900.0)
    # without a print, the listing exchange's official record; nothing of its own: NaN
    answers["/v3/trades/A"] = {"results": [trade(11, [17], 100), trade(10, [16], 40)]}
    assert P._opening("A", DAY, 10).shares == 40
    answers["/v3/trades/A"] = {"results": [trade(11, [17], 100)]}
    assert math.isnan(P._opening("A", DAY, 10).shares)


def test_a_late_opening_is_found_on_a_later_page(api):
    answers, asked = api
    first = [trade(11, [], 1) for _ in range(999)] + [trade(11, [], 1, minute=31)]
    answers["/v3/trades/A"] = lambda p: {
        "results": first if p["limit"] == 1000 else [first[-1], trade(10, [17], 700, minute=40)]
    }
    assert P._opening("A", DAY, 10).shares == 700
    assert asked[1][1]["timestamp.gte"] == ms(9, 31) * 10**6


def test_open_volumes_are_kept_and_gaps_left_out(api, tmp_path, monkeypatch):
    answers, asked = api
    monkeypatch.setattr(P, "OPENS", tmp_path)
    answers["/v3/reference/tickers/A"] = {"results": {"primary_exchange": "XNYS"}}
    answers["/v3/trades/A"] = lambda p: {
        "results": [trade(10, [17], 700)] if p["timestamp.gte"] < ms(12, 0) * 10**6 else []
    }
    days = [DAY, date(2021, 6, 16)]
    assert P.open_volumes("A", days) == {DAY: 700.0}
    n = len(asked)
    assert P.open_volumes("A", days) == {DAY: 700.0} and len(asked) == n  # both from the cache


def test_get_retries_and_never_shows_the_key(monkeypatch):
    calls = []

    def answer(request):
        calls.append(request)
        return httpx.Response(503 if len(calls) < 3 else 200, json={"ok": 1})

    client = httpx.Client(transport=httpx.MockTransport(answer), base_url="https://x.test",
                          headers={"Authorization": "Bearer KEY"})  # fmt: skip
    monkeypatch.setattr(P, "_client", lambda: client)
    monkeypatch.setattr(P.time, "sleep", lambda s: None)
    assert P.get("/a") == {"ok": 1} and len(calls) == 3
    calls.clear()
    with pytest.raises(ConnectionError) as e:
        P.get("/a", tries=2)
    assert "KEY" not in str(e.value) and "503" in str(e.value)


def test_an_answer_that_trickles_in_is_given_up(monkeypatch):
    at = [0.0]

    def pieces():
        for _ in range(100):
            at[0] += 4.0  # each within the limit for one read
            yield b" "

    client = httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(200, content=pieces())),
                          base_url="https://x.test")  # fmt: skip
    monkeypatch.setattr(P, "_client", lambda: client)
    monkeypatch.setattr(P.time, "monotonic", lambda: at[0])
    with pytest.raises(ConnectionError):
        P.get("/a", tries=1)
    assert at[0] < P.LONGEST + 5
