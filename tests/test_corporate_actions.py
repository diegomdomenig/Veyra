"""Corporate-action checks in the clean prices, identity breaks and delisting returns
(audit of 2026-12-16), on synthetic data."""

from datetime import date, timedelta
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from veyra.clean import delistings, prices
from veyra.research import panel

D0 = date(2020, 1, 1)


def _bars(closes, sid="S", start=D0):
    n = len(closes)
    return pl.DataFrame(
        {
            "date": [start + timedelta(days=i) for i in range(n)],
            "ticker": [sid] * n,
            "open": closes,
            "high": closes,
            "low": closes,
            "close": closes,
            "volume": [1000.0] * n,
            "vwap": closes,
            "transactions": [100] * n,
            "security_id": [sid] * n,
        }
    )


def _splits(*rows):
    """(security_id, day index, factor) -> Massive split candidates."""
    return pl.DataFrame(
        {
            "security_id": [r[0] for r in rows],
            "bar_date": [D0 + timedelta(days=r[1]) for r in rows],
            "k": [[float(r[2])] for r in rows],
        },
        schema={"security_id": pl.String, "bar_date": pl.Date, "k": pl.List(pl.Float64)},
    )


NO_DIVS = pl.DataFrame(
    schema={"security_id": pl.String, "bar_date": pl.Date, "dividend": pl.Float64}
)
NO_DERIVED = pl.DataFrame(
    schema={"security_id": pl.String, "bar_date": pl.Date, "k_derived": pl.Float64}
)


def _run(bars, splits, overrides=None, unvalued=None, derived=NO_DERIVED):
    return prices._process(bars, splits, NO_DIVS, derived, None, overrides, unvalued)


# --------------------------------------------------------------------------- split checks


def test_split_one_bar_early_is_moved():
    # BMI 2016: the 2:1 record sits on day 4, the price halves on day 5.
    closes = [64.45, 65.81, 65.11, 64.85, 65.6, 32.89, 33.14, 33.39]
    out = _run(_bars(closes), _splits(("S", 4, 2.0)))
    assert out["split_factor"].to_list() == [1, 1, 1, 1, 1, 2, 1, 1]
    assert out["split_moved"][5] and out["split_rejected"][4]
    assert out["ret"][4] == pytest.approx(65.6 / 64.85 - 1)
    assert out["ret"][5] == pytest.approx(32.89 * 2 / 65.6 - 1)
    assert not out["ret_unknown"].any()
    assert (out["ret"].drop_nulls().abs() < 0.03).all()


def test_split_record_weeks_early_is_moved():
    # HEI 2018: a 5:4 record on day 2, the price drops by 1/1.25 eleven bars later.
    closes = [94.35, 93.7, 93.58] + [93.6 + 0.1 * i for i in range(10)] + [77.28, 78.7]
    out = _run(_bars(closes), _splits(("S", 2, 1.25)))
    assert out["split_factor"][2] == 1.0 and out["split_factor"][13] == 1.25
    assert out["ret"][2] == pytest.approx(93.58 / 93.7 - 1)
    assert out["ret"][13] == pytest.approx(77.28 * 1.25 / closes[12] - 1)


def test_forward_split_on_a_flat_day_is_dropped():
    # TGI 2022: a 1.3 "split" record, the price does not move.
    out = _run(_bars([11.89, 11.83, 11.75, 11.7]), _splits(("S", 2, 1.3)))
    assert out["split_rejected"][2] and out["split_factor"][2] == 1.0
    assert out["ret"][2] == pytest.approx(11.75 / 11.83 - 1)
    assert not out["ret_unknown"].any()


def test_reverse_split_with_an_unvalued_leg_has_no_return():
    # SLE 2012: 1-for-5 reverse split, but the price only rises 57% (a spinoff went out).
    out = _run(_bars([18.6, 18.5, 28.99, 29.75]), _splits(("S", 2, 0.2)))
    assert out["split_factor"][2] == 0.2
    assert out["ret_unknown"][2] and out["ret"][2] is None and out["ret_price"][2] is None
    assert not out["ret_suspect"][2]
    assert out["ret"][3] == pytest.approx(29.75 / 28.99 - 1)
    # the total-return index carries on flat through the unknown day
    assert out["tr_index"][2] == pytest.approx(out["tr_index"][1])


def test_real_split_with_a_real_move_is_kept():
    # TSLA 2020-08-31: 5:1 split and a real +12.6% day.
    out = _run(_bars([2250.0, 2213.4, 498.32, 475.05]), _splits(("S", 2, 5.0)))
    assert out["split_factor"][2] == 5.0 and not out["ret_unknown"].any()
    assert out["ret"][2] == pytest.approx(498.32 * 5 / 2213.4 - 1)


def test_split_override_replaces_the_record():
    # JNS 2017: Massive's 0.1 is Henderson's consolidation; holders got 0.4719 JHG per share.
    ov = pl.DataFrame(
        {"security_id": ["S"], "date": [D0 + timedelta(days=2)], "k_override": [0.4719]}
    )
    out = _run(_bars([14.25, 14.17, 30.6, 31.28]), _splits(("S", 2, 0.1)), overrides=ov)
    assert out["split_override"][2] and out["split_factor"][2] == 0.4719
    assert out["ret"][2] == pytest.approx(30.6 * 0.4719 / 14.17 - 1)
    assert not out["ret_unknown"].any()


def test_unvalued_actions_and_identity_breaks():
    unv = pl.DataFrame(
        {
            "security_id": ["S", "S"],
            "date": [D0 + timedelta(days=2), D0 + timedelta(days=4)],
            "_unvalued": [True, False],
            "_identity_break": [False, True],
        }
    )
    out = _run(_bars([65.5, 65.0, 32.05, 33.27, 80.0, 81.0]), _splits(), unvalued=unv)
    assert out["ret_unknown"].to_list() == [False, False, True, False, True, False]
    assert out["identity_break"].to_list() == [False] * 4 + [True, False]
    assert out["ret"][2] is None and out["ret"][4] is None
    assert out["ret"][5] == pytest.approx(81 / 80 - 1)


def test_long_pause_leaves_the_return_unvalued():
    """A bar more than MAX_GAP_SESSIONS sessions after the previous one has no return (a
    halt, a re-listing, a buyout re-listed under one CIK: First Data 2007 -> 2015), and the
    total-return index stays flat through it."""
    n = prices.MAX_GAP_SESSIONS
    bars = _bars([30.0, 31.0, 14.0, 14.5, 15.0]).with_columns(
        pl.Series("di", [0, 1, 2 + n, 3 + n, 3 + 2 * n], dtype=pl.UInt32)
    )
    out = _run(bars, _splits())
    # sessions 1 -> 2 + n is a pause of n + 1; 3 + n -> 3 + 2n is exactly n: still valued
    assert out["gap_unvalued"].to_list() == [False, False, True, False, False]
    assert out["ret_unknown"].to_list() == [False, False, True, False, False]
    assert out["ret"][2] is None and out["ret"][4] == pytest.approx(15.0 / 14.5 - 1)
    assert out["tr_index"][2] == pytest.approx(out["tr_index"][1])


def test_parent_link_bar_is_unvalued_unless_a_spinoff_factor_values_it():
    """Energizer's old line carried on as Edgewell (identity.PARENT_LINKS): 131.55 -> 97.50
    is the spinoff going out, not a return. A derived spinoff factor values the bar instead."""
    unv = pl.DataFrame(
        {
            "security_id": ["S"],
            "date": [D0 + timedelta(days=2)],
            "_unvalued": [False],
            "_identity_break": [False],
            "_parent_link": [True],
        }
    )
    bars = _bars([130.0, 131.55, 97.5, 98.0])
    out = _run(bars, _splits(), unvalued=unv)
    assert out["ret_unknown"].to_list() == [False, False, True, False]
    assert out["parent_link"][2] and not out["identity_break"].any()
    k = 131.55 / 97.5
    derived = pl.DataFrame(
        {"security_id": ["S"], "bar_date": [D0 + timedelta(days=2)], "k_derived": [k]}
    )
    out = _run(bars, _splits(), unvalued=unv, derived=derived)
    assert not out["ret_unknown"].any()
    assert out["ret"][2] == pytest.approx(0.0, abs=1e-9)


def test_unvalued_actions_mark_parent_link_bars():
    tmap = pl.DataFrame(
        [
            ("ENR@2004-01-02", "ENR", date(2004, 1, 2), date(2015, 6, 30), None),
            ("ENR@2004-01-02", "EPC", date(2015, 7, 1), date(2026, 1, 1), "spinoff_parent"),
            ("ENR@2015-07-01", "ENR", date(2015, 7, 1), date(2026, 1, 1), None),
        ],
        schema=["security_id", "ticker", "start_date", "end_date", "link_reason"],
        orient="row",
    )
    u = prices.unvalued_actions(tmap)
    got = u.filter("_parent_link").select("security_id", "date").rows()
    assert got == [("ENR@2004-01-02", date(2015, 7, 1))]


def test_hand_lists_are_well_formed():
    from veyra.clean import identity

    for rows in (prices.SPLIT_OVERRIDES, prices.UNVALUED_ACTIONS, identity.IDENTITY_BREAKS):
        keys = [(r[0], r[1]) for r in rows]
        assert len(keys) == len(set(keys))
        # price fixes stay inside 2004-2023; identity breaks also hold 9 holdout-year
        # corrections the user approved as data-only fixes (2026-12-17)
        last = date(2026, 12, 31) if rows is identity.IDENTITY_BREAKS else date(2023, 12, 31)
        for sid, d, *_ in rows:
            assert "@" in sid and date.fromisoformat(d) <= last
    assert prices.split_overrides()["k_override"].is_between(0.01, 100).all()
    u = prices.unvalued_actions()
    assert u.height == len(prices.UNVALUED_ACTIONS) + len(identity.IDENTITY_BREAKS)
    assert (u["_unvalued"] ^ u["_identity_break"]).all()


# ----------------------------------------------------------------- spinoff review (2026-12-19)

SPINOFF_REVIEW = Path(__file__).parents[1] / "docs/alpha_research/data_fixes/spinoff_review.csv"


def _manual(rows):
    return pl.DataFrame(
        {
            "security_id": [r[0] for r in rows],
            "bar_date": [D0 + timedelta(days=r[1]) for r in rows],
            "k_derived": [float(r[2]) for r in rows],
            "k_manual": [float(r[2]) for r in rows],
        }
    )


def test_manual_factor_values_a_spinoff_ex_day():
    """BAX 2015-07-01: 69.93 -> 38.86 is Baxalta going out (1 BXLT per share, BXLT closed
    31.50), not a -44% day. The hand factor values the bar, and being hand-checked it is not
    re-judged by the CA_MOVE rule nor left unknown on a parent-link bar."""
    bars = _bars([69.5, 69.93, 38.86, 38.3])
    out = _run(bars, _splits())
    assert out["ret"][2] == pytest.approx(38.86 / 69.93 - 1)  # the fake crash before the fix
    k = 1 + 31.50 / 38.86
    out = _run(bars, _splits(), derived=_manual([("S", 2, k)]))
    assert out["split_factor"][2] == pytest.approx(k) and not out["ret_unknown"].any()
    assert out["ret"][2] == pytest.approx((38.86 + 31.50) / 69.93 - 1)
    assert out["ret"][3] == pytest.approx(38.3 / 38.86 - 1)
    unv = pl.DataFrame(
        {
            "security_id": ["S"],
            "date": [D0 + timedelta(days=2)],
            "_unvalued": [False],
            "_identity_break": [False],
            "_parent_link": [True],
        }
    )
    out = _run(bars, _splits(), unvalued=unv, derived=_manual([("S", 2, k)]))
    assert not out["ret_unknown"].any() and out["parent_link"][2]


def test_missed_split_override_values_the_bar():
    """CNI 2013-12-02: Massive has no record of the 2:1 split (112.50 -> 57.77)."""
    ov = pl.DataFrame({"security_id": ["S"], "date": [D0 + timedelta(days=1)], "k_override": [2.0]})
    out = _run(_bars([112.5, 57.77, 58.2]), _splits(), overrides=ov)
    assert out["split_factor"][1] == 2.0 and not out["ret_unknown"].any()
    assert out["ret"][1] == pytest.approx(57.77 * 2 / 112.5 - 1)


def test_spinoff_review_entries():
    mf = {(r[0], r[1]): r[2] for r in prices.MANUAL_FACTORS}
    so = {(r[0], r[1]): r[2] for r in prices.SPLIT_OVERRIDES}
    ua = {(r[0], r[1]) for r in prices.UNVALUED_ACTIONS}
    assert len(mf) == len(prices.MANUAL_FACTORS)  # one entry per bar
    # a bar is valued one way only
    assert not (mf.keys() & so.keys()) and not (mf.keys() & ua) and not (so.keys() & ua)
    for sid, d, k, note in prices.MANUAL_FACTORS:
        assert "@" in sid and date.fromisoformat(d) <= date(2023, 12, 31)
        assert 0.1 < k < 10 and note
    assert mf[("BAX@2004-01-02", "2015-07-01")] == pytest.approx((38.86 + 31.50) / 38.86)
    assert mf[("HPQ@2004-01-02", "2015-11-02")] == pytest.approx(1 + 14.49 / 13.83)
    assert mf[("CEY@2004-01-02", "2008-07-03")] == pytest.approx(1 + 31.30 / 2 / 20.14)
    assert mf[("PNR@2004-01-02", "2018-05-01")] == pytest.approx(1 + 22.72 / 44.82)
    assert so[("CNI@2004-01-02", "2013-12-02")] == 2.0
    assert so[("VCG@2005-02-09", "2015-04-27")] == pytest.approx(1 / 6 + 0.2 * 27.51 / 10.61)
    assert ("FTI@2004-01-02", "2021-02-16") in ua  # Technip Energies: Paris only


def test_spinoff_review_csv_matches_the_hand_lists():
    """Every hand entry the review made is in the review table with the same factor, and every
    valued bar lands within a normal day's move (FST 2011-10-03 keeps -13.8%: Lone Pine itself
    fell 13% that day), except MYGN 2009-07-01, whose -24% after the 1-for-4 Myriad
    Pharmaceuticals spinoff is a real move on 7x normal volume."""
    real = {("MYGN@2004-01-02", "2009-07-01")}
    t = pl.read_csv(SPINOFF_REVIEW, infer_schema_length=None)
    assert t.columns == [
        "security_id", "ticker", "date", "panel_ret_before", "event", "ratio",
        "spinoff_first_close", "factor", "ret_after", "action", "source",
    ]  # fmt: skip
    mf = {(r[0], r[1]): r[2] for r in prices.MANUAL_FACTORS}
    so = {(r[0], r[1]): r[2] for r in prices.SPLIT_OVERRIDES}
    ua = {(r[0], r[1]) for r in prices.UNVALUED_ACTIONS}
    for action, table in (("MANUAL_FACTORS", mf), ("SPLIT_OVERRIDES", so)):
        rows = t.filter(pl.col("action") == action)
        assert rows.height > 0
        for r in rows.iter_rows(named=True):
            assert table[(r["security_id"], r["date"])] == pytest.approx(r["factor"], rel=1e-5)
            if (r["security_id"], r["date"]) not in real:
                assert abs(r["ret_after"]) < 0.15
    rows = t.filter(pl.col("action") == "UNVALUED_ACTIONS")
    assert {(r["security_id"], r["date"]) for r in rows.iter_rows(named=True)} <= ua
    assert t.filter(pl.col("action").str.starts_with("skipped")).height > 0


# --------------------------------------------------------------------------- panel


def test_identity_break_ends_membership_until_next_formation():
    T, N = 10, 2
    member = np.ones((T, N), bool)
    primary = member.copy()
    breaks = np.zeros((T, N), bool)
    breaks[3, 1] = True
    formation = np.zeros(T, bool)
    formation[[1, 6]] = True
    panel.end_membership_at_breaks(member, primary, breaks, formation)
    assert member[:, 0].all()
    assert member[:, 1].tolist() == [True] * 3 + [False] * 4 + [True] * 3
    assert (primary == member).all()


def test_delisting_return_on_the_first_missing_session():
    dates = np.arange(np.datetime64("2023-03-06"), np.datetime64("2023-03-14")).astype(
        "datetime64[D]"
    )
    ret = np.full((len(dates), 2), np.nan)
    ret[:4, 0] = 0.01  # A trades through 03-09
    ret[:6, 1] = 0.0  # B through 03-11, but its "first missing" session has a bar
    extra = {"r_on": ret.copy(), "r_vwap": ret.copy(), "r_id": ret.copy()}
    table = pl.DataFrame(
        {
            "security_id": ["A", "B", "C"],
            "first_missing": [date(2023, 3, 10), date(2023, 3, 9), date(2023, 3, 10)],
            "dlret": [-0.55, -0.3, 0.0],
        }
    )
    n = panel.add_delisting_returns(dates, ["A", "B"], ret, extra, table)
    assert n == 1
    assert ret[4, 0] == -0.55 and np.isnan(ret[5, 0])
    assert extra["r_on"][4, 0] == -0.55 and extra["r_vwap"][4, 0] == -0.55
    assert extra["r_id"][4, 0] == 0.0
    assert ret[3, 1] == 0.0  # untouched: B has a bar there


def test_cache_path_changes_when_an_input_is_rebuilt(tmp_path, monkeypatch):
    import os

    from veyra.intraday import trades as tr

    bars = tmp_path / "bars"
    (bars / "2023").mkdir(parents=True)
    f = bars / "2023" / "part-0.parquet"
    f.write_bytes(b"x")
    monkeypatch.setattr(prices, "BARS_DIR", bars)
    man = pl.DataFrame({"session_date": [date(2023, 1, 3)], "spec": ["a"], "status": ["ok"]})
    monkeypatch.setattr(tr, "read_manifest", lambda root=None: man)
    monkeypatch.setattr(delistings, "PATH", tmp_path / "delistings.parquet")
    end = date(2023, 12, 31)
    p0 = panel.cache_path(end, 2000)
    assert p0.name.startswith(f"panel_v{panel.CACHE_VERSION}_2008-01-02_2023-12-31_")
    assert panel.cache_path(end, 2000) == p0
    st = f.stat()
    os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns + 10**9))
    p1 = panel.cache_path(end, 2000)
    assert p1 != p0
    man2 = man.with_columns(pl.lit("b").alias("spec"))
    t1 = panel.tick_stamp(end, 2000)
    monkeypatch.setattr(tr, "read_manifest", lambda root=None: man2)
    # the tick-trade summary changes the stamp kept beside the file, not the file name
    assert panel.cache_path(end, 2000) == p1
    assert panel.tick_stamp(end, 2000) != t1
    # a bar file of a later year (the holdout) does not enter a 2023 panel's stamp
    p2 = panel.cache_path(end, 2000)
    (bars / "2024").mkdir()
    (bars / "2024" / "part-0.parquet").write_bytes(b"y")
    assert panel.cache_path(end, 2000) == p2


# --------------------------------------------------------------------------- delistings


def _cal(n=30, start=date(2023, 2, 1)):
    return pl.DataFrame({"date": [start + timedelta(days=i) for i in range(n)]})


def test_stops_only_members_whose_bars_end():
    cal = _cal()
    days = cal["date"].to_list()
    rows = []
    for sid, last, px in (("GONE", 9, 10.0), ("LEFT", 29, 20.0), ("OUT", 9, 5.0)):
        rows += [(sid, d, sid, px) for d in days[: last + 1]]
    bars = pl.DataFrame(rows, schema=["security_id", "date", "ticker", "close_clean"], orient="row")
    members = pl.DataFrame(
        {
            "date": days[:10] + days[:10],
            "security_id": ["GONE"] * 10 + ["LEFT"] * 10,  # LEFT leaves the universe, trades on
        }
    )
    st = delistings.stops(bars, cal, members)
    assert st["security_id"].to_list() == ["GONE"]  # OUT was never a member at its stop
    assert st["last_date"][0] == days[9] and st["first_missing"][0] == days[10]


def _stop(sid, ticker, last, ret_5=0.0, close=10.0, ret_60=0.0):
    return {
        "security_id": sid,
        "ticker": ticker,
        "last_date": last,
        "first_missing": last + timedelta(days=1),
        "last_close": close,
        "ret_5": ret_5,
        "ret_60": ret_60,
    }


def test_classify_stops():
    last = date(2020, 6, 1)
    st = pl.DataFrame(
        [
            _stop("MERG", "MERG", last),
            _stop("BANK", "BANK", last, close=0.8),
            _stop("DLST", "DLST", last, ret_60=-0.7),
            _stop("CALM", "CALM", last),
            _stop("COLL", "COLL", last, ret_5=-0.45),
            _stop("NONE", "NONE", last),
            _stop("CONT", "CONT", last),
            _stop("OLDN", "OLDN", last, ret_5=-0.6),
        ]
    )
    master = pl.DataFrame(
        {
            "security_id": ["MERG", "BANK", "DLST", "CALM", "COLL", "NONE", "CONT", "OLDN", "NEW"],
            "cik": ["1", "2", "3", "8", "4", "5", "6", "7", "6"],
            "primary_exchange": [
                "XNYS",
                "XNAS",
                "XNYS",
                "XNYS",
                "XASE",
                "XNAS",
                "XNYS",
                None,
                "XNYS",
            ],
            "first_date": [date(2004, 1, 2)] * 8 + [last + timedelta(days=3)],
        }
    )
    ciks = pl.DataFrame({"security_id": ["MERG"], "cik": ["11"]})  # a second CIK
    filings = pl.DataFrame(
        {
            "cik": ["11", "2", "2", "3", "3", "5", "8"],
            "filed": [last + timedelta(days=2), last - timedelta(days=100), last,
                      last + timedelta(days=1), last - timedelta(days=500), last - timedelta(days=900),
                      last + timedelta(days=1)],
            "form": ["8-K", "8-K", "DEFM14A", "25-NSE", "DEFM14A", "DEFM14A", "25-NSE"],
            "items": ["2.01,9.01", "1.03", None, None, None, None, None],
        }
    )  # fmt: skip
    out = delistings.classify(st, ciks, filings, master)
    got = {r["security_id"]: (r["class"], r["dlret"]) for r in out.iter_rows(named=True)}
    assert got["MERG"] == ("merger", 0.0)
    assert got["BANK"] == ("performance", -0.55)  # bankruptcy beats the merger proxy
    assert got["DLST"] == ("performance", -0.30)  # the old proxy is outside the window
    assert got["CALM"] == ("unclassified", 0.0)  # Form 25 at a steady price: not distress
    assert got["COLL"] == ("performance", -0.30)  # NYSE American
    assert got["NONE"] == ("unclassified", 0.0)
    assert got["CONT"] == ("continued", 0.0)
    assert got["OLDN"] == ("performance", -0.55)  # no exchange, four-letter ticker: Nasdaq
    ev = dict(out.select("security_id", "evidence").iter_rows())
    assert "2.01 8-K" in ev["MERG"] and "1.03" in ev["BANK"] and "successor NEW" in ev["CONT"]


def test_unclassified_stop_found_by_company_name():
    last = date(2018, 11, 28)
    st = pl.DataFrame([_stop("AET", "AET", last), _stop("XYZ", "XYZ", last, close=2.0)])
    master = pl.DataFrame(
        {
            "security_id": ["AET", "XYZ"],
            "cik": ["2648", "9"],
            "primary_exchange": ["XNYS", "XNAS"],
            "first_date": [date(2004, 1, 2)] * 2,
        }
    )
    empty = pl.DataFrame(
        schema={"cik": pl.String, "filed": pl.Date, "form": pl.String, "items": pl.String}
    )
    out = delistings.classify(st, pl.DataFrame(schema={"security_id": pl.String,
                                                        "cik": pl.String}), empty, master)  # fmt: skip
    assert out["class"].to_list() == ["unclassified"] * 2
    index = pl.DataFrame(
        {
            "cik": ["1122304", "1122304", "77"],
            "company": ["AETNA INC /PA/", "AETNA INC /PA/", "XYZ HOLDINGS"],
            "form": ["425", "25-NSE", "25-NSE"],
            "filed": [last - timedelta(days=30), last + timedelta(days=1), last],
        }
    )
    names = pl.DataFrame({"security_id": ["AET", "XYZ"], "name": ["Aetna Inc", "XYZ Corp"]})
    out = delistings.by_name(out, index, names)
    got = {r["security_id"]: (r["class"], r["dlret"]) for r in out.iter_rows(named=True)}
    assert got["AET"] == ("merger", 0.0)
    assert got["XYZ"] == ("performance", -0.55)
