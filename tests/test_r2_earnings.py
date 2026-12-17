"""Tests for round 2, batch 5 (``alphas.r2_earnings``): timing of every window and article,
the headline parser and the event-to-signal plumbing. Synthetic data only (headlines below
are made up)."""

from datetime import date, datetime, time

import numpy as np
import polars as pl

from veyra.research.intraday.alphas import auction as A
from veyra.research.intraday.alphas import r2_earnings as R

# --------------------------------------------------------------------------- earnings path


def test_release_anchor():
    nominal = datetime(2015, 4, 27, 16, 0)
    # no 8-K: Benzinga's time
    assert R.release_anchor(nominal, "amc", None) == nominal
    # 8-K 12 minutes later: the release is no later than Benzinga's time
    assert R.release_anchor(nominal, "amc", datetime(2015, 4, 27, 16, 12)) == nominal
    # 8-K 75 minutes later: release taken 15 minutes before the 8-K
    assert R.release_anchor(nominal, "amc", datetime(2015, 4, 27, 17, 15)) == \
        datetime(2015, 4, 27, 17, 0)  # fmt: skip
    # an 8-K before 16:00 never moves an after-close release into the session
    assert R.release_anchor(nominal, "amc", datetime(2015, 4, 27, 15, 50)) == nominal
    # before the open: an earlier 8-K wins
    bmo = datetime(2015, 4, 28, 8, 0)
    assert R.release_anchor(bmo, "bmo", datetime(2015, 4, 28, 6, 31)) == \
        datetime(2015, 4, 28, 6, 31)  # fmt: skip


def _events():
    return pl.DataFrame({
        "eid": [0, 1, 2],
        "security_id": ["X", "X", "Y"],
        "session": [date(2015, 4, 28), date(2015, 4, 29), date(2015, 4, 28)],
        "timing": ["amc", "bmo", "bmo"],
        "t_r": [datetime(2015, 4, 27, 16, 0), datetime(2015, 4, 29, 7, 0),
                datetime(2015, 4, 28, 8, 50)],
    })  # fmt: skip


def test_path_windows_never_pass_0925():
    w = R.path_windows(_events())
    for r in w.iter_rows(named=True):
        cut = datetime.combine(r["session"], time(9, 25))
        for k in ("h_b", "c_b", "p_b"):
            assert r[k] is None or r[k] <= cut
        if r["h_a"] is not None:
            assert r["h_a"] >= r["t_r"]
    r0, r1, r2 = w.rows(named=True)
    assert r0["h_a"] == datetime(2015, 4, 27, 16, 5) and r0["c_b"] == datetime(2015, 4, 27, 18, 0)
    assert r1["h_b"] == datetime(2015, 4, 29, 7, 30)
    assert r1["c_a"] is None  # 07:00 + 120 min runs past 08:55: no call window
    assert r2["h_a"] is None and r2["c_a"] is None  # released too close to the open
    assert r2["p_a"] == datetime(2015, 4, 28, 8, 55)


def test_window_vwaps_matches_brute_force():
    w = R.path_windows(_events().head(1))
    ts = [datetime(2015, 4, 27, 16, m) for m in range(0, 60)]
    ts += [datetime(2015, 4, 27, 17, m) for m in range(30, 60)]
    ts += [datetime(2015, 4, 28, 9, m) for m in range(0, 30)]
    rng = np.random.default_rng(0)
    bars = pl.DataFrame({
        "security_id": "X", "ts": ts, "px": rng.uniform(10, 11, len(ts)),
        "volume": rng.integers(100, 1000, len(ts)).astype(float),
        "trades": rng.integers(0, 3, len(ts)).astype(np.int32),
    }).with_columns(pl.col("ts").cast(pl.Datetime("us")))  # fmt: skip
    out = R.window_vwaps(bars, w).row(0, named=True)
    for k in ("h", "c", "p"):
        a, b = w[f"{k}_a"][0], w[f"{k}_b"][0]
        x = bars.filter((pl.col("ts") >= a) & (pl.col("ts") < b))
        n = x["trades"].sum()
        assert out[f"{k}_n"] == n
        exp = (x["px"] * x["volume"]).sum() / x["volume"].sum()
        assert (out[f"{k}_px"] is None) == (n < R.MIN_TRADES)
        if n >= R.MIN_TRADES:
            assert np.isclose(out[f"{k}_px"], exp)
    # the 09:25 bar is never used, nor anything after
    late = bars.with_columns(pl.when(pl.col("ts") >= datetime(2015, 4, 28, 9, 25))
                             .then(pl.lit(1e6)).otherwise(pl.col("px")).alias("px"))  # fmt: skip
    assert R.window_vwaps(late, w)["p_px"][0] == out["p_px"]


def test_path_class_and_call_disagree():
    t = pl.DataFrame({
        "h": [2.0, 2.0, 2.0, -3.0, None], "later": [1.0, -1.5, 0.2, 2.0, 1.0],
        "c": [2.0, -1.5, 0.5, 2.0, 1.0], "cv_adv": [0.01, 0.01, 0.01, 0.0001, 0.01],
    })  # fmt: skip
    p = R.path_class(t)["path"].to_list()
    assert p == ["confirmed", "rejected", "middle", "rejected", "na"]
    d = R.call_disagree(t)
    assert d.height == 1 and d["side"][0] == -1  # the second row; the fourth fails volume


# --------------------------------------------------------------------------- headlines


def test_parse_rating():
    p = R.parse_rating("Alpha Securities Upgrades Foo Corp to Buy, Raises PT to $50.00")
    assert p["broker"] == "alpha" and p["action"] == 1 and p["pt_dir"] == 1
    assert p["pt_new"] == 50.0 and np.isnan(p["pt_old"])
    p = R.parse_rating("Beta Bank Maintains Foo at Hold, Lowers PT from $1,200 to $1,050")
    assert p["action"] == 0 and p["pt_dir"] == -1 and (p["pt_old"], p["pt_new"]) == (1200, 1050)
    p = R.parse_rating("Gamma & Co. Downgrades Foo to Sell")
    assert p["broker"] == "gamma" and p["action"] == -1 and np.isnan(p["pt_new"])
    p = R.parse_rating("Delta Initiates Coverage On Foo at Buy, Announces $30 Price Target")
    assert p["action"] == 2 and p["pt_new"] == 30.0
    p = R.parse_rating("Epsilon Raises Foo Price Target to Street High $423 from $372")
    assert p["pt_dir"] == 1 and (p["pt_old"], p["pt_new"]) == (372, 423)
    assert R.parse_rating("Foo shares trade higher")["action"] is None


def test_broker_key():
    assert R.broker_key("JP Morgan") == R.broker_key("J.P. Morgan") == R.broker_key("JPMorgan")
    assert R.broker_key("Cowen & Co.") == R.broker_key("Cowen and Company") == "cowen"


# --------------------------------------------------------------------------- article timing

DATES = np.array(["2015-04-27", "2015-04-28", "2015-04-29", "2015-05-01", "2015-05-04"],
                 dtype="datetime64[D]")  # fmt: skip
EARLY = np.zeros(len(DATES), bool)


def _ny(*xs):
    return pl.Series([datetime(*x) for x in xs])


def test_open_session():
    s = R.open_session(_ny((2015, 4, 27, 15, 44), (2015, 4, 27, 15, 46), (2015, 4, 28, 9, 20),
                           (2015, 4, 28, 9, 21), (2015, 4, 30, 12, 0), (2015, 5, 2, 10, 0)),
                       DATES, EARLY)  # fmt: skip
    # inside d-1's session window -> not an overnight article; after 15:45 -> next open;
    # 09:20:00 still counts; a non-session day (04-30, a holiday here) or weekend -> next open
    assert s.tolist() == [-1, 1, 1, -1, 3, 4]


def test_day_session_and_last_close():
    s = R.day_session(_ny((2015, 4, 27, 15, 44), (2015, 4, 27, 15, 45), (2015, 4, 28, 3, 0)),
                      DATES, EARLY)  # fmt: skip
    assert s.tolist() == [0, 1, 1]
    lc = R.last_close_index(_ny((2015, 4, 28, 15, 59), (2015, 4, 28, 16, 0), (2015, 4, 30, 9, 0)),
                            DATES, EARLY)  # fmt: skip
    assert lc.tolist() == [0, 1, 2]


# --------------------------------------------------------------------------- signals


class _AD:
    def __init__(self, T, N):
        self.ids = [f"S{i}" for i in range(N)]
        self.earn = np.zeros((T, N), np.float32)
        self.early = np.zeros(T, bool)


def _view(T=6, N=3):
    v = object.__new__(A.View)
    v.ad = _AD(T, N)
    v.dates = np.datetime64("2015-01-05") + np.arange(T).astype("timedelta64[D]")
    v.member = np.ones((T, N), bool)
    v._cache = {"pm_gap_z": np.zeros((T, N))}
    return v


def test_to_signal_first_row_wins():
    v = _view()
    df = pl.DataFrame({"session": [date(2015, 1, 6), date(2015, 1, 6), date(2015, 1, 7)],
                       "security_id": ["S1", "S1", "S9"], "side": [1, -1, 1]})  # fmt: skip
    s = R.to_signal(v, df)
    assert s[1, 1] == 1 and s.sum() == 1  # unknown security dropped


def test_echo_signals_timing():
    v = _view()
    T, N = v.member.shape
    z = np.zeros((T, N), bool)
    P = {"neg_day": z.copy(), "pos_day": z.copy(), "dn_open": z.copy(), "up_open": z.copy(),
         "z_cc": np.zeros((T, N))}  # fmt: skip
    P["neg_day"][2, 0] = True  # trigger at the 15:45 decision of session 2
    P["dn_open"][3, 0] = True  # the echo: a downgrade usable at session 3's open
    P["dn_open"][4, 1] = True  # an unprompted downgrade
    v._cache["pm_gap_z"][3, 0] = -1.5
    s = R.echo_signals(v, P)
    leg, e1 = s["e1_down"]
    assert leg == "on" and e1[3, 0] == -1 and np.abs(e1).sum() == 1  # MOC 2 -> MOO 3
    assert s["e2_down"][1][3, 0] == 1 and np.abs(s["e2_down"][1]).sum() == 1
    e3 = s["e3_down"][1]
    assert e3[4, 1] == -1 and e3[3, 0] == 0  # the echo is prompted, not E3


def test_trailing_cut_point_in_time():
    ev = pl.DataFrame({
        "session": [date(2015, 1, 15)] * 300 + [date(2015, 2, 10)] * 300 + [date(2015, 3, 5)],
        "x": [float(i) for i in range(300)] + [1000.0] * 300 + [5.0],
    })  # fmt: skip
    q = R.trailing_cut(ev, "x", 0.5)
    assert np.isnan(q[0])  # nothing before January
    assert q[300] == ev["x"][:300].quantile(0.5)  # February sees January only
    assert q[600] > 500  # March sees January and February, not itself


def test_readthrough_sign_and_follow():
    v = _view(T=3, N=5)
    v.ad.pm_gap = np.zeros((3, 5))
    v.ad.pm_gap[1, 0] = 0.10  # the source gaps up 10%
    v.ad.pm_gap[1, 2] = 0.03  # peer 2 already made more than half of 0.25 x 10%
    v.ad.earn[1, 3] = 1  # peer 3 reports itself: skipped
    peers = {"txt10": [(0, 3, {0: [1, 2, 3, 4]})]}
    src = pl.DataFrame(
        {"session": [date(2015, 1, 6)], "d": [1], "j": [0], "driver": ["share_shift"]}
    )
    tr = R.readthrough_trades(v, src, peers)
    typed = tr.filter(pl.col("kind") == "typed").sort("j")
    untyped = tr.filter(pl.col("kind") == "untyped").sort("j")
    assert typed["j"].to_list() == [1, 2, 4] and (typed["side"] == -1).all()  # share shift
    assert untyped["j"].to_list() == [1, 4] and (untyped["side"] == 1).all()
