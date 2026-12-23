"""Prices: the bar that counts as the last pre-market price, stale data, opening auctions."""

import math
import sys
import time
from datetime import UTC, date, datetime, timedelta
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

    def get(path, params=None, tries=3, longest=10.0):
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


def test_a_later_cut_off_takes_later_bars(api):
    api[0]["/AAA/"] = {"results": [{"t": ms(9, 26), "c": 10.5}]}
    assert P.premarket_last(["AAA"], DAY, -3)["AAA"].price == 10.5
    assert api[1][0][0].endswith(f"/{ms(9, 27) - 1}")
    assert math.isnan(P.premarket_last(["AAA"], DAY)["AAA"].price)  # too late for 09:25


# ---- the snapshot


def raw(ticker="A", at=None, bid=99.9, ask=100.1, close=100.0, codes=(), day=0, **kw):
    """One name as Massive gives it; every part from ``at``, by default 09:24."""
    at = at or ms(9, 24)
    d = {"o": 101.0, "h": 103.0, "l": 97.0, "c": 100.0, "v": day}
    x = {"ticker": ticker, "lastQuote": {"p": bid, "P": ask, "t": at * 10**6},
         "lastTrade": {"p": close, "t": (at + 30_000) * 10**6, "c": list(codes)},
         "min": {"t": at, "o": close, "h": close, "l": close, "c": close, "v": 500}, "day": d, "prevDay": {"c": 98.0}}  # fmt: skip
    return x | kw


def snap(**kw):
    since, bell = ms(4, 0) * 10**6, ms(9, 30) * 10**6
    return P._snap(raw(**kw), since, bell)


def test_a_snapshot_knows_the_time_of_each_part(api):
    api[0]["snapshot"] = {"tickers": [raw("A", ms(10, 0), day=7e5), raw("B", ms(8, 0), day=9e5), raw("C", ms(3, 0) - 86_400_000)]}
    got = P.snapshot(DAY, ["C", "A", "B"])
    assert api[1] == [(P.SNAPSHOT, {"tickers": "A,B,C"})]
    a = got["A"]
    assert (a.low, a.volume, a.before) == (97.0, 7e5, 98.0) and a.quoted == datetime(2021, 6, 15, 14, 0, tzinfo=UTC)
    assert a.bar.start == a.quoted and a.traded == a.quoted + timedelta(seconds=30)
    assert math.isnan(got["B"].low) and got["B"].volume == 0 and got["B"].bar  # not traded since the open: an old day
    c = got["C"]  # all of it is from yesterday
    assert math.isnan(c.bid) and math.isnan(c.last) and not c.bar and not c.price
    P.snapshot(DAY)
    assert api[1][-1] == (P.SNAPSHOT, None)  # the whole market


def test_the_price_is_the_mid_or_the_last_bar():
    assert snap().price == P.Price(pytest.approx(100.0), datetime(2021, 6, 15, 13, 24, tzinfo=UTC))
    wide = snap(ask=120.0, close=98.0)
    assert math.isnan(wide.mid) and wide.price == P.Price(98.0, datetime(2021, 6, 15, 13, 25, tzinfo=UTC))  # the bar's end


def test_trades_that_make_no_bar_do_not_count():
    assert snap(codes=[12]).traded and snap(codes=[14, 41]).traded
    assert not snap(codes=[37]).traded and not snap(codes=[2, 12]).traded  # an odd lot, an average price


END = datetime(2021, 6, 15, 13, 25, tzinfo=UTC)


def compared(price=100.0, minutes=0, **kw):
    """A bar that ended ``minutes`` before 09:25 against a snapshot."""
    return P.opening_price(P.Price(price, None if math.isnan(price) else END - timedelta(minutes=minutes)), snap(**kw), END)


def test_a_bar_that_does_not_fit_the_quote_is_doubtful():
    ok = compared()
    assert (ok.price, ok.at, ok.quote, ok.doubtful) == (100.0, END, pytest.approx(100.0), "")
    assert not compared(price=98.1).doubtful and not compared(price=101.9).doubtful
    for price in (97.9, 102.1):  # both prices are there to decide on
        x = compared(price=price)
        assert "far from the quote" in x.doubtful and x.price == price and x.quote == pytest.approx(100.0)
    # a wide quote has no price, but what is far outside of it is wrong all the same
    assert not compared(bid=90.0, ask=110.0).doubtful and compared(bid=103.0, ask=110.0).doubtful
    assert math.isnan(compared(bid=90.0, ask=110.0).quote)


def test_a_bar_much_older_than_a_trade_is_doubtful():
    # the last trade was at 09:24:30
    assert not compared(minutes=9).doubtful and "older than the last trade" in compared(minutes=11).doubtful
    assert compared(price=math.nan).doubtful  # it traded, and there is no bar
    assert not compared(minutes=11, codes=[37]).doubtful  # an odd lot makes none
    assert not compared(minutes=11, at=ms(9, 25)).doubtful  # a trade after the cut-off says nothing about bars before it


def test_an_odd_record_costs_itself_only(monkeypatch):
    names = [raw() | {"ticker": f"T{i}"} for i in range(40)]
    odd = [raw() | {"ticker": "NOV", "min": {"t": 1623763440000, "c": 5.0}}, raw() | {"ticker": "TIME", "lastQuote": {"p": 1, "P": 1, "t": 10**30}}]
    monkeypatch.setattr(P, "get", lambda *a: {"tickers": [*odd, *names]})
    assert set(P.snapshot(date(2021, 6, 15))) == {f"T{i}" for i in range(40)}
    monkeypatch.setattr(P, "get", lambda *a: {"tickers": odd})
    with pytest.raises(ValueError):
        P.snapshot(date(2021, 6, 15))


def test_no_trade_is_no_doubt_and_no_snapshot_is():
    quiet = P.opening_price(P.Price(math.nan, None), P._snap(raw(at=ms(9, 0) - 86_400_000), ms(4, 0) * 10**6, 0), END)
    assert math.isnan(quiet.price) and not quiet.doubtful
    assert P.opening_price(P.Price(100.0, END), None, END).doubtful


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
        return httpx.Response(503 if len(calls) < 3 else 200, json={"status": "OK"})

    client = httpx.Client(transport=httpx.MockTransport(answer), base_url="https://x.test",
                          headers={"Authorization": "Bearer KEY"})  # fmt: skip
    monkeypatch.setattr(P, "_client", lambda: client)
    monkeypatch.setattr(P.time, "sleep", lambda s: None)
    assert P.get("/a") == {"status": "OK"} and len(calls) == 3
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


@pytest.mark.parametrize("bad", [b'{"status": "ERROR", "results": []}', b'{"results": []}', b'{"status": "OK", "res'])
def test_an_answer_that_is_none_is_an_error(monkeypatch, bad):
    """Massive can say ERROR under a 200: that is not "no trade"."""
    body = [bad]
    client = httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(200, content=body[0])), base_url="https://x.test")
    monkeypatch.setattr(P, "_client", lambda: client)
    with pytest.raises(ConnectionError):
        P.get("/a", tries=1)
    assert P.premarket_last(["AAA"], DAY) == {}
    body[0] = b'{"status": "DELAYED", "results": []}'
    assert P.get("/a", tries=1)["results"] == []


def test_a_slow_name_does_not_hold_the_others(monkeypatch):
    monkeypatch.setattr(P, "_failed", set())

    def f(x):
        time.sleep(x)
        return x

    t = time.monotonic()
    assert P._each(f, [0.0, 1.5], within=0.3) == {0.0: 0.0}
    assert time.monotonic() - t < 1


def test_what_did_not_answer_is_asked_last_the_next_time(monkeypatch):
    monkeypatch.setattr(P, "_failed", set())
    monkeypatch.setattr(P, "WORKERS", 1)
    asked, down = [], {"A"}

    def f(x):
        asked.append(x)
        if x in down:
            raise ConnectionError("down")
        return x

    assert set(P._each(f, "ABC")) == {"B", "C"}
    down.clear()
    assert set(P._each(f, "ABC")) == {"A", "B", "C"} and asked == [*"ABC", *"BCA"]
