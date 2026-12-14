from types import SimpleNamespace

import numpy as np

from veyra.research import evaluate, grid, ops


def _sparse(T=4, N=1000, k=6, seed=0):
    """k events a row on N names, 0 elsewhere."""
    rng = np.random.default_rng(seed)
    x = np.zeros((T, N))
    for t in range(T):
        x[t, rng.choice(N, k, replace=False)] = rng.uniform(1, 2, k)
    return x


def test_plain_winsorize_wipes_out_a_sparse_score():
    x = _sparse()
    assert np.all(ops.cs_winsorize(x, 0.01) == 0)  # both quantiles are 0: every event clipped


def test_nonzero_winsorize_keeps_events_and_zeros():
    x = _sparse()
    w = ops.cs_winsorize(x, 0.01, nonzero=True)
    assert np.array_equal(w != 0, x != 0)
    assert np.all(w[x == 0] == 0)
    z = ops.cs_zscore(w, None, clip=3.0)
    assert np.all(z[x != 0] > 0)  # events stand out after the z-score


def test_nonzero_winsorize_still_clips_outliers_and_matches_dense():
    rng = np.random.default_rng(1)
    x = rng.normal(size=(3, 500))
    x[:, 0] = 1e6
    w = ops.cs_winsorize(x, 0.01, nonzero=True)
    assert np.all(w[:, 0] < 10)
    assert np.allclose(w, ops.cs_winsorize(x, 0.01))  # no zeros: same as before


def test_nonzero_winsorize_row_without_events():
    x = np.zeros((2, 10))
    x[1, 3] = 5.0
    w = ops.cs_winsorize(x, 0.01, nonzero=True)
    assert np.all(w[0] == 0) and w[1, 3] == 5.0


def test_z_config_hash_changed_by_nonzero_winsor():
    from veyra.research.alphas.base import Alpha

    a = Alpha("t", "X", "", "", lambda p, c: None, transform="z")
    r = Alpha("t", "X", "", "", lambda p, c: None)
    assert evaluate.config_hash(a, (0,)) != evaluate.config_hash(r, (0,))


def test_sparse_stats_event_ic():
    T, N = 60, 300
    rng = np.random.default_rng(2)
    raw = np.zeros((T, N))
    fwd = rng.normal(size=(T, N))
    for t in range(T):
        idx = rng.choice(N, 20, replace=False)
        raw[t, idx] = fwd[t, idx] + 0.1 * rng.normal(size=20)  # events predict the return
    x = raw + 0.01 * rng.normal(size=(T, N))  # leftovers of neutralisation on every name
    ctx = SimpleNamespace(univ=np.ones((T, N), dtype=bool))
    rows = slice(0, T)
    s = evaluate.sparse_stats(raw, x, ops.RankIndex(x), ctx, rows, ops.RankIndex(fwd))
    assert abs(s["sparsity"] - (N - 20) / N) < 1e-9
    assert s["ic_event_mean"] > 0.8 and s["ic_event_t_nw"] > 10
    assert s["ic_event_days"] == 1.0


def test_grid_verdicts():
    assert grid.verdict(-0.1, -0.5, 0.9, 5) == grid.DEAD
    assert grid.verdict(0.6, 0.1, 0.9, 2.5) == grid.PROMISING
    assert grid.verdict(0.6, 0.1, 0.9, 1.5) == grid.ROBUST
    assert grid.verdict(0.6, float("nan"), 0.9, float("nan")) == grid.SPIKY
    assert grid.verdict(0.6, -0.1, 0.9, 3) == grid.SPIKY
    assert grid.verdict(0.3, 0.1, 0.6, 3) == grid.SPIKY
    assert grid.verdict(0.3, 0.1, 0.4, 3) == grid.WEAK
    assert grid.idea_of("dx_rumor_fade__w5_z") == "dx_rumor_fade"
    assert grid.idea_of("dx_rumor_fade") == "dx_rumor_fade"
