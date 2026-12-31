"""``fast_eval`` gives the numbers of ``evaluate``: every field of the ``Evaluation``, for each
kind of alpha, on data with gaps, ties, empty sessions, changing members and one-name industries."""

from __future__ import annotations

from datetime import date

import numpy as np
import pytest
from test_alpha_harness import _fund, _panel

from veyra.research import costs, evaluate, ops, risk, views
from veyra.research.alphas import Alpha, Ctx

fast_eval = pytest.importorskip("veyra.research.fast_eval")


@pytest.fixture(scope="module")
def setup():
    mp = pytest.MonkeyPatch()
    mp.setitem(evaluate.WINDOWS, "is", (date(2011, 8, 1), date(2012, 5, 31)))
    mp.setattr(views, "log_view", lambda *a, **k: None)
    p = _panel(T=430, N=150)
    rng = np.random.default_rng(5)
    for f in ("ret", "dv"):
        setattr(p, f, getattr(p, f).astype(np.float32))
    # the size style must differ between names, else every session goes to ``lstsq``
    p.dv = np.exp(rng.normal(18, 1, (1, p.N)) + rng.normal(0, 0.2, p.dv.shape)).astype(np.float32)
    p.ret[rng.random(p.ret.shape) < 0.01] = np.nan
    p.ret[rng.random(p.ret.shape) < 0.001] = 0.6  # beyond the clip of the attribution
    gone = np.cumsum(rng.random(p.ret.shape) < 0.01, axis=0) % 2 == 1  # members come and go
    p.member &= ~gone
    p.primary = p.member.copy()
    p.sic2 = np.where(rng.random(p.N) < 0.05, 90 + np.arange(p.N) % 9, p.sic2).astype(np.int16)
    ctx = Ctx(p, start_row=60, fund=_fund(p))
    cm = {k: v.astype(np.float32) for k, v in costs.model(p).items()}
    yield p, ctx, cm, fast_eval.Engine(p, ctx, cm, "is")
    mp.undo()


def _score(kind: str, p, seed: int = 0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    x = rng.normal(size=p.ret.shape) + 5 * np.nan_to_num(np.vstack([p.ret[1:], p.ret[:1]]))
    if kind == "ties":
        x = np.round(x)
        x[rng.random(x.shape) < 0.3] = -0.0
    if kind == "sparse":
        x[rng.random(x.shape) < 0.93] = 0.0
    if kind == "gaps":  # names and whole sessions without a score
        x[rng.random(x.shape) < 0.5] = np.nan
        x[300:304] = np.nan
        x[310, 8:] = np.nan  # too few names for the style regression
        x[320] = 1.0
        x[330] = 0.0
    if kind == "double":
        return x
    return x.astype(np.float32)


def _same(a, b, path: str = "") -> None:
    assert type(a) is type(b) or isinstance(a, (int, float)), path
    if isinstance(a, dict):
        assert list(a) == list(b), path
        for k in a:
            _same(a[k], b[k], f"{path}.{k}")
    elif isinstance(a, (list, tuple)):
        assert len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b, strict=True)):
            _same(x, y, f"{path}[{i}]")
    elif isinstance(a, float):
        assert b == pytest.approx(a, abs=2e-6, rel=2e-6, nan_ok=True), path
    else:
        assert a == b, path


def test_a_session_fitted_exactly_gives_no_view(setup):
    """No more names than industries and styles take up: the residuals are rounding noise."""
    p, ctx, _, eng = setup
    k = len(risk.NEUTRAL_STYLES)
    x = np.zeros(p.ret.shape, dtype=np.float32)
    want = {}
    for t, extra in ((200, k), (201, k + 1)):  # names beyond one per industry
        uni = np.flatnonzero(ctx.univ[t])
        g = risk.by_rows(ctx, "sic")[t, uni]
        firsts = np.unique(g, return_index=True)[1]
        rest = np.setdiff1d(np.arange(len(uni)), firsts)[:extra]
        pick = uni[np.concatenate([firsts, rest])]
        assert len(pick) >= k + 10
        x[t, pick] = np.random.default_rng(t).normal(size=len(pick))
        want[t] = extra > k
    y = eng.lay.gather(x[eng.all])
    new = eng.lay.scatter(eng.neutral(y, "industry+style", eng.all, gated=True))
    old = evaluate.neutralise_gated(x, ctx, "industry+style")
    for t, view in want.items():
        assert np.isfinite(new[t]).any() == view and np.isfinite(old[t]).any() == view
    np.testing.assert_allclose(new[201], old[201], atol=1e-6)


def test_equal_scores_have_no_zscore(setup):
    """Values that differ by rounding only have no dispersion (as in ``ops.cs_zscore``)."""
    p, ctx, _, eng = setup
    x = np.full(p.ret.shape, 0.1) + 1e-17
    x[:, ::2] = np.nextafter(0.1, 1)
    assert not np.isfinite(eng.transformed(x, "z")).any()
    assert not np.isfinite(evaluate.transformed(x, ctx, "z")).any()
    x = 0.1 + 1e-9 * np.random.default_rng(0).normal(size=x.shape)
    assert np.isfinite(eng.transformed(x, "z")).any()


def test_equal_scores_in_an_industry_leave_exactly_zero(setup):
    p, ctx, _, eng = setup
    g = risk.by_rows(ctx, "sic").astype(np.int64)
    x = (np.sin(g * 1.7) / 3).astype(np.float32)  # one odd number per industry
    x[:, ::7] += np.random.default_rng(1).normal(size=x[:, ::7].shape).astype(np.float32)
    x[250] = (np.sin(g[250] * 1.7) / 3).astype(np.float32)
    y = eng.lay.gather(x[eng.all])
    for neutral in ("industry", "industry+style"):
        new = eng.lay.scatter(eng.neutral(y, neutral, eng.all))
        old = evaluate.neutralise(x, ctx, neutral)[eng.all]
        np.testing.assert_array_equal(new == 0, old == 0)
        assert (new[250][np.isfinite(new[250])] == 0).all()


KINDS = [
    ("plain", "industry", {}), ("plain", "market", {}), ("ties", "industry+style", {}),
    ("gaps", "industry+style", {}), ("gaps", "industry", {"transform": "z"}),
    ("sparse", "industry+style", {"transform": "z"}), ("sparse", "market+style", {"gated": True}),
    ("gaps", "industry+style", {"gated": True, "scale": "vol"}),
    ("double", "industry+style", {"scale": "vol"}), ("double", "market", {"transform": "z"}),
    ("gaps", "market+style:barra", {}), ("plain", "industry", {"style_thesis": True}),
]  # fmt: skip


@pytest.mark.parametrize(("kind", "neutral", "more"), KINDS)
@pytest.mark.filterwarnings("ignore::RuntimeWarning")
def test_same_evaluation(setup, kind, neutral, more):
    p, ctx, cm, engine = setup
    raw = _score(kind, p)
    a = Alpha("toy", "T", "-", "toy", lambda p, c: raw, neutral=neutral, **more)
    old = evaluate.evaluate(a, p, ctx, "is", cost_model=cm, raw=raw, two_way=True)
    new = engine.evaluate(a, raw, two_way=True)
    x = evaluate.prepare(raw, ctx, evaluate.neutral_pair(a)[0], a.transform, None, a.gated)
    got = engine.lay.scatter(engine.x)
    np.testing.assert_allclose(got, x[: len(got)], atol=2e-6)
    for v, e in evaluate.versions(old).items():
        n = evaluate.versions(new)[v]
        for part in ("summary", "by_halflife", "decay", "by_year", "by_size", "attribution"):
            _same(getattr(e, part), getattr(n, part), f"{v}.{part}")
        assert n.pnl.columns == e.pnl.columns
        for c in e.pnl.columns[1:]:
            np.testing.assert_allclose(n.pnl[c], e.pnl[c], atol=1e-8, err_msg=f"{v} {c}")
        assert (n.window, n.start, n.end, n.alpha) == (e.window, e.start, e.end, e.alpha)


def test_dependent_styles_go_to_lstsq(setup):
    """Two copies of one style: the normal equations are singular, the residual is not."""
    p, ctx, _, engine = setup
    rows = engine.bt
    t = engine.transformed(_score("plain", p))
    X = engine.styles(("beta", "vol", "size"))
    engine._styles[("beta", "beta")] = np.concatenate([X[:, :1], X[:, :1]], axis=1)
    real = evaluate.parse_neutral
    try:
        evaluate.parse_neutral = lambda n: ("industry", ("beta", "beta"))
        two = engine.neutral(t[rows], "twice", rows)
    finally:
        evaluate.parse_neutral = real
        del engine._styles[("beta", "beta")]
    one = engine.neutral(t[rows], "industry+style:beta", rows)
    np.testing.assert_allclose(two, one, atol=1e-5)


def test_order_and_ranks():
    x = np.array([[3, -0.0, np.nan, 0.0, -2, np.inf, 3, -1e-30]], dtype=np.float32)
    m = np.isfinite(x)
    for a in (x, x.astype(np.float64)):
        o = fast_eval.order_rows(a, m)
        assert list(a[0, o[0, :6]]) == sorted(a[0, m[0]])
        out = np.empty(a.shape, dtype=np.float32)
        fast_eval.K.rank_rows(o, a, m, out)
        np.testing.assert_array_equal(out, ops.cs_rank(np.where(m, x, np.nan)))


def test_styles_known_at_the_decision(setup):
    """The exposures are those of ``ctx.style_lag`` sessions before, as in ``evaluate``."""
    _, ctx, _, engine = setup
    X = engine.styles(("beta",))[engine.rows][:, 0]
    want = engine.lay_w.gather(risk.exposure(ctx, "beta", ctx.style_lag)[engine.rows], 0)
    np.testing.assert_array_equal(X, want)
