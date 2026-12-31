"""The borrow rules (``veyra.research.borrow``): threshold lists bind from the session they are
known on, rates use only what was known before the session, restricted names are never shorted
anew. And the tag that tells panels with other prices apart."""

from __future__ import annotations

from dataclasses import replace
from datetime import date

import numpy as np
import polars as pl

from veyra.research import borrow
from veyra.research.alphas import Ctx
from veyra.research.alphas.base import price_tag
from veyra.research.panel import Panel


def _sessions(start: str, end: str) -> np.ndarray:
    d = np.arange(np.datetime64(start, "D"), np.datetime64(end, "D") + np.timedelta64(1, "D"))
    return d[np.is_busday(d)]


def test_threshold_lists_bind_from_their_known_session():
    dates = _sessions("2020-01-06", "2020-01-17")
    known = [
        dates[2].item(),
        date(2020, 1, 11),
        dates[3].item(),
        (dates[-1] + np.timedelta64(5, "D")).item(),
    ]
    df = pl.DataFrame({"security_id": ["A", "B", "Z", "A"], "known": known})
    on = borrow.on_sessions(df, dates, ["A", "B"], "known")
    assert on.sum() == 2 and on[2, 0]
    assert on[np.searchsorted(dates, np.datetime64("2020-01-13")), 1]  # Saturday -> Monday


def test_borrow_rate_and_charge():
    si = np.array([[0.0, 20.0, 5.0, np.nan]])
    r = borrow.rate_from(
        si, np.array([[100.0, 100.0, 100.0, 100.0]]), np.array([[1, 10, 0.4, 1.0]])
    )
    np.testing.assert_allclose(
        r, [[borrow.GC_RATE, borrow.HTB_RATE, borrow.HTB_RATE, borrow.GC_RATE]]
    )
    W = np.array([[0.5, -0.5], [0.2, -0.3], [0.0, 0.0]])
    rate = np.array([[0.005, 0.04]] * 3)
    np.testing.assert_allclose(borrow.charge(W, rate), [0, 0.5 * 0.04 / 252, 0.3 * 0.04 / 252])


def test_borrow_rates_use_shares_and_volume_known_before_the_session(monkeypatch):
    from veyra.research.alphas.dx import _fl_data

    T = 30
    p = Panel(
        dates=_sessions("2019-01-02", "2019-03-01")[:T], ids=["A", "B"],
        ret=np.zeros((T, 2), np.float32), logp=np.zeros((T, 2)), dv=np.ones((T, 2), np.float32),
        suspect=np.zeros((T, 2), bool), member=np.ones((T, 2), bool), primary=np.ones((T, 2), bool),
        sic2=np.full((T, 2), 20, np.int16), cik=[None, None], formation=np.zeros(T, bool),
        close=np.full((T, 2), 10, np.float32), volume=np.tile(np.float32([1.0, 0.4]), (T, 1)),
    )  # fmt: skip
    ctx = Ctx(p, fund={"mcap": np.full((T, 2), 1000.0)})  # 100 shares
    monkeypatch.setattr(_fl_data, "short_interest", lambda p_, c_: np.tile([20.0, 5.0], (T, 1)))
    r = borrow.rates(p, ctx)
    assert r[0, 0] == borrow.GC_RATE and (r[1:, 0] == borrow.HTB_RATE).all()  # 20% of shares
    first = borrow.ADV_WINDOW // 2  # 12.5 days to cover once the volume mean exists, a session late
    assert (r[:first, 1] == borrow.GC_RATE).all() and (r[first:, 1] == borrow.HTB_RATE).all()


def test_no_new_shorts_on_threshold_names():
    W = np.array([[0.1, -0.2, 0.3], [0.1, -0.4, -0.3], [0.1, -0.1, -0.5], [0.0, -0.3, 0.2]])
    ret = np.zeros_like(W)
    ret[1, 1] = 0.5  # the short loses: its drifted weight is -0.3
    restricted = np.zeros(W.shape, bool)
    restricted[1:, 1] = restricted[1:, 2] = True
    out = borrow.no_new_shorts(W, ret, restricted)
    np.testing.assert_allclose(out[:, 0], W[:, 0])
    np.testing.assert_allclose(out[:, 1], [-0.2, -0.3, -0.1, -0.1])  # held or cut, never added
    np.testing.assert_allclose(out[:, 2], [0.3, 0.0, 0.0, 0.2])  # never opened


def test_price_tag_tells_panels_with_other_prices_apart():
    T, N = 5, 3
    one = np.ones((T, N), bool)
    p = Panel(
        dates=_sessions("2019-01-02", "2019-01-08"), ids=["A", "B", "C"], ret=np.zeros((T, N)),
        logp=np.zeros((T, N)), dv=np.ones((T, N)), suspect=~one, member=one, primary=one,
        sic2=np.full((T, N), 20, np.int16), cik=[None] * N, formation=np.zeros(T, bool),
        close=np.arange(10, 10 + T * N, dtype=np.float32).reshape(T, N),
    )  # fmt: skip
    other = replace(p, close=p.close * 0.99)  # same dates and ids, other prices
    assert price_tag(p) == price_tag(p)
    assert price_tag(p) != price_tag(other)
