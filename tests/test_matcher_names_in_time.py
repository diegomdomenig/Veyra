"""Names count for the time a company had them (``veyra.alt.sponsors``, 2026-12-24)."""

from datetime import date

import polars as pl
import pytest

from veyra import config
from veyra.alt import fda_owners, patents, trial_owners, trials
from veyra.alt import sponsors as S

OPEN = S.OPEN_TO
D = date


def _spans(
    names: list[tuple[str, str, date, date]],
    life: dict[str, tuple[date, date]],
    since: dict[str, date] | None = None,
) -> pl.DataFrame:
    """The matcher's windows for (security, name, from, to) with trading lives and each CIK's
    first filing (default 1990)."""
    since = since or {}
    held = pl.DataFrame(
        [(s, n, a, b, since.get(s, D(1990, 1, 1)), "edgar") for s, n, a, b in names],
        schema={"security_id": pl.String, "n": pl.String, "a": pl.Date, "b": pl.Date,
                "since": pl.Date, "source": pl.String},
        orient="row",
    )  # fmt: skip
    return S._windows(S._stretches(S._with_key(held)), {}, life)


def _matcher(names, life, since=None, tickers=()) -> S.Matcher:
    tk = pl.DataFrame(
        [(t, s, a, b) for t, s, a, b in tickers] or [("-" + s, s, *w) for s, w in life.items()],
        schema={"ticker": pl.String, "security_id": pl.String, "start_date": pl.Date,
                "end_date": pl.Date},
        orient="row",
    )  # fmt: skip
    ids = set(life) | {x[1] for x in tickers}
    return S.Matcher(_spans(names, life, since), tk, {i: [i] for i in ids})


def _at(m: S.Matcher, raw: str, *days: date) -> list[str | None]:
    ev = pl.DataFrame({"n": [raw] * len(days), "d": list(days)})
    return m.map_events(ev, "n", "d").sort("d")["security_id"].to_list()


LIFE = (D(2004, 1, 2), D(2026, 12, 8))


def test_a_name_goes_to_the_company_that_had_it_at_the_date():
    # Ingersoll-Rand (now Trane Technologies) and Gardner Denver, which took the name in 2020
    m = _matcher(
        [
            ("TT", "Ingersoll-Rand plc", D(1995, 1, 1), D(2020, 3, 2)),
            ("TT", "Trane Technologies plc", D(2020, 3, 2), OPEN),
            ("IR", "Gardner Denver Holdings, Inc.", D(2017, 3, 1), D(2020, 3, 2)),
            ("IR", "Ingersoll Rand Inc.", D(2020, 3, 2), OPEN),
        ],
        {"TT": LIFE, "IR": (D(2017, 5, 12), LIFE[1])},
        {"IR": D(2017, 3, 1)},
    )
    raw = "Ingersoll-Rand Company"
    assert _at(m, raw, D(2010, 1, 5), D(2019, 1, 8), D(2021, 1, 5)) == ["TT", "TT", "IR"]
    assert _at(m, "Gardner Denver, Inc.", D(2018, 1, 9), D(2021, 1, 5)) == ["IR", "IR"]


def test_a_former_name_counts_on_while_nobody_else_has_it():
    m = _matcher(
        [
            ("NTAP", "Network Appliance, Inc.", D(1995, 1, 1), D(2008, 3, 1)),
            ("NTAP", "NetApp, Inc.", D(2008, 3, 1), OPEN),
        ],
        {"NTAP": LIFE},
    )
    # units file under the old name for years; a later name leads old rows back
    assert _at(m, "Network Appliance, Inc.", D(2013, 5, 7)) == ["NTAP"]
    assert _at(m, "NetApp, Inc.", D(2006, 5, 9)) == ["NTAP"]


def test_a_shell_does_not_have_the_name_of_its_later_partner():
    names = [
        ("GSAH", "GS Acquisition Holdings Corp", D(2016, 4, 25), D(2020, 2, 7)),
        ("GSAH", "Vertiv Holdings Co", D(2020, 2, 7), OPEN),
    ]
    m = _matcher(names, {"GSAH": (D(2018, 7, 30), LIFE[1])}, {"GSAH": D(2016, 4, 25)})
    assert _at(m, "Vertiv Corporation", D(2019, 1, 8), D(2021, 1, 5)) == [None, "GSAH"]


def test_a_reverse_merger_into_an_old_company_is_an_exception():
    names = [
        ("BPA", "BioSante Pharmaceuticals, Inc.", D(1999, 1, 1), D(2013, 7, 17)),
        ("BPA", "ANI Pharmaceuticals, Inc.", D(2013, 7, 17), OPEN),
    ]
    m = _matcher(names, {"BPA": LIFE})
    assert _at(m, "ANI PHARMS", D(2010, 1, 5), D(2014, 1, 7)) == [None, "BPA"]


def test_names_from_before_and_after_the_trading_life():
    life = {"DL": (D(2004, 1, 2), D(2010, 1, 4))}
    names = [
        ("DL", "Dial Holding Corp", D(1992, 1, 1), D(1996, 8, 1)),
        ("DL", "Viad Corp", D(1996, 8, 1), D(2011, 1, 3)),
        ("DL", "Pursuit Attractions Inc", D(2011, 1, 3), OPEN),
    ]
    keys = _spans(names, life)["key"].to_list()
    assert keys == ["VIAD"]  # one given up long before, one taken after the last session


def test_guesses_from_one_word_stop_when_the_name_is_given_up():
    names = [
        ("XPER", "Zephyrix Technologies Inc", D(2003, 10, 1), D(2017, 2, 22)),
        ("XPER", "Xperi Corp", D(2017, 2, 22), OPEN),
        ("NEM", "Newmont Mining Corp", D(1995, 1, 1), D(2020, 1, 6)),
        ("NEM", "Newmont Corp", D(2020, 1, 6), OPEN),
    ]
    m = _matcher(names, {"XPER": LIFE, "NEM": LIFE})
    assert _at(m, "Zephyrix Therapeutics", D(2016, 1, 5), D(2025, 1, 7)) == ["XPER", None]
    assert _at(m, "Zephyrix Technologies Inc", D(2024, 1, 2)) == ["XPER"]  # the whole name
    # the same first word all along
    assert _at(m, "Newmont USA Limited", D(2010, 1, 5)) == ["NEM"]


def test_another_companys_full_name_is_not_a_guess():
    names = [
        ("SR", "Quorix Inc.", D(1995, 1, 1), OPEN),
        ("SPIR", "Quorix Global, Inc.", D(2021, 8, 16), OPEN),
    ]
    m = _matcher(names, {"SR": LIFE, "SPIR": (D(2021, 8, 17), LIFE[1])}, {"SPIR": D(2020, 7, 1)})
    assert _at(m, "Quorix Global, Inc.", D(2018, 1, 9), D(2022, 1, 4)) == [None, "SPIR"]
    assert _at(m, "Quorix Medical", D(2018, 1, 9)) == ["SR"]


def test_a_bare_common_word_is_not_a_longer_name():
    m = _matcher(
        [("OMGI", "Orion Group Inc", D(2000, 1, 1), OPEN),
         ("HZNP", "Horizon Pharma, Inc.", D(2005, 1, 1), OPEN)],
        {"OMGI": LIFE, "HZNP": LIFE},
    )  # fmt: skip
    assert _at(m, "ORION CORPORATION", D(2010, 1, 5)) == [None]
    assert _at(m, "HORIZON", D(2014, 1, 7)) == ["HZNP"]  # Drugs@FDA's name for it


@pytest.mark.parametrize(
    ("raw", "day", "ticker"),
    [
        ("Varian, Inc.", D(2008, 1, 8), "VARI"),
        ("Varian, Inc.", D(2010, 6, 29), "A"),
        ("Varian Medical Systems, Inc.", D(2008, 1, 8), "VAR"),
        ("Delphi Technologies, Inc.", D(2015, 1, 6), "DLPH1"),
        ("Delphi Technologies, Inc.", D(2019, 1, 8), "DLPH2"),
        ("Delphi Technologies IP Limited", D(2022, 1, 4), "BWA"),
        ("Dell Products L.P.", D(2010, 1, 5), "DELL1"),
        ("Dell Products L.P.", D(2017, 1, 3), None),  # not the tracking stock DVMT
        ("Dell Products L.P.", D(2020, 1, 7), "DELL2"),
        ("Philip Morris USA Inc.", D(2015, 1, 6), "MO"),
        ("Mandiant, Inc.", D(2013, 10, 22), None),
        ("Mandiant, Inc.", D(2015, 1, 6), "FEYE"),  # its unit before it took the name
    ],
)
def test_aliases_follow_the_owner(raw, day, ticker):
    tk = [
        ("VARI", "VARI", LIFE[0], D(2010, 5, 14)),
        ("A", "A", *LIFE),
        ("VAR", "VAR", LIFE[0], D(2021, 4, 14)),
        ("DLPH", "DLPH1", D(2011, 11, 17), D(2017, 12, 4)),
        ("DLPH", "DLPH2", D(2017, 12, 5), D(2020, 10, 1)),
        ("BWA", "BWA", *LIFE),
        ("DELL", "DELL1", LIFE[0], D(2013, 10, 29)),
        ("DVMT", "DVMT", D(2016, 9, 7), D(2018, 12, 27)),
        ("DELL", "DELL2", D(2018, 12, 28), LIFE[1]),
        ("MO", "MO", *LIFE),
        ("PM", "PM", D(2008, 3, 31), LIFE[1]),
        ("FEYE", "FEYE", D(2013, 9, 20), D(2022, 9, 9)),
    ]
    names = [
        ("DVMT", "Dell Technologies Inc.", D(2016, 8, 1), OPEN),
        ("PM", "Philip Morris International Inc.", D(2008, 2, 1), OPEN),
        ("FEYE", "FireEye, Inc.", D(2013, 8, 1), D(2021, 10, 4)),
        ("FEYE", "Mandiant, Inc.", D(2021, 10, 4), OPEN),
    ]
    life = {s: (a, b) for _, s, a, b in tk}
    assert _at(_matcher(names, life, tickers=tk), raw, day) == [ticker]


def test_norm_and_core_of_foreign_forms_and_initials():
    assert S.norm("STMicroelectronics International N.V.") == S.norm(
        "STMicroelectronics International NV"
    )
    assert S.norm("Dell USA L.P.") == "DELL USA"
    assert S.core("HORTON D R") == ""  # a person's initials, not generic words
    assert S.core("CISCO SYSTEMS") == "CISCO"


def test_known_outsiders_are_kept_from_the_permno_bridge():
    m = _matcher([("MRK", "Merck & Co., Inc.", D(1990, 1, 1), OPEN)], {"MRK": LIFE})
    names = ["Robert Bosch GmbH", "Elkem ASA", "Merck Patent GmbH", "Discovery Limited",
             "Merck & Co., Inc.", "Pacesetter, Inc."]  # fmt: skip
    assert set(m.outside(names)["raw_name"]) == set(names[:4])
    org = pl.Series(["Stanford University", "The General Hospital Corporation",
                     "Massachusetts Institute of Technology", "Pacesetter, Inc.",
                     "Palo Alto Research Center Incorporated"])  # fmt: skip
    got = org.str.contains(patents.NOT_A_UNIT).to_list()
    assert got == [True, True, True, False, False]


def test_names_in_the_lists_are_written_as_norm_writes_them():
    outside = [" ".join(n.split()) for n in S._OUTSIDE.split("|")]
    merged = [" ".join(n.split()) for n in S._MERGER_NAMES.split("|")]
    # else the alias would never match ("CHILDREN S MEDICAL": norm gives "CHILDRENS MEDICAL")
    assert [n for n in [*outside, *merged] if S.norm(n) != n] == []


def test_a_company_without_cached_edgar_names_is_reported(caplog, monkeypatch, tmp_path):
    clean = tmp_path / "clean"
    clean.mkdir()
    pl.DataFrame(
        {"security_id": ["X"], "ticker": ["X"], "name": ["Zephyrix Inc"], "start_date": [LIFE[0]],
         "end_date": [LIFE[1]]}
    ).write_parquet(clean / "ticker_map.parquet")  # fmt: skip
    uni = tmp_path / "universe.parquet"
    pl.DataFrame(
        {"security_id": ["X"], "effective_start": [LIFE[0]], "effective_end": [LIFE[1]],
         "pit_name": ["Zephyrix Inc"]}
    ).write_parquet(uni)  # fmt: skip
    cks = tmp_path / "ciks.parquet"
    pl.DataFrame({"security_id": ["X"], "cik": ["0000000001"]}).write_parquet(cks)
    monkeypatch.setattr(S.config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(S.config, "universe_path", lambda: uni)
    monkeypatch.setattr(S.ciks, "PATH", cks)
    monkeypatch.setattr(S.ciks, "SUBMISSIONS_DIR", tmp_path)
    monkeypatch.setattr(S.ciks, "for_ids", lambda ids: [[("0000000001", None, None)] for _ in ids])
    held = S._names_held(["X"])
    assert held["key"].unique().to_list() == ["ZEPHYRIX"]
    assert "0000000001" in caplog.text


def _one(ticker: str, *names: str, life=LIFE) -> S.Matcher:
    held = [(ticker, n, D(1990, 1, 1), OPEN) for n in names]
    return _matcher(held, {ticker: life}, tickers=[(ticker, ticker, *life)])


def test_an_owner_phrase_does_not_hide_the_company():
    cubist = (
        "Cubist Pharmaceuticals LLC, a subsidiary of Merck & Co., Inc. (Rahway, New Jersey USA)"
    )
    tk = [("CBST", "CBST", LIFE[0], D(2015, 1, 21)), ("MRK", "MRK", *LIFE),
          ("ARRY", "ARRY", LIFE[0], D(2019, 7, 29)), ("PFE", "PFE", *LIFE)]  # fmt: skip
    m = _matcher(
        [("CBST", "Cubist Pharmaceuticals, Inc.", D(1996, 1, 1), D(2015, 1, 21)),
         ("ARRY", "Array BioPharma Inc.", D(2000, 1, 1), D(2019, 7, 29)),
         ("MRK", "Merck & Co., Inc.", D(1990, 1, 1), OPEN),
         ("PFE", "Pfizer Inc.", D(1990, 1, 1), OPEN)],
        {s: (a, b) for _, s, a, b in tk},
        tickers=tk,
    )  # fmt: skip
    assert _at(m, cubist, D(2010, 1, 5), D(2016, 1, 5)) == ["CBST", "MRK"]
    array = "Array Biopharma, now a wholly owned subsidiary of Pfizer"
    assert _at(m, array, D(2010, 1, 5), D(2020, 1, 7)) == ["ARRY", "PFE"]
    # a company that was never listed says nothing of when it was bought
    assert _at(m, "Peloton Therapeutics, Inc., a subsidiary of Merck & Co.", D(2015, 1, 6)) == [
        None
    ]


@pytest.mark.parametrize(
    ("raw", "parts"),
    [
        ("Kite, A Gilead Company", ("Kite", "Gilead")),
        ("Seagen, a wholly owned subsidiary of Pfizer", ("Seagen", "Pfizer")),
        ("Arrow International, Inc. (Subsidiary of Teleflex)",
         ("Arrow International, Inc", "Teleflex")),
        ("PPD, Part of Thermo Fisher Scientific", ("PPD", "Thermo Fisher Scientific")),
        ("Natus Medical Incorporated Dba Excel-Tech", ("Natus Medical Incorporated", "")),
        ("Cincinnati Sub-Zero Products, Inc.", None),
        ("Affiliated Computer Services, Inc.", None),
        ("The Medicines Company", None),
        ("", None),
    ],
)  # fmt: skip
def test_split_owner(raw, parts):
    got = S.split_owner(raw)
    assert (got and (got[0].rstrip("."), got[1].rstrip("."))) == parts


def test_short_names_match_whole_only():
    m = _one("NCR", "NCR Corporation")
    day = D(2010, 1, 5)
    assert _at(m, "NCR Corp.", day) == ["NCR"]
    for other in ("NCR Medical Systems, Inc.", "NCR Co., Ltd.", "NCR GmbH", "N C Research"):
        assert _at(m, other, day) == [None], other
    assert _at(_one("MDCO", "The Medicines Company"), "THE MEDICINES COMPANY", day) == ["MDCO"]
    assert not S.short_name("") and not S.short_name("CO") and not S.short_name("PFIZER")


def test_names_the_lists_hid():
    day = D(2023, 1, 10)
    assert _at(
        _one("GLUE", "Monte Rosa Therapeutics, Inc."), "Monte Rosa Therapeutics, Inc", day
    ) == ["GLUE"]
    adea = _one("ADEA", "Adeia Inc.")
    assert _at(adea, "Tessera Therapeutics, Inc.", day) == [None]
    dlm = _matcher(
        [("DLM", "Del Monte Foods Co", D(1997, 1, 1), D(2011, 3, 8))],
        {"DLM": (LIFE[0], D(2011, 3, 8))},
        tickers=[("DLM", "DLM", LIFE[0], D(2011, 3, 8))],
    )
    assert _at(dlm, "Del Monte Corporation", D(2008, 1, 8)) == ["DLM"]


def test_the_new_biohaven_is_not_pfizers():
    tk = [("PFE", "PFE", *LIFE), ("BHVN", "OLD", D(2017, 5, 4), D(2022, 10, 3)),
          ("BHVN", "NEW", D(2022, 10, 4), LIFE[1])]  # fmt: skip
    m = _matcher(
        [("OLD", "Biohaven Pharmaceutical Holding Company Ltd.", D(2017, 1, 1), D(2022, 10, 3)),
         ("NEW", "Biohaven Ltd.", D(2022, 5, 1), OPEN)],
        {s: (a, b) for _, s, a, b in tk},
        tickers=tk,
    )  # fmt: skip
    old = "Biohaven Pharmaceutical Holding Company Ltd."
    assert _at(m, old, D(2020, 1, 7), D(2023, 1, 10)) == ["OLD", "PFE"]
    assert _at(m, "Biohaven Therapeutics Ltd.", D(2024, 1, 9)) == ["NEW"]


def test_old_rows_the_register_rewrote_come_back_to_the_same_company():
    # SuperGen became Astex Pharmaceuticals in 2011; its trials of 2005 say Astex now
    m = _matcher(
        [("SUPG", "SuperGen, Inc.", D(1996, 1, 1), D(2011, 9, 8)),
         ("SUPG", "Astex Pharmaceuticals, Inc", D(2011, 9, 9), D(2013, 10, 11))],
        {"SUPG": (LIFE[0], D(2013, 10, 11))},
    )  # fmt: skip
    assert _at(m, "Astex Pharmaceuticals, Inc.", D(2005, 3, 1), D(2012, 3, 6)) == ["SUPG", "SUPG"]
    # but not the trials of the British company of that name, which it bought
    assert trial_owners.owner_then("Astex Pharmaceuticals", "AT7519M/0004", D(2010, 1, 5)) == (
        True,
        None,
    )


def test_crane_and_co_made_banknote_paper():
    tk = [("CR", "CR", LIFE[0], D(2023, 4, 3)), ("CXT", "CXT", D(2023, 4, 4), LIFE[1])]
    m = _matcher([("CR", "Crane Co.", D(1990, 1, 1), OPEN)], {s: (a, b) for _, s, a, b in tk},
                 tickers=tk)  # fmt: skip
    assert _at(m, "Crane & Co., Inc.", D(2010, 1, 5), D(2019, 1, 8), D(2024, 1, 9)) == [
        None, "CR", "CXT"]  # fmt: skip
    assert _at(m, "Crane Co.", D(2010, 1, 5)) == ["CR"]


def test_strangers_with_a_companys_name():
    tk = [
        ("MI", "MI", *LIFE),
        ("SLB", "SLB", *LIFE),
        ("ATMI", "ATMI", LIFE[0], D(2014, 4, 29)),
        ("ENTG", "ENTG", *LIFE),
        ("AZPN", "AZPN", *LIFE),
        ("QCOM", "QCOM", *LIFE),
        ("LIFC", "LIFC", LIFE[0], D(2008, 5, 27)),
        ("ABBV", "ABBV", D(2013, 1, 2), LIFE[1]),
    ]
    m = _matcher(
        [("MI", "MI", D(1990, 1, 1), OPEN), ("AZPN", "Aspen Technology, Inc.", D(1990, 1, 1), OPEN),
         ("LIFC", "LifeCell Corp", D(1990, 1, 1), D(2008, 5, 27))],
        {s: (a, b) for _, s, a, b in tk},
        tickers=tk,
    )  # fmt: skip
    assert _at(m, "M-I L.L.C.", D(2007, 11, 27), D(2012, 1, 3)) == [None, "SLB"]
    assert _at(m, "ADVANCED TECHNOLOGY & MATERIALS CO., LTD.", D(2010, 1, 5), D(2015, 1, 6),
               D(2019, 8, 20)) == ["ATMI", "ENTG", None]  # fmt: skip
    assert _at(m, "Aspen Technology, Inc.", D(2010, 1, 5)) == ["AZPN"]
    for raw in ("ASPEN", "ASPEN GLOBAL INC", "Aspen Surgical Products, Inc."):
        assert _at(m, raw, D(2010, 1, 5)) == [None], raw
    assert _at(m, "Pixtronix, Inc.", D(2010, 1, 5), D(2013, 1, 8)) == [None, "QCOM"]
    assert _at(m, "LifeCell", D(2007, 1, 9), D(2012, 1, 3), D(2024, 8, 20)) == [
        "LIFC", None, "ABBV"]  # fmt: skip


def test_a_unit_that_trades_under_its_own_name():
    tk = [("KTWO", "KTWO", D(2014, 5, 8), D(2018, 11, 8)), ("SYK", "SYK", *LIFE)]
    m = _matcher([("KTWO", "K2M Group Holdings, Inc", D(2014, 5, 8), OPEN)],
                 {s: (a, b) for _, s, a, b in tk}, tickers=tk)  # fmt: skip
    assert _at(m, "K2m, LLC", D(2013, 1, 8), D(2015, 1, 6), D(2020, 1, 7)) == [None, "KTWO", "SYK"]
    then = trial_owners.owner_then
    assert then("Medtronic Endovascular", "CVL-06-03", D(2007, 7, 31)) == (True, "VNUS Medical")
    assert then("Medtronic Endovascular", "RFS-09-01", D(2010, 3, 3)) == (True, "Covidien")
    assert then("Medtronic Endovascular", "CP-10763-01", D(2012, 4, 4)) == (True, None)


def test_a_full_name_beats_an_alias_of_its_first_words():
    tk = [("KO", "KO", *LIFE), ("COKE", "COKE", *LIFE)]
    m = _matcher(
        [("KO", "Coca-Cola Co", D(1990, 1, 1), OPEN),
         ("COKE", "Coca-Cola Unusual Bottlers Inc", D(1990, 1, 1), OPEN)],
        {"KO": LIFE, "COKE": LIFE},
        tickers=tk,
    )  # fmt: skip
    assert _at(m, "Coca-Cola Unusual Bottlers, Inc.", D(2010, 1, 5)) == ["COKE"]
    assert _at(m, "The Coca-Cola Company", D(2010, 1, 5)) == ["KO"]


@pytest.mark.parametrize(
    ("sponsor", "study", "day", "then"),
    [
        ("Pfizer", "MDV3100-14", D(2013, 1, 8), "Medivation"),
        ("Pfizer", "MDV3100-14", D(2016, 9, 28), "Pfizer"),
        ("Gilead Sciences", "IMMU-132-01", D(2013, 1, 8), "Immunomedics"),
        ("Pfizer", "BHV3000-301", D(2018, 1, 9), "Biohaven Pharmaceutical Holding Company Ltd."),
        ("Pfizer", "A0221005", D(2004, 1, 6), "Pfizer"),
        ("Merck Sharp & Dohme LLC", "P04433", D(2006, 1, 10), "Schering-Plough"),
        ("Merck Sharp & Dohme LLC", "0431-024", D(2006, 1, 10), "Merck Sharp & Dohme LLC"),
        ("Organon and Co", "DMVT-505-3001", D(2020, 1, 7), None),
        # two owners before the present one
        ("Amgen", "HPN-100-005", D(2010, 1, 5), "Hyperion Therapeutics"),
        ("Amgen", "HPN-100-005", D(2017, 1, 3), "Horizon Therapeutics"),
        ("Amgen", "HPN-100-005", D(2024, 1, 9), "Amgen"),
        ("Pfizer", None, D(2006, 1, 10), "Pfizer"),
        ("Pfizer", "3066K1-139", D(2005, 6, 7), "Wyeth"),
        # Organon's studies got numbers of their own when Schering-Plough bought it
        ("Merck Sharp & Dohme LLC", "P05935", D(2006, 1, 10), None),
        ("Merck Sharp & Dohme LLC", "P05935", D(2008, 1, 8), "Schering-Plough"),
        ("Merck Sharp & Dohme LLC", "P08641", D(2009, 1, 6), "Inspire Pharmaceuticals"),
        # Abbott's bought makers of devices: St. Jude's unless the id is another's
        ("Abbott Medical Devices", "CRD_123", D(2012, 1, 10), "St. Jude Medical"),
        ("Abbott Medical Devices", "CRD_123", D(2018, 1, 9), "Abbott Medical Devices"),
        ("Forest Laboratories", "ITOFD04-02", D(2005, 5, 3), "Axcan Pharma"),
        ("Forest Laboratories", "PR-011", D(2010, 4, 6), None),
    ],
)
def test_the_study_id_tells_who_ran_a_trial(sponsor, study, day, then):
    df = pl.DataFrame({"sponsor": [sponsor], "id": [study], "d": [day]},
                      schema_overrides={"id": pl.String})  # fmt: skip
    assert trial_owners.names_then(df, "sponsor", "id", "d")["sponsor_then"].to_list() == [then]


def test_a_drug_tells_whose_a_collaboration_was():
    df = pl.DataFrame(
        {"sponsor": ["Celgene"] * 3, "id": ["06/34"] * 3, "d": [D(2007, 3, 6)] * 3,
         "role": ["collaborator", "collaborator", "lead"],
         "text": ["Abraxane in breast cancer", "Lenalidomide", "Abraxane in breast cancer"]}
    )  # fmt: skip
    got = trial_owners.names_then(df, "sponsor", "id", "d", "text", "role")
    assert got["sponsor_then"].to_list() == ["Abraxis BioScience", "Celgene", "Celgene"]


def test_devices_and_drugs_were_their_former_holders():
    pma = pl.DataFrame(
        {"pma_number": ["P960040", "P960040", "P060040", "P060040", "P060040", "P080032", "P1"],
         "applicant": ["Boston Scientific"] * 2 + ["ABBOTT MEDICAL"] * 3 + ["Boston Scientific"] * 2,
         "decision_date": [D(2005, 6, 7), D(2006, 4, 21), D(2010, 6, 1), D(2016, 6, 7),
                           D(2018, 6, 5), D(2010, 4, 27), D(2004, 6, 1)]}
    )  # fmt: skip
    assert fda_owners.pma_then(pma)["holder_then"].to_list() == [
        "Guidant", "Boston Scientific", "Thoratec", "St. Jude Medical", "ABBOTT MEDICAL", None,
        "Boston Scientific"]  # fmt: skip
    apps = pl.DataFrame(
        {"application_number": ["NDA021880", "NDA021880", "NDA050794", "BLA125554"],
         "sponsor_name": ["BRISTOL MYERS SQUIBB"] * 4,
         "action_date": [D(2005, 12, 27), D(2020, 1, 7), D(2004, 5, 19), D(2014, 12, 22)]}
    )  # fmt: skip
    assert fda_owners.approvals_then(apps)["holder_then"].to_list() == [
        "Celgene", "BRISTOL MYERS SQUIBB", "Pharmion", "BRISTOL MYERS SQUIBB"]  # fmt: skip


def test_every_chain_of_holders_is_in_order():
    for numbers, chain in fda_owners.PMA_OWNERS + fda_owners.APPROVAL_OWNERS:
        days = [d for _, d in chain]
        assert days == sorted(set(days)), numbers


def test_trials_map_the_lead_by_its_name_of_the_date():
    tk = [("PFE", "PFE", *LIFE), ("MDV", "MDVN", LIFE[0], D(2016, 9, 28))]
    m = _matcher(
        [("PFE", "Pfizer Inc.", D(1990, 1, 1), OPEN),
         ("MDVN", "Medivation, Inc.", D(2004, 1, 1), D(2016, 9, 28))],
        {s: (a, b) for _, s, a, b in tk},
        tickers=tk,
    )  # fmt: skip
    studies = pl.DataFrame({"nct_id": ["N1"], "org_study_id": ["MDV3100-14"],
                            "title": ["A Study in Prostate Cancer"], "interventions": [["X"]]}
    )  # fmt: skip
    sp = pl.DataFrame(
        {"nct_id": ["N1"] * 3, "role": ["lead", "lead", "collaborator"], "sponsor": ["Pfizer"] * 3,
         "d": [D(2013, 1, 8), D(2017, 1, 10), D(2013, 1, 8)]}
    )  # fmt: skip
    got = trials._map_then(m, sp, studies, "d")
    assert got["security_id"].to_list() == ["MDVN", "PFE", "PFE"]
    assert got["sponsor"].unique().to_list() == ["Pfizer"]
    assert not {"sponsor_then", "org_study_id"} & set(got.columns)


# --- the bridge of KPSS permnos (veyra.alt.patents)


def _patents(rows: list[tuple[str, int, str, str | None, date]]) -> pl.DataFrame:
    return pl.DataFrame(
        rows,
        schema=["patent_id", "permno", "organization", "security_id", "patent_date"],
        orient="row",
    ).with_columns(company=pl.col("security_id"), assignee_sequence=pl.lit(0))


def test_bridge_minimum_purity_and_pad():
    day, n = D(2010, 6, 1), patents.BRIDGE_MIN
    few = _patents([(f"p{i}", 1, "Aco", "A", day) for i in range(n - 1)])
    assert patents.bridge(few).is_empty()
    enough = _patents([(f"p{i}", 1, "Aco", "A", day) for i in range(n)])
    br = patents.bridge(enough)
    pad = patents.timedelta(days=patents.BRIDGE_PAD_DAYS)
    assert br.select("permno", "lo", "hi").rows() == [(1, day - pad, day + pad)]
    mixed = [(f"p{i}", 1, "Aco", "A" if i < 0.79 * 100 else "B", day) for i in range(100)]
    assert patents.bridge(_patents(mixed)).is_empty()
    # the pad does not reach before the matched names count: a merger vehicle (IonQ on DMYI)
    since = enough.with_columns(named_from=pl.lit(D(2010, 3, 1)))
    assert patents.bridge(since)["lo"].to_list() == [D(2010, 3, 1)]


def test_a_unit_resembles_its_company_or_is_large():
    day = D(2010, 6, 1)
    rows = []
    for org, k in (("Googel LLC", 1), ("Rosemount Inc.", 60), ("Tiny Labs", 5), ("NEC Corp", 60)):
        rows += [(f"{org}{i}", 1, org, "A", day) for i in range(k)]
    via = _patents(rows)
    # most of NEC's patents have no such permno; Partner's are held with the company itself
    pf = pl.concat([via.with_columns(security_id=pl.lit(None, pl.String),
                                     company=pl.lit(None, pl.String)),
                    _patents([(f"x{i}", None, "NEC Corp", None, day) for i in range(200)]),
                    _patents([(f"c{i}", 1, "Google LLC", "A", day) for i in range(60)])],
                   how="vertical_relaxed")  # fmt: skip
    partner = _patents([(f"c{i}", 1, "Partner Systems", "A", day) for i in range(60)])
    pf = pl.concat([pf, partner.with_columns(security_id=pl.lit(None, pl.String),
                                             company=pl.lit(None, pl.String))],
                   how="vertical_relaxed")  # fmt: skip
    got = patents.units(pl.concat([via, partner]), pf, {"A": {"GOOGLE": day, "ALPHABET": day}})
    assert set(got["organization"]) == {"Googel LLC", "Rosemount Inc."}
    # before the company took the name, what resembles it is not its unit (T-Mobile USA on
    # MetroPCS); a name that resembles nothing goes by its number of patents as before
    names = {"A": {"GOOGLE": D(2010, 6, 2), "ALPHABET": day}}
    got = patents.units(pl.concat([via, partner]), pf, names)
    assert set(got["organization"]) == {"Rosemount Inc."}


@pytest.mark.parametrize(
    ("raw", "names", "yes"),
    [
        ("GE Aviation Systems Limited", {"GENERAL ELECTRIC", "GE"}, True),
        ("Medronic Vascular, Inc.", {"MEDTRONIC"}, True),
        ("Dow Global Technologies LLC", {"DOW CHEMICAL"}, True),
        ("Lycera Corporation", {"MERCK"}, False),
        ("Novelos Therapeutics, Inc.", {"QLT", "NOVADEL PHARMA"}, False),
        ("Shin-Etsu Chemical Co., Ltd.", {"DOW CHEMICAL"}, False),
    ],
)
def test_resembles(raw, names, yes):
    common = patents.Counter({"CHEMICAL": 9, "GENERAL": 40, "GE": 1, "DOW": 2})
    assert patents.resembles(S.norm(raw), names, common) is yes


def test_patent_firms_end_to_end(tmp_path, monkeypatch):
    n = 60
    ids = [f"p{i}" for i in range(2 * n + 3)]
    day, late = D(2010, 6, 1), D(2013, 6, 4)
    pt = pl.DataFrame({"patent_id": ids, "patent_date": [day] * (2 * n + 2) + [late]}).with_columns(
        patent_type=pl.lit("utility"), num_claims=pl.lit(10), withdrawn=pl.lit(False),
        filing_date=pl.lit(D(2008, 1, 1)), cites_total=pl.lit(0),
    )  # fmt: skip
    org = ["Zephyrix Inc."] * n + ["Rosemount Inc."] * n + ["Lycera Corp", "Stanford University",
                                                            "Rosemount Inc."]  # fmt: skip
    asg = pl.DataFrame({"patent_id": ids, "organization": org}).with_columns(
        assignee_sequence=pl.lit(0), assignee_id=pl.lit("a"), assignee_type=pl.lit("2"),
        share=pl.lit(1.0),
    )  # fmt: skip
    ks = pl.DataFrame({"patent_id": ids}).with_columns(
        permno=pl.lit(7), xi_nominal=pl.lit(1.0), xi_real=pl.lit(1.0)
    )
    monkeypatch.setattr(patents, "patents", lambda: pt)
    monkeypatch.setattr(patents, "assignees", lambda: asg)
    monkeypatch.setattr(patents, "kpss", lambda: ks)
    monkeypatch.setattr(patents, "RAW", tmp_path / "raw" / "alt" / "patents")
    (tmp_path / "clean").mkdir()
    end = D(2012, 12, 31)  # trading ended: the pad does not reach beyond it
    pl.DataFrame({"security_id": ["Z"], "start_date": [LIFE[0]], "end_date": [end]}).write_parquet(
        tmp_path / "clean" / "ticker_map.parquet"
    )
    pf = patents.patent_firms(_one("Z", "Zephyrix Inc.", life=(LIFE[0], end)))
    assert pf.height == len(ids)
    got = pf.group_by("organization", "patent_date", "map_method").len().sort(pl.all()).rows()
    assert got == [
        ("Lycera Corp", day, None, 1),
        ("Rosemount Inc.", day, "kpss_permno", n),
        ("Rosemount Inc.", late, None, 1),
        ("Stanford University", day, None, 1),
        ("Zephyrix Inc.", day, "exact", n),
    ]


# --- the real universe

# Members whose own name of the date does not lead back to them, and why
NOT_ITSELF = {
    "two companies with one name": "FBP@2004 FBNC@2004 WPO@2004 CG@2004 LTR@2004 RBNC@2004 "
    "L@2004 FFCH@2004 LAC@2018 CNX@2004 GCI@2004 GCI@2015 VERX@2020 HPEw@2015",
    "two lines or tracking stocks of one company, under two CIKs": "LBTYA@2004 LBTYK@2005 "
    "VIA@2004 VIA.B@2004 DVMT@2016",
    "only legal, generic or single letters left": "AIR@2004 LTD@2004 SRP@2004 ASVI@2004 TBBK@2004 "
    "HLTH@2004 WHI@2004 CODX@2017 INCR@2014 CRCM@2014 USIH@2004 DRJ@2004",
    "short, with a foreign legal form": "ACE@2004 IPCR@2004 WNS@2006 SLB@2004 GAN@2020",
    "the vendor's name is another company's or comes early": "XYLw@2011 UCO@2004",
}


@pytest.mark.skipif(
    not (config.universe_path().exists() and S.ciks.SUBMISSIONS_DIR.exists()),
    reason="needs the universe and the EDGAR names",
)
def test_every_member_is_found_by_its_own_name():
    u = pl.read_parquet(
        config.universe_path(), columns=["security_id", "pit_name", "effective_start", "member"]
    ).filter("member")
    m = S.Matcher.load()
    own = u.select(pl.col("security_id").alias("own"), "pit_name", d="effective_start").drop_nulls()
    got = m.map_events(own.with_row_index("i"), "pit_name", "d")
    ok = got.group_by("i", "own", "d").agg((pl.col("security_id") == pl.col("own")).any())
    end = {s: b for s, (_, b) in m.life.items()}
    ok = ok.with_columns(end=pl.col("own").replace_strict(end, default=None, return_dtype=pl.Date))
    # the month after the last session still has a member row
    bad = ok.filter(~pl.col("security_id").fill_null(False), pl.col("d") <= pl.col("end"))
    known = {s for ids in NOT_ITSELF.values() for s in ids.split()}
    many = bad.group_by("own").len().filter(pl.col("len") >= 3)["own"].str.head(-6).to_list()
    assert sorted(set(many) - known) == []
    assert bad.height < 0.003 * own.height
