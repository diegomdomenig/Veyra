"""The parallel run of the library: the fast engine's stored scores, the worker threads that
survive a dead process or little memory, and going on after a stop."""

from __future__ import annotations

import os
import threading
import time
from datetime import UTC, datetime
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest
from test_fast_eval import _same, _score, setup  # noqa: F401 - a fixture

from veyra.research import evaluate, fast_eval, leak, library
from veyra.research.alphas import Alpha


@pytest.mark.parametrize("neutral,extra", [
    ("industry+style", {}), ("industry", {"transform": "z"}), ("market+style", {"gated": True}),
])  # fmt: skip
def test_the_fast_path_stores_the_score_and_numbers_of_the_old_one(
    setup, monkeypatch, tmp_path, neutral, extra  # noqa: F811
):  # fmt: skip
    p, ctx, cm, _ = setup
    raw = _score("gaps", p)
    a = Alpha("r2_t", "T", "-", "t", lambda p, c: raw, neutral, **extra)
    monkeypatch.setattr(library, "get", lambda n: a)
    monkeypatch.setattr(library, "_setup", lambda: (p, ctx, cm))
    monkeypatch.setattr(library, "_ENGINE", {})
    got = {}
    for on in ("1", "0"):
        monkeypatch.setenv("VEYRA_FAST_EVAL", on)
        monkeypatch.setattr(library, "SCORES_DIR", tmp_path / on)
        ev = library._work("r2_t", "is")
        x = library.load_score("r2_t", ids=p.ids, shape=(p.T, p.N))
        got[on] = ev, x
    (e1, x1), (e0, x0) = got["1"], got["0"]
    np.testing.assert_array_equal(np.isfinite(x1), np.isfinite(x0))
    np.testing.assert_allclose(x1, x0, atol=2e-6)
    assert np.isfinite(x1[-1]).any()  # the rows after the window's end are stored too
    assert library._ENGINE["is"].hi < p.T - 1
    _same(e0.summary, e1.summary)
    _same(e0.other.summary, e1.other.summary)


def test_an_engine_on_the_whole_panel_gives_the_windows_numbers(setup):  # noqa: F811
    p, ctx, cm, eng = setup
    a = Alpha("t", "T", "-", "t", None, "industry+style")
    raw = _score("gaps", p, 3)
    whole = fast_eval.Engine(p, ctx, cm, "is", whole=True)
    later = raw.copy()
    later[whole.hi + 1 :] = 7.0  # nothing after the window reaches a number
    _same(eng.evaluate(a, raw).summary, whole.evaluate(a, later).summary)
    with pytest.raises(ValueError, match="every session"):
        library.save_packed_score("t", eng.x[: eng.hi], eng.lay, ctx)


def _fake(n, *args):
    if n.endswith("dies"):
        os._exit(1)
    if n == "c__bad":
        return None, "ValueError: bad", 0.1
    if n == "d__source":
        library._same_source()
    if n.startswith("s__"):
        time.sleep(0.5)
    return SimpleNamespace(name=n, pid=os.getpid()), None, 99.0 if n == "a__big" else 0.1


@pytest.fixture
def pool(monkeypatch):
    monkeypatch.setattr(library, "idea_of", lambda n: n.split("__")[0])

    def go(names, workers, during=None):
        out, failed = [], {}
        take = lambda n, v, err: failed.update({n: err}) if err else out.append(v)  # noqa: E731
        p = library._Pool(names, _fake, ("ex",), workers, take, 6.0)
        if during:
            during(p)
        p.run()
        return out, failed

    return go


def test_a_dead_worker_takes_only_its_alpha(pool):
    names = ["a__big", "a__2", "b__1", "b__dies", "b__3", "c__bad", "c__2"]
    out, why = pool(names, 2)
    assert sorted(e.name for e in out) == ["a__2", "a__big", "b__1", "b__3", "c__2"]
    assert set(why) == {"b__dies", "c__bad"}
    assert why["b__dies"].startswith("worker: ") and why["c__bad"] == "ValueError: bad"
    pids = {e.name: e.pid for e in out}
    assert pids["a__big"] != pids["a__2"]  # a worker that grew too large was replaced


def test_workers_that_keep_dying_end_the_run(pool):
    with pytest.raises(RuntimeError, match="died in a row"):
        pool([f"a__{i}dies" for i in range(9)], 1)


def test_little_memory_leaves_one_worker(pool, monkeypatch):
    names = [f"i{k}__{j}" for k in range(4) for j in range(3)]
    monkeypatch.setattr(library, "free_gb", lambda: 0.5)
    out, failed = pool(names, 3)
    assert sorted(e.name for e in out) == names and not failed
    assert len({e.pid for e in out}) == 1


def test_a_stop_ends_the_run_without_calling_the_rest_failed(pool, monkeypatch):
    names = [f"s__{i}" for i in range(40)]
    timer = lambda p: threading.Timer(4, p.stop.set).start()  # noqa: E731
    out, failed = pool(names, 1, timer)
    assert len(out) < 40 and not failed


def test_code_that_changes_during_a_run_ends_it(pool, monkeypatch):
    monkeypatch.setenv(library.SOURCE_ENV, "another code")
    with pytest.raises(library.SourceChanged):
        pool(["d__source", "a__1"], 1)
    monkeypatch.setenv(library.SOURCE_ENV, library.source_stamp())
    assert len(pool(["d__source", "a__1"], 1)[0]) == 2


def test_an_alpha_whose_tear_sheet_fails_is_not_a_failure(monkeypatch):
    ctx = SimpleNamespace(cached_keys=set, evict=lambda keep: None)
    monkeypatch.setattr(library, "_setup", lambda: (None, ctx, None))
    monkeypatch.setattr(library, "idea_of", lambda n: n)
    monkeypatch.setattr(library, "_work", lambda *a: "ev")
    monkeypatch.setattr(evaluate, "record", lambda ev: None)

    def broken(ev):
        raise OSError("disk")

    monkeypatch.setattr(library, "write_tearsheet", broken)
    assert library._evaluate_batch(["a"], "ex", None, None) == [("a", "ev", None)]


def test_since_leaves_out_what_was_evaluated_after_it(monkeypatch, tmp_path):
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", tmp_path)
    assert library._not_since(["a"], "ex", None, "2026-12-24T20:00") == ["a"]
    at = lambda h: datetime(2026, 12, 24, h, tzinfo=UTC).isoformat(timespec="seconds")  # noqa: E731
    monkeypatch.setattr(evaluate, "current_panel", lambda: "new")
    pl.DataFrame(
        {
            "alpha": ["a", "b", "b", "c.plain", "d"],
            "created": [at(19), at(19), at(21), at(21), at(21)],
            "panel": ["new", "new", "new", "new", "old"],
        }
    ).write_parquet(tmp_path / "summary_ex.parquet")
    assert library._not_since(["d"], "ex", None, "2026-12-24T20:00") == ["d"]  # another panel
    assert library._not_since(["a", "b", "c"], "ex", None, "2026-12-24T20:00") == ["a", "c"]
    assert library._not_since(["a", "c"], "ex", "plain", "2026-12-24T20:00") == ["a"]


def test_many_leak_checks_run_in_parallel_and_are_kept(monkeypatch, tmp_path):
    names = [f"a{i}" for i in range(40)]
    monkeypatch.setattr(library, "leak_checks_path", lambda: tmp_path / "leak.parquet")
    monkeypatch.setattr(library, "get", lambda n: n)
    monkeypatch.setattr(library, "leak_key", lambda a: f"k_{a}")
    monkeypatch.setattr(library, "idea_of", lambda n: n)
    monkeypatch.setattr(library, "_leak_one", _fake_check)
    monkeypatch.setenv("VEYRA_EVAL_SLOTS", "2")
    monkeypatch.delenv("VEYRA_SKIP_LEAK_CHECK", raising=False)
    keep, held = library.leak_gate(names)
    assert keep == [n for n in names if n != "a7"]
    assert held == [("a7", "leak check: future: score moved")]
    kept = pl.read_parquet(tmp_path / "leak.parquet")
    assert set(kept["alpha"]) == set(names) - {"a7"}
    res = dict(kept.select("alpha", "result").iter_rows())
    assert res["a8"].startswith("error: worker: ")  # a dead check does not stop the run
    asked = []
    monkeypatch.setattr(leak, "check_alpha", lambda a: asked.append(a) or [])
    library.leak_gate(["a1", "a8", "a9"])
    assert asked == ["a8", "a9"]  # an error is checked again next run
    res = kept.with_columns(pl.lit("2026-12-24T21:00:00+00:00").alias("checked"))
    res.write_parquet(tmp_path / "leak.parquet")
    asked.clear()
    library.leak_gate(["a1", "a8", "a9"], "2026-12-24T20:00")
    assert asked == []  # but not by a run that goes on


def _fake_check(n):
    if n == "a8":
        os._exit(1)
    bad = {"a7": ["future: score moved"], "a9": ["error: X"]}
    return bad.get(n, []), None, 0.1
