"""Names count for the time a company had them (``veyra.alt.sponsors``, 2026-12-24)."""

from datetime import date

import polars as pl
import pytest

from veyra.alt import patents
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
