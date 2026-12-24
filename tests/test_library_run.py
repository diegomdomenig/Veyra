"""The parallel run of the library: the fast engine's stored scores, the worker threads that
survive a dead process or little memory, and going on after a stop."""

from __future__ import annotations

import os
from datetime import UTC, datetime
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest
from test_fast_eval import _same, _score, setup  # noqa: F401 - a fixture

from veyra.research import evaluate, fast_eval, library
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


def _fake(n, window, v, two_way, give):
    if n == "b__dies":
        os._exit(1)
    if n == "c__bad":
        return None, "ValueError: bad", 0.1
    return SimpleNamespace(name=n, pid=os.getpid()), None, 99.0 if n == "a__big" else 0.1


@pytest.fixture
def pool(monkeypatch):
    monkeypatch.setattr(library, "idea_of", lambda n: n.split("__")[0])
    monkeypatch.setattr(library, "get", lambda n: n)
    monkeypatch.setattr(library, "variant", lambda a, v: a)
    monkeypatch.setattr(library, "_attach", lambda ev, a: ev)
    monkeypatch.setattr(library, "_work_one", _fake)
    return lambda names, workers: library._Pool(names, "ex", workers, None, None, True)


def test_a_dead_worker_takes_only_its_alpha(pool):
    names = ["a__big", "a__2", "b__1", "b__dies", "b__3", "c__bad", "c__2"]
    out, failed = pool(names, 2).run()
    assert sorted(e.name for e in out) == ["a__2", "a__big", "b__1", "b__3", "c__2"]
    why = dict(failed)
    assert set(why) == {"b__dies", "c__bad"}
    assert why["b__dies"].startswith("worker: ") and why["c__bad"] == "ValueError: bad"
    pids = {e.name: e.pid for e in out}
    assert pids["a__big"] != pids["a__2"]  # a worker that grew too large was replaced


def test_little_memory_stops_all_workers_but_one(pool, monkeypatch):
    monkeypatch.setattr(library, "free_gb", lambda: 0.5)
    names = [f"i{k}__{j}" for k in range(4) for j in range(3)]
    out, failed = pool(names, 3).run()
    assert sorted(e.name for e in out) == names and not failed
    assert len({e.pid for e in out}) == 1


def test_since_leaves_out_what_was_evaluated_after_it(monkeypatch, tmp_path):
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", tmp_path)
    assert library._not_since(["a"], "ex", None, "2026-12-24T20:00") == ["a"]
    at = lambda h: datetime(2026, 12, 24, h, tzinfo=UTC).isoformat(timespec="seconds")  # noqa: E731
    pl.DataFrame({"alpha": ["a", "b", "b", "c.plain"], "created": [at(19), at(19), at(21), at(21)]}
                 ).write_parquet(tmp_path / "summary_ex.parquet")  # fmt: skip
    assert library._not_since(["a", "b", "c"], "ex", None, "2026-12-24T20:00") == ["a", "c"]
    assert library._not_since(["a", "c"], "ex", "plain", "2026-12-24T20:00") == ["a"]


def test_many_leak_checks_run_in_parallel_and_are_kept(monkeypatch, tmp_path):
    names = [f"a{i}" for i in range(40)]
    monkeypatch.setattr(library, "leak_checks_path", lambda: tmp_path / "leak.parquet")
    monkeypatch.setattr(library, "get", lambda n: n)
    monkeypatch.setattr(library, "leak_key", lambda a: f"k_{a}")
    monkeypatch.setattr(library, "_leak_checks", _fake_checks)
    monkeypatch.setenv("VEYRA_EVAL_SLOTS", "2")
    monkeypatch.delenv("VEYRA_SKIP_LEAK_CHECK", raising=False)
    keep, held = library.leak_gate(names)
    assert keep == [n for n in names if n != "a7"]
    assert held == [("a7", "leak check: future: score moved")]
    kept = pl.read_parquet(tmp_path / "leak.parquet")
    assert set(kept["alpha"]) == set(names) - {"a7", "a9"}  # an error is checked again next run


def _fake_checks(names):
    bad = {"a7": ["future: score moved"], "a9": ["error: X"]}
    return [(n, bad.get(n, [])) for n in names]
