"""Tests of the dx ``fn`` daily-idea builders: point-in-time dating and the hand-written
mapping rules."""

from datetime import date
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest

from veyra.research.alphas.dx import _fn_data as D
from veyra.research.alphas.dx import _fn_geo as G
from veyra.research.alphas.dx import fn_events as E


def _panel(n_days=40, ids=("A", "B")):
    dates = np.arange(
        np.datetime64("2015-01-01"), np.datetime64("2015-01-01") + np.timedelta64(n_days, "D")
    ).astype("datetime64[D]")
    return SimpleNamespace(dates=dates, ids=list(ids), T=n_days, N=len(ids))


def test_lag_join_matches_same_quarter_a_year_earlier():
    df = pl.DataFrame({
        "cik": ["1"] * 6,
        "end": [date(2014, 3, 31), date(2014, 6, 30), date(2014, 9, 30), date(2014, 12, 31),
                date(2015, 3, 31), date(2015, 6, 30)],
        "x": [1.0, 2, 3, 4, 5, 6],
        "x__av": [date(2014, 5, 1), date(2014, 8, 1), date(2014, 11, 1), date(2015, 2, 1),
                  date(2015, 5, 1), date(2015, 8, 1)],
    })  # fmt: skip
    out = D.lag_join(df, ["x"], 4)
    r = out.filter(pl.col("end") == date(2015, 3, 31)).row(0, named=True)
    assert r["x__l"] == 1.0 and r["x__av__l"] == date(2014, 5, 1)
    assert out.filter(pl.col("end") == date(2014, 12, 31))["x__l"][0] is None  # nothing a year back
    two = D.lag_join(df, ["x"], 2).filter(pl.col("end") == date(2015, 6, 30))
    assert two["x__l"][0] == 4.0


def test_lag_join_ignores_rows_without_the_column():
    # 2014-03-28 carries only y; it is nearer the target (2014-03-31) than x's own quarter
    # end 2014-04-05, and must not hide it.
    df = pl.DataFrame({
        "cik": ["1"] * 3,
        "end": [date(2014, 3, 28), date(2014, 4, 5), date(2015, 3, 31)],
        "x": [None, 1.0, 5.0],
        "x__av": [None, date(2014, 5, 1), date(2015, 5, 1)],
        "y": [7.0, None, 8.0],
        "y__av": [date(2014, 4, 20), None, date(2015, 5, 1)],
    })  # fmt: skip
    r = D.lag_join(df, ["x", "y"], 4).filter(pl.col("end") == date(2015, 3, 31)).row(0, named=True)
    assert r["x__l"] == 1.0 and r["x__av__l"] == date(2014, 5, 1)
    assert r["y__l"] == 7.0 and r["y__av__l"] == date(2014, 4, 20)
    assert r["end_l"] == date(2014, 3, 28)  # first published of the two near-duplicate ends


def test_lag_join_takes_first_published_of_near_duplicate_ends():
    # One fiscal quarter tagged at two ends (52/53-week year): 2014-03-29 filed first, the
    # nearer 2014-03-31 only in a later filing. The first-published value is the match.
    df = pl.DataFrame({
        "cik": ["1"] * 3,
        "end": [date(2014, 3, 29), date(2014, 3, 31), date(2015, 3, 28)],
        "x": [1.0, 1.1, 5.0],
        "x__av": [date(2014, 5, 1), date(2015, 5, 1), date(2015, 5, 1)],
    })  # fmt: skip
    out = D.lag_join(df, ["x"], 4)
    r = out.filter(pl.col("end") == date(2015, 3, 28)).row(0, named=True)
    assert r["x__l"] == 1.0 and r["x__av__l"] == date(2014, 5, 1)
    assert r["end_l"] == date(2014, 3, 29)
    assert out.height == df.height and out.columns[: len(df.columns)] == df.columns


def test_lag_join_asof_matches_only_periods_public_by_then():
    # After a fiscal-calendar change two quarter ends 27 days apart (two periods) both lie
    # within 20 days of the target 2014-03-31; the nearer, 2014-04-10, was first published
    # after the row's as-of date, so with ``asof`` the public 2014-03-14 is the match.
    df = pl.DataFrame({
        "cik": ["1"] * 3,
        "end": [date(2014, 3, 14), date(2014, 4, 10), date(2015, 3, 31)],
        "x": [1.0, 1.1, 5.0],
        "x__av": [date(2014, 5, 1), date(2015, 6, 1), date(2015, 5, 1)],
        "asof": [date(2014, 5, 1), date(2015, 6, 1), date(2015, 5, 1)],
    })  # fmt: skip
    pick = pl.col("end") == date(2015, 3, 31)
    assert D.lag_join(df, ["x"], 4).filter(pick)["x__l"][0] == 1.1  # nearest, public or not
    r = D.lag_join(df, ["x"], 4, asof="asof").filter(pick).row(0, named=True)
    assert r["x__l"] == 1.0 and r["x__av__l"] == date(2014, 5, 1)
    assert r["end_l"] == date(2014, 3, 14)
    early = df.with_columns(pl.lit(date(2014, 4, 1)).alias("asof"))
    assert D.lag_join(early, ["x"], 4, asof="asof").filter(pick)["x__l"][0] is None
    out = D.lag_join(df, ["x"], 4, asof="asof")
    assert out.height == df.height and out.columns[: len(df.columns)] == df.columns


def test_max_avail_is_latest_and_null_if_any_missing():
    df = pl.DataFrame({"a": [date(2015, 1, 2), date(2015, 1, 2)], "b": [date(2015, 3, 1), None]})
    v = df.select(D.max_avail("a", "b").alias("m"))["m"].to_list()
    assert v == [date(2015, 3, 1), None]


def test_lay_is_point_in_time_and_nan_hides_older_period():
    p = _panel()
    df = pl.DataFrame({
        "cik": ["0000000001"] * 3,
        "end": [date(2014, 6, 30), date(2014, 9, 30), date(2014, 12, 31)],
        "x": [1.0, float("nan"), 3.0],
        "avail": [date(2015, 1, 5), date(2015, 1, 20), date(2015, 2, 1)],
    })  # fmt: skip
    v, since = D.lay(p, df, ciks=["0000000001", None])
    d = {str(x): i for i, x in enumerate(p.dates)}
    assert np.isnan(v[d["2015-01-04"], 0])  # not yet available
    assert v[d["2015-01-05"], 0] == 1.0  # usable from its avail date
    assert since[d["2015-01-10"], 0] == d["2015-01-05"]
    assert np.isnan(v[d["2015-01-25"], 0])  # the newer period is NaN and hides the older value
    assert v[d["2015-02-01"], 0] == 3.0
    assert np.isnan(v[:, 1]).all()
    ag = D.age(since)
    assert ag[d["2015-01-07"], 0] == 2


def test_event_counts_place_on_first_session_on_or_after_known():
    p = SimpleNamespace(dates=np.array(["2015-01-02", "2015-01-05", "2015-01-06"], dtype="datetime64[D]"),
                        ids=["A", "B"])  # fmt: skip
    known = np.array(
        ["2015-01-03", "2015-01-05", "2015-02-01", "2015-01-02"], dtype="datetime64[D]"
    )
    c = D.event_counts(p, ["A", "A", "A", "Z"], known, [1.0, 2.0, 5.0, 9.0])
    assert c[1, 0] == 3.0  # weekend event lands on Monday, added to Monday's event
    assert c.sum() == 3.0  # after the panel and unknown securities are dropped
    s = D.since_last(np.array([[0.0], [1.0], [0.0], [0.0]]))
    assert np.isnan(s[0, 0]) and list(s[1:, 0]) == [0.0, 1.0, 2.0]


def test_masked_center_puts_inactive_names_in_the_middle():
    x = np.array([[1.0, 2.0, 3.0, 4.0]])
    active = np.array([[True, False, False, True]])
    m = np.ones((1, 4), bool)
    out = D.masked_center(x, active, m)
    assert out[0, 1] == 0 and out[0, 2] == 0 and out[0, 0] < 0 < out[0, 3]


def test_cs_resid_removes_linear_part():
    rng = np.random.default_rng(1)
    x = rng.normal(size=(2, 200))
    y = 2 * x + rng.normal(scale=0.01, size=(2, 200))
    r = D.cs_resid(y, x, np.ones_like(x, bool))
    assert abs(np.corrcoef(r[0], x[0])[0, 1]) < 1e-6


def test_geo_classify():
    c = G.classify
    assert c("US") == "DOM" and c("UnitedStates") == "DOM" and c("Domestic") == "DOM"
    assert c("NorthAmerica") == "DOM" and c("UnitedStatesAndCanada") == "DOM"
    assert c("NorthAmericaExcludingUnitedStates") == "CA_"
    assert c("CN") == "CN" and c("Germany") == "DE" and c("UnitedKingdom") == "GB"
    assert c("Europe") == "EU" and c("EMEA") == "EU" and c("EuropeMiddleEastAndAfrica") == "EU"
    assert c("AsiaPacific") == "APAC" and c("Asia") == "ASIA" and c("LatinAmerica") == "LATAM"
    assert c("AmericasExcludingUnitedStates") == "LATAM"
    assert (
        c("NonUs") == "FOREIGN"
        and c("OtherCountries") == "FOREIGN"
        and c("RestOfWorld") == "FOREIGN"
    )
    assert c("OutsideUnitedStates") == "FOREIGN"
    assert c("IntersegmentElimination") is None and c("Total") is None


def test_geo_resolve_removes_double_counting():
    # NonUs is the superset of China: only the remainder stays generic
    a = G.resolve({"DOM": 60.0, "FOREIGN": 40.0, "CN": 15.0})
    assert a == {"DOM": 60.0, "FOREIGN": 25.0, "CN": 15.0}
    # Apple-like: "other countries" smaller than the parts -> disjoint, kept
    b = G.resolve({"DOM": 40.0, "FOREIGN": 10.0, "CN": 15.0, "JP": 5.0})
    assert b["FOREIGN"] == 10.0
    # a region and a country inside it
    r = G.resolve({"DOM": 50.0, "EU": 30.0, "DE": 10.0})
    assert r["EU"] == 20.0 and r["DE"] == 10.0


def test_geo_instruments():
    assert G.instrument_weights("DE", G.ETF, G.ETF_FALLBACK) == {"EWG": 1}
    assert G.instrument_weights("AT", G.ETF, G.ETF_FALLBACK) == {"VGK": 1}
    assert G.instrument_weights("AT", G.FX, G.FX_FALLBACK) == {"EUR": 1}
    assert G.instrument_weights("IN", G.FX, G.FX_FALLBACK) == {"EME": 1}
    assert G.instrument_weights("XX", G.ETF, G.ETF_FALLBACK) == {"ACWX": 1}


def test_stop_reason_rule():
    f = E.stop_for_efficacy
    assert f("Lack of efficacy - Inability to meet the primary response endpoint")
    assert f(
        "Stage 1 interim analysis of efficacy met the criteria for early termination (futility)"
    )
    assert f("because of safety concerns the study was terminated prematurely")
    assert not f(
        "This protocol was terminated not for safety reasons, but because of a business decision"
    )
    assert not f("This study was terminated due to low enrollment.")
    assert not f(None)


def test_buyback_amount_parser():
    assert E.parse_amount("XYZ Board Authorizes $1.5 Billion Buyback") == 1.5e9
    assert E.parse_amount("ABC Announces $500M Share Repurchase") == 5e8
    assert E.parse_amount("DEF Announces New Buyback") is None


def test_dividend_events_raise_split_special_init_and_omission():
    from veyra.research.alphas.dx.fn_misc import dividend_events

    T = 1200
    div = np.full((T, 1), np.nan)
    split = np.ones((T, 1))
    for t in range(600, 1000, 63):  # quarterly payer from session 600
        div[t, 0] = 1.0
    div[789, 0] = 1.2  # +20% raise (600 + 3 x 63)
    for t in range(852, 1000, 63):
        div[t, 0] = 1.2
    split[900, 0] = 2.0  # 2-for-1 split: the per-share amount halves, no change
    for t in range(915, 1000, 63):
        div[t, 0] = 0.6
    div[870, 0] = 5.0  # a special 18 sessions after a regular payment: skipped
    e = dividend_events(div, split)
    assert e["init"][600, 0] == 1.0 and e["init"].sum() == 1.0
    assert np.isclose(e["raise"][789, 0], 0.2)
    assert np.isclose(e["raise"][915, 0], 0.0)  # split-adjusted
    assert np.isnan(e["raise"][870, 0])
    last = max(range(600, 1000, 63))
    assert e["omit"][last + int(1.5 * 63) + 10, 0] == 1.0


def test_guidance_stop_needs_a_full_streak():
    from veyra.research.alphas.dx.fn_text import GUIDE_RANGE, GUIDE_WORD, stops_from_flags

    k = [date(2015, m, 1) for m in range(1, 13)]
    g = pl.DataFrame({
        "cik": ["1"] * 7 + ["2"] * 5,
        "known": k[:7] + k[:5],
        "guided": [True, True, True, True, False, True, False] + [True, True, True, False, False],
    })  # fmt: skip
    s = stops_from_flags(g)
    assert s.to_dicts() == [{"cik": "1", "known": k[4]}]  # cik 2 has only 3 guided releases
    t = pl.Series(["Outlook: the company expects revenue of $1.10 to $1.20 billion for 2016.",
                   "Revenue rose 5% to $1.1 billion; no outlook given."])  # fmt: skip
    hit = t.str.contains(GUIDE_WORD) & t.str.contains(GUIDE_RANGE)
    assert hit.to_list() == [True, False]


def test_releases_known_the_same_day_come_in_accession_order(monkeypatch):
    from veyra.research.alphas.dx import fn_text as X

    n = X.GUIDE_STREAK
    t = pl.DataFrame({
        "cik": "1", "accn": [f"a{i}" for i in range(n + 2)],
        "known": [date(2015, 1, 1 + i) for i in range(n)] + [date(2015, 3, 2)] * 2,
        "period": date(2014, 12, 31), "g": True, "r": [True] * (n + 1) + [False],
    })  # fmt: skip
    # guided, then not guided, on one day: a stop only in this order
    for seed in range(5):
        shuffled = t.sample(fraction=1.0, shuffle=True, seed=seed)
        monkeypatch.setattr(X, "_scan_text", lambda *a, d=shuffled: d)
        g = X.guidance_flags(2015)
        assert g["accn"].to_list() == t["accn"].to_list()
        assert X.stops_from_flags(g)["known"].to_list() == [date(2015, 3, 2)]


def test_employee_regex():
    from veyra.research.alphas.dx.fn_text import EMPLOYEES

    t = pl.Series(["As of December 31, 2015, we had approximately 12,300 full-time employees.",
                   "We employ 450 people worldwide.", "Our 10 largest customers..."])  # fmt: skip
    assert t.str.extract(EMPLOYEES, 1).to_list() == ["12,300", "450", None]


def test_segment_mix_uses_the_prior_years_best_margin_segment_from_the_same_filing():
    from veyra.research.alphas.dx.fn_misc import mix_from_rows

    fy, py = date(2016, 12, 31), date(2015, 12, 31)
    rows = [  # (item, end, member, value)
        ("revenue", fy, "A", 60.0), ("revenue", fy, "B", 40.0),
        ("revenue", py, "A", 50.0), ("revenue", py, "B", 50.0),
        ("op_income", py, "A", 5.0), ("op_income", py, "B", 15.0),  # B: 30% margin
    ]  # fmt: skip
    s = pl.DataFrame(
        [("1", "x", it, e, m, v, fy, date(2017, 2, 20)) for it, e, m, v in rows],
        schema=["cik", "accn", "item", "end", "member", "value", "period", "known"],
        orient="row",
    )
    out = mix_from_rows(s)
    assert out.height == 1 and np.isclose(out["x"][0], 0.40 - 0.50)
    assert out["avail"][0] == date(2017, 2, 20)
    # two segments with the same margin: the first by name, whatever the order of the rows
    s = s.with_columns(value=pl.when((pl.col("item") == "op_income") & (pl.col("member") == "A"))
                       .then(15.0).otherwise("value"))  # fmt: skip
    got = {mix_from_rows(s.sample(fraction=1.0, shuffle=True, seed=i))["x"][0] for i in range(8)}
    assert got == {0.60 - 0.50}


# --------------------------------------------------------------------------- look-back cap
# (decision 12: 4 years, 16 quarters)


def test_dividend_initiation_needs_a_bar_and_a_quiet_spell_504_sessions_back():
    from veyra.research.alphas.dx.fn_misc import dividend_events

    T, N = 1400, 4
    div = np.full((T, N), np.nan)
    bar = np.ones((T, N), bool)
    for j in range(N):
        div[600:1000:63, j] = 1.0
    bar[:500, 1] = False  # listed at session 500 (a spin-off or re-cut id): no bar at 96
    div[300, 2] = 3.0  # a special 300 sessions before the first regular payment
    div[:600, 3] = np.nan
    div[100:400:63, 3] = 1.0  # paid until 352, then resumed at 600 (248 sessions)
    e = dividend_events(div, np.ones((T, N)), bar)
    assert e["init"][600, 0] == 1.0  # listed and quiet for 504 sessions
    assert e["init"][:, 1].sum() == 0.0  # first in-panel payment of a new listing
    assert e["init"][:, 2].sum() == 0.0  # a special within the 504 sessions
    assert e["init"][:, 3].sum() == 0.0  # resumed within 504 sessions
    assert e["init"][100, 3] == 0.0  # before session 504 nothing can be checked
    early = np.full((T, 1), np.nan)
    early[200:600:63, 0] = 1.0
    assert dividend_events(early, np.ones((T, 1)))["init"].sum() == 0.0


def _quarters(n, year=2010):
    """Calendar quarter ends from March ``year``."""
    md = [(3, 31), (6, 30), (9, 30), (12, 31)]
    return [date(year + k // 4, *md[k % 4]) for k in range(n)]


def test_quarter_windows_are_calendar_bounded():
    from veyra.research.alphas.dx import fn_fund2 as F2

    for name in ("buyback_intensity_infreq", "employee_exercise", "moat_persistence"):
        assert max(F2.GRID[name]["values"]) == 16
    ends = _quarters(20)
    df = pl.DataFrame({"cik": ["1"] * 20, "end": ends, "x": [1.0] * 3 + [0.0] * 17})
    df = df.filter(pl.col("end") != ends[10])  # a missing quarter
    out = df.with_columns(
        F2._qroll("x", "mean", 16, 3, current=False).alias("prev"),
        F2._qroll("x", "std", 16, 3, current=True).alias("cur"),
    )
    last = out.row(-1, named=True)
    # the previous 16 quarters are 3..18 (15 present): quarters 0-2 are not reached, though a
    # count of 16 rows would reach quarter 2 across the gap
    assert last["prev"] == 0.0
    # at quarter 17: quarters 1..16, 15 present, two of them (1 and 2) with x = 1
    assert out.filter(pl.col("end") == ends[17])["prev"][0] == pytest.approx(2 / 15)
    assert out.filter(pl.col("end") == ends[18])["cur"][0] == 0.0  # quarters 3..18


def test_org_capital_is_a_finite_sixteen_quarter_sum():
    from veyra.research.alphas.dx import fn_fund2 as F2

    ends = np.array(_quarters(24), dtype="datetime64[D]")
    rng = np.random.default_rng(0)
    s = rng.uniform(50, 150, 24)
    d = 8
    dq = 1 - 0.08 / 4
    oc = F2.org_stock(ends, s, d)
    want = 0.3 * sum(dq**k * s[23 - k] for k in range(16))
    assert oc[23] == pytest.approx(want)
    s2 = s.copy()
    s2[:8] *= 10  # quarters 16 or more back do not count
    assert F2.org_stock(ends, s2, d)[23] == pytest.approx(want)
    assert np.isnan(oc[:3]).all() and np.isfinite(oc[3])  # at least 4 quarters
    # a constant SG&A gives the full kernel whatever the history length or gaps
    full = 0.3 * 100 * sum(dq**k for k in range(16))
    keep = np.ones(24, bool)
    keep[[5, 9, 20]] = False
    oc2 = F2.org_stock(ends[keep], np.full(keep.sum(), 100.0), d)
    np.testing.assert_allclose(oc2[3:], full)


def test_jev_articles_wait_for_news_known(monkeypatch, tmp_path):
    from datetime import datetime

    from veyra.research.alphas.dx import fn_misc as M

    jdir = tmp_path / "anon"
    jdir.mkdir()
    pub = [datetime(2015, 3, 2, 15), datetime(2015, 3, 2, 15), datetime(2015, 3, 3, 21)]
    pl.DataFrame({
        "id": [1, 2, 3], "security_id": ["A", "B", "A"], "materiality": [3.0, 2.0, 1.0],
        "published": pub,
    }).with_columns(pl.col("published").dt.replace_time_zone("UTC")).write_parquet(
        jdir / "part-1.parquet")  # fmt: skip
    # article 2 was backdated: news.parquet knows it from 2015-03-10 only
    nk = [date(2015, 3, 2), date(2015, 3, 10), date(2015, 3, 4)]
    pl.DataFrame({"id": [1, 2, 3], "known": nk}).write_parquet(tmp_path / "n.parquet")
    monkeypatch.setattr(M, "JEV_ANON", jdir)
    monkeypatch.setattr(M, "NEWS", tmp_path / "n.parquet")
    d = M.jev_articles().sort("security_id", "ts")
    assert d["known"].to_list() == [date(2015, 3, 2), date(2015, 3, 4), date(2015, 3, 10)]
    p = _panel(n_days=80)  # daily, 2015-01-01 .. 2015-03-21
    mx = M.jev_max_materiality(p)
    row = {str(x): i for i, x in enumerate(p.dates)}
    assert mx[row["2015-03-02"], 0] == 3.0 and mx[row["2015-03-04"], 0] == 1.0
    assert mx[:, 1].tolist().index(2.0) == row["2015-03-10"]


def test_quiet_termination_ignores_news_not_yet_known(monkeypatch, tmp_path):
    from datetime import datetime

    from veyra.research.alphas.dx import fn_misc as M

    tr = tmp_path / "trials"
    tr.mkdir()
    k = date(2015, 3, 5)
    pl.DataFrame({
        "nct_id": ["N1", "N2", "N1", "N2"], "event": ["terminated"] * 2 + ["registered"] * 2,
        "role": ["lead"] * 4, "security_id": ["A", "B", "A", "B"], "phase": ["PHASE3"] * 4,
        "known": [k, k, date(2013, 1, 2), date(2013, 1, 2)],
    }).write_parquet(tr / "events.parquet")  # fmt: skip
    pl.DataFrame({"nct_id": ["N1", "N2"], "why_stopped": ["futility"] * 2,
                  "phase": ["PHASE3"] * 2}).write_parquet(tr / "studies.parquet")  # fmt: skip
    jdir = tmp_path / "anon"
    jdir.mkdir()
    pl.DataFrame({
        "id": [1, 2], "security_id": ["A", "B"], "materiality": [3.0, 3.0],
        "published": [datetime(2015, 3, 2, 15)] * 2,
    }).with_columns(pl.col("published").dt.replace_time_zone("UTC")).write_parquet(
        jdir / "part-1.parquet")  # fmt: skip
    # B's article was backdated: public only after the termination
    pl.DataFrame({"id": [1, 2], "known": [date(2015, 3, 2), date(2015, 3, 9)]}).write_parquet(
        tmp_path / "n.parquet"
    )
    monkeypatch.setattr(E, "TRIALS", tr)
    monkeypatch.setattr(M, "JEV_ANON", jdir)
    monkeypatch.setattr(M, "NEWS", tmp_path / "n.parquet")
    q = E.quiet_terminations()
    assert q["security_id"].to_list() == ["B"]  # A had news before; B's came later


def test_a_recall_counts_from_the_day_after_its_classification(monkeypatch, tmp_path):
    from veyra import config
    from veyra.research.alphas.dx import fn_alt, fn_misc
    from veyra.research.alphas.r2 import alternative as R2

    f = tmp_path / "clean" / "alt" / "fda" / "recalls.parquet"
    f.parent.mkdir(parents=True)
    pl.DataFrame({
        "security_id": ["A", "A", "A", "B"],
        "known": [date(2015, 1, 8)] * 4,
        "event_id": ["1", "1", "2", "3"],
        "kind": ["drug"] * 4,
        "classification": ["Class I", "Class II", "Class I", None],
        "map_method": ["name"] * 4,
        "center_classification_date": [date(2015, 1, 2), date(2015, 1, 20), date(2015, 1, 8), None],
    }).write_parquet(f)  # fmt: skip
    want = [date(2015, 1, 8), date(2015, 1, 9), date(2015, 1, 21), date(2015, 1, 8)]
    monkeypatch.setattr(R2, "ALT", tmp_path / "clean" / "alt")
    R2._recall_rows.cache_clear()
    try:
        r = R2._recall_rows()
    finally:
        R2._recall_rows.cache_clear()
    assert sorted(r["known"]) == sorted(want)
    assert r.filter(pl.col("cls") == 2)["known"].to_list() == [date(2015, 1, 21)]

    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    got = {}

    def place(p, c, key, frame, weight):
        got["df"] = frame()
        raise StopIteration

    monkeypatch.setattr(fn_alt, "_place", place)
    with pytest.raises(StopIteration):
        fn_misc.recall_cluster(None, None, 126)
    assert sorted(got["df"]["known"]) == sorted(want)
