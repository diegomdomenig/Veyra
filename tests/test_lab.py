"""The alpha lab end to end on a small synthetic panel: a real supervisor with real worker
processes and clients, its own data root, and the parts that need no process on their own."""

from __future__ import annotations

import importlib.util
import json
import logging
import math
import multiprocessing
import os
import re
import sqlite3
import subprocess
import sys
import threading
import time
import types
from dataclasses import replace
from datetime import date, datetime
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.lab import answer, client, guard, hours, memory, service, store, trading, worker
from veyra.research import slots, timing
from veyra.research.alphas.base import REGISTRY

REAL_NUMBA = Path(sys.prefix) / "numba_cache"  # as in the service
SCORE_LIMIT = 4.0
WINDOW = (date(2012, 1, 3), date(2013, 2, 28))
FUND = "clean/fund.parquet"

IDEA = '''"""Two-day reversal: a stock pushed by impatient sellers comes back.

Data: daily returns
Sign: positive
"""
import numpy as np
from veyra.research import ops
from veyra.research.alphas import alpha

LAG = 1

@alpha("{name}", "T", "-", "{name} of the test", at="{at}")
def fn(p, ctx):
    {body}
'''


def idea(name: str, body: str, at: str = "close") -> str:
    return IDEA.format(name=name, at=at, body=body.replace("\n", "\n    "))


def no_auctions(p) -> pl.DataFrame:
    """Instead of ``opening.auctions``: the panel's own opening prices are used."""
    return pl.DataFrame(schema={"security_id": pl.String, "session_date": pl.Date,
                                "price": pl.Float64, "shares": pl.Float64})  # fmt: skip


def made_up():
    """150 names whose return repeats, with the other sign and overnight, a fifth of the one two
    sessions before: (panel, snapshots, fundamentals)."""
    from veyra.research import leak

    p, snap, fund = leak.synthetic(T=560, N=150)
    ret = np.array(p.ret)
    for t in range(2, p.T):
        ret[t] -= 0.2 * ret[t - 2]
    logp = np.cumsum(np.log1p(ret), 0)
    k = 50 * np.exp(logp) / p.close  # the prices go along, and the day from open to close stays
    p = replace(p, ret=ret.astype(np.float32), logp=logp, r_on=(1 + ret) / (1 + p.r_id) - 1,
                **{x: (getattr(p, x) * k).astype(np.float32) for x in ("open", "high", "low", "close", "vwap")},
                dv=p.dv.astype(np.float32))  # fmt: skip
    return p, snap, fund


def bench(threads: int):
    """The engine of the test's workers. The file ``FUND`` plays the tables behind the arrays
    that come ready made."""
    from veyra.lab.worker import LabCtx
    from veyra.research import evaluate, factors, fast_eval, opening, panel

    evaluate.WINDOWS["is"] = WINDOW
    opening.auctions = no_auctions
    panel.cache_path = lambda: Path("made_up")
    worker.LOOK = 0.2
    p, snap, fund = made_up()
    ctx = LabCtx(p, start_row=60, fund=fund, snapshot=snap)
    # the loops of the factor models: compiled once, which takes longer than ``SCORE_LIMIT``, and
    # for arrays that are read-only, as the worker makes them
    guard.freeze(vars(p))
    factors.model(ctx, ["beta"]).residual(5), factors.pca(ctx, k=2).s_score(20)
    ctx.evict(set())
    ctx.stamps = ({(f := str(config.DATA_DIR / FUND)): guard.stamp(f)}, {}, {})
    return trading.prepare(fast_eval.Engine(p, ctx, None, "is", threads), "close")


class Lab:
    """A running service, and what a client does with it."""

    def __init__(self, root: Path):
        self.root = root
        self.free = 99.0  # GB the service believes to be free on the PC
        self.store = store.Store(root / "research" / f"u{config.UNIVERSE_SIZE}/lab/lab.sqlite")

    def send(self, code: str, **kw) -> int:
        return self.store.submit(code, kw.pop("author", "tester"), "idea.py", **kw)

    def wait(self, job: int, seconds: float = 90) -> dict:
        end = time.monotonic() + seconds
        while (j := self.store.job(job))["state"] not in ("done", "failed"):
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
    pnl = root / "research" / f"u{config.UNIVERSE_SIZE}" / "registry" / "pnl" / "is"
    pnl.mkdir(parents=True)
    p = made_up()[0]  # the same returns as a table, for ideas that read files
    days, names = np.repeat(p.dates, len(p.ids)), np.tile(np.array(p.ids), p.T)
    table = pl.DataFrame({"date": days, "security_id": names, "ret": p.ret.ravel()})
    table = table.with_columns(pl.col("date").cast(pl.Date)).drop_nans()
    for year in table["date"].dt.year().unique():
        (root / f"clean/bars/{year}").mkdir(parents=True)
        table.filter(pl.col("date").dt.year() == year).write_parquet(
            root / f"clean/bars/{year}/x.parquet")  # fmt: skip
    x = Lab(root)
    s = service.Service(2, x.store.path, {"score": SCORE_LIMIT}, "test_lab:bench",
                        free=lambda: x.free, always=True)  # fmt: skip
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
    yield x
    with x.store.write():
        x.store.db.execute("UPDATE service SET stop = 1")
    th.join(60)
    mp.undo()  # not before: the service starts new workers all the time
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
    assert t["verdict"].startswith("clear") and "verdict" not in r and "bar" not in r
    assert "daily returns" in t["data"] and "ctx.lr" in t["data"]
    text = answer.text(t)
    assert len(text.splitlines()) < 40 and "VERDICT: clear" in text and "Luck bar" in text
    years = lab.store.row("SELECT days, gross_h0 FROM pnl JOIN axes USING (axis) WHERE test = ?", t["id"])
    assert t["periods"] == answer.by_period(years["days"], years["gross_h0"])
    assert t["periods"]["2012-17"] == pytest.approx(r["sharpe"], rel=1e-4)  # (made up until 2013)
    assert set(t["periods"]) == {"2012-17"} and f"; 2012-17 {r['sharpe']:.2f}" in text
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
    assert j["tests"][0]["verdict"] == f"{first['verdict']}; copy of lab_rev2 (#{first['id']})"
    assert r["nearest"][0]["corr"] > 0.99 and r["rest_sharpe"] is None or abs(r["rest_t"]) < 2
    assert "nothing of its own is left" in answer.text(j["tests"][0])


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
                      (idea("lab_interrupt", "raise KeyboardInterrupt('stop')"), "KeyboardInterrupt: stop (line"),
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
    assert t["tests"][0]["verdict"] == "look-ahead suspected" and "future_rows" in r["lookahead"]["synthetic"]
    assert r["check"]["gb"] > 0 and not list(lab.store.path.parent.glob("cache/scores_*/*"))  # (done: not kept)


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


def test_the_variants_after_a_slow_one_are_tested(lab):
    """The second hangs: the first keeps its result and gets its look-ahead checks, the third
    is tested by the next worker, and the client gets all of it as one answer."""
    more = """
@alpha("{0}", "T", "-", "another variant")
def {0}(p, ctx):
    {1}
"""
    j = lab.ask(idea("lab_v1", "return -ops.delay(ctx.lr, 1) * 1.5")
                + more.format("lab_v2", "while True: pass")
                + more.format("lab_v3", "return ops.delay(ctx.lr, 8)"), leak=True)  # fmt: skip
    got = {t["name"]: t for t in j["tests"]}
    assert {k: t["status"] for k, t in got.items()} == {
        "lab_v1": "ok", "lab_v2": "failed", "lab_v3": "ok"}  # fmt: skip
    assert j["state"] == "done" and "time limit" in got["lab_v2"]["error"]
    for k in ("lab_v1", "lab_v3"):
        assert got[k]["result"]["lookahead"]["synthetic"] == "pass"


def test_no_idea_changes_the_next(lab):
    def sharpe(name, body):
        t = lab.ask(idea(name, body), again=True)["tests"][0]
        assert t["status"] == "ok", t["error"]
        return t["result"]["sharpe"]

    luck = ("lab_luck", "return np.random.rand(*p.ret.shape)")
    first = sharpe(*luck)
    sharpe("lab_draws", "return ops.delay(ctx.lr, 2) * np.random.rand(3)[0]")
    assert sharpe(*luck) == first


def test_a_shortage_of_memory_is_not_the_idea_s_fault(lab):
    """Room for 1 GB: an allocation of 3 fails in the worker, the job waits and comes back when
    there is memory. Below the line the largest worker is stopped, its job is not to blame."""
    big = idea("lab_big", "x = np.empty(3 << 27)\nreturn ops.delay(ctx.lr, 9) * len(x)")
    try:
        lab.free = service.KEEP_FREE + service.MARGIN + 1
        time.sleep(0.5)
        job = lab.send(big)
        end = time.monotonic() + 60
        while not (j := lab.store.job(job))["after"]:
            assert j["state"] != "failed" and time.monotonic() < end, j
            time.sleep(0.05)
        assert j["state"] == "queued" and j["returns"] == 1 and j["after"] > time.time() + 30
        lab.free = 99.0
        with lab.store.write():
            lab.store.db.execute("UPDATE jobs SET after = 0 WHERE id = ?", (job,))
        assert lab.wait(job, 60)["tests"][0]["status"] == "ok"

        # it holds more than the worker without a job, so it is the one that is stopped first: the
        # next follows a second later, when a job as short as this might be over
        slow = idea("lab_slow", "x = np.ones(1 << 27)\nfor i in range(3 * 10**7): pass\nreturn ctx.lr * x[0] / 2")
        job, end = lab.send(slow), time.monotonic() + 60
        row = "SELECT pid FROM workers WHERE job = ? AND stage = 'score'"
        while not (w := lab.store.row(row, job)) or memory.private_gb(w["pid"]) < 1:
            assert time.monotonic() < end and not lab.store.job(job)["tests"], "it was not seen at work"
            time.sleep(0.01)
        lab.free = 1.0
        while lab.store.row("SELECT COUNT(*) n FROM workers")["n"]:
            assert time.monotonic() < end
            time.sleep(0.02)
    finally:
        lab.free = 99.0
    with lab.store.write():
        lab.store.db.execute("UPDATE jobs SET after = 0 WHERE id = ?", (job,))
    j = lab.wait(job, 90)
    assert j["tests"][0]["status"] == "ok" and j["attempts"] == 1 and j["returns"] == 1


def test_time_the_pc_slept_does_not_count(lab, monkeypatch):
    job = lab.send(idea("lab_slept", "for i in range(3 * 10**7): pass\nreturn ctx.lr * 0.7"))
    while not lab.store.row("SELECT 1 FROM workers WHERE job = ? AND stage = 'score'", job):
        time.sleep(0.02)
    clock = types.SimpleNamespace(**vars(time))
    clock.time = lambda: time.time() + 3600
    monkeypatch.setattr(service, "time", clock)
    late = "SELECT 1 FROM workers WHERE job = ? AND since > ?"  # it got the hour back
    while lab.store.job(job)["state"] == "running" and not lab.store.row(
        late, job, time.time() + 9
    ):
        time.sleep(0.01)
    monkeypatch.undo()
    assert lab.wait(job)["tests"][0]["status"] == "ok"


READ = """import functools
from veyra import config

@functools.cache
def cached():
    return table()

KEPT = {{}}
def kept():
    return KEPT.setdefault(1, table())

def table():
    df = {how}(config.DATA_DIR / "clean/bars/*/*.parquet").sort("security_id", "date")
    return df.with_columns(x=pl.col("ret").shift(-1).over("security_id")).collect()  # wrong

{more}
def fn_of(df, p):
    ids = pl.DataFrame({{"security_id": p.ids, "j": np.arange(len(p.ids))}})
    days = pl.DataFrame({{"date": p.dates, "i": np.arange(p.T)}})
    d = df.join(ids, on="security_id").join(days.with_columns(pl.col("date").cast(pl.Date)), on="date")
    out = np.full(p.ret.shape, np.nan)
    out[d["i"].to_numpy(), d["j"].to_numpy()] = d["x"].to_numpy()
    return out"""


@pytest.mark.parametrize("name, how, more, get", [
    ("plain", "pl.scan_parquet", "", "table()"),
    ("cached", "pl.scan_parquet", "", "cached()"),
    ("kept", "pl.scan_parquet", "", "kept()"),
    ("module", "pl.scan_parquet", "TAB = table()", "TAB"),
    ("bound", "scan_parquet", "", "table()"),
])  # fmt: skip
def test_a_wrong_shift_in_a_table_is_found(lab, name, how, more, get):
    """Wherever the file keeps what it read, the check on real data runs it in the cut world."""
    head = "import polars as pl\nfrom polars import scan_parquet\n" + READ.format(
        how=how, more=more
    )
    code = idea(f"lab_read_{name}", f"return fn_of({get}, p)").replace("LAG = 1", head)
    t = lab.ask(code)["tests"][0]
    assert t["status"] == "ok" and t["verdict"] == "look-ahead suspected", t
    assert "found: look-ahead" in t["result"]["lookahead"]["real"]


def test_a_changed_table_makes_a_new_test(lab):
    file = lab.root / "clean/extra.parquet"
    pl.DataFrame({"date": [date(2012, 5, 1)], "x": [1.0]}).write_parquet(file)
    code = idea("lab_extra", "x = pl.read_parquet(config.DATA_DIR / 'clean/extra.parquet')['x'][0]\n"
                "return ops.delay(ctx.lr, 4) * x").replace(
                "LAG = 1", "import polars as pl\nfrom veyra import config")  # fmt: skip
    first, again = (lab.ask(code)["tests"][0]["id"] for _ in range(2))
    assert first == again
    pl.DataFrame({"date": [date(2012, 5, 1)], "x": [-1.0]}).write_parquet(file)
    ideas = lab.store.count()["ideas"]
    new = lab.ask(code)["tests"][0]
    assert new["id"] != first and lab.store.count()["ideas"] == ideas
    assert new["result"]["sharpe"] == pytest.approx(
        -lab.store.test(first)["result"]["sharpe"], 0.01
    )


def test_a_table_replaced_during_the_check_gives_no_verdict(lab):
    """The check compares scores computed at different times: the idea is tested anew."""
    file = lab.root / "clean" / "moving.parquet"
    table = pl.DataFrame({"date": [date(2012, 1, 3)], "x": [1.0]})
    table.write_parquet(file)
    code = idea("lab_moving", "t = pl.read_parquet(config.DATA_DIR / 'clean/moving.parquet')\n"
                "return -ops.delay(ctx.lr, 1) * t['x'][0]").replace(
                    "LAG = 1", "import polars as pl\nfrom veyra import config")  # fmt: skip
    j = lab.send(code, leak=True)
    end = time.monotonic() + 60
    while not (r := lab.store.row("SELECT * FROM workers WHERE stage LIKE 'look-ahead%'")):
        assert time.monotonic() < end
        time.sleep(0.01)
    assert r["job"] == j
    table.with_columns(x=pl.lit(2.0)).write_parquet(file)
    while not lab.store.job(j)["returns"]:
        assert time.monotonic() < end + 60
        time.sleep(0.01)
    with lab.store.write():  # (it would wait a minute)
        lab.store.db.execute("UPDATE jobs SET after = 0 WHERE id = ?", (j,))
    done = lab.wait(j)
    (t,) = done["tests"]
    assert done["returns"] == 1 and t["result"]["lookahead"]["synthetic"] == "pass"
    old = lab.store.known(t["config"], t["panel"])
    assert old == t["id"]
    first = lab.store.rows("SELECT id FROM tests WHERE name = 'lab_moving' ORDER BY id")[0]["id"]
    first = lab.store.test(first)
    assert first["id"] < t["id"] and "pending" not in first["verdict"]
    assert "built again" in first["result"]["lookahead"]["stopped"]


def test_tables_built_again_make_a_new_test(lab):
    """``ctx.fund`` and ``ctx.snap`` come ready made: no read of the idea shows their tables. When
    these change, the workers take in the new ones and the old answer is not given again."""
    code = idea("lab_size", "return -ops.delay(ctx.fund('mcap'), 1)")

    def settled(*old) -> int:
        """The answer that stays. A worker may answer from the old tables until it has looked
        twice; such an answer is not given again either."""
        end, before = time.monotonic() + 90, None
        while (i := lab.ask(code)["tests"][0]["id"]) in old or i != before:
            assert time.monotonic() < end
            before = i
            time.sleep(0.2)
        return i

    pl.DataFrame({"x": [1.0]}).write_parquet(lab.root / FUND)
    first = settled()
    pl.DataFrame({"x": [1.0, 2.0]}).write_parquet(lab.root / FUND)
    second = settled(first)
    assert second > first and lab.ask(code)["tests"][0]["id"] == second


def test_no_idea_changes_the_list_of_names(lab):
    by_name = idea("lab_names", "x = np.array([hash(s) % 97 for s in map(str.lower, p.ids)])\n"
                   "return np.where(np.isfinite(ctx.lr), x, np.nan)".replace(
                       "hash(s)", "sum(map(ord, s)) * 31"))  # fmt: skip
    first = lab.ask(by_name)["tests"][0]["result"]
    for k, change in enumerate((
        "p.ids.sort(key=lambda s: s[::-1])", "p.ids.reverse()", "p.ids[0] = 'x'",
        "list.sort(p.ids)", "names = p.ids\nnames += ['x']", "p.cik.clear()" if made_up()[0].cik else "p.ids.pop()",
    )):  # fmt: skip
        t = lab.ask(idea(f"lab_change{k}", f"{change}\nreturn ctx.lr"))["tests"][0]
        assert t["status"] == "failed" and "read-only" in t["error"], t["error"]
    own = "names = sorted(p.ids)\nnames.reverse()\nreturn ops.delay(ctx.lr, 6) * len(names)"
    assert lab.ask(idea("lab_own_list", own))["tests"][0]["status"] == "ok"
    assert lab.ask(by_name, again=True)["tests"][0]["result"]["sharpe"] == first["sharpe"]


def test_errors_and_names_nobody_can_read(lab):
    odd = "class Odd(Exception):\n    def __str__(self):\n        raise ValueError('no text')\n"
    t = lab.ask(idea("lab_odd", "raise Odd()").replace("LAG = 1", odd))["tests"][0]
    assert t["status"] == "failed" and "Odd: (an error without a readable text)" in t["error"]
    t = lab.wait(lab.store.submit_name("mom_12_l", "x"))["tests"][0]
    assert "the library has no alpha 'mom_12_l'" in t["error"] and len(t["error"]) < 300


def test_a_name_that_is_close_is_told(toys):
    from veyra.lab import worker

    assert worker.named("toy_a").name == "toy_a"
    with pytest.raises(guard.Refused, match="no alpha 'toy_x'; close to it: toy_"):
        worker.named("toy_x")


def test_tested_again_a_checked_idea_is_checked_again(lab):
    weak = idea("lab_weak2", "return ops.delay(p.dv, 4)")
    assert abs(lab.ask(weak, leak=True)["tests"][0]["result"]["t"]) < answer.WEAK_T
    look = lab.ask(weak, again=True)["tests"][0]["result"]["lookahead"]
    assert look["synthetic"] == "pass" and look["real"] != answer.UNCHECKED


def test_events(lab):
    fall = "ctx.r_now < np.nanquantile(ctx.r_now, 0.02)"
    t = lab.ask(idea("lab_event_nan", f"return np.where({fall}, 1.0, np.nan)"))["tests"][0]
    assert t["status"] == "failed" and "the P&L never moves" in t["error"]
    rare = "x = np.zeros(p.ret.shape)\nx[300, :5] = 1\nreturn x"  # far less than one name a day
    t = lab.ask(idea("lab_event_rare", rare))["tests"][0]
    assert t["status"] == "ok" and "nan" not in t["verdict"], t["error"]


def test_exit_codes_and_odd_numbers(lab, tmp_path):
    f = tmp_path / "i.py"
    f.write_text(idea("lab_bad2", "return p.nothing"), encoding="utf-8")

    def run(*args, root=lab.root):
        p = subprocess.run([sys.executable, "-m", "veyra.cli", "lab", *args], text=True,
                           capture_output=True, encoding="utf-8", timeout=60,
                           env=os.environ | {"VEYRA_DATA_DIR": str(root), "PYTHONUTF8": "1"})  # fmt: skip
        assert "Traceback" not in p.stderr, p.stderr
        return p.returncode, p.stdout + p.stderr

    assert run("test", str(f), "--wait")[0] == 1  # no alpha of the file gave a result
    code, text = run("test", str(f), root=tmp_path / "other")
    assert code == 2 and "job j1 is queued, but the service is not running" in text
    code, text = run("show", "j1", "--json", root=tmp_path / "other")
    assert code == 0 and json.loads(text) == {"job": 1, "state": "queued"}
    for odd in ("²", "j²", "j" + "9" * 30, "9" * 30, "j", ""):
        assert run("show", odd)[0] == 1, odd
    assert run("note", "9" * 30, "text")[0] == 2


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
    lab.ask(idea("lab_lost", "return p.never_heard_of"))
    st = lab.store
    assert t["id"] in [r["id"] for r in st.search("impatient sell", limit=99)]
    assert any(r["name"] == "lab_lost" for r in st.search("never_heard_of"))  # failures too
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
    st.set_library([("toy_mom", "D", "price momentum of a year", "close", 0.5)])
    hits = st.search_library("momentum")
    assert hits and all(h["source"] == "library" and h["thesis"] for h in hits)
    out, _ = lab.cli("search", "momentum").communicate(timeout=30)
    assert f"library: {hits[0]['name']}" in out


def both(j: dict) -> tuple[dict, dict]:
    """The tests of a job with one idea ``at="both"``: (close, open)."""
    assert j["state"] == "done" and [t["at"] for t in j["tests"]] == ["close", "open"], j
    return tuple(j["tests"])


def test_one_idea_at_both_auctions(lab):
    code = idea("lab_two", "return -ops.delay(ctx.lr, 1) * np.where(ctx.r_now > -9, 1, 1)", "both")
    before = lab.store.count()
    c, o = both(lab.ask(code, leak=True))
    assert (c["name"], o["name"]) == ("lab_two", "lab_two__open")
    assert o["config"] == c["config"] + "@open"
    assert [t["status"] for t in (c, o)] == ["ok", "ok"] and o["result"]["at"] == "open"
    assert o["result"]["sharpe"] > 2 and c["result"]["sharpe"] > 2
    assert o["result"]["sharpe"] != c["result"]["sharpe"]
    assert o["result"]["lookahead"]["synthetic"] == "pass"
    after = lab.store.count()
    assert [after[k] - before[k] for k in ("ideas", "close", "open")] == [2, 1, 1]  # one bar for all
    assert [t["id"] for t in both(lab.ask(code))] == [c["id"], o["id"]]
    for t, other, when in ((c, o, timing.clock()), (o, c, "09:25")):
        text = answer.text(lab.store.test(t["id"]))
        assert f"decided at {when}" in text and f"The same idea at the {other['at']}" in text
        assert ("Capacity" in text) == (t is o)
        near = [n["name"] for n in t["result"]["nearest"]]
        kinds = {x["at"] for x in lab.store.rows("SELECT name, at FROM tests") if x["name"] in near}
        assert kinds <= {t["at"]}
    st = lab.store
    assert o["id"] in [r["id"] for r in st.top(at="open", limit=99)]
    assert {r["at"] for r in st.top(at="open", limit=99)} == {"open"}
    assert {r["at"] for r in st.top(at="close", limit=99)} == {"close"}
    assert [r["id"] for r in st.search("lab_two", at="open")] == [o["id"]]
    out, err = lab.cli("top", "--at", "open").communicate(timeout=30)
    assert "lab_two__open" in out and "[close]" not in out, err


def test_what_0925_does_not_know(lab):
    c, o = both(lab.ask(idea("lab_late", "return -ctx.r_1530", "both")))
    assert c["status"] == "ok" and o["status"] == "failed" and "TooEarly" in o["error"]
    c, o = both(lab.ask(idea("lab_night", "return p.r_on", "both"), leak=True))
    assert c["result"]["lookahead"]["synthetic"] == "pass"
    assert o["verdict"] == "look-ahead suspected", o["result"]["lookahead"]


def test_what_an_idea_keeps_is_apart_between_the_auctions(lab):
    plain = both(lab.ask(idea("lab_now", "return -np.nan_to_num(ctx.r_now)", "both")))
    kept = idea("lab_now2", "return -ctx.get('now', lambda: np.nan_to_num(ctx.r_now))", "both")
    got = both(lab.ask(kept))
    assert [t["result"]["sharpe"] for t in got] == [t["result"]["sharpe"] for t in plain]
    assert plain[0]["result"]["sharpe"] != plain[1]["result"]["sharpe"]


def test_events_by_the_time_they_came_out(lab):
    """``ctx.events`` in an idea: an article of 8:00 counts on its day in both kinds, one of 10:00
    and one of the evening a session later at the open."""
    p = made_up()[0]
    rows = []
    for t in range(300, 420, 6):
        for k, (hour, later) in enumerate(((13, 0), (15, 0), (20, 1))):  # UTC; known by 15:30 or not
            day = p.dates[t].item()
            stamp = datetime(day.year, day.month, day.day, hour + 1 - (hour == 13))
            rows.append((p.ids[k], stamp, p.dates[t + later].item()))
    table = pl.DataFrame(rows, orient="row", schema={"security_id": pl.String, "published": pl.Datetime("us", "UTC"),
                                                    "known": pl.Date})  # fmt: skip
    (lab.root / "clean/benzinga").mkdir(parents=True, exist_ok=True)
    table.write_parquet(lab.root / "clean/benzinga/news_tickers.parquet")
    body = """e = ctx.events("clean/benzinga/news_tickers.parquet")
x = np.zeros(p.ret.shape, np.float32)
x[e["_t"], e["_i"]] = 1
days = [sorted(np.flatnonzero(x[:, k]) - 300)[:2] for k in range(3)]
want = [[0, 6], [0, 6], [1, 7]] if ctx.at == "close" else [[0, 6], [1, 7], [1, 7]]
assert days == want, days
return x"""
    for t in both(lab.ask(idea("lab_articles", body, "both"), leak=True)):
        assert t["status"] == "ok", t["error"]
        assert "found" not in t["result"]["lookahead"]["real"], t["result"]["lookahead"]
    # the same table opened by the idea itself is refused, with the call to make instead
    hand = """import polars as pl
from veyra import config
e = pl.read_parquet(config.DATA_DIR / "clean/benzinga/news_tickers.parquet")
x = np.zeros(p.ret.shape, np.float32)
x[np.searchsorted(p.dates, e["known"].to_numpy()), [p.ids.index(s) for s in e["security_id"]]] = 1
return x"""
    job = lab.ask(idea("lab_articles_hand", hand, "both"))
    assert job["state"] == "failed" and len(job["tests"]) == 2
    for t in job["tests"]:
        assert 'Take ctx.events("clean/benzinga/news_tickers.parquet", [' in t["error"]


# --------------------------------------------------------------------------- the holdout run


def to_2025():
    """The context of a holdout run on made-up data: 80 names to the spring of 2025."""
    from veyra.lab.worker import LabCtx
    from veyra.research import leak, opening

    opening.auctions = no_auctions
    p, snap, fund = leak.synthetic(T=3600, N=80, seed=3)
    return LabCtx(p, start_row=200, fund=fund, snapshot=snap)


def test_the_holdout_run_is_logged_and_kept_apart(tmp_path, monkeypatch):
    """On made-up data in a folder of its own. What the lab is to have found comes from the same
    data, by the engines themselves."""
    from veyra.lab import holdout
    from veyra.research import fast_eval, opening

    root, log = tmp_path / "ho", tmp_path / "log.md"
    log.write_bytes(b"| date | what | data | seen? | approved by |\r\n|---|---|---|---|---|\r\n")
    st = store.Store(tmp_path / "lab.sqlite")
    monkeypatch.setattr(opening, "auctions", no_auctions)
    ctx, code = to_2025(), idea("lab_later", "return ops.delay(ctx.lr, LAG)", "both")
    eng = {"close": trading.prepare(fast_eval.Engine(ctx.p, ctx, None, "is", 2), "close")}
    eng["open"] = worker.open_engine(eng["close"], 2)
    job, ids = st.submit(code, "tester", "i.py"), []
    with guard.private(code) as alphas:
        for a in alphas:
            ev = eng[a.at].evaluate(a, a.fn(ctx.p, ctx.view(a.at)), two_way=True)
            near = {"nearest": [], "rest_sharpe": None, "rest_t": None, "rest_r2": None}
            r = answer.result(ev, near, eng[a.at].factors, 80.0)
            g = ev.pnl["gross_h0"].to_numpy()
            ids.append(st.add_test({
                "job": job, "idea": st.job(job)["idea"], "author": "x", "name": a.name, "at": a.at, "source": "lab",
                "thesis": "", "data": "", "status": "ok", "config": guard.fingerprint(a, code), "panel": "x",
                "sharpe": r["sharpe"], "t": r["t"], "result": json.dumps(r),
            }, eng[a.at].dates, g, g))  # fmt: skip
    before = dict(st.count()), [st.test(i) for i in ids]
    monkeypatch.setenv("PYTHONPATH", os.pathsep.join([str(Path(__file__).parent), *sys.path]))
    (root / "research").mkdir(parents=True)
    for look in (1, 2):
        assert holdout.start(st, ids, "the owner | in a test", root, log, "test_lab:to_2025") == 0
        rows = log.read_bytes().split(b"\r\n")
        assert len(rows) == 3 + 2 * look and rows[-1] == b""
        begun, row = (x.decode() for x in rows[-3:-1])
        assert "begun" in begun and "`lab_later__open`" in begun and "the owner / in a test" in begun
        assert row.count("|") == 6 and "`lab_later__open`" in row and "the owner / in a test" in row
        assert "2024-01-02" in row
    (looks,) = root.rglob("looks.jsonl")
    got = [json.loads(x) for x in looks.read_text("utf-8").splitlines()]
    assert [(x["test"], x["at"]) for x in got] == [(ids[0], "close"), (ids[1], "open")] * 2
    for x in got:
        assert x["again"]["sharpe"] == pytest.approx(x["lab"]["sharpe"], abs=1e-6)
        assert set(x["holdout"]["years"]) == {"2024", "2025"}
        days = pl.read_parquet(looks.parent / "pnl" / x["pnl"])["date"]
        assert days.min() >= date(2024, 1, 1)
    # the lab itself knows nothing of it
    assert (dict(st.count()), [st.test(i) for i in ids]) == before
    assert "2024" not in json.dumps([st.test(i)["result"] for i in ids])


def test_no_holdout_without_a_yes(tmp_path):
    """The command asks for ``--yes``, names what it would open, and takes no doubtful test."""
    from veyra.lab import holdout

    st = store.Store(tmp_path / "lab.sqlite")
    base = {"job": 1, "author": "x", "at": "close", "source": "lab", "thesis": "", "data": "", "status": "ok",
            "config": "c"}  # fmt: skip
    day, x = np.array(["2012-01-03"], "datetime64[D]"), np.zeros(1)
    good, bad = (st.add_test(base | {"name": n, "result": json.dumps(base_result(lookahead={"real": v}))}, day, x, x)
                 for n, v in (("lab_a", "pass"), ("lab_b", "found: x")))  # fmt: skip

    def run(*args):
        p = subprocess.run([sys.executable, "-m", "veyra.cli", "lab", "holdout", *map(str, args)], text=True,
                           capture_output=True, env=os.environ | {"VEYRA_LAB_DIR": str(tmp_path),
                                                                 "VEYRA_DATA_DIR": str(tmp_path / "data")})  # fmt: skip
        return p.returncode, p.stdout + p.stderr

    code, text = run(good)
    assert code == 1 and "#1 lab_a" in text and "--yes" in text and "--approved" in text
    for given in ((), ("--approved", " ")):
        code, text = run(good, "--yes", *given)
        assert code == 1 and "--approved" in text
    code, text = run(good, bad, 99, "--yes")
    assert code == 1 and "look-ahead suspected" in text and "#99: no such test" in text
    assert not (tmp_path / "data").exists()
    with pytest.raises(PermissionError):  # only the command opens the holdout
        holdout.main([str(st.path), str(good), "--approved", "nobody"])


def test_an_error_on_the_holdout_is_told_without_its_text(tmp_path, monkeypatch):
    """What an idea prints, and the text of its error, may hold a number of the closed years: only
    the kind of error and its line are shown. The look is logged before it takes place."""
    from veyra.lab import holdout

    root, log = tmp_path / "ho", tmp_path / "log.md"
    log.write_bytes(b"| a |\r\n")
    st = store.Store(tmp_path / "lab.sqlite")
    seen = "x = 'SEEN %r' % float(p.ret[p.dates > np.datetime64('2025-01-01')].mean())\nprint(x)\n"
    day, x, ids = np.array(["2012-01-03"], "datetime64[D]"), np.zeros(1), []
    for k, end in enumerate(("raise ValueError(x)", "raise Odd(x)", "raise SystemExit(x)")):
        code = idea(f"lab_later{k}", seen + end).replace("LAG = 1", "class Odd(Exception):\n    pass\n")
        job = st.submit(code, "t", "i.py")
        ids.append(st.add_test({"job": job, "idea": st.job(job)["idea"], "author": "x", "name": f"lab_later{k}",
                                "at": "close", "source": "lab", "thesis": "", "data": "", "status": "ok",
                                "config": str(k), "result": json.dumps(base_result())}, day, x, x))  # fmt: skip
    monkeypatch.setenv("PYTHONPATH", os.pathsep.join([str(Path(__file__).parent), *sys.path]))
    (root / "research").mkdir(parents=True)
    cmd = ("import sys; from pathlib import Path; from veyra.lab import holdout, store; "
           f"sys.exit(holdout.start(store.Store(Path({str(st.path)!r})), {ids}, 'nobody', "
           f"Path({str(root)!r}), Path({str(log)!r}), 'test_lab:to_2025'))")  # fmt: skip
    p = subprocess.run([sys.executable, "-c", cmd], capture_output=True, text=True)
    said, rows = p.stdout + p.stderr, log.read_text("utf-8").splitlines()
    assert p.returncode == 1 and "SEEN" not in said + "".join(rows), said
    assert "lab_later0: ValueError, line " in said and "lab_later1: an error of its own, line " in said
    assert "lab_later2: SystemExit, line " in said
    assert len(rows) == 3 and "begun" in rows[1] and "Nothing came out" in rows[2]
    assert not list(root.rglob("looks.jsonl"))
    assert holdout.kind(RuntimeError("secret")).startswith("RuntimeError,")


def test_one_supervisor_only(lab, monkeypatch):
    monkeypatch.setattr(slots, "LOCK_DIR", lab.root / "research" / "locks")
    with pytest.raises(service.Busy):
        service.Service(1, lab.store.path).run()


# --------------------------------------------------------------------------- without a service


def test_no_worker_without_memory(tmp_path, monkeypatch):
    monkeypatch.setattr(slots, "LOCK_DIR", tmp_path / "locks")
    s = service.Service(1, tmp_path / "lab.sqlite", free=lambda: service.KEEP_FREE + 1, always=True)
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


def start(s: service.Service) -> threading.Thread:
    th = threading.Thread(target=s.run)
    th.start()
    while not s.path.exists() or store.Store(s.path).service() is None:
        time.sleep(0.05)
    return th


def test_a_failed_start_does_not_end_the_service(tmp_path, monkeypatch):
    """Windows refuses a process, then three workers die in a row: the service waits and tries
    again."""
    monkeypatch.setattr(slots, "LOCK_DIR", tmp_path / "locks")
    monkeypatch.setattr(service, "NO_START", 3.0)
    spawn = multiprocessing.get_context("spawn").Process
    real, calls = spawn.start, []

    def refused(self):
        calls.append(1)
        if len(calls) == 1:
            raise OSError(22, "The paging file is too small", None, 1455)
        real(self)

    monkeypatch.setattr(spawn, "start", refused)
    s = service.Service(1, tmp_path / "lab.sqlite", setup="test_lab:no_such", free=lambda: 99.0,
                        always=True)
    th = start(s)
    st, seen, end = store.Store(s.path), set(), time.monotonic() + 90
    while len(calls) < 5 and time.monotonic() < end:
        seen.add(st.service()["state"])
        time.sleep(0.05)
    assert th.is_alive() and len(calls) >= 5
    assert {"paused, no worker could be started",
            "paused, workers die while starting: see worker.log"} <= seen  # fmt: skip
    with st.write():
        st.db.execute("UPDATE service SET stop = 1")
    th.join(60)
    assert not th.is_alive()


def spin(threads: int):
    """A worker's setup that never leaves a compiled loop, which lets no Python thread run."""
    from numba import njit

    @njit
    def loop(n):
        x = 0
        while x < n or x >= 0:
            x = (x + 1) % 1000003
        return x

    Path(os.environ["LAB_SPINS"]).write_text(str(os.getpid()))
    loop(5)


def test_workers_end_with_a_killed_service(tmp_path):
    mark = tmp_path / "spins"
    code = f"""
from pathlib import Path
from veyra.lab import service
from veyra.research import slots, timing
if __name__ == "__main__":
    slots.LOCK_DIR = Path({str(tmp_path)!r})
    Path({str(tmp_path / "pid")!r}).write_text(str(__import__("os").getpid()))
    service.Service(1, slots.LOCK_DIR / "lab.sqlite", None, "test_lab:spin", lambda: 99.0, True).run()
"""
    file = tmp_path / "serve_it.py"
    file.write_text(code, encoding="utf-8")
    path = os.pathsep.join([str(Path(__file__).parent), *sys.path])
    p = subprocess.Popen([sys.executable, str(file)],
                         env=os.environ | {"LAB_SPINS": str(mark), "PYTHONPATH": path})  # fmt: skip
    try:
        end = time.monotonic() + 60
        while not (mark.exists() and mark.read_text()):
            assert time.monotonic() < end and p.poll() is None
            time.sleep(0.05)
        pid = int(mark.read_text())
        time.sleep(2)  # now it is in the loop
        assert memory.private_gb(pid) > 0
    finally:  # (python.exe of a venv only starts the real one)
        if (tmp_path / "pid").exists():
            os.kill(int((tmp_path / "pid").read_text()), 9)
        p.kill()
        p.wait()
    end = time.monotonic() + 5
    while memory.private_gb(pid) and time.monotonic() < end:
        time.sleep(0.05)
    assert memory.private_gb(pid) == 0


def test_the_pen_limits_all_workers_together():
    code = """
import sys, numpy as np
for line in sys.stdin:
    try:
        x = np.ones(int(line) << 17)
        print("ok", flush=True)
    except MemoryError:
        print("no", flush=True)
"""
    pen = memory.Pen()
    ps = [subprocess.Popen([sys._base_executable, "-c", code], stdin=subprocess.PIPE, text=True,
                           stdout=subprocess.PIPE,
                           env=os.environ | {"PYTHONPATH": os.pathsep.join(sys.path)})
          for _ in range(2)]  # fmt: skip

    def ask(p, mb):
        p.stdin.write(f"{mb}\n")
        p.stdin.flush()
        return p.stdout.readline().strip()

    assert [ask(p, 1) for p in ps] == ["ok", "ok"]
    for p in ps:
        pen.add(p.pid)
    pen.limit(sum(memory.private_gb(p.pid) for p in ps) + 0.3)
    assert [ask(ps[0], 200), ask(ps[1], 200), ask(ps[1], 20)] == ["ok", "no", "ok"]
    pen.close()
    assert [p.wait(10) is not None for p in ps] == [True, True]


def ny(text: str) -> float:
    return datetime.fromisoformat(text).replace(tzinfo=config.NY).timestamp()


def test_when_the_lab_rests():
    """A trading day, a half day, a holiday and a Saturday; the clock of summer and of winter."""
    for at, until in (
        ("2026-12-31 05:14", None), ("2026-12-31 05:15", "16:15"), ("2026-12-31 16:14", "16:15"),
        ("2026-12-31 16:15", None), ("2026-12-24 12:00", "13:15"), ("2026-12-24 13:15", None),
        ("2027-01-01 12:00", None), ("2027-01-01 20:30", "20:45"), ("2027-01-02 12:00", None),
        ("2027-01-02 22:49", "22:50"), ("2027-01-02 22:50", None), ("2026-07-15 05:20", "16:15"),
    ):  # fmt: skip
        got = hours.pause(ny(at))
        assert (got and got[0]) == (until and ny(f"{at[:10]} {until}")), at
    assert hours.pause(ny("2026-12-31 12:00"))[1] == "live trading"
    assert hours.clock(ny("2026-12-31 16:15")) == "Thu 31 Dec 16:15 New York"


def test_the_lab_rests_while_others_need_the_pc(tmp_path, monkeypatch):
    """No worker is left: one without a job ends at once, a running job gets a moment to finish and
    goes back to the queue unblamed. Then it goes on."""
    monkeypatch.setattr(service, "REST_WAIT", 0.3)
    st, job = queued(tmp_path, REVERSAL, "lab_rev2")
    st.stage(2, "idle")
    until = time.time() + 3600
    rest = [(until, "live trading")]
    s = service.Service(2, st.path, free=lambda: 99.0, pause=lambda: rest[0] if rest else None)
    with st.write():
        st.db.execute("INSERT INTO service (id, seen, state) VALUES (1, 0, '')")
    s.store, s.procs = st, [Gone(1), Gone(2)]
    state = s._rest(time.time())
    s._settle()
    assert [p.pid for p in s.procs] == [1] and st.job(job)["state"] == "running"
    row = st.row("SELECT state, hold FROM service")
    assert row == {"state": state, "hold": 1}
    assert state == f"paused until {hours.clock(until)}: live trading"
    s._rest(time.time() + 1)
    s._settle()
    j = st.job(job)
    assert not s.procs and (j["state"], j["attempts"], j["returns"]) == ("queued", 0, 1)
    rest.clear()
    started = []
    monkeypatch.setattr(s, "_start", lambda: started.append(1))
    assert s._rest(time.time()) == "" and s._staff({}) == "running" and started
    s._report("running")
    assert st.row("SELECT hold FROM service")["hold"] == 0
    assert service.Service(1, st.path, always=True, pause=lambda: (until, "x"))._rest(time.time()) == ""


def test_a_waiting_client_is_told_that_the_lab_rests(tmp_path, capsys):
    st = store.Store(tmp_path / "lab.sqlite")
    with st.write():
        st.db.execute("INSERT INTO service (id, seen, state, started, pid) VALUES "
                      "(1, ?, 'paused until 16:15 New York: live trading', 0, 1)", (time.time() + 99,))  # fmt: skip
    f = tmp_path / "i.py"
    f.write_text(REVERSAL, encoding="utf-8")
    args = types.SimpleNamespace(author="x", leak=False, again=False, action="test", file=f, wait=False, wait_check=False,
                                 json=False)
    client._send(st, args)
    assert "(the lab is paused until 16:15 New York: live trading)" in capsys.readouterr().out
    assert "service: paused until 16:15 New York" in client.status(st)
    th = threading.Thread(target=lambda: (time.sleep(0.5), store.Store(st.path).abandon(2, "over")))
    th.start()
    with pytest.raises(SystemExit):
        client._send(st, types.SimpleNamespace(**vars(args) | {"wait": True}))
    th.join()
    assert capsys.readouterr().err.count("the lab is paused until 16:15 New York") == 1


def test_strength_is_measured_by_the_bar_of_today(tmp_path):
    """The first idea is held against the bar of a hundred, and later against that of all."""
    st = store.Store(tmp_path / "lab.sqlite")
    st.set_counter("sessions", 3000)
    day, x = np.array(["2012-01-03"], "datetime64[D]"), np.zeros(1)
    base = {"job": 1, "author": "x", "at": "close", "source": "lab", "thesis": "", "data": "", "status": "ok"}
    r = {"sharpe": 0.8, "t": 2.9}
    i = st.add_test(base | r | {"name": "lab_a", "config": "a", "result": json.dumps(base_result(**r))}, day, x, x)
    assert 0.6 < st.luck()["bar"] < 0.8 and st.test(i)["verdict"] == "clear"
    st.set_counter("library", 5000)
    assert st.luck()["bar"] > 1
    assert [t["verdict"] for t in (st.test(i), st.top()[0], st.search("lab_a")[0])] == ["weak"] * 3
    # a neighbour that turns out to see the future is no longer one
    twin = {"nearest": [{"name": "lab_a", "id": i, "corr": 0.99, "sharpe": 0.8}]}
    k = st.add_test(base | r | {"name": "lab_b", "config": "b", "result": json.dumps(base_result(**r, **twin))},
                    day, x, x)  # fmt: skip
    assert st.test(k)["verdict"] == "weak; copy of lab_a (#1)"
    st.update_result(i, base_result(**r, lookahead={"real": "found: x"}))
    assert st.test(k)["verdict"] == "weak" and [t["id"] for t in st.top()] == [k]
    assert st.search("suspected")[0]["verdict"] == "look-ahead suspected"


def test_notes_belong_to_all_repeats(tmp_path):
    st = store.Store(tmp_path / "lab.sqlite")
    job = st.submit(REVERSAL, "x", "f.py")
    first = add(st, job, "lab_a")
    st.note(first, "a zebra", "critic")
    second = add(st, job, "lab_a")
    st.note(second, "two of them", "critic")
    other = add(st, job, "lab_b")
    for i in (first, second):
        assert [n["text"] for n in st.test(i)["notes"]] == ["a zebra", "two of them"]
    assert not st.test(other)["notes"]
    assert [t["id"] for t in st.search("zebra two")] == [second]
    st.register(1)
    failed = [st.failed(st.claim(1) or st.job(job), "lab_c", e) for e in ("first", "second")]
    st.note(failed[0], "needs another table", "critic")
    assert st.test(failed[1])["notes"] and [t["id"] for t in st.search("lab_c")] == failed[1:]


def test_long_texts_are_cut(tmp_path):
    st, job = queued(tmp_path, REVERSAL, "lab_a")
    st.lost(job, "lab_a", "y" * 10**6, "score")
    assert len(st.test(1)["error"]) < 2100 and len(st.job(job)["error"]) < 2100
    log = service.Log(tmp_path / "worker.log")
    log.SIZE = 20_000
    for k in range(12):
        log.emit(log_record(f"{k} " + "z" * 10**6))
    a, b = (tmp_path / f"worker.{x}" for x in ("log", "old"))
    assert 4000 < a.stat().st_size < 25_000 and b.stat().st_size < 25_000
    assert "11 zzz" in a.read_text("utf-8")


def log_record(text: str):
    return logging.LogRecord("x", logging.INFO, "f", 1, text, (), None)


def test_what_a_worker_prints_goes_nowhere(tmp_path):
    code = ("import os; from veyra.lab import guard, service; os.environ['MY_API_KEY'] = 'k123456'; "
            "service.silence(); guard.no_keys(); print('a'); os.write(1, b'b'); os.write(2, b'c'); "
            "raise ValueError(os.environ.get('MY_API_KEY') or 'none')")  # fmt: skip
    p = subprocess.run([sys.executable, "-c", code], capture_output=True)
    assert p.returncode == 1 and p.stdout + p.stderr == b""
    keys = "import os; from veyra.lab import guard; guard.no_keys(); print([k for k in os.environ if 'KEY' in k])"
    p = subprocess.run([sys.executable, "-c", keys], capture_output=True, text=True,
                       env=os.environ | {"MY_API_KEY": "k123456"})  # fmt: skip
    assert p.stdout.strip() == "[]"


# --------------------------------------------------------------------------- what trading adds


def test_nobody_trades_a_stock_that_does_not_trade():
    """A stock is halted for three sessions and comes back at half its price. A score that knows it
    on the day of the halt changes nothing: the place in the book is that of the evening before."""
    from veyra.lab.worker import LabCtx
    from veyra.research import evaluate, fast_eval
    from veyra.research.alphas import Alpha

    p, snap, fund = made_up()
    t, i = 400, 7
    close, ret = np.array(p.close), np.array(p.ret)
    close[t : t + 3, i], ret[t : t + 3, i], ret[t + 3, i] = np.nan, np.nan, -0.5
    p = replace(p, close=close, ret=ret)
    old = evaluate.WINDOWS.get("is")
    evaluate.WINDOWS["is"] = WINDOW
    try:
        ctx = LabCtx(p, start_row=60, fund=fund, snapshot=snap)
        eng = trading.prepare(fast_eval.Engine(p, ctx, None, "is", 2), "close")
    finally:
        evaluate.WINDOWS["is"] = old
    first = t - eng.b0
    assert [(a, j.tolist()) for a, j in eng.stuck] == [(first + k, [i]) for k in range(3)]
    x = np.array(-np.nan_to_num(ctx.lr), np.float32)
    x[t - 1, i], x[t : t + 3, i] = 0.0, -9.0
    a = Alpha("lab_h", "", "", "", None)
    w = eng.book(eng.weights(eng.prepare(eng.transformed(x), a.neutral), a.neutral, 0)).copy()
    assert (w[first : first + 3, i] == w[first - 1, i]).all() and w[first + 3, i] != w[first, i]
    ev, later = trading.evaluated(eng, a, x)
    g = ev.pnl["gross_h0"].to_numpy()
    k = t + 3 - eng.lo
    assert later == {"spread_part": trading.SPREAD["close"]}
    assert g[k] == pytest.approx(np.nansum(w[first + 2] * np.nan_to_num(p.ret[t + 3])), abs=1e-6)
    eng.stuck = []  # as outside the lab: sold at the last close before the halt
    assert trading.evaluated(eng, a, x)[0].pnl["gross_h0"][k] > g[k] + 0.001


def test_the_price_at_0935():
    from veyra.research import opening

    p = made_up()[0]
    days, names = np.repeat(p.dates, p.N), np.tile(np.array(p.ids), p.T)
    px = (p.open * 1.01).astype(np.float32)
    df = pl.DataFrame({"session_date": days, "security_id": names, "price": px.ravel()})
    df = df.with_columns(pl.col("session_date").cast(pl.Date)).drop_nans()
    got = trading.at_0935(p, df)
    assert np.allclose(got, np.nan_to_num(opening.open_to_open(p, px)[0]), atol=1e-5)
    t, i = 300, 4  # without a price: to the close, and from it
    less = df.filter((pl.col("session_date") != p.dates[t].item()) | (pl.col("security_id") != p.ids[i]))
    changed = trading.at_0935(p, less) != got
    assert np.argwhere(changed).tolist() == [[t, i], [t + 1, i]]
    on = (1 + p.ret[t, i]) * p.close[t - 1, i] / px[t - 1, i] - 1
    assert trading.at_0935(p, less)[t, i] == pytest.approx(on, abs=1e-5)
    assert trading.at_0935(p) is None  # made-up data have no trades
    # the average until 10:00, and the first price for a stock that did not trade by then
    until = df.with_columns(shares=pl.lit(1000.0), dollars=pl.col("price").cast(pl.Float64) * 1010)
    at = (pl.col("session_date") == p.dates[t].item()) & (pl.col("security_id") == p.ids[i])
    until = until.with_columns(pl.when(at).then(0.0).otherwise(pl.col("shares", "dollars")).name.keep())
    got, mean = trading.until_1000(p, until), px * np.float32(1.01)
    mean[t, i] = px[t, i]
    assert np.allclose(got["ret"], np.nan_to_num(opening.open_to_open(p, mean)[0]), atol=1e-5)
    assert np.isfinite(got["impact"]).all()


def test_the_same_book_until_1000(monkeypatch):
    """With the prices and the costs of the auction it gives the auction's own results."""
    from veyra.lab.worker import LabCtx
    from veyra.research import backtest, evaluate, fast_eval, opening, ops
    from veyra.research.alphas import Alpha

    monkeypatch.setitem(evaluate.WINDOWS, "is", WINDOW)
    monkeypatch.setattr(opening, "auctions", no_auctions)
    p, snap, fund = made_up()
    ctx = LabCtx(p, start_row=60, fund=fund, snapshot=snap)
    close = trading.prepare(fast_eval.Engine(p, ctx, None, "is", 2), "close")
    eng = worker.open_engine(close, 2)
    a = Alpha("lab_o", "", "", "", None, at="open")
    x = np.array(-np.nan_to_num(ops.delay(ctx.lr, 1)), np.float32)
    ev, later = trading.evaluated(eng, a, x)
    assert later == {"spread_part": trading.SPREAD["open"]}
    eng.ret_0935 = eng.ret_1000 = eng.r[eng.lo - eng.b0 :]
    eng.cost_1000 = auction = eng.cost
    ev, later = trading.evaluated(eng, a, x)
    s = ev.summary
    assert later["sharpe_1000"] == later["sharpe_0935"] == pytest.approx(s["sharpe_gross_h0"], rel=1e-5)
    assert later["net_best_1000"] == pytest.approx(s["sharpe_net_model"], rel=1e-5)
    book = eng.book(eng.weights(eng.x, ev.alpha.neutral, 0, a.scale, a.gated))
    assert later["net_1000"] == pytest.approx(backtest.sharpe(eng.run(book, model=True)["net"]), rel=1e-5)
    eng.cost_1000 = {k: v * 2 for k, v in auction.items()}
    dear = trading.evaluated(eng, a, x)[1]
    assert dear["net_1000"] < later["net_1000"] and dear["sharpe_1000"] == later["sharpe_1000"]
    assert eng.cost is auction


def test_the_costs_are_those_of_the_auction():
    from veyra.research import costs

    p = made_up()[0]
    dollars = np.full(p.ret.shape, 1e6)
    dollars[:, 1] = np.nan  # no auction
    k, t = trading.impact(p, dollars), 300
    sigma, adv = costs._inputs(p)
    assert k[t, 0] == pytest.approx(costs.K_IMPACT * sigma[t, 0] / 1e3, rel=1e-4)
    share = np.median((1e6 / adv[t])[p.member[t] & (np.arange(p.N) != 1)])
    assert k[t, 1] == pytest.approx(costs.K_IMPACT * sigma[t, 1] / math.sqrt(adv[t, 1] * share), rel=1e-4)
    dollars[t] = 1e12  # of the day itself: not known at the decision
    assert np.array_equal(trading.impact(p, dollars)[t], k[t])


def test_the_spread_goes_by_the_time_of_the_trade():
    """Wide in the morning, more so after a report, and narrow at the close."""
    asked = []

    class View:
        def view(self, at):
            asked.append(at)
            return self

        def events(self, path, columns):
            return pl.DataFrame({"_t": [5, 5], "_i": [1, 1], "fiscal_period": ["Q1", "Q1"]})

    day = np.full((10, 3), 8e-4, np.float32)
    got = trading.half_spreads(View(), day)
    assert asked == ["open"] and set(got) == set(trading.SPREAD)
    assert got["close"] == pytest.approx(0.5 * 0.35 * day)
    for k, part in (("open", 0.5 * 2.4), ("1000", 1.1)):
        assert got[k][5, 1] == pytest.approx(1.5 * part * 8e-4)
        got[k][5, 1] = part * 8e-4
        assert got[k] == pytest.approx(part * day)


def test_luck_bar_is_the_best_of_worthless_ideas():
    n, T = 300, 1000
    x = np.random.default_rng(1).normal(size=(60, n, T), scale=0.01).astype(np.float32)
    best = (x.mean(2) / x.std(2)).max(1).mean() * math.sqrt(answer.ANN)
    assert answer.luck_bar(n, T) == pytest.approx(best, rel=0.05)
    assert answer.luck_bar(100, 0) == 0 and answer.luck_bar(0, T) == answer.luck_bar(100, T) > 2 / math.sqrt(T / 252)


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
    base = {"job": 1, "author": "x", "name": "lab_y", "at": "close", "source": "lab", "thesis": "", "data": "",
            "status": "ok", "config": "c1"}  # fmt: skip
    i = st.add_test(base, days, y, y)
    assert known.nearest(y)["nearest"][0] == {
        "name": "lab_y", "id": i, "sibling": False, "corr": pytest.approx(1, abs=1e-5),
        "sharpe": pytest.approx(answer._sharpe(y), rel=1e-4)}  # fmt: skip
    assert known.nearest(y, config="c1")["nearest"][0]["name"] == "a1"  # not itself
    write("a3", x[3])
    known.refresh_library()
    assert known.names[-1] == "a3" and len(list(tmp_path.glob("library_*.npy"))) >= 1

    # the lab's own: one file for all workers, whoever writes it, and whole after a cut
    other = answer.Known(tmp_path / "pnl", store.Store(tmp_path / "lab.sqlite"), days)
    st.add_test(base | {"name": "lab_z", "config": "c2"}, days, x[2], x[2])
    assert other.nearest(x[2], "a2")["nearest"][0]["name"] == "lab_z"
    (file,) = tmp_path.glob("lab_*.f32")
    with open(file, "ab") as f:
        f.write(b"cut short")
    st.add_test(base | {"name": "lab_v", "config": "c3"}, days, x[1], x[1])
    known.refresh_lab()
    assert known.lab["id"].tolist() == [i, i + 1, i + 2] and not known.lab.flags.owndata
    assert np.array_equal(known.lab["pnl"][2], x[1].astype(np.float32))

    # variants of the same file stand in the list, marked, but not in the regression, whichever job
    # they were sent with; of repeats the newest; and nobody who seems to see the future
    y = x[2] + rng.normal(0, 0.001, len(days))
    w = base | {"name": "lab_w", "config": "c4", "idea": 7}
    w = [st.add_test(w | {"job": k}, days, y, y) for k in (2, 3)]
    near = known.nearest(y, config="c5", idea=7)
    assert [n["id"] for n in near["nearest"] if n.get("sibling")] == w[1:]
    assert near["nearest"][0]["sibling"]
    assert near["rest_r2"] < 1 and near["rest_sharpe"] is not None
    assert not any(n.get("sibling") for n in known.nearest(y, config="c5", idea=8)["nearest"])
    st.update_result(w[1], base_result(lookahead={"real": "found: x"}))
    assert not {n["id"] for n in known.nearest(y, config="c5", idea=8)["nearest"]} & set(w)


def test_store_survives_a_kill(tmp_path):
    """A process that writes tests without a pause is killed: every test it finished is there
    with its P&L and its words, and the file is sound."""
    path = tmp_path / "lab.sqlite"
    code = f"""
import numpy as np
from veyra.lab.store import Store
st, days = Store({str(path)!r}), np.arange(2000).astype("datetime64[D]")
base = dict(job=1, author="x", name="lab_k", at="close", source="lab", thesis="t", data="", status="ok",
            config="c")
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
    n = st.count()["tests"]
    assert len(tests) == len(m) == min(n, 1000) and m.min() == 1
    assert st.row("SELECT COUNT(*) n FROM words WHERE words MATCH 'lab_k'")["n"] == n
    assert [r["id"] for r in st.search("lab_k")] == [n]  # of repeats the newest


def test_a_check_out_of_time_keeps_the_result(tmp_path):
    st = store.Store(tmp_path / "lab.sqlite")
    job = st.submit(REVERSAL, "x", "f.py")
    st.register(1)
    st.claim(1)
    st.loaded(job, {"lab_rev2": "close"})
    days = np.arange(9).astype("datetime64[D]")
    result = base_result(sharpe=0.1, lookahead={"synthetic": answer.UNCHECKED, "real": answer.UNCHECKED, "pending": True})
    i = st.add_test({"job": job, "idea": 1, "author": "x", "name": "lab_rev2", "source": "lab",
                     "thesis": "", "data": "", "status": "ok", "config": "c",
                     "sharpe": 1.0,
                     "result": json.dumps(result)}, days, np.ones(9), np.ones(9), True)  # fmt: skip
    st.set_counter("sessions", 3000)
    assert [r["verdict"] for r in st.top()] == ["look-ahead check pending; weak"]
    st.lost(job, "lab_rev2", "over the time limit", "look-ahead, real data")
    j = st.job(job)
    assert j["state"] == "done" and j["tests"] == [i] and st.test(i)["status"] == "ok"
    assert st.test(i)["result"]["lookahead"]["stopped"] == "over the time limit"
    assert st.top()[0]["verdict"] == "weak" and "pending" not in st.test(i)["result"]["lookahead"]


def queued(tmp_path, code: str, *names: str) -> tuple[store.Store, int]:
    """A database where worker 1 has just loaded a file with the alphas ``names``."""
    st = store.Store(tmp_path / "lab.sqlite")
    job = st.submit(code, "x", "f.py")
    st.register(1)
    st.claim(1)
    if names:
        st.loaded(job, dict.fromkeys(names, "close"))
    return st, job


def add(st: store.Store, job: int, name: str, check: bool = False) -> int:
    days = np.arange(9).astype("datetime64[D]")
    result = base_result(lookahead={"synthetic": answer.UNCHECKED, "real": answer.UNCHECKED})
    return st.add_test({"job": job, "idea": 1, "author": "x", "name": name, "at": "close", "source": "lab",
                        "thesis": "", "data": "", "status": "ok", "config": name,
                        "result": json.dumps(result)},
                       days, np.ones(9), np.ones(9), check)  # fmt: skip


HALF_EMOJI = REVERSAL.replace("comes back.", "comes back \\ud83d\\ude00.")
LONG = idea("lab_long", "return " + " + ".join(["1.0"] * 6000))


@pytest.mark.parametrize("code", [HALF_EMOJI, LONG])
def test_a_failure_can_always_be_recorded(tmp_path, code):
    st, job = queued(tmp_path, code)
    st.lost(job, None, "died \ud83d", "load")
    j = st.job(job)
    assert j["state"] == "failed" and "died ?" in st.test(j["tests"][0])["error"]


def test_a_file_that_python_cannot_nest():
    assert "too long or nested" in guard.scan(LONG)[0]


def test_one_bad_job_does_not_stop_the_service(tmp_path, monkeypatch):
    st, job = queued(tmp_path, REVERSAL)
    good = st.submit(LONG, "x", "g.py")
    with st.write():
        st.db.execute("UPDATE jobs SET attempts = 3 WHERE id = ?", (job,))
    st.register(2)
    st.claim(2)

    def broken(*args):
        raise ValueError("cannot be recorded")

    monkeypatch.setattr(store.Store, "_failed", broken)
    assert st.orphans() == 2
    assert st.job(job)["state"] == "failed" and st.job(good)["state"] == "queued"
    st.register(1)
    st.claim(1)
    s = service.Service(1, st.path)
    s.store, s.open = st, [{"pid": 1, "why": "died", "only_if": None, "blame": 0, "wait": 0}]
    s._settle()
    assert st.job(good)["state"] == "failed" and st.job(good)["error"] == "died"
    assert not s.open and not st.rows("SELECT * FROM workers")


def test_a_worker_may_end_at_any_moment(tmp_path):
    """What is stored is not tested again and not called failed; what is not, comes back."""
    st, job = queued(tmp_path, REVERSAL, "lab_a", "lab_b", "lab_c")
    a = add(st, job, "lab_a", check=True)
    st.lost(job, "lab_a", "died", "compare")  # between the test and the next step
    j = st.claim(1)
    assert j["id"] == job and st.loaded(job, {}) == {"lab_a": a, "lab_b": None, "lab_c": None}
    st.lost(job, "lab_a", "too slow", "look-ahead, real data")
    assert st.test(a)["result"]["lookahead"]["stopped"] == "too slow"
    st.claim(1)
    assert list(st.loaded(job, {})) == ["lab_b", "lab_c"]
    st.lost(job, "lab_b", "hangs", "score")  # the third time: enough of this file
    j = st.job(job)
    b, c = (st.test(i) for i in j["tests"][1:])
    assert (j["state"], j["tests"][0], b["error"]) == ("done", a, "hangs")
    assert c["name"] == "lab_c" and c["error"].startswith("not tested") and "3 times" in c["error"]


def test_numbers_come_before_checks(tmp_path, monkeypatch):
    """A job with its numbers goes behind those that want them; then one alpha is checked at a time,
    the best first, by one worker at a time, whatever ends in between."""
    st, job = queued(tmp_path, REVERSAL, "lab_a", "lab_b")
    a, b = (add(st, job, n, check=True) for n in ("lab_a", "lab_b"))
    with st.write():
        st.db.execute("UPDATE tests SET sharpe = id")
    st.finish(job)
    new = st.submit(LONG, "x", "g.py")
    assert st.job(job)["state"] == "to check" and st.count()["checks"] == 2
    st.register(2)
    j = st.claim(1)
    assert (j["id"], j["check"]) == (new, None) and st.claim(2, lambda test: False) is None
    asked = []
    j = st.claim(2, lambda test: asked.append(test) or True)
    assert (j["id"], j["check"]) == (job, ("lab_b", b)) and set(asked) == {b}
    assert st.job(job)["state"] == "checking"
    st.finish(new, "nothing")
    assert st.claim(1) is None  # one check at a time
    for end in (lambda: st.requeue(job, "a dead worker"), st.orphans):  # also a service that is gone
        end()
        st.register(2)
        assert st.job(job)["state"] == "to check" and st.claim(2)["check"] == ("lab_b", b)
    st.tested(job, "lab_b", b)
    st.finish(job)
    # a check that has waited long goes first when somebody else can give numbers
    newer = st.submit(REVERSAL + "#", "x", "h.py")
    monkeypatch.setattr(store, "LATE", 0.0)
    assert st.claim(2)["id"] == newer
    st.requeue(newer, "stopped")
    st.stage(1, "idle")
    st.stage(2, "idle")
    assert st.claim(2)["check"] == ("lab_a", a) and st.claim(1)["id"] == newer
    st.lost(job, "lab_a", "too slow", "look-ahead, real data")
    assert st.job(job)["state"] == "done" and st.test(a)["result"]["lookahead"]["stopped"] == "too slow"


def test_what_a_check_needs(tmp_path, monkeypatch):
    """As much as one of the same file took before, else one of the same author."""
    st, job = queued(tmp_path, REVERSAL, "lab_a", "lab_b")
    a, b = add(st, job, "lab_a"), add(st, job, "lab_b")
    assert st.needs(a) is None
    st.too_little(b, 3.4)
    other = st.add_test({"job": 0, "idea": 2, "author": "x", "name": "lab_z", "status": "ok", "config": "z",
                         "thesis": "", "data": "", "result": "{}"}, np.arange(1).astype("datetime64[D]"), *np.ones((2, 1)))
    assert st.needs(a) == st.needs(other) == 3.4
    w = types.SimpleNamespace(store=st, pid=1)
    monkeypatch.setattr(worker.memory, "private_gb", lambda pid: 1.0)
    for free, fits in ((2.3, False), (2.5, True)):  # beside the worker's own 1 GB
        monkeypatch.setattr(worker.memory, "free_gb", lambda free=free: service.KEEP_FREE + service.MARGIN + free)
        assert worker.Worker.fits(w, a) is fits
    st.register(2)  # another one needs room for its numbers
    assert not worker.Worker.fits(w, a)
    with memory.Peak() as peak:
        pass
    assert peak.gb > 0


def test_a_job_does_not_come_back_for_ever(tmp_path):
    st, job = queued(tmp_path, REVERSAL, "lab_a")
    for _ in range(store.MAX_RETURNS):
        st.requeue(job, "stopped")
        assert st.claim(1)["id"] == job
    st.requeue(job, "stopped")
    assert st.job(job)["state"] == "failed" and st.job(job)["attempts"] == 1


def test_a_database_of_another_layout_is_refused(tmp_path):
    st = store.Store(tmp_path / "lab.sqlite")
    with st.write():
        st.db.execute("PRAGMA user_version = 2")
    st.close()
    with pytest.raises(RuntimeError, match="layout 2"):
        store.Store(tmp_path / "lab.sqlite")


def test_a_silent_service_with_its_lock_is_alive(tmp_path, monkeypatch):
    monkeypatch.setattr(slots, "LOCK_DIR", tmp_path)
    st = store.Store(tmp_path / "lab.sqlite")
    with st.write():
        st.db.execute("INSERT INTO service (id, seen, state) VALUES (1, ?, 'running')",
                      (time.time() - 60,))  # fmt: skip
    assert not st.service()["alive"]
    lock = slots._open(tmp_path / store.LOCK)
    assert slots._try_lock(lock) and st.service()["alive"]
    lock.close()
    assert not st.service()["alive"]


def test_whose_fault(tmp_path):
    assert worker.innocent(sqlite3.OperationalError("database is locked"), 1)
    assert worker.innocent(OSError(22, "The paging file is too small", None, 1455), 1)
    assert worker.innocent(MemoryError(), 1) and not worker.innocent(MemoryError(), worker.CAP)
    assert not worker.innocent(ValueError(), 1)
    with pytest.raises(MemoryError) as e:
        np.empty(1 << 50)  # more than a worker may ever hold
    assert not worker.innocent(e.value, 1)
    assert worker._asked(e.value) == 8 << 20
    # polars and a library's own class carry it in their words, or in what they came from
    assert worker.innocent(pl.exceptions.ComputeError("The paging file .. (os error 1455)"), 1)
    assert not worker.innocent(ValueError("os error 80"), 1)
    wrapped = RuntimeError("cannot read")
    wrapped.__cause__ = MemoryError()
    assert worker.innocent(wrapped, 1) and not worker.innocent(wrapped, worker.CAP)


def test_a_check_without_memory_did_not_take_place():
    w = worker.Worker.__new__(worker.Worker)
    w.pid = os.getpid()
    text = "look-ahead: error: on the full data: "
    for m in ("OSError: [WinError 1455] The paging file is too small", "MemoryError: ",
              "ComputeError: .. (os error 8)", "ValueError: Unable to allocate 17.5 MiB for"):  # fmt: skip
        with pytest.raises(MemoryError):
            w._ran(["untestable: x", text + m])
    for m in ("KeyError: 'x'", "MemoryError: Unable to allocate 20.0 GiB for an array"):
        assert w._ran([text + m]) == [text + m]


class Gone:
    """A worker process, as the service sees it."""

    def __init__(self, pid: int, exitcode: int | None = None):
        self.pid, self.exitcode = pid, exitcode

    def is_alive(self):
        return self.exitcode is None

    def kill(self):
        self.exitcode = 1

    def join(self):
        pass


@pytest.mark.parametrize("code", [0xC0000409, service.CRASH])
def test_a_job_that_crashes_its_worker_is_not_repeated_for_ever(tmp_path, monkeypatch, code):
    monkeypatch.setattr(store, "WAIT", 0.0)
    st, job = queued(tmp_path, REVERSAL, "lab_rev2")
    s = service.Service(1, st.path)
    s.store = st
    for n in range(1, 9):  # noqa: B007 - used below
        s.procs = [Gone(1, code)]
        s._watch({r["pid"]: r for r in st.rows("SELECT * FROM workers")}, time.time())
        s._settle()
        if st.job(job)["state"] == "failed":
            break
        st.register(1)
        assert st.claim(1)["id"] == job
    assert n == store.MAX_ATTEMPTS and "exit code" in st.job(job)["error"]


def test_the_variants_beside_a_crash_are_tested(tmp_path):
    """Only the alpha that the worker was on is blamed; the others begin anew, without it."""
    st, job = queued(tmp_path, REVERSAL, "lab_a", "lab_b", "lab_c")
    st.tested(job, "lab_a", add(st, job, "lab_a"))
    for _ in range(store.MAX_ATTEMPTS):
        st.stage(1, "score", "lab_b")
        st.requeue(job, "a crash", blame=True)
        assert st.job(job)["state"] == "queued"
        st.claim(1)
    j = st.job(job)
    assert list(st.loaded(job, {})) == ["lab_c"] and j["attempts"] == 1
    assert [st.test(i)["error"] for i in j["tests"]] == [None, "a crash (3 attempts)"]
    st.requeue(job, "a crash", blame=True)
    assert st.job(job)["state"] == "queued"


@pytest.mark.parametrize(
    "free, held, blamed", [(2.9, 1.0, False), (9.0, 1.0, True), (2.9, 5.0, True)]
)
def test_a_worker_that_died_at_its_limit_is_not_to_blame(tmp_path, monkeypatch, free, held, blamed):
    """When others left it less than a job may take, it died because of them. This is noted while
    it lives: a dead process holds nothing."""
    st, job = queued(tmp_path, REVERSAL, "lab_rev2")
    s = service.Service(1, st.path, free=lambda: free)
    s.store, s.pen = st, types.SimpleNamespace(limit=lambda gb: None)
    s.procs = [Gone(1)]
    use = [(held, held)] * 3 + [(0.0, 0.0)] * 3
    monkeypatch.setattr(service.memory, "usage_gb", lambda pid: use.pop(0))
    monkeypatch.setattr(service, "TICK", 0.0)
    s.over = types.SimpleNamespace(wait=lambda t: not use)
    s._guard()
    s.procs[0].exitcode = 0xC0000409
    s._watch({r["pid"]: r for r in st.rows("SELECT * FROM workers")}, time.time())
    s._settle()
    j = st.row("SELECT * FROM jobs WHERE id = ?", job)
    assert (j["attempts"], j["returns"]) == ((1, 0) if blamed else (0, 1)) and not s.tight


def test_an_idle_worker_makes_room_for_the_others(tmp_path, monkeypatch):
    """Too little for a job, too much for the guard to act: after a while an idle one ends; the
    last one stays."""
    monkeypatch.setattr(service, "IDLE", 0.2)
    st = store.Store(tmp_path / "lab.sqlite")
    s = service.Service(3, st.path, free=lambda: service.KEEP_FREE + 0.7)
    s.store, s.procs = st, [Gone(1), Gone(2), Gone(3)]
    for pid in (1, 2, 3):
        st.stage(pid, "score" if pid == 1 else "idle")
    left = []
    for _ in range(12):
        s._report("running")
        s._staff({r["pid"]: r for r in st.rows("SELECT * FROM workers")})
        s._settle()
        left.append([p.pid for p in s.procs])
        time.sleep(0.05)
    assert left[0] == [1, 2, 3] and left[-1] == [1] and [1, 3] in left
    s.procs = [Gone(4)]
    st.stage(4, "idle")
    time.sleep(0.3)
    s._staff({r["pid"]: r for r in st.rows("SELECT * FROM workers")})
    assert [p.pid for p in s.procs] == [4]


def test_a_further_worker_starts_only_when_those_at_work_can_still_grow(tmp_path, monkeypatch):
    """Else they take the memory from each other, and none gets a job done. After one ran out of
    memory there is a single worker for a while."""
    free, started = [0.0], []
    st = store.Store(tmp_path / "lab.sqlite")
    s = service.Service(2, st.path, free=lambda: free[0])
    monkeypatch.setattr(s, "_start", lambda: started.append(1))
    monkeypatch.setattr(service.memory, "private_gb", lambda pid: 1.5)
    s.store, s.procs = st, [Gone(1)]
    st.stage(1, "score")

    def starts(gb):
        free[0], n = gb, len(started)
        s._staff({r["pid"]: r for r in st.rows("SELECT * FROM workers")})
        return len(started) > n

    room = service.KEEP_FREE + service.ROOM
    assert not starts(room + 0.1) and starts(room + service.GROW - 1.5)
    s.procs = []
    assert not starts(room - 0.1) and starts(room)
    s.procs = [Gone(1), Gone(2)]
    st.stage(2, "score")
    s.procs[1].exitcode = service.memory.SHORT
    s._watch({r["pid"]: r for r in st.rows("SELECT * FROM workers")}, time.time())
    assert [p.pid for p in s.procs] == [1] and not starts(99.0)
    s.alone_until = 0.0
    assert starts(99.0)


def test_a_worker_that_cannot_load_its_code_says_why(tmp_path):
    code = ("import sys; sys.modules['veyra.lab.worker'] = None; from veyra.lab import service; "
            f"service._worker({str(tmp_path / 'lab.sqlite')!r}, 'a:b', 1)")  # fmt: skip
    assert subprocess.run([sys.executable, "-c", code]).returncode == 1
    log = (tmp_path / "worker.log").read_text()
    assert "cannot load its code" in log and "Traceback" in log and "ModuleNotFoundError" in log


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


def test_the_library_run_again_does_not_raise_the_bar(tmp_path):
    """The count for the luck bar: alphas and neutralisations, not rows or versions of the code."""
    path = tmp_path / "runs.parquet"
    assert worker.library_tests(path) == 0
    rows = [("a", "industry", "1", worker.WINDOW, True), ("a", "industry", "2", worker.WINDOW, None),
            ("a", "market", "3", worker.WINDOW, True), ("b", "industry", "4", worker.WINDOW, True),
            ("b", "market", "5", worker.WINDOW, False), ("c", "industry", "6", "other", True)]  # fmt: skip
    names = ["alpha", "neutral", "config", "window", "headline"]
    runs = pl.DataFrame(rows, schema=names, orient="row")
    runs.write_parquet(path)
    assert worker.library_tests(path) == 3
    pl.concat([runs, runs.with_columns(config=pl.col("config") + "x")]).write_parquet(path)
    assert worker.library_tests(path) == 3


def test_the_registry_stays_as_it_was():
    before = dict(REGISTRY)
    with guard.private(idea("lab_x", "return ctx.lr")) as alphas:
        assert [a.name for a in alphas] == ["lab_x"] and guard.MODULE in sys.modules
        assert "lab_x" not in REGISTRY
    broken = IDEA.format(name="lab_y", at="close", body="return 1") + "\n1 / 0\n"
    with pytest.raises(ZeroDivisionError), guard.private(broken):
        pass
    assert before == REGISTRY and guard.MODULE not in sys.modules


def test_scan():
    ok = idea("lab_x", "ops._helper\nreturn ctx.get('k', lambda: ctx.fund('mcap')) * p.open")
    assert guard.scan(ok) == []
    assert guard.describe(ok)[1] == "daily returns; fund:mcap p.open"
    pl_too = "import polars as pl\n"
    for body in ("import os", "from veyra.research import ops, library", "open('x')",
                 "pl.DataFrame().write_parquet('x')", "ctx._cache.clear()", "np.random.seed(1)",
                 "pl.read_csv('x')", "np.load('x')", "getattr(pl, 'scan_ndjson')", "ops.__dict__",
                 "from polars import read_ipc", "pl.sql('SELECT 1')", "ctx.lr.lazy().sql('x')",
                 "pl.SQLContext()", "from polars import sql", "import polars.io.parquet",
                 "pl.io.parquet.functions", "getattr(pl, 'sql')", "import duckdb", "import pyarrow",
                 "from scipy import io", "pl.read_parquet_schema('x')", "ctx.use_store(None)",
                 "import calendar\ncalendar.setfirstweekday(6)", "ops.cached(p, 'a', lambda: 1)",
                 "from veyra.research.alphas.dx._fl_data import memo", "ops._cached(p, 'a', 1)",
                 "getattr(ops, 'disk_cached')",
                 "vars(ops)", "getattr(np, 'save')", "from numpy.random import rand",
                 "from numpy import seterr", "from numba import njit\n@njit(cache=True)\ndef f(): 1",
                 "from veyra.clean import prices", "from veyra.research import snapshot", "import veyra",
                 "from veyra.research import relations\nrelations.screen(1, 2)",
                 "from veyra.research.relations import screen",
                 "x = 'data/research/u2000/registry/pnl'", "x = 'reports/holdout/a.md'",
                 "x = 'clean/intraday/daily_features_holdout.parquet'",
                 "getattr(ops, 'de' + 'lay')", "getattr(ops, '__' + 'dict__')", "f = getattr", "map(getattr, [1], ['a'])",
                 "import operator\noperator.attrgetter('_session')(p)", "from operator import attrgetter\nattrgetter(p)",
                 "import operator\noperator.methodcaller('write_' + 'parquet', 'x')", "'{0.__class__}'.format(p)",
                 "from veyra import config\nconfig.os", "from veyra import config\ngetattr(config, 'os')",
                 "import datetime\ndatetime.sys", "from veyra import config\nx = config.DATA_DIR / 'registry'",
                 "x = pl.scan_parquet(f'registry')",
                 "x = pl.DataFrame().joinpath('a', 'hold' + 'out', 'holdout')"):  # fmt: skip
        assert len(guard.scan(idea("lab_x", f"{pl_too}{body}\nreturn 1"))) == 1, body
    keeper = guard.scan(idea("lab_x", "from veyra.research.derived import load_or_build\nreturn 1"))
    assert "ctx.get" in keeper[0]
    assert not guard.uses_library(ok.replace("LAG = 1", "from veyra import config"))
    assert guard.uses_library(ok.replace("LAG = 1", "from veyra.research import fund"))
    fine = ("from numpy.random import Generator, default_rng\nimport polars.selectors as cs\n"
            "x = 'clean/intraday/trades/parts_holdout/2023/*.parquet'\n"
            "from veyra.macro import asof\nfrom veyra.research.alphas.dx import _fl_data")
    assert guard.scan(idea("lab_x", f"{fine}\nreturn 1")) == []
    words = ("import polars as pl\nx = pl.col('title').str.contains('holdouts|registry')\n"
             "y = pl.col('registry') == 'holdout'\nz = pl.col('holdouts') / pl.col('2022_2023')\n"
             "n = 'lab_a__b__c'\nv = getattr(ctx, 'vol63')")
    assert guard.scan(idea("lab_x", f"{words}\nreturn 1")) == []
    assert "default_rng" in guard.scan(idea("lab_x", "from numpy.random import rand\nreturn 1"))[0]


def world_of_files(root: Path) -> Path:
    for f in ("clean/bars/2023/a", "clean/bars/2024/a", "clean/extra", "clean/trades/parts_holdout/2023/a",
              "clean/trades/parts_holdout/2024/a", "research/registry/pnl/a",
              "research/u2000/strategy1/a", "research/intraday/r3/runs_old", "ho_root/a",
              "research/screens", "research/backtest_dev", "clean/x_holdout"):  # fmt: skip
        (root / f).parent.mkdir(parents=True, exist_ok=True)
        days = [date(2023, 12, 30), date(2024, 1, 3)]
        pl.DataFrame({"date": days, "x": [1, 2]}).write_parquet(root / f"{f}.parquet")
    return root


def test_tables_of_events_only_with_ctx_events(tmp_path, monkeypatch):
    """A table whose rows say when they were known, whatever way it is named; lists of names, bars,
    features by session and tables without a date stay open."""
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    day = [date(2020, 1, 2)]
    tables = {
        "clean/sec/events": dict(known=day, item=["x"]), "clean/sec/filings": dict(filed=day, form=["4"]),
        "clean/finra/short_volume/2020": dict(date=day, known=day), "clean/alt/new": dict(avail=day, v=[1]),
        "universe/top2000": dict(formation_date=day), "clean/price_events": dict(date=day, ret=[0.1]),
        "raw/dividends": dict(declaration_date=["2020-01-02"], ex_dividend_date=["2020-01-09"]),
        "research/news_jev/a": dict(published=[datetime(2020, 1, 2)], score=[1]),
        "clean/bars/2020/part-0": dict(date=day, close=[1.0]), "clean/security_master": dict(ticker=["A"]),
        "clean/intraday/trades/parts/2020/a": dict(session_date=day, known=day, volume=[1]),
        "clean/macro/releases": dict(known=day, date=day), "clean/sec/stakes_persons": dict(accn=["0-20-1"]),
    }  # fmt: skip
    for rel, cols in tables.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        pl.DataFrame(cols).write_parquet(tmp_path / f"{rel}.parquet")

    def run(what):
        code = idea("lab_x", f"return {what}").replace(
            "LAG = 1", "import polars as pl\nfrom veyra import config\nD = config.DATA_DIR")  # fmt: skip
        with guard.private(code) as (a,), guard.fence():
            return a.fn(None, None)

    names = list(tables)
    for rel in names[:8]:
        for what in (f"pl.scan_parquet(D / '{rel}.parquet').collect()", f"pl.read_parquet(D / '{rel}.parquet')",
                     f"pl.scan_parquet([D / '{rel}.parquet'])"):  # fmt: skip
            with pytest.raises(PermissionError, match=re.escape(f'Take ctx.events("{rel}.parquet", [')):
                run(what)
    with pytest.raises(PermissionError, match="ctx.events"):
        run("pl.scan_parquet(D / 'clean/finra/short_volume/*.parquet')")
    for rel in names[8:]:
        assert run(f"pl.read_parquet(D / '{rel}.parquet')").height == 1


def test_the_librarys_loaders_are_cut_at_the_seal_too(tmp_path, monkeypatch):
    """A loader goes by the last session of the panel it is given, and an idea can give it one with
    later dates."""
    from types import SimpleNamespace

    from veyra.research.alphas.dx import _fl_data

    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(_fl_data, "FINRA_DIR", tmp_path / "clean/finra/short_volume")
    days = [date(2023, 12, 28), date(2023, 12, 29), date(2024, 1, 2), date(2025, 1, 2)]
    for rel, rows in (("finra/short_volume/2023", days[:3]), ("finra/short_volume/2025", days[3:]),
                      ("plain", days), ("late/2024", days[2:3])):  # fmt: skip
        f = tmp_path / f"clean/{rel}.parquet"
        f.parent.mkdir(parents=True, exist_ok=True)
        n = len(rows)
        pl.DataFrame({"security_id": ["A"] * n, "date": rows, "known": rows, "short_volume": [1.0] * n,
                      "short_exempt_volume": [1.0] * n, "total_volume": [1.0] * n}).write_parquet(f)  # fmt: skip
    pl.DataFrame({"security_id": ["A", "B"], "name": ["x", "y"]}).write_parquet(tmp_path / "clean/names.parquet")
    (tmp_path / "clean/sec").mkdir()
    pl.DataFrame({"security_id": ["A"], "cik": ["1"], "first": days[2:3], "last": days[3:]}).write_parquet(
        tmp_path / "clean/sec/security_ciks.parquet")  # fmt: skip
    p = SimpleNamespace(dates=np.array(days, "datetime64[D]"), ids=["A"], T=4, N=1)

    def loader(body):
        """``body`` as code of the library, called by an idea."""
        ns = {"__name__": "veyra.research.alphas.dx._made_up", "pl": pl, "D": tmp_path / "clean"}
        exec(f"def f(): return {body}", ns)
        return ns["f"]

    with guard.fence():
        monkeypatch.setattr(guard, "_by_the_idea", lambda: False)
        assert _fl_data._finra_frame(p)["date"].to_list() == days[:2]
        for body, n in (("pl.scan_parquet(D / 'plain.parquet').collect()", 2),
                        ("pl.read_parquet(D / 'plain.parquet', columns=['security_id'])", 2),
                        ("pl.read_parquet(D / 'plain.parquet', columns=[0], memory_map=False)", 2),
                        ("pl.scan_parquet(D / 'finra/short_volume/*.parquet').collect()", 2),
                        ("pl.read_parquet(D / 'late/2024.parquet')", 0),
                        ("pl.read_parquet(D / 'sec/security_ciks.parquet')", 1),
                        ("pl.read_parquet(D / 'names.parquet')", 2)):  # fmt: skip
            got = loader(body)()
            assert got.height == n, body
            assert got.columns == ["security_id"] or "columns" not in body


def test_factor_tools_are_open_and_what_keeps_their_files_is_not(tmp_path, monkeypatch):
    head = "from veyra.research import factors, figures\nfrom veyra.research.factors import model\nLAG = 1"
    use = idea("lab_x", "m = model(ctx, ['beta', 'size'], own={'x': ops.delay(ctx.lr, 1)})\n"
               "f = figures.figure(ctx, 'assets', ago=4)\n"
               "return m.residual(5) + 0 * factors.pca(ctx, k=3).resid_now + 0 * f").replace("LAG = 1", head)  # fmt: skip
    assert guard.scan(use) == []
    for body in ("figures.observations(p, 'assets', 'close')", "figures.prune(1, 0)", "figures.folder(p)",
                 "factors.build(ctx)", "factors.figures.observations(p, 'assets', 'close')",
                 "figures.save(1, p.ret)", "factors._kept(ctx, 'x', 1)", "factors.figures._rows(p, 'x', [], 'close')",
                 "getattr(figures, 'observations')(p, 'assets', 'close')"):  # fmt: skip
        assert guard.scan(idea("lab_x", f"return {body}").replace("LAG = 1", head)), body
    assert guard.scan(use.replace("factors import model", "figures import observations as model"))

    p, snap, fund = made_up()
    ctx = worker.LabCtx(p, start_row=60, fund=fund, snapshot=snap)
    with guard.private(use) as (a,):
        library = guard.Library()
        with guard.fence():
            assert np.isfinite(a.fn(p, ctx)[-1]).any()
        assert library.changed() == []
    factors = importlib.import_module("veyra.research.factors")
    monkeypatch.setitem(factors.SETS, "core", ((), "none"))
    assert "veyra.research.factors.SETS" in library.changed()

    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    for name in ("panel_v12_2008-01-02_2026-12-31_a54d1c76.npz", "panel_v12_2008-01-02_all_a54d1c76.npz",
                 "factors/fund_v5_2008-01-02_2025-12-29_4548_1/x_beta.npy"):  # fmt: skip
        with pytest.raises(PermissionError, match="are closed"):
            guard._check(tmp_path / "research/u2000" / name, by_idea=False)
    guard._check(tmp_path / "research/u2000/panel_v12_2008-01-02_2023-12-31_a2026.npz", by_idea=False)


def test_what_an_idea_may_read(tmp_path, monkeypatch):
    data = world_of_files(tmp_path / "data")
    monkeypatch.setattr(config, "DATA_DIR", data)
    monkeypatch.setattr(guard, "_by_name", lambda *a: None)  # what gets past the scan, the fence sees
    own = tmp_path / "own.parquet"
    pl.DataFrame({"x": [1]}).write_parquet(own)

    def run(body):
        code = idea("lab_x", body).replace(
            "LAG = 1", "import polars as pl\nfrom veyra import config"
        )
        with guard.private(code) as (a,), guard.fence():
            return a.fn(None, None)

    for ask in ("'clean/bars/*/*.parquet'", "'clean/extra.parquet'", "'clean/bars'",
                "'clean/trades/parts*/*/*.parquet'", "'clean/trades/parts_holdout/2023/a.parquet'"):
        assert run(f"return pl.scan_parquet(config.DATA_DIR / {ask}).collect()['x']").to_list() == [
            1
        ]
        got = run(f"return pl.read_parquet(config.DATA_DIR / {ask}, columns=['x'])")
        assert got["x"].to_list() == [1] and got.columns == ["x"]
    # a list over all years is treated like the pattern; what is known of the files is that of
    # the open years, whatever is written into the closed ones
    years = "sorted((config.DATA_DIR / 'clean/bars').glob('*/*.parquet'))"
    assert run(f"return pl.scan_parquet({years}).collect()['x']").to_list() == [1]
    all_years = str(data / "clean/bars/*/*.parquet")
    was = guard.stamp(all_years)
    pl.DataFrame({"x": [1, 2, 3]}).write_parquet(data / "clean/bars/2024/a.parquet")
    assert guard.stamp(all_years) == was
    pl.DataFrame({"x": [1, 2, 3]}).write_parquet(data / "clean/bars/2023/b.parquet")
    assert guard.stamp(all_years) != was
    registry = "pl.scan_parquet(config.DATA_DIR / 'research' / 'regist*' / 'pnl' / '*.parquet')"
    later = "(config.DATA_DIR / 'clean/bars/2024/a.parquet').as_posix()"
    sql = f"SELECT * FROM read_parquet('{(data / 'clean/bars/2024/a.parquet').as_posix()}')"
    for body, why in (
        (
            "pl.read_parquet(config.DATA_DIR / 'clean/master_before_recut.parquet')",
            "tables are in",
        ),
        ("pl.read_parquet(config.DATA_DIR / 'research/intraday/r3/cuts/a.parquet')", "tables are"),
        ("pl.scan_parquet(config.DATA_DIR / 'clean/bars/2024/a.parquet')", "after 2023-12-31"),
        (registry, "tables are in data/clean"),
        (
            "pl.read_parquet(config.DATA_DIR / 'research/u2000' / 'strate*' / 'a.parquet')",
            "tables are in",
        ),
        ("pl.read_parquet(config.DATA_DIR / 'research/intraday/r3/runs_old.parquet')", "closed"),
        ("pl.read_parquet(config.DATA_DIR / 'ho_' 'root' / 'a.parquet')", "closed"),
        ("list((config.DATA_DIR / 'research/u2000/strat' 'egy1').iterdir())", "closed"),
        (
            "pl.read_parquet(config.DATA_DIR / 'research/screens.parquet')",
            "tables are in data/clean",
        ),
        ("pl.read_parquet(config.DATA_DIR / 'research/backtest_dev.parquet')", "tables are in"),
        ("pl.read_parquet(config.DATA_DIR / ('clean/x_hold' + 'out.parquet'))", "after 2023-12-31"),
        # past the scan: the readers of polars themselves are watched
        (f"(lambda q: getattr(q, 's' + 'ql')({sql!r}))(pl)", "must not use SQL"),
        (f"(lambda q: getattr(q, 'scan_' + 'csv')({later}))(pl)", "from files under data/"),
        (
            f"(lambda q: getattr(q, 'i' + 'o').parquet.functions.scan_parquet({later}))(pl)",
            "from files under data/",
        ),
        (f"pl.read_parquet({own.as_posix()!r})", "from files under data/"),
        (f"np.lib.format.open_memmap({own.as_posix()!r})", "from files under data/"),
    ):
        with pytest.raises((PermissionError, guard.Refused), match=why):
            run(f"return {body}")
    assert pl.scan_parquet(own).collect().height == 1  # as before


def base_result(**kw) -> dict:
    return {"t": 5.0, "sharpe": 2.0, "nearest": [], "years": dict.fromkeys("abcd", 1.0),
            "lookahead": {"synthetic": "pass", "real": "pass"}} | kw  # fmt: skip


def test_verdicts():
    twin = {"name": "a", "id": 3, "corr": 0.95, "sharpe": 1.9}
    undated = "untestable: reads raw/x.parquet without a date of knowledge"
    few = "untestable: no score that varies across names in the year before the cuts (..)"
    look = lambda real: {"lookahead": {"synthetic": "pass", "real": real}}  # noqa: E731
    open_ = "clear on the numbers, look-ahead not ruled out"
    for kw, want in (
        ({}, "clear"), (look(few), "clear"), (look(undated), open_),
        (look(answer.judge_check(["stale: the scores change when .."])), open_),
        (look("found: x"), "look-ahead suspected"),
        ({"nearest": [twin]}, "clear; copy of a (#3)"),
        ({"nearest": [twin | {"corr": -0.95, "sharpe": -2.0}]}, "clear"),
        ({"nearest": [twin | {"sharpe": 0.9}]}, "clear; like a (#3), which has Sharpe 0.90"),
        ({"nearest": [twin | {"sibling": True}]}, "clear"),
        ({"sharpe": 0.9, "nearest": [twin]}, "weak; copy of a (#3)"),
        ({"top_year": "2020", "top_year_share": 0.6, "top1_name": 0.4, "top_names": ["GME"]},
         "clear; mostly 2020; 40% of it GME"),
        ({"lookahead": {"synthetic": "error: x", "real": "pass"}}, "clear; made-up check not possible"),
        ({"lookahead": {"synthetic": few, "real": "pass"}, "nearest": [twin]},
         "clear; made-up check not possible; copy of a (#3)"),
        ({"t": None}, "nothing: hardly a day with a P&L"),
        ({"t": -3.0, "sharpe": -1.0}, "nothing as sent, the opposite sign has t 3.0"),
    ):  # fmt: skip
        assert answer.verdict(base_result(**kw), 1.0) == want
    unseen = {"lookahead": {"synthetic": answer.UNCHECKED, "real": answer.UNCHECKED, "pending": True}}
    assert answer.verdict(base_result(**unseen), 1.0) == "look-ahead check pending; above the luck bar"
    assert answer.verdict(base_result(sharpe=0.9, nearest=[twin], **unseen), 1.0) == (
        "look-ahead check pending; weak; copy of a (#3)"
    )
    assert answer.judge_check([undated]) == undated and answer.judge_check([]) == "pass"
    assert answer.verdict(base_result(**look(answer.judge_check([few, undated]))), 1.0) == open_
    assert answer.judge_check(["stale: a", "look-ahead: b"]).startswith("found")
    assert answer.judge_check(["stale: a"]).startswith("not ruled out: stored arrays out of date")


def test_a_helper_makes_another_idea():
    """The identity of an idea takes in what its function only calls."""

    def same(body, *heads):
        ids = set()
        for k, head in enumerate(heads):
            code = idea(f"lab_n{k}", body).replace("LAG = 1", head)
            with guard.private(code) as (a,):
                ids.add(guard.fingerprint(a, code))
        return len(ids) == 1

    njit = "from numba import njit\n@njit\ndef k(x):\n    return x * {}\n"
    lru = "import functools\n@functools.lru_cache\ndef k(x):\n    return {}\n"
    assert not same("return k(1)", njit.format(2), njit.format(-2))
    assert not same("return k(1)", lru.format(2), lru.format(-2))
    assert not same(
        "return f(ctx.lr)", "from numpy import tanh as f", "from numpy import cosh as f"
    )
    assert not same("return W['k']", "W = {}\nW.update(k=1)", "W = {}\nW.update(k=-1)")
    q = "import functools\ndef q(w):\n    return {}\n"
    for more, use in (("k = functools.partial(q, 5)", "k()"), ("F = {{'a': q}}", "F['a'](1)"),
                      ("T = q(3)", "T")):  # fmt: skip
        assert not same(f"return {use}", *((q + more).format(x) for x in ("w", "-w")))
    assert same("return ctx.lr", "LAG = 1", "LAG = 1  # the name and comments do not count")
    help_ = "def k(x):\n    '{}'\n    return x\n"
    assert same("return k(ctx.lr)", help_.format("one"), help_.format("two"), help_.replace(
        "'{}'\n    ", ""))  # fmt: skip
    assert not same("return k(ctx.lr)", help_, help_.replace("return x", "return -x"))
    for body in ("return ctx.lr if p is None else 1", "g = lambda x: x is None\nreturn g"):
        ids = set()
        for doc in ("", "'what it does'\n", "'in other words'\n"):
            code = idea("lab_m", doc + body)
            for name in ("fn", "reversal"):
                c = code.replace("def fn(", f"def {name}(")
                with guard.private(c) as (a,):
                    ids.add(guard.fingerprint(a, c))
        assert len(ids) == 1
    loop = "for w in (1, 2):\n    @alpha(f'lab_w{w}', 'T', '-', 'x')\n    def g(p, ctx, w=w):\n        return w\n"
    code = idea("lab_m", "return 1").replace("LAG = 1", loop)
    with guard.private(code) as alphas:
        assert len({guard.fingerprint(a, code) for a in alphas}) == 3
    other = "@alpha('lab_o', 'T', '-', 'x')\ndef other(p, ctx):\n    return {}\n"

    def first(code):
        with guard.private(code) as alphas:
            return guard.fingerprint(next(a for a in alphas if a.name == "lab_m"), code)

    # another variant in the file changes nothing, unless this one uses it
    for body, equal in (("return ctx.lr", True), ("return [other][0](p, ctx)", False)):
        a, b = (first(idea("lab_m", body) + other.format(x)) for x in (1, 2))
        assert (a == b) == equal


SIG = """class Sig:
    def __init__(self, w): self.w = w
    def score(self, p, ctx): return -ops.delay(ops.ts_mean(ctx.lr, self.w, 2), 1)
    __call__ = score
def make(s):
    def fn(p, ctx): return s.score(p, ctx)
    return fn
def base(p, ctx, k): return ctx.lr * LAG * k
"""


def test_alphas_that_are_no_plain_function_are_told_apart():
    """What a lambda, a closure, a method or a ``partial`` holds shows in no hash of the function."""

    def prints(code):
        with guard.private(code) as alphas:
            return [guard.fingerprint(a, code) for a in alphas]

    head = idea("lab_y", "return 1").split("@alpha")[0] + "import functools\n" + SIG
    many = "for w in (5, 60):\n    alpha(f'lab_z{w}', 'T', '-', 'x')(%s)\n"
    for one in ("make(Sig(w))", "Sig(w)", "Sig(w).score", "functools.partial(base, k=w)",
                "[lambda p, ctx: ctx.lr, lambda p, ctx: -ctx.lr][w > 5]"):  # fmt: skip
        a, b = prints(head + many % one)
        assert a != b and [a, b] == prints(head + many % one), one
        assert not {a, b} & {*prints(head.replace("LAG = 1", "LAG = 2") + many % one)}, one
    default = "S5, S60 = Sig(5), Sig(60)\n" + "".join(
        f"@alpha('lab_i{w}', 'T', '-', 'x')\ndef f{w}(p, ctx, s=S{w}): return s\n" for w in (5, 60)
    )
    assert len(set(prints(head + default))) == 2


def test_the_check_sees_the_code_of_an_idea():
    """A rule of the check looks for the names of columns in the function it is given."""
    from veyra.research import real_leak

    body = "return pl.read_parquet('x').filter(pl.col('{}') > 1)"
    for column in ("last_updated", "known"):
        for how in ("{}", "class A:\n    def __call__(self):\n        {}\nreturn A()()"):
            code = idea("lab_m", how.format(body.format(column)))
            with guard.private(code) as (a,):
                got = real_leak._reaches(guard.again(a, code).fn, {"last_updated"})
            assert got == (column == "last_updated")


def test_what_helpers_keep_stays_in_the_lab(tmp_path, monkeypatch):
    """A helper's cache on the disk is read where the library has it and written into the lab's
    folder, where the next job finds it."""
    from veyra.research.alphas.dx import _fl_data as fl

    data = tmp_path / "data"
    monkeypatch.setattr(config, "DATA_DIR", data)
    root = data / "research" / "u2000" / "dx_fl"
    monkeypatch.setattr(fl, "ROOT", root)
    monkeypatch.setattr(slots, "LOCK_DIR", data / "research" / "locks")
    monkeypatch.setattr(fl, "_key", lambda p: "key")
    fl.cached(None, "old", lambda: np.ones(3))
    before = sorted(root.rglob("*"))
    with pytest.raises(PermissionError, match="write"), guard.fence():
        fl.cached(None, "new", lambda: np.ones(3))
    monkeypatch.setattr(guard, "keep", str(tmp_path / "lab" / "cache"))
    table = pl.DataFrame({"x": [1]})
    with guard.fence():
        for _ in range(2):
            assert fl.cached(None, "old", lambda: 1 / 0).sum() == 3
        assert fl.cached(None, "new", lambda: np.full(3, 2)).sum() == 6
        assert fl.cached(None, "new", lambda: 1 / 0).sum() == 6
        exec("def f(t, x): x.parent.mkdir(exist_ok=True); t.write_parquet(x)", vars(fl))
        fl.f(table, root / "t.parquet")
        assert not (root / "none").exists() and (root / "t.parquet").exists()
        assert pl.read_parquet  # (the idea's own reads: ``test_what_an_idea_may_read``)
        with pytest.raises(PermissionError, match="write"):
            fl.f(table, data / "clean" / "t.parquet")
        with slots.registry_lock(name="shared_inputs"):  # the shared store writes under this one
            pass
    del fl.f
    assert sorted(root.rglob("*")) == before and not (root / "t.parquet").exists()
    kept = {f.name for f in Path(guard.keep).rglob("*") if f.is_file()}
    assert kept == {"new.npy", "t.parquet"}
    guard.sweep()
    assert len(list(Path(guard.keep).rglob("*.npy"))) == 1
    guard.sweep(days=-1)
    assert not [f for f in Path(guard.keep).rglob("*") if f.is_file()]


def test_a_check_keeps_nothing_for_real_runs(tmp_path, monkeypatch):
    """Helpers that keep a table under a fixed place (``fs88``): in a look-ahead check they get
    nothing that was computed from the full data, and leave nothing computed from cut data."""
    from veyra.research import leak, real_leak
    from veyra.research.alphas.dx import _fl_data as fl

    monkeypatch.setattr(config, "DATA_DIR", tmp_path / "data")
    monkeypatch.setattr(guard, "keep", str(tmp_path / "lab" / "cache"))
    f = config.DATA_DIR / "research" / "fs88" / "t.parquet"
    f.parent.mkdir(parents=True)
    exec("def put(t, x): t.write_parquet(x)\ndef there(x): return x.exists()", vars(fl))
    monkeypatch.setitem(vars(fl), "put", fl.put)  # (removed at the end)
    table = pl.DataFrame({"x": [1]})
    for on in (leak._no_data_writes, real_leak._no_writes):
        with guard.fence(), on(), pytest.raises(PermissionError):
            fl.put(table, f)
    with guard.fence():
        assert not fl.there(f)
        fl.put(table, f)
        assert fl.there(f)
        monkeypatch.setitem(real_leak._ACTIVE, "world", object())
        assert not fl.there(f)
        with pytest.raises(PermissionError):
            fl.put(table, f)
        with real_leak._outside():
            assert fl.there(f)
        monkeypatch.setitem(real_leak._ACTIVE, "world", None)
        # the folder itself does not move into the world (as every ``Path`` of a module does)
        monkeypatch.setattr(guard, "keep", str(config.DATA_DIR / "research" / "lab" / "cache"))
        assert "keep" not in real_leak._cache_paths(guard)
    assert not f.exists()


def test_the_sharpe_ratio_by_period():
    days = np.arange("2012-01-01", "2024-01-01", dtype="datetime64[D]").astype(np.int64)
    year = days.astype("datetime64[D]").astype("datetime64[Y]").astype(int) + 1970
    g = np.random.default_rng(1).normal(0, 1e-3, len(days)) + 1e-4 * (year >= 2018)
    got = answer.by_period(days.tobytes(), g.astype(np.float32).tobytes())
    assert list(got) == ["2020-23", "2012-17", "2018-23"]
    x = g[year >= 2020]
    assert got["2020-23"] == pytest.approx(x.mean() / x.std(ddof=1) * math.sqrt(252), rel=1e-4)
    assert got["2018-23"] > got["2012-17"] + 0.5


def test_every_table_ends_with_the_open_years(tmp_path):
    """Whatever says when a row was known, happened or began."""
    days = [date(2020, 5, 4), date(2024, 5, 4)]
    text = [str(d) for d in days]
    for rel, frame, left in (
        ("raw/dividends.parquet",
         {"declaration_date": ["2020-01-02", "2024-01-03", None, None, ""],
          "ex_dividend_date": ["2024-02-01", "2024-02-01", *text, "2020-01-01"]}, [0, 2, 4]),
        ("raw/splits.parquet", {"execution_date": text}, [0]),
        ("raw/balance_sheets.parquet", {"filing_date": text, "period_end": text[:1] * 2}, [0]),
        ("clean/alt/gov/dod_pages.parquet", {"release_date": days}, [0]),
        ("clean/alt/gov/legislators.parquet", {"first": ["Zoe", "Al"]}, [0, 1]),
        ("clean/alt/gov/vv_members.parquet", {"congress": [118, 119]}, [0]),
        ("clean/alt/patents/wipo_fields.parquet",
         {"patent_id": ["11856880", "11856881", "D1009401", "D1009402"]}, [0, 2]),
        ("clean/sec/stakes_persons.parquet",
         {"accn": ["0000950123-23-000001", "0000950123-24-000001", "0000950123-98-000001"]}, [0, 2]),
        ("clean/alt/bea/io_use.parquet", {"year": [2023, 2024]}, [0]),
        ("clean/ticker_map.parquet", {"start_date": days, "end_date": days[1:] * 2}, [0]),
        ("clean/sec/filings.parquet", {"accepted": days, "filed": days}, [0]),
    ):  # fmt: skip
        t = pl.DataFrame(frame).with_row_index("i")
        got = guard._until(t.lazy(), rel).collect()
        assert got["i"].to_list() == left, rel
        if "end_date" in frame:  # how long a name lived after that is not told
            assert got["end_date"].to_list() == [guard.LAST]
    # values that came later, or that are today's
    study = {"first_post_date": days[:1] * 2, "last_update_post_date": days, "status": ["a", "b"]}
    got = guard._until(pl.LazyFrame(study), "clean/alt/trials/studies.parquet").collect()
    assert got["status"].to_list() == ["a", None]
    recall = {"known": days[:1], "status": ["Terminated"]}
    got = guard._until(pl.LazyFrame(recall), "clean/alt/fda/recalls.parquet").collect()
    assert got["status"].to_list() == [None]


def test_the_library_is_guarded(tmp_path, monkeypatch):
    """A helper's tables are read-only and forgotten after the job; a changed constant is seen."""
    file = tmp_path / "helper.py"
    file.write_text("import numpy as np\n_MEMO = {}\nTABLE = ['a']\n"
                    "EDGES = np.arange(3.0)\nDEEP = {'a': (1, {'b': [1, 2]})}\n\n\ndef load():\n"
                    "    if 1 not in _MEMO:\n        _MEMO[1] = {'x': np.ones(3)}\n"
                    "    return _MEMO[1]\n")  # fmt: skip
    name = "veyra.research.alphas._lab_helper"
    spec = importlib.util.spec_from_file_location(name, file)
    m = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, name, m)
    spec.loader.exec_module(m)
    monkeypatch.setattr(guard, "_library", lambda real=guard._library: (
        x for x in real() if x[0] is m))  # fmt: skip
    guard.read_only_memos()
    library = guard.Library()
    with pytest.raises(ValueError, match="read-only"):
        m.load()["x"][0] = 5
    assert m._MEMO and not library.changed()
    with pytest.raises(ValueError, match="read-only"):
        m.EDGES[0] = 5
    m.DEEP["a"][1]["b"].append(3)
    assert library.changed() == [f"{name}.DEEP"]
    m.DEEP["a"][1]["b"].pop()
    assert not library.changed()
    head = f"from {name} import TABLE, load\nload()\nTABLE.append('b')"
    with guard.private(idea("lab_x", "return 1").replace("LAG = 1", head)):
        assert m._MEMO
    assert not m._MEMO and library.changed() == [f"{name}.TABLE"]


def test_a_switch_that_was_changed_is_seen(monkeypatch):
    """An idea that got past the scan and opened the holdout is refused, and ends its worker."""
    library = guard.Library()
    assert not library.switched()
    for owner, name, value in ((config, "HOLDOUT_OPEN", True), (config, "RESEARCH_END", date(2026, 12, 31)),
                               (guard, "LAST", date(2026, 12, 31)), (guard, "LATER", re.compile("x")),
                               (answer, "WEAK_T", 0.0)):  # fmt: skip
        with monkeypatch.context() as m:
            m.setattr(owner, name, value)
            assert library.switched() == [f"{owner.__name__}.{name}"] and library.changed()
            w = worker.Worker.__new__(worker.Worker)
            w.p, w.library, w.lists = types.SimpleNamespace(ret=np.zeros((2, 2))), library, {}
            w.ctx = types.SimpleNamespace(view=lambda at: None)
            with pytest.raises(guard.Refused, match=name):
                w.score(types.SimpleNamespace(fn=lambda p, c: p.ret, at="close"))
    assert not library.switched()


BETA = "b = ctx.get('beta_own', lambda: ops.ts_beta(p.ret, ctx.mkt, {}, 30))\n" \
       "return -ops.delay(ctx.lr - b * ctx.mkt[:, None], 1)"  # fmt: skip


def test_the_look_ahead_check_keeps_ideas_apart(tmp_path, monkeypatch):
    """Two ideas keep different arrays under one name that is also the start of a key kept on
    the disk ("beta"): in the cut world too, which lives on from check to check, each gets its
    own."""
    from veyra.research import derived, panel, real_leak
    from veyra.research.alphas.base import Ctx

    plain = Ctx.__init__

    def on_disk(self, *a, **kw):  # as on the real panel, where no fundamentals are given
        plain(self, *a, **kw)
        self._persist = True

    data = tmp_path / "data"
    research = data / panel.research_dir().relative_to(config.DATA_DIR)
    research.mkdir(parents=True)
    monkeypatch.setattr(config, "DATA_DIR", data)
    monkeypatch.setattr(derived, "ROOT", research / "derived")
    monkeypatch.setattr(Ctx, "__init__", on_disk)
    p, snap, fund = made_up()
    ctx = worker.LabCtx(p, start_row=60, fund=fund, snapshot=snap)
    try:
        for days in (126, 42):
            code = idea("lab_beta", BETA.format(days))
            with guard.private(code) as (a,):
                assert real_leak.check(guard.again(a, code), p, ctx) == [], days
    finally:
        real_leak.close_worlds()


def test_the_example_of_the_readme(lab):
    page = (config.PROJECT_ROOT / "docs" / "lab" / "README.md").read_text(encoding="utf-8")
    ideas = [x.split("```")[0] for x in page.split("```python\n")[1:]]
    p = made_up()[0]
    days = [p.dates[t].item() for t in range(100, 540, 4)]
    filed = pl.DataFrame({"security_id": [p.ids[k % 50] for k in range(len(days))], "event_type": "8k_5.02",
                          "filed": days, "known": days,
                          "accepted": [datetime(d.year, d.month, d.day, 15) for d in days]})  # fmt: skip
    (lab.root / "clean/sec").mkdir(parents=True, exist_ok=True)
    filed.write_parquet(lab.root / "clean/sec/events.parquet")
    (lab.root / "clean/benzinga").mkdir(parents=True, exist_ok=True)
    at_eight = [datetime(d.year, d.month, d.day, 13) for d in days]  # UTC
    filed.select("security_id", date="known", known_best="known", fiscal_period=pl.lit("Q1"),
                 known_best_source=pl.lit("sec"), announced_at=pl.Series(at_eight).dt.replace_time_zone("UTC"),
                 sec_accepted=pl.Series(at_eight).dt.replace_time_zone("UTC"), sec_known="known"
                 ).write_parquet(lab.root / "clean/benzinga/earnings.parquet")  # fmt: skip
    kinds = []
    for code in ideas:
        # (the names of the test move less in a day than real ones)
        j = lab.ask(code.replace("FALL = -0.08", "FALL = -0.02"), leak=True)
        assert {t["status"] for t in j["tests"]} == {"ok"}, j
        assert {t["result"]["lookahead"]["synthetic"] for t in j["tests"]} == {"pass"}, j
        for t in j["tests"]:
            real = t["result"]["lookahead"]["real"]
            assert real == "pass", (t["name"], real)
        kinds.append([t["at"] for t in j["tests"]])
    both = ["close", "open"]
    assert kinds == [both, ["open"], ["close", "close"], both * 2, both]


def test_the_readme_has_the_times_of_the_decisions():
    """They are said once, in its first table."""
    page = (config.PROJECT_ROOT / "docs" / "lab" / "README.md").read_text(encoding="utf-8")
    row = next(x for x in page.splitlines() if x.startswith("| decided |"))
    half = timing.clock(day=date(2023, 11, 24))
    assert re.findall(r"\d\d:\d\d", row) == [timing.clock(), half, "15:50", timing.clock("open")]


def test_the_readme_names_what_there_is():
    """Every table, every function of ``ops`` and every path of ``ctx`` named there exists."""
    from veyra.research import ops
    from veyra.research.alphas.base import Ctx

    page = (config.PROJECT_ROOT / "docs" / "lab" / "README.md").read_text(encoding="utf-8")
    for name in set(re.findall(r"`ctx\.([a-z_0-9]+)", page)) | set(re.findall(r"\bctx\.([a-z_0-9]+)\(", page)):
        assert hasattr(Ctx, name) or name == "at", name
    line = next(x for x in page.splitlines() if x.startswith("- `veyra.research.ops`"))
    names = re.findall(r"`(\w+)`", line)
    assert len(names) > 10 and all(hasattr(ops, n) for n in names)
    for name in re.findall(r"`veyra\.[\w.]+`", page):
        assert importlib.util.find_spec(name.strip("`")) or name == "`veyra.research`", name


def test_client_is_light(tmp_path):
    from veyra.research import panel

    assert store.lab_dir() == panel.research_dir() / "lab"
    code = ("import sys; from veyra.cli import main; main(['lab', 'search', 'x']); "
            "main(['lab', 'count']); print({'polars', 'numba', 'veyra.research.alphas'} & "
            "set(sys.modules))")  # fmt: skip
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True,
                         env=os.environ | {"VEYRA_DATA_DIR": str(tmp_path)})  # fmt: skip
    assert out.stdout.strip().endswith("set()"), out.stdout + out.stderr
