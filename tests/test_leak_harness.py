"""The leak harness (``veyra.research.leak``) catches leaks confined to some rows.

Many alphas refit every 21 sessions and hold the fit until the next refit. A leak inside the
refit shows only on refit rows: before the harness covered a whole block of consecutive rows,
an alpha using its refit row's own close passed the same-day test for 12-14 of 20 seeds, and
one reading tomorrow's return only at refit rows passed the future-rows test for 20 of 20
(code review of 2026-12-17). These demo alphas must now fail reliably, for every seed."""

from __future__ import annotations

import numpy as np
import pytest

from veyra.research import leak, ops
from veyra.research.alphas.base import Alpha

SEEDS = range(20)


@pytest.fixture(scope="module")
def data():
    return leak.synthetic(T=400, N=30, seed=4)


def refit_close(anchor: int = 0, every: int = 21):
    """Refit every ``every`` rows from ``anchor``: the 20-row momentum to the refit row's own
    close, held to the next refit. Rows after the refit use a past close (fine); the refit
    row itself uses the close of its own session (a same-day leak, on refit rows only)."""

    def fn(p, c):
        x = np.full(p.ret.shape, np.nan)
        for r in range(anchor, p.T, every):
            if r >= 20:
                x[r : r + every] = p.logp[r] - p.logp[r - 20]
        return x

    return fn


def refit_future(anchor: int = 0, every: int = 21):
    """Refit every ``every`` rows from ``anchor`` on 15:30 data, but the refit row also reads
    the next row's return (a look-ahead on refit rows only)."""

    def fn(p, c):
        x = np.full(p.ret.shape, np.nan)
        for r in range(anchor, p.T - 1, every):
            if r >= 20:
                x[r : r + every] = c.r_1530[r] + p.ret[r + 1]
        return x

    return fn


def clean_refit(anchor: int = 0, every: int = 21):
    """The same schedule without the leak: the refit row uses data up to its 15:30."""

    def fn(p, c):
        x = np.full(p.ret.shape, np.nan)
        for r in range(anchor, p.T, every):
            if r >= 20:
                x[r : r + every] = c.logp_1530[r] - p.logp[r - 20]
        return x

    return fn


# --------------------------------------------------------------------------- rows and t0


def test_block_covers_two_refit_periods_around_a_boundary():
    b = leak.block_rows(400)
    assert b == list(range(251, 293))  # one row before 252 (= 12 x 21 = 4 x 63)
    for T in (300, 400, 700, 1300):
        b = leak.block_rows(T)
        assert len(b) == 42 and np.all(np.diff(b) == 1) and b[0] >= T // 2
        assert {t % 21 for t in b} == set(range(21))  # every residue, twice
    assert leak.block_rows(60, length=42) == list(range(30, 60))  # second half is shorter
    assert leak.block_rows(400, length=0) == []


def test_future_t0s_sit_on_and_around_boundaries():
    t0s = leak.future_t0s(400)
    assert 360 in t0s
    for b in (252, 315, 357):  # 252-, 63- and 21-row boundaries
        assert {b - 1, b, b + 1} <= set(t0s)
    t1 = leak.future_t0s(400, start_row=37)  # and counted from start_row
    assert {37 + 21 * 15 - 1, 37 + 21 * 15, 37 + 21 * 15 + 1} <= set(t1)
    assert all(200 <= t < 399 for t in t1)


def test_synthetic_sessions_are_nyse_trading_days():
    p, _, _ = leak.synthetic(T=600, N=5)
    d = p.dates
    assert d[0] == np.datetime64("2011-01-03") and np.all(np.diff(d) > np.timedelta64(0, "D"))
    assert np.is_busday(d).all()
    assert np.datetime64("2011-01-17") not in d  # Martin Luther King Jr. Day
    assert np.datetime64("2011-12-26") not in d  # Christmas observed
    y = d.astype("datetime64[Y]")
    assert (y == np.datetime64("2011", "Y")).sum() == 252  # NYSE sessions in 2011


# --------------------------------------------------------------------------- same-day leaks


def test_the_old_random_rows_miss_the_refit_row_leak(data):
    """What the review found: 10 random rows (no block) often miss it."""
    p, snap, fd = data
    missed = 0
    for s in SEEDS:
        try:
            leak.assert_no_same_day_leak(refit_close(), p, snap, fd, rows=10, block=0,
                                         rng_seed=s)  # fmt: skip
            missed += 1
        except AssertionError:
            pass
    assert missed >= 5


@pytest.mark.parametrize("anchor", [0, 10, 20, 37])
def test_a_leak_on_refit_rows_fails_the_same_day_test_for_every_seed(data, anchor):
    p, snap, fd = data
    for s in SEEDS:
        with pytest.raises(AssertionError, match="full-day"):
            leak.assert_no_same_day_leak(refit_close(anchor), p, snap, fd, rows=0, rng_seed=s)


@pytest.mark.parametrize("anchor", [0, 10, 20])
def test_a_next_row_read_on_refit_rows_fails_the_same_day_test(data, anchor):
    """Perturbing row r + 1 moves the score of a refit row r that reads it: the block of
    consecutive rows catches a one-row look-ahead wherever the schedule is anchored."""
    p, snap, fd = data
    for s in SEEDS:
        with pytest.raises(AssertionError):
            leak.assert_no_same_day_leak(refit_future(anchor), p, snap, fd, rows=0, rng_seed=s)


@pytest.mark.parametrize("anchor", [0, 20])
def test_the_clean_refit_passes(data, anchor):
    p, snap, fd = data
    leak.assert_no_same_day_leak(clean_refit(anchor), p, snap, fd)
    leak.assert_no_future_rows(clean_refit(anchor), p, snap, fd)


def test_the_weights_test_covers_the_block_too(data):
    p, snap, fd = data
    a = Alpha("demo", "T", "-", "demo", refit_close())
    with pytest.raises(AssertionError, match="weights"):
        leak.assert_no_same_day_leak_weights(a, p, snap, fd, neutral="industry", rows=0)


# --------------------------------------------------------------------------- future rows


def test_one_t0_missed_the_refit_row_look_ahead(data):
    """What the review found: a single t0 at 90% of the panel (360, not a refit row)."""
    p, snap, fd = data
    for s in SEEDS:
        leak.assert_no_future_rows(refit_future(), p, snap, fd, t0=int(0.9 * p.T), rng_seed=s)


@pytest.mark.parametrize("anchor", [0, 251 % 21])
def test_a_look_ahead_on_refit_rows_fails_the_future_test_for_every_seed(data, anchor):
    """Refits anchored at 0 or one row before a boundary (``px_stat_arb``'s PA3 refits at
    251 + 21k) sit on a ``future_t0s`` row."""
    p, snap, fd = data
    for s in SEEDS:
        with pytest.raises(AssertionError, match="rows after"):
            leak.assert_no_future_rows(refit_future(anchor), p, snap, fd, rng_seed=s)


def test_the_future_test_anchors_at_start_row(data):
    p, snap, fd = data
    with pytest.raises(AssertionError, match="rows after"):
        leak.assert_no_future_rows(refit_future(37), p, snap, fd, start_row=37)


def test_the_future_test_returns_its_t0_and_accepts_a_list(data):
    p, snap, fd = data

    def fn(p_, c):
        return -ops.delay(p_.ret, 1)

    assert leak.assert_no_future_rows(fn, p, snap, fd) == leak.future_t0s(p.T)
    assert leak.assert_no_future_rows(fn, p, snap, fd, t0=300) == [300]
    assert leak.assert_no_future_rows(fn, p, snap, fd, t0=[310, 290]) == [290, 310]


# --------------------------------------------------------------------------- check_alpha


def test_check_alpha_passes_a_clean_alpha():
    assert leak.check_alpha(lambda p, c: -c.r_1530, T=300, N=20, T_long=1100, N_long=10) == []


def test_check_alpha_reports_each_failed_check():
    out = leak.check_alpha(refit_future(), T=300, N=20, lookback=False)
    assert [m.split(":")[0] for m in out] == ["same_day", "future_rows"]

    def expanding(p, c):
        return np.cumsum(np.nan_to_num(c.lr), axis=0) / np.arange(1, p.T + 1)[:, None]

    out = leak.check_alpha(expanding, same_day=False, future=False, T_long=1100, N_long=10)
    assert len(out) == 1 and out[0].startswith("lookback:") and "1008 sessions" in out[0]


def test_check_alpha_reports_untestable_and_errors():
    out = leak.check_alpha(lambda p, c: np.full(p.ret.shape, np.nan), T=200, N=10,
                           lookback=False)  # fmt: skip
    assert out and all("untestable on synthetic data" in m for m in out)

    def broken(p, c):
        raise KeyError("needs a table")

    out = leak.check_alpha(broken, T=200, N=10, lookback=False)
    assert out == ["same_day: error: KeyError: 'needs a table'",
                   "future_rows: error: KeyError: 'needs a table'"]  # fmt: skip


def test_check_alpha_calls_a_score_constant_across_names_untestable():
    """An alpha built on an event table with no rows for the synthetic ids scores 0 everywhere:
    every check would pass on it without testing anything, so each reports it untestable
    (2026-12-18). A score that does vary is still tested."""
    out = leak.check_alpha(lambda p, c: np.zeros(p.ret.shape), T=300, N=20, T_long=1100,
                           N_long=10)  # fmt: skip
    assert [m.split(":")[0] for m in out] == ["same_day", "future_rows", "lookback"]
    assert all("untestable on synthetic data" in m and "varies across names" in m for m in out)

    # one name off the constant (here reading the next day's return) makes it testable, and
    # the leak is caught
    def leaky(p, c):
        s = np.zeros(p.ret.shape)
        s[:-1, 0] = np.nan_to_num(p.ret[1:, 0])
        return s

    out = leak.check_alpha(leaky, T=300, N=20, lookback=False)
    assert out and not any("untestable" in m for m in out)


def test_check_alpha_refuses_writes_into_the_data_root(tmp_path, monkeypatch):
    from veyra import config

    monkeypatch.setattr(config, "DATA_DIR", tmp_path)

    def writes(p, c):
        (tmp_path / "cache.npy").write_bytes(b"x")
        return -c.r_1530

    out = leak.check_alpha(writes, T=200, N=10, future=False, lookback=False)
    assert len(out) == 1 and "PermissionError" in out[0] and "data root" in out[0]
    assert not (tmp_path / "cache.npy").exists()


def test_check_alpha_holds_only_round_2_to_the_1530_rule():
    """Earlier rounds decide at the close (exec1530 tests them at 15:30); r2 alphas at 15:30."""

    def close_rev(p, c):
        return -p.ret  # the close of t

    old = Alpha("dx_demo", "D", "-", "demo", close_rev)
    assert leak.check_alpha(old, T=200, N=10, lookback=False) == []
    new = Alpha("r2_demo", "D", "-", "demo", close_rev)
    out = leak.check_alpha(new, T=200, N=10, lookback=False)
    assert len(out) == 1 and out[0].startswith("same_day:")
    assert leak.check_alpha(old, T=200, N=10, lookback=False, same_day=True)


# --------------------------------------------------------------------------- look-back cap


def test_low_turnover_names_keep_weight_four_years_back():
    """``synthetic(low_turnover=True)``: every other name trades 0.05% of its market cap a
    day, so a turnover-decayed weight keeps about 60% after 1,008 sessions (at 2% a day it
    keeps about 1e-9, and a window past the cap went unseen). Default data unchanged."""
    p, _, fd = leak.synthetic(T=50, N=6, seed=2)
    np.testing.assert_allclose(fd["mcap"], p.dv * 50.0)
    p2, _, fd2 = leak.synthetic(T=50, N=6, seed=2, low_turnover=True)
    to = (p2.dv / fd2["mcap"])[0]
    np.testing.assert_allclose(to[0::2], 0.02)
    np.testing.assert_allclose(to[1::2], leak.LOW_TURNOVER)
    assert (1 - leak.LOW_TURNOVER) ** 1008 > 0.5 and 0.98**1008 < 1e-8


@pytest.fixture(scope="module")
def long_data():
    return {lt: leak.synthetic(T=1300, N=12, seed=1, low_turnover=lt) for lt in (False, True)}


def _bought_at(w):
    """How far the price is above what today's holders paid: the prices of the last ``w`` sessions,
    each weighed by the shares that have not changed hands since."""

    def fn(p, c):
        mc = ops.ffill(np.asarray(c.fund("mcap"), dtype=np.float64), 70)
        v = np.nan_to_num(np.clip(p.dv / mc, 0.0, 0.5))
        kept = np.cumsum(np.log1p(-v), axis=0)
        logp = np.asarray(p.logp, dtype=np.float64)
        out = np.full((p.T, p.N), np.nan)
        for t in range(w, p.T, 5):
            lo = t - w + 1
            wt = v[lo : t + 1] * np.exp(kept[t] - kept[lo : t + 1])
            gain = 1.0 - np.exp(logp[lo : t + 1] - logp[t])
            out[t] = (wt * np.maximum(gain, 0)).sum(0) / wt.sum(0)
        return ops.ffill(out, 4)

    return fn


def test_a_turnover_decayed_window_past_the_cap_fails_on_low_turnover_data(long_data):
    """With 1,260 sessions: on the 2%-a-day data the lots past the cap carry no weight and it
    passes; on the low-turnover data it fails. A window of 935 passes on both."""
    p2 = _bought_at

    for lt, (p, snap, fd) in long_data.items():
        with np.errstate(all="ignore"):
            leak.assert_lookback_cap(p2(935), p, snap, fd, cuts=[100])
            if lt:
                with pytest.raises(AssertionError, match="changed"):
                    leak.assert_lookback_cap(p2(1260), p, snap, fd, cuts=[100])
            else:
                leak.assert_lookback_cap(p2(1260), p, snap, fd, cuts=[100])


def test_check_alpha_looks_back_on_low_turnover_data():
    out = leak.check_alpha(_bought_at(1260), same_day=False,
                           future=False, T_long=1300, N_long=8)  # fmt: skip
    assert len(out) == 1 and out[0].startswith("lookback:")


# --------------------------------------------------------------------------- who survives


def _tomorrow(a: np.ndarray) -> np.ndarray:
    out = np.zeros(a.shape)
    out[:-1] = a[1:]
    return out


SURVIVAL_LEAKS = {
    "has a bar tomorrow": lambda p, c: _tomorrow(np.isfinite(p.ret)),
    "a member tomorrow": lambda p, c: _tomorrow(p.member),
    "industry code of tomorrow": lambda p, c: _tomorrow(p.sic2),
    "alive at the end": lambda p, c: np.isfinite(p.ret[-1]) * np.ones((p.T, 1)),
}


def _momentum(p, c):
    return ops.ts_mean(np.nan_to_num(c.snap("r_1530")), 5)


@pytest.mark.parametrize("name", SURVIVAL_LEAKS)
def test_scores_that_know_who_survives_are_caught(data, name):
    p, snap, fd = data
    leaky = Alpha("x", "T", "-", "x", lambda p, c: _momentum(p, c) + SURVIVAL_LEAKS[name](p, c))
    leak.assert_no_future_rows(leaky, p, snap, fd)  # the missing values stay missing: missed
    with pytest.raises(AssertionError, match="names stopped after"):
        leak.assert_no_future_availability(leaky, p, snap, fd)


def test_a_clean_score_passes_the_survival_check(data):
    p, snap, fd = data
    assert leak.assert_no_future_availability(_momentum, p, snap, fd) == [int(0.9 * p.T)]
