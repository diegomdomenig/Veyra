"""Round-3 fixes of the 4-year look-back cap (decision 12) and of AN4's split units, on
synthetic data: R4 ``mp_exposure_premium``, O7 ``skill_weighted_own``, the top-level
``seasonality_4y``, EA13 ``nongaap_panel`` and AN4 ``target_panels``. P2's turnover-decayed
window is tested in ``test_leak_harness`` (with the low-turnover data), PR17's year-3 lag in
``test_alpha_registry_leak``."""

from __future__ import annotations

import warnings
from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest

from veyra.research import leak
from veyra.research.alphas import REGISTRY
from veyra.research.alphas.base import Ctx
from veyra.research.panel import LOOKBACK_SESSIONS

# --------------------------------------------------------------------------- R4


@pytest.fixture
def r4(monkeypatch, tmp_path):
    """A 1,300-session panel with FOMC statements every 35 sessions (31 of them span 1,050
    sessions, past the cap), TLT returns taken from the panel (so the look-back test moves
    them too) and no disk cache."""
    from veyra.research.alphas.dx import _fl_data as D
    from veyra.research.alphas.dx import fl_calendar as F
    from veyra.research.alphas.dx import fl_flow

    p, snap, fd = leak.synthetic(T=1300, N=12, seed=3)
    sd = p.dates[np.arange(5, p.T, 35)].astype("datetime64[D]").astype(object).tolist()
    pl.DataFrame({"statement_date": sd}).write_parquet(tmp_path / "fomc.parquet")
    monkeypatch.setattr(F, "MACRO", tmp_path)
    monkeypatch.setattr(fl_flow, "etf_returns",
                        lambda p_: {"TLT": np.nanmean(p_.ret[:, :4], axis=1)})  # fmt: skip
    monkeypatch.setattr(D, "cached", lambda p_, name, fn: np.asarray(fn(), dtype=np.float64))
    return p, snap, fd, F


@pytest.mark.parametrize("n", [16, 31])
def test_r4_reads_statements_within_the_cap_only(r4, n):
    """With a count alone, 31 statements 35 sessions apart reach 1,050 + 35 sessions back;
    the window now keeps the statements within 1,008 sessions of each row."""
    p, snap, fd, F = r4
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        leak.assert_lookback_cap(lambda p_, c: F._r4(p_, c, n), p, snap, fd, cuts=[100, 150])
        if n < 31:
            return
        # the test bites: the beta does reach back about 1,000 sessions
        with pytest.raises(AssertionError, match="changed"):
            leak.assert_lookback_cap(lambda p_, c: F._r4(p_, c, n), p, snap, fd, cuts=[100],
                                     max_lookback=900)  # fmt: skip


def test_r4_grid_fits_the_cap():
    names = sorted(n for n in REGISTRY if n.startswith("dx_mp_exposure_premium"))
    assert "dx_mp_exposure_premium" in names and len(names) == 6
    assert not any("n32" in n or "n64" in n for n in names)
    assert "[n=31, rank]" in REGISTRY["dx_mp_exposure_premium"].description


# --------------------------------------------------------------------------- O7


def _o7_setup(monkeypatch, old_ret: float):
    """24 quarters, snapshots every 63 sessions (quarter i applies to rows 63 i .. 63 i + 62).
    Three filers hold one stock every quarter; their realised returns exist for quarters 0-5
    and 12-22 (a six-quarter gap), quarters 4 and 5 with return ``old_ret``."""
    from veyra.research.alphas.dx import _fl_own as O
    from veyra.research.alphas.rx import _own_build as b

    p, _, _ = leak.synthetic(T=24 * 63, N=2, seed=0)
    periods = [date(2008, 3, 31) + timedelta(days=91 * i) for i in range(24)]
    win = [(q, 63 * i, 63 * i + 63) for i, q in enumerate(periods)]
    filers = ["f1", "f2", "f3"]
    pos = pl.DataFrame({
        "filer_cik": [f for _ in periods for f in filers],
        "period": [q for q in periods for _ in filers],
        "security_id": [p.ids[0]] * (3 * len(periods)),
        "value": [v for _ in periods for v in (1.0, 2.0, 3.0)],
    })  # fmt: skip
    fil = pos.select("filer_cik", "period").with_columns(pl.lit(50).alias("npos"))
    keep = [*range(0, 6), *range(12, 23)]
    fr = pl.DataFrame({
        "filer_cik": [f for i in keep for f in filers],
        "period": [periods[i] for i in keep for _ in filers],
        "ret": [(old_ret if i in (4, 5) else 0.01 * (k + 1)) for i in keep
                for k, _ in enumerate(filers)],
        "r_end": [63 * (i + 1) for i in keep for _ in filers],
    })  # fmt: skip
    monkeypatch.setattr(b, "load", lambda: (pos, fil))
    monkeypatch.setattr(b, "windows", lambda p_, qs: [w for w in win if w[0] in set(qs)])
    monkeypatch.setattr(O, "filer_quarter_returns", lambda p_, rel: fr)
    return p, periods, O


def test_o7_skill_keeps_to_quarters_within_the_cap(monkeypatch):
    """At the last quarter (snapshot row 1,449, used to row 1,511) the last 15 realised
    quarters by count would reach quarters 4 and 5 (rows 252-377, more than 1,008 sessions
    back): by date only quarters 12-22 count, so changing 4 and 5 changes nothing there."""
    runs = {}
    for v in (0.5, -0.5):
        p, periods, own = _o7_setup(monkeypatch, v)
        s = own.skill_weighted(p, None, 15)
        runs[v] = s.filter(pl.col("period") == periods[-1])["score"].item()
    assert runs[0.5] == pytest.approx(runs[-0.5])
    # 11 quarters within the cap, each filer's mean return 0.01 k: skill 11 x 0.01 k / 15
    assert runs[0.5] == pytest.approx(sum(w * 0.11 * k / 15 for w, k in
                                          ((1, 1), (2, 2), (3, 3))) / 6)  # fmt: skip
    # earlier quarters still reach them (quarter 13, rows 819-881: within the cap)
    p, periods, own = _o7_setup(monkeypatch, 0.5)
    early = own.skill_weighted(p, None, 15).filter(pl.col("period") == periods[13])["score"]
    p, periods, own = _o7_setup(monkeypatch, -0.5)
    early2 = own.skill_weighted(p, None, 15).filter(pl.col("period") == periods[13])["score"]
    assert early.item() != pytest.approx(early2.item())


def test_o7_grid_fits_the_cap():
    names = [n for n in REGISTRY if n.startswith("dx_skill_weighted_own")]
    assert len(names) == 6 and not any("L20" in n for n in names)
    assert "dx_skill_weighted_own__L15_rank" in names


# --------------------------------------------------------------------------- seasonality


def test_seasonality_runs_on_years_two_to_four():
    """The top-level C9 alpha is ``seasonality_4y`` (years 2-4; it was ``seasonality``,
    years 2-10): the mean of the coming 21-session window 2, 3 and 4 years back."""
    from veyra.research import ops

    assert "seasonality" not in REGISTRY
    a = REGISTRY["seasonality_4y"]
    p, _, _ = leak.synthetic(T=1100, N=5, seed=2)
    c = Ctx(p)
    x = a.fn(p, c)
    r21 = ops.ts_sum(c.lr, 21, 17)
    t = 1050
    want = np.mean([r21[t - (252 * k - 21)] for k in (2, 3, 4)], axis=0)
    np.testing.assert_allclose(x[t], want)
    with np.errstate(all="ignore"):
        leak.assert_lookback_cap(a, p, None, None, cuts=[30, 60])


# --------------------------------------------------------------------------- EA13


def _ea13(monkeypatch, releases):
    """Benzinga releases [(id, row, gaap_row)] of one name: street EPS 1 + 0.1 i, GAAP 1.0,
    the GAAP figure filed and available on ``gaap_row``."""
    from veyra.research.alphas.dx import _ev_earn as R

    p, _, _ = leak.synthetic(T=1200, N=1, seed=5)
    ds = p.dates.astype("datetime64[D]").astype(object)
    bz = pl.DataFrame({
        "benzinga_id": [r[0] for r in releases], "security_id": [p.ids[0]] * len(releases),
        "cik": ["9"] * len(releases), "date": [ds[r[1]] for r in releases],
        "known_best": [ds[r[1]] for r in releases],
        "actual_eps_raw": [1.0 + 0.1 * (i + 1) for i in range(len(releases))],
    })  # fmt: skip
    fund = pl.DataFrame({
        "cik": ["9"] * len(releases),
        "end": [ds[r[1]] - timedelta(days=20 + i) for i, r in enumerate(releases)],
        "value": [1.0] * len(releases), "filed": [ds[r[2]] for r in releases],
        "avail": [ds[r[2]] for r in releases],
    })  # fmt: skip
    monkeypatch.setattr(R, "bz", lambda: bz)
    monkeypatch.setattr(R, "fund", lambda item: fund)
    ev = R.nongaap_events(p).sort("row", "date")
    return p, R, ev["gap"].to_list()  # in release order


def test_ea13_mean_keeps_to_releases_within_the_cap(monkeypatch):
    """Releases at rows 30 and 1,000 (a long gap): the mean of the last 2 at row 1,000 would
    take row 30's, whose close (row 29) is 971 sessions back and would be read by the score
    126 sessions later: it is left out, the mean is row 1,000's own gap."""
    p, R, (ga, gb) = _ea13(monkeypatch, [("a", 30, 30), ("b", 1000, 1000)])
    out = R.nongaap_panel(p, 2, hold=126)[:, 0]
    assert out[1000] == pytest.approx(gb)
    assert out[30] == pytest.approx(ga)
    # without a hold to cover, both are within reach
    out0 = R.nongaap_panel(p, 2, hold=1)[:, 0]
    assert out0[1000] == pytest.approx((ga + gb) / 2)


def test_ea13_same_row_keeps_the_later_release_last(monkeypatch):
    """Release a (row 100) has its GAAP figure only at row 130, when release b (row 130) is
    known too: both are known on row 130, and the value placed there is b's mean (a and b),
    not a's alone."""
    p, R, (ga, gb) = _ea13(monkeypatch, [("a", 100, 130), ("b", 130, 130)])
    assert ga != pytest.approx(gb)
    for _ in range(5):
        out = R.nongaap_panel(p, 2)[:, 0]
        assert out[130] == pytest.approx((ga + gb) / 2)
        assert np.isfinite(out).sum() == 1


# --------------------------------------------------------------------------- AN4


def test_publication_rows():
    from veyra.research.alphas.dx import _ev_news as N

    p, _, _ = leak.synthetic(T=30, N=1)
    d = p.dates.astype("datetime64[D]")  # 2011-01-03 (Monday) on
    ts = np.array(["2011-01-07T16:30", "2011-01-08T10:00", "2011-01-10T09:00",
                   "2010-12-31T12:00"], dtype="datetime64[m]")  # fmt: skip
    r = N.publication_rows(p, ts)
    assert d[r[0]] == np.datetime64("2011-01-07")  # after the close: still Friday
    assert d[r[1]] == np.datetime64("2011-01-07")  # Saturday: Friday's session
    assert d[r[2]] == np.datetime64("2011-01-10")
    assert r[3] == -1


def test_an4_target_takes_the_split_factor_of_its_publication_session(monkeypatch):
    """A 2-for-1 split goes ex on row 10. A target of 120 published after the cutoff on row
    9 (known on row 10) is in pre-split units: 120 in first-row units, not 240. One
    published on row 12 (post-split, 60) is 120 too."""
    from veyra.research.alphas.dx import _ev_common as E
    from veyra.research.alphas.dx import _ev_news as N

    p, _, _ = leak.synthetic(T=30, N=1)
    split = np.ones((p.T, 1))
    split[10, 0] = 2.0
    d = p.dates.astype("datetime64[D]")
    ny = np.array(
        [d[9] + np.timedelta64(16 * 60, "m"), d[12] + np.timedelta64(10 * 60, "m")]
    ).astype("datetime64[ms]")
    a = pl.DataFrame({"id": [1, 2], "security_id": [p.ids[0]] * 2, "broker": ["A", "B"],
                      "action": [1, 1], "pt_old": [100.0, 50.0], "pt_new": [120.0, 60.0],
                      "ny": ny})  # fmt: skip
    monkeypatch.setattr(N, "analyst_articles", lambda p_: a)
    monkeypatch.setattr(N, "analyst_rows", lambda p_, a_: E.ny_session(p_, a_["ny"].to_numpy()))
    assert N._analyst(p)["r"].to_list() == [10, 12]
    tp = N.target_panels(p, split, 252)
    np.testing.assert_allclose(tp[0][10:12, 0], 120.0)
    np.testing.assert_allclose(tp[0][12:, 0], 240.0)  # two brokers at 120 each
    np.testing.assert_allclose(tp[1][12:, 0], 2.0)
    assert np.all(tp[1][:10] == 0)


def test_cap_constant():
    assert LOOKBACK_SESSIONS == 1008
