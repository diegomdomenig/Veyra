"""Point-in-time checks for the FL daily-idea builders (dx/_fl_data.py, dx/_fl_own.py,
dx/fl_short.py, dx/fl_own.py, dx/fl_flow.py) on small synthetic panels."""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research.panel import Panel


def _panel(T: int = 40, N: int = 4, start: str = "2015-03-02") -> Panel:
    dates = np.busday_offset(np.datetime64(start, "D"), np.arange(T), roll="forward")
    rng = np.random.default_rng(0)
    ret = rng.normal(0, 0.01, (T, N))
    close = 100 * np.exp(np.cumsum(np.log1p(ret), axis=0))
    mem = np.ones((T, N), bool)
    f32 = np.float32
    return Panel(
        dates=dates.astype("datetime64[D]"), ids=[f"S{i}@2004-01-02" for i in range(N)],
        ret=ret, logp=np.cumsum(np.log1p(ret), axis=0), dv=np.full((T, N), 1e7),
        suspect=np.zeros((T, N), bool), member=mem, primary=mem,
        sic2=np.full((T, N), 10, np.int16), cik=[str(i) for i in range(N)],
        formation=np.zeros(T, bool), open=close.astype(f32), high=close.astype(f32),
        low=close.astype(f32), close=close.astype(f32), vwap=close.astype(f32),
        volume=np.full((T, N), 1e5, f32), trades=np.full((T, N), 100.0, f32),
        split=np.ones((T, N), f32), div=np.zeros((T, N), f32),
        r_on=np.zeros((T, N)), r_id=ret, r_vwap=ret,
    )  # fmt: skip


def test_lay_and_lag_known():
    from veyra.research.alphas.dx import _fl_data as D

    p = _panel()
    df = pl.DataFrame({
        "security_id": [p.ids[1], p.ids[1], p.ids[2], "XX@2004-01-02"],
        "date": [p.dates[5].item(), p.dates[5].item(), p.dates[7].item(), p.dates[3].item()],
        "v": [1.0, 2.0, 5.0, 9.0],
    })  # fmt: skip
    a = D.lay(p, df, ["v"], "date", agg="sum")["v"]
    assert a[5, 1] == 3.0 and a[7, 2] == 5.0
    assert np.isfinite(a).sum() == 2  # unknown security dropped
    b = D.lag_known(a)  # day d's FINRA value is usable on the next session only
    assert np.isnan(b[5, 1]) and b[6, 1] == 3.0


def test_memo_is_per_panel():
    """Per-process intermediates (peer graphs, event tables) are not reused across panels:
    they used to sit in module dicts under a constant key, so a second panel in the same
    process got the first panel's graph."""
    from veyra.research.alphas.dx import _fl_data as D

    p1, p2 = _panel(N=4), _panel(N=5)
    assert D.memo(p1, "t_memo", lambda: p1.N) == 4
    assert D.memo(p2, "t_memo", lambda: p2.N) == 5
    assert D.memo(_panel(N=4), "t_memo", lambda: -1) == 4  # same sessions and ids: reused


def test_finra_known_is_next_session():
    """The FINRA file's ``known`` is the session after ``date`` (what lag_known assumes)."""
    from veyra.research.alphas.dx import _fl_data as D

    f = D.FINRA_DIR / "2015.parquet"
    if not f.exists():
        pytest.skip("no FINRA data")
    d = pl.read_parquet(f, columns=["date", "known"]).unique().sort("date")
    cal = np.array(sorted(set(d["date"].to_list()) | set(d["known"].to_list())),
                   dtype="datetime64[D]")  # fmt: skip
    dd = d["date"].to_numpy().astype("datetime64[D]")
    kk = d["known"].to_numpy().astype("datetime64[D]")
    assert (kk > dd).all()
    # known is the next trading date in the file's own calendar
    nxt = cal[np.searchsorted(cal, dd, side="right")]
    assert (nxt == kk).mean() > 0.99


def test_rule201_events_reference_close(monkeypatch):
    from veyra.research.alphas.base import Ctx
    from veyra.research.alphas.dx import _fl_data as D
    from veyra.research.alphas.dx import fl_short as S

    p = _panel()
    p.close[:] = 100.0
    low = np.full((p.T, p.N), 99.0)
    low[10, 0] = 89.9  # trigger (-10.1%)
    low[10, 1] = 91.0  # near miss (-9%)
    low[10, 2] = 93.0  # neither (-7%)
    p.split[12, 3] = 2.0  # 2-for-1 split: reference close 50
    low[12, 3] = 45.5  # -9% against the adjusted reference: near miss, not a -54% trigger
    monkeypatch.setattr(D, "trades", lambda p_, col: low)
    c = Ctx(p)
    ev = S.rule201_events(p, c)
    assert ev[10, 0] == 1 and ev[10, 1] == -1 and ev[10, 2] == 0
    assert ev[12, 3] == -1
    assert np.isnan(ev[0]).all()  # no previous close
    held = S._s6(p, c, 2)
    assert held[10, 0] == 1 and held[11, 0] == 1 and held[12, 0] == 0
    assert held[9, 0] == 0  # nothing before the event


def test_s2_s3_signals_use_only_known_finra(monkeypatch):
    """A FINRA value of day d may move the signal from row d+1 on, never on row d."""
    from veyra.research.alphas.base import Ctx
    from veyra.research.alphas.dx import _fl_data as D
    from veyra.research.alphas.dx import fl_short as S

    p = _panel(T=120, N=30)
    p.ret[100, 7] = -0.05  # a down day, so S3 counts the shock
    rng = np.random.default_rng(1)
    sv = rng.uniform(0.3, 0.6, (p.T, p.N)) * 1e5
    tv = np.full((p.T, p.N), 1e5)

    def finra(p_, col):
        return {"short_volume": sv, "total_volume": tv}[col]

    trade_cols = {
        "retail_buy_volume": rng.uniform(0, 1e4, (p.T, p.N)),
        "retail_sell_volume": rng.uniform(0, 1e4, (p.T, p.N)),
        "trf_volume_share": rng.uniform(0.2, 0.5, (p.T, p.N)),
    }
    monkeypatch.setattr(D, "finra", finra)
    monkeypatch.setattr(D, "trades", lambda p_, col: trade_cols[col])
    monkeypatch.setattr(D, "cached", lambda p_, name, fn: np.asarray(fn(), dtype=np.float64))
    base2 = S._s2(p, Ctx(p), 5)
    base3 = S._s3(p, Ctx(p), 5)
    sv[100, 7] *= 1.8  # shock on day 100
    s2 = S._s2(p, Ctx(p), 5)
    s3 = S._s3(p, Ctx(p), 5)
    for a, b in ((base2, s2), (base3, s3)):
        assert np.allclose(np.nan_to_num(a[:101]), np.nan_to_num(b[:101]))
        assert not np.allclose(np.nan_to_num(a[101]), np.nan_to_num(b[101]))


def test_quarter_end_and_rebalance_rows():
    from veyra.research.alphas.dx import fl_flow, fl_own

    p = _panel(T=400, N=2, start="2015-01-02")
    qe = fl_own.quarter_end_rows(p)
    d = p.dates[qe].astype(str).tolist()
    assert d[:3] == ["2015-03-31", "2015-06-30", "2015-09-30"]
    rr = fl_flow.rebalance_rows(p)
    assert p.dates[rr].astype(str).tolist()[:4] == ["2015-03-20", "2015-06-19", "2015-09-18",
                                                     "2015-12-18"]  # fmt: skip


def test_o1_long_before_short_after(monkeypatch):
    from veyra.research.alphas.base import Ctx
    from veyra.research.alphas.dx import _fl_own as O
    from veyra.research.alphas.dx import fl_own

    p = _panel(T=120, N=5, start="2015-02-02")
    monkeypatch.setattr(O, "hf_share", lambda p_: np.full((p.T, p.N), 0.1))
    x = fl_own._o1(p, Ctx(p), 1)
    qe = fl_own.quarter_end_rows(p)[0]
    assert (x[qe - 1] >= 0).all() and (x[qe - 1] > 0).any()
    assert (x[qe] <= 0).all() and (x[qe] < 0).any()
    assert (x[qe - 2] == 0).all() and (x[qe + 1] == 0).all()


def test_lay_quarters_starts_at_snapshot():
    from veyra.links import ownership
    from veyra.research.alphas.dx import _fl_own as O

    p = _panel(T=300, N=3, start="2015-01-02")
    q = date(2015, 3, 31)
    df = pl.DataFrame({"security_id": [p.ids[0]], "period": [q], "v": [0.5]})
    a = O.lay_quarters(p, df, "v")
    snap = np.datetime64(ownership.snapshot_date(q), "D")
    first = int(np.flatnonzero(np.isfinite(a[:, 0]))[0])
    assert p.dates[first] >= snap and p.dates[first - 1] < snap


def test_hf_filers_pre_2011_private_fund():
    from veyra.research.alphas.dx import _fl_own as O

    if not O.ADV_CLASS.exists():
        pytest.skip("no ADV classification")
    h = O.hf_filers()
    assert {"filer_cik", "period", "hf"} <= set(h.columns)
    assert h.group_by("filer_cik", "period").len()["len"].max() == 1


def test_fomc_cycle_week_uses_return_day(monkeypatch, tmp_path):
    from veyra.research.alphas.dx import fl_calendar as F

    pl.DataFrame({
        "meeting_end": [date(2015, 3, 18)], "type": ["meeting"],
    }).write_parquet(tmp_path / "fomc.parquet")  # fmt: skip
    monkeypatch.setattr(F, "MACRO", tmp_path)
    p = _panel(T=20)  # 2015-03-02 ...
    wk = F.fomc_cycle_week(p)
    d = p.dates.astype("datetime64[D]")
    # row of 2015-03-16: return day 03-17 is day -1 -> week 0
    assert wk[np.flatnonzero(d == np.datetime64("2015-03-16"))[0]] == 0
    # before that the return day precedes the meeting's eve -> no meeting yet
    assert wk[np.flatnonzero(d == np.datetime64("2015-03-13"))[0]] == -1
    # return day 03-23 is day 5 -> week 0; return day 03-24 is day 6 -> week 1
    assert wk[np.flatnonzero(d == np.datetime64("2015-03-20"))[0]] == 0
    assert wk[np.flatnonzero(d == np.datetime64("2015-03-23"))[0]] == 1


def test_r4_betas_cover_the_sessions_after_the_last_statement(monkeypatch, tmp_path):
    """R4's beta over the last n statement days applies from the session after the latest
    statement until the next one, including after the panel's last statement (those rows
    used to stay NaN), and never on the statement day itself."""
    from veyra.research.alphas.base import Ctx
    from veyra.research.alphas.dx import _fl_data as D
    from veyra.research.alphas.dx import fl_calendar as F
    from veyra.research.alphas.dx import fl_flow

    p = _panel(T=60, N=3)
    sd = p.dates[[5, 15, 25, 35]].astype("datetime64[D]").astype(object).tolist()
    pl.DataFrame({"statement_date": sd}).write_parquet(tmp_path / "fomc.parquet")
    monkeypatch.setattr(F, "MACRO", tmp_path)
    tlt = np.random.default_rng(2).normal(0, 0.01, p.T)
    monkeypatch.setattr(fl_flow, "etf_returns", lambda p_: {"TLT": tlt})
    monkeypatch.setattr(D, "cached", lambda p_, name, fn: np.asarray(fn(), dtype=np.float64))
    x = F._r4(p, Ctx(p), 2)
    assert np.isnan(x[:16]).all()  # two statements are known from the session after row 15
    assert np.allclose(x[16], x[25]) and not np.allclose(x[25], x[26])  # new beta from 26
    assert np.isfinite(x[36:]).all()


def test_two_hop_removes_first_order_and_self():
    from veyra.research import relations as R
    from veyra.research.alphas.dx import fl_links as L

    # 0->1, 1->2, 2->0, 0->2: two-hop from 0 is {2 (via 1), 0 (via 2)} -> 2 is first-order
    # and 0 is self, so nothing; from 1: 1->2->0; from 2: 2->0->1 (2->0->2 is self)
    seg = R.Segment(0, 5, np.array([0, 0, 1, 2]), np.array([1, 2, 2, 0]), np.ones(4))
    g2 = L.two_hop(R.Graph("t", 3, [seg]), 10)
    s = g2.segments[0]
    assert set(zip(s.src.tolist(), s.dst.tolist(), strict=True)) == {(1, 0), (2, 1)}


def test_dividend_legs_start_at_known_row():
    from veyra.research.alphas.dx import fl_div as F

    p = _panel(T=30, N=2)
    # ex-date row 20; declared so that it is usable from row 17 -> pre leg (rows 14..18)
    # is cut to rows 17..18
    out = F._paint(p, np.array([14]), np.array([19]), np.array([1]), np.array([0.01]),
                   np.array([17]))  # fmt: skip
    assert np.flatnonzero(out[:, 1]).tolist() == [17, 18]
    assert not out[:, 0].any()


def test_sp500_members_pit_ignores_future_changes(monkeypatch, tmp_path):
    from veyra.research.alphas.dx import fl_events as E

    p = _panel(T=30, N=3)
    d = p.dates.astype("datetime64[D]")
    day = d[20].astype(object)
    pl.DataFrame({
        "security_id": [p.ids[0]], "action": ["add"], "known": [day], "effective": [day],
    }).write_parquet(tmp_path / "sp.parquet")  # fmt: skip
    monkeypatch.setattr(E, "SP500", tmp_path / "sp.parquet")
    mcap = np.tile(np.array([3.0, 2.0, 1.0]), (30, 1))
    mem = E.sp500_members_pit(d, list(p.ids), mcap, size=1)
    # before its addition is public, name 0 is filled by market cap like any other name
    # (no knowledge that it will be added); afterwards it is a member from the change
    assert mem[:20, 0].all() and not mem[:20, 1:].any()
    mem2 = E.sp500_members_pit(d, list(p.ids), mcap[:, ::-1].copy(), size=1)
    assert not mem2[:20, 0].any() and mem2[:20, 2].all()  # biggest unknown name filled
    assert mem2[20:, 0].all()
    # a column that is not in the universe yet neither is a member nor takes a place
    among = np.ones((30, 3), bool)
    among[:10, 0] = among[25:, 0] = False
    mem3 = E.sp500_members_pit(d, list(p.ids), mcap, size=1, among=among)
    assert mem3[:10, 1].all() and mem3[10:25, 0].all() and mem3[25:, 1].all()
    assert (mem3.sum(1) == 1).all()


# --------------------------------------------------------------------------- decision 12


def test_period_to_date_float32_matches_float64():
    """F5 and F6 sum returns from the start of each quarter or year: per period, in double
    precision. The whole-panel float32 running sum it replaces drifted by more than 1e-6."""
    from veyra.research.alphas.dx import fl_calendar as FC

    rng = np.random.default_rng(1)
    T, N = 5000, 50
    lr32 = rng.normal(0, 0.02, (T, N)).astype(np.float32)
    lr32[rng.random((T, N)) < 0.02] = np.nan
    lr64 = lr32.astype(np.float64)
    first = np.arange(0, T, 63)
    got = FC.period_to_date(lr32, first)
    want = FC.period_to_date(lr64, first)
    assert got.dtype == np.float64
    np.testing.assert_allclose(got, want, rtol=1e-6, atol=1e-12)
    # a direct per-quarter sum
    q = first[40]
    np.testing.assert_allclose(got[q + 10], np.nansum(lr64[q : q + 11], axis=0), rtol=1e-12)
    # the old way: one float32 running sum over the panel, differenced at each period start
    cum = np.cumsum(np.where(np.isfinite(lr32), lr32, np.float32(0)), axis=0)
    old = np.concatenate([cum[f0:f1] - (cum[f0 - 1] if f0 else 0)
                          for f0, f1 in zip(first, np.r_[first[1:], T], strict=True)])  # fmt: skip
    assert np.abs(old - want).max() > 1e-6 > np.abs(got - want).max()


def test_nowcast_scale_reads_at_most_four_years(monkeypatch):
    """R10: the GDPNow sums are scaled by their RMS over the last 1,008 - w sessions (it was
    an expanding RMS from the first nowcast): revisions more than 1,008 sessions back no
    longer change the score."""
    from veyra.research.alphas.base import Ctx
    from veyra.research.alphas.dx import fl_calendar as FC

    T, N, w = 2600, 3, 21
    p = _panel(T=T, N=N, start="2010-01-04")
    rng = np.random.default_rng(2)
    rev = np.where(rng.random(T) < 0.3, rng.normal(0, 0.3, T), 0.0)
    rev[:50] = np.nan  # before the first nowcast
    beta = rng.normal(0, 1, (T, N))

    def run(r):
        monkeypatch.setattr(FC, "nowcast_revisions", lambda p_: r)
        c = Ctx(p)
        c._cache["fl_r10_beta"] = beta
        return FC._r10(p, c, w)

    a = run(rev)
    b_rev = rev.copy()
    cut = 300
    b_rev[:cut] = rng.normal(0, 3.0, cut)  # much larger old revisions
    b = run(b_rev)
    np.testing.assert_allclose(b[cut + 1008 :], a[cut + 1008 :], rtol=1e-9)
    assert not np.allclose(b[cut + 500 : cut + 900], a[cut + 500 : cut + 900])
    # inside the first 1,008 - w sessions the rolling RMS is the old expanding one
    s = FC.ops.ts_sum(rev[:, None], w, w)[:, 0]
    sd = np.sqrt(np.nancumsum(s**2) / np.maximum(np.cumsum(np.isfinite(s)), 1))
    t = 900
    np.testing.assert_allclose(a[t], beta[t] * s[t] / sd[t], rtol=1e-9)


def test_filer_quarter_returns_float32_matches_float64(monkeypatch, tmp_path):
    """O7: quarter returns from a whole-history running sum of the float32 panel's relative
    log returns, now summed in double precision."""
    from veyra.research.alphas.dx import _fl_data as D
    from veyra.research.alphas.dx import _fl_own as O
    from veyra.research.alphas.rx import _own_build as b

    T, N = 5000, 6
    p = _panel(T=T, N=N, start="2004-01-02")
    rng = np.random.default_rng(3)
    rel32 = rng.normal(0, 0.02, (T, N)).astype(np.float32)
    periods = [date(2004, 1, 1) + (np.timedelta64(91 * i, "D")).item() for i in range(70)]
    win = [(q, 63 * i + 5, 63 * (i + 1) + 5) for i, q in enumerate(periods) if 63 * (i + 1) + 5 < T]
    pos = pl.DataFrame({
        "period": [q for q, _, _ in win for _ in range(N)],
        "filer_cik": ["F1"] * (len(win) * N),
        "security_id": p.ids * len(win),
        "value": rng.uniform(1, 10, len(win) * N),
    })  # fmt: skip
    fil = pl.DataFrame({"period": [q for q, _, _ in win], "filer_cik": ["F1"] * len(win),
                        "npos": [50] * len(win)})  # fmt: skip
    monkeypatch.setattr(b, "load", lambda: (pos, fil))
    monkeypatch.setattr(b, "windows", lambda p_, per: win)
    monkeypatch.setattr(D, "_key", lambda p_: "k")
    out = {}
    for name, rel in (("f32", rel32), ("f64", rel32.astype(np.float64))):
        monkeypatch.setattr(D, "ROOT", tmp_path / name)
        out[name] = O.filer_quarter_returns(p, rel).sort("period")["ret"].to_numpy()
    assert len(out["f64"]) == len(win) - 1
    np.testing.assert_allclose(out["f32"], out["f64"], rtol=1e-6, atol=1e-9)
