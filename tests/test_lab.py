"""The alpha lab end to end on a small synthetic panel: a real supervisor with real worker
processes and clients, its own data root, and the parts that need no process on their own."""

from __future__ import annotations

import json
import math
import os
import sqlite3
import subprocess
import sys
import threading
import time
from dataclasses import replace
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.lab import answer, guard, service, store
from veyra.research import slots
from veyra.research.alphas.base import REGISTRY

REAL_NUMBA = config.DATA_DIR / "research" / "numba_cache"
SCORE_LIMIT = 4.0
WINDOW = (date(2012, 1, 3), date(2013, 2, 28))

IDEA = '''"""Two-day reversal: a stock pushed by impatient sellers comes back.

Data: daily returns
Sign: positive
"""
import numpy as np
from veyra.research import ops
from veyra.research.alphas import alpha

LAG = 1

@alpha("{name}", "T", "-", "{name} of the test")
def fn(p, ctx):
    {body}
'''


def idea(name: str, body: str) -> str:
    return IDEA.format(name=name, body=body.replace("\n", "\n    "))


def bench(threads: int):
    """The engine of the test's workers: 150 names whose return repeats, with the other sign,
    a fifth of the one two sessions before."""
    from veyra.lab.worker import LabCtx
    from veyra.research import costs, evaluate, fast_eval, leak

    evaluate.WINDOWS["ex"] = WINDOW
    p, snap, fund = leak.synthetic(T=560, N=150)
    ret = np.array(p.ret)
    for t in range(2, p.T):
        ret[t] -= 0.2 * ret[t - 2]
    p = replace(p, ret=ret.astype(np.float32), logp=np.cumsum(np.log1p(ret), 0),
                dv=p.dv.astype(np.float32))  # fmt: skip
    ctx = LabCtx(p, start_row=60, fund=fund, snapshot=snap)
    return fast_eval.Engine(p, ctx, costs.model(p), "ex", threads)


class Lab:
    """A running service, and what a client does with it."""

    def __init__(self, root: Path):
        self.root = root
        self.store = store.Store(root / "research" / f"u{config.UNIVERSE_SIZE}/lab/lab.sqlite")

    def send(self, code: str, **kw) -> int:
        return self.store.submit(code, kw.pop("author", "tester"), "idea.py", **kw)

    def wait(self, job: int, seconds: float = 40) -> dict:
        end = time.monotonic() + seconds
        while (j := self.store.job(job))["state"] in ("queued", "running"):
            assert time.monotonic() < end, f"job {job} still {j['state']}"
            time.sleep(0.05)
        j["tests"] = [self.store.test(i) for i in j["tests"]]
        return j

    def ask(self, code: str, **kw) -> dict:
        return self.wait(self.send(code, **kw))

    def cli(self, *args: str) -> subprocess.Popen:
        return subprocess.Popen([sys.executable, "-m", "veyra.cli", "lab", *args],
                                env=os.environ | {"VEYRA_DATA_DIR": str(self.root)}, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)  # fmt: skip


@pytest.fixture(scope="module")
def lab(tmp_path_factory):
    root = tmp_path_factory.mktemp("lab_data")
    mp = pytest.MonkeyPatch()
    mp.setenv("VEYRA_DATA_DIR", str(root))  # the workers' data root
    mp.setenv("NUMBA_CACHE_DIR", str(REAL_NUMBA))  # compiled loops, not data
    mp.setattr(slots, "LOCK_DIR", root / "research" / "locks")
    pnl = root / "research" / f"u{config.UNIVERSE_SIZE}" / "registry" / "pnl" / "ex"
    pnl.mkdir(parents=True)
    x = Lab(root)
    s = service.Service(2, x.store.path, {"score": SCORE_LIMIT}, "test_lab:bench",
                        free=lambda: 99.0)  # fmt: skip
    errors = []

    def run():
        try:
            s.run()
        except BaseException as e:  # noqa: BLE001 - shown by the fixture
            errors.append(e)

    th = threading.Thread(target=run)
    th.start()
    while x.store.service() is None and not errors:
        time.sleep(0.05)
    mp.undo()
    yield x
    with x.store.write():
        x.store.db.execute("UPDATE service SET stop = 1")
    th.join(60)
    assert not th.is_alive() and not errors, errors
    assert x.store.service()["state"] == "stopped"
    assert not x.store.rows("SELECT * FROM workers")


REVERSAL = idea("lab_rev2", "return -ops.delay(ctx.lr, LAG)")


def test_an_idea_gets_its_answer(lab):
    before = dict(REGISTRY)
    j = lab.ask(REVERSAL)
    assert j["state"] == "done", j["error"]
    t = j["tests"][0]
    r = t["result"]
    assert (t["name"], t["author"], t["status"]) == ("lab_rev2", "tester", "ok")
    assert r["window"].startswith("2012-01-03") and set(r["years"]) == {"2012", "2013"}
    assert r["sharpe"] > 3 and r["t"] > 3 and r["other_neutral"] == "industry"
    assert r["lookahead"]["synthetic"] == "pass"
    assert r["verdict"].startswith("clear") and t["verdict"] == r["verdict"]
    assert "daily returns" in t["data"] and "ctx.lr" in t["data"]
    text = answer.text(t)
    assert len(text.splitlines()) < 40 and "VERDICT: clear" in text and "Luck bar" in text
    assert before == REGISTRY


def test_the_same_idea_again_is_found_not_counted(lab):
    first = lab.ask(REVERSAL)["tests"][0]
    n = lab.store.count()
    renamed = REVERSAL.replace('"lab_rev2", "T"', '"lab_other", "T"').replace("impatient", "hasty")
    j = lab.ask(renamed)
    assert j["tests"][0]["id"] == first["id"] and lab.store.count() == n
    weak = idea("lab_weak", "return ops.delay(p.dv, 3)")  # below the t that starts the checks
    look = [lab.ask(weak, leak=k)["tests"][0]["result"]["lookahead"] for k in (False, True)]
    assert [x["synthetic"] for x in look] == [answer.UNCHECKED, "pass"]
    n = lab.store.count()
    changed = lab.ask(REVERSAL.replace("LAG = 1", "LAG = 3"))["tests"][0]
    assert changed["id"] != first["id"]
    assert lab.store.count()["ideas"] == n["ideas"] + 1


def test_a_copy_is_named(lab):
    first = lab.ask(REVERSAL)["tests"][0]
    j = lab.ask(idea("lab_rev2_again", "return -3 * ops.delay(ctx.lr, LAG) + 0.01"))
    r = j["tests"][0]["result"]
    assert r["verdict"] == f"copy of lab_rev2 (#{first['id']})"
    assert r["nearest"][0]["corr"] > 0.99 and r["rest_sharpe"] is None or abs(r["rest_t"]) < 2


def test_faulty_code_fails_alone(lab):
    two = (
        idea("lab_bad", "return p.nothing_like_this")
        + """
@alpha("lab_good", "T", "-", "the other function of the file")
def good(p, ctx):
    return -ops.delay(ctx.lr, 2)
"""
    )
    j = lab.ask(two)
    bad, good = j["tests"]
    assert bad["status"] == "failed" and "nothing_like_this" in bad["error"]
    assert "line 14: return p.nothing_like_this" in bad["error"] and "FAILED" in answer.text(bad)
    assert good["status"] == "ok"
    for code, why in (("def f(:", "not valid Python"), ("x = 1", "no thesis"),
                      (idea("rev", "return ctx.lr"), "use lab_"),
                      (idea("lab_shape", "return ctx.lr[1:]"), "shape"),
                      (idea("lab_empty", "return ctx.lr * np.nan"), "empty")):  # fmt: skip
        t = lab.ask(code)["tests"][0]
        assert t["status"] == "failed" and why in t["error"], t["error"]


def test_an_idea_cannot_write_or_change_its_inputs(lab, tmp_path):
    target = (tmp_path / "x.npy").as_posix()
    memmap = f'np.lib.format.open_memmap("{target}", mode="w+", shape=(3,))'
    for name, body, why in (
        ("lab_w1", f'np.save("{target}", p.ret)\nreturn ctx.lr', "writes nothing"),
        ("lab_w2", f"{memmap}\nreturn ctx.lr", "must not write files"),
        ("lab_w3", "p.ret[5:] = 0\nreturn ctx.lr", "read-only"),
        ("lab_w4", "ctx.lr[5:] = 0\nreturn ctx.lr", "read-only"),
        ("lab_w5", "x = ctx.get('x', lambda: p.ret * 2)\nx[3] = 1\nreturn x", "read-only"),
        ("lab_w6", "p.ret = ctx.lr\nreturn ctx.lr", "does not own"),
    ):
        t = lab.ask(idea(name, body))["tests"][0]
        assert t["status"] == "failed" and why in t["error"], t["error"]
    assert not list(tmp_path.iterdir())


def test_look_ahead_is_reported(lab):
    t = lab.ask(idea("lab_future", "return ops.delay(ctx.lr, LAG) * 0 + np.roll(p.ret, -1, 0)"))
    r = t["tests"][0]["result"]
    assert r["verdict"] == "look-ahead suspected" and "future_rows" in r["lookahead"]["synthetic"]


LOOP = "x = 0\nwhile True:\n    x += {k}\nreturn ctx.lr"


def test_endless_loop_and_killed_worker(lab):
    """The first is stopped at the limit, the second dies with its worker; both ideas fail with
    the reason, and new workers answer the next one."""
    loop = lab.send(idea("lab_loop", LOOP.format(k=1)))
    dies = lab.send(idea("lab_dies", LOOP.format(k=2)))
    pid = None
    while pid is None:
        w = lab.store.row("SELECT * FROM workers WHERE job = ? AND stage = 'score'", dies)
        pid = w and w["pid"]
        time.sleep(0.02)
    os.kill(pid, 9)
    j = lab.wait(dies)
    assert j["state"] == "failed" and "died" in j["error"] and j["tests"][0]["name"] == "lab_dies"
    j = lab.wait(loop)
    assert j["state"] == "failed" and "time limit of 4 s in stage 'score'" in j["error"]
    assert lab.ask(idea("lab_after", "return ops.delay(ctx.lr, 5)"))["state"] == "done"


def test_two_clients_at_once(lab, tmp_path):
    ps = []
    for k in (6, 7):
        f = tmp_path / f"i{k}.py"
        f.write_text(idea(f"lab_c{k}", f"return ops.delay(ctx.lr, {k})"), encoding="utf-8")
        ps.append(lab.cli("test", str(f), "--wait", "--json", "--author", f"client{k}"))
    got = []
    for p in ps:
        out, err = p.communicate(timeout=60)
        assert p.returncode == 0, err
        got.append(json.loads(out)[0])
    assert [(t["name"], t["author"]) for t in got] == [("lab_c6", "client6"), ("lab_c7", "client7")]
    out, _ = lab.cli("status").communicate(timeout=30)
    assert "service: running" in out


def test_search_notes_and_top(lab):
    t = lab.ask(REVERSAL)["tests"][0]
    st = lab.store
    assert t["id"] in [r["id"] for r in st.search("impatient sell", limit=99)]
    assert any(r["name"] == "lab_bad" for r in st.search("nothing_like_this"))  # failures too
    assert st.search("zebra") == []
    st.note(t["id"], "a zebra in the winter quarter", "critic")
    assert [r["id"] for r in st.search("zebra wint")] == [t["id"]]
    assert "critic: a zebra" in answer.text(st.test(t["id"]))
    with pytest.raises(KeyError):
        st.note(10**6, "x", "y")
    top = st.top()
    assert top == sorted(top, key=lambda r: -r["sharpe"]) and st.top(family="t") == top
    assert all(r["verdict"] != "look-ahead suspected" for r in top)
    assert st.top(data="no such data") == []


def test_one_supervisor_only(lab, monkeypatch):
    monkeypatch.setattr(slots, "LOCK_DIR", lab.root / "research" / "locks")
    with pytest.raises(service.Busy):
        service.Service(1, lab.store.path).run()


# --------------------------------------------------------------------------- without a service


def test_no_worker_without_memory(tmp_path):
    s = service.Service(1, tmp_path / "lab.sqlite", free=lambda: service.KEEP_FREE + 1)
    th = threading.Thread(target=s.run)
    th.start()
    st = store.Store(tmp_path / "lab.sqlite")
    while (st.service() or {}).get("state") != "paused, short of memory":
        time.sleep(0.05)
    assert not st.rows("SELECT * FROM workers")
    with st.write():
        st.db.execute("UPDATE service SET stop = 1")
    th.join(20)
    assert not th.is_alive()


def test_luck_bar_is_the_best_of_worthless_ideas():
    n, T = 300, 1000
    x = np.random.default_rng(1).normal(size=(60, n, T), scale=0.01).astype(np.float32)
    best = (x.mean(2) / x.std(2)).max(1).mean() * math.sqrt(answer.ANN)
    assert answer.luck_bar(n, T) == pytest.approx(best, rel=0.05)
    assert answer.luck_bar(1, T) == answer.luck_bar(100, 0) == 0


def test_nearest_in_library_and_lab(tmp_path):
    rng = np.random.default_rng(2)
    days = np.arange("2012-01-02", "2014-01-02", dtype="datetime64[D]")
    x = rng.normal(0.0005, 0.01, (4, len(days)))
    (tmp_path / "pnl").mkdir()

    def write(name, y, d=days):
        pl.DataFrame({"date": d, "gross_h0": y}).write_parquet(tmp_path / f"pnl/{name}.parquet")

    for i in range(3):
        write(f"a{i}", x[i])
    write("short", x[0][:-1], days[:-1])  # other sessions: left out
    st = store.Store(tmp_path / "lab.sqlite")
    known = answer.Known(tmp_path / "pnl", st, days)
    assert known.names == ["a0", "a1", "a2"]
    y = -0.9 * x[1] + 0.1 * x[3]
    near = known.nearest(y)
    assert near["nearest"][0]["name"] == "a1" and near["nearest"][0]["corr"] < -0.98
    left = y - np.column_stack([np.ones(len(y)), x[:3].T]) @ np.linalg.lstsq(
        np.column_stack([np.ones(len(y)), x[:3].T]), y, rcond=None)[0]  # fmt: skip
    assert near["rest_r2"] == pytest.approx(1 - left.var() / y.var(), abs=1e-4)
    base = {"job": 1, "author": "x", "name": "lab_y", "source": "lab", "thesis": "", "data": "",
            "status": "ok", "config": "c1", "verdict": "weak"}  # fmt: skip
    i = st.add_test(base, days, y, y)
    assert known.nearest(y)["nearest"][0] == {
        "name": "lab_y", "id": i, "sibling": False, "corr": pytest.approx(1, abs=1e-5),
        "sharpe": pytest.approx(answer._sharpe(y), rel=1e-4)}  # fmt: skip
    assert known.nearest(y, config="c1")["nearest"][0]["name"] == "a1"  # not itself
    write("a3", x[3])
    known.refresh_library()
    assert known.names[-1] == "a3" and len(list(tmp_path.glob("library_*.npy"))) >= 1


def test_store_survives_a_kill(tmp_path):
    """A process that writes tests without a pause is killed: every test it finished is there
    with its P&L and its words, and the file is sound."""
    path = tmp_path / "lab.sqlite"
    code = f"""
import numpy as np
from veyra.lab.store import Store
st, days = Store({str(path)!r}), np.arange(2000).astype("datetime64[D]")
base = dict(job=1, author="x", name="lab_k", source="lab", thesis="t", data="", status="ok",
            config="c", verdict="weak")
while True:
    st.add_test(base, days, np.ones(2000), np.ones(2000))
"""
    p = subprocess.Popen([sys.executable, "-c", code])
    st = store.Store(path)
    while st.count()["tests"] < 50:
        time.sleep(0.02)
    p.kill()
    p.wait()
    assert st.row("PRAGMA integrity_check")["integrity_check"] == "ok"
    tests, m = st.pnl(np.arange(2000).astype("datetime64[D]"))
    assert len(tests) == st.count()["tests"] == len(m) and m.min() == 1
    assert len(st.search("lab_k", limit=10**6)) == len(tests)


def test_a_check_out_of_time_keeps_the_result(tmp_path):
    st = store.Store(tmp_path / "lab.sqlite")
    job = st.submit(REVERSAL, "x", "f.py")
    st.register(1)
    st.claim(1)
    days = np.arange(9).astype("datetime64[D]")
    result = {"lookahead": {"synthetic": answer.UNCHECKED}}
    i = st.add_test({"job": job, "idea": 1, "author": "x", "name": "lab_rev2", "source": "lab",
                     "thesis": "", "data": "", "status": "ok", "config": "c", "verdict": "weak",
                     "result": json.dumps(result)}, days, np.ones(9), np.ones(9))  # fmt: skip
    st.lost(job, "lab_rev2", "over the time limit", "look-ahead, real data")
    assert st.job(job)["tests"] == [i] and st.test(i)["status"] == "ok"
    assert st.test(i)["result"]["lookahead"]["stopped"] == "over the time limit"


def test_many_writers(tmp_path):
    def client(k):
        s = store.Store(tmp_path / "lab.sqlite")
        for i in range(5):
            s.submit(f"{k} {i}", f"c{k}")
        s.close()

    ths = [threading.Thread(target=client, args=(k,)) for k in range(40)]
    [t.start() for t in ths]
    [t.join() for t in ths]
    st = store.Store(tmp_path / "lab.sqlite")
    assert st.count()["queued"] == 200
    st.register(1)
    first = st.claim(1)
    st.requeue(first["id"], "gone")
    for _ in range(store.MAX_ATTEMPTS):  # the first time did not count
        assert st.claim(1)["id"] == first["id"]
        assert st.count()["running"] == 1
        st.requeue(first["id"], "gone", blame=True)
    j = st.job(first["id"])
    assert j["state"] == "failed" and "3 attempts" in st.test(j["tests"][0])["error"]
    st.claim(1)
    assert st.orphans() == 1 and st.count()["queued"] == 199
    with pytest.raises(sqlite3.IntegrityError), st.write():
        st.db.execute("DELETE FROM jobs")
        st.db.execute("INSERT INTO axes VALUES ('a', NULL), ('a', NULL)")
    assert st.count()["queued"] == 199  # nothing of a failed transaction stays


def test_the_registry_stays_as_it_was():
    before = dict(REGISTRY)
    with guard.private(idea("lab_x", "return ctx.lr")) as alphas:
        assert [a.name for a in alphas] == ["lab_x"] and guard.MODULE in sys.modules
        assert "lab_x" not in REGISTRY
    broken = IDEA.format(name="lab_y", body="return 1") + "\n1 / 0\n"
    with pytest.raises(ZeroDivisionError), guard.private(broken):
        pass
    assert before == REGISTRY and guard.MODULE not in sys.modules


def test_scan():
    ok = idea("lab_x", "return ctx.get('k', lambda: ctx.fund('mcap')) * p.open")
    assert guard.scan(ok) == []
    assert guard.describe(ok)[1] == "daily returns; fund:mcap p.open"
    for body in ("import os", "from veyra.research import ops, library", "open('x')",
                 "pl.DataFrame().write_parquet('x')", "ctx._cache.clear()", "np.random.seed(1)",
                 "x = 'data/research/u2000/registry/pnl'", "x = 'reports/holdout/a.md'"):  # fmt: skip
        assert len(guard.scan(idea("lab_x", f"{body}\nreturn 1"))) == 1, body


def test_the_example_of_the_readme(lab):
    page = (config.PROJECT_ROOT / "docs" / "lab" / "README.md").read_text(encoding="utf-8")
    j = lab.ask(page.split("```python\n")[1].split("```")[0], leak=True)
    assert [t["status"] for t in j["tests"]] == ["ok", "ok"], j
    assert [t["result"]["lookahead"]["synthetic"] for t in j["tests"]] == ["pass", "pass"]


def test_client_is_light(tmp_path):
    from veyra.research import panel

    assert store.lab_dir() == panel.research_dir() / "lab"
    code = ("import sys; from veyra.cli import main; main(['lab', 'search', 'x']); "
            "main(['lab', 'count']); print({'polars', 'numba', 'veyra.research.alphas'} & "
            "set(sys.modules))")  # fmt: skip
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True,
                         env=os.environ | {"VEYRA_DATA_DIR": str(tmp_path)})  # fmt: skip
    assert out.stdout.strip().endswith("set()"), out.stdout + out.stderr
