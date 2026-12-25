"""Alphas whose cached arrays the context drops between two ``get`` calls (``Ctx.max_bytes``)
still get every array, and the right one."""

import numpy as np
import pytest
from test_alpha_harness import _panel

from veyra.research.alphas import Ctx
from veyra.research.alphas.r2 import fu_changes as FC
from veyra.research.alphas.r2 import fu_levels as FL
from veyra.research.alphas.r2 import px_stat_arb as SA


@pytest.fixture
def world():
    p = _panel(T=60, N=12)
    c = Ctx(p, fund={})
    c.max_bytes = 1  # nothing stays but the array just asked for
    return p, c


def _lay(p, *a):
    """Stand-in for the ``_fcN_lay`` functions: values that name what was asked for."""
    k = sum(map(ord, "".join(a)))
    return np.full(p.ret.shape, k, np.float32), np.full(p.ret.shape, 7, np.float32)


@pytest.mark.parametrize("laid,lay,args", [
    ("_laid", "_lay", ("fr", "q")), ("_fc3_laid", "_fc3_lay", ("q",)),
    ("_fc8_laid", "_fc8_lay", ("line", "q")), ("_fc10_laid", "_fc10_lay", ("q",)),
    ("_fc22_laid", "_fc22_lay", ("ev", "q")),
])  # fmt: skip
def test_values_and_ages(world, monkeypatch, laid, lay, args):
    p, c = world
    monkeypatch.setattr(FC, lay, _lay)
    for a in (args, args[:-1] + ("other",), args):
        c.get("another", lambda: p.ret + 1)  # (drops what was there)
        v, age = getattr(FC, laid)(p, c, *a)
        np.testing.assert_array_equal(v, _lay(p, *a)[0])
        np.testing.assert_array_equal(age, np.float32(7))


def test_seeded_values_and_ages_come_first(world, monkeypatch):
    p, c = world
    c.max_bytes = None
    monkeypatch.setattr(FC, "_fc3_lay", _lay)
    c._cache["r2fc3_v_q"], c._cache["r2fc3_age_q"] = p.ret, p.ret + 1
    v, age = FC._fc3_laid(p, c, "q")
    assert v is c._cache["r2fc3_v_q"] and age is c._cache["r2fc3_age_q"]
    assert FC._fc3_v(p, c, "q") is v
    FC._fc3_laid(p, c, "z")
    monkeypatch.setattr(FC, "_fc3_lay", None)  # taken from the pair
    np.testing.assert_array_equal(FC._fc3_v(p, c, "z"), _lay(p, "z")[0])


@pytest.mark.parametrize("n", [33, 34, 35, 63])
def test_a_value_per_column_and_one_age(world, monkeypatch, n):
    p, c = world
    monkeypatch.setattr(FC, f"_fc{n}_lay", _lay)
    for q in ("e", "f", "e"):
        np.testing.assert_array_equal(getattr(FC, f"_fc{n}_v")(p, c, q), _lay(p, q)[0])
        if n != 63:
            np.testing.assert_array_equal(getattr(FC, f"_fc{n}_age")(p, c), np.float32(7))


def test_the_mixes_of_fc34(world, monkeypatch):
    p, c = world
    monkeypatch.setattr(FC, "_fc34_lay", _lay)
    k = {q: float(sum(map(ord, q))) for q in (*FC._FC34_BS, "cfo", "inv", "rec")}
    want = {"H": (k["cfo"] + np.mean([k[q] for q in FC._FC34_BS])) / 2,
            "W": np.mean([k["cfo"], k["inv"], k["rec"]])}  # fmt: skip
    for y in ("H", "W"):
        np.testing.assert_allclose(FC._fc34_v(p, c, y), want[y], rtol=1e-6)


def test_peers_of_fc82(world, monkeypatch):
    p, c = world
    monkeypatch.setattr(FC, "_fc82_N_of", lambda p, c, fr, how: _lay(p, fr, how))
    for a in (("revenue", "mean"), ("eps", "news"), ("revenue", "mean")):
        N, n = FC._fc82_N(p, c, *a)
        np.testing.assert_array_equal(N, _lay(p, *a)[0])
        np.testing.assert_array_equal(n, np.float32(7))


def test_the_composite_of_fq66(world, monkeypatch):
    p, c = world
    calls = []
    monkeypatch.setattr(FL, "_fq66_comp", lambda p, c, k: _lay(p, k)[0])
    monkeypatch.setattr(FL, "_fq66_rank_of", lambda x, c, how: (calls.append(1), x)[1])
    monkeypatch.setattr(FL, "_fq66_mean", lambda rs: sum(rs))
    want = sum(_lay(p, k)[0] for k in FL._FQ66_COMPS)
    FL._fq66_rank(p, c, FL._FQ66_COMPS[0])  # one is there already
    np.testing.assert_array_equal(FL._fq66_composite(p, c), want)
    assert len(calls) == len(FL._FQ66_COMPS)


def test_some_there_some_built(world):
    """``px_stat_arb._taken``: the build may drop the arrays that were there."""
    p, c = world

    def build(keys):
        c.get("large", lambda: p.ret + 9)
        assert not any(k.startswith("t_") for k in c._cache)  # (dropped)
        return {k: _lay(p, k)[0] for k in keys}

    c._cache["t_a"] = _lay(p, "a")[0]
    out = SA._taken(c, "t_", ("a", "b"), build)
    assert list(out) == ["a", "b"]
    for k in "ab":
        np.testing.assert_array_equal(out[k], _lay(p, k)[0])
