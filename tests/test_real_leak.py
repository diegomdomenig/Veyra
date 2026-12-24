"""``veyra.research.real_leak`` on small temporary tables: seeded look-ahead faults must be
found, clean alphas must pass, and nothing may be written into the data root."""

import dataclasses
import sys
import types
from datetime import UTC, date, datetime

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.research import leak, ops
from veyra.research import real_leak as L
from veyra.research.alphas.base import Alpha, Ctx

T, N, CUTS = 300, 30, (220, 251)


@pytest.fixture(scope="module")
def data(tmp_path_factory):
    """(root, panel, context factory): random prices and a few tables on their sessions."""
    root = tmp_path_factory.mktemp("data")
    p, snap, fund = leak.synthetic(T=T, N=N, seed=3)
    rng = np.random.default_rng(1)
    days = p.dates.astype("datetime64[D]").astype(object)
    n = 6000
    k = rng.integers(1, T, n)  # the session from which a row may be used
    ids = [p.ids[i] for i in rng.integers(0, N, n)]
    rows = pl.DataFrame(
        {
            "accn": [f"A{i}" for i in range(n)],
            "security_id": ids,
            "filed": [days[t - 1] for t in k],
            "period": [days[max(t - 40, 0)] for t in k],
            "known": [days[t] for t in k],
            "value": rng.normal(0, 1, n),
        }
    )
    (root / "clean/sec").mkdir(parents=True)
    (root / "clean/alt/fda").mkdir(parents=True)
    rows.write_parquet(root / "clean/sec/notes.parquet")
    rows.drop("known").write_parquet(root / "clean/sec/undated.parquet")
    rows.with_columns(
        pl.when(pl.col("value") > 0).then(pl.lit("Terminated")).otherwise(pl.lit("Ongoing"))
        .alias("status"),
        pl.lit(None, pl.Date).alias("termination_date"),
    ).write_parquet(root / "clean/alt/fda/recalls.parquet")  # fmt: skip
    # daily bars of the panel's own names
    t, i = np.meshgrid(np.arange(T), np.arange(N), indexing="ij")
    (root / "clean/bars/2011").mkdir(parents=True)
    pl.DataFrame(
        {
            "date": pl.Series([days[a] for a in t.ravel()]),
            "security_id": [p.ids[a] for a in i.ravel()],
            "close_clean": p.close.ravel().astype(np.float64),
            "ret": p.ret.ravel(),
            "volume": p.volume.ravel().astype(np.float64),
        }
    ).write_parquet(root / "clean/bars/2011/part-0.parquet")
    old = config.DATA_DIR
    config.DATA_DIR = root
    yield root, p, lambda: Ctx(p, fund=fund, snapshot=snap)
    L.close_worlds()
    config.DATA_DIR = old


def _notes(name="clean/sec/notes.parquet"):
    return pl.scan_parquet(config.DATA_DIR / name)


def _place(p, df, col, shift=0):
    """(T, N) sum of ``value`` over the last 5 sessions, each row on its ``col`` session."""
    pos = {s: j for j, s in enumerate(p.ids)}
    r = np.searchsorted(p.dates, df[col].to_numpy().astype("datetime64[D]")) - shift
    c = np.array([pos[s] for s in df["security_id"]], dtype=int)
    ok = (r >= 0) & (r < p.T)
    x = np.zeros((p.T, p.N))
    np.add.at(x, (r[ok], c[ok]), df["value"].to_numpy()[ok])
    return ops.ts_sum(x, 5, 1)


def _check(data, fn, name="r2_x", **kw):
    _, p, ctx = data
    kw.setdefault("cuts", CUTS)
    return L.check(Alpha(name, "D", "-", "", fn), p, ctx(), **kw)


# ---- clean alphas


def test_clean_table_alpha_passes(data):
    info = {}
    assert _check(data, lambda p, c: _place(p, _notes().collect(), "known"), info=info) == []
    assert info["read"] == {"clean/sec/notes.parquet": "known"}
    assert info["compared"] > 10_000


def test_clean_price_alphas_pass(data):
    def f(p, c):
        x = c.r_1530 + ops.delay(ops.ts_mean(p.ret, 21, 10), 1) + c.fund("equity") * 1e-12
        return ops.cs_rank(x, p.primary)

    assert _check(data, f) == []
    # an alpha that decides at the close may use the close
    assert _check(data, lambda p, c: ops.ts_mean(p.ret, 5, 3), name="dx_x") == []


def test_ranks_within_the_day_are_no_leak(data):
    def f(p, c):
        x = ops.delay(ops.ts_std(p.ret, 21, 10), 1)
        return (x - np.nanmean(x, axis=1, keepdims=True)) / np.nanstd(x, axis=1, keepdims=True)

    assert _check(data, f) == []


# ---- seeded faults


def _full_sample_z(p, c):
    x = ops.delay(ops.ts_mean(p.ret, 21, 10), 1)
    return (x - np.nanmean(x, axis=0)) / np.nanstd(x, axis=0)


def _next_month_refit(p, c):
    x = np.full(p.ret.shape, np.nan)
    for r in range(0, p.T, 21):  # the mean of the month that starts at the refit
        x[r : r + 21] = np.nanmean(p.ret[r : r + 21], axis=0)
    return x


def _count_without_date(p, c):
    n = _notes().group_by("security_id").len().collect()
    v = dict(zip(n["security_id"], n["len"], strict=True))
    return np.tile(np.array([v.get(s, 0) for s in p.ids], dtype=float), (p.T, 1))


@pytest.mark.parametrize(
    "fault",
    [
        lambda p, c: _place(p, _notes().collect(), "filed"),
        lambda p, c: _place(p, _notes().collect(), "period"),
        lambda p, c: _place(p, _notes().collect(), "known", shift=1),
        lambda p, c: _place(p, pl.read_parquet(config.DATA_DIR / "clean/sec/notes.parquet",
                                               columns=["security_id", "filed", "value"]), "filed"),
        _full_sample_z,
        _next_month_refit,
        _count_without_date,
        lambda p, c: ops.ts_mean(p.ret, 5, 3),
        lambda p, c: 1.0 / c.q_1530,
        lambda p, c: c.fund("mcap"),
        lambda p, c: np.vstack([p.ret[1:], np.full((1, p.N), np.nan)]),
    ],
    ids=["filed", "period", "one_day", "filed_by_columns", "full_sample_z", "refit",
         "join_without_date", "close_at_1530", "q_1530", "mcap_at_close", "tomorrow"],
)  # fmt: skip
def test_seeded_faults_are_found(data, fault):
    out = _check(data, fault)
    assert out and all(s.startswith("look-ahead:") for s in out), out


def test_todays_value_of_a_column(data):
    def f(p, c):
        d = _notes("clean/alt/fda/recalls.parquet").filter(pl.col("status") == "Terminated")
        return _place(p, d.collect(), "known")

    assert _check(data, f)[0].startswith("look-ahead:")


def test_a_bar_read_from_disk_moves_with_the_panel(data):
    """Row c's bar is not known at 15:30; lagged by a session it is, and the return to 15:30
    built from it is the panel's."""

    def bars(p, col):
        d = pl.read_parquet(config.DATA_DIR / "clean/bars/2011/part-0.parquet")
        w = d.pivot(on="security_id", index="date", values=col)
        w = pl.DataFrame({"date": p.dates}).join(w, on="date", how="left")
        return w.select(p.ids).to_numpy()

    assert _check(data, lambda p, c: ops.delay(bars(p, "ret"), 1)) == []
    assert _check(data, lambda p, c: bars(p, "volume"))[0].startswith("look-ahead:")

    def to_1530(p, c):
        x = (1 + bars(p, "ret")) * c.snap("last_1530") / bars(p, "close_clean") - 1
        return np.round(x, 6)

    assert _check(data, to_1530, rtol=1e-3) == []


# ---- caches


def _module(tmp_path, monkeypatch, root):
    """A module as the alpha modules are: a cache folder constant and a cache in memory."""
    src = """
import numpy as np, polars as pl
from veyra import config
from veyra.research import panel as P
ROOT = P.research_dir() / "fake"
_FRAME = {}

def on_disk(p):
    f = ROOT / "all.npy"  # the fault: the key does not name the panel
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        np.save(f, np.nancumsum(p.ret[::-1], axis=0)[::-1])
    return np.load(f)[: p.T]

def in_memory():
    if "x" not in _FRAME:
        _FRAME["x"] = pl.read_parquet(config.DATA_DIR / "clean/sec/notes.parquet")
    return _FRAME["x"]
"""
    f = tmp_path / "fake_cache.py"
    f.write_text(src)
    m = types.ModuleType("veyra.research.fake_cache")
    m.__file__ = str(f)
    monkeypatch.setitem(sys.modules, m.__name__, m)
    monkeypatch.setattr("veyra.research.panel.research_dir", L._RESEARCH_DIR)
    exec(compile(src, str(f), "exec"), m.__dict__)
    assert root in m.ROOT.parents
    return m


def test_caches_do_not_hide_a_leak_and_nothing_is_written(data, tmp_path, monkeypatch):
    root, p, ctx = data
    m = _module(tmp_path, monkeypatch, root)
    before = sorted(root.rglob("*"))
    a = Alpha("r2_x", "D", "-", "", lambda p, c: m.on_disk(p))
    assert L.check(a, p, ctx(), cuts=CUTS)[0].startswith("look-ahead:")
    assert sorted(root.rglob("*")) == before
    # stored by an earlier evaluation: still found
    m.on_disk(p)
    after = sorted(root.rglob("*"))
    assert len(after) > len(before)
    assert L.check(a, p, ctx(), cuts=CUTS)[0].startswith("look-ahead:")
    assert sorted(root.rglob("*")) == after
    assert root / "research" / f"u{config.UNIVERSE_SIZE}" / "fake" == m.ROOT
    # the frame kept in memory: clean when used by its date, found when not
    assert _check(data, lambda p, c: _place(p, m.in_memory(), "known")) == []
    assert _check(data, lambda p, c: _place(p, m.in_memory(), "filed"))
    assert m._FRAME == {}


def test_stale_store_is_not_called_a_leak(data, tmp_path, monkeypatch):
    _, p, ctx = data
    clean = lambda p, c: ops.delay(ops.ts_mean(p.ret, 21, 10), 1)  # noqa: E731
    raw = clean(p, None)
    raw[100, :3] += 1.0
    out = L.check(Alpha("r2_x", "D", "-", "", clean), p, ctx(), raw=raw, cuts=CUTS)
    assert out and all(s.startswith("stale:") for s in out)


def test_a_write_into_the_data_root_is_refused(data):
    root, _, _ = data

    def f(p, c):
        pl.DataFrame({"a": [1]}).write_parquet(root / "junk.parquet")
        return p.ret

    assert _check(data, f, raw=data[1].ret)[0].startswith("error:")
    assert not (root / "junk.parquet").exists()


# ---- what cannot be tested, and errors


def test_untestable_and_errors(data):
    out = _check(
        data, lambda p, c: _place(p, _notes("clean/sec/undated.parquet").collect(), "filed")
    )
    assert out == ["untestable: reads clean/sec/undated.parquet without a date of knowledge"]
    assert _check(data, lambda p, c: np.zeros(p.ret.shape))[0].startswith("untestable:")
    assert _check(data, lambda p, c: 1 / 0)[0].startswith("error:")
    assert _check(data, lambda p, c: p.ret[:, :3])[0].startswith("error:")
    assert pl.scan_parquet is L._SCAN and np.load is L._NP_LOAD  # everything put back


def test_explain_names_the_input(data):
    _, p, ctx = data
    out = L.explain(lambda p, c: _place(p, _notes().collect(), "filed"), p, ctx(), CUTS[0])
    assert any("notes.parquet left whole: 0 differ" in s for s in out)


# ---- the rules


def _world(data, same_day=True):
    _, p, ctx = data
    return L.World(p, ctx(), CUTS[0], same_day)


def test_rules_by_kind(data):
    w = _world(data)
    d = w.day
    late, noon = (datetime(d.year, d.month, d.day, h, tzinfo=UTC) for h in (23, 16))
    f = pl.LazyFrame(
        {"accn": list("abcd"), "filed": [date(2011, 1, 3), d, d, date(2030, 1, 1)],
         "accepted": [None, late, noon, None]},
        schema_overrides={"accepted": pl.Datetime("us", "UTC")},
    )  # fmt: skip
    kept = w.cut_table(f, "clean/sec/filings.parquet").collect()["accn"].to_list()
    assert kept == ["a", "c"]
    w._early = pl.Series(["c"])
    kept = w.cut_table(f.drop("accepted"), "clean/sec/facts.parquet").collect()["accn"].to_list()
    assert kept == ["a", "c"]
    v = pl.LazyFrame(
        {"known": [date(2011, 1, 3), date(2030, 1, 1), date(2030, 1, 1)],
         "known_end": [date(2030, 1, 1)] * 3, "known_est": [None, date(2011, 1, 3), None],
         "backfill": [False, True, False], "value": [1.0, 2.0, 3.0]}
    )  # fmt: skip
    got = w.cut_table(v, "clean/macro/vintages.parquet").collect()
    assert got["value"].to_list() == [1.0, 2.0] and got["known_end"].null_count() == 2
    s = pl.LazyFrame({"known": [d], "effective": [date(2030, 1, 1)], "trade_day": [d]})
    got = w.cut_table(s, "clean/sec/events_sp500.parquet").collect()
    assert got["trade_day"][0] is None and got["effective"][0] == date(2030, 1, 1)
    assert w.cut_table(f.select("accn"), "clean/other.parquet") is not None
    assert w.unmapped == {"clean/other.parquet"}
    w.close()


def test_session_columns(data):
    w = _world(data)
    f = pl.LazyFrame({"security_id": ["S1", "S1"], "session_date": [w.day, date(2011, 1, 3)],
                      "last_1530": [10.0, 9.0], "close": [11.0, 9.5], "volume": [100.0, 90.0],
                      "volume_post": [5.0, 4.0]})  # fmt: skip
    got = w.cut_table(f, "clean/intraday/daily_features.parquet").collect()
    assert got.row(1) == f.collect().row(1)
    assert got["last_1530"][0] == 10.0 and got["volume"][0] != 100.0
    assert got["close"][0] == pytest.approx(11.0 * w.factor()[1])
    w.close()
    w = _world(data, same_day=False)  # at the close: only what trades later is unknown
    got = w.cut_table(f, "clean/intraday/daily_features.parquet").collect()
    assert got["volume"][0] == 100.0 and got["volume_post"][0] != 5.0
    w.close()


def test_share_classes_of_one_company_move_with_their_own_close(data, monkeypatch):
    _, p, ctx = data
    co = np.tile(np.arange(N, dtype=np.int32), (T, 1))
    co[:, 1] = 0
    q = dataclasses.replace(p, company=co)
    mcap = np.ones((T, N), dtype=np.float32)
    monkeypatch.setitem(L._MCAPS, id(q), (q, mcap))
    w = L.World(q, ctx(), 220, True)
    out = w.one_company(np.full((w.T, N), 7.0))
    assert np.allclose(out[220, :2], w.factor()[:2])
    assert (out[220, 2:] == 7).all() and (out[:220] == 7).all()
    w.close()


def test_default_cuts_are_in_the_research_years(data):
    _, p, _ = data
    dates = leak.sessions("2010-01-04", 3500)
    q = types.SimpleNamespace(dates=dates, T=len(dates), index=lambda d: int(
        np.searchsorted(dates, np.datetime64(d), side="right")) - 1)  # fmt: skip
    for seed in range(5):
        a, b = (dates[c] for c in L.default_cuts(q, seed))
        assert np.datetime64("2012-01-03") <= a < b <= np.datetime64("2021-12-31")
        assert dates[L.default_cuts(q, seed)[0] + 1].astype("datetime64[M]") != a.astype(
            "datetime64[M]"
        )
    assert all(0 < c < T - 1 for c in L.default_cuts(p))
