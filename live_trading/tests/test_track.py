"""The daily results of the alphas: a small world of three sessions, priced by research's engine and checked by hand. Nothing is asked for."""

import json
from dataclasses import replace
from datetime import date, datetime, timedelta
from types import SimpleNamespace

import polars as pl
import pytest
from test_decide_peers import CALM, EVE, EVENING, NAMES, PRICES, ev, ny
from veyra_live import decide_market as DM
from veyra_live import track as T
from veyra_live import track_inputs as I
from veyra_live import track_price as P
from veyra_live import track_rules as K
from veyra_live.early import Opened
from veyra_live.facts_tables import Tables
from veyra_live.flow import Flow
from veyra_live.links import Link, Links
from veyra_live.settings import NY

from veyra.research.intraday import beside, r6_holdout

DAYS = [date(2026, 12, d) for d in (14, 15, 16, 17)]  # EV34 leaves at the close of the fourth
CLOSE = {  # by name: the close before, then of each session
    "AAA": (50.0, 51.0, 52.0, 50.0, 53.0), "BBB": (20.0, 19.0, 19.5, 20.0, 21.0), "SPY": (100.0, 101.0, 100.0, 102.0, 103.0),
    "XLF": (40.0, 40.4, 40.0, 41.0, 41.2)}  # fmt: skip
ALL = 16  # alphas on the list
c = pl.col


def tables(n, close=CLOSE):
    """Rows, openings, closing auctions, minutes: every name opens at the close before, and trades in the middle between it and the close."""
    rows, opens, closes, bars = [], [], [], []
    for i, x in close.items():
        for k, d in enumerate(DAYS[:n]):
            was, at = x[k], x[k + 1]
            fund = i in ("SPY", "XLF")
            rows.append((i, d, i, i if fund else None, not fund, None if fund else 500, was, 1.0, 0.0, 0.02, 5e8, False, at))
            opens.append((i, d, was, 0, 1e6))
            closes.append((i, d, 1e6))
            mid = (was + at) / 2
            bars += [(i, d, m, mid * 1.001, mid * 0.999, mid, 1e6) for m in range(389)] + [(i, d, 389, at, at, at, 1e6)]
    f = lambda x, s: pl.DataFrame(x, schema=s, orient="row")  # noqa: E731
    return f(rows, P.ROW), f(opens, P.OPENING), f(closes, P.CLOSING), f(bars, P.BARS)


def world(n, **kw):
    rows, opens, closes, bars = tables(n, **kw)
    ar = pl.concat([P.ar_sums(g) for g in bars.partition_by("date")])
    last = bars.filter(c("m") == 389).select("security_id", "date", last="close")
    names = pl.DataFrame({"security_id": ["AAA"], "borrow": [0.01], "etf": [None]}, schema_overrides={"etf": pl.String})
    return P.World(rows, opens, closes, bars, ar, last, names, pl.DataFrame({"SPY": [1e-5] * 13, "XLF": [2e-5] * 13}))


def frame(*x):
    """(alpha, name, session, side, t[, limit[, exit_t]])"""
    return pl.DataFrame([(*r, *[None] * (7 - len(r)), None if r[0] == "UD-03" else "XLF", 1.0) for r in x], schema=P.FRAME, orient="row")


def run(n, x, **kw):
    w = world(n, **kw)
    with w():
        t, drops = P.priced(x, w.days[-1])
        return *P.results(t, DAYS[n - 1], DAYS[:n]), drops


def test_the_engine_runs_as_in_the_backtest():
    plan = {k: v.spec for x in r6_holdout.plan().values() for k, v in x.items()} | beside.SPECS
    assert {k: plan[k] for k in P.SPECS} == P.SPECS and set(P.SPECS) == set(P.alone.NAMES)


def test_a_trade_of_a_day():
    t, d, drops = run(1, frame(("LL25", "AAA", DAYS[0], 1, -5), ("UD-03", "BBB", DAYS[0], 1, -5, 20.5), ("UD-03", "AAA", DAYS[0], 1, -5, 49.0)))
    assert t["trade"].to_list() == ["LL25", "UD-03"] and not t["open"].any()
    assert t["gross"].to_list() == pytest.approx([51 / 50 - 40.4 / 40, 19 / 20 - 1])
    assert drops["UD-03"] == {"limit not filled": 1}
    assert d.schema == pl.Schema(P.DAILY) and t.schema == pl.Schema(P.TRADES)
    assert d.height == ALL and d.filter(c("n") > 0)["trade"].to_list() == ["LL25", "UD-03"]
    x = d.row(by_predicate=c("trade") == "LL25", named=True)
    assert x["usd"] == t["usd"][0] == 25_000 and x["gross"] == pytest.approx(250) and x["net"] == x["gross"] - x["cost"] < x["gross"]
    assert d.filter(c("trade") == "EV34").select("gross", "cost", "n").row(0) == (0, 0, 0)


def test_an_open_trade_is_marked_each_day_and_ends_as_if_all_had_been_known():
    x = frame(("EV34", "AAA", DAYS[0], 1, 30), ("LW-01", "BBB", DAYS[2], -1, 370))
    seen = [run(n, x.filter(c("session") <= DAYS[n - 1])) for n in (1, 2, 3, 4)]
    for n, (t, d, _) in enumerate(seen, 1):
        u = t.with_columns(p=c("gross") * c("usd")).group_by("trade").agg(c("p").sum())
        assert dict(d.group_by("trade").agg(c("gross").sum()).join(u, on="trade", how="semi").iter_rows()) == pytest.approx(dict(u.iter_rows()), abs=0.01)
        for before in seen[: n - 1]:  # what was said of a past day stays
            a, b = (q.filter(c("date").is_in(before[1]["date"].to_list())).sort("date", "trade") for q in (before[1], d))
            assert a["gross"].to_list() == pytest.approx(b["gross"].to_list(), abs=1e-6) and a["cost"].to_list() == pytest.approx(b["cost"].to_list(), rel=1e-3)  # of the way out: known when it is out
    ends = [dict(t.select("trade", "open").iter_rows()) for t, _, _ in seen]
    assert ends == [{"EV34": True}, {"EV34": True}, {"EV34": True, "LW-01": True}, {"EV34": False, "LW-01": False}]
    # in at 10:00, in the middle between 50 and 51 (its hedge too), out at the last close
    assert seen[0][0]["gross"][0] == pytest.approx(51 / 50.5 - 40.4 / 40.2, abs=1e-6)
    assert seen[3][0].filter(c("trade") == "EV34")["gross"][0] == pytest.approx(53 / 50.5 - 41.2 / 40.2, abs=1e-6)
    assert seen[0][0]["x_session"][0] == DAYS[3]
    # a short from the close to the next opening, which is the same here
    assert seen[3][0].filter(c("trade") == "LW-01")["gross"][0] == pytest.approx(0, abs=1e-6)


def test_ld12_leaves_at_its_minute():
    t, _, _ = run(1, frame(("LD-12", "AAA", DAYS[0], 1, 30, None, 100.0), ("LD-12", "BBB", DAYS[0], 1, 30)))
    assert dict(t.select("security_id", "x_t").iter_rows())["AAA"] < 110 < dict(t.select("security_id", "x_t").iter_rows())["BBB"]


# ---- the rules on a whole session


def facts(**kw):
    names = {**NAMES, "SPY": replace(NAMES["SRC"], symbol="SPY", security_id="SPY", ticker="SPY", member=False, rank=-1, sector=None)}
    names["PEER"] = replace(names["PEER"], sector="XLK", rank=500)
    names["XLK"] = replace(names["SPY"], symbol="XLK", security_id="XLK", ticker="XLK")
    days = [date(2019, 5, 20) + timedelta(days=k) for k in range(26) if (date(2019, 5, 20) + timedelta(days=k)).weekday() < 5]
    links = Links(days[-1], {"SRC": (Link("PEER", 0.5, ("text", "corr")),)}, {"SRC": (Link("PEER", 0.5, ("text", "corr")),)})
    x = {"session": days[-1], "days": days, "names": names, "by_cik": {}, "buys": [], "events": [], "evening": CALM, "links": links,
         "tables": Tables(None, None, None, True, ()), "flow": Flow(None, None), "releases": [], "reports": [], "last": PRICES,
         "seen": DM.Seen(390, {}, {}, frozenset()), "path": lambda i: DM.Path.of([(m, 100.0, 100.0) for m in range(390)], 390),
         "opened": lambda ids: {i: Opened(100.0, 0, 1e6, True) for i in ids}}  # fmt: skip
    return K.Facts(**x | kw)


def test_ll21_keeps_what_ll25_trades_too():
    e = [ev("release", **EVENING, ref="r1")]
    evening = CALM | {"SRC": CALM["SRC"]._replace(last=110.0)}
    f = facts(events=e, evening=evening)
    got, lacks = K.decide(f)
    assert {(d.trade, d.security_id) for d in got} >= {("LL25", "PEER"), ("LL21", "PEER")}
    assert "LL25" not in lacks and {"UD-03", "EV129", "EV34", "ST-02"} <= lacks.keys()  # their tables are not there
    assert K.frame(f, got).schema == pl.Schema(P.FRAME)


# ---- the filings


class Index:
    """EDGAR with a day's index and a list."""

    def __init__(self, days, lines):
        self.days, self.lines, self.read = days, lines, []


def test_filings_come_from_the_index_and_then_from_the_list(tmp_path, monkeypatch):
    from veyra_live import edgar, news

    day, end = date(2026, 12, 16), datetime(2026, 12, 16, 16, tzinfo=NY)
    index = {date(2026, 12, 15): [edgar.Listed("0000000001-26-000001", "11", "8-K", datetime(2026, 12, 15, tzinfo=NY)),
                                  edgar.Listed("0000000001-26-000002", "99", "8-K", datetime(2026, 12, 15, tzinfo=NY))]}  # fmt: skip
    lines = [news.Filing("0000000001-26-000004", "0000000011", "8-K", datetime(2026, 12, 16, 9, tzinfo=NY), ("8.01",)),
             news.Filing("0000000001-26-000003", "0000000011", "8-K", datetime(2026, 12, 15, 17, tzinfo=NY), ("2.02",))]  # fmt: skip
    covers = []
    monkeypatch.setattr(I, "datetime", SimpleNamespace(now=lambda tz: datetime(2026, 12, 16, 21, tzinfo=tz), combine=datetime.combine,
                                                       fromisoformat=datetime.fromisoformat, max=datetime.max))  # fmt: skip
    monkeypatch.setattr(edgar, "shared", lambda: None)
    monkeypatch.setattr(edgar, "daily_index", lambda sec, d, forms: index[d])
    monkeypatch.setattr(edgar, "page", lambda sec, url, start, read: (None, lines if start == 0 else []))
    monkeypatch.setattr(I.Filed, "_cover", staticmethod(lambda a, k: covers.append(a) or (datetime(2026, 12, 15, 10, tzinfo=NY).isoformat(), "2.02,9.01", None)))
    f = I.Filed(tmp_path)
    since = datetime(2026, 12, 15, 9, tzinfo=NY)
    assert f.collect(since, end, {"0000000011"}, {"8-K": ("8-K",)}) == {}
    got = f.of(("8-K",), since, end)
    assert sorted((x.accn[-1], x.items) for x in got) == [("1", ("2.02", "9.01")), ("3", ("2.02",)), ("4", ("8.01",))]
    assert covers == ["0000000001-26-000001"]  # only the one of a member, whose time the index does not tell
    f.collect(since, end, {"0000000011"}, {"8-K": ("8-K",)})
    assert len(covers) == 1
    # a list that does not go back to the last index: something may be missing, and is said to be
    lines.pop()
    assert "8-K" in f.collect(since, end, {"0000000011"}, {"8-K": ("8-K",)})
    f.close()
    assert day


# ---- the files


@pytest.fixture
def folder(tmp_path, monkeypatch):
    """``track.update`` on the small world: Massive's part is the tables above."""
    monkeypatch.setattr(T, "HERE", tmp_path)
    monkeypatch.setattr(T, "WORK", tmp_path / "work")
    monkeypatch.setattr(I, "WORK", tmp_path / "work")
    rows, opens, closes, bars = tables(4)
    seed = tmp_path / "work" / "seed"
    seed.mkdir(parents=True)
    pl.DataFrame(schema=P.AR).write_parquet(seed / "ar.parquet")
    pl.DataFrame(schema={"security_id": pl.String, "date": pl.Date, "last": pl.Float64}).write_parquet(seed / "last.parquet")
    pl.DataFrame({"security_id": ["AAA"], "borrow": [0.01]}).write_parquet(seed / "names.parquet")
    pl.DataFrame({"SPY": [1e-5] * 13, "XLF": [2e-5] * 13}).write_parquet(seed / "funds.parquet")
    (seed / "READY").write_text("x")

    def of(x, day):
        return x.filter(c("date") == day).drop("date")

    monkeypatch.setattr(I, "openings", lambda d, t: of(opens, d).filter(c("security_id").is_in(list(t))))
    monkeypatch.setattr(I, "closings", lambda d, t: of(closes, d).filter(c("security_id").is_in(list(t))))
    monkeypatch.setattr(I, "daily", lambda d: {i: x[DAYS.index(d) + 1 if d in DAYS else 0] for i, x in CLOSE.items()})
    monkeypatch.setattr(T, "_actions", lambda d: ({}, {}))

    def keep(day, x, lacks=None, rows_too=True, source="file", alphas=tuple(P.SPECS)):
        I._write(bars.filter(c("date") == day), tmp_path / "work" / "bars" / f"{day}.parquet", names=json.dumps(list(CLOSE)), source=source)
        if rows_too:
            I._write(rows.filter(c("date") == day).drop("close"), T._file("rows", day))
            T.keep_sums(day, bars.filter(c("date") == day))
        if x is not None:
            I._write(x, T._file("decisions", day), made_at=T.datetime.now(NY).isoformat(), lacks=json.dumps(lacks or {}),
                     **({"alphas": json.dumps(alphas)} if alphas else {}))

    def read():
        return pl.read_parquet(tmp_path / "trades.parquet"), pl.read_parquet(tmp_path / "daily.parquet"), json.loads((tmp_path / "status.json").read_text("utf-8"))

    return SimpleNamespace(keep=keep, read=read)


def test_day_by_day_is_the_same_as_all_at_once(folder):
    x = [frame(("EV34", "AAA", DAYS[0], 1, 30)), frame(("LL25", "BBB", DAYS[1], -1, -5)), frame(("LW-01", "BBB", DAYS[2], -1, 370)), frame()]
    for d, y in zip(DAYS, x, strict=True):
        folder.keep(d, y)
        T.update([d])
        T.update([d])  # once more changes nothing
    one = folder.read()
    assert one[0]["open"].to_list() == [False] * 3 and one[1].height == 4 * ALL
    T.update(DAYS)
    two = folder.read()
    assert one[0].equals(two[0]) and one[1].equals(two[1])
    assert two[2]["first"] == str(DAYS[0]) and two[2]["last"] == str(DAYS[3]) and two[2]["missing"] == [] and two[2]["sessions"][str(DAYS[1])]["incomplete"] == {}


def test_a_gap_is_seen_and_what_was_held_lives_on(folder):
    folder.keep(DAYS[0], frame(("EV34", "AAA", DAYS[0], 1, 30)))
    folder.keep(DAYS[1], None, rows_too=False)  # this session could not be calculated at all
    folder.keep(DAYS[2], frame(), {"EV39": "no news"})
    folder.keep(DAYS[3], frame())
    T.update([DAYS[0], DAYS[2], DAYS[3]])
    t, d, s = folder.read()
    assert s["missing"] == [str(DAYS[1])] and s["sessions"][str(DAYS[2])]["incomplete"] == {"EV39": "no news"}
    assert d.filter(c("date") == DAYS[1])["trade"].to_list() == ["EV34"]  # what it held then, and nothing of the others
    assert d.filter(c("date") == DAYS[2]).height == ALL - 1 and "EV39" not in d.filter(c("date") == DAYS[2])["trade"]
    assert t["x_session"].to_list() == [DAYS[3]] and t["gross"][0] == pytest.approx(53 / 50.5 - 41.2 / 40.2, abs=1e-6)
    assert d["gross"].sum() == pytest.approx((t["gross"] * t["usd"]).sum())


def test_a_name_that_left_the_universe_is_still_marked(folder):
    folder.keep(DAYS[0], frame(("EV34", "AAA", DAYS[0], 1, 30)))
    for d in DAYS[1:3]:
        folder.keep(d, frame())
        p = T._file("rows", d)
        x = pl.read_parquet(p)
        x.filter(c("security_id") != "AAA").write_parquet(p)
    T.update(DAYS[:3])
    assert folder.read()[0]["gross"][0] == pytest.approx(50 / 50.5 - 41 / 40.2, abs=1e-6)


def test_a_corrected_day_replaces_its_rows(folder):
    for d in DAYS[:3]:
        folder.keep(d, frame(("LL25", "AAA", d, 1, -5)))
    T.update(DAYS[:3])
    folder.keep(DAYS[0], frame(("LL25", "BBB", DAYS[0], 1, -5)))
    T.update([DAYS[0]])
    assert folder.read()[0]["security_id"].to_list() == ["BBB", "AAA", "AAA"]


def test_the_last_price_before_the_open():
    x = pl.DataFrame([("SRC", DAYS[0], m, p, p, p, 1.0) for m, p in ((-200, 99.0), (-6, 101.0), (-5, 105.0), (0, 106.0))], schema=P.BARS, orient="row")
    x = pl.concat([x, x.head(1).with_columns(security_id=pl.lit("OTHER"), m=pl.lit(-331, pl.Int32))])  # 03:59: before the pre-market
    got = I.last_before(x, NAMES, {"TWO"})
    assert got["OTHER"] != got["OTHER"] and got["SRC"] == 101.0 and got["PEER"] != got["PEER"] and "TWO" not in got


def test_the_fixture_days_are_right():
    assert ny("09:00:00", EVE).date() == EVE


def test_a_price_that_could_not_be_had_makes_the_alpha_incomplete(folder, monkeypatch):
    folder.keep(DAYS[0], pl.concat([frame(("LL25", "AAA", DAYS[0], 1, -5), ("LL25", "BBB", DAYS[0], 1, -5)), frame(("SH-02", "BBB", DAYS[0], 1, 30))]))
    ask = I.openings
    monkeypatch.setattr(I, "openings", lambda d, t: ask(d, t).filter(c("security_id") != "BBB"))
    T.update([DAYS[0]])
    t, d, s = folder.read()
    assert t["trade"].to_list() == ["SH-02"] and d.height == ALL - 1 and "LL25" not in d["trade"]
    assert "opening of BBB" in s["sessions"][str(DAYS[0])]["incomplete"]["LL25"]
    monkeypatch.setattr(I, "openings", ask)  # the next evening it is there
    T.update([DAYS[0]])
    t, d, s = folder.read()
    assert t.height == 3 and d.height == ALL and s["sessions"][str(DAYS[0])]["incomplete"] == {}


def test_an_alpha_has_no_zeros_on_days_before_it_was_on_the_list(folder):
    folder.keep(DAYS[0], frame(("LL25", "AAA", DAYS[0], 1, -5)), alphas=None)  # as before 2027
    folder.keep(DAYS[1], frame(("NE65", "AAA", DAYS[1], 1, -5)))
    T.update(DAYS[:2])
    _, d, s = folder.read()
    assert d.filter(c("trade") == "NE65")["date"].to_list() == [DAYS[1]] and d.filter(c("date") == DAYS[0]).height == ALL - 1
    assert [s["sessions"][str(x)]["incomplete"] for x in DAYS[:2]] == [{"NE65": T.LATER}, {}]


def test_a_day_is_final_without_the_alpha_that_came_later(folder, monkeypatch):
    for d, a in zip(DAYS, (None, tuple(P.SPECS)), strict=False):
        folder.keep(d, frame(), {} if a is None else {"NE65": "no news"}, alphas=a)
    T.update(DAYS[:2])
    monkeypatch.setattr(I, "due", lambda day: datetime(2026, 1, 1, tzinfo=NY))
    assert T.final(DAYS[0]) and not T.final(DAYS[1])


def test_what_the_last_run_could_not_do_is_told(folder):
    folder.keep(DAYS[0], frame())
    T.update([DAYS[0]])
    before = folder.read()
    T.update([], {DAYS[1]: "NotReady: no norms"})
    t, d, s = folder.read()
    assert t.equals(before[0]) and d.equals(before[1])
    assert s["last"] == str(DAYS[0]) and s["missing"] == [] and s["failed"] == {str(DAYS[1]): "NotReady: no norms"}


def test_the_evening_is_read_from_the_minutes_of_massives_file(tmp_path, monkeypatch):
    monkeypatch.setattr(I, "WORK", tmp_path)
    x = pl.DataFrame([("SRC", DAYS[0], m, p, p, p, 1.0) for m, p in ((389, 100.0), (390, 101.0), (393, 102.0), (396, 103.0), (629, 104.0), (630, 999.0))],
                     schema=P.BARS, orient="row")  # fmt: skip
    I._write(x, tmp_path / "bars" / f"{DAYS[0]}.parquet", source="file", names=json.dumps(["SRC", "TWO"]))
    got = I.evening(DAYS[0], [NAMES["SRC"], NAMES["TWO"], replace(NAMES["PEER"], rank=700)])
    assert got["SRC"] == (104.0, 100.0, 3) and got["TWO"].last != got["TWO"].last and got["TWO"].active == 0 and "PEER" not in got


def test_the_releases_of_the_weeks_before_must_be_listed(tmp_path, monkeypatch):
    from veyra_live import facts_store

    f = facts_store.FilingFacts({"1"}, sec=object(), folder=tmp_path)
    asked = []
    monkeypatch.setattr(f, "catch_up", lambda again: asked.append(again) or [])
    end = datetime(2026, 12, 1, 16, tzinfo=NY)
    f._db.execute("INSERT INTO companies VALUES ('1', '2026-12-31T03:00:00+00:00')")  # its page tells 80 days, not enough for the first of December
    assert I._covered(f, end.date(), end) == "" and len(asked) == 1
    assert I._covered(f, end.date(), end) == "" and len(asked) == 1
    f.close()


def test_a_name_that_is_gone_since_is_in_the_map_of_a_past_day():
    from veyra_live.track_build import _until

    d = date
    x = pl.DataFrame({"security_id": ["HERE", "GONE", "OLD", "NEW"], "ticker": ["A", "B", "C", "D"], "start_date": [d(2020, 1, 1)] * 3 + [d(2026, 12, 1)],
                      "end_date": [d(2026, 12, 8), d(2026, 11, 30), d(2026, 10, 1), d(2026, 12, 8)]})  # fmt: skip
    y = _until(x, d(2026, 11, 20))
    assert y.filter(c("end_date") == y["end_date"].max())["security_id"].to_list() == ["HERE", "GONE"] and y.height == 3
    assert _until(x, d(2026, 12, 31)).equals(x)
