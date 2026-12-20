"""Identity fix 12 (2026-12-19): Under Armour's class ticker swap, the Crane separation and
L Brands into Bath & Body Works, and hand-list rows that follow the 11a and 12 re-cuts.
Synthetic ticker maps only."""

from __future__ import annotations

from datetime import date

import polars as pl

from veyra.clean import identity, prices


def _tmap(rows) -> pl.DataFrame:
    return pl.DataFrame(
        rows, schema=["security_id", "ticker", "start_date", "end_date"], orient="row"
    )


def _factor(tmap: pl.DataFrame, sid: str, d: date) -> list[str]:
    f = prices.manual_factors(tmap)
    orig = pl.DataFrame({"security_id": [r[0] for r in prices.MANUAL_FACTORS],
                         "bar_date": [date.fromisoformat(r[1]) for r in prices.MANUAL_FACTORS]})  # fmt: skip
    i = [k for k, r in enumerate(orig.iter_rows()) if r == (sid, d)]
    assert len(i) == 1
    return f["security_id"][i[0]]


def test_att_factor_follows_the_recut_to_sbc():
    """11a: AT&T's 2022 WarnerMedia factor, keyed to T@2004-01-02, lands on SBC's line once
    SBC holds the T bars from 2005-12-01 (MANUAL_LINKS SBC -> T)."""
    old = _tmap([("T@2004-01-02", "T", date(2004, 1, 2), date(2023, 12, 29)),
                 ("SBC@2004-01-02", "SBC", date(2004, 1, 2), date(2005, 11, 30))])  # fmt: skip
    new = _tmap([("T@2004-01-02", "T", date(2004, 1, 2), date(2005, 11, 30)),
                 ("SBC@2004-01-02", "SBC", date(2004, 1, 2), date(2005, 11, 30)),
                 ("SBC@2004-01-02", "T", date(2005, 12, 1), date(2023, 12, 29))])  # fmt: skip
    assert _factor(old, "T@2004-01-02", date(2022, 4, 11)) == "T@2004-01-02"
    assert _factor(new, "T@2004-01-02", date(2022, 4, 11)) == "SBC@2004-01-02"


def test_crane_factor_stays_on_the_parent_link_bar():
    """The CR line runs on as Crane NXT (PARENT_LINKS CR -> CXT): the factor on the break
    date stays on its CXT bar; a later row keyed to the old id goes to the new Crane."""
    new = _tmap([("CR@2004-01-02", "CR", date(2004, 1, 2), date(2023, 4, 3)),
                 ("CR@2004-01-02", "CXT", date(2023, 4, 4), date(2023, 12, 29)),
                 ("CR@2023-04-04", "CR", date(2023, 4, 4), date(2023, 12, 29))])  # fmt: skip
    assert _factor(new, "CR@2004-01-02", date(2023, 4, 4)) == "CR@2004-01-02"
    df = pl.DataFrame({"security_id": ["CR@2004-01-02"] * 2,
                       "date": [date(2023, 4, 4), date(2023, 6, 1)]})  # fmt: skip
    assert identity.resolve_ids(df, new)["security_id"].to_list() == [
        "CR@2004-01-02",
        "CR@2023-04-04",
    ]
    # before the rebuild the CR line still holds the bar: unchanged
    old = _tmap([("CR@2004-01-02", "CR", date(2004, 1, 2), date(2023, 12, 29)),
                 ("CXT@2023-04-04", "CXT", date(2023, 4, 4), date(2023, 12, 29))])  # fmt: skip
    assert identity.resolve_ids(df, old).equals(df)


def test_break_date_row_moves_without_a_parent_link():
    """A row on the break date of a line that stops there goes to the holder (ECR -> MR)."""
    new = _tmap([("UARM@2005-11-18", "UA", date(2006, 12, 18), date(2016, 12, 6)),
                 ("UA.Cw@2016-03-23", "UA.C", date(2016, 4, 8), date(2016, 12, 6)),
                 ("UA.Cw@2016-03-23", "UA", date(2016, 12, 7), date(2023, 12, 29))])  # fmt: skip
    df = pl.DataFrame({"security_id": ["UARM@2005-11-18"], "date": [date(2016, 12, 7)]})
    assert identity.resolve_ids(df, new)["security_id"].to_list() == ["UA.Cw@2016-03-23"]


def test_ua_swap_needs_no_unvalued_row():
    assert not [r for r in prices.UNVALUED_ACTIONS if r[0] == "UARM@2005-11-18"]
    b = identity.breaks_table()
    assert b.filter(pl.col("security_id") == "UARM@2005-11-18")["date"].to_list() == [
        date(2016, 12, 7)
    ]


def test_new_links_match_their_segments():
    seg = pl.DataFrame(
        [
            (1, "UA", date(2006, 12, 18), date(2016, 12, 6)),
            (2, "UAA", date(2016, 12, 7), date(2023, 12, 29)),
            (3, "UA.C", date(2016, 4, 8), date(2016, 12, 6)),
            (4, "UA", date(2016, 12, 7), date(2023, 12, 29)),
            (5, "CR", date(2004, 1, 2), date(2023, 4, 3)),
            (6, "CXT", date(2023, 4, 4), date(2023, 12, 29)),
            (7, "LB", date(2013, 12, 2), date(2021, 8, 2)),
            (8, "BBWI", date(2021, 8, 3), date(2023, 12, 29)),
        ],
        schema=["seg_id", "ticker", "start_date", "end_date"],
        orient="row",
    )
    got = set(identity.manual_links(seg).iter_rows())
    assert {(1, 2, "manual"), (3, 4, "manual"), (5, 6, "spinoff_parent"),
            (7, 8, "spinoff_parent")} <= got  # fmt: skip
