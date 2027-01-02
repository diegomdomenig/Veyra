"""Factor models and company figures for ideas (``research.factors``, ``research.figures``)."""

from dataclasses import replace
from datetime import date

import numpy as np
import pytest

from veyra.research import factors, figures, leak, ops, panel, real_leak
from veyra.research.alphas.base import Alpha, Ctx


@pytest.fixture(scope="module")
def made():
    p, snap, fund = leak.synthetic(T=420, N=120, seed=3)
    p = replace(p, primary=p.primary.copy(), suspect=p.suspect.copy())
    p.primary[:, ::7] = False  # some stocks are outside the universe
    p.suspect[300, 5] = True
    return p, Ctx(p, fund=fund, snapshot=snap)


def _by_hand(y, X, est, g, w):
    """One day's weighted regression with a dummy per industry, by numpy."""
    D = (g[:, None] == np.unique(g[est])[None, :]).astype(float)
    A = np.hstack([X, D])
    root = np.sqrt(w[est])[:, None]
    b = np.linalg.lstsq(A[est] * root, np.clip(y[est], -0.5, 0.5) * root[:, 0], rcond=None)[0]
    return b[: X.shape[1]], y - A @ b


@pytest.mark.parametrize("weights", ["sqrtcap", "equal"])
def test_the_regression_is_weighted_least_squares_with_industries(made, weights):
    p, c = made
    m = factors.model(c, ["beta", "size", "mom"], own={"mine": ops.delay(p.logp, 3)}, weights=weights)
    w = np.ones(p.ret.shape) if weights == "equal" else np.asarray(m._weight, float)
    for t in (300, 419):
        X = np.stack([x[t] for x in m._X], axis=1).astype(float)
        est = p.primary[t] & ~p.suspect[t]
        b, e = _by_hand(p.ret[t], X, est, np.asarray(c.sic[t]), w[t])
        np.testing.assert_allclose(m.day_returns[t, 1:], b, atol=1e-9)
        ok = ~p.suspect[t]
        np.testing.assert_allclose(m.day_resid[t, ok], e[ok], atol=1e-7)  # also outside the universe
        assert np.isnan(m.day_resid[t, ~ok]).all()
        # what the parts say together is the return
        whole = m.predict(m.day_returns, m.day_industry)[t] + m.day_resid[t]
        np.testing.assert_allclose(whole[ok], p.ret[t, ok], atol=1e-6)
        assert 0 < m.day_r2[t] < 1
    assert m.names == ("market", "beta", "size", "mom", "mine")
    assert np.isnan(m.day_resid[: factors.START]).all()


def test_a_small_industry_has_no_factor_and_takes_no_part():
    n = 40
    rng = np.random.default_rng(0)
    y, x = rng.normal(size=(1, n)), rng.normal(size=(1, n)).astype(np.float32)
    g = np.zeros((1, n), np.int64)
    g[0, :3], g[0, 3:20] = 7, 1  # three stocks are an industry of their own
    est = np.ones((1, n), bool)
    fit = factors._regress(y, [x], est, g, None, first=0)
    est[0, :3] = False
    other = factors._regress(y, [x], est, g, None, first=0)
    np.testing.assert_allclose(fit.resid, other.resid, rtol=1e-6)
    assert fit.industry[0, 7] == 0 and np.abs(fit.resid[0, :3]).min() > 1e-3
    twice = factors._regress(y, [x, x], est, g, None, first=0)  # the same exposure twice: one counts
    np.testing.assert_allclose(twice.resid, other.resid, rtol=1e-5)


def test_an_exposure_is_standardised_over_the_universe_and_ends_yesterday(made):
    p, c = made
    x = factors.exposure(c, "mom")
    u = p.primary[400]
    assert abs(x[400, u].mean()) < 1e-6 and abs(x[400, u].std() - 1) < 0.05
    raw = ops.ts_sum(c.lr, 231, 150)[400 - 22]
    assert np.corrcoef(x[400], raw)[0, 1] > 0.99
    assert np.isfinite(x[400, ~u]).all()  # stocks outside have one too
    beta, size, own = (factors.exposure(c, k)[400, u] for k in ("beta", "size", "resvol"))
    assert abs(np.corrcoef(own, beta)[0, 1]) < 1e-3 and abs(np.corrcoef(own, size)[0, 1]) < 1e-3


def test_one_impossible_value_does_not_flatten_an_exposure(made):
    p, c = made
    x = np.random.default_rng(4).normal(size=p.ret.shape).astype(np.float32)
    bad = x.copy()
    i = np.flatnonzero(p.primary[300])[3]
    bad[300, i] = 1e9  # a ratio over assets of 10 dollars
    a, b = factors.standardize(c, x)[300], factors.standardize(c, bad)[300]
    rest = p.primary[300].copy()
    rest[i] = False
    assert b[i] == factors.CLIP
    assert np.abs(a - b)[rest].max() < 0.5  # (at 6 deviations it still counts a little among 100)
    mark = np.zeros_like(x)  # a mark of a few stocks stays one
    mark[:, np.flatnonzero(p.primary[300])[:2]] = 1
    assert len(set(factors.standardize(c, mark)[300][rest])) == 2
    few = np.where(mark == 1, x, np.nan)  # values of two stocks are no exposure
    assert (factors.standardize(c, few)[300][rest] == 0).all()


@pytest.mark.parametrize("at", ["close", "open"])
def test_residual_adds_todays_part_to_whole_days(made, at):
    p, c = made
    c = c.view(at)
    m = factors.model(c, ["beta"], industry="none", weights="equal")
    t = 410
    want = m.day_resid[t - 4 : t].sum(axis=0) + m.resid_now[t]
    np.testing.assert_allclose(m.residual(5)[t], want, rtol=1e-4, atol=1e-7)
    np.testing.assert_allclose(m.residual(5, skip=1)[t], m.day_resid[t - 4 : t].sum(axis=0), rtol=1e-4, atol=1e-7)
    np.testing.assert_allclose(m.residual(63, skip=21)[t], m.day_resid[t - 62 : t - 20].sum(axis=0), rtol=1e-3,
                               atol=1e-6)  # fmt: skip
    if at == "open":  # a stock that has not traded yet has no residual of today
        quiet = np.isnan(c.snap("r_0925")[t])
        assert quiet.any() and (m.resid_now[t, quiet] == 0).all() and (m.resid_now[t, ~quiet] != 0).all()


def test_pca_finds_the_factors_and_explains_later_days_with_old_loadings():
    p, snap, fund = leak.synthetic(T=420, N=120, seed=5)
    rng = np.random.default_rng(1)
    f, b = rng.normal(0, 0.02, (420, 2)), rng.normal(1, 1, (2, 120))
    p = replace(p, ret=f @ b + rng.normal(0, 0.002, p.ret.shape))
    m = factors.pca(Ctx(p, fund=fund, snapshot=snap), k=2, window=100)
    assert np.nanmean(m.day_r2[300:]) > 0.95
    assert np.nanstd(m.day_resid[300:]) < 0.004
    late = replace(p, ret=p.ret.copy())
    late.ret[345:] = 0.01 * rng.normal(size=late.ret[345:].shape)  # refits are on 252, 273, ... 336, 357
    n = factors.pca(Ctx(late, fund=fund, snapshot=snap), k=2, window=100)
    np.testing.assert_array_equal(m.day_resid[:345], n.day_resid[:345])
    np.testing.assert_array_equal(m._X(350, 351), n._X(350, 351))
    assert not np.array_equal(m._X(360, 361), n._X(360, 361))


def test_betas_and_a_model_of_series(made):
    p, c = made
    S = np.random.default_rng(2).normal(0, 0.01, (p.T, 2))
    S[350] = np.nan
    b = factors.betas(c, S, 120)
    t, i = 400, 11
    rows = np.setdiff1d(np.arange(t - 120, t), [350])
    A = np.column_stack([np.ones(len(rows)), S[rows]])
    want = np.linalg.lstsq(A, p.ret[rows, i], rcond=None)[0][1:]
    np.testing.assert_allclose(b[:, t, i], want, rtol=1e-5)
    m = factors.timeseries(c, S, S / 2, 120)
    np.testing.assert_allclose(m.day_resid[t, i], p.ret[t, i] - S[t] @ want, atol=1e-7)
    np.testing.assert_allclose(m.resid_now[t, i], c.r_now[t, i] - S[t] / 2 @ want, atol=1e-7)
    assert np.isnan(m.day_resid[350]).all()


def test_s_score_against_plain_regressions():
    rng = np.random.default_rng(4)
    x = np.zeros((300, 3))
    for t in range(1, 300):
        x[t] = 0.8 * x[t - 1] + rng.normal(0, 0.01, 3)
    day, now = np.diff(x, axis=0, prepend=0), rng.normal(0, 0.01, x.shape)
    day[:, 2] = 0.01  # never returns
    s, life = factors.s_score(day, now, 60)
    t, i = 250, 1
    path = np.concatenate([[0], np.cumsum(day[t - 60 : t, i])])
    b, a = np.polyfit(path[:-1], path[1:], 1)
    sd = np.sqrt(np.sum((path[1:] - a - b * path[:-1]) ** 2) / 58 / (1 - b * b))
    assert s[t, i] == pytest.approx((path[-1] + now[t, i] - a / (1 - b)) / sd, rel=1e-4)
    assert life[t, i] == pytest.approx(np.log(0.5) / np.log(b), rel=1e-4)
    assert np.isnan(s[:, 2]).all() and np.isnan(s[:60]).all()


def test_risk_and_covariance_end_yesterday(made):
    p, c = made
    m = factors.model(c, ["beta", "size"], industry="none")
    r, v = m.specific_risk(21), m.covariance(63)
    e, a = m.day_resid[factors.START : 400].astype(float), 0.5 ** (1 / 21)
    w = a ** np.arange(len(e))[::-1]  # (older than 8 half-lives: nothing)
    i = 9
    assert r[400, i] == pytest.approx(np.sqrt((w * e[:, i] ** 2).sum() / w.sum()), rel=1e-4)
    f = m.day_returns[factors.START : 400]
    w = 0.5 ** (np.arange(len(f))[::-1] / 63)
    np.testing.assert_allclose(v[400], (f * w[:, None]).T @ f / w.sum(), rtol=1e-5)


@pytest.mark.parametrize("at", ["close", "open"])
def test_no_look_ahead_on_made_up_data(at):
    def idea(p, c):
        m = factors.model(c, ["beta", "size", "btop", "growth"], own={"gap": ops.delay(p.r_on, 1)})
        s, _ = factors.pca(c, 3, 60, 21).s_score(30)
        mom = m.predict(ops.delay(ops.ts_mean(m.day_returns, 20), 1))
        return -m.residual(5) / m.specific_risk(21) - 0.001 * np.nan_to_num(s) + mom

    run = {"T": 340, "N": 60, "rows": 2, "block": 22, "lookback": False}
    assert leak.check_alpha(Alpha("lab_x", "PX", "-", "", idea, at=at), same_day=True, **run) == []
    bad = Alpha("lab_y", "PX", "-", "", lambda p, c: factors.model(c, ["beta"]).day_resid, at=at)
    assert leak.check_alpha(bad, same_day=True, **run)


@pytest.mark.parametrize("at", ["close", "open"])
def test_no_look_ahead_in_a_world_cut_at_a_day(made, at):
    p, c = made

    def honest(p, c):
        m = factors.model(c, "barra")
        return m.residual(5) / m.specific_risk() + factors.pca(c, 3, 100).resid_now

    def cheat(p, c):
        return factors.model(c, "core").day_returns[:, :1] * factors.exposure(c, "beta")

    def check(fn):
        return real_leak.check(Alpha("lab_x", "PX", "-", "", fn, at=at), p, c, cuts=(330, 395))

    try:
        assert check(honest) == []
        assert {x.kind for x in check(cheat)} == {real_leak.LOOK_AHEAD}
    finally:
        real_leak.close_worlds()


def test_what_a_panel_file_gives_is_kept_and_equal(made, tmp_path, monkeypatch):
    p, c = made
    monkeypatch.setattr(figures, "research_dir", lambda: tmp_path)
    monkeypatch.setattr(figures, "_FOLDERS", {})
    panel.save(p, tmp_path / "p.npz")
    q = panel.load_file(tmp_path / "p.npz")
    first = factors.model(Ctx(q, fund=c._fund, snapshot=c._snapshot), "core")
    got = first.residual(5), first.specific_risk(), first.day_returns
    want = factors.model(c, "core")
    for a, b in zip(got, (want.residual(5), want.specific_risk(), want.day_returns), strict=True):
        np.testing.assert_allclose(a, b, rtol=1e-4, atol=1e-7)
    monkeypatch.setattr(factors, "_regress", None)  # it is read from now on
    again = factors.model(Ctx(q, fund=c._fund, snapshot=c._snapshot), "core")
    np.testing.assert_array_equal(again.day_resid, first.day_resid)
    assert isinstance(again.day_resid.base, np.memmap) and not again.day_resid.flags.writeable
    monkeypatch.undo()
    monkeypatch.setattr(figures, "research_dir", lambda: tmp_path)
    files = {f.name for f in tmp_path.rglob("*.npy")}  # a variant writes nothing
    factors.model(again.ctx, ["beta", "size"]).residual(5), again.specific_risk(20)
    factors.pca(again.ctx, k=3, window=100).residual(5)
    assert {f.name for f in tmp_path.rglob("*.npy")} == files


# --------------------------------------------------------------------------- figures


@pytest.fixture
def reports(made, monkeypatch):
    """One stock with six quarters and one with a report that comes late."""
    p, c = made
    c = Ctx(p)
    day = lambda y, m, d: (date(y, m, d) - date(1970, 1, 1)).days  # noqa: E731
    ends = [day(2010, 12, 31), day(2011, 3, 31), day(2011, 6, 30), day(2011, 9, 30), day(2011, 12, 31),
            day(2012, 3, 31)]  # fmt: skip
    rows = [(0, 20 + 60 * k, e, v) for k, (e, v) in enumerate(zip(ends, [1, 2, 4, 8, 16, 32], strict=True))]
    rows += [(1, 30, ends[0], 5), (1, 90, ends[2], 7), (1, 100, ends[1], 6), (1, 110, ends[2], 99)]
    monkeypatch.setattr(figures, "_rows", lambda p, t, names, at: {n: np.array(rows, float) for n in names})
    return p, c


def test_figures_of_earlier_quarters_as_they_were_known(reports):
    p, c = reports
    now, one, four = (figures.figure(c, "assets", k) for k in (0, 1, 4))
    assert np.isnan(now[19, 0]) and now[20, 0] == 1 and now[139, 0] == 2 and now[140, 0] == 4
    assert np.isnan(one[20, 0]) and one[80, 0] == 1 and one[140, 0] == 2
    assert np.isnan(four[259, 0]) and four[260, 0] == 1 and four[320, 0] == 2
    # the quarter in between came after the newest: it is there from then on, and a first value stays
    assert np.isnan(one[90, 1]) and one[99, 1] != one[99, 1] and one[100, 1] == 6 and now[115, 1] == 7
    assert np.isnan(now[:, 2]).all()
    age = figures.age(c, "assets")
    assert age[20, 0] == 0 and age[79, 0] == 59 and age[80, 0] == 0 and age[115, 1] == 25
    assert figures.period(c, "assets")[150, 0] == (date(2011, 6, 30) - date(1970, 1, 1)).days
    assert figures.spread(c, "assets", 4)[200, 0] == pytest.approx(np.std([1, 2, 4, 8], ddof=1))
    assert figures.spread(c, "assets", 2, change=True)[320, 0] == pytest.approx(np.std([15, 30], ddof=1))


def test_figures_go_stale_and_mcap_is_none(reports):
    p, c = reports
    now = figures.figure(c, "assets")
    last = np.datetime64("2011-06-30") + 500
    k = int(np.searchsorted(p.dates, last, side="right"))
    assert now[k - 1, 1] == 7 and np.isnan(now[k:, 1]).all()
    with pytest.raises(KeyError, match="mcap_now"):
        figures.figure(c, "mcap")
