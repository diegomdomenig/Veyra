from datetime import date
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import r2_flows as R


def _bdays(a: str, b: str) -> np.ndarray:
    d = np.arange(np.datetime64(a, "D"), np.datetime64(b, "D") + np.timedelta64(1, "D"))
    return d[np.is_busday(d)]


# --------------------------------------------------------------------------- calendar


def test_calendar_flags(monkeypatch, tmp_path):
    from veyra.research.intraday import calendar as CAL  # calendar() lives there now

    monkeypatch.setattr(CAL, "RUSSELL", tmp_path / "none.parquet")
    monkeypatch.setattr(CAL, "SP500", tmp_path / "none.parquet")
    s = _bdays("2014-01-01", "2014-12-31")
    s = s[s != np.datetime64("2014-04-18")]  # Good Friday: the April expiry moves to Thursday
    cal = R.calendar(s)
    get = lambda col: set(cal.filter(pl.col(col))["session"].to_list())  # noqa: E731
    assert R.third_friday(2014, 3) == date(2014, 3, 21)
    assert date(2014, 3, 21) in get("quad") and date(2014, 4, 17) in get("opex")
    assert date(2014, 4, 17) not in get("quad") and len(get("opex")) == 12 and len(get("quad")) == 4
    assert date(2014, 3, 31) in get("quarter_end") and date(2014, 2, 28) in get("msci")
    assert {date(2014, 1, 30), date(2014, 1, 31)} <= get("last2")
    assert date(2014, 1, 29) not in get("last2")
    assert date(2014, 4, 17) in get("fri")  # last session of the week of Good Friday


# --------------------------------------------------------------------------- auction holds


class _AD:
    def __init__(self, T, N):
        self.oa_vol = np.full((T, N), 1e6)
        self.ca_vol = np.full((T, N), 1e6)


def _view(T=6, N=3):
    v = object.__new__(R.A.View)
    v.ad = _AD(T, N)
    v.dates = np.datetime64("2015-01-05") + np.arange(T).astype("timedelta64[D]")
    v.member = np.ones((T, N), bool)
    v.suspect = np.zeros((T, N), bool)
    v.r_on = np.full((T, N), 0.01)
    v.r_id = np.full((T, N), 0.02)
    v.ret = (1 + v.r_on) * (1 + v.r_id) - 1
    v.close = np.full((T, N), 10.0)
    v.oa = np.full((T, N), 10.0)
    v.spy_on = np.full(T, 0.001)
    v.spy_id = np.full(T, 0.0)
    v.spy_cc = (1 + v.spy_on) * (1 + v.spy_id) - 1
    v._cache = {"dv_rank": np.zeros((T, N))}
    return v


def test_hold_returns_all_entry_exit_pairs():
    v = _view()
    j = np.array([0])
    on, id_ = 1.01, 1.02
    cases = {("close", "open", 1, 2): on - 1,  # MOC d1 -> MOO d2
             ("close", "close", 1, 3): (on * id_) ** 2 - 1,
             ("open", "close", 2, 2): id_ - 1,  # same session
             ("open", "open", 1, 3): (id_ * on) ** 2 - 1,
             ("open", "close", 1, 3): id_ * (on * id_) ** 2 - 1}  # fmt: skip
    for (en, ex, a, b), want in cases.items():
        r, h = R.hold_returns(v, np.array([a]), np.array([b]), j, en, ex)
        assert np.isclose(r[0], want), (en, ex)
    v.ret[2, 1] = np.nan  # a missing bar inside the hold invalidates it, not later holds
    del v._cum_ret  # the cumulative sums are cached on the view
    r, _ = R.hold_returns(v, np.array([1, 3]), np.array([3, 5]), np.array([1, 1]), "close", "close")
    assert np.isnan(r[0]) and np.isfinite(r[1])


def test_hold_log_validity_costs_and_filter():
    v = _view()
    cm = C.CostModel()
    tl = R.hold_log(v, [1, 1, 2], [1, 2, 2], [0, 0, 1], [1, 1, -1], "close", "open", cm=cm)
    assert tl.height == 1  # close -> open needs d1 > d0
    tl = R.hold_log(v, [2, 2], [2, 2], [0, 1], [1, -1], "open", "close", cm=cm)
    assert tl.height == 2 and np.allclose(tl["cost_hedge"], 0.0)  # balanced: no hedge
    assert np.allclose(tl["gross"], [0.02, -0.02])
    tl = R.hold_log(v, [2], [2], [0], [1], "open", "close", cm=cm)
    assert np.isclose(tl["cost"][0], 4e-4)  # 2 sides + the hedge's 2 sides
    v.r_id[3, 2] = 0.5  # unrecorded corporate action: dropped
    assert R.hold_log(v, [3], [3], [2], [1], "open", "close").height == 0
    v.ad.ca_vol[:] = 100.0  # $1,000 auction: capped
    assert R.hold_log(v, [3], [4], [0], [1], "close", "open")["capped"][0]


# --------------------------------------------------------------------------- point in time


def test_sp500_events_point_in_time(monkeypatch, tmp_path):
    p = tmp_path / "sp.parquet"
    pl.DataFrame({
        "security_id": ["A", "B", "C", "C"], "action": ["add", "delete", "add", "delete"],
        "trade_day": [date(2015, 1, 7), date(2015, 1, 7), date(2015, 1, 8), date(2015, 1, 8)],
        "effective": [date(2015, 1, 8), date(2015, 1, 8), date(2015, 1, 9), date(2015, 1, 9)],
        "known": [date(2015, 1, 6), date(2015, 1, 8), date(2015, 1, 6), date(2015, 1, 6)],
    }).write_parquet(p)  # fmt: skip
    monkeypatch.setattr(R, "SP500", p)
    v = _view()
    v.ad.ids = ["A", "B", "C"]
    e = R.sp500_events(v).sort("security_id")
    assert e["security_id"].to_list() == ["A", "B"]  # C is a rename (add and delete)
    assert e["pit"].to_list() == [True, False]  # B known only after its trade day
    assert e["flow"].to_list() == [1, -1] and e["r_td"].to_list() == [2, 2]


def test_share_change_takes_out_splits():
    T, N = 6, 1
    shares = np.array([[100.0], [100.0], [100.0], [210.0], [210.0], [210.0]])
    since = np.array([[0], [0], [0], [3], [3], [3]])
    split = np.ones((T, N))
    split[2, 0] = 2.0  # 2:1 split at row 2, before the new count (row 3)
    v = SimpleNamespace(dates=np.datetime64("2020-01-06", "D") + np.arange(T),
                        ad=SimpleNamespace(ids=["X@1"]))  # fmt: skip
    ds = R.share_change(v, np.array([4]), np.array([1]), shares, since, split)
    assert np.isclose(ds[0, 0], 210 / 200 - 1)
    since[1, 0] = -1
    assert np.isnan(R.share_change(v, np.array([4]), np.array([1]), shares, since, split)[0, 0])


def test_vol_control_exposure_uses_lagged_returns():
    rng = np.random.default_rng(1)
    r = rng.normal(0, 0.01, 300)
    e = R.vol_control_exposure(r, lag=2)
    r2 = r.copy()
    r2[250:] *= 5  # a later shock moves exposure only from row 252
    e2 = R.vol_control_exposure(r2, lag=2)
    assert np.allclose(e[:252], e2[:252], equal_nan=True) and not np.isclose(e[252], e2[252])
    assert np.nanmax(e) <= 1.5


def test_pit_top_uses_earlier_events_only():
    dec = np.repeat(np.arange(10), 30)
    x = np.tile(np.arange(30, dtype=float), 10)
    top = R.pit_top(dec, x, 0.8, window=5, min_n=30)
    assert not top[dec == 0].any()  # nothing earlier
    x2 = x.copy()
    x2[dec == 9] += 1000  # the same session's values never set its own threshold
    assert (R.pit_top(dec, x2, 0.8, 5, 30)[dec < 9] == top[dec < 9]).all()
    assert R.pit_top(dec, x2, 0.8, 5, 30)[dec == 9].all()


def test_low_vol_targets_through_reference_row():
    rng = np.random.default_rng(2)
    T, N = 300, 20
    ret = rng.normal(0, 1, (T, N)) * np.linspace(0.005, 0.03, N)
    mem = np.ones((T, N), bool)
    w = R.low_vol_targets(np.arange(T), ret, mem, np.array([260]), "lowvol", n=5)
    assert set(np.flatnonzero(w[0])) == set(range(5)) and np.isclose(w[0].sum(), 1)
    ret2 = ret.copy()
    ret2[261:] *= 100
    assert np.allclose(w, R.low_vol_targets(np.arange(T), ret2, mem, np.array([260]), "lowvol", 5))
    ir = R.index_returns(np.full((T, N), 0.01), np.array([260]), w)
    assert np.isnan(ir[260]) and np.allclose(ir[261:], 0.01)


# --------------------------------------------------------------------------- ETF legs and pin


def _etf_days():
    return pl.DataFrame({
        "session": [date(2015, 1, 5), date(2015, 1, 6)], "ticker": ["SPY", "SPY"],
        "v1530": [100.0, 100.0], "c1555": [100.0, 100.0], "ca": [101.0, 99.0],
        "oa_next": [102.0, 99.0], "div_next": [0.5, 0.0], "v0935_next": [101.0, 99.0],
        "hs": [0.26e-4, 0.26e-4],
    })  # fmt: skip


def test_etf_trades_legs_and_costs():
    d = _etf_days()
    cm = C.CostModel()
    t = R.etf_trades(d, pl.Series([1, -1]), "1530_close", cm)
    assert np.allclose(t["gross"], [0.01, 0.01])
    assert np.allclose(t["cost"], 0.26e-4 + 0.2e-4 + 1e-4)
    t = R.etf_trades(d, pl.Series([1, 0]), "close_open", cm)
    assert t.height == 1 and np.isclose(t["gross"][0], 102.5 / 101 - 1)  # with the dividend
    assert np.isclose(t["cost"][0], 2e-4)
    with pytest.raises(ValueError):
        R.etf_trades(d, pl.lit(1), "nope", cm)


def test_pin_signal_uses_prices_to_decision_only():
    D, N = 2, 3
    close = np.full((D, B.NB, N), 100.0)
    k = B.bucket_of("14:00")
    close[:, k, :] = [[99.6, 100.3, 103.0], [99.6, 100.3, 103.0]]
    data = {"close": close}
    b = B.Bars(2015, np.array(["2015-01-16", "2015-01-23"], dtype="datetime64[D]"),
               ["a", "b", "c"], np.array([0, 1, 2]), {}, np.zeros(D, bool), data)  # fmt: skip
    sig = R.pin_signal({date(2015, 1, 16)})(b, None)
    assert sig[0, k].tolist() == [1, -1, 0]  # toward 100; 103 is too far
    assert (sig[1] == 0).all() and (np.delete(sig[0], k, axis=0) == 0).all()
    close[:, k + 1 :, :] = 50.0  # later prices change nothing
    assert (R.pin_signal({date(2015, 1, 16)})(b, None) == sig).all()


def test_panel_arrays_come_from_the_auction_dataset():
    """Not from a panel or fundamentals folder looked for by an old name."""
    v = _view()
    v.ad.mcap, v.ad.split = np.full((6, 3), 5.0, np.float32), np.ones((6, 3), np.float32)
    got = R.panel_slice(v, ("mcap", "split"))
    assert (
        got["mcap"].dtype == np.float64 and (got["mcap"] == 5).all() and (got["split"] == 1).all()
    )
    with pytest.raises(AttributeError):
        R.panel_slice(v, ("other",))


def test_russell_migrations_banding(monkeypatch, tmp_path):
    p = tmp_path / "ru.parquet"
    pl.DataFrame({"recon": ["2015-06", "2016-06"], "rank_day": [date(2015, 1, 6), date(2015, 1, 8)],
                  "effective": [date(2015, 1, 7), date(2015, 1, 9)]}).write_parquet(p)  # fmt: skip
    monkeypatch.setattr(R, "RUSSELL", p)
    v = _view(T=6, N=4)
    v.ad.primary = np.ones((6, 4))
    mcap = np.zeros((6, 4))
    mcap[1] = [40, 30, 20, 10]  # ranks 1-4: brk 2 -> {0, 1} in the large-cap index
    mcap[3] = [40, 10, 30, 20]  # name 1 to rank 4 (beyond band 3): down; name 2 to rank 2
    m = R.russell_migrations(v, mcap, brk=2, band=(1, 3))
    assert m.sort("col").select("col", "flow").rows() == [(1, 1)]  # name 2 not above rank 1
