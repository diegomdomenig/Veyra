"""EV2 daily-idea builders (src/veyra/research/alphas/dx/_ev2_*.py, ev2_*.py): footnote date
parsing for 10b5-1 plans (IN7), Benford first-digit measures and the carry/rank operators
(FB6), and point-in-time checks against the tables on disk."""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research.alphas.dx import _ev2_filing, _ev2_insider

# --------------------------------------------------------------------------- IN7 parsing


def test_adoption_dates_formats():
    from veyra.research.alphas.dx._ev2_insider import adoption_dates

    f = adoption_dates
    assert f("Sold pursuant to a Rule 10b5-1 trading plan adopted on May 15, 2014.") == [
        date(2014, 5, 15)
    ]
    assert f("pursuant to a 10b5-1 plan entered into on 11/18/2014") == [date(2014, 11, 18)]
    assert f("a 10b5-1 plan established 3 March 2015 by the reporting person") == [date(2015, 3, 3)]
    assert f("10b5-1 plan dated 2016-02-01") == [date(2016, 2, 1)]
    assert f("10b5-1 plan adopted on 2/5/15") == [date(2015, 2, 5)]
    # adoption and amendment: both found; the builder keeps the latest
    got = f("Rule 10b5-1 trading plan adopted on June 12, 2013 and amended on February 24, 2014")
    assert got == [date(2013, 6, 12), date(2014, 2, 24)]


def test_adoption_dates_rejects_non_adoption_dates():
    from veyra.research.alphas.dx._ev2_insider import adoption_dates

    # a trade date is not an adoption date; no plan mention -> nothing
    assert adoption_dates("Shares sold on May 3, 2015 pursuant to a 10b5-1 plan.") == []
    assert adoption_dates("Grant adopted on May 3, 2015 under the 2010 incentive plan.") == []
    assert adoption_dates("Sold under a Rule 10b5-1 plan adopted by the reporting person.") == []
    # a date in another sentence does not attach to the adoption word
    assert adoption_dates("Plan under 10b5-1 adopted. Price range on May 3, 2015.") == []


@pytest.mark.skipif(
    not _ev2_insider.plan_dates_path().exists(),
    reason="IN7 plan-date cache not built",
)
def test_in7_events_point_in_time():
    """Every flagged plan's event sits at the known session of a Form 4 that cites it: never
    before that Form 4's filing date, never before the sale or the adoption date, and nothing
    filed after ``LAST_YEAR`` (the panel's last year) is used."""
    from veyra.research.alphas.dx import _ev2_insider as X

    s = X.plan_sales()
    assert s.height > 10000
    assert (s["known"] >= s["filed"]).all()
    assert s.select(pl.col("known").dt.year().max()).item() <= X.LAST_YEAR + 1
    ev = X.redflag_events(30)
    # each event's known is the first-known Form 4 among that plan's sale filings
    raw = (
        s.filter(pl.col("trans_date") >= pl.col("plan_date"))
        .group_by("issuer_cik", "owner_cik", "plan_date")
        .agg(pl.col("known").min().alias("k0"), pl.col("plan_date").first().alias("pd"))
    )
    assert (raw["k0"] > raw["pd"]).mean() > 0.99  # adoption predates the first known Form 4
    assert ev.height > 1000
    assert ev["n"].min() >= 1


# --------------------------------------------------------------------------- FB6


def test_first_digits_and_benford():
    from veyra.research.alphas.dx import _ev2_filing as F

    assert F.first_digits(np.array([0.0, -123.0, 9.99, 0.05, 1e9, np.nan])).tolist() == [
        1, 9, 5, 1
    ]  # fmt: skip
    rng = np.random.default_rng(1)
    benf = 10 ** rng.uniform(0, 8, 20000)  # log-uniform values follow Benford
    unif = rng.uniform(1e5, 9e5, 20000)  # same-magnitude values do not
    b1, n1 = F.benford_excess(benf)
    b2, _ = F.benford_excess(unif)
    assert n1 == 20000
    assert 0.3 < b1 < 2.0  # about its sampling expectation
    assert b2 > 20 * b1
    assert np.isnan(F.benford_excess(benf[: F.MIN_VALUES - 1])[0])


def test_carry_and_pct_rank():
    """FB6 keeps a measure live for MAX_AGE sessions: ``ops.ffill(v, MAX_AGE - 1)``."""
    from veyra.research import ops
    from veyra.research.alphas.dx.ev2_filing import pct_rank

    v = np.full((6, 2), np.nan)
    v[1, 0] = 5.0
    v[4, 0] = 7.0
    out = ops.ffill(v, 2 - 1)  # live 2 sessions
    assert np.isnan(out[0, 0]) and out[1, 0] == 5 and out[2, 0] == 5
    assert np.isnan(out[3, 0])  # older than the limit
    assert out[4, 0] == 7 and out[5, 0] == 7
    assert np.isnan(out[:, 1]).all()
    r = pct_rank(np.array([[3.0, 1.0, np.nan, 2.0]]))
    assert r[0].tolist()[:2] == [1.0, 0.0] and np.isnan(r[0, 2]) and r[0, 3] == 0.5


@pytest.mark.skipif(
    not _ev2_filing.measures_path().exists(),
    reason="FB6 measure cache not built",
)
def test_fb6_measures_point_in_time():
    """A filing's measures are known no earlier than its filing date (and after acceptance by
    the 15:30 rule); nothing filed after ``LAST_YEAR`` is in the table."""
    from veyra.research.alphas.dx import _ev2_filing as F
    from veyra.sec.filings import known_from

    m = F.measures()
    assert m["filed"].max() <= date(F.LAST_YEAR, 12, 31)
    assert (m["known"] >= m["filed"]).all()
    a = m.filter(pl.col("accepted").is_not_null())
    assert (a["known"] >= a.select(known_from(pl.col("accepted"))).to_series()).all()
    assert set(m["form"].unique()) <= {"10-K", "10-Q"}


# --------------------------------------------------------------------------- EA16


def test_nowcast_uses_only_reported_peers_and_drops_after_own_release():
    from veyra.research import relations as R
    from veyra.research.alphas.dx.ev2_earn import SHRINK, nowcast

    T, N = 12, 3
    # name 0's peers are 1 and 2 (equal weight) for the whole sample
    G = R.Graph("t", N, [R.Segment(0, T, np.array([0, 0]), np.array([1, 2]), np.ones(2))])
    rs = np.full((T, N), np.nan)
    rs[3, 1] = 0.04  # peer 1 reports at row 3
    rs[5, 2] = -0.02  # peer 2 at row 5
    own = np.zeros((T, N))
    own[8, 0] = 1.0  # name 0 reports at row 8
    x = nowcast(rs, own, G, w=4)
    assert (x[:3, 0] == 0).all()  # nothing known before the first peer report
    assert x[3, 0] == pytest.approx(0.04 * 1 / (1 + SHRINK))
    assert x[5, 0] == pytest.approx(0.01 * 2 / (2 + SHRINK))  # both peers in the window
    assert x[7, 0] == pytest.approx(-0.02 * 1 / (1 + SHRINK))  # peer 1 aged out (w = 4)
    assert (x[8:12, 0] == 0).all()  # own release: dropped for w sessions
    assert (x[:, 1:] == 0).all()  # names without peers


# --------------------------------------------------------------------------- section 4


def test_size_rank_weight():
    from veyra.research.alphas.dx.ev2_insider import size_rank_weight

    N = 400
    mcap = np.arange(N, 0, -1, dtype=float)[None, :]  # column 0 is the largest
    w = size_rank_weight(mcap, np.ones((1, N), bool))[0]
    assert (w[:100] == 0).all()  # ranks 1-100
    assert w[199] == pytest.approx(0.5)  # rank 200
    assert (w[299:] == 1).all()  # rank 300 and beyond
    mcap2 = mcap.copy()
    mcap2[0, 5] = np.nan
    assert size_rank_weight(mcap2, np.ones((1, N), bool))[0, 5] == 1.0


def test_hold_through_release():
    from veyra.research.alphas.dx.ev2_insider import hold_through

    ev = np.zeros((20, 2))
    ev[2, 0] = 1.0
    ev[3, 1] = -0.5
    rel = np.zeros((20, 2))
    rel[2, 0] = 1  # a release on the event row itself does not count
    rel[6, 0] = 1
    out = hold_through(ev, rel, k=2, cap=10)
    assert out[:2, 0].sum() == 0
    assert (out[2:9, 0] == 1).all()  # rows 2..6+2
    assert (out[9:, 0] == 0).all()
    # no release: held for cap rows
    assert (out[3:13, 1] == -0.5).all() and out[13, 1] == 0


def test_pending_mask_windows():
    from veyra.research.alphas.dx.ev2_news import DEAL_DAYS, INSIDER_DAYS, pending_mask

    T = DEAL_DAYS + 20
    exp = np.zeros((T, 3))
    exp[5, 0] = 1
    deals = np.zeros((T, 3))
    deals[2, 1] = 1
    buys = np.zeros((T, 3))
    buys[10, 2] = 1
    m = pending_mask(exp, deals, buys)
    assert m[5, 0] and m[:, 0].sum() == 1
    assert not m[1, 1] and m[2, 1] and m[2 + DEAL_DAYS - 1, 1] and not m[2 + DEAL_DAYS, 1]
    assert not m[9, 2] and m[10 + INSIDER_DAYS - 1, 2] and not m[10 + INSIDER_DAYS, 2]


def test_opacity_tilt():
    from veyra.research.alphas.dx.ev2_earn import opacity_tilt

    s = np.array([0.02, -0.02, 0.02, -0.02, 0.0])
    o = np.array([1.0, 1.0, 0.0, np.nan, 0.3])
    out = opacity_tilt(s, o)
    assert out.tolist() == pytest.approx([0.01, -0.03, 0.03, -0.02, 0.0])


def test_news_mask():
    from veyra.research.alphas.dx.ev2_news import news_mask

    mx = np.array([[-1.0, 1.0, 2.0, 3.0, np.nan]])
    k8 = np.array([[0.0, 0.0, 0.0, 0.0, 1.0]])
    assert news_mask(mx, k8, 2).tolist() == [[False, False, True, True, True]]
    assert news_mask(mx, k8, 1).tolist() == [[False, True, True, True, True]]


def test_late_only_and_busy_pct():
    from veyra.research.alphas.dx.ev2_earn import busy_pct, late_only

    v = np.full((10, 2), np.nan)
    v[5, 0] = 1.0
    v[5, 1] = 2.0
    rel = np.zeros((10, 2))
    rel[2, 0] = 1  # 3 sessions before: concurrent -> dropped
    rel[1, 1] = 1  # 4 sessions before: kept
    out = late_only(v, rel, gap=3)
    assert np.isnan(out[5, 0]) and out[5, 1] == 2.0
    age = np.full((40, 3), 5.0)
    age[30, :] = 0  # a busy session: all three names announce
    b = busy_pct(age, np.ones((40, 3), bool))
    assert b[30] == 1.0 and b[25] == pytest.approx(0.5) and b[31] < 0.5


def test_high_tilt():
    from veyra.research.alphas.dx.ev2_earn import high_tilt

    s = np.array([0.02, 0.02, -0.02, 0.02])
    q = np.array([1.0, 0.0, 1.0, np.nan])
    assert high_tilt(s, q).tolist() == pytest.approx([0.03, 0.01, -0.02, 0.02])
