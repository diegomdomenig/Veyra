"""Nothing that came later may change a decision: a made-up session on which each of our alphas trades, whose future is then spoilt at many
times of the day. And what ``track_inputs`` hands over ends with the session."""

import json
import random
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from types import SimpleNamespace

import polars as pl
import pytest
from test_decide_market import norm as market_norm
from veyra_live import decide_market as DM
from veyra_live import decide_peers as dp
from veyra_live import track_inputs as I
from veyra_live import track_price as P
from veyra_live import track_rules as K
from veyra_live.facts_pinned import Pin
from veyra_live.facts_releases import Release
from veyra_live.facts_reports import Report
from veyra_live.facts_tables import Tables
from veyra_live.flow import Flow
from veyra_live.links import Link, Links
from veyra_live.model import Decision, Exit, InsiderBuy, NewsEvent, minute_known
from veyra_live.news import Filing
from veyra_live.settings import NY

DAYS = [d for k in range(40) if (d := date(2026, 11, 2) + timedelta(days=k)).weekday() < 5]
EVE, DAY = DAYS[-2:]
BELL = datetime(DAY.year, DAY.month, DAY.day, 9, 30, tzinfo=NY)
c = pl.col


def at(minute: float, day: date = DAY) -> datetime:
    """An item that is known ``minute`` minutes after the bell: one minute after it is out."""
    return (datetime(day.year, day.month, day.day, 9, 30, tzinfo=NY) + timedelta(minutes=minute - 1)).astimezone(UTC)


HERD, PEERS = ("H0", "H1", "H2", "H3"), ("R1", "R2", "R3", "R4", "R5")
STOCKS = ("SRC", "PEER", "TWO", "OTHER", "INS", "DAYI", "GUI", "DIV", "COV", "PIN", "HSE", "LWN", "REP", "RIS", *HERD, *PEERS)
NAMES = {i: replace(market_norm(i, sic=f"{k:04}", mcap=1e9), cik=f"cik-{i}", rank=600 + k) for k, i in enumerate(STOCKS)}
NAMES |= {i: replace(NAMES[i], sic="9999") for i in HERD} | {i: replace(NAMES[i], rank=100 + k, mcap=5e9) for k, i in enumerate(("SRC", "TWO"))}
NAMES |= {i: replace(market_norm(i), member=False, rank=-1, sector=None, sic="", fund="") for i in ("SPY", "XLK")}
BEFORE = {"SRC": 110.0, "TWO": 110.0, "GUI": 104.0, "HSE": 95.0}  # the last price before the open; all others 100
MOVES = {"SRC": {0: 110.0}, "TWO": {0: 110.0}, "GUI": {0: 104.0}, "HSE": {0: 95.0}, "RIS": {0: 100.0, 58: 106.0}, "LWN": {0: 100.0, 200: 103.0},
         **{h: {0: 100.0, 60 + 30 * k: 91.9} for k, h in enumerate(HERD)}}  # from this minute on  # fmt: skip


def bars() -> pl.DataFrame:
    rows = []
    for i in NAMES:
        rows.append((i, DAY, -90, *[BEFORE.get(i, 100.0)] * 3, 1e3))
        p = 0.0
        for m in range(390):
            p = MOVES.get(i, {0: 100.0}).get(m, p)
            rows.append((i, DAY, m, p, p, p, 1e3))
    return pl.DataFrame(rows, schema=P.BARS, orient="row")


BARS = bars()


def told() -> dict:
    """What came on that day, and what is needed from before."""
    e = lambda kind, name, when, **kw: NewsEvent(kind, name, when, **{"ref": str(STOCKS.index(name))} | kw)  # noqa: E731
    evening = datetime(EVE.year, EVE.month, EVE.day, 17, tzinfo=NY).astimezone(UTC)
    old = [Report(f"o{k}", "cik-PEER", "10-Q", at(0, DAYS[0]) - timedelta(hours=k), DAYS[0], 0.001 * k) for k in range(250)]
    return {
        "events": [e("release", "SRC", evening), e("story", "GUI", at(-60), tag="guidance"), e("dividend", "DIV", at(95), tag="raise", side=1, value=0.15),
                   e("coverage", "COV", at(-60), tag="oak", flag=True), e("release", "LWN", at(-60))],
        "buys": [InsiderBuy("a1", "cik-INS", "o", at(-60), 1e5, "cxo"), InsiderBuy("a2", "cik-DAYI", "o", at(95), 1e5, "cxo")],
        "reports": [*old, Report("new", "cik-REP", "10-Q", at(30), DAYS[0], 9.0)],
        "releases": [Release("r", "cik-REP", at(0, DAYS[5]), None, False, False)]}  # fmt: skip


def noise(t: int, rng: random.Random) -> dict:
    """On every stock, all kinds of news that are known from the next minute on, and later."""
    out = {"events": [], "buys": [], "reports": [], "releases": []}
    for k, i in enumerate(STOCKS):
        when = at(t + 1 + rng.choice((0, 0, 1, 5)))
        for kind, kw in (("article", {}), ("release", {}), ("story", {"tag": "guidance"}), ("dividend", {"tag": "cut", "side": -1, "value": -0.5}),
                         ("coverage", {"tag": f"b{k}", "flag": True}), ("8-K", {"flag": True}), ("rating", {"side": 1})):  # fmt: skip
            out["events"].append(NewsEvent(kind, i, when, ref=str(len(out["events"]) + 1000), **kw))
        out["buys"].append(InsiderBuy(f"x{i}", f"cik-{i}", "o", when, 1e6, "cxo"))
        out["reports"].append(Report(f"x{i}", f"cik-{i}", "10-Q", when, DAYS[0], rng.choice((-9.0, 99.0))))
        out["releases"].append(Release(f"x{i}", f"cik-{i}", when, None, False, True))
    return out


def decide(monkeypatch, t: int | None = None, seed: int = 0, known=told) -> list[Decision]:
    """The session's decisions; ``t``: with everything spoilt that is known after this minute."""
    x, b, rng = known(), BARS, random.Random(seed)
    opens = {i: MOVES.get(i, {0: 100.0})[0] for i in NAMES}
    if t is not None:
        moment = {"events": "at", "buys": "accepted", "reports": "at", "releases": "at"}
        bad = noise(t, rng)
        x = {k: [e for e in v if minute_known(getattr(e, moment[k]), DAY) <= t] + bad[k] for k, v in x.items()}
        z = pl.Series([rng.choice((0.5, 0.9, 1.1, 2.0)) for _ in range(b.height)])
        b = b.with_columns(pl.when(c("m") >= t).then(c(k) * z).otherwise(c(k)).alias(k) for k in ("high", "low", "close"))
        if t < 0:
            opens = {i: p * rng.choice((0.9, 1.1)) for i, p in opens.items()}
    monkeypatch.setattr(I, "openings", lambda d, want: pl.DataFrame([(i, opens[i], 0, 1e3) for i in want], schema=I.OPENS, orient="row"))
    pairs = lambda s, *q, beta=1.0: {s: tuple(Link(i, beta, ("text", "corr")) for i in q)}  # noqa: E731
    near = pairs("SRC", "PEER", beta=0.5) | pairs("TWO", "OTHER", beta=0.5)
    evening = {i: dp.Evening(110.0 if i == "TWO" else 100.0, 100.0, 40) for i in STOCKS}
    f = K.Facts(DAY, DAYS, NAMES, {n.cik: [n] for n in NAMES.values() if n.member}, x["buys"], x["events"], evening,
                Links(DAY, near | pairs("RIS", *PEERS), near), Tables({"PIN": Pin("paper", 0.001, 0.0)}, {}, [], True, ()),
                Flow({i: 0.9 if i == "HSE" else 0.1 for i in STOCKS}, frozenset()), x["releases"], x["reports"],
                I.last_before(b, NAMES, set()), DM.Seen(), lambda i: None, lambda ids: {})  # fmt: skip
    I.look(f, b, set())
    got, lacks = K.decide(f)
    assert not lacks
    return got


def said(ds, until: int) -> set:
    return {(d.trade, d.symbol, d.side, d.t, d.entry, d.hedge, round(d.ratio, 9), d.limit and round(d.limit, 9)) for d in ds if d.t <= until}


def test_every_alpha_trades_on_the_made_up_session(monkeypatch):
    got = decide(monkeypatch)
    assert {x.label for d in got for x in d.exits} == set(P.SPECS) - {"NE65"}  # that one: ``test_track_calls``
    when = {d.trade: d.t for d in got if d.symbol in ("DAYI", "DIV", "RIS", "H3", "LWN", "REP")}
    assert when == {"EV110": 95, "EV34": 100, "LD-12": 60, "SH-02": 156, "LW-01": 370, "FI-13": 370}


@pytest.mark.parametrize("t", [-5, 0, 30, 60, 94, 95, 100, 130, 160, 250, 330, 369, 370, 389])
def test_what_comes_later_changes_no_decision(monkeypatch, t):
    right = decide(monkeypatch)
    for seed in range(3):
        spoilt = decide(monkeypatch, t, seed)
        assert said(spoilt, t) == said(right, t)
        assert t > 330 or said(spoilt, 390) != said(right, 390)  # it is spoilt indeed


@pytest.mark.parametrize("trade", ["EV39", "EV111", "EV129", "L-04", "UD-03"])
def test_0924_is_the_last_minute_for_the_opening(monkeypatch, trade):
    def day(second: int):
        when = datetime(DAY.year, DAY.month, DAY.day, 9, 24, second, tzinfo=NY)
        x = told() | {"events": [], "buys": []}
        kind = {"EV39": ("story", "GUI", {"tag": "guidance"}), "EV129": ("coverage", "COV", {"tag": "oak", "flag": True}),
                "L-04": ("release", "SRC", {}), "UD-03": ("article", "PIN", {})}  # fmt: skip
        if trade == "EV111":
            return x | {"buys": [InsiderBuy("a", "cik-INS", "o", when, 1e5, "cxo")]}
        k, name, kw = kind[trade]
        return x | {"events": [NewsEvent(k, name, when, ref="1", **kw)]}

    traded = [trade in {d.trade for d in decide(monkeypatch, known=lambda s=s: day(s))} for s in (0, 1)]
    assert traded == ([False, True] if trade == "UD-03" else [True, False])  # UD-03: news forbid it


def test_ld12_leaves_at_the_first_news_after_its_entry_and_the_hedge_has_its_ratio():
    d = Decision("LD-12", "RIS", "RIS", DAY, -1, 60, "market", "XLK", (Exit("LD-12", 1.0, 0),), ratio=1.3)
    news = lambda *m: [NewsEvent("article", "RIS", at(k), ref=str(k)) for k in m]  # noqa: E731
    out = lambda *m: K.frame(SimpleNamespace(events=news(*m), days=DAYS, names=NAMES), [d]).row(0, named=True)  # noqa: E731
    assert out(20)["exit_t"] == 60  # never before it is in
    assert out(100, 200)["exit_t"] == 100 and out()["exit_t"] is None
    assert out()["beta"] == 1.3 and out()["hedge"] == "XLK"


# ---- what is handed over

CALLS = I.calls


@pytest.fixture
def inputs(tmp_path, monkeypatch):
    """``track_inputs.gather`` with everything it asks for made up; ``asked`` notes for which days and times it asked."""
    asked = {}
    (tmp_path / "norms").mkdir()
    pl.DataFrame({"security_id": list(NAMES), "split": 1.0}).write_parquet(tmp_path / "norms" / f"{DAY}.parquet")
    monkeypatch.setattr(I, "WHOLE", DAY)
    monkeypatch.setattr(I, "WORK", tmp_path)
    monkeypatch.setattr(I, "calendar", lambda day, back=400: [d for d in DAYS if d <= day])
    monkeypatch.setattr(I, "ready", lambda day, again: (dict.fromkeys(("norms", *I.PARTS), tmp_path), {}))
    monkeypatch.setattr(I.N, "load", lambda day: NAMES)
    monkeypatch.setattr(I.N, "names_by_cik", lambda day: {})
    monkeypatch.setattr(I.links, "load", lambda day, folder: Links(day, {}, {}))
    monkeypatch.setattr(I.facts_tables, "load", lambda day: Tables({}, {}, [], True, ()))
    monkeypatch.setattr(I.flow, "load", lambda day: Flow({}, frozenset()))

    class Filed:
        borrow = close = lambda self: None

        def collect(self, since, until, ciks, forms):
            asked.setdefault("collect", []).append((since, until))
            return {}

        def of(self, forms, since, until):
            asked["of"] = since, until
            return []

        def buys(self, since, until):
            asked["buys"] = since, until
            return []

    monkeypatch.setattr(I, "Filed", Filed)
    monkeypatch.setattr(I, "papers", lambda day, end, filed, ciks: asked.update(papers=end) or ([], [], ""))
    monkeypatch.setattr(I, "calls", lambda day, table, names: asked.update(calls=day) or ([], ""))
    monkeypatch.setattr(I, "told", lambda day, *a: asked.update(told=day) or [])
    monkeypatch.setattr(I, "minutes", lambda day, names: asked.update(minutes=day) or (BARS, set()))
    monkeypatch.setattr(I, "evening", lambda day, names: asked.update(evening=day) or {})
    monkeypatch.setattr(I, "look", lambda *a: None)
    return asked


def test_what_is_gathered_ends_with_the_close(inputs):
    f, _, _ = I.gather(DAY)
    end = datetime(DAY.year, DAY.month, DAY.day, 16, tzinfo=NY)
    assert inputs["evening"] == EVE  # LL21 goes by the evening before, never by the one of the session itself
    assert inputs["of"][1] == inputs["buys"][1] == inputs["papers"] == end and {u for _, u in inputs["collect"]} == {end}
    assert inputs["told"] == inputs["calls"] == inputs["minutes"] == f.session == DAY and f.days[-1] == DAY
    assert f.last["SRC"] == 110.0


def test_the_brokers_calls_cannot_cost_the_others_their_day(inputs, monkeypatch):
    monkeypatch.setattr(I, "calls", CALLS)
    f, _, _ = I.gather(DAY)  # the made-up days are far too few for the articles
    assert set(f.lacks) == {"NE65"} and "brokers' calls" in f.lacks["NE65"] and f.calls == []


def test_filings_count_by_the_time_they_were_accepted(tmp_path):
    f, a, z = I.Filed(tmp_path), at(-900), at(391)
    times = {"before": a - timedelta(seconds=1), "first": a, "last": z, "after": z + timedelta(seconds=1)}
    for k, t in times.items():
        buy = json.dumps({"accn": k, "issuer_cik": "1", "owner_cik": "2", "accepted": t.isoformat(), "value": 1e5, "role": "cxo", "trans_date": None, "seen": None})
        f._db.execute("INSERT INTO filings VALUES (?, '1', '8-K', ?, '2.02', NULL)", (k, t.isoformat()))
        f._db.execute("INSERT INTO filings VALUES (?, '1', '4', ?, '', ?)", ("b" + k, t.isoformat(), buy))
    assert sorted(x.accn for x in f.of(("8-K",), a, z)) == sorted(x.accn for x in f.buys(a, z)) == ["first", "last"]
    f.close()


def test_the_news_end_with_the_close(monkeypatch):
    end = datetime(DAY.year, DAY.month, DAY.day, 16, 5, tzinfo=NY)
    out = [NewsEvent("article", "SRC", end + timedelta(seconds=k), ref=str(k)) for k in (0, 1)]
    asked = []
    monkeypatch.setattr(I.px, "pages", lambda path, params: asked.append(params) or [{}] * 100)
    monkeypatch.setattr(I, "_all", lambda read, raw: [])
    monkeypatch.setattr(I.news, "article_events", lambda *a: out)
    for k in ("filing_events", "release_events"):
        monkeypatch.setattr(I.news, k, lambda *a: [])
    for k in ("dividend_events", "coverage_events"):
        monkeypatch.setattr(I.facts, k, lambda *a: [])
    got = I.told(DAY, DAYS, NAMES, {}, [], lambda *a: None)
    assert [e.ref for e in got] == ["0"]
    assert asked[0]["published.lte"] == f"{end.astimezone(UTC):%Y-%m-%dT%H:%M:%SZ}" and asked[1]["date.lte"] == str(DAY)


def test_an_article_listed_twice_counts_once_as_it_was_last_updated(monkeypatch):
    """As in the live feed and in research: the record updated last, not the one published last."""
    at = datetime(DAY.year, DAY.month, DAY.day, 10, tzinfo=NY)
    say = lambda t: t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")  # noqa: E731
    new = {"benzinga_id": 7, "published": say(at), "last_updated": say(at + timedelta(seconds=40)), "title": "a", "tickers": ["SRC"], "channels": []}
    old = new | {"published": say(at + timedelta(seconds=5)), "last_updated": say(at + timedelta(seconds=5)), "title": "b"}
    got = []
    monkeypatch.setattr(I.px, "pages", lambda path, params: [new, old] * 50)
    monkeypatch.setattr(I.news, "article_events", lambda articles, who: got.extend(articles) or [])
    for k in ("filing_events", "release_events"):
        monkeypatch.setattr(I.news, k, lambda *a: [])
    for k in ("dividend_events", "coverage_events"):
        monkeypatch.setattr(I.facts, k, lambda *a: [])
    monkeypatch.setattr(I.news, "read_release", lambda x: x)
    I.told(DAY, DAYS, NAMES, {}, [], lambda *a: None)
    assert [(a.id, a.updated) for a in got] == [(7, at.astimezone(UTC) + timedelta(seconds=40))]


def test_releases_and_reports_end_with_the_close(tmp_path, monkeypatch):
    monkeypatch.setattr(I, "WORK", tmp_path)
    monkeypatch.setattr(I, "_live", lambda *a: [])
    monkeypatch.setattr(I, "_covered", lambda *a: "")
    monkeypatch.setattr(I.facts_store.FP, "BEFORE", 0)
    end = datetime(DAY.year, DAY.month, DAY.day, 16, tzinfo=NY)
    both = [end, end + timedelta(seconds=1)]
    F = I.facts_store.FilingFacts
    monkeypatch.setattr(F, "wanted", lambda self: 0)
    monkeypatch.setattr(F, "releases", lambda self: [Release(str(t), "1", t, None, False, None) for t in both])
    monkeypatch.setattr(F, "reports", lambda self: [Report(str(t), "1", "10-Q", t, DAY, 0.1) for t in both])
    filed = SimpleNamespace(of=lambda forms, since, until: [Filing("x", "1", forms[0], end, ())] if until == end else pytest.fail("later than the session"))
    monkeypatch.setattr(I.edgar, "shared", lambda: None)
    releases, reports, why = I.papers(DAY, end, filed, {"1"})
    assert [r.at for r in releases] == [r.at for r in reports] == [end] and why == ""
