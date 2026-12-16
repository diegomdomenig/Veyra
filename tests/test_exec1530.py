import numpy as np
import pytest

from veyra.research import exec1530
from veyra.research.panel import Panel


def _panel() -> Panel:
    # One security, four sessions: a 2-for-1 split on session 2, a 0.10 dividend on session 3.
    close = np.array([10.0, 11.0, 6.0, 6.2])
    opn = np.array([10.0, 10.5, 5.8, 6.0])
    split = np.array([1.0, 1.0, 2.0, 1.0])
    div = np.array([0.0, 0.0, 0.0, 0.1])
    ret = np.full(4, np.nan)
    r_on = np.full(4, np.nan)
    ret[1:] = (close[1:] * split[1:] + div[1:]) / close[:-1] - 1
    r_on[1:] = (opn[1:] * split[1:] + div[1:]) / close[:-1] - 1
    r_id = np.where(np.isfinite(ret), (1 + ret) / (1 + r_on) - 1, close / opn - 1)
    col = lambda x: np.asarray(x, dtype=np.float64)[:, None]  # noqa: E731
    logp = np.cumsum(np.log1p(np.nan_to_num(ret)))
    one = np.ones((4, 1), dtype=bool)
    return Panel(
        dates=np.datetime64("2019-01-02") + np.arange(4),
        ids=["S"],
        ret=col(ret),
        logp=col(logp),
        dv=col([1e8] * 4),
        suspect=~one,
        member=one,
        primary=one,
        sic2=np.full((4, 1), 35, dtype=np.int16),
        cik=["1"],
        formation=np.zeros(4, dtype=bool),
        open=col(opn).astype(np.float32),
        high=col(close + 1).astype(np.float32),
        low=col(close - 1).astype(np.float32),
        close=col(close).astype(np.float32),
        vwap=col(close).astype(np.float32),
        volume=col([1e6] * 4).astype(np.float32),
        trades=col([1e3] * 4).astype(np.float32),
        split=col(split).astype(np.float32),
        div=col(div).astype(np.float32),
        r_on=col(r_on),
        r_id=col(r_id),
        r_vwap=col(ret),
    )


def test_panels_restate_returns_between_snapshots(monkeypatch):
    p = _panel()
    nan = np.nan
    g = {
        "last_1530": [9.9, 11.2, 5.9, nan],  # no 15:30 trade on session 3: the close stands in
        "high_1530": [10.5, 11.5, 6.1, nan],
        "low_1530": [9.5, 10.4, 5.7, nan],
        "vwap_1530": [9.9, 11.2, 5.9, nan],
        "volume_1530": [7e5, 8e5, 9e5, nan],
        "n_trades_1530": [700, 800, 900, nan],
        "vwap_last30_auction": [10.05, 11.1, 5.95, 6.25],
        "vwap_last30": [nan] * 4,
    }
    monkeypatch.setattr(
        exec1530, "_grid", lambda _p: {k: np.array(v)[:, None] for k, v in g.items()}
    )
    p1530, pfill, q = exec1530.build_panels(p)
    r = p1530.ret[:, 0]
    assert r[1] == pytest.approx(11.2 / 9.9 - 1)
    assert r[2] == pytest.approx(5.9 * 2 / 11.2 - 1)  # the split carries over
    assert r[3] == pytest.approx((6.2 + 0.1) / 5.9 - 1)  # 15:30 -> close, with the dividend
    assert p1530.r_on[1, 0] == pytest.approx(10.5 / 9.9 - 1)
    assert p1530.r_id[1, 0] == pytest.approx(11.2 / 10.5 - 1)
    np.testing.assert_allclose((1 + p1530.r_on[1:]) * (1 + p1530.r_id[1:]), 1 + p1530.ret[1:])
    assert p1530.close[1, 0] == pytest.approx(11.2) and p1530.close[3, 0] == pytest.approx(6.2)
    assert p1530.high[0, 0] == pytest.approx(10.5) and p1530.high[3, 0] == pytest.approx(7.2)
    assert p1530.dv[0, 0] == pytest.approx(9.9 * 7e5)
    np.testing.assert_allclose(np.diff(p1530.logp[:, 0]), np.log1p(r[1:]))
    f = pfill.ret[:, 0]
    assert f[1] == pytest.approx(11.1 / 10.05 - 1)
    assert f[2] == pytest.approx(5.95 * 2 / 11.1 - 1)
    assert f[3] == pytest.approx((6.25 + 0.1 * 6.25 / 6.2) / 5.95 - 1)
    assert pfill.close[1, 0] == pytest.approx(11.0)  # bars stay the close panel's (cost model)
    assert q[3, 0] == 1.0
    cov = exec1530.coverage(p1530, q)
    assert cov["with_1530"][0] == pytest.approx(0.75)


def test_lag_from_close_names_are_registered():
    from veyra.research.alphas import REGISTRY

    assert set(REGISTRY) >= exec1530.LAG_FROM_CLOSE


def test_grid_variants_of_a_lagged_idea_are_lagged():
    assert exec1530.lags_from_close("dx_credit_to_equity")
    assert exec1530.lags_from_close("dx_credit_to_equity__w3_z")
    assert not exec1530.lags_from_close("dx_credit_to_equity_x")
    assert not exec1530.lags_from_close("rev_5d")


def test_price_tag_tells_the_1530_panel_from_the_close_panel():
    from dataclasses import replace

    from veyra.research.alphas.base import price_tag

    p = _panel()
    p1530 = replace(p, close=p.close * 0.99)  # same dates and ids, other prices
    assert price_tag(p) == price_tag(p)
    assert price_tag(p) != price_tag(p1530)
