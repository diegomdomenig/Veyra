"""Round-3 data-layer fixes (2026-12-18): links between security types, the point-in-time
type of the universe, linker-link jumps, foreign and duplicate dividends, the ticker guard on
trade features, and deterministic ticker details. Synthetic data only."""

import os
from datetime import date, timedelta

import polars as pl
import pytest

from veyra import universe
from veyra.clean import identity, prices
from veyra.research import panel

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


def _seg(seg_id, ticker, start_di, end_di, cik=None, name=None, typ=None, open_=10.0, close=10.0):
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
        "first_open": open_,
        "last_close": close,
        "head_dv": 1e7,
        "tail_dv": 1e7,
        "type_reliable": typ,
        "type_any": typ,
    }


def _segs(*rows):
    return pl.DataFrame(list(rows)).with_columns(
        pl.col("seg_id").cast(pl.UInt32),
        pl.col("start_di").cast(pl.UInt32),
        pl.col("end_di").cast(pl.UInt32),
        pl.col("n_bars").cast(pl.UInt32),
    )


# --------------------------------------------------------------------------- identity: types


def test_no_link_from_a_common_stock_into_a_preferred_even_on_the_cik(monkeypatch):
    """BancorpSouth (BXS) ran into a Cadence preferred (CADEpA) on the shared CIK."""
    monkeypatch.setattr(identity, "event_changes", lambda: NO_EVENTS)
    bxs = _seg(0, "BXS", 0, 100, cik="1", name="BANCORPSOUTH BANK", typ="CS")
    pfd = _seg(1, "CADEpA", 101, 200, cik="1", name="BANCORPSOUTH BANK 5.5% PFD", typ="PFD")
    assert identity.find_links(_segs(bxs, pfd), 300, EMPTY_EXD).height == 0
    # the same pair, both common stock, links
    cs = {**pfd, "ticker": "CADE", "name": "CADENCE BANK", "type_reliable": "CS", "type_any": "CS"}
    assert identity.find_links(_segs(bxs, cs), 300, EMPTY_EXD).rows() == [(0, 1, "same_cik")]


def test_no_link_from_a_common_stock_into_an_adr_on_price(monkeypatch):
    """Nielsen (NLSN) ran into Rentokil's ADR (RTO), listed next day near its price."""
    monkeypatch.setattr(identity, "event_changes", lambda: NO_EVENTS)
    nlsn = _seg(0, "NLSN", 0, 100, cik="1", name="NIELSEN HOLDINGS", typ="CS", close=28.0)
    rto = _seg(1, "RTO", 101, 200, cik="2", name="RENTOKIL INITIAL", typ="ADRC", open_=28.5)
    assert identity.find_links(_segs(nlsn, rto), 300, EMPTY_EXD).height == 0
    # untyped (no evidence either way): the price link stands
    plain = {**rto, "type_reliable": None, "type_any": None}
    assert identity.find_links(_segs(nlsn, plain), 300, EMPTY_EXD).height == 1
    # a CS label from before 2016 only does not tell an ADR apart (Matsushita -> Panasonic)
    old = {**nlsn, "type_reliable": None}
    assert identity.find_links(_segs(old, rto), 300, EMPTY_EXD).height == 1
    # ... but it does tell a preferred apart
    pfd = {**rto, "type_reliable": "PFD", "type_any": "PFD", "name": "RTO 6% PFD"}
    assert identity.find_links(_segs(old, pfd), 300, EMPTY_EXD).height == 0


def test_figi_links_cross_types(monkeypatch):
    """TOTAL's ADR (TOT, ADRC) runs on as TTE, which Massive types CS, on one composite FIGI."""
    monkeypatch.setattr(identity, "event_changes", lambda: NO_EVENTS)
    tot = {**_seg(0, "TOT", 0, 100, cik="1", name="TOTAL SE", typ="ADRC"), "composite_figi": "F1"}
    tte = {**_seg(1, "TTE", 101, 200, cik="1", name="TOTALENERGIES SE", typ="CS"),
           "composite_figi": "F1"}  # fmt: skip
    assert identity.find_links(_segs(tot, tte), 300, EMPTY_EXD).rows() == [(0, 1, "same_figi")]


def test_hand_links_cross_types(monkeypatch):
    monkeypatch.setattr(identity, "event_changes", lambda: NO_EVENTS)
    seg = _segs(
        _seg(0, "AAA", 0, 100, cik="1", name="AAA CORP", typ="CS"),
        _seg(1, "AAAU", 101, 200, cik="1", name="AAA CORP UNITS", typ="UNIT"),
    )
    manual = pl.DataFrame(
        {"seg_id_a": [0], "seg_id_b": [1], "link_reason": ["manual"]},
        schema={"seg_id_a": pl.UInt32, "seg_id_b": pl.UInt32, "link_reason": pl.String},
    )
    assert identity.find_links(seg, 300, EMPTY_EXD).height == 0
    assert identity.find_links(seg, 300, EMPTY_EXD, manual=manual).rows() == [(0, 1, "manual")]


def test_segment_types_and_conflict_rule():
    seg = _segs(
        _seg(0, "A", 0, 10, name="A CORP", typ="CS"),
        _seg(1, "B", 0, 10, name="B CORP"),  # no type: CS by default, a guess
        _seg(2, "C", 0, 10, name="C PLC SPONSORED ADR"),  # ADR by name
        _seg(3, "D", 0, 10),  # nothing at all
        {**_seg(4, "E", 0, 10, name="E CORP", typ="CS"), "type_reliable": None},  # pre-2016
    )
    t = identity.segment_types(seg).sort("seg_id")
    assert t["seg_type"].to_list() == ["CS", "CS", "ADRC", "UNKNOWN", "CS"]
    assert t["seg_type_source"].to_list()[:4] == [
        "snapshot_2016+", "default_named", "name_pattern", "none"
    ]  # fmt: skip
    assert "seg_type" not in seg.columns and set(seg.columns) <= set(t.columns)
    new, old, guess = "snapshot_2016+", "snapshot_pre2016", "default_named"
    pairs = pl.DataFrame(
        [
            ("CS", new, "PFD", new, True),
            ("CS", guess, "ETF", new, False),  # a guess is no evidence
            ("CS", new, "OS", new, False),
            ("PFD", new, "CS", new, True),
            ("ADRC", new, "CS", new, True),
            ("ETF", new, "PFD", new, False),  # neither is a common stock
            ("CS", old, "ADRC", "name_pattern", False),  # pre-2016 CS: maybe an ADR
            ("FUND", new, "CS", old, False),  # ... or a fund
            ("CS", old, "UNIT", new, True),  # but not a unit
            ("CS", new, "ETF", old, False),  # R&B Inc, labelled ETF before 2016 (Dorman)
            ("CS", new, "ADRC", "name_pattern", True),  # "... SPON ADR" in the name
        ],
        schema=["seg_type_a", "seg_type_source_a", "seg_type_b", "seg_type_source_b", "want"],
        orient="row",
    )
    got = pairs.select(identity.type_conflict()).to_series().to_list()
    assert got == pairs["want"].to_list()


def test_pit_types_fill_untyped_segments_from_the_line():
    tmap = pl.DataFrame(
        [
            ("X@1", "X", date(2010, 1, 4), date(2012, 5, 1), 0, "CS", "CS", "X CORP"),
            ("X@1", "XD", date(2012, 5, 2), date(2012, 5, 20), 1, None, None, None),
            ("X@1", "X", date(2012, 5, 21), date(2018, 1, 2), 2, "CS", "CS", "X CORP"),
            ("X@1", "XPA", date(2018, 1, 3), date(2020, 1, 2), 3, "PFD", "PFD", "X 6% PFD"),
            ("Y@1", "Y", date(2010, 1, 4), date(2020, 1, 2), 0, None, None, None),
            # an ADR typed CS before 2016 keeps its line's ADR type; a 2016+ CS label does not
            ("M@1", "MC", date(2004, 1, 2), date(2008, 9, 30), 0, None, "CS", "MATSUSHITA"),
            ("M@1", "PC", date(2008, 10, 1), date(2013, 4, 1), 1, None, "ADRC", "PANASONIC ADR"),
            ("N@1", "NLSN", date(2011, 1, 26), date(2022, 10, 11), 0, "CS", "CS", "NIELSEN"),
            ("N@1", "RTO", date(2022, 10, 12), date(2026, 1, 2), 1, "ADRC", "ADRC", "RENTOKIL"),
            ("R@1", "RBIN", date(2004, 1, 2), date(2006, 5, 25), 0, None, "ETF", "R & B INC"),
            ("R@1", "DORM", date(2006, 5, 26), date(2026, 1, 2), 1, "CS", "CS", "DORMAN"),
        ],
        schema=["security_id", "ticker", "start_date", "end_date", "seg_order", "type_reliable",
                "type_any", "name"],
        orient="row",
    )  # fmt: skip
    master = pl.DataFrame(
        {
            "security_id": ["X@1", "Y@1", "M@1", "N@1", "R@1"],
            "type": ["PFD", "ETF", "ADRC", "ADRC", "CS"],
        }
    )
    t = identity.pit_types(tmap, master).sort("security_id", "start_date")
    assert t["seg_type"].to_list() == [
        "ADRC", "ADRC", "CS", "ADRC", "CS", "CS", "CS", "CS", "CS", "PFD", "ETF"
    ]  # fmt: skip


# --------------------------------------------------------------------------- universe


def test_universe_type_is_the_segment_of_the_formation_date():
    """A common stock's years stay eligible after its line ran into a preferred; an earlier
    unit line enters only from its common-stock segment."""
    seg_types = pl.DataFrame(
        [
            ("BXS@1", "BXS", date(2004, 1, 2), date(2021, 10, 28), "CS"),
            ("BXS@1", "CADEpA", date(2021, 11, 1), date(2026, 1, 2), "PFD"),
            ("S@1", "SU", date(2019, 1, 2), date(2019, 6, 28), "UNIT"),
            ("S@1", "S", date(2019, 7, 1), date(2026, 1, 2), "CS"),
        ],
        schema=["security_id", "ticker", "start_date", "end_date", "seg_type"],
        orient="row",
    )
    stats = pl.DataFrame(
        [
            ("BXS@1", "BXS", date(2015, 3, 31), 1.0),
            ("BXS@1", "CADEpA", date(2022, 3, 31), 2.0),
            ("S@1", "SU", date(2019, 5, 31), 3.0),
            ("S@1", "S", date(2019, 7, 31), 4.0),
            ("Z@1", "Z", date(2019, 7, 31), 5.0),  # no segment: dropped
        ],
        schema=["security_id", "ticker", "formation_date", "adv"],
        orient="row",
    )
    out = universe.common_at_formation(stats, seg_types)
    assert out["adv"].to_list() == [1.0, 4.0]
    assert out.columns == stats.columns


# --------------------------------------------------------------------------- prices: links

D1 = date(2015, 8, 3)


def _bars(closes, tickers, sid="S"):
    n = len(closes)
    return pl.DataFrame(
        {
            "date": [D1 + timedelta(days=i) for i in range(n)],
            "ticker": tickers,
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


NO_SPLITS = pl.DataFrame(
    schema={"security_id": pl.String, "bar_date": pl.Date, "k": pl.List(pl.Float64)}
)
NO_DIVS = pl.DataFrame(
    schema={"security_id": pl.String, "bar_date": pl.Date, "dividend": pl.Float64}
)
NO_DERIVED = pl.DataFrame(
    schema={"security_id": pl.String, "bar_date": pl.Date, "k_derived": pl.Float64}
)


def _link_tmap(reason):
    return pl.DataFrame(
        [
            ("S", "JDSU", D1, D1 + timedelta(days=1), 0, None),
            ("S", "VIAV", D1 + timedelta(days=2), D1 + timedelta(days=9), 1, reason),
        ],
        schema=["security_id", "ticker", "start_date", "end_date", "seg_order", "link_reason"],
        orient="row",
    )


def test_linker_link_jump_is_left_unvalued():
    """JDSU -> VIAV (the Lumentum spinoff, -42.6%) joined by the linker on the CIK."""
    bars = _bars([20.0, 20.5, 11.77, 11.9], ["JDSU", "JDSU", "VIAV", "VIAV"])
    unv = prices.unvalued_actions(_link_tmap("same_cik"))
    assert unv.filter("_linker_link").select("security_id", "date").rows() == [
        ("S", D1 + timedelta(days=2))
    ]
    out = prices._process(bars, NO_SPLITS, NO_DIVS, NO_DERIVED, None, None, unv)
    assert out["ret_unknown"].to_list() == [False, False, True, False]
    assert out["linker_link"][2] and out["linker_unvalued"][2]
    assert out["tr_index"][2] == pytest.approx(out["tr_index"][1])  # flat
    assert out["ret"][3] == pytest.approx(11.9 / 11.77 - 1)
    # a small move across the link is valued
    calm = _bars([20.0, 20.5, 19.0, 19.1], ["JDSU", "JDSU", "VIAV", "VIAV"])
    out = prices._process(calm, NO_SPLITS, NO_DIVS, NO_DERIVED, None, None, unv)
    assert not out["ret_unknown"].any() and out["linker_link"][2]
    assert prices._stats(out)["linker_links"] == 1


def test_hand_links_are_not_linker_links():
    for reason in ("manual", "spinoff_parent", None):
        assert prices.unvalued_actions(_link_tmap(reason)).filter("_linker_link").is_empty()
    # same ticker on both sides (a reused-ticker continuation): no ticker change, no flag
    same = _link_tmap("same_figi").with_columns(pl.lit("JDSU").alias("ticker"))
    assert prices.linker_links(same).is_empty()


def test_hand_checked_factor_values_a_linker_link_bar():
    """GNCMA -> GLIBA: 0.63 GLIBA and 0.2 GLIBP per share (``SPLIT_OVERRIDES``)."""
    bars = _bars([36.0, 36.28, 54.73, 53.87], ["GNCMA", "GNCMA", "GLIBA", "GLIBA"])
    unv = prices.unvalued_actions(_link_tmap("same_cik"))
    k = 0.63 + 0.2 * 22.75 / 54.73
    ov = pl.DataFrame({"security_id": ["S"], "date": [D1 + timedelta(days=2)], "k_override": [k]})
    out = prices._process(bars, NO_SPLITS, NO_DIVS, NO_DERIVED, None, ov, unv)
    assert not out["ret_unknown"].any()
    assert out["ret"][2] == pytest.approx(54.73 * k / 36.28 - 1)


def test_named_linker_jumps_are_hand_listed():
    parents = {(r[0], r[2]) for r in identity.PARENT_LINKS}
    assert {("HB", "HRC"), ("JDSU", "VIAV"), ("NCR", "VYX")} <= parents
    assert ("QVCA", "QRTEA") in {(r[0], r[2]) for r in identity.MANUAL_LINKS}
    assert ("LVNTA@2012-08-10", "2018-03-12") in {(r[0], r[1]) for r in identity.IDENTITY_BREAKS}
    assert ("GNCMA@2004-01-02", "2018-03-12") in {(r[0], r[1]) for r in prices.SPLIT_OVERRIDES}


# --------------------------------------------------------------------------- prices: dividends


def _div_inputs(tmp_path, monkeypatch, records):
    """Raw dividend records -> load_dividend_events with a 1:1 FX table."""
    raw = pl.DataFrame(
        records,
        schema={
            "ticker": pl.String,
            "ex_dividend_date": pl.String,
            "cash_amount": pl.Float64,
            "currency": pl.String,
            "distribution_type": pl.String,
        },
        orient="row",
    )
    f = tmp_path / "dividends.parquet"
    raw.write_parquet(f)
    monkeypatch.setattr(prices.bulk, "path_for", lambda name: f)
    rates = pl.DataFrame(
        {"currency": ["JPY"], "date": [date(2011, 3, 1)], "usd_per_unit": [0.0121]},
    )
    return rates


def test_foreign_record_never_uses_the_current_ticker(tmp_path, monkeypatch):
    """Newpark (NR) took the OTC symbol NPKI in 2024; NPKI's JPY 7.5 records of 2011 belong to
    another issuer. A USD record under the current ticker still goes to the line."""
    rates = _div_inputs(
        tmp_path,
        monkeypatch,
        [
            ("NPKI", "2011-03-29", 7.5, "JPY", "CD"),
            ("NPKI", "2011-06-29", 0.05, "USD", "CD"),
        ],
    )
    bars = pl.DataFrame(
        {
            "security_id": ["N"] * 3,
            "ticker": ["NR", "NR", "NPKI"],
            "date": [date(2011, 3, 29), date(2011, 6, 29), date(2024, 12, 20)],
        }
    )
    tmap = pl.DataFrame(
        [
            ("N", "NR", date(2004, 1, 2), date(2024, 12, 19)),
            ("N", "NPKI", date(2024, 12, 20), date(2026, 1, 2)),
        ],
        schema=["security_id", "ticker", "start_date", "end_date"],
        orient="row",
    )
    d, st = prices.load_dividend_events(bars, tmap, rates)
    assert d.select("bar_date", "dividend").rows() == [(date(2011, 6, 29), 0.05)]
    assert st["dividend_records_via_current_ticker"] == 1
    assert st["dividend_records_unmatched"] == 1


def test_same_payment_under_two_distribution_types_counts_once(tmp_path, monkeypatch):
    rates = _div_inputs(
        tmp_path,
        monkeypatch,
        [
            ("ABC", "2015-03-02", 0.25, "USD", "recurring"),
            ("ABC", "2015-03-02", 0.25, "USD", "unknown"),  # an untyped copy
            ("ABC", "2015-03-02", 1.00, "USD", "special"),  # another payment that day
            ("ABC", "2015-06-01", 0.25, "USD", "recurring"),
            ("ABC", "2015-06-01", 0.25, "USD", "recurring"),  # filed twice
        ],
    )
    bars = pl.DataFrame(
        {
            "security_id": ["A", "A"],
            "ticker": ["ABC", "ABC"],
            "date": [date(2015, 3, 2), date(2015, 6, 1)],
        }
    )
    tmap = pl.DataFrame(
        [("A", "ABC", date(2004, 1, 2), date(2026, 1, 2))],
        schema=["security_id", "ticker", "start_date", "end_date"],
        orient="row",
    )
    d, st = prices.load_dividend_events(bars, tmap, rates)
    assert sorted(d.select("bar_date", "dividend").rows()) == [
        (date(2015, 3, 2), 1.25),
        (date(2015, 6, 1), 0.25),
    ]
    assert st["dividend_records_duplicate"] == 2


def _recs(rows):
    return pl.DataFrame(
        [("S", date.fromisoformat(d), a, "USD", t) for d, a, t in rows],
        schema=["security_id", "event_date", "cash_amount", "currency", "distribution_type"],
        orient="row",
    )


def test_regular_dividend_and_an_equal_special_are_two_payments():
    """Freeport 2022: 0.075 base and 0.075 variable each quarter; Macerich 2015-11-09: a 2.00
    special also filed as recurring, against a 0.65 regular dividend."""
    fcx = _recs([
        ("2022-01-13", 0.075, "recurring"),
        ("2022-04-13", 0.075, "recurring"), ("2022-04-13", 0.075, "special"),
        ("2022-07-14", 0.075, "special"), ("2022-07-14", 0.075, "recurring"),
    ])  # fmt: skip
    out, st = prices._dedupe_dividends(fcx)
    assert out.height == 5 and st["dividend_regular_plus_equal_special"] == 2
    assert out.columns == fcx.columns
    mac = _recs([
        ("2015-08-10", 0.65, "recurring"),
        ("2015-11-09", 2.0, "special"), ("2015-11-09", 2.0, "recurring"),
        ("2015-11-09", 2.0, "unknown"),
        ("2016-02-17", 0.68, "recurring"),
    ])  # fmt: skip
    out, st = prices._dedupe_dividends(mac)
    assert out.filter(pl.col("event_date") == date(2015, 11, 9))["cash_amount"].to_list() == [2.0]
    assert st == {"dividend_records_duplicate": 2, "dividend_regular_plus_equal_special": 0}
    # a preferred's dividend filed as recurring and irregular is one payment
    pfd = _recs([("2013-12-27", 0.5, "irregular"), ("2013-12-27", 0.5, "recurring")])
    out, _ = prices._dedupe_dividends(pfd)
    assert out["distribution_type"].to_list() == ["recurring"]


# --------------------------------------------------------------------------- panel


def test_session_vwap_keeps_only_rows_under_the_bars_ticker(monkeypatch):
    from veyra.intraday import trades as tr

    d = [date(2022, 1, 3), date(2022, 1, 4)]
    feats = pl.DataFrame(
        {
            "security_id": ["IR@1", "IR@1", "B@1"],
            "session_date": [d[0], d[1], d[0]],
            "ticker": ["IR", "TT", "B"],
            "vwap": [59.6, 195.0, 10.0],
        }
    )
    bars = pl.DataFrame(
        {
            "security_id": ["IR@1", "IR@1", "B@1"],
            "date": [d[0], d[1], d[0]],
            "ticker": ["TT", "TT", "B"],
        }
    )
    monkeypatch.setattr(tr, "scan", lambda *a, **k: feats.lazy())
    monkeypatch.setattr(prices, "scan_research", lambda: bars.lazy())
    out = panel._session_vwap(["IR@1", "B@1"], d[0], d[1], date(2023, 12, 29)).collect()
    assert sorted(out.rows()) == [("B@1", d[0], 10.0), ("IR@1", d[1], 195.0)]


def test_input_stamp_follows_the_trade_parts_it_reads(tmp_path, monkeypatch):
    from veyra.clean import delistings
    from veyra.intraday import trades as tr

    monkeypatch.setattr(prices, "BARS_DIR", tmp_path / "bars")
    monkeypatch.setattr(delistings, "PATH", tmp_path / "delistings.parquet")
    monkeypatch.setattr(tr, "OUT_DIR", tmp_path / "trades")
    monkeypatch.setattr(tr, "read_manifest", lambda root=None: pl.DataFrame())
    monkeypatch.setattr(panel.config, "HOLDOUT_OPEN", False)
    research = tr.parts_dir(2022, tmp_path / "trades") / "2022-01.parquet"
    sealed = tr.parts_dir(2024, tmp_path / "trades") / "2024-01.parquet"
    for f in (research, sealed):
        f.parent.mkdir(parents=True)
        f.write_bytes(b"x")
    end = date(2023, 12, 31)
    s0 = panel.input_stamp(end, 2000, ticks=False)
    st = research.stat()
    os.utime(research, ns=(st.st_atime_ns, st.st_mtime_ns + 10**9))  # re-keyed
    s1 = panel.input_stamp(end, 2000, ticks=False)
    assert s1 != s0
    st = sealed.stat()
    os.utime(sealed, ns=(st.st_atime_ns, st.st_mtime_ns + 10**9))  # sealed: not read
    assert panel.input_stamp(end, 2000, ticks=False) == s1


# --------------------------------------------------------------------------- ticker details


def test_scan_monthly_keeps_one_row_per_pair_whatever_the_file_order(tmp_path, monkeypatch):
    from veyra.ingest import details

    monkeypatch.setattr(details, "MONTHLY_DIR", tmp_path)
    d = date(2009, 3, 31)

    def write(name, rows):
        pl.DataFrame(rows, schema=details.SCHEMA).write_parquet(tmp_path / name)

    # the month-end file was re-fetched (force) after the top-ups: it wins
    a_new = {"ticker": "A", "date": d, "found": True, "name": "A new"}
    a_old = {"ticker": "A", "date": d, "found": True, "name": "A old"}
    write(f"{d}.parquet", [a_new, {"ticker": "B", "date": d, "found": False}])
    write(f"{d}.c1.parquet", [a_old, {"ticker": "B", "date": d, "found": True, "name": "B c1"}])
    write(f"{d}.c2.parquet", [{"ticker": "B", "date": d, "found": True, "name": "B c2"}])
    got = details.scan_monthly().collect().sort("ticker")
    assert got.select("ticker", "name").rows() == [("A", "A new"), ("B", "B c1")]
    assert got.columns == list(details.SCHEMA)
