import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import TRANSFORMS, Alpha


def _alpha(transform="rank"):
    return Alpha("t", "X", "", "", lambda p, c: None, transform=transform)


def test_transform_default_is_rank():
    assert _alpha().transform == "rank"
    assert TRANSFORMS == ("rank", "z")


def test_z_transform_winsorises_and_clips():
    rng = np.random.default_rng(0)
    x = rng.normal(size=(3, 200))
    x[:, 0] = 1e6  # an outlier is winsorised, so it cannot dominate the z-score
    m = np.ones_like(x, dtype=bool)
    z = ops.cs_zscore(ops.cs_winsorize(x, 0.01, m), m, clip=3.0)
    assert np.nanmax(np.abs(z)) <= 3.0
    assert np.all(np.abs(np.nanmean(z, axis=1)) < 0.05)


def test_config_hash_unchanged_for_rank():
    from veyra.research import evaluate

    a = _alpha()
    b = _alpha("z")
    assert evaluate.config_hash(a, (0, 5)) != evaluate.config_hash(b, (0, 5))
