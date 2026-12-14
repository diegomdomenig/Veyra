"""Tests of the dx ``fn`` daily-idea builders: point-in-time dating and the hand-written
mapping rules."""

from datetime import date
from types import SimpleNamespace

import numpy as np
import polars as pl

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


def test_max_avail_is_latest_and_null_if_any_missing():
    df = pl.DataFrame({"a": [date(2015, 1, 2), date(2015, 1, 2)], "b": [date(2015, 3, 1), None]})
    v = df.select(D.max_avail("a", "b").alias("m"))["m"].to_list()
    assert v == [date(2015, 3, 1), None]


def test_lay_is_point_in_time_and_nan_hides_older_period():
    p = _panel()
    df = pl.DataFrame({
        "cik": ["0000000001"] * 3,
        "end": [date(2014, 9, 30), date(2014, 12, 31), date(2015, 3, 31)],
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


def test_decayed_window_sum_matches_brute_force():
    rng = np.random.default_rng(0)
    w = (rng.random((60, 3)) < 0.1) * rng.random((60, 3))
    out = D.decayed_window_sum(w, 7.0, 20)
    t = 45
    brute = sum(w[s] * 0.5 ** ((t - s) / 7.0) for s in range(t - 19, t + 1))
    assert np.allclose(out[t], brute)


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
