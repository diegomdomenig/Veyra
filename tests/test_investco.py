import gzip
import json
from datetime import date

import polars as pl

from veyra.sec import investco as I


def _ev(rows):
    return pl.DataFrame(rows, schema=I.EVENT_SCHEMA, orient="row")


def _asof(rows):
    return pl.DataFrame(rows, schema={"cik": pl.String, "formation_date": pl.Date}, orient="row")


def test_classify():
    assert I.classify("10-K", "814-00663") == "bdc"
    assert I.classify("10-Q", "811-05000") == "bdc"
    assert I.classify("10-Q", "001-37747") == "operating"
    assert I.classify("10-Q", "333-12345") is None  # Securities Act number: says nothing
    assert I.classify("10-K", "") is None
    assert I.classify("N-54A", "") == "bdc"
    assert I.classify("N-54C", "814-1") == "out"
    assert I.classify("N-CSR", "811-1") == "fund"
    assert I.classify("8-K", "814-1") is None


def test_states_point_in_time():
    ev = _ev(
        [
            # BDC whose early pages are not cached: first event is a BDC filing, no operating
            # report before it, so it is a BDC from the start
            ("A", date(2013, 5, 1), "bdc"),
            # operating company that elected BDC status, then withdrew and went operating
            ("R", date(1996, 5, 1), "operating"),
            ("R", date(1998, 9, 17), "bdc"),
            ("R", date(2014, 7, 23), "out"),
            ("R", date(2015, 3, 1), "operating"),
            # BDC that withdrew and became a registered closed-end fund
            ("T", date(2004, 3, 1), "bdc"),
            ("T", date(2017, 3, 30), "out"),
            ("T", date(2017, 8, 29), "fund"),
            # operating company that became a registered fund (Altaba)
            ("Y", date(2016, 5, 1), "operating"),
            ("Y", date(2017, 8, 1), "fund"),
        ]
    )
    asof = _asof(
        [
            ("A", date(2006, 9, 29)),
            ("R", date(1997, 1, 31)),
            ("R", date(2010, 1, 29)),
            ("R", date(2014, 7, 23)),  # the withdrawal day itself: still a BDC
            ("R", date(2014, 7, 31)),
            ("T", date(2017, 4, 28)),
            ("T", date(2017, 9, 29)),
            ("Y", date(2017, 6, 30)),
            ("Y", date(2017, 8, 31)),
            ("Z", date(2017, 8, 31)),  # no events
        ]
    )
    got = I.states(ev, asof)
    assert got.columns == ["cik", "formation_date", "investco"]
    assert got["investco"].to_list() == [
        "bdc", None, "bdc", "bdc", None, None, "fund", None, "fund", None,
    ]  # fmt: skip


def test_states_same_day_election_beats_withdrawal():
    ev = _ev([("C", date(2010, 1, 5), "out"), ("C", date(2010, 1, 5), "bdc")])
    got = I.states(ev, _asof([("C", date(2010, 1, 29))]))
    assert got["investco"].to_list() == ["bdc"]


def test_submission_events_reads_extra_pages(tmp_path):
    main = {
        "filings": {
            "recent": {
                "form": ["10-Q", "8-K", "N-54C"],
                "filingDate": ["2015-05-01", "2015-05-02", "2014-07-23"],
                "fileNumber": ["000-1", "814-9", "814-9"],
            },
            "files": [{"name": "CIK0000000001-submissions-001.json"}],
        }
    }
    extra = {"form": ["10-K"], "filingDate": ["2002-03-01"], "fileNumber": ["814-9"]}
    with gzip.open(tmp_path / "CIK0000000001.json.gz", "wt") as f:
        json.dump(main, f)
    with gzip.open(tmp_path / "CIK0000000001-submissions-001.json.gz", "wt") as f:
        json.dump(extra, f)
    got = I.submission_events(["0000000001", "0000000002"], tmp_path).sort("filed")
    assert got.rows() == [
        ("0000000001", date(2002, 3, 1), "bdc"),
        ("0000000001", date(2014, 7, 23), "out"),
        ("0000000001", date(2015, 5, 1), "operating"),
    ]


def test_sic_asof_uses_filings_before_the_date():
    sic = pl.DataFrame(
        {
            "cik": ["A", "A"],
            "filed": [date(2012, 2, 1), date(2014, 2, 28)],
            "edgar_sic": ["6798", "6500"],
        }
    )
    asof = _asof([("A", date(2011, 12, 30)), ("A", date(2014, 2, 28)), ("A", date(2014, 3, 31))])
    assert I.sic_asof(sic, asof)["edgar_sic"].to_list() == [None, "6798", "6500"]
