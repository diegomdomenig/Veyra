"""``veyra.research.real_leak`` on small temporary tables: seeded look-ahead faults must be
found, clean alphas must pass, and nothing may be written into the data root."""

import contextlib
import dataclasses
import functools
import gzip
import pickle
import sqlite3
import subprocess
import sys
import types
from datetime import UTC, date, datetime, timedelta

import numpy as np
import polars as pl
import pytest
from numpy import load
from polars import read_csv, read_parquet, scan_parquet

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


@pytest.mark.parametrize("order", ["C", "F"])
def test_a_world_keeps_the_order_of_the_numbers_in_memory(data, order):
    """A mean over a row of single precision rounds by the order in which its numbers are added."""
    _, p, ctx = data
    w = L.World(p, ctx(), 220, True)
    for n in (T, 5000):  # (small arrays are copied, large ones go through a file)
        x = np.asarray(np.ones((T, n), np.float32), order=order)
        y = w.rows(x, "x")
        assert y.flags[f"{order}_CONTIGUOUS"] and np.array_equal(y[:221], x[:221])
    w.close()


def test_rounding_of_single_precision_is_no_leak_and_a_small_leak_is():
    """0.557536 against 0.557542 in one score of 7 million (auditor C); a millionth of tomorrow's
    return on top of an industry code changes the order and counts."""
    rng = np.random.default_rng(0)
    full = rng.normal(0, 1, (50, 2000)).astype(np.float32)
    cells = np.ones(full.shape, bool)
    near = full * (1 + rng.normal(0, 1e-5, full.shape).astype(np.float32))
    assert L.compare(full, near, cells) is None
    codes = np.repeat(np.arange(100.0), 20)[None] + 1e-6 * rng.normal(0, 1, full.shape)
    other = np.repeat(np.arange(100.0), 20)[None] + 1e-6 * rng.normal(0, 1, full.shape)
    assert L.compare(codes, other, cells) is not None
    moved = full.copy()
    moved[30, 7] += 0.001  # a thousandth of the row's spread in one score
    assert L.compare(full, moved, cells).cells == 1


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

def as_table(p):
    f = ROOT / "own.parquet"
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        in_memory().write_parquet(f)
    return pl.read_parquet(f)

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
    # a table kept on disk is built again in each world
    assert _check(data, lambda p, c: _place(p, m.as_table(p), "known")) == []
    assert {x.kind for x in _check(data, lambda p, c: _place(p, m.as_table(p), "filed"))} == {
        L.LOOK_AHEAD
    }
    assert m._FRAME == {}


def test_a_module_first_imported_in_a_world_does_not_keep_it(data, tmp_path, monkeypatch):
    """Its cache folder was that of the first cut for good: the tables of that cut answered at
    the next one, and in what the process computed on the full data afterwards."""
    import veyra.research as pkg

    root, p, ctx = data
    _module(tmp_path, monkeypatch, root)
    (tmp_path / "fake_cache.py").rename(tmp_path / "fake_lazy.py")
    monkeypatch.setattr(pkg, "__path__", [*pkg.__path__, str(tmp_path)])

    def fn(p, c):
        from veyra.research import fake_lazy

        return _place(p, fake_lazy.as_table(p), "known")

    raw = _place(p, pl.read_parquet(root / "clean/sec/notes.parquet"), "known")
    assert L.check(Alpha("r2_x", "D", "-", "", fn), p, ctx(), raw=raw, cuts=CUTS) == []
    m = sys.modules["veyra.research.fake_lazy"]
    assert root in m.ROOT.parents and pkg.fake_lazy is m
    monkeypatch.delitem(sys.modules, m.__name__)
    monkeypatch.delattr(pkg, "fake_lazy")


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


# ---- ways around the readers


def _filed_by(reader):
    """The seeded fault (rows placed by ``filed``) with the table read by ``reader``."""
    return lambda p, c: _place(p, reader(config.DATA_DIR / "clean/sec/notes.parquet"), "filed")


def _in_dict(path, _readers={"r": pl.read_parquet}):  # noqa: B006 - bound when defined
    return _readers["r"](path)


def _bound_scan(path, scan=pl.scan_parquet):
    return scan(path).collect()


def _through_module(path):
    from polars.io.parquet.functions import scan_parquet

    return scan_parquet([str(path)]).collect()


@pytest.mark.parametrize(
    "reader",
    [read_parquet, lambda f: scan_parquet(f).collect(), _in_dict, _bound_scan, _through_module,
     functools.partial(read_parquet, columns=["security_id", "filed", "value"]),
     lambda f: pl.scan_parquet(f.parent / "not*.parquet").collect()],
    ids=["read", "scan", "dict", "default", "module", "partial", "pattern"],
)  # fmt: skip
def test_a_reader_bound_by_name_is_cut(data, reader):
    out = _check(data, _filed_by(reader))
    assert out and all(m.kind == L.LOOK_AHEAD for m in out), out


FORMATS = ["csv", "scan_csv", "lines", "ndjson", "json", "ipc", "arrow_stream", "npy", "mmap",
           "npz", "gzip", "pickle", "sqlite", "parquet", "sql", "frame", "pyarrow"]  # fmt: skip


def _write_and_reader(fmt, folder):
    """Write a small table in one format; returns the function that reads it again."""
    d = pl.DataFrame({"x": np.arange(50.0)})
    a, f = d["x"].to_numpy(), folder / f"mine.{fmt}"
    if fmt in ("csv", "scan_csv", "lines"):
        d.write_csv(f)
        return {"csv": lambda: read_csv(f), "scan_csv": lambda: pl.scan_csv(f).collect(),
                "lines": lambda: pl.read_lines(f)}[fmt]  # fmt: skip
    if fmt in ("ndjson", "json"):
        (d.write_ndjson if fmt == "ndjson" else d.write_json)(f)
        return lambda: (pl.read_ndjson if fmt == "ndjson" else pl.read_json)(f)
    if fmt == "ipc":
        d.write_ipc(f)
        return lambda: pl.scan_ipc(f).collect()
    if fmt == "arrow_stream":
        d.write_ipc_stream(f)
        return lambda: pl.read_ipc_stream(f)
    if fmt == "npy":
        np.save(f, a)
        return lambda: load(f)
    if fmt == "mmap":
        a.tofile(f)
        return lambda: np.memmap(f, dtype=np.float64, mode="r")
    if fmt == "npz":
        np.savez(f, a=a)
        return lambda: np.load(f)["a"]
    if fmt == "gzip":
        f.write_bytes(gzip.compress(b"1"))
        return lambda: gzip.open(f).read()
    if fmt == "pickle":
        f.write_bytes(pickle.dumps(a))
        return lambda: pickle.loads(f.read_bytes())
    if fmt == "sqlite":
        with contextlib.closing(sqlite3.connect(f)) as con:
            con.execute("create table t (x)")
        return lambda: sqlite3.connect(f).execute("select * from t").close()
    if fmt == "frame":
        d.serialize(f)
        return lambda: pl.DataFrame.deserialize(f)
    d.write_parquet(f)
    return {"parquet": lambda: pl.read_parquet(f),
            "pyarrow": lambda: pl.read_parquet(f, use_pyarrow=True),
            "sql": lambda: pl.sql(f"select * from read_parquet('{f.as_posix()}')").collect(),
            }[fmt]  # fmt: skip


@pytest.mark.parametrize("fmt", FORMATS)
def test_other_files_are_not_covered(data, fmt, tmp_path):
    """A file outside the data root, or in a format that is not cut, is no pass."""
    root, _, _ = data
    for folder in (tmp_path, root / "clean"):
        if fmt == "pyarrow":
            pytest.importorskip("pyarrow")
        if folder != tmp_path and fmt == "parquet":
            continue
        read = _write_and_reader(fmt, folder)
        info = {}

        def f(p, c, read=read):
            read()
            return ops.delay(ops.ts_mean(p.ret, 5, 3), 1)

        out = _check(data, f, info=info, cuts=CUTS[:1])
        assert out and {m.kind for m in out} == {L.NOT_COVERED}, out
        assert all(m.startswith("untestable:") for m in out)
        assert fmt == "sql" or any("mine." in k for k in info["not_covered"])
        (folder / f"mine.{fmt}").unlink(missing_ok=True) if fmt not in ("mmap", "sqlite") else None


def test_processes_and_other_libraries_are_not_covered(data, tmp_path, monkeypatch):
    def runs(p, c):
        subprocess.run([sys.executable, "-c", "0"], check=True)
        return ops.delay(p.ret, 1)

    out = _check(data, runs)
    assert "another process" in out[0] and out[0].kind == L.NOT_COVERED
    m = _idea(tmp_path, monkeypatch, "import duckdb\ndef fn(p, c):\n    return p.r_on\n")
    out = _check(data, m.fn)
    assert "duckdb" in out[0] and out[0].kind == L.NOT_COVERED


def test_a_pattern_over_tables_with_different_rules_is_not_covered(data):
    def f(p, c):
        both = [config.DATA_DIR / f"clean/{k}.parquet" for k in ("sec/notes", "alt/fda/recalls")]
        pl.scan_parquet(both, extra_columns="ignore").collect()
        return ops.delay(p.ret, 1)

    assert {m.kind for m in _check(data, f)} == {L.NOT_COVERED}


# ---- an idea of the lab


def _idea(tmp_path, monkeypatch, src):
    f = tmp_path / "idea.py"
    f.write_text(src)
    m = types.ModuleType("veyra.lab._idea_7")
    m.__file__ = str(f)
    monkeypatch.setitem(sys.modules, m.__name__, m)
    exec(compile(src, str(f), "exec"), m.__dict__)
    return m


IDEA = """
import functools
import numpy as np, polars as pl
from polars import read_parquet
from veyra import config
KEPT, LATER = {}, None

def table():
    return read_parquet(config.DATA_DIR / "clean/sec/notes.parquet")

@functools.cache
def cached():
    return table()

def in_dict():
    if "x" not in KEPT:
        KEPT["x"] = table()
    return KEPT["x"]

def in_global():
    global LATER
    if LATER is None:
        LATER = table()
    return LATER
"""


@pytest.mark.parametrize("how", ["cached", "in_dict", "in_global"])
def test_the_own_caches_of_an_idea_are_emptied(data, tmp_path, monkeypatch, how):
    m = _idea(tmp_path, monkeypatch, IDEA)
    get = getattr(m, how)
    get()  # filled before the check, as by the lab's own score
    out = _check(data, lambda p, c: _place(p, get(), "filed"), name="lab_x")
    assert out and all(x.kind == L.LOOK_AHEAD for x in out), out
    assert _check(data, lambda p, c: _place(p, get(), "known"), name="lab_x") == []


def test_a_table_read_at_import_is_not_covered(data, tmp_path, monkeypatch):
    src = IDEA + "\nTAB = {'a': table()}\ndef fn(p, c):\n    TAB\n    return p.r_on\n"
    out = _check(data, _idea(tmp_path, monkeypatch, src).fn)
    assert "TAB" in out[0] and out[0].kind == L.NOT_COVERED
    big = np.zeros((T, N))
    assert "big" in _check(data, lambda p, c: ops.delay(p.ret, 1) + big[: p.T])[0]


def test_kinds_tell_not_covered_from_nothing_to_compare(data):
    def undated(p, c):
        return _place(p, _notes("clean/sec/undated.parquet").collect(), "filed")

    assert [m.kind for m in _check(data, undated)] == [L.NOT_COVERED]
    assert [m.kind for m in _check(data, lambda p, c: np.zeros(p.ret.shape))] == [L.NO_SCORE]
    assert [m.kind for m in _check(data, lambda p, c: 1 / 0)] == [L.ERROR]
    x = pickle.loads(pickle.dumps(_check(data, undated)[0]))
    assert x.kind == L.NOT_COVERED and x.startswith("untestable: reads")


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
    t = pl.LazyFrame({"first_post_date": [date(2011, 1, 3)] * 2, "why_stopped": ["safety"] * 2,
                      "last_update_post_date": [d - timedelta(days=1), d]})  # fmt: skip
    got = w.cut_table(t, "clean/alt/trials/studies.parquet").collect()
    assert got["why_stopped"].to_list() == ["safety", None]  # as of the record's last version
    assert w.cut_table(f.select("accn"), "clean/other.parquet") is not None
    assert w.unmapped == {"clean/other.parquet"}
    w.close()


def test_later_members_are_emptied_but_not_a_members_other_share_class(data, monkeypatch):
    _, p, ctx = data
    p2 = dataclasses.replace(p, member=p.member.copy(), cik=["1", "1", "2", *[None] * (N - 3)])
    p2.member[:, 1:3] = False
    p2.member[-1, 1:3] = True  # both join after the cut
    w = L.World(p2, ctx(), CUTS[0], False, future_members=True)
    assert w.gone.nonzero()[0].tolist() == [2]
    assert np.isnan(w.p.close[:, 2]).all() and np.isfinite(w.p.close[: CUTS[0], 1]).any()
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


def test_a_stored_array_may_be_written_again_while_it_is_mapped(data):
    w = _world(data)
    big = np.zeros((600, 600))
    a, b = w.store("x", big), w.store("x", big + 1)
    assert isinstance(a.base, np.memmap) and a.max() == 0 and b.min() == 1
    exact = w.ctx.r_1530[w.c]
    assert np.array_equal(exact, data[2]().r_1530[w.c], equal_nan=True)  # known at 15:30
    assert not np.array_equal(w.ctx.q_1530[w.c], data[2]().q_1530[w.c], equal_nan=True)
    w.close()


def test_share_classes_of_one_company_move_with_their_own_close(data, monkeypatch):
    _, p, ctx = data
    co = np.tile(np.arange(N, dtype=np.int32), (T, 1))
    co[:, 1] = 0
    q = dataclasses.replace(p, company=co)
    mcap = np.ones((T, N), dtype=np.float32)
    monkeypatch.setitem(L._MCAPS, (id(q), False), (q, mcap))
    w = L.World(q, ctx(), 220, True)
    out = w.one_company(np.full((w.T, N), 7.0))
    assert np.allclose(out[220, :2], w.factor()[:2])
    assert (out[220, 2:] == 7).all() and (out[:220] == 7).all()
    w.close()


@pytest.mark.parametrize("on_time", [False, True])
def test_the_market_cap_of_a_cut_world_is_made_once(data, tmp_path, monkeypatch, on_time):
    """Ideas for both auctions have six worlds and none is made twice; another process finds the
    market caps in the shared folder, and the check says the same with them."""
    from veyra.research import fund, fund_ontime

    _, p, ctx = data
    made = []

    def load(q, items):
        if items:
            made.append(len(q.dates))
        return {i: np.nan_to_num(np.asarray(q.close) * 1e6).astype(np.float32) for i in items}

    def own(q, item, at):
        made.append(len(q.dates))
        x = np.nan_to_num(np.asarray(q.close) * 1e6).astype(np.float32)
        return ops.delay(x, 1) if at == "open" else x

    class Of(Ctx):
        pass

    Of.on_time = on_time
    monkeypatch.setattr(fund, "load", load)
    monkeypatch.setattr(fund_ontime, "load", own)
    monkeypatch.setattr(L, "SHARED", tmp_path / "worlds")
    L.close_worlds()
    c = Of(p, snapshot=ctx()._snapshot)
    cuts = [180, 230, 260]

    def good(q, x):
        return ops.delay(ops.ts_mean(q.ret, 5, 3), 1) * np.log(x.mcap_now)

    def bad(q, x):
        return np.log(x.fund("mcap")) if x.at == "close" else q.open / x.mcap_now

    def answers():
        return [L.check(f, p, c, cuts=cuts, same_day=True, at=at) for f in (good, bad) for at in ("close", "open")]

    kept = "mcap_close" if on_time else "library_mcap"
    (tmp_path / "worlds").mkdir()
    old = tmp_path / "worlds" / f"{kept}_{p.dates[180]}_close_0123456789abcdef.npy"
    old.write_bytes(b"of older tables")
    first = answers()
    worlds = len(made)
    assert not old.exists()
    assert [bool(x) for x in first] == [False, False, True, True], first
    assert len(list((tmp_path / "worlds").glob("*mcap_*.npy"))) == 6
    assert answers() == first
    L.close_worlds()
    del made[:]
    assert answers() == first
    assert sum(n < p.T for n in made) == 0 < worlds
    L.close_worlds()


def test_default_cuts_are_in_the_research_years(data):
    _, p, _ = data
    dates = leak.sessions("2010-01-04", 3500)
    q = types.SimpleNamespace(dates=dates, T=len(dates), index=lambda d: int(
        np.searchsorted(dates, np.datetime64(d), side="right")) - 1)  # fmt: skip
    for seed in range(5):
        a, b = (dates[c] for c in L.default_cuts(q, seed))
        assert np.datetime64("2012-01-03") <= a < b <= np.datetime64("2023-12-31")
        assert dates[L.default_cuts(q, seed)[0] + 1].astype("datetime64[M]") != a.astype(
            "datetime64[M]"
        )
    assert all(0 < c < T - 1 for c in L.default_cuts(p))


# ---- faults the second audit of the lab found


def test_the_world_keeps_the_class_of_the_context(data):
    """The lab's context stores an idea's arrays under names of its own."""

    class Mine(Ctx):
        pass

    _, p, ctx = data
    b = ctx()
    w = L.World(p, Mine(p, fund=b._fund, snapshot=b._snapshot), 220, True)
    assert type(w.ctx) is Mine and w.ctx.p is w.p
    w.close()


def test_a_cut_lies_inside_the_week_month_and_quarter(data):
    _, p, ctx = data
    dates = leak.sessions("2010-01-04", 3500)
    q = types.SimpleNamespace(dates=dates, T=len(dates), index=lambda d: int(
        np.searchsorted(dates, np.datetime64(d), side="right")) - 1)  # fmt: skip

    def week(d):
        return (d.astype("datetime64[D]").astype(int) + 3) // 7

    for seed in range(20):
        c = L.default_cuts(q, seed)[1]
        assert week(dates[c + 2]) == week(dates[c]) == week(dates[c - 1])
        assert len({dates[k].astype("datetime64[M]") for k in (c - 3, c, c + 3)}) == 1
    # the sum of a calendar period on every day of the period
    d = p.dates.astype("datetime64[D]")
    for k in (week(d), d.astype("datetime64[M]").astype(int)):

        def f(p, c, k=k):
            g = k[: p.T] - k[0]
            s = np.zeros((g.max() + 1, p.N))
            np.add.at(s, g, np.nan_to_num(p.ret))
            return s[g]

        got = L.check(Alpha("dx_x", "D", "-", "", f), p, ctx())
        assert [x.kind for x in got if x.kind == L.LOOK_AHEAD]


def _cut(data, rel, frame, **kw):
    w = _world(data, **kw)
    try:
        return w.cut_table(frame.lazy(), rel).collect()
    finally:
        w.close()


def test_accession_numbers_of_later_filings_are_gone(data):
    root, p, _ = data
    day = p.dates[220].astype("datetime64[D]").item()
    f = root / "clean/sec/filings.parquet"
    pl.DataFrame({
        "accn": ["0-11-1", "0-11-2"], "filed": [day - timedelta(days=5), day + timedelta(days=5)],
        "accepted": [datetime(2011, 1, 3, tzinfo=UTC), None],
    }, schema_overrides={"accepted": pl.Datetime("us", "UTC")}).write_parquet(f)  # fmt: skip
    try:
        ciks = pl.DataFrame({"accn": ["0-11-1", "0-11-2"], "cik": ["1", "1"]})
        got = _cut(data, "clean/sec/filing_ciks.parquet", ciks)
    finally:
        f.unlink()
    assert got["accn"].to_list() == ["0-11-1"]


def test_eps_in_the_share_basis_of_a_later_split(data):
    """The split after c is not in the values, and what does not depend on it stays: the
    surprise in percent, growth between two releases, the EPS of the day of the release."""
    _, p, _ = data
    day = p.dates[220].astype("datetime64[D]").item()
    before = [day - timedelta(days=k) for k in (200, 100, 10)]
    f = pl.DataFrame({
        "benzinga_id": ["a", "b", "c", "d", "e"], "security_id": ["S1"] * 4 + ["S2"],
        "date": [*before, day + timedelta(days=30), before[0]],
        "known_best": [*before, day + timedelta(days=30), before[0]],
        # a 2:1 split between the first two releases, a 4:1 split after c
        "split_after": [8.0, 4.0, 4.0, 1.0, 1.0], "actual_eps": [0.1, 0.2, 0.3, 0.4, 1.0],
        "estimated_eps": [0.1, 0.1, 0.1, 0.1, 0.9], "split_source": ["sec"] * 5,
        "sec_eps": [1.0] * 5,
        "last_updated": [datetime(2030, 1, 1, tzinfo=UTC), datetime(2011, 1, 5, tzinfo=UTC)] * 2
        + [None], "updated_after_days": [6000, 3] * 2 + [None],
    })  # fmt: skip
    got = _cut(data, "clean/benzinga/earnings.parquet", f)
    assert got["benzinga_id"].to_list() == ["a", "b", "c", "e"]
    assert got["split_after"].to_list() == [2.0, 1.0, 1.0, 1.0]
    assert got["actual_eps"].to_list() == pytest.approx([0.4, 0.8, 1.2, 1.0])
    raw = got["actual_eps"] * got["split_after"]
    assert raw.to_list() == pytest.approx([0.8, 0.8, 1.2, 1.0])
    assert got["split_source"].null_count() == got["sec_eps"].null_count() == 4
    # an edit of 2030 has not happened: the row was not touched since its release
    assert got["updated_after_days"].to_list() == [200, 3, 10, None]
    assert (
        got["last_updated"][0].date() == day + timedelta(days=1)
        and got["last_updated"][1].year == 2011
    )


def test_split_adjusted_dividends_and_later_dividends(data):
    f = pl.DataFrame({
        "id": ["1", "2", "3"], "ticker": ["S"] * 3, "cash_amount": [4.0, 4.0, 1.0],
        "ex_dividend_date": ["2011-02-01", "2011-05-02", "2020-02-03"],
        "declaration_date": ["2011-01-05", "2011-04-05", "2020-01-05"],
        "split_adjusted_cash_amount": [0.5, 1.0, 1.0],
        "historical_adjustment_factor": [0.5, 0.6, 0.7],
    })  # fmt: skip
    got = _cut(data, "raw/dividends.parquet", f)
    assert got["split_adjusted_cash_amount"].to_list() == [2.0, 4.0]
    assert got["historical_adjustment_factor"].null_count() == 2


def test_a_declared_dividend_is_known_before_its_ex_day(data):
    root, p, _ = data
    day = p.dates[220].astype("datetime64[D]").item()
    ex = day + timedelta(days=5)
    raw = root / "raw/dividends.parquet"
    raw.parent.mkdir(parents=True, exist_ok=True)
    pl.DataFrame({
        "ticker": ["A", "B", "C"], "ex_dividend_date": [ex.isoformat()] * 3,
        "declaration_date": [(day - timedelta(days=1)).isoformat(), day.isoformat(), None],
    }).write_parquet(raw)  # fmt: skip
    bars = pl.DataFrame({
        "date": [day, day, ex, ex, ex], "security_id": ["S1", "S2", "S1", "S2", "S3"],
        "ticker": ["A", "B", "A", "B", "C"], "close": [9.0] * 5,
        "dividend": [0.0, 0.0, 0.5, 0.6, 0.7],
    })  # fmt: skip
    try:
        got = _cut(data, "clean/bars/2012/part-0.parquet", bars)
    finally:
        raw.unlink()
    assert got.filter(pl.col("date") == day).height == 2
    later = got.filter(pl.col("date") > day)
    assert later.rows() == [(ex, "S1", "A", None, 0.5)]  # not B (declared today, no hour), not C (unknown)


def test_identity_tables_do_not_tell_how_long_a_stock_lives(data):
    root, p, _ = data
    day = p.dates[220].astype("datetime64[D]").item()
    ago, soon = day - timedelta(days=100), day + timedelta(days=100)
    end = day + timedelta(days=900)
    tm = root / "clean/ticker_map.parquet"
    pl.DataFrame({"security_id": ["S1", "S1", "S2"], "ticker": ["A", "B", "C"],
                  "start_date": [ago, soon, soon]}).write_parquet(tm)  # fmt: skip
    try:
        m = _cut(data, "clean/security_master.parquet", pl.DataFrame({
            "security_id": ["S1", "S2"], "tickers": [["A", "B"], ["C"]], "n_bars": [9, 9],
            "first_date": [ago, soon], "last_date": [end, end]}))  # fmt: skip
    finally:
        tm.unlink()
    assert m["tickers"].to_list() == [["A"], ["C"]] and m["n_bars"].null_count() == 2
    assert m["last_date"].to_list() == [day, end]  # a span that starts later stays whole
    c = _cut(data, "clean/sec/security_ciks.parquet", pl.DataFrame({
        "security_id": ["S1", "S2", "S3"], "cik": ["1", "2", "3"], "months": [9, 9, 9],
        "first": [ago, soon, ago], "last": [end] * 3, "filer_since": [None, None, soon]}))  # fmt: skip
    assert c["last"].to_list() == [day, end, end] and c["months"].null_count() == 3


def test_opening_values_are_known_by_1530(data):
    w = _world(data)
    f = pl.LazyFrame({"security_id": ["S1"], "session_date": [w.day], "pre_volume": [5.0],
                      "daily_open": [10.0], "daily_high": [11.0], "post_volume": [3.0]})  # fmt: skip
    got = w.cut_table(f, "clean/intraday/daily_features.parquet").collect()
    assert got["pre_volume"][0] == 5.0 and got["daily_open"][0] == 10.0
    assert got["daily_high"][0] != 11.0 and got["post_volume"][0] != 3.0
    w.close()


@pytest.mark.parametrize("dtype", [np.float32, np.float64])
def test_a_tiny_leak_on_a_flat_score_counts_and_rounding_does_not(dtype):
    rng = np.random.default_rng(0)
    x = rng.normal(0, 0.02, (40, 500))
    cells = np.ones(x.shape, dtype=bool)
    y = x.copy()
    y[-1] = 0  # tomorrow's return is not there
    size = 1e-6 if dtype is np.float64 else 1e-5  # (float32 near 1 has steps of 1e-7)
    for level, scale in ((1.0, size), (1000.0, 1000 * size), (0.0, 1e-15)):
        a, b = (dtype(level + scale * v) for v in (x, y))
        d = L.compare(a, b, cells)
        assert d is not None and d.rows.tolist() == [39] and d.cells > 200
        assert L.compare(a, a.copy(), cells) is None
    # the same numbers summed in another order
    eps = np.finfo(dtype).eps
    for level in (0.0, 1.0, 5.0):
        a = dtype(level + x / 0.02)
        b = dtype(a * (1 + eps * rng.integers(-1, 2, x.shape)))
        assert L.compare(a, b, cells) is None
    # a session on which everything cancels to zero, but for the last digits
    a, b = dtype(x / 0.02), dtype(x / 0.02)
    a[5], b[5] = eps * rng.normal(0, 1, 500), eps * rng.normal(0, 1, 500)
    assert L.compare(a, b, cells) is None


def test_a_leak_inside_wide_groups_shows_by_the_order():
    """Industry first, inside it tomorrow's return: the distances hardly change, the ranks do."""
    rng = np.random.default_rng(0)
    x = rng.normal(0, 0.02, (30, 1500))
    y = x.copy()
    y[-1] = 0
    cells = np.ones(x.shape, dtype=bool)
    sic, decile = rng.integers(0, 70, 1500), np.arange(1500) // 150
    for g in (sic * 1e4, sic * 1e6, decile * 1e5, (decile > 7) * 1e7, np.full(1500, 1e9)):
        d = L.compare(g + x, g + y, cells)
        assert d is not None and d.rows.tolist() == [29] and d.cells > 1300
    # one name that moves does not change those it overtakes
    a = x.copy()
    a[3, 7] = 1.0
    assert L.compare(a, x, cells).cells == 1
    # what rounding does: last digits of large groups, neighbours that change places
    for g in (sic * 1e4, np.zeros(1500), 1.0 * decile):
        a = g + x * (g == 0)
        assert L.compare(a, a * (1 + 2e-16 * rng.integers(-8, 9, x.shape)), cells) is None
        assert L.compare(a, a + 1e-15 * rng.normal(0, 1, x.shape), cells) is None
    assert L.compare(x, x + 1e-9 * rng.normal(0, 1, x.shape), cells) is None


def test_a_rule_for_january_alone_is_seen():
    """Tomorrow's return in January, on Mondays or from 2023 on: only the third cut lies there."""
    dates = leak.sessions("2010-01-04", 3500)
    q = types.SimpleNamespace(dates=dates, T=len(dates), index=lambda d: int(
        np.searchsorted(dates, np.datetime64(d), side="right")) - 1)  # fmt: skip
    (k,) = L.january(q)
    d = dates[k].astype("datetime64[D]").astype(object)
    assert (d.month, d.weekday()) == (1, 0) and d.year == 2023  # the years opened last
    q.primary = np.ones((q.T, 30), dtype=bool)
    x = np.random.default_rng(0).normal(0, 1, q.primary.shape)
    assert L.by_calendar(lambda p, c: p.dates.astype("datetime64[M]"))
    assert not L.by_calendar(lambda p, c: p.close / c.lr)
    two, three = L.choose_cuts(q, x), L.choose_cuts(q, x, new_year=True)
    assert len(two) == 2 and three == [*two, k]


def test_the_edit_time_is_seen_behind_the_labs_guard():
    """The lab runs an idea's function inside a wrapper with ``__wrapped__``."""
    import functools

    def idea(p, c):
        return "last_updated"

    def guarded(p, c):
        return idea(p, c)

    functools.update_wrapper(guarded, idea)
    assert L._reaches(guarded, {"last_updated"}) and not L._reaches(guarded, {"nothing"})
    other = type(guarded)(guarded.__code__, {"__name__": "veyra.lab.guard"}, closure=guarded.__closure__)  # fmt: skip
    other.__wrapped__ = idea
    assert L._reaches(other, {"last_updated"})


def test_an_article_edited_later_is_not_ruled_out(data):
    """Whether an article will be edited is not known at the cut; waiting for its last edit is
    honest, and so is a score that does not look at the edits."""
    root, p, _ = data
    d = p.dates.astype("datetime64[D]").astype(object)
    rng = np.random.default_rng(5)
    k = rng.integers(1, T - 1, 3000)
    lag = np.where(rng.random(3000) < 0.3, 40, 0)
    f = root / "clean/benzinga/news.parquet"
    f.parent.mkdir(parents=True, exist_ok=True)
    at = [datetime(d[t].year, d[t].month, d[t].day, 14, tzinfo=UTC) for t in k]
    pl.DataFrame({
        "id": range(3000), "security_id": [p.ids[i] for i in rng.integers(0, N, 3000)],
        "known": [d[t] for t in k], "published": at, "value": 1.0,
        "last_updated": [a + timedelta(days=int(x)) for a, x in zip(at, lag, strict=True)],
    }).write_parquet(f)  # fmt: skip

    def news():
        return pl.read_parquet(config.DATA_DIR / "clean/benzinga/news.parquet")

    def corrected(p, c):
        t = news()
        late = t["last_updated"] - t["published"] > timedelta(days=1)
        x = _place(p, t.with_columns(value=late.cast(pl.Float64)), "known")
        return ops.delay(x, 3)  # (without the wait it is a plain look-ahead)

    def patient(p, c):
        t = news().with_columns(day=pl.col("last_updated").dt.date())
        return _place(p, t.filter(pl.col("day") <= p.dates[-1].item()), "day")

    try:
        (got,) = _check(data, corrected)
        assert got.kind == L.NOT_COVERED and "news edited after" in got
        assert _check(data, patient) == []
        assert _check(data, lambda p, c: _place(p, news(), "known")) == []
    finally:
        f.unlink()


def test_rounding_of_the_market_cap_is_no_look_ahead(data, monkeypatch):
    """Another close rounds the market cap of the decision otherwise. Row c gets the full data's
    digits back, and no more than the digits."""
    from veyra.research import fund

    _, p, ctx = data
    shares = np.exp(np.random.default_rng(3).normal(16, 2, N))
    monkeypatch.setattr(fund, "load", lambda q, items: {
        i: (np.asarray(q.close) * shares).astype(np.float32) for i in items})  # fmt: skip
    L.close_worlds()
    p = dataclasses.replace(p)  # (the market caps are kept by panel: not another test's)
    whole = Ctx(p, snapshot={**ctx()._snapshot, "q_1530": ctx().q_1530})
    c, full = 180, whole.mcap_now
    w = L.World(p, whole, c, True)

    def seen(q, x):
        seen.rows = np.array(x.mcap_now[c]), (x.fund("mcap") * x.q_1530)[c]
        return x.mcap_now

    w.score(seen)
    now, plain = seen.rows
    assert np.array_equal(now, full[c]) and not np.array_equal(plain, full[c])
    assert np.allclose(plain, full[c], rtol=1e-6)
    other = full.copy()
    other[c, :3] *= 1 + 1e-5
    assert np.array_equal(w.same_digits("mcap_1530", other), other, equal_nan=True)
    w.close()
