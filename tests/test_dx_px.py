"""PX group (dx/px_*.py): calendar helpers, point-in-time behaviour of the daily builders and
the 5-minute bar statistics, on small synthetic panels."""

from __future__ import annotations

import numpy as np
import pytest

from veyra.research.alphas.base import Ctx
from veyra.research.alphas.dx import _px_bars as PB
from veyra.research.alphas.dx import _px_util as U
from veyra.research.alphas.dx import px_calendar as CAL
from veyra.research.alphas.dx import px_price as PR
from veyra.research.panel import Panel

RNG = np.random.default_rng(7)


def _sessions(start: str, n: int) -> np.ndarray:
    d = np.arange(np.datetime64(start), np.datetime64(start) + np.timedelta64(3 * n, "D")).astype(
        "datetime64[D]"
    )
    return d[U.weekday(d) <= 4][:n]


def _panel(T: int = 1400, N: int = 40, ret: np.ndarray | None = None) -> Panel:
    dates = _sessions("2006-01-02", T)
    r = RNG.normal(0, 0.02, (T, N)) if ret is None else ret
    member = np.ones((T, N), bool)
    logp = np.cumsum(np.log1p(r), 0)
    close = (50 * np.exp(logp)).astype(np.float32)
    return Panel(
        dates=dates, ids=[f"S{i}" for i in range(N)], ret=r, logp=logp,
        dv=np.full((T, N), 1e7), suspect=np.zeros((T, N), bool), member=member,
        primary=member.copy(), sic2=np.tile((np.arange(N) % 4 + 20).astype(np.int16), (T, 1)),
        cik=[None] * N, formation=np.zeros(T, bool), close=close, vwap=close,
        split=np.ones((T, N), np.float32), div=np.zeros((T, N), np.float32),
        r_on=np.zeros((T, N)), r_id=r.copy(),
    )  # fmt: skip


# --------------------------------------------------------------------------- calendar


def test_weekday_and_next_session():
    d = np.array(["2019-12-30", "2019-12-31", "2020-01-02", "2020-01-03"], dtype="datetime64[D]")
    assert U.weekday(d).tolist() == [0, 1, 3, 4]
    nxt = U.next_session_dates(d)
    assert nxt[:3].tolist() == d[1:].tolist()
    assert nxt[-1] == np.datetime64("2020-01-06")  # Friday -> Monday


def test_day_of_month_cat():
    d = _sessions("2019-01-01", 60)
    cat = U.day_of_month_cat(d)
    m = d.astype("datetime64[M]")
    for mon in np.unique(m):
        c = cat[m == mon]
        n = len(c)
        assert c[:10].tolist() == list(range(10))
        assert c[-1] == 10 and c[n - 2] == 11  # last and second-to-last session
        assert set(c[10 : n - 10]) <= {20}


def test_same_category_mean_is_point_in_time():
    T, N = 300, 5
    x = RNG.normal(size=(T, N))
    cat = np.arange(T) % 5
    nxt = np.r_[cat[1:], 0]
    a = U.same_category_mean(x, cat, nxt, 100, 20, 5)
    y = x.copy()
    y[200:] = 99.0  # change the future
    b = U.same_category_mean(y, cat, nxt, 100, 20, 5)
    np.testing.assert_array_equal(a[:220], b[:220])  # rows <= t-20 only
    # brute force at one row
    t = 180
    rows = [s for s in range(t - 20 - 99, t - 20 + 1) if cat[s] == nxt[t]]
    np.testing.assert_allclose(a[t], x[rows].mean(axis=0))


def test_seasonal_builders_point_in_time():
    p = _panel()
    c = Ctx(p)
    t = 1300
    before = {
        "wd": CAL.weekday_seasonality(p, c, 2)[: t + 1],
        "dom": CAL.dom_seasonality(p, c, 24)[: t + 1],
        "rev": CAL.seasonal_reversal(p, c, 5)[: t + 1],
    }
    r2 = p.ret.copy()
    r2[t + 1 :] = 0.5
    p2 = _panel(ret=r2)
    c2 = Ctx(p2)
    after = {
        "wd": CAL.weekday_seasonality(p2, c2, 2)[: t + 1],
        "dom": CAL.dom_seasonality(p2, c2, 24)[: t + 1],
        "rev": CAL.seasonal_reversal(p2, c2, 5)[: t + 1],
    }
    for k in before:
        np.testing.assert_array_equal(before[k], after[k], err_msg=k)
        assert np.isfinite(before[k][-1]).mean() > 0.9, k


def test_seasonal_reversal_brute_force():
    p = _panel()
    c = Ctx(p)
    t, K = 1350, 4
    got = CAL.seasonal_reversal(p, c, K)[t]
    lr = np.log1p(p.ret)
    other = []
    for k in range(2, K + 1):
        a = t + 1 - 252 * k
        other.append(lr[a : a + 252].sum(0) - lr[a : a + 21].sum(0))
    np.testing.assert_allclose(got, -np.mean(other, axis=0), rtol=1e-9)


# --------------------------------------------------------------------------- price paths


def test_rolling_low_mean_brute_force():
    x = RNG.normal(size=(120, 6))
    x[5:15, 2] = np.nan
    got = PR.rolling_low_mean(x, 40, 0.1)
    for t in (39, 60, 119):
        for j in range(6):
            v = x[t - 39 : t + 1, j]
            v = np.sort(v[np.isfinite(v)])[:4]
            np.testing.assert_allclose(got[t, j], v.mean())
    assert np.isnan(got[:39]).all()


def test_overhang_brute_force():
    T, N, w = 60, 3, 30
    lp = np.cumsum(RNG.normal(0, 0.02, (T, N)), 0)
    lr = lp + RNG.normal(0, 0.003, (T, N))
    V = RNG.uniform(0.001, 0.05, (T, N))
    rows = np.array([40, 59])
    g, lo = PR.overhang(lp, lr, V, w, rows)
    for i, t in enumerate(rows):
        for j in range(N):
            ws, gs = [], []
            for s in range(t - w + 1, t + 1):
                ws.append(V[s, j] * np.prod(1 - V[s + 1 : t + 1, j]))
                gs.append(1 - np.exp(lr[s, j] - lp[t, j]))
            ws, gs = np.array(ws) / np.sum(ws), np.array(gs)
            np.testing.assert_allclose(g[i, j], (ws * np.maximum(gs, 0)).sum())
            np.testing.assert_allclose(lo[i, j], (ws * np.minimum(gs, 0)).sum())


# --------------------------------------------------------------------------- bar statistics


def test_map_from_returns_uses_past_rows_only():
    T, N, E = 400, 6, 3
    f = RNG.normal(size=(T, E))
    lr = np.column_stack([f[:, j % E] + 0.3 * RNG.normal(size=T) for j in range(N)])
    m = PB.map_from_returns(lr, f, first=0, window=100, every=21)
    assert m[0].tolist() == [-1] * N
    assert (m[300] == np.arange(N) % E).all()
    lr2 = lr.copy()
    lr2[300:] = RNG.normal(size=(T - 300, N))
    m2 = PB.map_from_returns(lr2, f, first=0, window=100, every=21)
    np.testing.assert_array_equal(m[:301], m2[:301])  # rebuild rows <= 299 only


def test_block_statistics():
    D, K, N = 3, 72, 4
    r = RNG.normal(0, 0.001, (D, K, N))
    r[1, 30, 2] = 0.05  # a jump
    rm = RNG.normal(0, 0.0008, (D, K))
    rm[:, 0] = np.nan  # ETFs have no bucket-0 return
    re = RNG.normal(0, 0.0009, (D, K, N))
    re[:, 0] = np.nan
    px = 50 + np.cumsum(RNG.normal(0, 0.01, (D, K, N)), axis=1)
    vol = RNG.uniform(100, 1000, (D, K, N))
    st = PB._block(r, rm, re, px, vol, px + 0.01, px - 0.01, px)
    x, y = r[:, 1:], rm[:, 1:, None]
    np.testing.assert_allclose(st["nn"], (np.minimum(x, 0) * np.minimum(y, 0)).sum(1))
    np.testing.assert_allclose(st["pn"], (np.maximum(x, 0) * np.minimum(y, 0)).sum(1))
    np.testing.assert_allclose(st["mm"], np.broadcast_to((y * y).sum(1), (D, N)))
    np.testing.assert_allclose(st["sxy"], (x * re[:, 1:]).sum(1))
    np.testing.assert_allclose(st["re"], re[:, 1:].sum(1))
    assert st["jcnt"][1, 2] >= 1 and st["jsum"][1, 2] == pytest.approx(0.05, abs=0.01)
    assert np.isfinite(st["vtw"]).all() and np.isfinite(st["imp"]).all()


def test_trailing_extremes():
    x = RNG.normal(size=(50, 3))
    x[10, 1] = np.nan
    for w in (5, 8):
        mx = PR._trailing_ext(x, w, "max")
        mn = PR._trailing_ext(x, w, "min")
        for t in range(w - 1, 50):
            np.testing.assert_allclose(mx[t], np.nanmax(x[t - w + 1 : t + 1], axis=0))
            np.testing.assert_allclose(mn[t], np.nanmin(x[t - w + 1 : t + 1], axis=0))
        assert np.isnan(mx[: w - 1]).all()


def test_salience_brute_force():
    T, N, w = 40, 3, 6
    r = RNG.normal(0, 0.02, (T, N))
    m = RNG.normal(0, 0.01, T)
    got = PR.salience(r, m, w)
    t = 30
    for j in range(N):
        rr, mm = r[t - w + 1 : t + 1, j], m[t - w + 1 : t + 1]
        sal = np.abs(rr - mm) / (np.abs(rr) + np.abs(mm) + 0.1)
        rank = np.empty(w)
        rank[np.argsort(-sal)] = np.arange(1, w + 1)
        wt = 0.7**rank
        wt = wt / wt.mean()
        np.testing.assert_allclose(got[t, j], np.mean(wt * rr) - np.mean(rr))
    assert np.isnan(got[: w - 1]).all()


def _fund(T: int, N: int) -> dict[str, np.ndarray]:
    return {
        "mcap": np.tile(np.logspace(8, 11, N), (T, 1)),
        "net_income_ttm": np.tile(np.linspace(-1, 1, N), (T, 1)),
        "assets": np.full((T, N), 10.0),
    }


@pytest.mark.parametrize("fn,arg", [
    (PR.left_tail_mom, 126), (PR.vshape_overhang, 252), (PR.ma_distance, 100),
    (PR.info_day_momentum, 126), (PR.hi52_cross_event, 10), (PR.salience_tk, 21),
    (CAL.mood_beta, 378), (CAL.spec_weekday_tilt, 21), (CAL.industry_seasonality, 5),
])  # fmt: skip
def test_daily_builders_point_in_time(fn, arg):
    T, N, t = 1400, 40, 1300
    p = _panel(T, N)
    a = fn(p, Ctx(p, fund=_fund(T, N)), arg)
    r2 = p.ret.copy()
    r2[t + 1 :] = RNG.normal(0, 0.05, (T - t - 1, N))
    p2 = _panel(T, N, ret=r2)
    p2.dv[t + 1 :] *= 3
    b = fn(p2, Ctx(p2, fund=_fund(T, N)), arg)
    np.testing.assert_array_equal(a[: t + 1], b[: t + 1])
    assert np.isfinite(a[t]).any()


@pytest.mark.parametrize("name,arg", [("downside_tail_beta", 126), ("bac_smax", 630),
                                      ("overnight_var_share", 63), ("exp_idio_skew", 126)])  # fmt: skip
def test_vol_builders_point_in_time(name, arg, monkeypatch):
    from veyra.research.alphas.dx import px_vol as VO

    monkeypatch.setattr(VO, "V4_MIN_NAMES", 20)
    fn = getattr(VO, name)
    T, N, t = 1400, 40, 1300
    p = _panel(T, N)
    a = fn(p, Ctx(p, fund=_fund(T, N)), arg)
    r2 = p.ret.copy()
    r2[t + 1 :] = RNG.normal(0, 0.05, (T - t - 1, N))
    p2 = _panel(T, N, ret=r2)
    p2.r_id[:] = r2
    b = fn(p2, Ctx(p2, fund=_fund(T, N)), arg)
    np.testing.assert_array_equal(a[: t + 1], b[: t + 1])
    assert np.isfinite(a[t]).any()


def test_tk_value_small_case():
    from veyra.research.alphas.dx import px_followup as FU

    x = np.array([-0.1, 0.05, 0.2])

    def w(pr, g):
        return pr**g / (pr**g + (1 - pr) ** g) ** (1 / g)

    lam, a = 2.25, 0.88
    exp = (w(1 / 3, 0.69) * -lam * 0.1**a
           + (w(2 / 3, 0.61) - w(1 / 3, 0.61)) * 0.05**a
           + w(1 / 3, 0.61) * 0.2**a)  # fmt: skip
    assert FU.tk_value(x) == pytest.approx(exp)
    p = _panel(800, 20)
    c = Ctx(p)
    v = FU.prospect_value(p, c, 30)
    assert np.isfinite(v[-1]).all()


def test_lag_products_brute_force():
    from veyra.research.alphas.dx import _px_delay as PD

    D, K, N = 3, 30, 4
    r = RNG.normal(0, 1e-3, (D, K, N))
    m = RNG.normal(0, 1e-3, (D, K, 1))
    r[0, 10, 1] = np.nan
    m[1, 5, 0] = np.nan
    s0, s1, s2, mm = PD.lag_products(r, m)
    for d in range(D):
        for i in range(N):
            ks = [k for k in range(PD.K0, K)
                  if np.isfinite([r[d, k, i], m[d, k, 0], m[d, k - 1, 0], m[d, k - 2, 0]]).all()]  # fmt: skip
            assert s0[d, i] == pytest.approx(sum(r[d, k, i] * m[d, k, 0] for k in ks))
            assert s1[d, i] == pytest.approx(sum(r[d, k, i] * m[d, k - 1, 0] for k in ks))
            assert s2[d, i] == pytest.approx(sum(r[d, k, i] * m[d, k - 2, 0] for k in ks))
            assert mm[d, i] == pytest.approx(sum(m[d, k, 0] ** 2 for k in ks))


def test_delay_measure_detects_lagged_response():
    from veyra.research.alphas.dx import _px_delay as PD
    from veyra.research.alphas.dx import px_round3 as R3

    D, K, N = 40, 72, 2
    m = RNG.normal(0, 1e-3, (D, K, 1))
    lagged = np.zeros((D, K))
    lagged[:, 1:] = m[:, :-1, 0]
    r = np.stack([m[:, :, 0], lagged], axis=2) + RNG.normal(0, 1e-5, (D, K, N))
    s = R3.delay_measure(*PD.lag_products(r, m), 20)
    assert abs(s[-1, 0]) < 0.05
    assert s[-1, 1] > 0.9
    assert np.isnan(s[:13]).all()  # fewer than 0.7 w sessions
