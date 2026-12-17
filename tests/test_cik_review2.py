"""CIK hand lists after the top-2000 extension (2026-12-17): rejected pairs, dated CIKs,
false name-check rejects."""

from datetime import date, timedelta

import polars as pl

from veyra.clean import cik_overrides as CO
from veyra.sec import ciks as K


def _tmap(recut: bool) -> pl.DataFrame:
    # EGF@2005-10-27 is broken at 2025-03-24 (SVCC) in identity.IDENTITY_BREAKS
    rows = [("EGF@2005-10-27", "EGF", date(2005, 10, 27), date(2025, 3, 21))]
    if recut:
        rows.append(("SVCC@2025-03-24", "SVCC", date(2025, 3, 24), date(2026, 12, 8)))
    else:
        rows.append(("EGF@2005-10-27", "SVCC", date(2025, 3, 24), date(2026, 12, 8)))
    rows.append(("ANR@2005-02-15", "ANR", date(2005, 2, 15), date(2015, 7, 15)))
    return pl.DataFrame(rows, schema=["security_id", "ticker", "start_date", "end_date"],
                        orient="row")  # fmt: skip


def _out() -> pl.DataFrame:
    rows = [
        ("EGF@2005-10-27", "0000000001", 40, date(2006, 1, 31), date(2009, 1, 30), ["A"], True),
        ("EGF@2005-10-27", "0000000002", 12, date(2006, 1, 31), date(2007, 1, 31), ["B"], False),
        ("SVCC@2025-03-24", "0000000002", 12, date(2025, 3, 31), date(2026, 3, 31), ["B"], False),
        ("SVCC@2025-03-24", "0000000003", 12, date(2025, 3, 31), date(2026, 3, 31), ["C"], True),
        ("ANR@2005-02-15", "0001301063", 0, None, None, [], True),
        ("ANR@2005-02-15", "0001037389", 30, date(2005, 3, 31), date(2008, 3, 31), ["R"], False),
    ]
    return pl.DataFrame(
        rows,
        schema={"security_id": pl.String, "cik": pl.String, "months": pl.UInt32,
                "first": pl.Date, "last": pl.Date, "names": pl.List(pl.String),
                "master": pl.Boolean},
        orient="row",
    )  # fmt: skip


def test_rejects_follow_the_recut(monkeypatch):
    monkeypatch.setattr(CO, "CIK_REJECTS", (("EGF@2005-10-27", "0000000002", "leak"),))
    monkeypatch.setattr(CO, "DATED_CIKS", ())
    for recut in (False, True):
        out = K.reviewed_rows(_out(), _tmap(recut))
        pairs = set(out.select("security_id", "cik").iter_rows())
        assert ("EGF@2005-10-27", "0000000002") not in pairs
        # the pair moved to the re-cut id is dropped only once the re-cut exists
        assert (("SVCC@2025-03-24", "0000000002") in pairs) is (not recut)
        assert ("SVCC@2025-03-24", "0000000003") in pairs
        assert not out["dated"].any()


def test_dated_rows_replace_the_security(monkeypatch):
    monkeypatch.setattr(CO, "CIK_REJECTS", ())
    out = K.reviewed_rows(_out(), _tmap(True))
    anr = out.filter(pl.col("security_id") == "ANR@2005-02-15").sort("first")
    assert anr.select("cik", "first", "last", "master", "dated").rows() == [
        ("0001310243", date(2004, 1, 1), date(2009, 7, 30), False, True),
        ("0001301063", date(2009, 7, 31), date(2016, 12, 31), True, True),
    ]
    assert out.filter(pl.col("security_id") != "ANR@2005-02-15")["dated"].not_().all()
    assert out.schema["months"] == pl.UInt32
    # exact windows in for_ids: no slack, and the master is bounded too
    b = K._bounds(out, ["ANR@2005-02-15", "EGF@2005-10-27"])
    assert b[0] == [
        ("0001301063", date(2009, 7, 31), date(2016, 12, 31)),
        ("0001310243", date(2004, 1, 1), date(2009, 7, 30)),
    ]
    assert ("0000000001", None, None) in b[1]


def test_bounds_without_dated_column():
    out = _out().filter(pl.col("security_id") == "EGF@2005-10-27")
    b = K._bounds(out, ["EGF@2005-10-27"])[0]
    assert b[0] == ("0000000001", None, None)
    assert b[1][0] == "0000000002"
    assert b[1][1] == date(2006, 1, 31) - timedelta(days=K.BEFORE_DAYS)


def test_hand_lists_well_formed():
    over = {s for s, _, _ in CO.CIK_OVERRIDES}
    for s, c, note in CO.CIK_REJECTS:
        assert "@" in s and len(c) == 10 and c.isdigit() and note
    d = CO.dated()
    assert d.height == len(CO.DATED_CIKS)
    assert (d["first"] <= d["last"]).all()
    for sid, g in d.group_by("security_id"):
        g = g.sort("first")
        # windows of one security do not overlap, and its master is one of them
        assert (g["first"][1:] > g["last"][:-1]).all()
        assert sid[0] in over
        m = dict((s, c) for s, c, _ in CO.CIK_OVERRIDES)[sid[0]]
        assert m in g["cik"].to_list()
    # the false name-check rejects keep their own CIK
    t = dict(CO.table().iter_rows())
    assert t["REAL@2019-06-28"] == "0001573221" and t["WHI@2004-01-02"] == "0001084887"
