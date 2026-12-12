from datetime import date, timedelta

import numpy as np
import polars as pl

from veyra.research import relations as R
from veyra.research.panel import Panel


def _panel(T=60, N=6) -> Panel:
    d0 = np.datetime64("2015-01-02")
    dates = d0 + np.arange(T)
    member = np.ones((T, N), dtype=bool)
    member[:, 5] = False  # never a member: edges to it must be dropped
    formation = np.zeros(T, dtype=bool)
    formation[[0, 30]] = True
    z = np.zeros((T, N))
    return Panel(
        dates=dates, ids=[f"S{i}" for i in range(N)], ret=z.copy(), logp=z.copy(), dv=z + 1,
        suspect=np.zeros((T, N), bool), member=member, primary=member.copy(),
        sic2=np.full((T, N), 10, np.int16), cik=[None] * N, formation=formation,
    )  # fmt: skip


def test_from_edges_point_in_time_and_members():
    p = _panel()
    d = lambda i: date(2015, 1, 2) + timedelta(days=i)  # noqa: E731
    e = pl.DataFrame({
        "src_id": ["S0", "S0", "S0", "S1", "S0"],
        "dst_id": ["S1", "S2", "S5", "S0", "S3"],
        "weight": [1.0, 2.0, 5.0, 1.0, 1.0],
        "period": [d(0), d(0), d(0), d(0), d(20)],
        "known": [d(10), d(10), d(10), d(10), d(40)],
    })  # fmt: skip
    g = R.from_edges(p, e, "t", k=None, max_age_days=1000)
    deg = g.degree(p.T)
    assert deg[:10].sum() == 0  # nothing known before session 10
    assert deg[10, 0] == 2 and deg[10, 1] == 1  # S5 is not a member
    assert deg[40, 0] == 1 and deg[40, 1] == 0  # the newer period replaces the old one
    stale = R.from_edges(p, e, "t", k=None, max_age_days=5)
    assert stale.degree(p.T)[20].sum() == 0  # period known at 10 is stale by 20 (> 5 days)
    top1 = R.from_edges(p, e, "t", k=1, max_age_days=1000)
    assert top1.degree(p.T)[10, 0] == 1


def test_peer_mean_skips_missing_peers():
    seg = R.Segment(0, 3, np.array([0, 0, 1]), np.array([1, 2, 0]), np.array([1.0, 3.0, 1.0]))
    g = R.Graph("t", 4, [seg])
    X = np.array([[1.0, 2.0, 4.0, 0.0], [1.0, np.nan, 4.0, 0.0], [np.nan, np.nan, np.nan, 0.0]])
    m = R.peer_mean(g, X)
    assert m[0, 0] == (2 * 1 + 4 * 3) / 4 and m[0, 1] == 1.0
    assert m[1, 0] == 4.0  # the NaN peer is skipped and the weights re-normalised
    assert np.isnan(m[2, 0]) and np.isnan(m[0, 2])  # no data / no peers


def test_symmetric_and_transpose():
    seg = R.Segment(0, 2, np.array([0]), np.array([1]), np.array([2.0]))
    g = R.Graph("t", 3, [seg])
    gt = g.transpose()
    assert gt.segments[0].src.tolist() == [1] and gt.segments[0].dst.tolist() == [0]
    gs = g.symmetric()
    assert sorted(zip(gs.segments[0].src.tolist(), gs.segments[0].dst.tolist(), strict=True)) == [
        (0, 1),
        (1, 0),
    ]


def test_ou_sscore_on_mean_reverting_series():
    rng = np.random.default_rng(0)
    T = 400
    x = np.zeros(T)
    for t in range(1, T):
        x[t] = 0.8 * x[t - 1] + rng.normal()
    resid = np.diff(x, prepend=0.0)[:, None]
    s, hl = R.ou_sscore(resid, window=120)
    ok = np.isfinite(s[150:, 0])
    assert ok.mean() > 0.9
    assert 1 < np.nanmedian(hl[150:, 0]) < 10  # true half-life ln2 / -ln 0.8 = 3.1


def test_topk_from_matrix():
    S = np.array([[1, 0.9, 0.1], [0.9, 1, 0.5], [0.1, 0.5, 1.0]])
    src, dst, w = R.topk_from_matrix(S, np.array([10, 11, 12]), k=1)
    assert dict(zip(src.tolist(), dst.tolist(), strict=True)) == {10: 11, 11: 10, 12: 11}
