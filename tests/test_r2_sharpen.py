"""Timing and construction tests for ``veyra.research.intraday.alphas.r2_sharpen``."""

from __future__ import annotations

from datetime import date, datetime
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday.alphas import r2_sharpen as R

# sessions: Thu 2015-07-02, Fri 07-03 is a holiday, Mon 07-06, Tue 07-07; 07-07 an early close
DATES = np.array(["2015-07-02", "2015-07-06", "2015-07-07"], dtype="datetime64[D]")
EARLY = np.array([False, False, True])


def _day_mod(s: str) -> tuple[np.ndarray, np.ndarray]:
    t = datetime.fromisoformat(s)
    return (np.array([np.datetime64(t.date())]), np.array([t.hour * 60 + t.minute]))


@pytest.mark.parametrize(
    ("when", "session"),
    [
        ("2015-07-02 09:19", 0),  # before the 09:20 cut: that morning's auction
        ("2015-07-02 09:20", -1),  # too late for the MOO decision
        ("2015-07-02 12:00", -1),  # in session
        ("2015-07-02 15:59", -1),
        ("2015-07-02 16:00", 1),  # after the close: next session (Monday)
        ("2015-07-03 11:00", 1),  # holiday: next session
        ("2015-07-04 23:00", 1),  # weekend
        ("2015-07-06 09:00", 1),
        ("2015-07-07 13:00", -1),  # after an early close: no next session in this calendar
        ("2015-07-07 12:59", -1),
    ],
)
def test_assign_open_session(when, session):
    day, mod = _day_mod(when)
    assert R.assign_open_session(day, mod, DATES, EARLY)[0] == session


def test_assign_open_session_early_close_rolls():
    dates = np.array(["2015-11-27", "2015-11-30"], dtype="datetime64[D]")  # Black Friday
    day, mod = _day_mod("2015-11-27 13:05")
    assert R.assign_open_session(day, mod, dates, np.array([True, False]))[0] == 1
    day, mod = _day_mod("2015-11-27 12:55")
    assert R.assign_open_session(day, mod, dates, np.array([True, False]))[0] == -1


@pytest.mark.parametrize(
    ("when", "session", "bucket"),
    [
        ("2015-07-02 09:31", 0, 0),
        ("2015-07-02 10:02", 0, 6),
        ("2015-07-02 08:00", 0, -1),  # before the open: since the previous close
        ("2015-07-02 16:30", 1, -1),  # after the close: the next session's pre-open
        ("2015-07-04 10:00", 1, -1),
        ("2015-07-07 12:59", 2, 41),  # last bucket of an early close
        ("2015-07-07 13:30", -1, -1),
    ],
)
def test_place_bucket(when, session, bucket):
    day, mod = _day_mod(when)
    s, k = R.place_bucket(day, mod, DATES, EARLY)
    assert (s[0], k[0]) == (session, bucket)


def _bar(ts: str, sess: str, close: float, vol: float = 100.0, regular: bool = False) -> dict:
    return {
        "security_id": "X",
        "ts": datetime.fromisoformat(ts),
        "session_date": date.fromisoformat(sess),
        "regular": regular,
        "close": close,
        "volume": vol,
    }


def test_premarket_windows_cutoffs():
    bars = pl.DataFrame([
        _bar("2015-07-06 03:59", "2015-07-06", 9.0),  # before 04:00: ignored
        _bar("2015-07-06 04:00", "2015-07-06", 10.0),
        _bar("2015-07-06 07:59", "2015-07-06", 11.0),  # last early bar
        _bar("2015-07-06 08:00", "2015-07-06", 12.0),
        _bar("2015-07-06 09:24", "2015-07-06", 13.0),  # complete by 09:25
        _bar("2015-07-06 09:25", "2015-07-06", 99.0),  # starts at 09:25: not known by then
        _bar("2015-07-06 09:30", "2015-07-06", 98.0, regular=True),
        _bar("2015-07-06 16:00", "2015-07-06", 14.0),
        _bar("2015-07-06 19:59", "2015-07-06", 15.0),
        _bar("2015-07-06 20:00", "2015-07-07", 97.0),  # overnight bar of the next session
    ]).with_columns(pl.col("ts").dt.replace_time_zone("America/New_York"))  # fmt: skip
    out = (
        R.premarket_windows(bars)
        .filter(pl.col("session_date") == date(2015, 7, 6))
        .row(0, named=True)
    )
    assert out["early_last"] == 11.0 and out["early_vol"] == 200.0
    assert out["late_last"] == 13.0 and out["late_vol"] == 200.0
    assert out["post_last"] == 15.0 and out["post_vol"] == 200.0
    nxt = R.premarket_windows(bars).filter(pl.col("session_date") == date(2015, 7, 7))
    assert nxt.is_empty()


def test_pre_window_ends_before_publication():
    m = np.array([45.5, 10.2, 0.3, 30.0])
    lo, hi = R.pre_window(m, 30)
    assert list(lo) == [14, 0, 0, 0] and list(hi) == [44, 9, -1, 29]
    # bar i covers [i, i+1) minutes after 09:30: the last bar of the window ends by publication
    assert np.all(hi + 1 <= np.floor(m))


def test_before_counts_and_first_after():
    intra = np.zeros((1, 78, 2), np.int16)
    over = np.zeros((1, 2), np.int16)
    intra[0, 4, 0] = 1  # an item during bucket 4
    over[0, 1] = 1
    d, j = np.array([0, 0, 0]), np.array([0, 0, 1])
    k = np.array([4, 5, 4])
    assert list(R.before_counts(intra, over, d, k, j)) == [
        0,
        1,
        1,
    ]  # bucket k-1 is the last counted
    assert list(R.first_after(intra, d, k, j)) == [4, -1, -1]


def _view(T: int = 4, N: int = 3):
    ad = SimpleNamespace(
        ids=[f"S{i}" for i in range(N)], T=T, N=N,
        pm_gap=np.zeros((T, N), np.float32), spy={"close": np.full(T, 100.0)},
    )  # fmt: skip
    return SimpleNamespace(ad=ad, sig_cc=np.full((T, N), 0.01), sig_on=np.full((T, N), 0.005))


def _arrs(T: int = 4, N: int = 3, spy_last: float = 100.0):
    return {"spy_late_last": np.full(T, spy_last), "spy_early_last": np.full(T, np.nan),
            "late_vol": np.full((T, N), 5000.0)}  # fmt: skip


def test_i1_signal_agreement_and_volume():
    v = _view()
    v.ad.pm_gap[2] = [0.03, -0.03, 0.03]  # +3, -3, +3 daily sigmas at 09:25
    arrs = _arrs()
    arrs["late_vol"][2, 2] = 1000.0  # too few shares 08:00-09:25
    nd = pl.DataFrame({"d": [2, 2, 2], "security_id": ["S0", "S1", "S2"], "side": [1, 1, 1]})
    s = R.i1_signal(v, nd, arrs, 2.0)
    assert list(s[2]) == [1, 0, 0]  # S1 disagrees, S2 fails the volume filter
    assert s[[0, 1, 3]].sum() == 0
    assert list(R.i1_signal(v, nd, arrs, None)[2]) == [1, 1, 1]  # J-A at the auctions
    # the gap is SPY-relative: SPY up 3% removes S0's agreement
    v.ad.spy["close"][1] = 100.0
    assert list(R.i1_signal(v, nd, _arrs(spy_last=103.0), 2.0)[2]) == [0, 0, 0]


def test_trailing_book_excludes_same_day():
    sess = np.array(["2015-01-02", "2015-01-05", "2015-01-06", "2015-01-07"], dtype="datetime64[D]")
    t = pl.DataFrame({"session": [date(2015, 1, 2), date(2015, 1, 5), date(2015, 1, 7)],
                      "gross": [1.0, 2.0, 100.0]})  # fmt: skip
    b = R.trailing_book(t, sess, w=2)
    assert b["book2"].to_list()[2:] == [3.0, 2.0]  # 01-07's own P&L is not in its gate


def test_trigger_count_is_cumulative_to_the_bucket():
    t = pl.DataFrame({"session": [date(2015, 1, 2)] * 3, "bucket": [5, 5, 9], "x": [1, 2, 3]})
    assert R.trigger_count(t).sort("x")["trig"].to_list() == [2, 2, 3]


def test_attention_parts_are_lagged():
    T, N = 30, 2
    v = SimpleNamespace(
        ad=SimpleNamespace(rofi=np.arange(T * N, dtype=float).reshape(T, N), dv=np.ones((T, N))),
        ret=np.full((T, N), 0.01), sig_cc=np.full((T, N), 0.02), r_on=np.zeros((T, N)),
        r_id=np.zeros((T, N)),
    )  # fmt: skip
    arrs = {"retail_share": np.ones((T, N)), "wiki_jump": np.zeros((T, N))}
    p = R.attention_parts(v, arrs)
    assert np.array_equal(p["retail_oib"][5], v.ad.rofi[4])
    assert np.allclose(p["abs_ret"][5], 0.5)


def test_matched_tug_count():
    T, N = 300, 6
    rng = np.random.default_rng(0)
    v = SimpleNamespace(
        r_on=rng.normal(0, 0.01, (T, N)),
        r_id=np.zeros((T, N)),
        ret=np.zeros((T, N)),
        member=np.ones((T, N), bool),
    )
    sig = np.zeros((T, N), np.int8)
    sig[280, :2] = -1
    sig[290, 3] = -1
    m = R.matched_tug(v, sig)
    assert (m != 0).sum(axis=1)[280] == 2 and (m != 0).sum(axis=1)[290] == 1
    assert (m != 0).sum() == 3 and m.min() == -1


def test_i3_cells():
    t = pl.DataFrame({"m_z": [0.1, -0.4, 2.5, -1.5, 1.0, float("nan")]})
    assert t.with_columns(R.i3_cell().alias("c"))["c"].to_list() == [
        "fresh",
        "fresh",
        "confirmed",
        "contradicted",
        "other",
        "no window",
    ]
