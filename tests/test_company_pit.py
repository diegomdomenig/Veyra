"""Point-in-time company of the panel's ``primary`` line (2026-12-19): two lines that later
came to share a CIK through a merger are two companies until then. Synthetic data only."""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl

from veyra.research import panel
from veyra.sec import ciks

F1, F2, F3 = date(2015, 6, 30), date(2015, 12, 31), date(2016, 6, 30)


def _u(rows) -> pl.DataFrame:
    """Universe member rows (formation_date, security_id, cik, rank)."""
    return pl.DataFrame(
        rows,
        schema={"formation_date": pl.Date, "security_id": pl.String, "cik": pl.String,
                "rank": pl.Int32},
        orient="row",
    )  # fmt: skip


def _sc(rows, since: dict | None = None) -> pl.DataFrame:
    """security_ciks rows (security_id, cik, first, last), with ``filer_since`` per CIK."""
    df = pl.DataFrame(
        rows,
        schema={"security_id": pl.String, "cik": pl.String, "first": pl.Date, "last": pl.Date},
        orient="row",
    )
    if since is not None:
        df = df.with_columns(
            pl.col("cik").replace_strict(since, default=None, return_dtype=pl.Date)
            .alias("filer_since")
        )  # fmt: skip
    return df


def _primary(u: pl.DataFrame, sc) -> dict:
    out = panel.company_keys(u, sc).with_columns(
        (
            pl.col("company").is_null()
            | (pl.col("rank") == pl.col("rank").min().over("formation_date", "company"))
        ).alias("primary")
    )
    return {
        (f, s): p for f, s, p in out.select("formation_date", "security_id", "primary").iter_rows()
    }


def test_merger_partners_are_two_companies_until_the_merger():
    # ACE (its own CIK M all along) and old Chubb (CB: its own CIK to the merger, then M, as
    # the line runs on as Chubb Ltd). Both carry M as their latest CIK.
    u = _u([(F1, "ACE", "M", 1), (F1, "CB", "M", 2), (F2, "ACE", "M", 1), (F2, "CB", "M", 2),
            (F3, "CB", "M", 1), (F3, "X", "M", 2)])  # fmt: skip
    sc = _sc([("ACE", "M", date(2004, 1, 30), date(2015, 12, 31)),
              ("CB", "C", date(2004, 1, 30), date(2015, 12, 31)),
              ("CB", "M", date(2016, 1, 29), date(2023, 12, 29)),
              ("X", "M", date(2016, 1, 29), date(2023, 12, 29))])  # fmt: skip
    p = _primary(u, sc)
    assert p[(F1, "ACE")] and p[(F1, "CB")]  # before the merger: both tradable
    assert p[(F2, "ACE")] and p[(F2, "CB")]  # the month-end of the last pre-merger record
    assert p[(F3, "CB")] and not p[(F3, "X")]  # after: one company, the better-ranked line
    # without the CIK history the latest CIK decides, as before
    q = _primary(u, None)
    assert q[(F1, "ACE")] and not q[(F1, "CB")]


def test_share_classes_stay_one_company():
    # GOOG carries Google Inc's CIK (G) to 2015-09, then Alphabet's (A). GOOGL's records start
    # in 2016 and know only A, which files from 2015-10: before that it is unknown and joins
    # GOOG. BRK.A/BRK.B carry the same CIK throughout.
    u = _u([(F1, "GOOG", "A", 1), (F1, "GOOGL", "A", 2), (F2, "GOOG", "A", 2),
            (F2, "GOOGL", "A", 1), (F1, "BRKA", "B", 3), (F1, "BRKB", "B", 4)])  # fmt: skip
    sc = _sc(
        [("GOOG", "G", date(2004, 8, 31), date(2015, 9, 30)),
         ("GOOG", "A", date(2015, 10, 30), date(2023, 12, 29)),
         ("GOOGL", "A", date(2016, 10, 31), date(2023, 12, 29)),
         ("BRKA", "B", date(2004, 1, 30), date(2023, 12, 29)),
         ("BRKB", "B", date(2004, 1, 30), date(2023, 12, 29))],
        since={"G": date(2004, 4, 29), "A": date(2015, 10, 2), "B": date(1998, 6, 1)},
    )  # fmt: skip
    p = _primary(u, sc)
    assert p[(F1, "GOOG")] and not p[(F1, "GOOGL")]
    assert p[(F2, "GOOGL")] and not p[(F2, "GOOG")]
    assert p[(F1, "BRKA")] and not p[(F1, "BRKB")]
    # without filer dates GOOGL's later Alphabet record would make it another company
    sc0 = sc.drop("filer_since")
    assert _primary(u, sc0)[(F1, "GOOGL")]


def test_latest_cik_before_the_first_record_if_it_already_filed():
    # SBC (its own CIK S, recorded only from after F1) and AT&T Corp (T, its own CIK to the
    # merger, then S): two companies at F1, since S already filed then.
    u = _u([(F1, "SBC", "S", 2), (F1, "T", "S", 1)])
    sc = _sc([("SBC", "S", date(2015, 11, 30), date(2015, 11, 30)),
              ("T", "OLD", date(2004, 1, 30), date(2015, 10, 30)),
              ("T", "S", date(2015, 12, 31), date(2023, 12, 29))],
             since={"S": date(1994, 2, 14), "OLD": date(1994, 1, 1)})  # fmt: skip
    p = _primary(u, sc)
    assert p[(F1, "SBC")] and p[(F1, "T")]


def test_other_cik_first_seen_later_is_no_evidence():
    # A tracking stock with no record for years, then a related filer's CIK (R): before R's
    # window it is unknown and joins the line that carries the latest CIK.
    u = _u([(F1, "FWONA", "L", 1), (F1, "FWONK", "L", 2)])
    sc = _sc([("FWONA", "L", date(2014, 1, 31), date(2023, 12, 29)),
              ("FWONK", "R", date(2022, 8, 31), date(2023, 12, 29)),
              ("FWONK", "L", None, None)],
             since={"L": date(2012, 10, 19), "R": date(1994, 1, 21)})  # fmt: skip
    p = _primary(u, sc)
    assert p[(F1, "FWONA")] and not p[(F1, "FWONK")]


def test_window_before_its_cik_existed_is_ignored():
    # A record gives LINTA a CIK (E) that first filed in 2016: from then on it counts.
    u = _u([(F1, "LINTA", "Q", 1), (F1, "LVNTA", "Q", 2), (F3, "LINTA", "Q", 1),
            (F3, "LVNTA", "Q", 2)])  # fmt: skip
    sc = _sc([("LINTA", "E", date(2006, 5, 31), date(2018, 3, 29)),
              ("LINTA", "Q", date(2018, 4, 30), date(2023, 12, 29)),
              ("LVNTA", "Q", date(2012, 8, 31), date(2018, 2, 28))],
             since={"E": date(2016, 3, 24), "Q": date(2006, 3, 15)})  # fmt: skip
    p = _primary(u, sc)
    assert not p[(F1, "LVNTA")]  # 2015: one company
    assert p[(F3, "LVNTA")]  # 2016: E counts (hence CIK_REJECTS drops such pairs)


def test_master_without_records_and_lines_without_cik():
    # MOLX carries M; MOLXA's only row is M with no dates (never in a monthly record).
    u = _u([(F1, "MOLX", "M", 1), (F1, "MOLXA", "M", 2), (F1, "N1", None, 3),
            (F1, "N2", None, 4)])  # fmt: skip
    sc = _sc([("MOLX", "M", date(2004, 1, 30), date(2013, 11, 29)),
              ("MOLXA", "M", None, None)])  # fmt: skip
    p = _primary(u, sc)
    assert p[(F1, "MOLX")] and not p[(F1, "MOLXA")]
    assert p[(F1, "N1")] and p[(F1, "N2")]  # no CIK: each its own company, as before
    out = panel.company_keys(u, sc)
    assert out.height == u.height and out.filter(pl.col("cik").is_null())["company"].is_null().all()


def test_gap_carries_the_last_cik_forward():
    # Between two windows the line keeps the CIK last seen, not the next one.
    u = _u([(F2, "A", "M", 1), (F2, "B", "M", 2)])
    sc = _sc([("A", "OLD", date(2010, 1, 29), date(2015, 6, 30)),
              ("A", "M", date(2016, 6, 30), date(2023, 12, 29)),
              ("B", "M", date(2010, 1, 29), date(2023, 12, 29))])  # fmt: skip
    p = _primary(u, sc)
    assert p[(F2, "A")] and p[(F2, "B")]


def test_first_filing_reads_extra_pages():
    doc = {"filings": {"recent": {"filingDate": ["2020-01-02", "2012-05-01"]},
                       "files": [{"filingFrom": "2001-03-04"}, {"filingFrom": "2005-01-01"}]}}  # fmt: skip
    assert ciks.first_filing(doc) == date(2001, 3, 4)
    assert ciks.first_filing({"filings": {"recent": {"filingDate": ["2016-03-24"]}}}) == date(
        2016, 3, 24
    )
    assert ciks.first_filing({}) is None


def test_panel_load_splits_merger_partners(monkeypatch):
    """``panel.load`` marks both lines primary while they are two companies."""
    from veyra import universe
    from veyra.clean import delistings, identity, prices

    days = [date(2008, 1, 2), date(2008, 1, 3), date(2008, 2, 1), date(2008, 2, 4)]
    monkeypatch.setattr(identity, "load_calendar",
                        lambda: pl.DataFrame({"date": days}).with_row_index("di"))  # fmt: skip
    u = pl.DataFrame({
        "formation_date": [date(2007, 12, 31)] * 2 + [date(2008, 1, 31)] * 2,
        "effective_start": [date(2008, 1, 2)] * 2 + [date(2008, 2, 1)] * 2,
        "effective_end": [date(2008, 1, 31)] * 2 + [date(2008, 2, 29)] * 2,
        "security_id": ["A", "B"] * 2, "member": [True] * 4, "rank": [1, 2] * 2,
        "cik": ["M"] * 4, "sic_code": ["2834"] * 4,
    })  # fmt: skip
    monkeypatch.setattr(universe, "load", lambda size=None: u)
    daily = pl.DataFrame({
        "date": [d for d in days for _ in range(2)],
        "security_id": ["A", "B"] * 4,
        "formation_date": [date(2007, 12, 31)] * 4 + [date(2008, 1, 31)] * 4,
    })  # fmt: skip
    monkeypatch.setattr(universe, "daily", lambda size=None: daily)
    rows = [
        {"security_id": s, "date": d, "close_clean": 10.0, "open": 10.0, "vwap": 10.0,
         "split_factor": 1.0, "dividend": 0.0, "ret": 0.0, "tr_index": 1.0,
         "dollar_volume": 1e6, "ret_suspect": False, "high": 10.0, "low": 10.0,
         "volume": 1e5, "transactions": 10, "identity_break": False}
        for s in ("A", "B") for d in days
    ]  # fmt: skip
    monkeypatch.setattr(prices, "scan_research", lambda: pl.DataFrame(rows).lazy())
    monkeypatch.setattr(
        panel, "_session_vwap",
        lambda *a, **k: pl.DataFrame(
            schema={"security_id": pl.String, "date": pl.Date, "_rth_vwap": pl.Float64}
        ).lazy(),
    )  # fmt: skip
    monkeypatch.setattr(delistings, "load", lambda: None)
    # B was its own issuer (C) to January 2008, then took A's CIK M in a merger
    sc = _sc([("A", "M", date(2004, 1, 30), date(2023, 12, 29)),
              ("B", "C", date(2004, 1, 30), date(2008, 1, 15)),
              ("B", "M", date(2008, 1, 31), date(2023, 12, 29))])  # fmt: skip
    monkeypatch.setattr(panel, "security_ciks", lambda: sc)
    p = panel.load(end=date(2008, 2, 4), size=2000, start=date(2008, 1, 2))
    assert p.ids == ["A", "B"]
    np.testing.assert_array_equal(p.primary[:, 0], [True] * 4)
    np.testing.assert_array_equal(p.primary[:, 1], [True, True, False, False])
    monkeypatch.setattr(panel, "security_ciks", lambda: None)
    q = panel.load(end=date(2008, 2, 4), size=2000, start=date(2008, 1, 2))
    assert not q.primary[:, 1].any()
