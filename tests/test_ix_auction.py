import numpy as np

from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import auction as A


def test_lag_and_ts_mean():
    x = np.arange(10, dtype=np.float64)[:, None] * np.ones((1, 2))
    x[3, 1] = np.nan
    m = A.ts_mean(x, 3, 2)
    assert np.isnan(m[0, 0])  # one observation < min_obs
    assert m[2, 0] == 1.0 and m[9, 0] == 8.0
    assert m[4, 1] == 3.0  # (2 + 4) / 2, the NaN skipped
    s = A.ts_mean(x, 3, 2, std=True)
    assert np.isclose(s[5, 0], np.std([3, 4, 5], ddof=1))
    lag = A._lag(x)
    assert np.isnan(lag[0, 0]) and lag[5, 0] == 4.0


def test_tails_and_thresh():
    rng = np.random.default_rng(0)
    s = rng.normal(size=(3, 200))
    ok = np.ones_like(s, bool)
    ok[:, :100] = False  # only 100 valid names
    t = A.tails(s, ok, 0.05)
    assert (t[:, :100] == 0).all()
    assert ((t == 1).sum(1) == 5).all() and ((t == -1).sum(1) == 5).all()
    top = np.argsort(np.where(ok[0], s[0], -np.inf))[-5:]
    assert (t[0, top] == 1).all()
    assert (A.tails(s, ok, 0.05, side=-1) == -t).all()
    th = A.thresh(np.array([[3.0, -3.0, 0.5, np.nan]]), np.ones((1, 4), bool), 2.0, side=-1)
    assert th.tolist() == [[-1, 1, 0, 0]]


def test_composite_signs():
    a = np.array([[1.0, 2.0, 3.0, 4.0]])
    ok = np.ones_like(a, bool)
    c = A.composite([(a, 1.0), (-a, -1.0)], ok)
    assert np.allclose(c, A.pct_rank(a, ok))
    assert np.argmax(c) == 3


class _AD:
    def __init__(self, T, N):
        self.oa_vol = np.full((T, N), 1e6)
        self.ca_vol = np.full((T, N), 1e6)
        self.dv = np.full((T, N), 1e8)


def _view(T=5, N=4):
    v = object.__new__(A.View)
    v.ad = _AD(T, N)
    v.dates = np.datetime64("2015-01-05") + np.arange(T).astype("timedelta64[D]")
    v.member = np.ones((T, N), bool)
    v.suspect = np.zeros((T, N), bool)
    v.r_on = np.full((T, N), 0.001)
    v.r_id = np.tile(np.array([0.01, -0.01, 0.0, 0.0]), (T, 1))
    v.ret = v.r_on
    v.close = np.full((T, N), 10.0)
    v.oa = np.full((T, N), 10.0)
    v.spy_on = np.full(T, 0.002)
    v.spy_id = np.full(T, 0.0)
    v.spy_cc = np.full(T, 0.0)
    v._cache = {"dv_rank": np.zeros((T, N))}
    return v


def test_trade_log_costs_and_hedge():
    v = _view()
    cm = C.CostModel()
    sig = np.zeros((5, 4), np.int8)
    sig[1:, 0], sig[1:, 1] = 1, -1  # balanced: no hedge cost
    tl = A.trade_log(v, sig, "id", True, cm, "is")
    assert tl.height == 8
    assert np.allclose(tl["gross"], 0.01)  # long +1%, short -1%
    assert np.allclose(tl["cost"], 2e-4) and np.allclose(tl["cost_hedge"], 0.0)
    sig[1:, 1] = 0  # long only: SPY hedge over the overnight leg, charged 2 auction sides
    tl = A.trade_log(v, sig, "on", True, cm, "is")
    assert np.allclose(tl["gross"], 0.001 - 0.002)
    assert np.allclose(tl["cost"], 4e-4)
    assert not tl["capped"].any()  # $25k vs 10% of $10M auctions


# --------------------------------------------------------------------------- bundle 2026-12-13


def test_evaluate_and_combine_log_under_family(monkeypatch):
    v = _view()
    calls = []
    monkeypatch.setattr(A.E, "log_run", lambda res, fam, idea, params, **kw: calls.append(fam))
    sig = np.zeros((5, 4), np.int8)
    sig[1:, 0], sig[1:, 1] = 1, -1
    r1 = A.evaluate(v, sig, "id", "x", log=True)
    r2 = A.evaluate(v, sig, "on", "y", log=True, family="bundle_x")
    A.combine(v, [r1, r2], "xy", log=True, family="bundle_x")
    assert calls == ["auction", "bundle_x", "bundle_x"]


def test_hold_log_is_shared():
    from veyra.research.intraday.alphas import r2_flows as R

    assert R.hold_log is A.hold_log and R.hold_returns is A.hold_returns


class _ADc:
    """The auction dataset fields the cut-off-aware signals read."""

    FIELDS = ("c1545", "c1540", "c1530", "c1525", "vol1545", "vol1540", "bvc_l15",
              "bvc_l15_1540", "rofi_1530", "ca", "last_reg")  # fmt: skip

    def __init__(self, T, N, lx, seed=0):
        rng = np.random.default_rng(seed)
        for f in self.FIELDS:
            setattr(self, f, rng.uniform(1.0, 2.0, (T, N)))
        self.lx = lx
        self.spy = {k: rng.uniform(1.0, 2.0, T) for k in ("c1545", "c1540", "oa")}


def _cut_view(ad, T, N):
    rng = np.random.default_rng(1)
    v = object.__new__(A.View)
    v.ad = ad
    v.dates = np.busday_offset("2019-01-02", np.arange(T), roll="forward")
    v.member = np.ones((T, N), bool)
    v.r_on = rng.normal(0, 0.01, (T, N))
    v.ret = rng.normal(0, 0.02, (T, N))
    v.r_id = v.ret - v.r_on
    v.oa = np.full((T, N), 1.5)
    v.spy_on = rng.normal(0, 0.005, T)
    v._cache = {}
    return v


def test_cut1540_and_at_cut():
    T, N = 70, 3  # 2019-01-02 .. 2019-04-09; NYSE, Nasdaq, Arca
    lx = np.tile(np.array([10, 12, 11]), (T, 1))
    v = _cut_view(_ADc(T, N, lx), T, N)
    before = v.dates < np.datetime64("2019-04-01")
    assert (v.cut1540[:, 0] == before).all() and not v.cut1540[:, 1:].any()
    x45, x40 = np.zeros((T, N)), np.ones((T, N))
    assert (A.at_cut(v, x45, x40) == v.cut1540).all()
    assert (A.at_cut(v, x45, x40, "1545") == 0).all()


def test_cut_safe_signals_ignore_data_after_the_decision():
    T, N = 70, 3
    lx = np.tile(np.array([10, 12, 11]), (T, 1))
    ad, ad2 = _ADc(T, N, lx), _ADc(T, N, lx)
    v = _cut_view(ad, T, N)
    late = v.cut1540  # these cells must not read 15:45 data
    for f in ("c1545", "vol1545", "bvc_l15", "c1530"):
        getattr(ad2, f)[late] *= 1.7
    ad2.spy["c1545"] = ad2.spy["c1545"] * 1.3
    v2 = _cut_view(ad2, T, N)
    with np.errstate(invalid="ignore", divide="ignore"):
        for key in ("l15", "bvc"):
            a, b = A._parts(v, "safe")[key], A._parts(v2, "safe")[key]
            rows = A._lag(late.astype(float)) > 0  # parts are lagged to the trade session
            assert np.array_equal(a[rows], b[rows], equal_nan=True)
            assert not np.array_equal(
                A._parts(v, "1545")[key][rows], A._parts(v2, "1545")[key][rows], equal_nan=True
            )
        d1, d2 = A.day_so_far(v, "close", "safe"), A.day_so_far(v2, "close", "safe")
        assert np.array_equal(d1[late], d2[late], equal_nan=True)
        assert not np.array_equal(d1[~late], d2[~late], equal_nan=True)  # 15:45 used elsewhere
        a1, a2 = A.abn_volume(v, "safe"), A.abn_volume(v2, "safe")
        assert np.array_equal(a1[late], a2[late], equal_nan=True)


def test_exploration_and_confirmation_windows_use_the_in_sample_view():
    import pytest

    v = _view()
    v.dates = np.datetime64("2021-12-30") + np.arange(5).astype("timedelta64[D]")  # .. 01-03
    v.spy_id = np.zeros(5)
    v._cache = {"dv_rank": np.zeros((5, 4), dtype=int)}
    sig = np.zeros((5, 4), np.int8)
    sig[:, 0] = 1
    n = {}
    for w, allow in (("is", False), ("ex", False), ("cf", True)):
        r = A.evaluate(v, sig, "id", w, window=w, log=False, allow_ph=allow, hedge=False)
        n[w] = r.trades["session"].to_list()
    assert len(n["is"]) == 5 and n["ex"] == n["is"][:2] and n["cf"] == n["is"][4:]
    with pytest.raises(PermissionError):
        A.evaluate(v, sig, "id", "x", window="cf", log=False)
