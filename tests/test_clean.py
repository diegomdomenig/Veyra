from datetime import date, timedelta

import polars as pl
import pytest

from veyra.clean import identity, names, prices

# --------------------------------------------------------------------------- names


def test_names_similar():
    assert names.names_similar("GOOGLE INC", "GOOGLE INC CLASS C")
    assert names.names_similar("Waste Management, Inc.", "WASTE MANAGEMENT INC(NEW)")
    assert not names.names_similar("QWEST COMMUNICATIONS INTL", "QUINTILES TRANSNATIONAL")
    assert not names.names_similar("FIRST BANCORP", "FIRST SOLAR INC")
    assert names.names_similar(None, "X") is None


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("SPDR S&P 500 ETF TRUST", "ETF"),
        ("POWERSHARES QQQ TR UNIT SER 1", "ETF"),
        ("BAIDU INC SPON ADR RPTNG ORD SHS", "ADRC"),
        ("APPLE INC", None),
        ("NORTHERN TRUST CORP", None),  # a bank, not a fund
        ("QIHOO 360 TECHNOLOGY CO LTD ADS RPSTG 3 CL A SHS", "ADRC"),
        ("ADS-TEC ENERGY PLC Ordinary Shares", None),
    ],
)
def test_type_from_name(name, expected):
    assert names.type_from_name(name) == expected


def test_ticker_flags():
    assert names.is_test_ticker("ZVZZT") and names.is_test_ticker("AAZST")
    assert not names.is_test_ticker("ZM")


# --------------------------------------------------------------------------- price helpers


def test_pick_split_resolves_conflicts_with_price():
    # Price fell ~10x: the 1-for-10 forward split explains it, the reverse split does not.
    assert prices._pick_split(0.1, [10.0, 1 / 3]) == 10.0
    assert prices._pick_split(None, [2.0]) == 2.0
    assert prices._pick_split(0.5, None) == 1.0


def test_nearest_nice():
    assert prices._nearest_nice(1135.1 / 569.74) == 2.0  # GOOG 2014-04-03
    assert prices._nearest_nice(1 / 10.05) == pytest.approx(0.1)
    assert prices._nearest_nice(1.7) is None


def _series(closes, vwaps=None, start=date(2020, 1, 1)):
    n = len(closes)
    return pl.DataFrame(
        {
            "security_id": ["S"] * n,
            "date": [start + timedelta(days=i) for i in range(n)],
            "close": closes,
            "vwap": vwaps or closes,
            "volume": [1000.0] * n,
            "k": [1.0] * n,
        }
    ).with_columns(pl.col("close").shift(1).over("security_id").alias("prev_close"))


def test_repair_spike_and_vwap_bad_close():
    # Day 2 is a reverting spike (25.55 between ~10s); day 4 prints 0.01 with VWAP 9.9.
    df = _series([10.0, 10.2, 25.55, 10.3, 0.01, 10.1], vwaps=[10.0, 10.2, 10.25, 10.3, 9.9, 10.1])
    out = prices._repair_bad_closes(df)
    assert out["bad_close"].to_list() == [False, False, True, False, True, False]
    assert out["close_clean"][2] == pytest.approx(10.25)
    assert out["close_clean"][4] == pytest.approx(9.9)


def test_after_hours_vwap_does_not_override_correct_close():
    # ITCI 2016-09-28: correct 4pm close 42.35; after-hours crash drags VWAP to 16.46;
    # the next session confirms the crash. The close must stay 42.35.
    df = _series([41.5, 41.52, 42.35, 15.42, 15.24], vwaps=[41.5, 41.4, 16.46, 15.5, 15.3])
    out = prices._repair_bad_closes(df)
    assert not out["bad_close"].any()
    assert out["close_clean"][2] == 42.35
    assert not prices._infer_splits(out)["split_inferred"].any()


def test_real_crash_is_not_repaired():
    # A -60% day that sticks is real, not a bad print.
    out = prices._repair_bad_closes(_series([10.0, 10.0, 4.0, 4.1, 3.9]))
    assert not out["bad_close"].any()


def test_spike_confirmed_by_vwap_is_real():
    # UPL 2016-02-19: 0.389 -> 0.198 -> 0.360 on double volume, VWAP 0.235 went down too.
    df = _series([0.65, 0.3893, 0.1983, 0.3598], vwaps=[0.64, 0.4405, 0.2347, 0.3096])
    out = prices._repair_bad_closes(df)
    assert not out["bad_close"].any()


def test_close_replaced_by_closing_auction_print():
    # PCG 2019-01-24: daily close 9.98, closing auction (and last regular trade) 13.95.
    # A 0.5% difference is left alone; a day with no auction print keeps its close.
    df = prices._repair_bad_closes(_series([12.0, 9.98, 14.5, 14.6, 14.7])).with_columns(
        pl.lit("PCG").alias("ticker")
    )
    auctions = pl.DataFrame(
        {
            "security_id": ["S", "S", "S"],
            "ticker": ["PCG", "PCG", "PCG"],
            "date": [date(2020, 1, 1), date(2020, 1, 2), date(2020, 1, 3)],
            "close_auction_price": [12.0, 13.95, 14.43],
        }
    )
    out = prices._fix_from_auction(df, auctions)
    assert out["close_from_auction"].to_list() == [False, True, False, False, False]
    assert out["close_clean"].to_list() == [12.0, 13.95, 14.5, 14.6, 14.7]
    assert out["bad_close"][1]
    assert not out["auction_other_ticker"].any()
    assert "close_auction_price" not in out.columns
    none = prices._fix_from_auction(df, None)
    assert not none["close_from_auction"].any() and none["close_clean"][1] == 9.98


def test_auction_print_under_another_ticker_is_ignored():
    # IR@2004-01-02 traded as TT in 2022, but its stale trade features held Ingersoll Rand's IR
    # prints (59.63 against TT's 194.85): a print counts only under the bar's own ticker.
    df = prices._repair_bad_closes(_series([190.0, 194.85, 195.0])).with_columns(
        pl.lit("TT").alias("ticker")
    )
    auctions = pl.DataFrame(
        {
            "security_id": ["S", "S", "S"],
            "ticker": ["IR", "IR", "TT"],
            "date": [date(2020, 1, 1), date(2020, 1, 2), date(2020, 1, 3)],
            "close_auction_price": [58.0, 59.63, 190.0],
        }
    )
    out = prices._fix_from_auction(df, auctions)
    assert out["close_clean"].to_list() == [190.0, 194.85, 190.0]  # day 3: TT's own print
    assert out["close_from_auction"].to_list() == [False, False, True]
    assert out["auction_other_ticker"].to_list() == [True, True, False]
    assert out.height == 3


def _tmap(*rows):
    return pl.DataFrame(
        rows, schema=["security_id", "ticker", "start_date", "end_date"], orient="row"
    )


def test_split_matched_across_trading_pause():
    """FNSR: 1:8 reverse split dated 2009-09-28; no bars from 09-26 to 10-25."""
    bars = pl.DataFrame(
        {
            "ticker": ["FNSR"] * 3 + ["OLD"] * 2,
            "date": [
                date(2009, 9, 24), date(2009, 9, 25), date(2009, 10, 26),
                date(2009, 1, 2), date(2009, 3, 2),
            ],
            "security_id": ["F"] * 3 + ["O1", "O2"],
        }
    )  # fmt: skip
    tmap = _tmap(
        ("F", "FNSR", date(2009, 9, 24), date(2009, 10, 26)),
        ("O1", "OLD", date(2009, 1, 2), date(2009, 1, 2)),
        ("O2", "OLD", date(2009, 3, 2), date(2009, 3, 2)),
    )
    events = pl.DataFrame(
        {
            "ticker": ["FNSR", "OLD"],
            "event_date": [date(2009, 9, 28), date(2009, 1, 20)],
            "k": [0.125, 0.5],
        }
    )
    out, st = prices._asof_to_bars(events, bars, tmap, ["k"])
    assert out.select("ticker", "bar_date").rows() == [("FNSR", date(2009, 10, 26))]
    # OLD stopped trading weeks before its event, and the next bar is another security.
    assert st["unmatched"] == 1


def test_events_follow_the_security():
    """AGEN's reverse split is filed under AGEN but traded as AGEND that day; ArcBest's 2008
    dividend is filed under ARCB, the ticker it adopted in 2014."""
    bars = pl.DataFrame(
        {
            "ticker": ["AGEN", "AGEND", "AGEN", "ABFS", "ARCB"],
            "date": [
                date(2011, 9, 30), date(2011, 10, 3), date(2011, 10, 12),
                date(2008, 2, 5), date(2014, 6, 2),
            ],
            "security_id": ["A", "A", "A", "B", "B"],
        }
    )  # fmt: skip
    tmap = _tmap(
        ("A", "AGEN", date(2004, 1, 2), date(2011, 9, 30)),
        ("A", "AGEND", date(2011, 10, 3), date(2011, 10, 11)),
        ("A", "AGEN", date(2011, 10, 12), date(2026, 1, 2)),
        ("B", "ABFS", date(2004, 1, 2), date(2014, 5, 30)),
        ("B", "ARCB", date(2014, 6, 2), date(2026, 1, 2)),
    )
    events = pl.DataFrame(
        {
            "ticker": ["AGEN", "ARCB"],
            "event_date": [date(2011, 10, 3), date(2008, 2, 5)],
            "v": [1 / 6, 0.15],
        }
    )
    out, st = prices._asof_to_bars(events, bars, tmap, ["v"])
    assert sorted(out.select("security_id", "bar_date").rows()) == [
        ("A", date(2011, 10, 3)),
        ("B", date(2008, 2, 5)),
    ]
    assert st == {"unmatched": 0, "via_current_ticker": 1}


def test_current_ticker_records_never_override_own_records():
    """HomeStreet (HMST) became MCHB in 2025; MCHB's 2012 records are another company's (the old
    Mechanics Bank's: $85 a share on a $25 stock)."""
    bars = pl.DataFrame(
        {
            "ticker": ["HMST", "HMST", "HMST", "MCHB"],
            "date": [date(2012, 3, 6), date(2012, 3, 7), date(2012, 5, 23), date(2025, 9, 2)],
            "security_id": ["H"] * 4,
            "close": [25.0, 25.0, 25.0, 30.0],
        }
    )
    tmap = _tmap(
        ("H", "HMST", date(2012, 2, 10), date(2025, 8, 29)),
        ("H", "MCHB", date(2025, 9, 2), date(2026, 1, 2)),
    )
    events = pl.DataFrame(
        {
            "ticker": ["HMST", "MCHB"],
            "event_date": [date(2012, 5, 23), date(2012, 3, 7)],
            "cash_amount": [0.11, 85.0],
        }
    )
    out, st = prices._asof_to_bars(events, bars, tmap, ["cash_amount"])
    assert out["cash_amount"].to_list() == [0.11]
    assert st == {"unmatched": 1, "via_current_ticker": 0}


def test_current_ticker_guard_is_point_in_time():
    """CenturyLink: CTL records to 2010, its 2011-2020 history filed under LUMN (the line's later
    ticker). Atlantica: 2015 records under AY, ABY records from 2016. Neither is dropped by own
    records at other dates; a LUMN record within 100 days after a CTL one is (a parallel
    stream)."""
    days = [date(2010, 12, 3), date(2010, 12, 20), date(2011, 6, 2), date(2015, 8, 26), date(2016, 3, 1)]
    bars = pl.DataFrame(
        {
            "ticker": ["CTL", "CTL", "CTL", "ABY", "ABY"],
            "date": days,
            "security_id": ["C", "C", "C", "A", "A"],
            "close": [40.0] * 5,
        }
    )
    tmap = _tmap(
        ("C", "CTL", date(2004, 1, 2), date(2020, 9, 17)),
        ("C", "LUMN", date(2020, 9, 18), date(2026, 1, 2)),
        ("A", "ABY", date(2014, 6, 13), date(2017, 11, 10)),
        ("A", "AY", date(2017, 11, 13), date(2026, 1, 2)),
    )
    events = pl.DataFrame(
        {
            "ticker": ["CTL", "LUMN", "LUMN", "AY", "ABY"],
            "event_date": days,
            "cash_amount": [0.725, 0.725, 0.725, 0.4, 0.4],
        }
    )
    out, st = prices._asof_to_bars(events, bars, tmap, ["cash_amount"])
    got = sorted(zip(out["security_id"].to_list(), out["event_date"].to_list(), strict=True))
    assert got == [("A", days[3]), ("A", days[4]), ("C", days[0]), ("C", days[2])]
    assert st["via_current_ticker"] == 2


def test_infer_missing_split():
    closes = [100.0] * 25 + [50.2, 50.5, 49.8]  # unrecorded 2-for-1 with normal volume
    df = prices._repair_bad_closes(_series(closes))
    out = prices._infer_splits(df)
    assert out["split_inferred"].to_list()[25]
    assert out["split_factor"][25] == 2.0
    assert out["split_inferred"].sum() == 1


# --------------------------------------------------------------------------- identity


def _seg(
    seg_id,
    ticker,
    start_di,
    end_di,
    n_bars,
    cik=None,
    name=None,
    figi=None,
    first_open=10.0,
    last_close=10.0,
):
    base = date(2020, 1, 1)
    return {
        "seg_id": seg_id,
        "ticker": ticker,
        "start_di": start_di,
        "end_di": end_di,
        "start_date": base + timedelta(days=start_di),
        "end_date": base + timedelta(days=end_di),
        "n_bars": n_bars,
        "name": name,
        "cik": cik,
        "composite_figi": figi,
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


EMPTY_EXD = pl.DataFrame(schema={"exd_seg_id": pl.UInt32, "parent_seg_id": pl.UInt32})


def test_links_ticker_change_by_cik(monkeypatch):
    monkeypatch.setattr(
        identity,
        "event_changes",
        lambda: pl.DataFrame(
            schema={
                "old_ticker": pl.String,
                "new_ticker": pl.String,
                "change_date": pl.Date,
                "composite_figi": pl.String,
            }
        ),
    )
    seg = _segs(
        _seg(0, "SUNW", 0, 100, 100, cik="709519", name="SUN MICROSYSTEMS INC"),
        _seg(1, "JAVA", 101, 200, 100, cik="709519", name="SUN MICROSYSTEMS INC COM (NEW)"),
        _seg(2, "XYZ", 101, 200, 100, cik="999", name="UNRELATED CORP", first_open=55.0),
    )
    links = identity.find_links(seg, max_di=300, exd_pairs=EMPTY_EXD)
    assert links.select("prev_seg", "seg_id").rows() == [(0, 1)]


def test_price_continuity_overrides_cik_conflict_only_when_unique(monkeypatch):
    monkeypatch.setattr(
        identity,
        "event_changes",
        lambda: pl.DataFrame(
            schema={
                "old_ticker": pl.String,
                "new_ticker": pl.String,
                "change_date": pl.Date,
                "composite_figi": pl.String,
            }
        ),
    )
    rimm = _seg(0, "RIMM", 0, 100, 100, cik="1", name="RESEARCH IN MOTION", last_close=13.0)
    bbry = _seg(1, "BBRY", 101, 200, 100, cik="2", name="BLACKBERRY", first_open=13.7)
    links = identity.find_links(_segs(rimm, bbry), max_di=300, exd_pairs=EMPTY_EXD)
    assert links["link_reason"].to_list() == ["price_continuity"]
    # A second, equally plausible newcomer makes it ambiguous: no link.
    other = _seg(2, "OTHR", 101, 200, 100, cik="3", name="OTHER", first_open=13.2)
    links = identity.find_links(_segs(rimm, bbry, other), max_di=300, exd_pairs=EMPTY_EXD)
    assert links.height == 0
    # BBRY's ticker details say it was listed long ago: still a rename, still linked.
    listings = pl.DataFrame(
        {"ticker": ["BBRY"], "date": [bbry["start_date"]], "list_date": [date(1999, 2, 4)]}
    )
    links = identity.find_links(_segs(rimm, bbry), 300, EMPTY_EXD, listings=listings)
    assert links["link_reason"].to_list() == ["price_continuity"]


def test_price_continuity_never_links_into_a_new_listing(monkeypatch):
    """Bankrate went private on 2017-11-08; Apellis listed on 11-09 at about the same price."""
    monkeypatch.setattr(
        identity,
        "event_changes",
        lambda: pl.DataFrame(
            schema={
                "old_ticker": pl.String,
                "new_ticker": pl.String,
                "change_date": pl.Date,
                "composite_figi": pl.String,
            }
        ),
    )
    rate = _seg(0, "RATE", 0, 100, 100, cik="1", name="BANKRATE", last_close=14.0)
    apls = _seg(1, "APLS", 101, 200, 100, cik="2", name="APELLIS", first_open=14.5)
    listings = pl.DataFrame(
        {"ticker": ["APLS"], "date": [apls["start_date"]], "list_date": [apls["start_date"]]}
    )
    assert identity.find_links(_segs(rate, apls), 300, EMPTY_EXD).height == 1
    assert identity.find_links(_segs(rate, apls), 300, EMPTY_EXD, listings=listings).height == 0


def test_sideline_loses_to_real_history(monkeypatch):
    monkeypatch.setattr(
        identity,
        "event_changes",
        lambda: pl.DataFrame(
            schema={
                "old_ticker": pl.String,
                "new_ticker": pl.String,
                "change_date": pl.Date,
                "composite_figi": pl.String,
            }
        ),
    )
    kft = _seg(0, "KFT", 0, 100, 100, cik="1103982", name="KRAFT FOODS INC", last_close=42.5)
    mdlzv = _seg(
        1, "MDLZV", 90, 100, 11, cik="1103982", name="MONDELEZ INTL EX-DISTRIB", last_close=27.9
    )
    mdlz = _seg(
        2, "MDLZ", 101, 200, 100, cik="1103982", name="MONDELEZ INTERNATIONAL", first_open=28.4
    )
    exd = pl.DataFrame(
        {"exd_seg_id": [1], "parent_seg_id": [0]},
        schema={"exd_seg_id": pl.UInt32, "parent_seg_id": pl.UInt32},
    )
    links = identity.find_links(_segs(kft, mdlzv, mdlz), max_di=300, exd_pairs=exd)
    assert links.select("prev_seg", "seg_id", "link_reason").rows() == [(0, 2, "ex_distribution")]


def test_equal_evidence_goes_to_busier_line(monkeypatch):
    """A SPAC's shares and warrants share a CIK with the merged company: the shares win."""
    monkeypatch.setattr(
        identity,
        "event_changes",
        lambda: pl.DataFrame(
            schema={
                "old_ticker": pl.String,
                "new_ticker": pl.String,
                "change_date": pl.Date,
                "composite_figi": pl.String,
            }
        ),
    )
    warrant = _seg(0, "AACT.WS", 0, 100, 100, cik="1", name="ARES ACQUISITION", last_close=0.5)
    shares = _seg(1, "AACT", 0, 100, 100, cik="1", name="ARES ACQUISITION")
    merged = _seg(2, "KDK", 101, 200, 100, cik="1", name="KODIAK AI", first_open=20.0)
    warrant["tail_dv"], shares["tail_dv"] = 1e5, 1e7
    for order in ([warrant, shares, merged], [merged, shares, warrant]):
        links = identity.find_links(_segs(*order), max_di=300, exd_pairs=EMPTY_EXD)
        assert links.select("prev_seg", "seg_id").rows() == [(1, 2)]


def test_spinoff_needs_a_matching_parent_and_price_drop():
    base = date(2020, 1, 1)
    seg = _segs(
        _seg(1, "D", 0, 100, 100, cik="1", name="Dominion Energy Inc"),
        _seg(2, "DIS", 0, 100, 100, cik="2", name="The Walt Disney Company"),
        _seg(
            3,
            "DISw",
            40,
            50,
            7,
            cik="3",
            name="WALT DISNEY COMPANY EX DISTRIBUTION WI",
            last_close=20.0,
        ),  # fmt: skip
        _seg(4, "L", 0, 100, 100, cik="4", name="Loews Corp"),
        # Unnamed when-issued line of a spun-off company, not an ex-distribution line of L.
        _seg(5, "LITEV", 40, 50, 5, last_close=25.0),
    )
    closes = {
        "D": [82.0, 82.0, 82.5, 83.0, 83.0],
        # The line's last day is day 50; Disney only goes ex on day 52.
        "DIS": [34.0, 34.2, 20.3, 20.4, 20.5],
        "L": [40.0, 40.1, 40.2, 40.0, 40.3],
    }
    bars = pl.DataFrame(
        [
            {"ticker": t, "date": base + timedelta(days=50 + i), "close": c}
            for t, cs in closes.items()
            for i, c in enumerate(cs)
        ]
    )
    pairs = identity.exdist_parents(bars, seg)
    got = dict(zip(pairs["exd_ticker"], pairs["p_ticker"], strict=True))
    assert got["DISw"] == "DIS"  # the ticker prefix D loses to the exact parent DIS
    segs = seg.with_columns(pl.col("ticker").alias("security_id"))
    no_splits = pl.DataFrame(schema={"ticker": pl.String, "date": pl.Date})
    adj = identity.spinoff_adjustments(bars, segs, pairs, no_splits)
    assert adj.select("security_id", "date").rows() == [("DIS", base + timedelta(days=52))]
    assert adj["factor"][0] == pytest.approx(34.0 / 20.0)


def test_new_bars_replace_the_old_ones_only_when_complete(tmp_path, monkeypatch):
    bars, stage = tmp_path / "bars", tmp_path / "bars_stage"
    monkeypatch.setattr(prices, "BARS_DIR", bars)

    def put(root, name, v):
        f = root / name
        f.parent.mkdir(parents=True, exist_ok=True)
        pl.DataFrame({"v": [v]}).write_parquet(f)

    put(bars, "2010/part-0.parquet", 1)
    put(bars, "2010/part-9.parquet", 1)  # a partition the new build no longer has
    put(stage, "2010/part-0.parquet", 2)
    put(stage, "2011/part-0.parquet", 2)
    prices._swap_in(stage)
    got = {f.relative_to(bars).as_posix(): pl.read_parquet(f)["v"][0] for f in bars.glob("*/*")}
    assert got == {"2010/part-0.parquet": 2, "2011/part-0.parquet": 2}
    assert not stage.exists()
