"""Prefix-rule false positives of ``veyra.alt.sponsors.Matcher`` (FDA, trials, patents)."""

from datetime import date

import polars as pl

from veyra.alt import sponsors as S

LO, HI = date(2000, 1, 1), date(2030, 1, 1)


def _matcher(keys: dict[str, str], tickers: dict[str, str] | None = None) -> S.Matcher:
    spans = pl.DataFrame(
        [(k, sid, LO, HI) for k, sid in keys.items()],
        schema={"key": pl.String, "security_id": pl.String, "valid_from": pl.Date,
                "valid_to": pl.Date},
        orient="row",
    )  # fmt: skip
    tk = pl.DataFrame(
        [(t, sid, LO, HI) for t, sid in (tickers or {}).items()],
        schema={"ticker": pl.String, "security_id": pl.String, "start_date": pl.Date,
                "end_date": pl.Date},
        orient="row",
    )  # fmt: skip
    ids = sorted(set(keys.values()) | set((tickers or {}).values()))
    return S.Matcher(spans, tk, {i: [i] for i in ids})


def _best(m: S.Matcher, raw: str) -> set[tuple[str | None, str]]:
    c = m.candidates(raw)
    if not c:
        return set()
    top = min(S.METHOD_RANK[how] for *_, how in c)
    return {(sid, how) for sid, _, _, how in c if S.METHOD_RANK[how] == top}


def test_common_word_heads_need_agreeing_tails():
    m = _matcher({
        "RUBICON TECHNOLOGY": "RBCN", "NATCO GROUP": "NTG", "ORION GROUP": "OMGI",
        "MAGENTA THERAPEUTICS": "MGTA", "CELADON GROUP": "CLDN", "TOWER GROUP": "TWGP",
        "UNIVERSAL": "UVV", "SUMMIT THERAPEUTICS": "SMMT", "BUCKEYE TECHNOLOGY": "BKI",
        "EAGLE PHARMACEUTICALS": "EGRX", "CARDINAL HEALTH": "CAH",
    })  # fmt: skip
    for raw in ("RUBICON RESEARCH", "NATCO PHARMA", "ORION PHARMA", "Magenta Medical Ltd.",
                "Celadon Systems, Inc.", "Tower Manufacturing Corp.", "Universal Enterprises",
                "Summit Product Development, LLC", "Buckeye International, Inc."):  # fmt: skip
        assert _best(m, raw) == set(), raw
    # the same heads with a tail that agrees with the security's own
    assert _best(m, "EAGLE PHARMACEUTICAL") == {("EGRX", "core_prefix")}
    # (an FDA abbreviation spelled out is the exact name: ``ABBREVIATIONS``)
    assert _best(m, "EAGLE PHARMS") == {("EGRX", "exact"), ("EGRX", "compact")}
    assert _best(m, "Buckeye Technologies Inc.") == {("BKI", "core_prefix")}
    assert _best(m, "Cardinal Healthcare") == {("CAH", "core_prefix")}
    # exact names are untouched
    assert ("UVV", "exact") in _best(m, "Universal Corp")
    assert ("RBCN", "exact") in _best(m, "Rubicon Technology, Inc.")


def test_distinctive_heads_keep_prefix_rules():
    m = _matcher({"MARVELL TECHNOLOGY": "MRVL", "INTERDIGITAL": "IDCC", "WATERS": "WAT"})
    assert _best(m, "Marvell International Technology Ltd") == {("MRVL", "core_prefix")}
    assert _best(m, "InterDigital Technology Corporation") == {("IDCC", "prefix")}
    assert _best(m, "Waters Technologies Corporation") == {("WAT", "prefix")}
    assert _best(m, "Waters Medical Systems, LLC") == set()  # ``BLOCK``


def test_subsidiary_aliases_replace_lost_prefixes():
    m = _matcher({"SOUTHERN": "SO", "BRADY": "BRC"}, {"SO": "SO", "BRC": "BRC"})
    assert _best(m, "Southern Company Services, Inc.") == {("SO", "alias")}
    assert _best(m, "Brady Worldwide, Inc.") == {("BRC", "alias")}
    assert _best(m, "Southern Medical (Pty), Ltd.") == set()


def test_tail_agreement():
    assert S._tail_agrees(["PHARMS"], ("PHARMACEUTICALS",))
    assert S._tail_agrees(["TECHNOLOGIES"], ("TECHNOLOGY",))
    assert S._tail_agrees(["HEALTHCARE"], ("HEALTH",))
    assert not S._tail_agrees(["MEDICAL"], ("THERAPEUTICS",))
    assert not S._tail_agrees(["INTERNATIONAL"], ("INTERNATIONAL",))  # says nothing
    assert not S._tail_agrees([], ("PHARMACEUTICALS",))


def test_reviewed_aliases_and_denials():
    """2026-12-17 review: dated aliases restore true matches the ambiguous-head rule dropped,
    the review's one-word keeps go through aliases, and its drops do not match."""
    m = _matcher(
        {"EAGLE PHARMACEUTICALS": "EGRX", "HARRIS": "HRS", "QUALITY SYSTEMS": "QSII",
         "CARDINAL HEALTH": "CAH", "MERCK": "MRK", "THOMSON REUTERS": "TRI",
         "SAGE THERAPEUTICS": "SAGE", "NOBLE": "NE", "ICON": "ICLR", "MARVELL TECHNOLOGY": "MRVL"},
        {"EGRX": "EGRX", "HRS": "HRS", "QSII": "QSII", "CAH": "CAH", "ICLR": "ICLR",
         "MRVL": "MRVL"},
    )  # fmt: skip
    assert _best(m, "Eagle Biologics, Inc.") == {("EGRX", "alias")}
    assert _best(m, "Harris Technology, LLC") == {("HRS", "alias")}
    assert _best(m, "HARRIS INTELLECTUAL PROPERTY, LP") == {("HRS", "alias")}
    assert _best(m, "Quality IP Holdings, LLC") == {("QSII", "alias")}
    assert _best(m, "Cardinal IP Holding, LLC") == {("CAH", "alias")}
    assert _best(m, "Marvell International Technology Ltd") == {("MRVL", "alias")}
    assert _best(m, "ICON Clinical Research") == {("ICLR", "alias")}
    # windows: Eagle Biologics only from 2016-09
    eb = {(sid, a) for sid, a, _, how in m.candidates("Eagle Biologics, Inc.") if how == "alias"}
    assert eb == {("EGRX", date(2016, 9, 1))}
    for raw in ("Merck Patent GmbH", "Thomson Licensing", "Sage Products, LLC",
                "Noble Systems Corporation", "ICON Medical Corp.", "Eagle Technology, LLC"):  # fmt: skip
        assert _best(m, raw) == set(), raw
    assert ("MRK", "exact") in _best(m, "Merck & Co., Inc.")


def test_fda_abbreviations_spelled_out():
    keys = {"SAREPTA THERAPEUTICS": "SRPT", "AMICUS THERAPEUTICS": "FOLD",
            "EDISON INTERNATIONAL": "EIX", "DISCOVERY": "DISCA"}  # fmt: skip
    m = _matcher(keys)
    assert S.expand("SAREPTA THERAPS") == "SAREPTA THERAPEUTICS"
    assert _best(m, "SAREPTA THERAPS INC") == {("SRPT", "exact"), ("SRPT", "compact")}
    assert _best(m, "AMICUS THERAP US") == {("FOLD", "prefix")}
    # a spelled-out word as a generic tail adds no guess
    assert _best(m, "EDISON THERAPS LLC") == set()
    assert _best(m, "DISCOVERY THERAP") == set()
    # the rule can be turned off (the mapping before 2026-12-18)
    off = _matcher(keys)
    off.expand_abbrev = False
    assert _best(off, "SAREPTA THERAPS INC") == set()


def test_map_events_one_row_per_security():
    m = _matcher({"SAREPTA THERAPEUTICS": "SRPT"})
    ev = pl.DataFrame({"name": ["SAREPTA THERAPEUTICS INC", "SAREPTA THERAPS"],
                       "d": [date(2016, 9, 19)] * 2})  # fmt: skip
    out = m.map_events(ev, "name", "d")
    assert out.height == 2  # exact and compact tie: not two rows each
    assert out["map_method"].to_list() == ["exact", "exact"]
    assert out["n_lines"].to_list() == [1, 1]
