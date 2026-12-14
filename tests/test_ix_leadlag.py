import numpy as np
import pytest
from scipy import sparse

from veyra.research import relations as R
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import leadlag as L
from veyra.research.panel import Panel


def _bars(D=3, ids=("A", "Bx", "Cx"), col=(0, 1, 2)):
    N = len(ids) + 1  # + SPY
    shape = (D, B.NB, N)
    px = np.full(shape, 100.0, np.float32)
    data = {
        "open": px.copy(), "high": px.copy(), "low": px.copy(), "close": px.copy(),
        "vwap": px.copy(), "volume": np.full(shape, 1e6, np.float32),
        "trades": np.full(shape, 10, np.float32),
    }  # fmt: skip
    dates = np.datetime64("2015-03-02", "D") + np.arange(D).astype("timedelta64[D]")
    return B.Bars(year=2015, dates=dates, ids=[*ids, "SPY"], col=np.array([*col, -1]),
                  etf={"SPY": N - 1}, early=np.zeros(D, bool), data=data)  # fmt: skip


def _panel(b, n=3):
    T = b.D
    z = np.zeros((T, n))
    m = np.ones((T, n), bool)
    return Panel(
        dates=b.dates, ids=["A", "Bx", "Cx"][:n], ret=z.copy(), logp=z.copy(), dv=z + 1e9,
        suspect=np.zeros((T, n), bool), member=m, primary=m.copy(),
        sic2=np.full((T, n), 10, np.int16), cik=[None] * n, formation=np.zeros(T, bool),
        open=np.full((T, n), 100.0), close=np.full((T, n), 100.0), r_on=np.full((T, n), 0.01),
    )  # fmt: skip


def test_log_returns_open_and_overnight():
    b = _bars()
    b.data["close"][1, 0, 0] = 101.0  # stock: bucket 0 from the official open (100)
    b.data["close"][1, 1:, 0] = 101.0
    b.data["open"][1, 0, 3] = 102.0  # SPY first trade of session 1
    b.data["close"][1, 0, 3] = 103.0
    p = _panel(b)
    r, on = L.log_returns(b, p)
    assert r[1, 0, 0] == pytest.approx(np.log(1.01))
    assert r[1, 1, 0] == pytest.approx(0.0)
    assert r[1, 0, 3] == pytest.approx(np.log(103 / 102))  # ETF: from its first trade
    assert on[1, 0] == pytest.approx(np.log(1.01))  # stock: panel r_on
    assert on[1, 3] == pytest.approx(np.log(102 / 100))  # ETF: previous last trade -> open
    assert np.isnan(on[0, 3])


def test_graph_mats_maps_panel_columns_and_segments():
    # panel has 3 names; the bar year holds panel columns 2 and 0 (in that order) + SPY
    b = _bars(D=4, ids=("Cx", "A"), col=(2, 0))
    p = _panel(b)
    seg1 = R.Segment(0, 2, np.array([0, 0, 1]), np.array([2, 1, 0]), np.array([1.0, 5.0, 1.0]))
    seg2 = R.Segment(2, 4, np.array([2]), np.array([0]), np.array([2.0]))
    G = R.Graph("g", 3, [seg1, seg2])
    mats = L.graph_mats(G, b, p)
    assert [(d0, d1) for d0, d1, _ in mats] == [(0, 2), (2, 4)]
    W = mats[0][2].toarray()
    # A (bar col 1) -> Cx (bar col 0) with weight 1; the edge to Bx (not in the year) is gone
    assert W[1, 0] == 1.0 and W.sum() == 1.0
    assert mats[1][2].toarray()[0, 1] == 2.0  # Cx -> A


def test_peer_avg_skips_missing_and_inactive_peers():
    W = sparse.csr_matrix(np.array([[0, 1.0, 3.0], [1.0, 0, 0], [0, 0, 0]]))
    X = np.array([[np.nan, 2.0, 4.0], [0.0, np.nan, 1.0]])
    m, w = L.peer_avg([(0, 2, W)], X)
    assert m[0, 0] == pytest.approx((2 + 12) / 4) and w[0, 0] == 4
    assert np.isnan(m[0, 2])  # no peers
    assert m[1, 0] == pytest.approx(1.0)  # NaN peer dropped, weights renormalised
    act = np.array([[True, False, True], [True, True, True]])
    m2, _ = L.peer_avg([(0, 2, W)], X, act)
    assert m2[0, 0] == pytest.approx(4.0)
    X3 = np.stack([X, 2 * X], axis=1)  # (D, K, N)
    m3, _ = L.peer_avg([(0, 2, W)], X3)
    assert m3[0, 1, 0] == pytest.approx(2 * (2 + 12) / 4)


def test_assign_etf_picks_the_best_fit():
    rng = np.random.default_rng(0)
    D = 60
    b = _bars(D=D, ids=("A",), col=(0,))
    N = 3
    shape = (D, B.NB, N)
    ids = ["A", "XLK", "SPY"]
    lx = np.cumsum(rng.normal(0, 1e-3, shape), axis=1)
    lx[:, :, 0] = 2.0 * lx[:, :, 1] + rng.normal(0, 1e-4, (D, B.NB))  # A = 2 x XLK
    close = (100 * np.exp(lx)).astype(np.float32)
    data = {"close": close}
    prev = B.Bars(year=2014, dates=b.dates, ids=ids, col=np.array([0, -1, -1]),
                  etf={"XLK": 1, "SPY": 2}, early=np.zeros(D, bool), data=data)  # fmt: skip
    a = L.assign_etf(prev, ["A"])
    assert a["A"][0] == "XLK"
    assert a["A"][1] == pytest.approx(2.0, rel=0.05)
