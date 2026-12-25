"""The library-wide look-ahead check: which alphas, which are due, what the report shows."""

from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest

from veyra.research import evaluate, library, real_leak
from veyra.research import real_leak_run as Q
from veyra.research.alphas.base import Alpha


def _one(p, c):
    return p.close


def _helper(p):
    return p.volume


def _two(p, c):
    return _helper(p) + _one(p, c)


def _alpha(name, fn, idea="X1"):
    return Alpha(name, "test", idea, name, fn)


@pytest.fixture
def lib(monkeypatch, tmp_path):
    a = [_alpha("a", _one), _alpha("a__two", _two), _alpha("a__same", _one),
         _alpha("b", _one, "X2")]  # fmt: skip
    reg = {x.name: x for x in a}
    monkeypatch.setattr(Q, "REGISTRY", reg)
    monkeypatch.setattr(Q, "get", reg.__getitem__)
    monkeypatch.setattr(library, "get", reg.__getitem__)
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", tmp_path)
    monkeypatch.setattr(evaluate, "current_panel", lambda: "panel")
    monkeypatch.setattr(evaluate, "_ours", lambda m: m == __name__)
    return reg


def test_the_alpha_made_of_the_most_parts_comes_first(lib):
    first, second = Q.choose()
    assert first == ["a__two", "b"]  # calls a helper more
    assert second == []  # the others add nothing to it


def test_a_second_alpha_is_taken_when_it_reads_something_else(lib):
    other = lambda p, c, kind="short_interest": p.ret  # noqa: E731
    lib["a__si"] = _alpha("a__si", other)
    first, second = Q.choose()
    assert first[0] == "a__two" and second == ["a__si"]


@pytest.fixture
def pool(monkeypatch):
    """The pool in this process; ``say[name]`` is the result of an alpha."""
    say, ran = {}, []

    class Pool:
        def __init__(self, names, call, args, workers, take, *a, **kw):
            self.names, self.take = names, take

        def run(self):
            for n in self.names:
                ran.append(n)
                kind = say.get(n, Q.PASS)
                row = {"alpha": n, "idea": library.idea_of(n), "kind": kind, "message": kind,
                       "cuts": ["2016-02-01"], "read": [], "compared": 5, "seconds": 1.0,
                       "gb": 1.0}  # fmt: skip
                self.take(n, None if kind == "died" else row, "worker: died")

    monkeypatch.setattr(library, "_Pool", Pool)
    return say, ran


def test_only_what_has_no_result_for_its_code_is_checked(lib, pool):
    say, ran = pool
    say["b"] = "died"
    assert Q.run() == 2 and ran == ["a__two", "b"]
    assert Q.run() == 0
    assert dict(Q.table().select("alpha", "kind").iter_rows()) == {"a__two": "pass", "b": "error"}
    assert Q.run(again=("error",)) == 1 and ran[-1] == "b"
    lib["a__two"] = _alpha("a__two", lambda p, c: _helper(p) + _one(p, c) * 2)
    assert Q.current()["alpha"].to_list() == ["b"]
    assert Q.run(["a__two"]) == 1
    assert Q.table().height == 2 and pl.read_parquet(Q.path()).height == 4


def test_the_report_shows_what_failed(lib, pool):
    pool[0]["b"] = real_leak.LOOK_AHEAD
    assert Q.report_lines(lib) == []
    Q.run()
    text = "\n".join(Q.report_lines(lib))
    assert "2 alphas of 2 of the 2 ideas" in text and "1 gave the same scores" in text
    assert "| b | X2 | look-ahead |" in text and "| a__two" not in text


@pytest.mark.parametrize(
    ("plain", "kind"), [([], Q.FUTURE_MEMBERS), (["leak"], real_leak.LOOK_AHEAD)]
)
def test_a_change_from_later_members_alone_has_its_own_name(monkeypatch, lib, plain, kind):
    calls = []

    def check(a, p, ctx, *, raw, future_members, info=None, cuts=None, new_year=None):
        calls.append((future_members, cuts))
        if info is not None:
            info.update(cuts=["2016-02-01"], read={"t": 1}, compared=3)
        out = ["leak"] if future_members else plain
        return [real_leak.Problem(m, real_leak.LOOK_AHEAD) for m in out]

    monkeypatch.setattr(real_leak, "check", check)
    p = SimpleNamespace(close=np.ones((2, 2)))
    row = Q.check(lib["b"], p, SimpleNamespace())
    assert row["kind"] == kind and row["read"] == ["t"]
    assert calls == [(True, None), (False, [np.datetime64("2016-02-01")])]


def test_an_alpha_waits_for_memory(monkeypatch, lib):
    free, slept = iter([1.0, Q.WAIT_GB - 0.1, Q.WAIT_GB + 1]), []
    monkeypatch.setattr(library, "free_gb", lambda: next(free))
    monkeypatch.setattr(library, "_same_source", lambda: None)
    monkeypatch.setattr(Q.time, "sleep", slept.append)
    monkeypatch.setattr(Q, "_setup", lambda: (None, None))
    monkeypatch.setattr(Q, "check", lambda a, p, ctx: {"alpha": a.name})
    row, err, _ = Q._one("b")
    assert row == {"alpha": "b"} and err is None and len(slept) == 2
