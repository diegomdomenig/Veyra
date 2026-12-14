from datetime import date, datetime

import numpy as np
import polars as pl

from veyra.research.intraday.alphas import news as N

CAL = np.array(["2016-01-04", "2016-01-05", "2016-01-06"], dtype="datetime64[D]")
EARLY = np.array([False, True, False])


def _place(stamps):
    day = np.array([s.date() for s in stamps], dtype="datetime64[D]")
    mod = np.array([s.hour * 60 + s.minute for s in stamps])
    return N.place(day, mod, CAL, EARLY)


def test_place_sessions_and_buckets():
    di, k = _place([
        datetime(2016, 1, 3, 12, 0),  # Sunday -> before Monday's open
        datetime(2016, 1, 4, 9, 29),  # pre-open
        datetime(2016, 1, 4, 9, 30),  # bucket 0
        datetime(2016, 1, 4, 15, 59),  # bucket 77
        datetime(2016, 1, 4, 16, 0),  # after the close -> next session, pre-open
        datetime(2016, 1, 5, 12, 59),  # early close: bucket 41
        datetime(2016, 1, 5, 13, 0),  # after the early close -> next session
        datetime(2016, 1, 6, 16, 30),  # after the last session -> out of range
    ])  # fmt: skip
    assert di.tolist() == [0, 0, 0, 0, 1, 1, 2, 3]
    assert k.tolist() == [-1, -1, 0, 77, -1, 41, -1, -1]


def _arts(rows):
    return pl.DataFrame(
        rows, schema=["id", "security_id", "ny", "n_tickers", "body_len", "title_len",
                      "teaser_len", "cats", "gap_days"], orient="row",
    ).with_columns(pl.col("n_tickers").cast(pl.Int16), pl.col("cats").cast(pl.Int16))  # fmt: skip


def test_news_event_table_grouping_and_latency():
    a = _arts([
        (1, "A", datetime(2016, 1, 4, 8, 0), 1, 100, 40, 80, N.BIT["earnings"], 3.0),
        (2, "A", datetime(2016, 1, 4, 9, 31), 1, 0, 40, 0, 0, 0.1),  # bucket 0 -> open event
        (3, "A", datetime(2016, 1, 4, 11, 2), 2, 0, 40, 0, N.BIT["reactive"], 0.1),  # k 18
        (4, "B", datetime(2016, 1, 4, 15, 58), 1, 10, 40, 0, N.BIT["ma"], 9.0),  # last bucket
        (5, "C", datetime(2016, 1, 4, 10, 0), 1, 10, 40, 0, 0, 1.0),  # not in ids
    ])  # fmt: skip
    ev = N.news_event_table(a, CAL, EARLY, ["A", "B"], open_bucket=1, latency=1).sort(
        "security_id", "session", "dec_bucket"
    )
    assert ev.height == 3
    r0 = ev.row(0, named=True)
    assert (r0["security_id"], r0["session"], r0["dec_bucket"], r0["kind"]) == (
        "A",
        date(2016, 1, 4),
        1,
        "open",
    )
    assert r0["art_ids"] == [1, 2] and r0["n_art"] == 2 and r0["source"]
    assert r0["first_bucket"] == -1 and r0["gap_days"] == 3.0
    assert r0["tokens"] == (40 + 80 + 40) / 4
    r1 = ev.row(1, named=True)
    assert (r1["dec_bucket"], r1["kind"], r1["art_ids"], r1["source"]) == (
        19,
        "intraday",
        [3],
        False,
    )
    r2 = ev.row(2, named=True)  # last bucket: tradable only at the next session's open
    assert (r2["security_id"], r2["session"], r2["dec_bucket"], r2["kind"]) == (
        "B",
        date(2016, 1, 5),
        1,
        "open",
    )


def test_cat_of_priority():
    assert N.cat_of(N.BIT["reactive"] | N.BIT["earnings"]) == "earnings"
    assert N.cat_of(0) == "other"
    df = pl.DataFrame({"channels": [["movers", "news"], ["m&a"], None]})
    got = df.select(N._cats_expr(pl.col("channels")).alias("c"))["c"].to_list()
    assert got == [N.BIT["reactive"], N.BIT["ma"], 0]


def test_headline_signs():
    h = N.headline_signs
    assert h("Acme Reports Q3 EPS $0.50 vs $0.45 Est., Sales $1.2B vs $1.3B Est.") == {
        "eps": 1,
        "rev": -1,
    }
    got = h("Acme Reports Q3 EPS $(0.40) vs $(0.35) Est; Sees Q4 Sales $31.0M-31.50M vs "
            "$36.70M Est")  # fmt: skip
    assert got == {"eps": -1, "guide": -1}
    assert h("Acme Sees FY EPS $1.40-1.50 vs $1.45 Est") == {"guide": 0}
    assert h("Acme Raises FY Outlook") == {"raise": 1}
    assert h("Acme Names New CFO") == {}


def test_earnings_open_book_legs():
    o = pl.DataFrame({
        "security_id": ["A", "B", "C", "D", "E"],
        "session": [date(2016, 1, 4)] * 5,
        "timing": ["bmo", "amc", "bmo", None, "amc"],
        "zg": [10.0, -3.0, 3.0, 10.0, 6.0],
        "g": [0.05, -0.02, 0.02, 0.05, 0.03],
        "g_on": [0.04, -0.03, 0.01, 0.04, 0.03],  # B reverses after the open, C does not
        "vs_open": [8.0, 2.0, 2.0, 9.0, 9.0],
    })  # fmt: skip
    ev = N.earnings_open_book(o).sort("security_id")
    assert ev["security_id"].to_list() == ["A", "B"]
    assert ev["side"].to_list() == [1, 1] and ev["leg"].to_list() == ["big", "small_rev"]
    assert ev["dec_bucket"].to_list() == [1, 1]
