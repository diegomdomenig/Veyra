"""The rolling weights of the intraday strategy: bounds, equal dollars, and nothing seen from the quarter ahead."""

import datetime as dt

import numpy as np
import polars as pl

from veyra.research.intraday import strategy_mvo as V

N = len(V.NAMES)


def _made(seed=0):
    rng = np.random.default_rng(seed)
    day = pl.date_range(dt.date(2012, 1, 2), dt.date(2015, 12, 31), "1d", eager=True)
    day = day.filter(day.dt.weekday() <= 5)
    r = rng.normal(np.linspace(0, 200, N), 1_000, (day.len(), N))
    frame = lambda a: pl.DataFrame({"date": day} | {k: a[:, i] for i, k in enumerate(V.NAMES)})  # noqa: E731
    return frame(r), frame(np.full(r.shape, 10_000.0)), day


def test_better_alphas_get_more_within_the_bounds():
    net, usd, _ = _made()
    r = net.select(V.NAMES).to_numpy() / 1e6
    m = V.solve(r, np.full(N, 10_000.0), V.Plan())
    assert m.min() >= 0 and m.max() <= 3 and abs(m.mean() - 1) < 1e-6
    assert m[-3:].mean() > 1 > m[:3].mean()
    assert np.allclose(V.solve(r, np.full(N, 1.0), V.Plan(blend=0.5)), (m + 1) / 2, atol=1e-3)


def test_weights_know_only_the_sessions_before_the_quarter():
    net, usd, day = _made()
    a = V.path(net, usd, V.Plan())
    cut = dt.date(2015, 4, 1)
    later = net.with_columns(pl.when(pl.col("date") >= cut).then(-5 * pl.col(k)).otherwise(pl.col(k)).alias(k) for k in V.NAMES)
    b = V.path(later, usd, V.Plan())
    known = pl.col("date") < dt.date(2015, 7, 1)  # the quarter that starts on the cut is solved from the days before it
    assert a.filter(known).equals(b.filter(known))
    assert not a.filter(~known).equals(b.filter(~known))
    assert (a.filter(pl.col("date") < dt.date(2014, 1, 1)).select(V.NAMES).to_numpy() == 1).all()
