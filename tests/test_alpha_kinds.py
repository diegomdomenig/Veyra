"""The two kinds of daily alphas in ``alphas.base``: closing auction and opening auction."""

import numpy as np
import pytest

from veyra.lab.worker import LabCtx
from veyra.research import leak, ops
from veyra.research.alphas import base


@pytest.fixture
def registry(monkeypatch):
    monkeypatch.setattr(base, "REGISTRY", {})
    return base.REGISTRY


def made(cls=base.Ctx):
    p, snap, fund = leak.synthetic(T=60, N=12)
    last = np.where(np.arange(12) % 3 == 0, np.nan, ops.delay(p.close, 1) * 1.01)
    last = last.astype(np.float32)
    r = last / ops.delay(p.close, 1) - 1
    snap |= {"last_0925": last, "r_0925": r, "logp_0925": ops.delay(p.logp, 1) + np.log1p(r)}
    return p, cls(p, fund=fund, snapshot=snap)


def test_alpha_has_a_kind_and_both_makes_two(registry):
    @base.alpha("lab_a", "PX", "-", "x")
    @base.alpha("lab_b", "PX", "-", "x", at="open")
    @base.alpha("lab_c", "PX", "-", "x", at="both", neutral="market")
    def f(p, ctx):
        return p.ret

    assert {k: a.at for k, a in registry.items()} == {
        "lab_a": "close", "lab_b": "open", "lab_c": "close", "lab_c__open": "open"}  # fmt: skip
    assert registry["lab_c__open"].fn is f
    assert registry["lab_c__open"].neutral == "market"
    with pytest.raises(ValueError, match="unknown kind"):
        base.alpha("lab_d", "PX", "-", "x", at="noon")
    with pytest.raises(ValueError, match="lab_c__open registered twice"):
        base.alpha("lab_c__open", "PX", "-", "x")(f)


@pytest.mark.parametrize("cls", [base.Ctx, LabCtx])
def test_view_shares_everything_but_the_kind(cls):
    _, ctx = made(cls)
    lr = ctx.lr
    o = ctx.view("open")
    assert (ctx.at, o.at) == ("close", "open")
    assert isinstance(o, cls) and type(ctx.view("open")) is type(o)
    assert o.p is ctx.p and o.lr is lr and o.vol63 is ctx.vol63
    assert o.view("open") is o and type(o.view("close")) is cls and o.view("close").lr is lr
    ctx._cache = {}  # also what is replaced later
    assert o._cache is ctx._cache
    with pytest.raises(ValueError):
        ctx.view("both")


def test_open_kind_has_no_1530():
    _, ctx = made()
    assert np.isfinite(ctx.mcap_1530).any()  # in the shared cache now
    o = ctx.view("open")
    for name in ("r_1530", "last_1530", "q_1530", "logp_1530", "r_id_1530", "mcap_1530"):
        with pytest.raises(base.TooEarly, match=f"{name}.*09:25"):
            getattr(o, name)
    with pytest.raises(base.TooEarly):
        o.snap("volume_1530")
    with pytest.raises(KeyError, match="last_0925"):
        o.snap("nothing")
    assert ctx.snap("last_0925") is o.snap("last_0925")
    del ctx._snapshot["volume_0925"]  # not given: no trades
    assert np.isnan(o.snap("volume_0925")).all()


def test_now():
    p, ctx = made()
    o = ctx.view("open")
    assert ctx.r_now is ctx.r_1530 and ctx.logp_now is ctx.logp_1530
    assert ctx.mcap_now is ctx.mcap_1530 and ctx.by_now(p.ret) is p.ret
    quiet = np.arange(12) % 3 == 0
    np.testing.assert_array_equal(o.r_now[1:, quiet], 0.0)
    np.testing.assert_allclose(o.r_now[1:, ~quiet], 0.01, rtol=1e-4)
    np.testing.assert_array_equal(o.logp_now[1:, quiet], p.logp[:-1, quiet])
    cap = ctx.fund("mcap")
    np.testing.assert_allclose(o.mcap_now[1:, quiet], cap[:-1, quiet])
    np.testing.assert_allclose(o.mcap_now[1:, ~quiet], cap[:-1, ~quiet] * 1.01, rtol=1e-5)
    np.testing.assert_array_equal(o.by_now(cap)[1:], cap[:-1])


def test_an_idea_s_own_arrays_are_kept_by_kind():
    _, ctx = made()

    def own(c):
        return c.get("mine", lambda: np.asarray(c.r_now) * 2)

    a, b = own(ctx), own(ctx.view("open"))
    assert own(ctx) is a and own(ctx.view("open")) is b
    assert not np.array_equal(a, b, equal_nan=True)
    assert {"mine", "open__mine"} <= ctx.cached_keys()
    ctx.view("open").evict(set())
    assert not {"mine", "open__mine"} & ctx.cached_keys()
