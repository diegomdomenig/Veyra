"""The look-ahead checks of alphas that decide at 09:25 and at 15:45 (``leak``, ``real_leak``, ``timing``): cheats
are found, honest ones pass. ``open_ideas.py`` runs all of them on the real panel."""

import fnmatch
import sys
from datetime import UTC, date, datetime, time, timedelta
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.qa.nyse_calendar import cutoff_minute
from veyra.research import fund_ontime, leak, ops, timing
from veyra.research import real_leak as L
from veyra.research.alphas.base import Alpha, Ctx, TooEarly

sys.path.insert(0, str(Path(__file__).parent))
import open_ideas as O  # noqa: E402

T, N, CUTS = 300, 30, (220, 251)


def _alpha(fn, at="open"):
    return Alpha(f"lab_{fn.__name__}", "X", "-", "", fn, at=at)


# ---- made-up prices (``leak``)


@pytest.mark.parametrize("name", sorted(O.NO_TABLES & set(O.CHEATS)))
def test_cheats_are_found_on_made_up_prices(name):
    assert leak.check_alpha(_alpha(O.CHEATS[name]))


@pytest.mark.parametrize("name", sorted(O.NO_TABLES & set(O.HONEST)))
@pytest.mark.parametrize("at", ["close", "open"])
def test_one_function_passes_in_both_kinds(name, at):
    assert leak.check_alpha(_alpha(O.HONEST[name], at)) == []


@pytest.mark.parametrize("name", sorted(O.NO_TABLES & {*O.CHEATS_CLOSE, *O.HONEST_CLOSE}))
def test_the_closing_auction_on_made_up_prices(name):
    fn = {**O.CHEATS_CLOSE, **O.HONEST_CLOSE}[name]
    got = leak.check_alpha(_alpha(fn, "close"), same_day=True)
    assert bool(got) == (name in O.CHEATS_CLOSE), got


def test_the_morning_is_open_to_both_kinds():
    assert leak.check_alpha(_alpha(O.before_the_open)) == []
    assert leak.check_alpha(_alpha(O.before_the_open, "close")) == []


# ---- small tables (``real_leak``, ``timing``)


def _utc(d, hour, minute=0):
    t = datetime(d.year, d.month, d.day, hour, minute, tzinfo=config.NY)
    return t.astimezone(UTC)


@pytest.fixture(scope="module")
def data(tmp_path_factory):
    """(root, panel, context factory): articles, filings and releases at 7:00, 8:00, 10:00 ... of
    their day, also on weekends, and the fundamentals that the releases date."""
    from veyra.sec import filings

    root = tmp_path_factory.mktemp("open")
    p, snap, fund = leak.synthetic(T=T, N=N, seed=3)
    rng = np.random.default_rng(1)
    first, n = p.dates[1].astype(object), 9000
    span = (p.dates[-1] - p.dates[1]).astype(int)
    clock = ((7, 0), (8, 0), (9, 24), (9, 26), (10, 0), (15, 0), (15, 30), (15, 44), (15, 45),
             (15, 47), (17, 0))  # fmt: skip
    day = [first + timedelta(days=int(k)) for k in rng.integers(0, span, n)]  # (weekends too)
    at = [_utc(d, *clock[k]) for d, k in zip(day, rng.integers(0, len(clock), n), strict=True)]
    i = rng.integers(0, N, n)
    rows = pl.DataFrame({
        "id": np.arange(n), "security_id": [p.ids[k] for k in i], "cik": [f"{k:010d}" for k in i],
        "accn": [f"A{k}" for k in range(n)], "published": pl.Series(at, dtype=pl.Datetime("us", "UTC")),
        "n_tickers": np.ones(n, int), "value": rng.normal(0, 1, n),
    }).with_columns(filings.known_from(pl.col("published")).alias("known"))  # fmt: skip
    for folder in ("clean/benzinga", "clean/sec", "clean/alt", "clean/finra/short_volume"):
        (root / folder).mkdir(parents=True)
    rows.write_parquet(root / "clean/benzinga/news_tickers.parquet")
    on = pl.col("accepted").dt.convert_time_zone("America/New_York").dt.date().alias("filed")
    sec = rows.rename({"published": "accepted"}).with_columns(
        on, pl.lit("8-K").alias("form"), pl.lit("2.02,9.01").alias("items"))  # fmt: skip
    q = rows.sample(3000, seed=1).rename({"published": "accepted"}).with_columns(
        on, pl.lit("10-Q").alias("form"), pl.lit("").alias("items"), "Q" + pl.col("accn"))  # fmt: skip
    pl.concat([sec.drop("known"), q.select(sec.drop("known").columns)]).write_parquet(
        root / "clean/sec/filings.parquet")  # fmt: skip
    sec.with_columns(event_type=pl.lit("8k_2.02")).write_parquet(root / "clean/sec/events.parquet")
    rows.select("accn", "cik", "value", "id").join(sec.select("accn", "filed"), on="accn").write_parquet(
        root / "clean/sec/facts.parquet")  # fmt: skip
    rows.select("security_id", "known", "value").write_parquet(root / "clean/alt/unknown.parquet")
    rel = sec.group_by("cik", "known").agg(pl.col("value").first()).sort("cik", "known")
    some = rel.gather_every(4).with_columns(
        item=pl.lit("eps_sue"), end=pl.col("known") - timedelta(days=30),
        filed=pl.col("known") + timedelta(days=5), avail=pl.col("known"))  # fmt: skip
    rep = rel.gather_every(4, 1).with_columns(
        item=pl.lit("eps_sue"), end=pl.col("known") - timedelta(days=30),
        filed=pl.col("known") - timedelta(days=1), avail=pl.col("known"))  # fmt: skip
    rep = pl.concat([rep, q.group_by("cik", "filed").agg(pl.col("value").first()).select(
        "cik", (pl.col("filed") + timedelta(days=1)).alias("known"), "value",
        item=pl.lit("assets"), end=pl.col("filed") - timedelta(days=30), filed="filed",
        avail=pl.col("filed") + timedelta(days=1)).cast(dict(rep.schema))])  # fmt: skip
    pl.concat([some, rep]).write_parquet(root / "clean/sec/fundamentals.parquet")
    pl.DataFrame({
        "security_id": p.ids * T, "date": np.repeat(p.dates, N),
        "known": np.repeat(np.r_[p.dates[1:], p.dates[-1:] + np.timedelta64(1, "D")], N),
        "short_volume": rng.integers(1, 1000, N * T), "total_volume": np.full(N * T, 1000),
    }).write_parquet(root / "clean/finra/short_volume/2011.parquet")  # fmt: skip
    old, paths = config.DATA_DIR, (filings.FILINGS_PATH, filings.FILING_CIKS_PATH)
    config.DATA_DIR = root
    filings.FILINGS_PATH = root / "clean/sec/filings.parquet"
    filings.FILING_CIKS_PATH = root / "clean/sec/filing_ciks.parquet"  # not there
    yield root, p, lambda: O.IdeaCtx(p, fund=fund, snapshot=snap)
    L.close_worlds()
    config.DATA_DIR = old
    filings.FILINGS_PATH, filings.FILING_CIKS_PATH = paths


def _check(data, fn, at="open", cuts=CUTS):
    _, p, ctx = data
    return L.check(_alpha(fn, at), p, ctx(), cuts=cuts)


TABLES = ("eight_ks", "articles", "short_volume", "eight_ks_of_eight_oclock", "news_by_its_stamp",
          "eight_ks_by_known", "eight_ks_of_ten_oclock", "news_by_known", "news_of_0926",
          "short_volume_of_today", "tomorrows_news", "news_of_1535", "eight_ks_of_1535", "news_of_1547",
          "eight_ks_of_1547")  # fmt: skip


@pytest.mark.parametrize("name", [n for n in TABLES if n in {**O.HONEST, **O.HONEST_OPEN}])
def test_honest_use_of_tables_passes(data, name):
    assert _check(data, {**O.HONEST, **O.HONEST_OPEN}[name]) == []
    if name in O.HONEST:
        assert _check(data, O.HONEST[name], "close") == []


@pytest.mark.parametrize("name", [n for n in TABLES if n in O.CHEATS])
def test_cheats_with_tables_are_found(data, name):
    assert O.was_found(_check(data, O.CHEATS[name]))


@pytest.mark.parametrize("name", [n for n in (*TABLES, *sorted(O.NO_TABLES))
                                  if n in {**O.CHEATS_CLOSE, **O.HONEST_CLOSE}])  # fmt: skip
def test_the_closing_auction_in_the_world_of_1545(data, name):
    fn = {**O.CHEATS_CLOSE, **O.HONEST_CLOSE}[name]
    got = _check(data, fn, "close", range(225, 235))
    assert O.was_found(got) if name in O.CHEATS_CLOSE else got == []


@pytest.mark.parametrize("name", ["news_of_1535", "eight_ks_of_1535", "last_quarter_of_an_hour",
                                  "fields_of_1530"])  # fmt: skip
def test_an_alpha_of_1530_may_not_use_1545(data, name):
    """The library's context has no ``on_time``: its alphas are held to 15:30 as ever."""
    _, p, ctx = data
    c = ctx()
    plain = Ctx(p, fund=c._fund, snapshot=c._snapshot)
    got = L.check(_alpha(O.HONEST_CLOSE[name], "close"), p, plain, cuts=range(225, 235))
    assert O.was_found(got) and "15:30" in got[0]


@pytest.mark.parametrize("name", sorted(O.NO_TABLES & set(O.CHEATS)))
def test_cheats_with_prices_are_found_in_the_world_too(data, name):
    assert O.was_found(_check(data, O.CHEATS[name]))


@pytest.mark.parametrize("name", sorted(O.NO_TABLES & set(O.HONEST)))
def test_honest_use_of_prices_passes_in_the_world_too(data, name):
    assert _check(data, O.HONEST[name]) == []
    assert _check(data, O.HONEST[name], "close") == []


REAL = ("clean/benzinga/news_tickers.parquet", "clean/sec/events.parquet", "clean/alt/unknown.parquet",
        "clean/sec/filings.parquet", "clean/finra/short_volume/*.parquet")  # fmt: skip


@pytest.mark.parametrize("rel", [*REAL, "clean/sec/facts.parquet", "clean/sec/fundamentals.parquet"])
def test_an_idea_and_the_check_go_by_the_same_rule(data, rel):
    """The rows ``events`` lays on a row up to t are those ``usable`` leaves in the world of t."""
    root, p, ctx = data
    e = timing.events(p, "open", rel)
    close = timing.events(p, "close", rel)
    before = timing.events(p, "close_1530", rel)
    sooner = 0
    moved = 0
    for t in range(100, 160):
        d = p.dates[t].astype(object)
        n = timing.usable(pl.scan_parquet(root / rel), rel, d).select(pl.len()).collect().item()
        assert n == (e["_t"] <= t).sum()
        moved += (close["_t"] <= t).sum() - n
        for kind, rows in ((ctx(), close), (Ctx(p), before)):
            w = L.World(p, kind, t, True)
            assert w.cut_table(pl.scan_parquet(root / rel), rel).select(pl.len()).collect().item() == (
                rows["_t"] <= t).sum()  # fmt: skip
            w.close()
        sooner += (close["_t"] <= t).sum() - (before["_t"] <= t).sum()
    assert (moved > 0) == (rel != "clean/finra/short_volume/*.parquet")
    assert (sooner > 0) == (rel not in ("clean/finra/short_volume/*.parquet", "clean/alt/unknown.parquet"))


def test_what_counts_this_morning(data):
    _, p, _ = data
    e = timing.events(p, "open", "clean/benzinga/news_tickers.parquet", ["published", "known"])
    ny = e["published"].dt.convert_time_zone("America/New_York")
    today = p.dates[e["_t"].to_numpy()] == ny.dt.date().to_numpy()
    clock = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute()).to_numpy()
    session = np.isin(ny.dt.date().to_numpy(), p.dates)
    assert np.array_equal(today, session & (clock < 565))


def test_what_counts_this_evening(data):
    _, p, _ = data
    e = timing.events(p, "close", "clean/benzinga/news_tickers.parquet", ["published"])
    ny = e["published"].dt.convert_time_zone("America/New_York")
    clock = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute()).to_numpy()
    end = np.array([cutoff_minute(d) + 15 for d in ny.dt.date()])
    session = np.isin(ny.dt.date().to_numpy(), p.dates)
    today = p.dates[e["_t"].to_numpy()] == ny.dt.date().to_numpy()
    assert np.array_equal(today, session & (clock < end)) and (clock[today] >= 930).sum() > 50


def _first_day(accepted, filed, at):
    """The rule in plain words: the first day whose decision comes after the time, not before the
    filing date."""
    ny = accepted.astimezone(config.NY)
    cutoff = 565 if at == "open" else cutoff_minute(ny.date()) + 15  # (12:45 on a half day)
    after = ny.hour * 60 + ny.minute >= cutoff
    return max(filed, ny.date() + timedelta(days=int(after)))


@pytest.mark.parametrize("at", ["open", "close"])
def test_a_report_counts_from_its_acceptance(data, at):
    f = pl.read_parquet(config.DATA_DIR / "clean/sec/filings.parquet").filter(pl.col("form") == "10-Q")
    last = f.group_by("cik", "filed").agg(pl.col("accepted").max())
    last = {(c, d): a for c, d, a in last.iter_rows()}
    got = fund_ontime.rows(["assets"], at)
    assert got.height > 2000
    want = [_first_day(last[c, d], d, at) for c, d in zip(got["cik"], got["filed"], strict=True)]
    assert got["avail"].to_list() == want
    assert set((got["avail"] - got["filed"]).dt.total_days()) == {0, 1}


@pytest.mark.parametrize(("stamp", "filed", "close", "open_"), [
    ((6, 16, 29), 6, 7, 7),  # after 15:45: both the day after
    ((6, 15, 45), 6, 7, 7),
    ((6, 15, 44), 6, 6, 7),
    ((6, 10, 0), 6, 6, 7),
    ((6, 9, 24), 6, 6, 6),
    ((6, 18, 5), 7, 7, 7),  # after 17:30 it has the next day's date, and is out that morning
    ((2, 21, 0), 5, 5, 5),  # on a Friday evening: Monday
    ((7, 0, 0), 7, 8, 8),  # a date, not a time
    ((1, 12, 0), 7, 8, 8),  # held back: four business days
    ((9, 11, 0), 7, 9, 10),  # accepted after its date
    (None, 7, 8, 8),
])  # fmt: skip
def test_odd_times_of_acceptance(monkeypatch, stamp, filed, close, open_):
    """Days of March 2018 (the 5th is a Monday)."""
    from veyra.sec import filings

    day = date(2018, 3, filed)
    a = None if stamp is None else _utc(date(2018, 3, stamp[0]), *stamp[1:])
    root = config.DATA_DIR / "none"
    f = pl.DataFrame({"accn": ["A"], "cik": ["1"], "filed": [day], "form": ["10-Q"], "items": [""],
                      "accepted": pl.Series([a], dtype=pl.Datetime("us", "UTC"))})  # fmt: skip
    monkeypatch.setattr(filings, "FILINGS_PATH", config.DATA_DIR)
    monkeypatch.setattr(filings, "FILING_CIKS_PATH", root)
    monkeypatch.setattr(pl, "scan_parquet", lambda *a, **k: f.lazy())
    lf = pl.LazyFrame({"cik": ["1"], "item": ["assets"], "filed": [day],
                       "avail": [day + timedelta(days=1)]})  # fmt: skip
    for at, want in (("close", close), ("open", open_)):
        assert fund_ontime.on_time(lf, at).collect()["_day"].to_list() == [date(2018, 3, want)]


@pytest.mark.parametrize("at", ["open", "close"])
def test_a_release_counts_from_its_acceptance(data, at):
    """Of two releases on a day the last one's time counts: it may be the one with the numbers."""
    from veyra.sec.filings import known_from

    rows = fund_ontime.rows(["eps_sue"], at)
    f = pl.read_parquet(config.DATA_DIR / "clean/sec/filings.parquet").filter(pl.col("form") == "8-K")
    f = f.group_by("cik", known_from(pl.col("accepted")).alias("known")).agg(pl.col("accepted").max())
    last = {(c, d): a for c, d, a in f.iter_rows()}
    was = pl.read_parquet(config.DATA_DIR / timing.FUND).filter(pl.col("item") == "eps_sue")
    was = was.filter(pl.col("avail") <= pl.col("filed"))
    got = {(c, e): a for c, e, a in rows.select("cik", "end", "avail").iter_rows()}
    moved, p = 0, data[1]

    def p_row(day):
        return np.searchsorted(p.dates, np.datetime64(day))

    for c, e, d in was.select("cik", "end", "avail").iter_rows():
        first = last[c, d].astimezone(config.NY).date()
        day = _first_day(last[c, d], d if at == "open" else first, at)
        assert p_row(got[c, e]) == p_row(day)
        moved += got[c, e] != d
    assert 0 < moved < was.height


def test_a_release_of_the_last_quarter_of_an_hour_is_the_latest_one(data):
    """``earnings_ann`` of a release at 15:30 or 15:44 is that day's number from its close on."""
    from veyra.sec.fundamentals import asof

    rel = fund_ontime.releases()
    lf = rel.lazy().select(
        "cik", pl.lit("earnings_ann").alias("item"), pl.col("known").alias("end"),
        pl.col("known").cast(pl.Int32).cast(pl.Float64).alias("value"),
        (pl.col("known") - timedelta(days=1)).alias("filed"), pl.col("known").alias("avail"),
    )  # fmt: skip
    p, ny = data[1], rel["accepted"].dt.convert_time_zone("America/New_York")
    got = fund_ontime._dated(lf, "close")
    x = asof(got, "earnings_ann", p.dates, [f"{k:010d}" for k in range(p.N)])[0]
    late = rel.with_columns(ny.dt.date().alias("day")).filter(
        ny.dt.time().is_between(time(15, 30), time(15, 45), closed="left"),
        pl.col("known") > pl.col("day"), pl.col("day").is_in(p.dates.astype(object).tolist()),
    )  # fmt: skip
    assert late.height > 100
    for c, d in late.select("cik", "day").iter_rows():
        if cutoff_minute(d) == 930:  # (not a half day)
            assert x[p.index(d), int(c)] == (d - date(1970, 1, 1)).days


@pytest.mark.parametrize("item", ["eps_sue", "assets"])
@pytest.mark.parametrize("at", ["open", "close"])
def test_on_time_rows_pass_and_earlier_ones_are_found(data, item, at):
    """Also on days with one release before 09:25 and one after it."""

    def idea(rows):
        def f(p, ctx):
            e = rows().filter(pl.col("item") == item).with_columns(pl.col("cik").cast(pl.Int64).alias("_i"))
            return O._sum(p, O._rows(p, e["day"]), e["_i"], e["value"])

        return f

    cuts = range(230, 242)
    honest = idea(lambda: fund_ontime.rows([item], at).with_columns(pl.col("avail").alias("day")))
    assert _check(data, honest, at, cuts) == []
    raw = pl.read_parquet(config.DATA_DIR / timing.FUND).clear()
    early = "filed" if item == "assets" else "avail"  # on the day itself, whatever the hour
    cheat = idea(lambda: pl.read_parquet(config.DATA_DIR / timing.FUND).select(
        *raw.columns, pl.col(early).alias("day")))  # fmt: skip
    if item == "assets" or at == "open":
        assert O.was_found(_check(data, cheat, at, cuts))


def test_a_stock_that_changed_companies_reads_the_same_reports_as_before():
    """The span of a CIK is in days of the table's own ``avail`` (Praxair's last report came on the
    last day before Linde's span and counted from the first day after its own)."""
    d = date(2018, 11, 9)
    rows = pl.DataFrame({"cik": ["0000000001", "0000000002"], "value": [1.0, 2.0],
                         "avail": [d, d + timedelta(days=5)],
                         "_was": [d + timedelta(days=1), d + timedelta(days=5)]})  # fmt: skip
    who = [[("0000000001", None, d), ("0000000002", d, None)], [("0000000001", None, None)], []]
    ciks, (got,) = fund_ontime._bounded(who, rows)
    of = {k: got.filter(pl.col("cik").is_in([c for c, _, _ in bs]))["value"].to_list()
          for k, bs in enumerate(ciks)}  # fmt: skip
    assert of == {0: [2.0], 1: [1.0], 2: []}


def test_each_kind_has_its_own_fundamentals():
    p, snap, fund = leak.synthetic(T=60, N=10)
    own = np.full(p.ret.shape, 7.0)
    fund = {k: v for k, v in fund.items() if not k.endswith("__open")}
    for cls in (Ctx, O.IdeaCtx):
        c = cls(p, fund=fund | {"assets__open": own, "assets__close": own + 1}, snapshot=snap)
        o = c.view("open")
        assert o.fund("assets") is own
        assert (c.fund("assets")[0, 0] == 8) == c.on_time  # without the flag what it always was
        assert np.array_equal(o.fund("equity"), ops.delay(fund["equity"], 1), equal_nan=True)
        assert c.fund("equity") is fund["equity"]
        assert o.fund("mcap") is o.mcap_now
        q = snap["q_1545" if c.on_time else "q_1530"]
        assert np.array_equal(c.mcap_now, fund["mcap"] * q, equal_nan=True)
        assert c.r_now is snap["r_1545" if c.on_time else "r_1530"]
        assert c.logp_now is snap["logp_1545" if c.on_time else "logp_1530"]
        with pytest.raises(TooEarly):
            _ = o.r_1530
        with pytest.raises(TooEarly):
            o.snap("last_1545")


def test_the_library_keeps_its_fundamentals(monkeypatch):
    """The evaluator's styles are computed by library code, with the idea's context or not."""
    p, snap, fund = leak.synthetic(T=60, N=10)
    c = O.IdeaCtx(p, fund=fund | {"assets__close": fund["assets"] * 2}, snapshot=snap)
    library = {"__name__": "veyra.research.risk"}
    exec("def f(c):\n    return c.fund('assets'), c.mcap_1530", library)  # noqa: S102
    for x in (c, c.view("open")):
        assert library["f"](c)[0] is fund["assets"]
        assert x.fund("assets") is not fund["assets"]
    assert "mcap_1530" in c._cache and "mcap_1530_on_time" not in c._cache
    _ = c.mcap_1530
    assert "mcap_1530_on_time" in c._cache


def test_a_macro_value_replaced_at_ten_stays_until_the_next_morning(monkeypatch):
    from veyra.macro import asof as A

    day = [date(2018, 3, k) for k in range(5, 10)]
    v = pl.DataFrame({
        "series_id": ["X"] * 2, "date": [date(2018, 1, 1)] * 2, "value": [1.0, 2.0],
        "realtime_start": [date(2018, 2, 1), day[2]], "realtime_end": [day[1], date(9999, 12, 31)],
        "known": [date(2018, 2, 1), day[2]], "known_end": [day[2], None],
    })  # fmt: skip
    monkeypatch.setattr(A, "load", lambda s: v)
    days = np.array(day, dtype="datetime64[D]")
    monkeypatch.setattr(timing, "_morning_series", lambda: pl.Series([], dtype=pl.String))
    assert timing.macro(days, "open", "X").tolist() == [1, 1, 1, 2, 2]
    monkeypatch.setattr(timing, "_morning_series", lambda: pl.Series(["X"]))
    assert timing.macro(days, "open", "X").tolist() == [1, 1, 2, 2, 2]


@pytest.mark.parametrize("at", ["open", "close"])
def test_row_of(at):
    days = np.array(["2018-03-01", "2018-03-02", "2018-03-05"], dtype="datetime64[D]")  # Thu, Fri, Mon
    known = ["2018-03-02", "2018-03-02", "2018-03-03", "2018-03-05", "2018-03-06", "2018-02-01"]
    stamp = [_utc(date(2018, 3, 2), 9, 24), _utc(date(2018, 3, 2), 9, 25), _utc(date(2018, 3, 2), 18),
             None, None, None]  # fmt: skip
    want = {"close": [1, 1, 2, 2, 3, 0], "open": [1, 2, 2, 3, 3, 0]}[at]
    assert timing.row_of(days, np.array(known, dtype="datetime64[D]"),
                         pl.Series(stamp, dtype=pl.Datetime("us", "UTC")), at).tolist() == want  # fmt: skip


def test_what_came_out_at_1535_belongs_to_the_day():
    days = np.array(["2018-03-01", "2018-03-02", "2018-03-05", "2018-07-03"], dtype="datetime64[D]")
    fri, half = date(2018, 3, 2), date(2018, 7, 3)  # (an early close)
    stamp = [_utc(fri, 15, 29), _utc(fri, 15, 30), _utc(fri, 15, 44), _utc(fri, 15, 45), _utc(half, 12, 44),
             _utc(half, 12, 45), _utc(fri, 15, 35)]  # fmt: skip
    # (the day after, the session after, and one put in a week later)
    known = ["2018-03-02", "2018-03-03", "2018-03-05", "2018-03-05", "2018-07-04", "2018-07-05", "2018-03-12"]
    known, stamp = np.array(known, dtype="datetime64[D]"), pl.Series(stamp, dtype=pl.Datetime("us", "UTC"))
    assert timing.row_of(days, known, stamp, "close").tolist() == [1, 1, 1, 2, 3, 4, 3]
    assert timing.row_of(days, known, stamp, "close_1530").tolist() == [1, 2, 2, 2, 4, 4, 3]


def test_every_table_the_check_cuts_has_a_rule_for_the_morning():
    """One that is only in ``real_leak.RULES`` would count a session later in silence."""
    fixed = {"static", "via", "fomc"}
    for pat, rule in L.RULES:
        if rule.kind in fixed:
            continue
        name = pat.replace("**", "x").replace("*", "x").replace("[", "").replace("]", "")
        assert any(fnmatch.fnmatch(name, q) for q, _ in timing.TABLES), pat
