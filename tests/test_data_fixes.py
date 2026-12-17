"""Hand-reviewed data fixes of 2026-12-17: identity re-cuts and manual links, CIK overrides,
delisting overrides, and how hand lists follow a re-cut. Synthetic data only."""

from datetime import date, timedelta

import polars as pl

from veyra.clean import cik_overrides, delistings, identity, prices

D0 = date(2020, 1, 1)
NO_EVENTS = pl.DataFrame(
    schema={
        "old_ticker": pl.String,
        "new_ticker": pl.String,
        "change_date": pl.Date,
        "composite_figi": pl.String,
    }
)
EMPTY_EXD = pl.DataFrame(schema={"exd_seg_id": pl.UInt32, "parent_seg_id": pl.UInt32})


def _seg(seg_id, ticker, start_di, end_di, cik=None, name=None, first_open=10.0, last_close=10.0):
    return {
        "seg_id": seg_id,
        "ticker": ticker,
        "start_di": start_di,
        "end_di": end_di,
        "start_date": D0 + timedelta(days=start_di),
        "end_date": D0 + timedelta(days=end_di),
        "n_bars": end_di - start_di + 1,
        "name": name,
        "cik": cik,
        "composite_figi": None,
        "share_class_figi": None,
        "first_open": first_open,
        "last_close": last_close,
        "head_dv": 1e7,
        "tail_dv": 1e7,
    }


def _segs(*rows):
    return pl.DataFrame(list(rows)).with_columns(
        pl.col("seg_id").cast(pl.UInt32),
        pl.col("start_di").cast(pl.UInt32),
        pl.col("end_di").cast(pl.UInt32),
        pl.col("n_bars").cast(pl.UInt32),
    )


def _cuts(*rows):
    return pl.DataFrame(
        [(t, D0 + timedelta(days=di), p) for t, di, p in rows],
        schema={"ticker": pl.String, "date": pl.Date, "prev_ticker": pl.String},
        orient="row",
    )


# --------------------------------------------------------------------------- identity


def test_cut_vetoes_a_false_price_continuity_link(monkeypatch):
    """O'Charley's was bought for cash; WageWorks listed the next day at about its price."""
    monkeypatch.setattr(identity, "event_changes", lambda: NO_EVENTS)
    chux = _seg(0, "CHUX", 0, 100, cik="1", name="O CHARLEYS", last_close=9.8)
    wage = _seg(1, "WAGE", 101, 200, cik="2", name="WAGEWORKS", first_open=10.1)
    seg = _segs(chux, wage)
    assert identity.find_links(seg, 300, EMPTY_EXD).height == 1
    links = identity.find_links(seg, 300, EMPTY_EXD, cuts=_cuts(("WAGE", 101, "CHUX")))
    assert links.height == 0
    sec = identity.assign_securities(seg, links)
    assert sorted(sec["security_id"].to_list()) == ["CHUX@2020-01-01", "WAGE@2020-04-11"]


def test_cut_old_line_gets_no_successor(monkeypatch):
    """At a mid-line cut the old company's segment must not link on to anything (Energizer's
    old line would otherwise join Edgewell, whose price is not the old Energizer's)."""
    monkeypatch.setattr(identity, "event_changes", lambda: NO_EVENTS)
    old = _seg(0, "ENR", 0, 100, cik="1", name="ENERGIZER HOLDINGS")
    new = _seg(1, "ENR", 101, 200, cik="2", name="ENERGIZER HOLDINGS NEW")
    epc = _seg(2, "EPC", 101, 200, cik="1", name="EDGEWELL PERSONAL CARE", first_open=6.0)
    seg = _segs(old, new, epc)
    assert identity.find_links(seg, 300, EMPTY_EXD).select("prev_seg", "seg_id").rows() == [(0, 2)]
    links = identity.find_links(seg, 300, EMPTY_EXD, cuts=_cuts(("ENR", 101, "ENR")))
    assert links.height == 0


def test_manual_link_wins_over_cut_and_evidence(monkeypatch):
    """Leucadia (LUK) became Jefferies Financial (JEF); price continuity had linked LUK to
    Perspecta's when-issued line, and nothing linked it to JEF."""
    monkeypatch.setattr(identity, "event_changes", lambda: NO_EVENTS)
    luk = _seg(0, "LUK", 0, 100, cik="1", name="LEUCADIA", last_close=25.0)
    prspw = _seg(1, "PRSPw", 101, 105, cik="2", name="PERSPECTA", first_open=25.5)
    jef = _seg(2, "JEF", 101, 200, cik="3", name="JEFFERIES FINANCIAL", first_open=24.0)
    seg = _segs(luk, prspw, jef)
    cuts = _cuts(("PRSPw", 101, "LUK"), ("JEF", 101, "JEF"))
    monkeypatch.setattr(
        identity,
        "MANUAL_LINKS",
        (("LUK", str(luk["end_date"]), "JEF", str(jef["start_date"]), ""),),
    )
    manual = identity.manual_links(seg)
    assert manual.rows() == [(0, 2)]
    links = identity.find_links(seg, 300, EMPTY_EXD, cuts=cuts, manual=manual)
    assert links.select("prev_seg", "seg_id", "link_reason").rows() == [(0, 2, "manual")]


def test_cut_segments_window():
    seg = _segs(
        _seg(0, "AAA", 0, 100),
        _seg(1, "AAA", 101, 200),  # cut here: no predecessor
        _seg(2, "BBB", 0, 90),  # ends 11 sessions before: not the old line
        _seg(3, "CCC", 0, 100),  # another ticker: untouched
    )
    no_in, no_out = identity.cut_segments(seg, _cuts(("AAA", 101, "AAA"), ("BBB", 101, "BBB")))
    assert sorted(no_in.to_list()) == [1]
    assert sorted(no_out.to_list()) == [0]


def test_identity_break_starts_a_segment():
    bars = pl.DataFrame(
        {
            "ticker": ["X"] * 6,
            "date": [D0 + timedelta(days=i) for i in range(6)],
            "di": list(range(6)),
            "open": [1.0] * 6,
            "close": [1.0] * 6,
            "dv": [1e6] * 6,
        }
    ).with_columns(pl.col("di").cast(pl.UInt32))
    breaks = pl.DataFrame(schema={"ticker": pl.String, "date": pl.Date, "break_reason": pl.String})
    breaks = identity._add_breaks(breaks, _cuts(("X", 3, "X")), "identity_break")
    seg = identity.build_segments(bars, breaks)
    assert seg.select("start_date", "end_date", "break_reason").rows() == [
        (D0, D0 + timedelta(days=2), None),
        (D0 + timedelta(days=3), D0 + timedelta(days=5), "identity_break"),
    ]


BREAKS = (
    ("OLD@2004-01-02", "2010-01-04", "NEW", "OLD", "test"),
    ("OLD@2004-01-02", "2015-01-05", "NEW2", "NEW", "test, second break"),
)


def _tmap(recut: bool) -> pl.DataFrame:
    rows = (
        [
            ("OLD@2004-01-02", "OLD", date(2004, 1, 2), date(2009, 12, 31)),
            ("NEW@2010-01-04", "NEW", date(2010, 1, 4), date(2014, 12, 31)),
            ("NEW2@2015-01-05", "NEW2", date(2015, 1, 5), date(2020, 1, 1)),
        ]
        if recut
        else [
            ("OLD@2004-01-02", "OLD", date(2004, 1, 2), date(2009, 12, 31)),
            ("OLD@2004-01-02", "NEW", date(2010, 1, 4), date(2014, 12, 31)),
            ("OLD@2004-01-02", "NEW2", date(2015, 1, 5), date(2020, 1, 1)),
        ]
    )
    return pl.DataFrame(
        rows, schema=["security_id", "ticker", "start_date", "end_date"], orient="row"
    )


def test_resolve_ids_follows_recut(monkeypatch):
    monkeypatch.setattr(identity, "IDENTITY_BREAKS", BREAKS)
    df = pl.DataFrame(
        {
            "security_id": ["OLD@2004-01-02"] * 3 + ["ZZZ@2004-01-02"],
            "date": [date(2008, 5, 1), date(2012, 5, 1), date(2016, 5, 1), date(2012, 5, 1)],
            "x": [1, 2, 3, 4],
        }
    )
    before = identity.resolve_ids(df, _tmap(recut=False))
    assert before.equals(df)
    assert identity.recut(_tmap(recut=False)).height == 0
    after = identity.resolve_ids(df, _tmap(recut=True))
    assert after["security_id"].to_list() == [
        "OLD@2004-01-02",
        "NEW@2010-01-04",
        "NEW2@2015-01-05",
        "ZZZ@2004-01-02",
    ]
    assert after["x"].to_list() == [1, 2, 3, 4]
    assert identity.recut(_tmap(recut=True)).height == 2


def test_resolve_ids_follows_a_manual_link(monkeypatch):
    """JEF's break bar ends up in LUK's security (MANUAL_LINKS), not in JEF@break."""
    monkeypatch.setattr(
        identity, "IDENTITY_BREAKS", (("JEF@2004-01-02", "2018-05-24", "JEF", "JEF", ""),)
    )
    tmap = pl.DataFrame(
        [
            ("JEF@2004-01-02", "JEF", date(2004, 1, 2), date(2013, 2, 28)),
            ("LUK@2004-01-02", "LUK", date(2004, 1, 2), date(2018, 5, 23)),
            ("LUK@2004-01-02", "JEF", date(2018, 5, 24), date(2026, 1, 1)),
        ],
        schema=["security_id", "ticker", "start_date", "end_date"],
        orient="row",
    )
    df = pl.DataFrame({"security_id": ["JEF@2004-01-02"], "date": [date(2020, 1, 2)]})
    assert identity.resolve_ids(df, tmap)["security_id"].to_list() == ["LUK@2004-01-02"]


def test_prices_hand_lists_follow_recut(monkeypatch):
    monkeypatch.setattr(identity, "IDENTITY_BREAKS", BREAKS)
    monkeypatch.setattr(prices, "UNVALUED_ACTIONS", (("OLD@2004-01-02", "2012-05-01", "x"),))
    monkeypatch.setattr(prices, "SPLIT_OVERRIDES", (("OLD@2004-01-02", "2016-05-02", 2.0, "x"),))
    monkeypatch.setattr(prices, "MANUAL_FACTORS", (("OLD@2004-01-02", "2008-05-01", 1.5, "x"),))
    u = prices.unvalued_actions(_tmap(recut=False))
    assert u.filter("_identity_break").height == 2  # before the rebuild: flagged
    u = prices.unvalued_actions(_tmap(recut=True))
    assert u.filter("_identity_break").height == 0  # re-cut: first bars, no flag
    assert u.filter("_unvalued")["security_id"].to_list() == ["NEW@2010-01-04"]
    assert prices.split_overrides(_tmap(recut=True))["security_id"].to_list() == ["NEW2@2015-01-05"]
    assert prices.manual_factors(_tmap(recut=True))["security_id"].to_list() == ["OLD@2004-01-02"]


def test_identity_hand_lists_are_well_formed():
    keys = [(r[0], r[1]) for r in identity.IDENTITY_BREAKS]
    assert len(keys) == len(set(keys))
    cuts = [(r[2], r[1]) for r in identity.IDENTITY_BREAKS]
    assert len(cuts) == len(set(cuts))
    for sid, d, ticker, prev, note in identity.IDENTITY_BREAKS:
        assert "@" in sid and ticker and prev and note
        # judged on 2004-2023 data, plus 9 holdout-year identity corrections the user approved
        # as data-only fixes (2026-12-17)
        assert date.fromisoformat(sid.split("@")[1]) < date.fromisoformat(d) <= date(2026, 12, 31)
    for a, da, b, db, note in identity.MANUAL_LINKS:
        assert a != b and date.fromisoformat(da) < date.fromisoformat(db) and note
    assert identity.breaks_table().height == len(identity.IDENTITY_BREAKS)


# --------------------------------------------------------------------------- CIKs


def test_cik_overrides_apply():
    master = pl.DataFrame(
        {
            "security_id": ["ALXN@2004-01-02", "TOWN@2007-10-09", "AAPL@2004-01-02"],
            "cik": ["0001347178", "0001170279", "0000320193"],
            "name": ["Alexion", "Towne Bank", "Apple"],
        }
    )
    out = cik_overrides.apply(master)
    assert out["cik"].to_list() == ["0000899866", None, "0000320193"]
    assert out.columns == master.columns and out.schema == master.schema


def test_cik_override_list_is_well_formed():
    t = cik_overrides.table()
    assert t.height == len(cik_overrides.CIK_OVERRIDES)
    assert t["security_id"].n_unique() == t.height
    assert t["cik"].drop_nulls().str.contains(r"^\d{10}$").all()
    assert all("@" in s and note for s, _, note in cik_overrides.CIK_OVERRIDES)


# --------------------------------------------------------------------------- delistings


def _stops():
    return pl.DataFrame(
        {
            "security_id": ["CAGC@2009-09-21", "PKZ@2004-01-02", "OTHER@2004-01-02"],
            "ticker": ["CAGC", "PKZ", "OTHER"],
            "last_date": [date(2011, 3, 11), date(2005, 10, 26), date(2010, 1, 4)],
            "class": ["unclassified", "unclassified", "merger"],
            "reason": ["delisting filing, no distress", "delisting filing, no distress", "merger"],
            "dlret": [0.0, 0.0, 0.0],
        }
    )


def test_delisting_overrides_apply(monkeypatch):
    monkeypatch.setattr(
        delistings,
        "DELISTING_OVERRIDES",
        (
            ("CAGC@2009-09-21", "CAGC", "2011-03-11", "performance", -0.55, "fraud"),
            ("PKZ@2004-01-02", "PKZ", "2005-10-26", "merger", 0.0, "bought for cash"),
            ("GONE@2004-01-02", "GONE", "2006-01-03", "voluntary", 0.0, "not a stop any more"),
        ),
    )
    out, miss = delistings.apply_overrides(_stops())
    assert out["class"].to_list() == ["performance", "merger", "merger"]
    assert out["dlret"].to_list() == [-0.55, 0.0, 0.0]
    assert out["reason"].to_list() == ["review: fraud", "review: bought for cash", "merger"]
    assert miss["security_id"].to_list() == ["GONE@2004-01-02"]
    assert out.columns == _stops().columns


def test_delisting_overrides_follow_recut(monkeypatch):
    monkeypatch.setattr(identity, "IDENTITY_BREAKS", BREAKS)
    monkeypatch.setattr(
        delistings,
        "DELISTING_OVERRIDES",
        (("OLD@2004-01-02", "NEW", "2014-12-31", "performance", -0.3, "failed"),),
    )
    st = pl.DataFrame(
        {
            "security_id": ["NEW@2010-01-04"],
            "ticker": ["NEW"],
            "last_date": [date(2014, 12, 31)],
            "class": ["unclassified"],
            "reason": ["no evidence"],
            "dlret": [0.0],
        }
    )
    out, miss = delistings.apply_overrides(st, _tmap(recut=True))
    assert out["dlret"].to_list() == [-0.3] and miss.height == 0


def test_delisting_override_list_is_well_formed():
    t = delistings.overrides_table()
    assert t.height == 81  # the 83 reviewed less TSAI and QSII, joined by MANUAL_LINKS
    assert t.select("security_id", "last_date").n_unique() == t.height
    assert t["class"].is_in(list(delistings.CLASSES)).all()
    perf = t.filter(pl.col("class") == "performance")
    assert perf["dlret"].is_in([delistings.PERF_NYSE, delistings.PERF_NASDAQ]).all()
    assert (t.filter(pl.col("class") != "performance")["dlret"] == 0).all()
    assert sorted(perf["security_id"].to_list()) == ["CAGC@2009-09-21", "WATG@2007-08-09"]
    # forced off the exchange for missed filings at a stable price: 0 (user, 2026-12-17)
    forced = t.filter(pl.col("class") == "forced_stable")["security_id"].to_list()
    assert sorted(forced) == ["AH@2010-05-20", "HGR@2004-01-02", "MERQ@2004-01-02"]


def test_remap_ids_rekeys_a_cache_to_the_recut_map():
    df = pl.DataFrame(
        {
            "security_id": ["OLD@2004-01-02"] * 3 + ["ZZZ@2004-01-02", "OLD@2004-01-02"],
            "date": [date(2008, 5, 1), date(2012, 5, 1), date(2016, 5, 1), date(2012, 5, 1)]
            + [date(2030, 1, 1)],
            "x": [1, 2, 3, 4, 5],
        }
    )
    out = identity.remap_ids(df, _tmap(recut=False), _tmap(recut=True))
    assert out["security_id"].to_list() == [
        "OLD@2004-01-02",
        "NEW@2010-01-04",
        "NEW2@2015-01-05",
        "ZZZ@2004-01-02",
        "OLD@2004-01-02",  # no segment covers it: unchanged
    ]
    assert out["x"].to_list() == [1, 2, 3, 4, 5] and out.columns == df.columns
    assert identity.remap_ids(df, _tmap(recut=True), _tmap(recut=True)).equals(df)


def test_no_delisting_override_on_a_manual_link():
    """A line ``identity.MANUAL_LINKS`` joins to its successor does not stop at the link, so
    an override there would match nothing (``reviewed_not_found``)."""
    t = delistings.overrides_table().with_columns(
        pl.Series("ticker", [r[1] for r in delistings.DELISTING_OVERRIDES])
    )
    links = {(old, date.fromisoformat(last)) for old, last, *_ in identity.MANUAL_LINKS}
    hits = [r for r in t.select("ticker", "last_date").iter_rows() if r in links]
    assert hits == []
