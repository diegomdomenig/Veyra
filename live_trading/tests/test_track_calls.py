"""NE65 from made-up articles: what the brokers said this morning, by research's own functions. Nothing is asked for."""

from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from types import SimpleNamespace

import polars as pl
import pytest
from veyra_live import track as T
from veyra_live import track_calls as K
from veyra_live import track_inputs as I
from veyra_live.settings import NY

from veyra.research.intraday import beside

DAYS = [d for d in I.calendar(date(2026, 12, 4), 120)]
USE = [d for d in DAYS if d >= beside.BEGIN]
DAY, EVE = DAYS[-1], DAYS[-2]
RATED = ["analyst ratings", "price target"]
TIME = pl.Datetime("us", "UTC")
c = pl.col


def at(d, hh, mm=0, ss=0):
    return datetime.combine(d, clock(hh, mm, ss), tzinfo=NY).astimezone(UTC)


def say(title, when, ticker="AAA", ref=None, updated=None, channels=RATED, more=()):
    f = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")  # noqa: E731
    return {"benzinga_id": ref or abs(hash((title, when, ticker))) % 10**9, "title": title, "published": f(when), "last_updated": f(updated or when),
            "tickers": [ticker, *more], "channels": channels, "body": ""}  # fmt: skip


UP, DOWN = "Oak Upgrades {} to Buy", "Oak Downgrades {} to Sell"
PT = "Elm Maintains Buy on {}, {} Price Target to ${}"


@pytest.fixture
def world(tmp_path, monkeypatch):
    """``go(articles)``: the trades of ``DAY`` as {security: side}."""
    monkeypatch.setattr(I, "WORK", tmp_path)
    monkeypatch.setattr(beside, "ROOT", tmp_path)
    monkeypatch.setattr(K, "FEW", 0)
    w = {("up", "oak"): 20e-4, ("down", "oak"): -20e-4, ("raise", "elm"): 15e-4, ("cut", "elm"): -15e-4, ("up", "ash"): -18e-4, ("up", "fir"): 5e-4}
    pl.DataFrame([(*k, v, 100) for k, v in w.items()], schema=["act", "broker", "w", "m"], orient="row").write_parquet(tmp_path / "NE65_weights.parquet")
    z = SimpleNamespace(daily=100.0, splits={}, asked=[], absent={}, folder=tmp_path)
    names = pl.DataFrame({"security_id": ["AAA@1", "BBB@1", "OUT@1", "SPY@1"], "ticker": ["AAA", "BBB", "OUT", "SPY"], "ref": 100.0, "split": 1.0,
                          "rank": [5, 6, 2500, -1], "member": [True, True, True, False], "sector": ["XLK", None, "XLK", None],
                          "beta": [1.2, 0.8, 1.0, 1.0], "beta_sec": [1.1, None, 1.0, None]})  # fmt: skip
    told = pl.DataFrame(schema={"id": pl.Int64, "security_id": pl.String, "broker": pl.String, "action": pl.Int8, "pt_dir": pl.Int8, "pt_old": pl.Float64,
                                "pt_new": pl.Float64, "lev": pl.Int8, "late": pl.Boolean, "ts": TIME, "t": pl.Int32, "session": pl.Date})  # fmt: skip
    told.write_parquet(tmp_path / "NE65_items.parquet")
    pl.DataFrame(schema={"security_id": pl.String, "session": pl.Date, "ref": pl.Float64, "split": pl.Float64}).write_parquet(tmp_path / "NE65_prices.parquet")
    monkeypatch.setattr(I, "daily", lambda d: dict.fromkeys(names["ticker"], z.daily))
    monkeypatch.setattr(T, "_actions", lambda d: (z.splits.get(d, {}), {}))

    def go(*articles, known=None):
        for f in (tmp_path / "news").glob("*"):
            f.unlink()
        for d in USE[:-1]:
            I._write(names.select("security_id", "ticker", "ref", "split").filter(~c("security_id").is_in(z.absent.get(d, []))), tmp_path / "rows" / f"{d}.parquet")

        def pages(path, params):
            z.asked.append(params)
            return [a for a in articles if params["published.gte"] <= a["published"] < params["published.lt"]]

        monkeypatch.setattr(K.px, "pages", pages)
        x = K.calls(DAYS, names if known is None else known)
        z.rows = {r["security_id"]: r for r in x.iter_rows(named=True)}
        return dict(x.select("security_id", "side").iter_rows())

    z.go, z.names = go, names
    return z


def test_a_call_since_the_last_close_trades_and_no_other(world):
    early = at(DAY, 7)
    assert world.go(say(UP.format("AAA"), early)) == {"AAA@1": 1}
    assert world.rows["AAA@1"] | {"beta": 0} == {"security_id": "AAA@1", "session": DAY, "side": 1, "t": -5, "hedge": "XLK", "beta": 0}
    assert world.rows["AAA@1"]["beta"] == pytest.approx(1.1)
    assert world.go(say(DOWN.format("BBB"), at(EVE, 18), "BBB")) == {"BBB@1": -1}
    assert world.rows["BBB@1"]["hedge"] == "SPY" and world.rows["BBB@1"]["beta"] == pytest.approx(0.8)
    assert world.go(say(UP.format("OUT"), early, "OUT")) == {}  # beyond the 2,000
    assert world.go(say(UP.replace("Oak", "Fir").format("AAA"), early)) == {}  # a record of 5 bp is too little
    assert world.go(say(UP.replace("Oak", "Ash").format("AAA"), early)) == {"AAA@1": -1}  # after this broker's they went the other way
    assert world.go(say(UP.format("AAA"), at(EVE, 15))) == {}  # of the session before
    assert world.go(say(UP.format("AAA"), early, more=["BBB"])) == {}  # about two stocks


@pytest.mark.parametrize(("second", "trades"), [(0, True), (1, False)])
def test_0924_is_the_last_minute(world, second, trades):
    assert bool(world.go(say(UP.format("AAA"), at(DAY, 9, 24) + timedelta(seconds=second)))) == trades


def test_what_comes_later_changes_nothing(world):
    now = [say(UP.format("AAA"), at(DAY, 7)), say(DOWN.format("BBB"), at(DAY, 8), "BBB")]
    later = [say(DOWN.format("AAA"), at(DAY, 9, 25)), say(UP.format("BBB"), at(DAY, 9, 40), "BBB"), say(DOWN.format("AAA"), at(DAY, 15, 59))]
    assert world.go(*now) == world.go(*now, *later) == {"AAA@1": 1, "BBB@1": -1}


def test_a_call_that_was_rewritten_later_does_not_count(world):
    when = at(DAY, 7)
    assert world.go(say(UP.format("AAA"), when, updated=when + timedelta(minutes=20))) == {"AAA@1": 1}
    assert world.go(say(UP.format("AAA"), when, updated=when + timedelta(minutes=31))) == {}


def test_a_target_counts_against_the_brokers_last_one_and_the_price(world):
    pt = lambda word, x, when: say(PT.format("AAA", word, x), when)  # noqa: E731
    first = pt("Raises", 100, at(USE[2], 10))
    assert world.go(first, pt("Raises", 130, at(DAY, 7))) == {"AAA@1": 1}
    assert world.go(first, pt("Raises", 105, at(DAY, 7))) == {}
    assert world.go(pt("Raises", 130, at(DAY, 7))) == {}  # nothing to compare with
    # the stock has gained 50% since: a target 30% higher says less than the price does
    assert world.go(first, pt("Raises", 130, at(DAY, 7)), known=world.names.with_columns(ref=c("ref") * 1.5)) == {"AAA@1": -1}


def test_what_was_said_before_the_stock_joined_counts(world):
    """Else the target is compared with one that the broker has given up since."""
    world.absent = {d: ["AAA@1"] for d in USE[:20]}
    old, new = say(PT.format("AAA", "Lowers", 50), at(USE[5], 10)), say(PT.format("AAA", "Raises", 60), at(DAY, 7))
    assert world.go(old, new) == {"AAA@1": 1}
    world.daily = 80.0  # the price then: +20% for the target, +25% for the stock
    assert world.go(old, new) == {}
    new = say(PT.format("AAA", "Raises", 66), at(DAY, 7))
    assert world.go(old, new) == {}  # +32% and +25%
    world.splits = {USE[8]: {"AAA": 2.0}}  # two for one while it was no member: the 50 were 25 of today's, and the 80 were 40
    assert world.go(old, new) == {"AAA@1": 1}  # +164% and +150%


def test_a_ticker_is_the_stocks_that_had_it_then(world):
    world.absent = {d: ["AAA@1"] for d in USE[:20]}
    rows = {d: pl.DataFrame({"security_id": ["OLD@1"], "ticker": ["AAA"]}) for d in USE[:3]} | {d: pl.DataFrame({"security_id": ["AAA@1"], "ticker": ["AAA"]}) for d in USE[20:]}
    who = K.called(USE, rows)
    assert [who[USE[k]].get("AAA") for k in (0, 2, 3, 19, 20)] == ["OLD@1", "OLD@1", "AAA@1", "AAA@1", "AAA@1"]


def test_a_trade_that_only_confirms_is_left_out(world):
    when = at(DAY, 7)
    good = "Oak Upgrades AAA to Buy, Strong Growth"
    assert world.go(say(good, when)) == {"AAA@1": 1}  # nothing was said before
    praise = "Fir Maintains Buy on AAA, Praises Strong Growth, Raises Price Target to $120", "Yew Reiterates Outperform on AAA, Lifts Target to $125"
    fear = "Fir Maintains Sell on AAA, Warns of Weak Demand, Lowers Price Target to $80", "Yew Reiterates Underperform on AAA, Cuts Target to $75"
    both = lambda titles, k, **kw: [say(t, at(USE[k - n], 10), **kw) for n, t in enumerate(titles)]  # noqa: E731
    assert world.go(say(good, when), *both(praise, -5)) == {}
    assert world.go(say(good, when), *both(fear, -5)) == {"AAA@1": 1}  # it turns
    assert world.go(say(good, when), *both(praise, -22)) == {"AAA@1": 1}  # longer ago than 20 sessions
    assert world.go(say(good, when), *both(praise[:1] * 2, -5)) == {"AAA@1": 1}  # said twice is said once, and one item is no average
    stories = [x | {"title": t, "channels": ["news"]} for x, t in zip(both(praise, -5), ("AAA Wins Big Contract", "AAA Posts Record Profit"), strict=True)]
    assert world.go(say(good, when), *stories) == {"AAA@1": 1}  # not an analyst's


def test_an_article_listed_twice_counts_once_as_it_was_last_updated(world):
    when = at(DAY, 7)
    one = say(UP.format("AAA"), when, ref=7)
    two = say(DOWN.format("AAA"), when, ref=7, updated=when + timedelta(minutes=5))
    assert world.go(one, two) == world.go(two, one) == {"AAA@1": -1}


def test_a_day_is_read_again_until_it_is_final(world, monkeypatch):
    world.go()
    first = len(world.asked)
    assert first == (DAY - beside.BEGIN).days + 1
    asked = lambda: (K.calls(DAYS, world.names), len(world.asked))[1]  # noqa: E731
    again = asked() - first
    settled = sum(I.settled(world.folder / "news" / f"{beside.BEGIN + timedelta(days=k)}.parquet", beside.BEGIN + timedelta(days=k)) for k in range(first))
    assert again == first - settled
    monkeypatch.setattr(I, "settled", lambda path, d: path.exists() and d < EVE)
    assert asked() - first - again == (DAY - EVE).days + 1


def test_a_day_with_hardly_any_articles_is_a_fault(world, monkeypatch):
    monkeypatch.setattr(K, "FEW", 50)
    monkeypatch.setattr(K.px, "pages", lambda path, params: [])
    with pytest.raises(K.NoNews, match="only 0 articles of 2026-10-12"):
        K.calls(DAYS, world.names)
    assert not list((world.folder / "news").glob("*"))  # and it is not kept
    monkeypatch.setattr(K.px, "pages", lambda path, params: [say(UP.format("AAA"), at(EVE, 10))])
    monkeypatch.setattr(I, "due", lambda d: datetime.now(NY))
    with pytest.raises(K.NoNews, match="only 1 articles"):
        K.day(EVE)
    monkeypatch.undo()


def test_a_thin_day_long_ago_stops_nothing(world, monkeypatch):
    monkeypatch.setattr(K, "FEW", 50)
    monkeypatch.setattr(I, "due", lambda d: datetime.now(NY) - timedelta(days=4))
    monkeypatch.setattr(K.px, "pages", lambda path, params: [say(UP.format("AAA"), at(EVE, 10))])
    assert K.day(EVE).height == 1


def test_a_day_without_a_session_may_have_no_articles(world, monkeypatch):
    monkeypatch.setattr(K, "FEW", 50)
    monkeypatch.setattr(K.px, "pages", lambda path, params: [])
    K.day(date(2026, 11, 26))  # Thanksgiving
    K.day(date(2026, 11, 28))  # a Saturday


def test_a_record_that_makes_no_sense_is_left_out():
    good = [say(UP.format("AAA"), at(EVE, 10), ref=k) for k in range(1, 30)]
    assert K.read([*good, say(UP.format("AAA"), at(EVE, 10)) | {"published": None}]).height == 29
    with pytest.raises(K.NoNews, match="not understood"):
        K.read([*good, *[x | {"benzinga_id": None} for x in good[:3]]])


def test_the_sessions_reach_back_to_before_the_first_article(world, monkeypatch):
    with pytest.raises(ValueError, match="go back"):
        K.calls(USE, world.names)
    asked = []
    monkeypatch.setattr(K, "calls", lambda days, names: asked.append(days) or pl.DataFrame(schema={k: pl.String for k in ("security_id", "session", "side", "hedge", "beta")}))
    for d in (date(2026, 12, 4), date(2027, 11, 17), date(2029, 3, 1)):
        assert I.calls(d, world.names, {}) == ([], "") and asked[-1][0] < beside.BEGIN and asked[-1][-1] == d


def test_even_a_panic_of_polars_costs_only_this_alpha(world, monkeypatch):
    def panic(*a):
        raise pl.exceptions.PanicException("x")

    monkeypatch.setattr(K, "calls", panic)
    assert I.calls(DAY, world.names, {}) == ([], "the brokers' calls could not be had (PanicException)")


def test_too_near_to_the_first_day(world):
    with pytest.raises(K.NoNews, match="too near"):
        K.calls(DAYS[: DAYS.index(USE[0]) + K.SPAN - 1], world.names)


def test_the_decisions_are_as_research_has_the_trade():
    x = pl.DataFrame({"security_id": ["AAA@1", "GONE@1"], "session": DAY, "side": [-1, 1], "hedge": "XLK", "beta": 1.1})
    (d,) = K.decisions(x, {"AAA@1": SimpleNamespace(symbol="AAA")})
    assert (d.trade, d.symbol, d.side, d.t, d.entry, d.hedge, d.ratio, d.limit) == ("NE65", "AAA", -1, -5, "open", "XLK", 1.1, None)
    assert [(e.label, e.share, e.days) for e in d.exits] == [("NE65", 1.0, 0)]
