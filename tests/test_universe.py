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
    df = df.with_columns(
        pl.col("pit_name").alias("details_name"),
        pl.lit(None, pl.String).alias("investco"),
        pl.lit(None, pl.String).alias("edgar_sic"),
    ).pipe(U.add_pit_name)
    return U.flag_reits(U.flag_partnerships(df))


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
                _row(F1, "GBDC", 99e6, name="GOLUB CAPITAL BDC, Inc."),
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
        "GBDC": "bdc",  # by name, for a security without SEC filings on disk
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
        "EMPRESA NACIONAL CHILE(RP30SHS",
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
        "ACME CORP (RP SHS)",
    ]:
        assert not hit(n), n


def _rows_with(rows, **cols):
    """Rows of ``_stats`` with columns set per security: ``cols`` maps a column name to a
    {security_id: value} dict (others null)."""
    df = _stats(rows)
    for c, m in cols.items():
        df = df.with_columns(
            pl.col("security_id").replace_strict(m, default=None, return_dtype=pl.String).alias(c)
        )
    return df


def test_bdc_and_registered_fund_from_sec_status():
    df = _rows_with(
        [
            _row(F1, "ARCC", 9e6, name="ARES CAPITAL CORP", sic=None),
            _row(F1, "TY", 9e6, name="TRI-CONTINENTAL Corp", sic=None),
            _row(F1, "NEWT", 9e6, name="NewtekOne, Inc.", sic="6021"),  # withdrew: no state
            _row(F1, "GBDC", 9e6, name="Golub Capital BDC"),  # no SEC state: the name decides
        ],
        investco={"ARCC": "bdc", "TY": "fund"},
    )
    got = dict(U.rank(df).select("security_id", "reason").rows())
    assert got == {"ARCC": "bdc", "TY": "fund", "NEWT": None, "GBDC": "bdc"}


def test_reit_rules():
    F4 = date(2018, 12, 31)
    rows = [
        # Massive SIC missing this month, 6798 the month before: carried forward
        _row(F1, "UHT", 9e6, name="Universal Health Realty Income Trust", sic="6798"),
        _row(F2, "UHT", 9e6, name="Universal Health Realty Income Trust", sic=None),
        # a later 6798 does not reach back
        _row(F1, "IRM", 9e6, name="Iron Mountain Inc.", sic=None),
        _row(F2, "IRM", 9e6, name="Iron Mountain Inc.", sic="6798"),
        # EDGAR SIC 6798, Massive none
        _row(F2, "RPT", 9e6, name="Ramco-Gershenson Properties Trst", sic=None),
        # real-estate SIC and a REIT-style name
        _row(F2, "GOV", 9e6, name="Government Properties Income Trust", sic="6500"),
        _row(F2, "GTY", 9e6, name="Getty Realty Corp.", sic="6500"),
        # REIT in the name, another SIC
        _row(F2, "GOOD", 9e6, name="Gladstone Commercial Corporation - REIT", sic="6519"),
        # real-estate operators and a bank with Trust in its name
        _row(F2, "CBRE", 9e6, name="CBRE GROUP, INC.", sic="6500"),
        _row(F2, "JOE", 9e6, name="St. Joe Company", sic="6552"),
        _row(F2, "JLL", 9e6, name="Jones Lang LaSalle, Inc.", sic="6531"),
        _row(F2, "NTRS", 9e6, name="Northern Trust Corp", sic="6022"),
        # hand lists
        _row(F2, "INVH@2017-02-01", 9e6, name="Invitation Homes Inc.", sic="6510"),
        _row(F4, "EFC@2010-10-08", 9e6, name="Ellington Financial", sic="6500"),
        _row(F2, "EFC@2010-10-08", 9e6, name="Ellington Financial", sic="6500"),
        _row(F2, "HHCw@2010-11-05", 9e6, name="Howard Hughes Holdings Inc.", sic="6798"),
    ]
    df = U.flag_reits(_rows_with(rows, edgar_sic={"RPT": "6798"}).drop("reit"))
    got = {(s, f): r for s, f, r in df.select("security_id", "formation_date", "reit").rows()}
    assert got == {
        ("UHT", F1): True,
        ("UHT", F2): True,
        ("IRM", F1): False,
        ("IRM", F2): True,
        ("RPT", F2): True,
        ("GOV", F2): True,
        ("GTY", F2): True,
        ("GOOD", F2): True,
        ("CBRE", F2): False,
        ("JOE", F2): False,
        ("JLL", F2): False,
        ("NTRS", F2): False,
        ("INVH@2017-02-01", F2): True,
        ("EFC@2010-10-08", F4): False,  # a REIT from 2019
        ("EFC@2010-10-08", F2): True,
        ("HHCw@2010-11-05", F2): False,  # never a REIT, whatever the SIC
    }


def test_pit_name_carries_earlier_names_only():
    F0, F4 = date(2019, 12, 31), date(2020, 4, 30)
    rows = [
        # no details in F2 and F3: the F1 name carries forward (point in time)
        (F1, "EPD", "ENTERPRISE PRODS PARTNERS L P"),
        (F2, "EPD", None),
        (F3, "EPD", None),
        (F4, "EPD", "Enterprise Products Partners L.P."),
        # no details before F2: no name then, neither a later one nor the master's
        (F0, "PSY", None),
        (F1, "PSY", None),
        (F2, "PSY", "PREFERRED INCOME STRATEGIES FUND INC."),
        (F3, "PSY", "BLACKROCK CREDIT ALLOCATION INCOME TRUST"),
        (F1, "NONE", None),
    ]
    df = pl.DataFrame(
        rows, schema=["formation_date", "security_id", "details_name"], orient="row"
    ).with_columns(pl.lit("Latest Master Name Inc.").alias("name"))
    got = U.add_pit_name(df).sort("security_id", "formation_date")
    assert got.select("security_id", "formation_date", "pit_name").rows() == [
        ("EPD", F1, "ENTERPRISE PRODS PARTNERS L P"),
        ("EPD", F2, "ENTERPRISE PRODS PARTNERS L P"),
        ("EPD", F3, "ENTERPRISE PRODS PARTNERS L P"),
        ("EPD", F4, "Enterprise Products Partners L.P."),
        ("NONE", F1, None),
        ("PSY", F0, None),
        ("PSY", F1, None),
        ("PSY", F2, "PREFERRED INCOME STRATEGIES FUND INC."),
        ("PSY", F3, "BLACKROCK CREDIT ALLOCATION INCOME TRUST"),
    ]


def test_carried_names_drive_the_name_rules_point_in_time():
    rows = [
        # a fund's name carries over a month without details; a later one does not reach back
        _row(F1, "PSY", 9e6, name=None, sic=None, typ=None),
        _row(F2, "PSY", 9e6, name="PREFERRED INCOME STRATEGIES FUND INC.", sic=None),
        _row(F3, "PSY", 9e6, name=None, sic=None, typ=None),
        # the same for a REIT name
        _row(F1, "GOOD", 9e6, name="Gladstone Commercial Corporation - REIT", sic=None),
        _row(F2, "GOOD", 9e6, name=None, sic=None, typ=None),
        # a fallback month does not end a partnership, nor does a carried name start one late
        _row(F1, "EPD", 9e6, name="ENTERPRISE PRODS PARTNERS L P", sic=None),
        _row(F2, "EPD", 9e6, name=None, sic=None, typ=None),
    ]
    got = {
        (s, f): r
        for s, f, r in U.rank(_stats(rows)).select("security_id", "formation_date", "reason").rows()
    }
    assert got == {
        ("PSY", F1): None,
        ("PSY", F2): "fund",
        ("PSY", F3): "fund",
        ("GOOD", F1): "reit",
        ("GOOD", F2): "reit",
        ("EPD", F1): "partnership",
        ("EPD", F2): "partnership",
    }  # fmt: skip


def test_details_scope_covers_every_candidate_that_can_rank():
    rows = [
        _row(F1, "A", 9e6),
        _row(F1, "B", 8e6),
        _row(F1, "C", 7e6),
        _row(F1, "LOW", 1e6),  # below the eligible row ranked 3 (C)
        _row(F1, "EPD", 7.5e6, name="ENTERPRISE PRODS PARTNERS L P"),  # details may clear it
        _row(F1, "PENNY", 99e6, close=4.99),  # fails a bar rule
        _row(F1, "PENNYF", 99e6, close=4.99, name="SOME FUND"),  # a bar rule, behind the name
        _row(F1, "WT", 99e6, ticker="WTpA"),
        _row(F2, "A", 9e6),  # fewer than 3 eligible: every row counts
        _row(F2, "LOW", 1e6),
    ]
    got = U.details_scope(U.rank(_stats(rows)), limit=3)
    assert sorted(got.select("formation_date", "security_id").rows()) == [
        (F1, "A"), (F1, "B"), (F1, "C"), (F1, "EPD"), (F2, "A"), (F2, "LOW"),
    ]  # fmt: skip
