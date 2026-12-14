"""Extended point-in-time fundamentals: tag fallbacks, quarter derivation, availability,
restatements and the table's schema."""

from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest

from veyra.sec import fundamentals as F
from veyra.sec import fundamentals_ext as X

CIK = "0000000042"


def _fact(start, end, val, filed, form="10-Q", accn="a"):
    f = {"end": end, "val": val, "filed": filed, "form": form, "accn": accn}
    if start:
        f["start"] = start
    return f


def _usd(*fs):
    return {"units": {"USD": list(fs)}}


def _doc() -> dict:
    return {
        "facts": {
            "us-gaap": {
                # stock compensation: cash-flow statement, year-to-date only
                "ShareBasedCompensation": _usd(
                    _fact("2015-01-01", "2015-03-31", 10, "2015-05-01"),
                    _fact("2015-01-01", "2015-06-30", 25, "2015-08-03"),
                    _fact("2015-01-01", "2015-09-30", 45, "2015-11-02"),
                    _fact("2015-01-01", "2015-12-31", 70, "2016-02-20", "10-K"),
                ),
                # tax expense: 3-month quarters, the FY only in the 10-K
                "IncomeTaxExpenseBenefit": _usd(
                    _fact("2015-01-01", "2015-03-31", 5, "2015-05-01"),
                    _fact("2015-04-01", "2015-06-30", 6, "2015-08-03"),
                    _fact("2015-07-01", "2015-09-30", 7, "2015-11-02"),
                    _fact("2015-01-01", "2015-12-31", 30, "2016-02-20", "10-K"),
                    # restated a year later in the next 10-K's comparative column
                    _fact("2015-01-01", "2015-12-31", 33, "2017-02-20", "10-K"),
                    # an amendment of Q1 later on: must not replace the original
                    _fact("2015-01-01", "2015-03-31", 4, "2015-06-15", "10-Q/A"),
                    # earnings release exhibit: not a periodic filing
                    _fact("2015-01-01", "2015-03-31", 99, "2015-04-20", "8-K"),
                ),
                # deferred revenue: the pre-ASC 606 tag, then contract liabilities from 2018,
                # which reach 2017 only as a comparative in a later filing
                "DeferredRevenueCurrent": _usd(
                    _fact(None, "2017-09-30", 200, "2017-11-01"),
                    _fact(None, "2017-12-31", 210, "2018-02-20", "10-K"),
                ),
                "ContractWithCustomerLiabilityCurrent": _usd(
                    _fact(None, "2017-12-31", 190, "2019-02-20", "10-K"),
                    _fact(None, "2018-03-31", 220, "2018-05-01"),
                    # both tags in one filing for one date: the preferred tag wins
                    _fact(None, "2018-06-30", 230, "2018-08-01"),
                ),
                "DeferredRevenueAndCreditsCurrent": _usd(
                    _fact(None, "2018-06-30", 999, "2018-08-01"),
                ),
                # payables: preferred tag absent for one period, the fallback fills it
                "AccountsPayableCurrent": _usd(_fact(None, "2015-03-31", 50, "2015-05-01")),
                "AccountsPayableTradeCurrent": _usd(
                    _fact(None, "2015-06-30", 55, "2015-08-03"),
                ),
                # remaining authorisation: once as a duration, once as an instant
                "StockRepurchaseProgramRemainingAuthorizedRepurchaseAmount": _usd(
                    _fact("2014-01-01", "2015-03-31", 500, "2015-05-01"),
                ),
                "StockRepurchaseProgramRemainingAuthorizedRepurchaseAmount1": _usd(
                    _fact(None, "2015-06-30", 400, "2015-08-03"),
                ),
                # a tag nobody asked for
                "Assets": _usd(_fact(None, "2015-12-31", 1000, "2016-02-20", "10-K")),
            },
        }
    }


@pytest.fixture
def facts() -> pl.DataFrame:
    return F.to_frame(X.parse_document(_doc(), CIK))


@pytest.fixture
def fund(facts) -> pl.DataFrame:
    return X.build(facts, write=False)


def _get(fund, item, end):
    r = fund.filter((pl.col("item") == item) & (pl.col("end") == date.fromisoformat(end)))
    assert r.height == 1, (item, end, r)
    return r.row(0, named=True)


def test_extract_keeps_every_vintage_of_periodic_filings_only(facts):
    assert set(facts["form"]) <= F.FORMS
    assert "Assets" not in facts["tag"].to_list()
    tax_fy = facts.filter((pl.col("item") == "tax_expense") & (pl.col("end") == date(2015, 12, 31)))
    assert sorted(tax_fy["val"].to_list()) == [30, 33]  # original and restatement both kept


def test_tag_fallbacks(fund):
    # the first filed value of a period wins, whichever tag carried it: the old tag's 2017
    # value is not replaced by the new tag's comparative filed a year later
    assert _get(fund, "deferred_rev_cur", "2017-12-31")["value"] == 210
    assert _get(fund, "deferred_rev_cur", "2018-03-31")["value"] == 220
    # same filing, same date: tag order decides
    assert _get(fund, "deferred_rev_cur", "2018-06-30")["value"] == 230
    # a period with only the fallback tag
    assert _get(fund, "payables", "2015-03-31")["value"] == 50
    assert _get(fund, "payables", "2015-06-30")["value"] == 55


def test_ytd_flows_become_quarters_and_ttm(fund):
    q = [_get(fund, "sbc_q", e) for e in ("2015-03-31", "2015-06-30", "2015-09-30", "2015-12-31")]
    assert [r["value"] for r in q] == [10, 15, 20, 25]
    # a difference is known once both parts are
    assert [r["filed"] for r in q] == [date(2015, 5, 1), date(2015, 8, 3), date(2015, 11, 2),
                                       date(2016, 2, 20)]  # fmt: skip
    assert _get(fund, "sbc_ttm", "2015-12-31")["value"] == 70


def test_q4_is_the_annual_figure_minus_three_quarters(fund):
    q4 = _get(fund, "tax_expense_q", "2015-12-31")
    assert q4["value"] == 30 - (5 + 6 + 7) == 12
    assert q4["filed"] == date(2016, 2, 20)


def test_restatements_and_amendments_do_not_replace_first_reported(fund):
    assert _get(fund, "tax_expense_q", "2015-03-31")["value"] == 5  # not the 10-Q/A's 4
    t = _get(fund, "tax_expense_ttm", "2015-12-31")
    assert t["value"] == 30 and t["filed"] == date(2016, 2, 20)  # not the 2017 restatement
    # one observation per item and period: no later vintage can be picked up downstream
    assert not fund.select("cik", "item", "end").is_duplicated().any()


def test_point_items_are_dated_at_their_end_whatever_the_tag_shape(fund):
    assert _get(fund, "buyback_auth_left", "2015-03-31")["value"] == 500
    assert _get(fund, "buyback_auth_left", "2015-06-30")["value"] == 400


def test_never_visible_before_filing(fund, facts):
    assert (fund["avail"] > fund["filed"]).all()
    assert (fund["avail"] == fund["filed"] + timedelta(days=1)).all()
    # a derived quarter is dated no earlier than the first filing of either year-to-date part
    first = dict(
        facts.filter(pl.col("item") == "sbc").group_by("end").agg(pl.col("filed").min()).rows()
    )
    ends = sorted(first)
    for r in fund.filter(pl.col("item") == "sbc_q").iter_rows(named=True):
        i = ends.index(r["end"])
        assert r["filed"] >= max(first[e] for e in ends[max(i - 1, 0) : i + 1])
    # on a panel: nothing before the session after filing, the value from then on
    dates = np.array(["2016-02-19", "2016-02-20", "2016-02-22"], dtype="datetime64[D]")
    v, since = F.asof(fund, "tax_expense_ttm", dates, ["42"])
    assert np.isnan(v[0, 0]) and np.isnan(v[1, 0])  # filed 2016-02-20: not yet that day
    assert v[2, 0] == 30 and since[2, 0] == 2


def test_schema_and_item_names(fund):
    assert dict(fund.schema) == X.OUT_SCHEMA
    assert set(fund["item"]) <= set(X.output_items())
    empty = X.build_frame(F.to_frame([]))
    assert empty.is_empty() and dict(empty.schema) == X.OUT_SCHEMA
    # the table plugs into the existing panel helpers: same columns as fundamentals.parquet
    assert list(fund.columns) == ["cik", "item", "end", "value", "filed", "avail"]


def test_item_definitions():
    names = [n for ns in X.THEMES.values() for n in ns]
    assert sorted(names) == sorted(X.ITEMS)  # every item documented once
    for name, (kind, tags) in X.ITEMS.items():
        assert kind in X.KINDS, name
        assert len({t for _, t, _ in tags}) == len(tags), name
        assert name not in F.ITEMS, f"{name} already in fundamentals.parquet"
    # no tag is claimed by two items (a value would be counted twice)
    used = [(tax, t) for _, tags in X.ITEMS.values() for tax, t, _ in tags]
    assert len(used) == len(set(used))
    out = X.output_items()
    assert "sbc_q" in out and "sbc_ttm" in out and "goodwill" in out and "goodwill_q" not in out
