from datetime import date

import polars as pl

from veyra import universe as U


def _stats(rows):
    """rows: (formation_date, security_id, ticker, close, adv, adv_bars, history_bars, suspect,
    sic_code, pit_name, pit_type, adr_before_typed)"""
    df = pl.DataFrame(
        rows,
        schema={
            "formation_date": pl.Date,
            "security_id": pl.String,
            "ticker": pl.String,
            "close": pl.Float64,
            "adv": pl.Float64,
            "adv_bars": pl.Int32,
            "history_bars": pl.Int32,
            "suspect_recent": pl.Boolean,
            "sic_code": pl.String,
            "pit_name": pl.String,
            "pit_type": pl.String,
            "adr_before_typed": pl.Boolean,
        },
        orient="row",
    )
    return U.flag_partnerships(df.with_columns(pl.col("pit_name").alias("details_name")))


def _row(
    f, sid, adv, close=20.0, ticker=None, adv_bars=60, hist=252, suspect=False, sic="3571",
    name="Some Corp", typ="CS", adr_early=False,
):  # fmt: skip
    return (f, sid, ticker or sid, close, adv, adv_bars, hist, suspect, sic, name, typ, adr_early)


F1, F2, F3 = date(2020, 1, 31), date(2020, 2, 28), date(2020, 3, 31)


def test_exclusion_rules_and_rank():
    r = U.rank(
        _stats(
            [
                _row(F1, "A", 9e6),
                _row(F1, "B", 8e6),
                _row(F1, "PENNY", 99e6, close=4.99),
                _row(F1, "NEW", 99e6, hist=239),
                _row(F1, "THIN", 99e6, adv_bars=49),
                _row(F1, "SUS", 99e6, suspect=True),
                _row(F1, "BRKa", 99e6, ticker="BRKpA"),
                _row(F1, "VALEP", 99e6, ticker="VALE.P"),
                _row(F1, "BRKB", 1e6, ticker="BRK.B"),
                _row(F1, "O", 99e6, sic="6798", name="REALTY INCOME CORP"),
                _row(F1, "EPD", 99e6, sic="4922", name="ENTERPRISE PRODS PARTNERS L P"),
                _row(F1, "AZN", 99e6, name="AstraZeneca PLC", typ="ADRC"),
                _row(F1, "TEVA", 99e6, name="TEVA PHARMACEUTCL INDS ADR", typ=None),
                _row(F1, "AZN26", 99e6, name="AstraZeneca PLC", adr_early=True),
                _row(F1, "BDC", 99e6, name="Goldman Sachs BDC, Inc.", typ="FUND"),
                _row(F1, "PSY", 99e6, name="PREFERRED INCOME STRATEGIES FUND INC.", sic=None),
                _row(F1, "PSY2", 99e6, name="BLACKROCK CREDIT ALLOCATION INCOME TRUST", sic=None),
                _row(F1, "NPI", 99e6, name="NUVEEN PREMIUN INC MUN FUND", typ=None, sic=None),
                _row(F1, "HYV", 99e6, name="BALCKROCK CORP HG YLD FD V INC", typ=None, sic=None),
                _row(F1, "BLK", 6e6, name="BlackRock, Inc. Common Stock", sic="6211"),
                _row(F1, "ERF", 99e6, close=4.99, name="Enerplus Resources Fund", sic=None),
                _row(F1, "KKR", 7e6, name="KKR & Co. Inc. Class A Common Stock", typ="UNIT"),
                _row(date(2015, 1, 30), "AZN15", 99e6, name="ASTRAZENECA PLC", adr_early=True),
            ]
        )
    )
    got = dict(r.select("security_id", "reason").rows())
    assert got == {
        "A": None,
        "B": None,
        "PENNY": "price",
        "NEW": "history",
        "THIN": "thin_trading",
        "SUS": "suspect_return",
        "BRKa": "ticker_suffix",
        "VALEP": "ticker_suffix",
        "BRKB": None,
        "O": "reit",
        "EPD": "partnership",
        "AZN": "adr",  # typed ADRC that month
        "TEVA": "adr",  # by name
        "AZN26": None,  # typed CS that month; the back-filled ADR type applies only before 2016-10
        "BDC": "not_common",
        "PSY": "fund",  # Massive types closed-end funds CS
        "PSY2": "fund",
        "NPI": "fund",
        "HYV": "fund",
        "BLK": None,  # a fund sponsor, not a fund
        "ERF": "price",  # passes the fund rule: an operating company despite the name
        "KKR": None,  # Massive still types KKR & Co. Inc. as a unit in 2018-2020
        "AZN15": "adr",  # before Massive typed ADRs
    }
    assert dict(
        r.filter(pl.col("eligible") & (pl.col("formation_date") == F1))
        .select("security_id", "rank")
        .rows()
    ) == {"AZN26": 1, "A": 2, "B": 3, "KKR": 4, "BLK": 5, "BRKB": 6}


def test_buffer_keeps_incumbents_and_fills_to_size():
    ranked = U.rank(
        _stats(
            [
                # month 1: A, B in
                _row(F1, "A", 30.0), _row(F1, "B", 20.0), _row(F1, "C", 10.0),
                # month 2: C, D overtake; A (rank 3) stays inside the buffer, B (rank 4) leaves
                _row(F2, "C", 40.0), _row(F2, "D", 35.0), _row(F2, "A", 30.0), _row(F2, "B", 20.0),
                # month 3: A turns ineligible, so it leaves even though it is liquid
                _row(F3, "A", 99.0, close=1.0), _row(F3, "C", 40.0), _row(F3, "D", 35.0),
            ]
        )
    )  # fmt: skip
    sel = U.select_members(ranked, size=2, buffer=3).filter("member")

    def members(f):
        return dict(
            sel.filter(pl.col("formation_date") == f).select("security_id", "new_member").rows()
        )

    assert members(F1) == {"A": True, "B": True}
    assert members(F2) == {"A": False, "C": True}
    assert members(F3) == {"C": False, "D": True}


def test_trailing_windows_count_sessions_not_rows():
    bars = pl.DataFrame(
        {
            "security_id": ["X"] * 4,
            "di": [0, 1, 2, 10],
            "dollar_volume": [1.0, 2.0, 3.0, 100.0],
            "ret_suspect": [True, False, False, False],
        },
        schema_overrides={"di": pl.UInt32},
    )
    out = U.trailing_stats(bars.lazy()).collect()
    # With 60-session windows everything is in range; the suspect bar at di 0 is seen at di 10.
    assert out["adv_bars"].to_list() == [1, 2, 3, 4]
    assert out["adv"].to_list()[-1] == 2.5
    assert out["suspect_recent"].to_list() == [True, True, True, True]
    late = bars.with_columns(pl.col("di") + pl.Series([0, 0, 0, 60], dtype=pl.UInt32))
    out = U.trailing_stats(late.lazy()).collect()
    assert out["adv_bars"].to_list()[-1] == 1  # di 70: the window (10, 70] holds one bar
    assert out["suspect_recent"].to_list()[-1] is False


def test_formation_dates_skip_unfinished_month():
    days = [
        date(2024, 3, 27),
        date(2024, 3, 28),
        date(2024, 4, 1),
        date(2024, 4, 30),
        date(2024, 5, 1),
    ]
    cal = pl.DataFrame({"date": days}).with_row_index("di")
    f = U.formation_dates(cal)
    assert f["formation_date"].to_list() == [date(2024, 3, 28), date(2024, 4, 30)]
    assert f["effective_start"].to_list() == [date(2024, 4, 1), date(2024, 5, 1)]
    assert f["effective_end"].to_list() == [date(2024, 4, 30), date(2024, 5, 31)]
    # Data ending on a month's last session completes that month.
    f = U.formation_dates(cal.head(4))
    assert f["formation_date"].to_list()[-1] == date(2024, 4, 30)


def test_partnership_names():
    def hit(n):
        return bool(pl.Series([n]).str.contains(U.PARTNERSHIP_NAME)[0])

    for n in [
        "ENTERPRISE PRODS PARTNERS L P",
        "Enterprise Products Partners L.P.",
        "Energy Transfer LP Common Units",
        "MPLX LP",
        "KINDER MORGAN ENER PNTRS L.P.",
        "THE BLACKSTONE GROUP L.P. COM UNITS RPTG LTD PTNR INTERESTS",
        "Plains All American Pipeline, L.P. Common Units representing Limited Partner Interests",
        "EL PASO PIPELINE PARTNERS, L.P. COM UNITS REPSTG LTD PART",
    ]:
        assert hit(n), n
    for n in [
        "LINN ENERGY LLC COM UTS REP LTD LIABILITY CO INTS",
        "APOLLO GLOBAL MGMT LLC CL A RPSTG CL A LTD LIABILITY CO",
        "SAN JUAN BASIN ROYALTY TR",
        "Cross Timbers Royalty Trust",
        "HUGOTON ROYALTY TST UBI",
        "PRECISION DRILLING TR UNIT",
        "ENERPLUS RESOURCES FD TRUST UTS",
        "HARVEST ENERGY TR-TR UNITS (CDA)",
    ]:
        assert hit(n), n
    for n in [
        "UNIT CORPORATION",
        "Northern Trust Corp",
        "Extended Stay America, Inc. Paired Share Unit",
        "Macquarie Infrastructure Company LLC",
        "LPL Financial Holdings Inc.",
        "Blackstone Inc.",
        "Evercore Partners Inc.",
        "HELP Systems",
        "Alpha & Omega Semiconductor",
        "Kinder Morgan, Inc.",
    ]:
        assert not hit(n), n


def test_partnership_persists_until_a_corporate_name():
    rows = [
        # Massive drops the "L P" for a few years; the partnership stays one.
        (date(2016, 9, 30), "EPD", "ENTERPRISE PRODS PARTNERS L P"),
        (date(2016, 10, 31), "EPD", "Enterprise Products Partners"),
        (date(2019, 7, 31), "EPD", "Enterprise Products Partners"),
        # Blackstone converts to a corporation in 2019.
        (date(2019, 6, 28), "BX", "The Blackstone Group Lp"),
        (date(2019, 7, 31), "BX", "The Blackstone Group Inc."),
        # A fallback name (no ticker details that month) does not end a partnership.
        (date(2014, 6, 30), "ARES", "ARES MGMT L.P. COM UNIT REPSTG LTD PARTNER INTS (DE)"),
        (date(2014, 7, 31), "ARES", None),
        (date(2018, 11, 30), "ARES", "Ares Management Corporation"),
        (date(2020, 1, 31), "PLAIN", "Enterprise Products Partners"),
    ]
    df = pl.DataFrame(
        rows, schema=["formation_date", "security_id", "details_name"], orient="row"
    ).with_columns(
        pl.when(pl.col("security_id") == "ARES")
        .then(
            pl.coalesce("details_name", pl.lit("Ares Management Corporation Class A Common Stock"))
        )
        .otherwise(pl.col("details_name"))
        .alias("pit_name")
    )
    got = U.flag_partnerships(df).sort("security_id", "formation_date")
    assert got.select("security_id", "formation_date", "partnership").rows() == [
        ("ARES", date(2014, 6, 30), True),
        ("ARES", date(2014, 7, 31), True),
        ("ARES", date(2018, 11, 30), False),
        ("BX", date(2019, 6, 28), True),
        ("BX", date(2019, 7, 31), False),
        ("EPD", date(2016, 9, 30), True),
        ("EPD", date(2016, 10, 31), True),
        ("EPD", date(2019, 7, 31), True),
        ("PLAIN", date(2020, 1, 31), False),
    ]


def test_adr_names():
    def hit(n):
        return bool(pl.Series([n]).str.contains(U.ADR_NAME)[0])

    for n in [
        "TEVA PHARMACEUTCL INDS ADR",
        "TOTAL S.A. ADS (REPTG 1/2 OF A SH)",
        "ANGLOGOLD ASHANTI LIMITEDADS (EA REPTG ONE ORD)",
        "CADBURY SCHWEPPES PLC ADS(RP 4",
        "CNINSURE INC SPON ADR",
        "EDP-ELECT DE PORTUGAL S A (REPTG 10 ORD)",
        "WUXI PHARMATECH, CAYMAN INC REPSTG 8 ORD SHS",
        "HANSON PLC (HOLDING COMPANY) EA REPTG 5 ORD SHS",
        "Opera Limited American Depositary Shares",
        "Puyi Inc. American Depository Shares",
    ]:
        assert hit(n), n
    for n in [
        "ADS-TEC Energy plc",
        "AcuityAds Holdings Inc. Common Shares",
        "Crossroads Systems, Inc.",
        "Teads Holding Co. Common Stock",
        "Fifth Third Bancorp Depositary Sh Repstg 1/250th Int Perp Co",
        "B&G FOODS INC ENHANCED INCOME SEC REPSTG 1 CL A & 1",
        "RPM International Inc.",
    ]:
        assert not hit(n), n
