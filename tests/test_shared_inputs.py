"""The store of shared inputs (``veyra.research.shared_inputs``): what it serves is what would be
computed now, whatever changed since it was written, and nothing else is stored."""

from __future__ import annotations

import functools
import gc
import importlib.util
import json
import math
import os
import pickle
import sys
import time
import types
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

import numpy as np
import polars as pl
import pytest
from test_alpha_harness import _panel

from veyra import config
from veyra.research import relations as R
from veyra.research import shared_inputs as si
from veyra.research import slots, sources
from veyra.research.alphas import Ctx, base
from veyra.research.alphas.ix import _ix_data

TOY = """
import functools
import numpy as np
import polars as pl
from veyra.toy_help import scale

CALLS = []
MEMO = {}

def plain(p, c, k=2.0):
    def f():
        CALLS.append("plain")
        return p.ret * k * scale()
    return c.get("x", f)

def other(p, c, k=2.0):
    def f():
        CALLS.append("other")
        return p.ret * k * scale() + 1
    return c.get("x", f)

def of(p, c, v, key="v"):
    def f():
        CALLS.append("of")
        return np.zeros(3) + (0 if v is None else 1)
    return c.get(key, f)

def many(p, c):
    def f():
        CALLS.append("many")
        a = np.arange(12.0).reshape(3, 4)
        return {"a": a, 3: (a.T, None, 1.5, [a > 2]), np.int64(5): np.float32(2),
                ("k", 1): np.array(["x", "yy"]), "e": np.zeros((0, 4)),
                "d": np.arange(3).astype("datetime64[D]")}
    return c.get("many", f)

def reads(p, c, how, path):
    def f():
        CALLS.append(how)
        if how == "numpy":
            v = np.load(path).sum()
        elif how == "python":
            v = float(open(path).read())
        elif how == "polars":
            v = pl.read_parquet(path)["v"].sum()
        elif how == "lazy":
            v = pl.scan_parquet([path]).select(pl.col("v").sum()).collect().item()
        elif how == "pattern":
            v = pl.read_parquet(f"{path}/*.parquet")["v"].sum()
        elif how == "folder":
            import pathlib
            v = sum(1 for _ in pathlib.Path(path).glob("*.parquet"))
        else:
            v = memo(path)
        return np.full(3, float(v))
    return c.get(f"r_{how}", f)

def memo(path):
    if path not in MEMO:
        MEMO[path] = np.load(path).sum()
    return MEMO[path]

def nested(p, c, path):
    return c.get("outer", lambda: 2 * reads(p, c, "numpy", path))

def by_hand(p, c, path):
    if "hand" not in c._cache:
        c._cache["hand"] = np.load(path) + 0.0
    return c.get("on_hand", lambda: c._cache["hand"] * 3)

def sets(p, c):
    got = 0
    def f():
        nonlocal got
        got = 1
        return np.ones(3)
    return c.get("sets", f), got

def fills(p, c, box):
    def f():
        box.append(1)
        return np.ones(3)
    return c.get("fills", f)

def frame(p, c):
    return c.get("frame", lambda: pl.DataFrame({"a": [1]}))

def runs(p, c):
    def f():
        import subprocess, sys
        subprocess.run([sys.executable, "-c", ""])
        return np.ones(3)
    return c.get("runs", f)

def fails(p, c):
    def f():
        raise ValueError("no")
    return c.get("fails", f)

def looks_up(p, c, name="toy_alpha_a"):
    def f():
        from veyra.research.alphas import get
        CALLS.append("looks_up")
        return get(name).fn(p, c) + 1
    return c.get("looked", f)

def add(a, b):
    CALLS.append("add")
    return a + b

def partly(p, c, k):
    return c.get("partly", functools.partial(add, p.ret, k))

def bound(p, c, how, v):
    if how == "dict":
        return c.get("bound", lambda g={"x": v}.get: np.zeros(3) + g("x"))
    return c.get("bound", np.full(3, v).copy)

def threads(p, c, paths):
    def f():
        from concurrent.futures import ThreadPoolExecutor
        CALLS.append("threads")
        with ThreadPoolExecutor(8) as ex:
            return np.array(list(ex.map(lambda q: float(np.load(q).sum()), paths)))
    return c.get("threads", f)

def mapped(p, c, path):
    return c.get("mapped", lambda: {"a": np.load(path, mmap_mode="r")})

def siblings(p, c, path):
    def f():
        c._cache.setdefault("sib", np.load(path) + 0.0)
        return np.ones(3)
    c.get("first", f)
    return c.get("on_sib", lambda: c._cache["sib"] * 3)
"""


class World:
    """A data folder, a package with the modules ``veyra.toy`` and ``veyra.toy_help``, and what
    each new process would build: the context and its store."""

    def __init__(self, root: Path):
        self.root, self.data, self.src = root, root / "data", root / "src"
        self.data.mkdir(exist_ok=True)
        self.src.mkdir(exist_ok=True)
        saved = root / "panel.pkl"  # (two processes may compute a panel that differs in a bit)
        if not saved.exists():
            saved.write_bytes(pickle.dumps(_panel(T=60, N=12)))
        self.p = pickle.loads(saved.read_bytes())
        if not (self.src / "toy.py").exists():
            self.write(toy=TOY, toy_help="def scale():\n    return 1.0\n")

    def write(self, **modules: str) -> None:
        for name, text in modules.items():
            (self.src / f"{name}.py").write_text(text)
            (self.src / f"{name}.py").touch()

    def process(self, start_row: int = 0) -> Ctx:
        """What a new process sees: modules imported anew, empty memos."""
        for d in (si.READS, si._SEEN):
            d.clear()
        si._module.cache_clear()
        si._code.cache_clear()
        for name in ("toy_help", "toy"):
            spec = importlib.util.spec_from_file_location(f"veyra.{name}", self.src / f"{name}.py")
            mod = importlib.util.module_from_spec(spec)
            sys.modules[f"veyra.{name}"] = mod
            exec(compile((self.src / f"{name}.py").read_text(), name, "exec"), mod.__dict__)
        self.toy = sys.modules["veyra.toy"]
        c = Ctx(self.p, start_row=start_row)
        assert si.enable(c) is c._store is not None
        return c

    def computed(self) -> list[str]:
        out = list(self.toy.CALLS)
        self.toy.CALLS.clear()
        return out


def _point(mp, root: Path) -> None:
    data = root / "data"
    norm = lambda d: os.path.normcase(os.path.abspath(d)) + os.sep  # noqa: E731
    mp.setattr(config, "DATA_DIR", data)
    mp.setattr(config, "HOLDOUT_OPEN", False)
    mp.delenv(si.ENV, raising=False)
    mp.setattr(si, "ROOT", data / "research" / "shared")
    mp.setattr(si, "_DATA", norm(data))
    mp.setattr(si, "_SKIP", (norm(data / "research" / "shared"),))
    mp.setattr(si, "_START", math.inf)  # the toy modules are written while the test runs
    mp.setattr(si, "MIN_SECONDS", 0.0)
    mp.setattr(si, "DISK_FREE", 0)
    folder, table = "raw/facts", "raw/facts_list.parquet"
    mp.setattr(si, "_FOLDERS", {norm(data / folder): norm(data / table)[:-1]})
    mp.setattr(si._mine, "busy", False)
    mp.setattr(si, "FRAMES", [])
    mp.setattr(sources, "PKG_DIR", root / "src")
    mp.setattr(sources, "files", getattr(sources.files, "__wrapped__", sources.files))
    mp.setattr(sources, "research_inputs", lambda: ("clean/*.parquet",))
    mp.setattr(_ix_data, "input_patterns", lambda: ("clean/bars/*.npy",))
    mp.setattr(slots, "LOCK_DIR", root / "locks")
    for n in dir(pl):
        if n.startswith(("read_", "scan_")):
            mp.setattr(pl, n, getattr(pl, n))  # put back after the test
    for n in ("veyra.toy", "veyra.toy_help"):
        mp.setitem(sys.modules, n, None)


@pytest.fixture
def w(tmp_path, monkeypatch):
    _point(monkeypatch, tmp_path)
    yield World(tmp_path)
    monkeypatch.undo()
    si.READS.clear()
    si._SEEN.clear()
    si._module.cache_clear()
    si._code.cache_clear()
    si._mine.busy = True  # the hook stays for the life of the process: idle


@pytest.fixture(autouse=True, scope="module")
def _leave_awake():
    yield
    si._mine.busy = False


# --------------------------------------------------------------------------- what is served


def test_second_process_maps_what_the_first_computed(w):
    c = w.process()
    a = w.toy.plain(w.p, c)
    np.testing.assert_array_equal(a, w.p.ret * 2)
    assert w.computed() == ["plain"] and c._store.count["stored"] == 1
    c = w.process()
    b = w.toy.plain(w.p, c)
    assert w.computed() == [] and c._store.count["loaded"] == 1
    np.testing.assert_array_equal(a, b)
    assert type(b) is np.ndarray and b.dtype == a.dtype
    for x in (a, b):  # the first process, too, works on the read-only map
        with pytest.raises(ValueError, match="read-only"):
            x[0] = 0


def test_single_precision_is_part_of_the_entry(w):
    w.p.ret = w.p.ret.astype(np.float32)
    c = w.process()
    assert w.toy.plain(w.p, c).dtype == np.float32
    c = w.process()
    assert w.toy.plain(w.p, c).dtype == np.float32 and w.computed() == []
    fn = lambda: None  # noqa: E731
    fn.__module__ = "veyra.toy"
    assert c._store.key("x", fn, True)[0] != c._store.key("x", fn, False)[0]


def test_containers_come_back_as_they_were(w):
    c = w.process()
    a = w.toy.many(w.p, c)
    c = w.process()
    b = w.toy.many(w.p, c)
    assert w.computed() == []
    want = np.arange(12.0).reshape(3, 4)
    for x in (a, b):
        assert list(x) == ["a", 3, np.int64(5), ("k", 1), "e", "d"]
        np.testing.assert_array_equal(x["a"], want)
        t = x[3]
        assert type(t) is tuple and t[1:3] == (None, 1.5) and type(t[3]) is list
        assert t[0].flags.f_contiguous and t[3][0].dtype == bool
        np.testing.assert_array_equal(t[0], want.T)
        assert type(x[np.int64(5)]) is np.float32 and x[np.int64(5)] == 2
        assert x[("k", 1)].tolist() == ["x", "yy"] and x["e"].shape == (0, 4)
        assert x["d"].dtype == "datetime64[D]"


def test_graphs_are_stored(w):
    """A graph of ``relations`` comes back equal, edge order and all, without its builder."""
    rng = np.random.default_rng(0)
    segs = [
        R.Segment(i, i + 5, rng.integers(0, 9, n), rng.integers(0, 9, n), rng.random(n))
        for i, n in ((0, 30), (5, 0), (10, 12))
    ]
    g = R.Graph("g", 9, segs)
    plan = si._plan(g, arrays := [])
    back = si._build(json.loads(json.dumps(plan)), arrays)
    assert type(back) is R.Graph and (back.name, back.N) == ("g", 9)
    for a, b in zip(g.segments, back.segments, strict=True):
        assert type(b) is R.Segment and list(vars(a)) == list(vars(b))
        for x, y in zip(vars(a).values(), vars(b).values(), strict=True):
            np.testing.assert_array_equal(x, y)
    g.extra = 1  # something beside its fields: not a plain one
    assert si._plan(g, []) is None


# --------------------------------------------------------------------------- what makes a new entry


def test_same_name_other_computation(w):
    c = w.process()
    a = w.toy.plain(w.p, c)
    c = w.process()
    b = w.toy.other(w.p, c)  # another function under the same name
    np.testing.assert_array_equal(b, a + 1)
    assert w.computed() == ["other"]
    c = w.process()
    np.testing.assert_array_equal(w.toy.plain(w.p, c, k=3.0), w.p.ret * 3)
    assert w.computed() == ["plain"]


@pytest.mark.parametrize("what", ["code", "helper", "start", "panel", "table"])
def test_a_change_starts_a_new_entry(w, what):
    c = w.process(start_row=5)
    w.toy.plain(w.p, c)
    start = 5
    if what == "code":
        w.write(toy=TOY.replace("p.ret * k * scale()\n", "p.ret * k * scale() * 7\n"))
    elif what == "helper":  # another module, read inside the function
        w.write(toy_help="def scale():\n    return 7.0\n")
    elif what == "start":
        start = 6
    elif what == "panel":  # a field the function does not even read
        w.p.dv[3, 3] += 1
    else:
        (w.data / "clean").mkdir()
        pl.DataFrame({"a": [1]}).write_parquet(w.data / "clean" / "t.parquet")
    c = w.process(start_row=start)
    x = w.toy.plain(w.p, c)
    assert w.computed() == ["plain"]
    np.testing.assert_allclose(x, w.p.ret * 2 * (7 if what in ("code", "helper") else 1))


def test_comments_change_nothing(w):
    c = w.process()
    w.toy.plain(w.p, c)
    w.write(toy="# a remark\n" + TOY.replace("CALLS = []", "CALLS = []  # a remark"))
    c = w.process()
    w.toy.plain(w.p, c)
    assert w.computed() == []


def test_arrays_and_values_held_by_the_function(w):
    big = np.zeros(3_000_000)
    seen = []
    for v in (big, np.r_[big[:-1], 1.0], big.astype(np.float32), 1, 1.0, "1", (1, 2), [1, 2],
              {"a": 1}, {"a": 2}, w.p.ret, w.p.dv):  # fmt: skip
        c = w.process()
        w.toy.of(w.p, c, v)
        seen.append(w.computed())
        c = w.process()
        w.toy.of(w.p, c, v)
        assert w.computed() == []
    assert seen == [["of"]] * len(seen)


# --------------------------------------------------------------------------- files


def _put(w, how: str, value: float) -> str:
    d = w.data / "extra"
    d.mkdir(exist_ok=True)
    now = time.time_ns()  # the clock can stand still for 15 ms: a file of the same size must get
    while time.time_ns() == now:  # another time than the one it replaces
        time.sleep(0.001)
    if how in ("numpy", "memo"):
        np.save(d / "a.npy", np.array([value]))
        return str(d / "a.npy")
    if how == "python":
        (d / "a.txt").write_text(str(value))
        return str(d / "a.txt")
    n = 0 if how in ("polars", "lazy") else len(list(d.glob("*.parquet")))
    pl.DataFrame({"v": [value]}).write_parquet(d / f"{n}.parquet")
    return str(d / f"{n}.parquet") if how in ("polars", "lazy") else str(d)


@pytest.mark.parametrize("how", ["numpy", "python", "polars", "lazy", "pattern", "folder", "memo"])
def test_a_file_that_changed_is_read_again(w, how):
    path = _put(w, how, 1.0)
    c = w.process()
    w.toy.reads(w.p, c, how, path)
    c = w.process()
    assert w.toy.reads(w.p, c, how, path)[0] == 1 and w.computed() == []
    _put(w, how, 22.5)
    c = w.process()
    got = w.toy.reads(w.p, c, how, path)[0]
    assert w.computed() == [how]
    assert got == {"pattern": 23.5, "folder": 2.0}.get(how, 22.5)
    c = w.process()
    assert w.toy.reads(w.p, c, how, path)[0] == got and w.computed() == []


def test_files_behind_memos_and_cached_arrays(w):
    """The file was read before the computation began: by a memo of the module, for another
    cached array, or for one put into the cache by hand."""
    path = _put(w, "numpy", 1.0)
    for run, key in (
        (lambda c: (w.toy.memo(path), w.toy.reads(w.p, c, "memo", path))[1], 1),
        (lambda c: (w.toy.reads(w.p, c, "numpy", path), w.toy.nested(w.p, c, path))[1], 2),
        (lambda c: w.toy.by_hand(w.p, c, path), 3),
    ):
        _put(w, "numpy", 1.0)
        w_value = run(w.process())[0]
        assert w_value == key
        _put(w, "numpy", 10.0)
        assert run(w.process())[0] == 10 * key


def test_a_table_rebuilt_during_the_run_ends_storing(w):
    c = w.process()
    w.toy.plain(w.p, c)
    (w.data / "clean").mkdir()
    np.save(w.data / "clean" / "x.npy", np.zeros(1))  # not a table
    w.toy.of(w.p, c, 1, key="a")
    assert c._store.count["stored"] == 2
    pl.DataFrame({"a": [1]}).write_parquet(w.data / "clean" / "t.parquet")
    w.toy.of(w.p, c, 1, key="b")
    w.toy.of(w.p, c, 1, key="c")
    assert c._store.count["stored"] == 2 and c._store.closed


def test_reads_in_threads_are_all_seen(w):
    """One thread's look at a file for the store must not hide another thread's read."""
    d = w.data / "many"
    d.mkdir(parents=True)
    paths = [str(d / f"{i}.npy") for i in range(64)]
    for q in paths:
        np.save(q, np.ones(3))
    c = w.process()
    w.toy.threads(w.p, c, paths)
    assert not c._store.why
    [meta] = si.ROOT.glob("??/*/meta.json")
    assert len(json.loads(meta.read_text())["files"]) == 64


def test_a_sibling_put_by_hand_brings_its_files(w):
    path = _put(w, "numpy", 1.0)
    c = w.process()
    assert w.toy.siblings(w.p, c, path)[0] == 3
    _put(w, "numpy", 10.0)
    c = w.process()
    assert w.toy.siblings(w.p, c, path)[0] == 30


def test_a_folder_of_downloads_is_seen_through_its_list(w):
    """No look at each file; a new download or a new list is a change all the same."""
    d = w.data / "raw" / "facts"
    d.mkdir(parents=True)
    for i in range(5):
        np.save(d / f"{i}.npy", np.ones(3) * i)
    table = w.data / "raw" / "facts_list.parquet"
    pl.DataFrame({"n": [5]}).write_parquet(table)
    path = str(d / "4.npy")
    c = w.process()
    assert w.toy.reads(w.p, c, "numpy", path)[0] == 12
    [meta] = si.ROOT.glob("??/*/meta.json")
    files = json.loads(meta.read_text())["files"]
    assert {Path(f).name for f in files} == {"facts", "facts_list.parquet"}
    c = w.process()
    w.computed()
    w.toy.reads(w.p, c, "numpy", path)
    assert w.computed() == []
    from veyra.ingest.atomic import write_bytes_atomic

    np.save(w.data / "new.npy", np.ones(3) * 7)
    write_bytes_atomic(Path(path), (w.data / "new.npy").read_bytes())  # as the downloads write
    c = w.process()
    assert w.toy.reads(w.p, c, "numpy", path)[0] == 21
    w.computed()
    pl.DataFrame({"n": [5], "again": [1]}).write_parquet(table)
    c = w.process()
    w.toy.reads(w.p, c, "numpy", path)
    assert w.computed() == ["numpy"]


# --------------------------------------------------------------------------- alphas by name


def _toy_alpha(w, monkeypatch, name: str, k: int):
    module = f"veyra.{name}"
    src = f"def fn(p, c):\n    return p.ret * 0 + {k}\n"
    w.write(**{name: src})
    mod = types.ModuleType(module)
    exec(src, mod.__dict__)
    monkeypatch.setitem(sys.modules, module, mod)
    monkeypatch.setitem(base.REGISTRY, name, base.Alpha(name, "", "", "", mod.fn))


def test_an_alpha_looked_up_by_name_is_part_of_the_code(w, monkeypatch):
    """Only the alphas a module can look up count, not the whole library."""
    monkeypatch.setattr(si, "_alpha_modules", lambda: pytest.fail("the whole library"))
    _toy_alpha(w, monkeypatch, "toy_alpha_a", 1)
    _toy_alpha(w, monkeypatch, "toy_alpha_b", 5)
    c = w.process()
    assert w.toy.looks_up(w.p, c)[-1, 0] == 2 and not c._store.why
    _toy_alpha(w, monkeypatch, "toy_alpha_b", 6)  # another alpha: nothing to do with it
    c = w.process()
    w.computed()
    assert w.toy.looks_up(w.p, c)[-1, 0] == 2 and w.computed() == []
    _toy_alpha(w, monkeypatch, "toy_alpha_a", 3)
    c = w.process()
    assert w.toy.looks_up(w.p, c)[-1, 0] == 4
    # a name the text does not show: not stored
    c = w.process()
    w.toy.looks_up(w.p, c, "toy_alpha" + "_b")
    assert c._store.count["stored"] == 0 and "toy_alpha_b" in next(iter(c._store.why))


def test_which_modules_need_the_whole_library():
    """None: an edit of one alpha must not empty the store."""
    si._module.cache_clear()
    si._code.cache_clear()
    try:
        for m in si._alpha_modules():
            assert f"{si.ALPHAS}.*" not in si._module(m)[1], m
        one = si._code(frozenset({f"{si.ALPHAS}.dx.ev2_news"}))
        assert {"rx_sim_txt_rev1_vs", "rx_fund_rev1_style", "rx_news_rev1_nonews"} <= one.alphas
        assert {f"{si.ALPHAS}.rx.sim", f"{si.ALPHAS}.rx.fund", f"{si.ALPHAS}.rx.news"} <= (
            one.modules)  # fmt: skip
        assert f"{si.ALPHAS}.r2.px_risk" not in one.modules
        two = si._code(frozenset({f"{si.ALPHAS}.r2.fu_changes"}))
        assert {"rx_fund_rev1_style", "rx_fund_revmom_fm", "rx_fund_pmom126_k25"} <= two.alphas
        assert "veyra.research.fast_ops" in two.modules
    finally:
        si._module.cache_clear()
        si._code.cache_clear()


# --------------------------------------------------------------------------- what is not stored


def test_partials_and_bound_methods(w):
    """A partial is known by what it holds; a method of a dict or array does not show it."""
    for k in (1.0, 2.0):
        c = w.process()
        np.testing.assert_array_equal(w.toy.partly(w.p, c, k), w.p.ret + k)
        assert c._store.count["stored"] == 1
    for how in ("dict", "array"):
        for v in (1.0, 2.0):
            c = w.process()
            assert w.toy.bound(w.p, c, how, v)[0] == v and c._store.count["stored"] == 0


def test_a_memory_map_is_not_copied_into_the_store(w):
    path = _put(w, "numpy", 1.0)
    c = w.process()
    w.toy.mapped(w.p, c, path)
    assert c._store.count["stored"] == 0 and "memory map" in next(iter(c._store.why))


def test_unsafe_computations_are_not_stored(w):
    c = w.process()
    s, t = c._store, w.toy
    t.of(w.p, c, object(), key="1")
    t.of(w.p, c, lambda: 1, key="2")  # a function of this test, not of the package
    t.of(w.p, c, np.array([object()]), key="3")
    t.of(w.p, c, pl.DataFrame({"a": [1]}), key="4")
    t.of(w.p, c, Ctx(w.p), key="5")  # another context
    c.get("6", lambda: np.ones(3))
    assert t.sets(w.p, c)[1] == 1
    box = []
    t.fills(w.p, c, box)
    assert len(box) == 1
    t.frame(w.p, c)
    t.runs(w.p, c)
    with pytest.raises(ValueError, match="no"):
        t.fails(w.p, c)
    assert not si.FRAMES
    assert s.count["stored"] == 0 and s.count["computed"] == 10
    assert not list(si.ROOT.glob("??/*/meta.json"))


def test_code_edited_after_the_start_is_not_trusted(w, monkeypatch):
    """The process runs the code it imported; the file may already say something else."""
    c = w.process()
    w.toy.plain(w.p, c)
    c = w.process()
    monkeypatch.setattr(si, "_START", (w.src / "toy_help.py").stat().st_mtime)
    w.toy.plain(w.p, c)
    assert w.computed() == ["plain"] and c._store.count["stored"] == 0


def test_only_slow_computations_and_their_own_time(w, monkeypatch):
    path = _put(w, "numpy", 1.0)
    monkeypatch.setattr(si, "MIN_SECONDS", 1e3)
    c = w.process()
    w.toy.nested(w.p, c, path)
    assert c._store.count["stored"] == 0
    clock = [0.0]
    monkeypatch.setattr(si.time, "perf_counter", lambda: clock[0])
    monkeypatch.setattr(si, "MIN_SECONDS", 1.0)
    c = w.process()
    s = c._store

    def slow(seconds, inner=None):
        def build():
            clock[0] += seconds
            return inner() if inner else np.ones(2)

        return build

    fn = w.toy.plain
    # 0.5 s of its own around a stored part of 5 s; then 0.6 + 0.6 s, the part not stored
    s.get("outer", fn, slow(0.5, lambda: s.get("part", fn, slow(5.0))))
    assert s.count["stored"] == 1
    s.get("outer2", fn, slow(0.6, lambda: s.get("part2", fn, slow(0.6))))
    assert s.count["stored"] == 2


# --------------------------------------------------------------------------- the folder


def test_room_is_made_by_age_of_use(w):
    c = w.process()
    for k in "abcd":
        w.toy.of(w.p, c, np.zeros(1000), key=k)
    metas = sorted(si.ROOT.glob("??/*/meta.json"), key=lambda f: f.read_text())
    for i, f in enumerate(metas):
        os.utime(f, (1e9 + i, 1e9 + i))
    w.computed()
    c = w.process()
    w.toy.of(w.p, c, np.zeros(1000), key="a")  # used: now the newest
    del c
    gc.collect()  # (a mapped file cannot be removed)
    size = max(sum(f.stat().st_size for f in m.parent.iterdir()) for m in metas)
    left = si.prune(2 * size)
    assert left <= 2 * size
    kept = [f for f in metas if f.exists()]
    assert metas[0] in kept and len(kept) == 2 and metas[3] in kept


def test_a_new_copy_takes_the_place_of_the_old(w):
    """Other code or tables: the entry nobody asks for any more goes. Another value held by the
    function: both stay."""
    c = w.process()
    w.toy.of(w.p, c, 1)
    c = w.process()
    w.toy.of(w.p, c, 2)
    del c
    gc.collect()
    assert len(list(si.ROOT.glob("??/*/meta.json"))) == 2
    w.write(toy_help="def scale():\n    return 2.0\n")
    c = w.process()
    w.toy.of(w.p, c, 1)
    assert c._store.count["replaced"] == 2
    assert len(list(si.ROOT.glob("??/*/meta.json"))) == 1 == len(list(si.ROOT.glob("??/*")))
    (w.data / "clean").mkdir(exist_ok=True)
    pl.DataFrame({"a": [1]}).write_parquet(w.data / "clean" / "t.parquet")
    del c
    gc.collect()
    c = w.process()
    w.toy.of(w.p, c, 1)
    assert len(list(si.ROOT.glob("??/*/meta.json"))) == 1


@pytest.mark.parametrize(
    "how", ["short", "gone", "meta", "zeros", "list", "plan", "arrays", "files", "class"]
)
def test_a_damaged_entry_is_computed_again(w, how):
    c = w.process()
    w.toy.of(w.p, c, 1)
    del c
    gc.collect()
    [data] = si.ROOT.glob("??/*/*.bin")
    if how == "short":
        data.write_bytes(data.read_bytes()[:10])
    elif how == "gone":
        data.unlink()
    elif how == "zeros":  # as long as before, its last block never written
        data.write_bytes(data.read_bytes()[:-8] + bytes(8))
    else:
        meta = json.loads((data.parent / "meta.json").read_text())
        if how == "files":
            meta["files"] = 3
        elif how == "arrays":
            meta["arrays"] = [["no type", None, "C", "x"]]
        elif how in ("plan", "class"):
            meta["plan"] = {"plan": [], "class": ["o", "veyra.no_module", "X", [], []]}[how]
        text = {"meta": "{", "list": "[1, 2]"}.get(how) or json.dumps(meta)
        (data.parent / "meta.json").write_text(text)
    w.computed()
    for again in (["of"], []):
        c = w.process()
        np.testing.assert_array_equal(w.toy.of(w.p, c, 1), np.ones(3))
        assert w.computed() == again


def _one_process(root: str) -> tuple:
    mp = pytest.MonkeyPatch()
    _point(mp, Path(root))
    w = World(Path(root))
    c = w.process()
    got = [w.toy.of(w.p, c, np.full(1000, i), key=f"k{i % 7}").sum() for i in range(40)]
    return got, c._store.why.most_common()


def test_several_processes_at_once(w):
    with ProcessPoolExecutor(3, mp_context=get_context("spawn")) as ex:
        res = list(ex.map(_one_process, [str(w.root)] * 3))
    assert all(got == [3.0] * 40 and not why for got, why in res), res
    c = w.process()  # and all of it can be read
    for i in range(7):
        w.toy.of(w.p, c, np.full(1000, i), key=f"k{i}")
    assert w.computed() == [], res


# --------------------------------------------------------------------------- the switch, memory


def test_off_unless_enabled(w, monkeypatch):
    from veyra.research.exec1530 import Ctx1530

    w.process()
    c = Ctx(w.p)
    w.toy.plain(w.p, c)
    assert c._store is None and type(c._cache) is dict and not si.ROOT.exists()
    assert si.enable(Ctx(w.p, fund={})) is None
    assert si.enable(Ctx(w.p, snapshot={})) is None
    lagless = Ctx1530.__new__(Ctx1530)
    Ctx.__init__(lagless, w.p)
    assert si.enable(lagless) is None
    monkeypatch.setenv(si.ENV, "0")
    assert si.enable(Ctx(w.p)) is None
    monkeypatch.delenv(si.ENV)
    monkeypatch.setattr(config, "HOLDOUT_OPEN", True)
    assert si.enable(Ctx(w.p)) is None


def test_the_context_keeps_the_most_recent_arrays():
    p = _panel(T=60, N=12)
    c = Ctx(p, fund={})
    one = p.ret.nbytes
    c.max_bytes = 3 * one
    calls = []

    def get(k):
        return c.get(k, lambda: (calls.append(k), p.ret + 1)[1])

    for k in "abc":
        get(k)
    c._cache["by hand"] = p.ret + 2
    get("a")
    get("d")  # b and c, the least recently used, go; what was put in by hand counts, but stays
    assert c.cached_keys() == {"a", "d", "by hand"} and calls == list("abcd")
    get("b")
    assert calls == list("abcdb") and "a" not in c.cached_keys()
    c.evict(c.cached_keys())  # the next alpha
    c.get("huge", lambda: np.zeros((10, *p.ret.shape)))  # larger than the bound: kept alone
    assert c.cached_keys() == {"huge"}  # (far over the bound: by hand or not)
    c.evict(set())
    calls.clear()
    for k in "abcde" * 10:  # more than fit, in turn: each is computed twice at most
        get(k)
    assert all(calls.count(k) <= 2 for k in "abcde")
    c.evict(set("abcde"))
    get("f")  # another alpha: the bound holds again
    assert sum(c._sizes.values()) <= c.max_bytes
    c.get("map", lambda: np.broadcast_to(1.0, (3, 3)))
    c.evict(set())
    assert not c.cached_keys() and not c._sizes


def test_the_bound_holds_whatever_is_asked_for():
    """Arrays asked for again stay, but never more than twice ``HARD`` times the bound; what comes
    back is always right."""
    p = _panel(T=60, N=12)
    c = Ctx(p, fund={})
    one = p.ret.nbytes
    c.max_bytes = 3 * one
    rng = np.random.default_rng(0)
    for i in range(600):
        k = int(rng.integers(20))
        if k >= 17:  # as many alphas do: by hand
            if f"h{k}" not in c._cache:
                c._cache[f"h{k}"] = p.ret + k
            got = c._cache[f"h{k}"]
        else:
            got = c.get(f"g{k}", lambda k=k: p.ret + k)
        np.testing.assert_array_equal(got, p.ret + k)
        held = sum(base.private_bytes(v) for v in c._cache.values())
        assert held <= (2 * c.HARD * 3 + 3) * one, (
            i
        )  # (the three by hand count at the next ``get``)
    assert c._again  # (some did stay)
    c._cache.clear()  # (the lab's worker does)
    c.get("new", lambda: p.ret + 1)
    assert set(c._sizes) == {"new"}


def test_a_loop_over_more_arrays_than_fit_makes_each_a_few_times_only():
    """An alpha that asks for the same nine arrays on every row, with room for six: they are not
    made anew on every round."""
    p = _panel(T=60, N=12)
    c = Ctx(p, fund={})
    c.max_bytes = 3 * p.ret.nbytes
    made: list[int] = []
    for _ in range(200):
        for k in range(9):
            c.get(f"g{k}", lambda k=k: made.append(k) or p.ret + k)
    assert len(made) <= 9 * (c.OFTEN + 2)


def test_a_function_that_gives_nothing_is_an_error():
    c = Ctx(_panel(T=60, N=12), fund={})
    with pytest.raises(ValueError, match="'gone'"):
        c.get("gone", lambda: None)
    assert "gone" not in c.cached_keys()


def test_a_memo_that_holds_a_class_counts_as_nothing():
    """``polars.DataFrame`` itself has an ``estimated_size``, too, one that cannot be called."""
    assert base.private_bytes({"kind": pl.DataFrame, "own": Ctx, "s": pl.Series}) == 0
    f = pl.DataFrame({"a": [1.0, 2.0]})
    assert base.private_bytes([f, pl.DataFrame]) == f.estimated_size()


def test_memos_are_trimmed_between_ideas(monkeypatch):
    """The largest memos go first, until the rest fit; small tables stay."""
    monkeypatch.setattr(base, "_MEMO_MODULES", ("toy_memos",))
    m = types.ModuleType("toy_memos.a")
    m.big = {"x": np.zeros(3 << 17)}  # 3 MB
    m.mid = [np.zeros(3 << 16)]  # 1.5 MB
    m.names = {"a": 1}
    m.objects = {1: type("Base", (), {"__module__": "veyra.toy"})()}
    m.objects[1].x = np.zeros(3 << 17)  # 3 MB held by an object of ours
    m.load = functools.lru_cache(lambda k: np.zeros(4 << 17))  # 4 MB
    m.every = functools.cache(lambda k: np.zeros(5 << 17))  # 5 MB
    m.load(1), m.every(1)
    monkeypatch.setitem(sys.modules, "toy_memos.a", m)
    held = base.trim_memos(2 << 20)
    assert held == (3 << 20) + (3 << 19) + (4 << 20) + (5 << 20) + (3 << 20)
    assert not m.load.cache_info().currsize and not m.every.cache_info().currsize
    assert not m.big
    assert len(m.mid) == 1 and m.names == {"a": 1}
    base.trim_memos(0)
    assert not m.objects and not m.mid and m.names == {"a": 1}
