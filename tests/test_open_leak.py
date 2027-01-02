"""The look-ahead checks of alphas that decide at 09:25 (``leak``, ``real_leak``, ``timing``): cheats
are found, honest ones pass. ``open_ideas.py`` runs all of them on the real panel."""

import fnmatch
import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.research import leak, ops, timing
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
    clock = ((7, 0), (8, 0), (9, 24), (9, 26), (10, 0), (15, 0), (17, 0))
    day = [first + timedelta(days=int(k)) for k in rng.integers(0, span, n)]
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
    sec = rows.rename({"published": "accepted"}).with_columns(
        pl.col("known").alias("filed"), pl.lit("8-K").alias("form"), pl.lit("2.02,9.01").alias("items"))  # fmt: skip
    sec.drop("known").write_parquet(root / "clean/sec/filings.parquet")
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
    yield root, p, lambda: Ctx(p, fund=fund, snapshot=snap)
    L.close_worlds()
    config.DATA_DIR = old
    filings.FILINGS_PATH, filings.FILING_CIKS_PATH = paths


def _check(data, fn, at="open", cuts=CUTS):
    _, p, ctx = data
    return L.check(_alpha(fn, at), p, ctx(), cuts=cuts)


TABLES = ("eight_ks", "articles", "short_volume", "eight_ks_of_eight_oclock", "news_by_its_stamp",
          "eight_ks_by_known", "eight_ks_of_ten_oclock", "news_by_known", "news_of_0926",
          "short_volume_of_today", "tomorrows_news")  # fmt: skip


@pytest.mark.parametrize("name", [n for n in TABLES if n in {**O.HONEST, **O.HONEST_OPEN}])
def test_honest_use_of_tables_passes(data, name):
    assert _check(data, {**O.HONEST, **O.HONEST_OPEN}[name]) == []
    if name in O.HONEST:
        assert _check(data, O.HONEST[name], "close") == []


@pytest.mark.parametrize("name", [n for n in TABLES if n in O.CHEATS])
def test_cheats_with_tables_are_found(data, name):
    assert O.was_found(_check(data, O.CHEATS[name]))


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
    root, p, _ = data
    e = timing.events(p, "open", rel)
    close = timing.events(p, "close", rel)
    moved = 0
    for t in range(100, 160):
        d = p.dates[t].astype(object)
        n = timing.usable(pl.scan_parquet(root / rel), rel, d).select(pl.len()).collect().item()
        assert n == (e["_t"] <= t).sum()
        moved += (close["_t"] <= t).sum() - n
    assert (moved > 0) == (rel != "clean/finra/short_volume/*.parquet")


def test_what_counts_this_morning(data):
    _, p, _ = data
    e = timing.events(p, "open", "clean/benzinga/news_tickers.parquet", ["published", "known"])
    ny = e["published"].dt.convert_time_zone("America/New_York")
    today = p.dates[e["_t"].to_numpy()] == ny.dt.date().to_numpy()
    clock = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute()).to_numpy()
    session = np.isin(ny.dt.date().to_numpy(), p.dates)
    assert np.array_equal(today, session & (clock < 565))


def test_a_release_counts_from_the_morning_it_came_out(data):
    _, p, _ = data
    rows = timing.fund_rows(["eps_sue"]).sort("cik", "end")
    was = pl.read_parquet(config.DATA_DIR / timing.FUND).sort("cik", "end")
    late = (rows["avail"] - was["avail"]).dt.total_days().to_numpy()
    of = was.join(timing.releases(), left_on=["cik", "avail"], right_on=["cik", "known"], how="left",
                  maintain_order="left")  # fmt: skip
    ny = of["accepted"].dt.convert_time_zone("America/New_York")
    after = ((ny.dt.date() == of["avail"]) & (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute() >= 565))
    from_release = was["avail"] <= was["filed"]
    assert np.array_equal(late, (after & from_release).cast(int).to_numpy())
    assert 0 < late.sum() < len(late)


def test_days_with_two_releases_do_not_look_like_a_look_ahead(data):
    """One before 09:25 and one after it: the first counts, in the world that ends there too."""
    _, p, _ = data

    def idea(rows):
        def f(p, ctx):
            e = rows().with_columns(pl.col("cik").cast(pl.Int64).alias("_i"))
            return O._sum(p, O._rows(p, e["avail"]), e["_i"], e["value"])

        return f

    got = pl.read_parquet(config.DATA_DIR / "clean/sec/filings.parquet")
    d = got.with_columns(pl.col("accepted").dt.convert_time_zone("America/New_York").dt.time().alias("c"))
    early = pl.col("c") < pl.time(9, 25)
    two = d.group_by("cik", "filed").agg(early.any().alias("a"), early.all().alias("b"))
    assert two.filter(pl.col("a") & ~pl.col("b")).height > 100
    assert _check(data, idea(lambda: timing.fund_rows(["eps_sue"])), cuts=range(230, 242)) == []
    raw = lambda: pl.read_parquet(config.DATA_DIR / timing.FUND)  # noqa: E731
    assert O.was_found(_check(data, idea(raw), cuts=range(230, 242)))


def test_the_open_kind_has_its_own_fundamentals():
    p, snap, fund = leak.synthetic(T=60, N=10)
    own = np.full(p.ret.shape, 7.0)
    c = Ctx(p, fund=fund | {"eps_sue__open": own}, snapshot=snap)
    o = c.view("open")
    assert o.fund("eps_sue") is own and c.fund("eps_sue") is fund["eps_sue"]
    assert np.array_equal(o.fund("eps_q"), ops.delay(fund["eps_q"], 1), equal_nan=True)
    assert np.array_equal(o.fund("assets"), fund["assets"])
    assert o.fund("mcap") is o.mcap_now
    with pytest.raises(TooEarly):
        _ = o.r_1530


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


def test_every_table_the_check_cuts_has_a_rule_for_the_morning():
    """One that is only in ``real_leak.RULES`` would count a session later in silence."""
    fixed = {"static", "via", "fomc"}
    for pat, rule in L.RULES:
        if rule.kind in fixed:
            continue
        name = pat.replace("**", "x").replace("*", "x").replace("[", "").replace("]", "")
        assert any(fnmatch.fnmatch(name, q) for q, _ in timing.TABLES), pat
