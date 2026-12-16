"""The 15:30 snapshot on the panel grid and the look-ahead helpers. Synthetic data only."""

from __future__ import annotations

import os
from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research import leak, ops, snapshot
from veyra.research.alphas import Alpha, Ctx
from veyra.research.panel import Panel

# --------------------------------------------------------------------------- grid and derived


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
    col = lambda x: np.asarray(x, dtype=np.float64)[:, None]  # noqa: E731
    one = np.ones((4, 1), dtype=bool)
    f32 = np.float32
    return Panel(
        dates=np.array(["2019-01-02", "2019-01-03", "2019-01-04", "2019-01-07"],
                       dtype="datetime64[D]"),
        ids=["S"], ret=col(ret), logp=col(np.cumsum(np.log1p(np.nan_to_num(ret)))),
        dv=col([1e8] * 4), suspect=~one, member=one, primary=one,
        sic2=np.full((4, 1), 35, dtype=np.int16), cik=["1"], formation=np.zeros(4, bool),
        open=col(opn).astype(f32), high=col(close + 1).astype(f32),
        low=col(close - 1).astype(f32), close=col(close).astype(f32),
        vwap=col(close).astype(f32), volume=col([1e6] * 4).astype(f32),
        trades=col([1e3] * 4).astype(f32), split=col(split).astype(f32),
        div=col(div).astype(f32), r_on=col(r_on), r_id=col((1 + ret) / (1 + r_on) - 1),
        r_vwap=col(ret),
    )  # fmt: skip


def _features(rows) -> pl.DataFrame:
    df = pl.DataFrame(
        rows,
        schema=["security_id", "session_date", "last_1530", "n_minutes_1530"],
        orient="row",
    )
    return df.with_columns(
        (pl.col("last_1530") + 0.2).alias("high_1530"),
        (pl.col("last_1530") - 0.2).alias("low_1530"),
        pl.col("last_1530").alias("vwap_1530"),
        pl.lit(5e5).alias("volume_1530"),
        pl.lit(500).alias("trades_1530"),
    )


def test_grid_and_derived_arrays_restate_returns_to_1530():
    p = _panel()
    df = _features([
        ("S", date(2019, 1, 2), 9.9, 360),
        ("S", date(2019, 1, 3), 11.2, 360),
        ("S", date(2019, 1, 4), 5.9, 360),
        ("S", date(2019, 1, 7), None, 0),  # no bar before the cutoff: no snapshot at all
        ("X", date(2019, 1, 4), 1.0, 360),  # not on the panel
    ])  # fmt: skip
    s = snapshot.build(p, df)
    assert set(s) == set(snapshot.FIELDS)
    last = s["last_1530"][:, 0]
    np.testing.assert_allclose(last[:3], [9.9, 11.2, 5.9], rtol=1e-6)
    # no close fallback: every field is NaN on session 3
    for k in snapshot.FIELDS:
        assert np.isnan(s[k][3, 0]), k
    q = s["q_1530"][:, 0]
    np.testing.assert_allclose(q[:3], [0.99, 11.2 / 11, 5.9 / 6], rtol=1e-6)
    r = s["r_1530"][:, 0]
    assert np.isnan(r[0])  # no previous close
    # close of t-1 -> 15:30 of t, through the 2-for-1 split
    np.testing.assert_allclose(r[1], 11.2 / 10 - 1, rtol=1e-6)
    np.testing.assert_allclose(r[2], 5.9 * 2 / 11 - 1, rtol=1e-6)
    # logp_1530[t] - logp[t-1] is the log of 1 + r_1530[t]
    np.testing.assert_allclose(s["logp_1530"][1:3, 0] - p.logp[0:2, 0], np.log1p(r[1:3]))
    np.testing.assert_allclose(s["r_id_1530"][:3, 0], [9.9 / 10 - 1, 11.2 / 10.5 - 1, 5.9 / 5.8 - 1],
                               atol=1e-6)  # fmt: skip


def test_ctx_snapshot_accessors_and_mcap_1530():
    p, snap, fd = leak.synthetic(T=50, N=20, seed=3)
    raw = {k: snap[k] for k in snapshot.RAW}
    c = Ctx(p, fund=fd, snapshot=raw)  # derived fields computed from the raw ones
    np.testing.assert_allclose(c.r_1530, snap["r_1530"], equal_nan=True)
    np.testing.assert_allclose(c.logp_1530, snap["logp_1530"], equal_nan=True)
    np.testing.assert_allclose(c.r_id_1530, snap["r_id_1530"], equal_nan=True)
    np.testing.assert_allclose(c.mcap_1530, fd["mcap"] * snap["q_1530"], equal_nan=True)
    assert np.isnan(c.mcap_1530[~np.isfinite(snap["last_1530"])]).all()
    with pytest.raises(KeyError):
        c.snap("close")


def test_cached_snapshot_is_keyed_by_its_panel(tmp_path, monkeypatch):
    p = _panel()
    df = _features([("S", date(2019, 1, 3), 11.2, 360)])
    feats = tmp_path / "f.parquet"
    df.write_parquet(feats)
    monkeypatch.setattr(snapshot, "features_paths", lambda: [feats])
    monkeypatch.setattr(snapshot, "ROOT", tmp_path / "snap")
    s = snapshot.cached(p)
    assert isinstance(s["r_1530"], np.memmap)
    np.testing.assert_allclose(s["last_1530"][1, 0], 11.2, rtol=1e-6)
    np.testing.assert_allclose(Ctx(p).last_1530[1, 0], 11.2, rtol=1e-6)
    other = Panel(**{**vars(p), "close": p.close * 1.01})  # same grid, other prices
    assert snapshot.cache_dir(other) != snapshot.cache_dir(p)
    # a rebuilt features file is picked up
    _features([("S", date(2019, 1, 3), 11.3, 360)]).write_parquet(feats)
    os.utime(feats, (1e9, 2e9))
    np.testing.assert_allclose(snapshot.cached(p)["last_1530"][1, 0], 11.3, rtol=1e-6)
    assert len(list((tmp_path / "snap").iterdir())) == 2


def test_etf_series_by_security_id(monkeypatch):
    p = _panel()
    daily = pl.DataFrame({
        "security_id": ["SPY@1"] * 4 + ["OLD@1"],
        "date": [date(2019, 1, 2), date(2019, 1, 3), date(2019, 1, 4), date(2019, 1, 7),
                 date(2019, 1, 3)],
        "ret": [None, 0.01, -0.02, 0.0, 0.5],
        "close_clean": [100.0, 101.0, 98.98, 98.98, 7.0],
        "open": [100.0, 100.5, 100.0, 99.0, 7.0],
    })  # fmt: skip
    monkeypatch.setattr("veyra.clean.prices.scan", lambda: daily.lazy())
    monkeypatch.setattr(
        snapshot, "_read_features",
        lambda ids, dates: _features([("SPY@1", date(2019, 1, 3), 100.8, 360),
                                      ("SPY@1", date(2019, 1, 4), None, 0)]),
    )  # fmt: skip
    e = snapshot.etf_series(p, {"SPY": "SPY@1"})["SPY"]
    np.testing.assert_allclose(e["r_1530"][1], 1.01 * 100.8 / 101.0 - 1)
    np.testing.assert_allclose(e["r_id_1530"][1], 100.8 / 100.5 - 1)
    assert np.isnan(e["last_1530"][[0, 2, 3]]).all() and np.isnan(e["r_1530"][2])
    np.testing.assert_allclose(e["ret"][1:], [0.01, -0.02, 0.0])


# --------------------------------------------------------------------------- leak helpers


@pytest.fixture(scope="module")
def data():
    return leak.synthetic(T=300, N=40, seed=1)


def _alpha(name, fn) -> Alpha:
    return Alpha(name, "T", "-", name, fn)


GOOD = {
    "rev_1530": lambda p, c: -c.r_1530,
    "rev_5d_to_1530": lambda p, c: -(c.logp_1530 - ops.delay(p.logp, 5)),
    "gap": lambda p, c: -p.r_on,  # the open of t is known at 15:30
    "intraday_1530": lambda p, c: -c.r_id_1530 * ops.delay(c.vol63, 1),
    "size_1530": lambda p, c: -np.log(c.mcap_1530),
    "volume_surge": lambda p, c: c.snap("volume_1530") / ops.delay(ops.ts_mean(p.volume, 20), 1),
}
BAD = {
    "rev_close": lambda p, c: -p.ret,  # the close of t is not known at 15:30
    "close_vs_1530": lambda p, c: p.close / c.last_1530,
    "vol_undelayed": lambda p, c: -c.vol63 + 0 * c.r_1530,  # includes row t's return
    "size_close": lambda p, c: -np.log(c.fund("mcap")),
    "daily_volume": lambda p, c: p.volume / ops.delay(ops.ts_mean(p.volume, 20), 1),
}


@pytest.mark.parametrize("name", sorted(GOOD))
def test_alphas_that_obey_the_1530_rule_pass(data, name):
    p, snap, fd = data
    a = _alpha(name, GOOD[name])
    rows = leak.assert_no_same_day_leak(a, p, snap, fd, rows=6)
    assert len(rows) == 6 and min(rows) >= p.T // 2
    leak.assert_no_future_rows(a, p, snap, fd)


@pytest.mark.parametrize("name", sorted(BAD))
def test_alphas_that_read_the_full_day_bar_are_caught(data, name):
    p, snap, fd = data
    with pytest.raises(AssertionError, match="full-day"):
        leak.assert_no_same_day_leak(_alpha(name, BAD[name]), p, snap, fd)
    leak.assert_no_future_rows(_alpha(name, BAD[name]), p, snap, fd)  # no future rows


def test_snapshot_open_and_r_on_may_change_the_score(data):
    p, snap, fd = data
    a = GOOD["rev_1530"](p, Ctx(p, snapshot=snap))
    s2 = dict(snap, r_1530=snap["r_1530"] + 0.01 * np.arange(p.N))
    assert not np.allclose(GOOD["rev_1530"](p, Ctx(p, snapshot=s2)), a, equal_nan=True)


def test_seeded_post_cutoff_inputs_are_perturbed_and_seeded_inputs_are_not(data):
    p, snap, fd = data
    rng = np.random.default_rng(0)
    auction = rng.normal(size=p.ret.shape)  # e.g. a closing-auction feature of session t
    known = rng.normal(size=p.ret.shape)  # e.g. an event table known by 15:30

    def uses(key):
        return lambda p_, c: c.get(key, lambda: np.full(p_.ret.shape, np.nan))

    with pytest.raises(AssertionError, match="full-day"):
        leak.assert_no_same_day_leak(uses("auction"), p, snap, post_cutoff={"auction": auction})
    leak.assert_no_same_day_leak(
        lambda p_, c: ops.delay(c.get("auction", lambda: None), 1), p, snap,
        post_cutoff={"auction": auction},
    )  # fmt: skip
    leak.assert_no_same_day_leak(uses("known"), p, snap, seed={"known": known})


def test_future_rows_are_caught(data):
    p, snap, fd = data

    def lead(x):
        out = np.full(x.shape, np.nan)
        out[:-1] = x[1:]
        return out

    with pytest.raises(AssertionError, match="after"):
        leak.assert_no_future_rows(lambda p_, c: lead(c.r_1530), p, snap, fd)
    with pytest.raises(AssertionError, match="after"):
        leak.assert_no_future_rows(lambda p_, c: lead(p_.ret), p, snap, fd)


def test_an_empty_score_is_an_error(data):
    p, snap, _ = data
    with pytest.raises(AssertionError, match="checks nothing"):
        leak.assert_no_same_day_leak(lambda p_, c: np.full(p_.ret.shape, np.nan), p, snap)
