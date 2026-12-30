"""Point-in-time fundamentals: first-reported values, quarter derivation, availability."""

from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest

from veyra.research.panel import Panel
from veyra.sec import fundamentals as F

CIK = "0000000042"


def _fact(start, end, val, filed, form="10-Q", accn="a"):
    f = {"end": end, "val": val, "filed": filed, "form": form, "accn": accn}
    if start:
        f["start"] = start
    return f


def _doc() -> dict:
    usd = lambda *fs: {"units": {"USD": list(fs)}}  # noqa: E731
    return {
        "facts": {
            "us-gaap": {
                # income statement: quarters reported directly; FY in the 10-K
                "Revenues": usd(
                    _fact("2015-01-01", "2015-03-31", 100, "2015-05-01"),
                    _fact("2015-04-01", "2015-06-30", 110, "2015-08-01"),
                    _fact("2015-07-01", "2015-09-30", 120, "2015-11-02"),
                    _fact("2015-01-01", "2015-12-31", 460, "2016-02-20", "10-K"),
                    # restated a year later in a comparative column: must not replace
                    _fact("2015-01-01", "2015-03-31", 90, "2016-05-01"),
                    _fact("2015-01-01", "2015-03-31", 1, "2015-04-01", form="8-K"),
                ),
                # cash flows: year-to-date only
                "NetCashProvidedByUsedInOperatingActivities": usd(
                    _fact("2015-01-01", "2015-03-31", 10, "2015-05-01"),
                    _fact("2015-01-01", "2015-06-30", 25, "2015-08-01"),
                    _fact("2015-01-01", "2015-09-30", 45, "2015-11-02"),
                    _fact("2015-01-01", "2015-12-31", 70, "2016-02-20", "10-K"),
                ),
                "Assets": usd(_fact(None, "2015-12-31", 1000, "2016-02-20", "10-K")),
            },
            "dei": {
                "EntityCommonStockSharesOutstanding": {
                    "units": {"shares": [_fact(None, "2016-02-15", 50, "2016-02-20", "10-K")]}
                }
            },
        }
    }


@pytest.fixture
def fund() -> pl.DataFrame:
    facts = F.to_frame(F.parse_document(_doc(), CIK))
    assert "8-K" not in facts["form"].to_list()
    return F.build(facts, write=False)


def _get(fund, item, end):
    r = fund.filter((pl.col("item") == item) & (pl.col("end") == date.fromisoformat(end)))
    assert r.height == 1, (item, end, r)
    return r.row(0, named=True)


def test_first_reported_values_and_quarter_derivation(fund):
    assert _get(fund, "revenue_q", "2015-03-31")["value"] == 100  # not the restated 90
    q4 = _get(fund, "revenue_q", "2015-12-31")
    assert q4["value"] == 460 - (100 + 110 + 120) == 130  # FY minus nine months
    assert q4["filed"] == date(2016, 2, 20)
    assert [_get(fund, "cfo_q", e)["value"] for e in
            ("2015-03-31", "2015-06-30", "2015-09-30", "2015-12-31")] == [10, 15, 20, 25]  # fmt: skip
    t = _get(fund, "revenue_ttm", "2015-12-31")
    assert t["value"] == 460 and t["avail"] == date(2016, 2, 21)
    assert _get(fund, "assets", "2015-12-31")["value"] == 1000


def test_gross_profit_from_revenue_minus_cost_where_not_tagged():
    q = pl.DataFrame(
        {"cik": [CIK] * 5, "item": ["revenue", "cogs", "revenue", "cogs", "gross_profit"],
         "end": [date(2015, 3, 31)] * 2 + [date(2015, 6, 30)] * 3,
         "value": [100.0, 60.0, 110.0, 70.0, 45.0],
         "filed": [date(2015, 5, 1), date(2015, 5, 3)] + [date(2015, 8, 1)] * 3}
    )  # fmt: skip
    gp = F.gross_profit_fallback(q).filter(pl.col("item") == "gross_profit").sort("end")
    assert gp["value"].to_list() == [40.0, 45.0]  # derived; the tagged value is kept
    assert gp["filed"][0] == date(2015, 5, 3)  # known once both parts are


def test_gross_profit_tagged_later_does_not_replace_the_computed_one():
    """The comparative a year later tags the quarter: until then only the parts were known."""
    q = pl.DataFrame(
        {"cik": [CIK] * 3, "item": ["revenue", "cogs", "gross_profit"], "end": [date(2016, 3, 31)] * 3,
         "value": [110.0, 70.0, 45.0],
         "filed": [date(2016, 5, 5), date(2016, 5, 5), date(2017, 2, 22)]}
    )  # fmt: skip
    gp = F.gross_profit_fallback(q).filter(pl.col("item") == "gross_profit")
    assert gp.select("value", "filed").rows() == [(40.0, date(2016, 5, 5))]


def _company(late: bool) -> pl.DataFrame:
    """Facts of six years of quarters; ``late`` adds what filings of 2016 say of older ones."""
    ends = [
        date(y, m, d) for y in range(2010, 2016) for m, d in ((3, 31), (6, 30), (9, 30), (12, 31))
    ]
    rows = []

    def add(tag, start, end, val, filed, form="10-Q"):
        rows.append(_fact(str(start), str(end), val, str(filed), form) | {"tag": tag})

    for i, e in enumerate(ends):
        start, filed = date(e.year, e.month - 2, 1), e + timedelta(days=40)
        for tag, v in (("Revenues", 100 + 7 * (i % 5)), ("CostOfRevenue", 60 + i % 3),
                       ("EarningsPerShareDiluted", 1 + 0.1 * (i % 7)),
                       ("WeightedAverageNumberOfSharesOutstandingBasic", 50 + i)):  # fmt: skip
            if e.month < 12 or tag.startswith("W"):  # the fourth quarter only inside the year
                year = e.month == 12
                add(tag, date(e.year, 1, 1) if year else start, e, v, filed)
            else:
                add(tag, date(e.year, 1, 1), e, 4 * v, filed, "10-K")
        if late:
            f16 = date(2016, 2, 20)
            add("GrossProfit", start, e, 1.0, f16)
            add("WeightedAverageNumberOfSharesOutstandingBasic", start, e, 1.0, f16)
            if e.month == 9:  # the same quarter, its end typed a day off
                add("Revenues", start, e - timedelta(days=1), 1.0, f16)
                add("EarningsPerShareDiluted", start, e - timedelta(days=1), 1.0, f16)
    tags: dict = {}
    for r in rows:
        tags.setdefault(r.pop("tag"), []).append(r)
    unit = lambda t: "shares" if t.startswith("W") else "USD/shares" if t.startswith("E") else "USD"  # noqa: E731
    doc = {"facts": {"us-gaap": {t: {"units": {unit(t): v}} for t, v in tags.items()}}}
    return F.to_frame(F.parse_document(doc, CIK))


def test_a_later_filing_changes_nothing_known_before_it():
    cut = date(2016, 1, 31)
    ann = pl.DataFrame({"cik": [CIK], "known": [date(2015, 4, 25)]})
    before, full = (
        F.build(_company(late), write=False, announcements=ann) for late in (False, True)
    )
    before, full = (d.filter(pl.col("filed") <= cut) for d in (before, full))
    assert set(before["item"]) >= {"gross_profit_q", "gross_profit_ttm", "revenue_ttm", "eps_sue",
                                   "revenue_sue", "shares_wavg"}  # fmt: skip
    assert before.equals(full)


def _panel(dates: list[str], split_at: int | None = None, dv: float = 5.0) -> Panel:
    d = np.array(dates, dtype="datetime64[D]")
    T, N = len(d), 1
    split = np.ones((T, N), np.float32)
    if split_at is not None:
        split[split_at] = 2.0
    close = np.full((T, N), 10.0, np.float32)
    z = np.zeros((T, N))
    return Panel(
        dates=d, ids=["S"], ret=z, logp=z, dv=np.full((T, N), dv), suspect=z.astype(bool),
        member=np.ones((T, N), bool), primary=np.ones((T, N), bool),
        sic2=np.zeros((T, N), np.int16), cik=["42"], formation=np.zeros(T, bool),
        close=close, split=split,
    )  # fmt: skip


def test_values_appear_the_session_after_filing_and_go_stale(fund):
    p = _panel(["2016-02-19", "2016-02-22", "2016-11-01", "2017-06-01"])
    v, since = F.asof(fund, "revenue_ttm", p.dates, p.cik)
    # 2015-09-30 TTM is not complete (no 2014 quarters), so before the 10-K nothing is known
    assert np.isnan(v[0, 0])
    assert v[1, 0] == 460 and since[1, 0] == 1  # filed Friday 2016-02-20 -> Monday
    assert v[2, 0] == 460
    assert np.isnan(v[3, 0])  # period ended more than 500 days earlier


def test_late_report_of_an_old_period_does_not_replace_a_newer_one():
    obs = pl.DataFrame(
        {"cik": [CIK] * 2, "item": ["x"] * 2, "end": [date(2016, 3, 31), date(2015, 12, 31)],
         "value": [2.0, 1.0], "filed": [date(2016, 5, 1), date(2016, 6, 1)]}
    ).with_columns((pl.col("filed") + pl.duration(days=1)).alias("avail"))  # fmt: skip
    v, _ = F.asof(obs, "x", np.array(["2016-05-10", "2016-06-10"], dtype="datetime64[D]"), ["42"])
    assert v[:, 0].tolist() == [2.0, 2.0]


def test_a_period_ending_after_it_was_known_hides_nothing():
    """The 10-Q of the first quarter also carries its figure with an end typed a year late."""
    obs = pl.DataFrame(
        {"cik": [CIK] * 3, "item": ["x"] * 3,
         "end": [date(2016, 3, 31), date(2017, 3, 31), date(2016, 6, 30)],
         "value": [1.0, 99.0, 2.0],
         "avail": [date(2016, 5, 2), date(2016, 5, 2), date(2016, 8, 2)]}
    )  # fmt: skip
    dates = np.array(["2016-05-02", "2016-09-01"], dtype="datetime64[D]")
    assert F.asof(obs, "x", dates, ["42"])[0][:, 0].tolist() == [1.0, 2.0]
    # an event dated by the session it is known from is not a mistyped period
    event = obs.with_columns(pl.col("avail").alias("end"))
    assert F.asof(event, "x", dates, ["42"])[1][:, 0].tolist() == [0, 1]


def test_a_mistyped_period_end_does_not_stand_in_for_the_true_quarter():
    doc = _doc()
    gaap = doc["facts"]["us-gaap"]
    # the second quarter's 10-Q dates its figures one quarter late
    gaap["Revenues"]["units"]["USD"].append(_fact("2015-07-01", "2015-09-30", 110, "2015-08-01"))
    gaap["Assets"]["units"]["USD"].append(_fact(None, "2015-12-31", 900, "2015-08-01"))
    fund = F.build(F.to_frame(F.parse_document(doc, CIK)), write=False)
    q = _get(fund, "revenue_q", "2015-09-30")
    assert q["value"] == 120 and q["filed"] == date(2015, 11, 2)
    assert _get(fund, "assets", "2015-12-31")["value"] == 1000
    assert _get(fund, "revenue_q", "2015-12-31")["value"] == 130  # the year less three quarters


def test_a_cover_count_dated_after_its_filing_is_kept_at_the_filing():
    doc = _doc()
    shares = doc["facts"]["dei"]["EntityCommonStockSharesOutstanding"]["units"]["shares"]
    shares.append(_fact(None, "2016-05-31", 60, "2016-05-02"))
    shares.append(_fact(None, "2016-05-31", 70, "2016-08-01"))  # the true count of that date
    fund = F.build(F.to_frame(F.parse_document(doc, CIK)), write=False)
    assert _get(fund, "shares_out", "2016-05-02")["value"] == 60
    assert _get(fund, "shares_out", "2016-05-31")["value"] == 70


def _rows(item, *rows):
    """Facts of one item: (end, val, filed, accn)."""
    return F.to_frame([
        {"cik": CIK, "item": item, "prio": 0, "tag": "t", "start": None, "end": end, "val": val,
         "form": "10-K", "accn": accn, "filed": filed}
        for end, val, filed, accn in rows
    ])  # fmt: skip


def test_debt_dated_at_the_year_it_falls_due_is_kept_at_the_filing():
    schedule = [(f"{y}-06-30", float(y), "2012-08-08", "a") for y in (2014, 2013, 2015)]
    due = [
        ("2011-06-30", 1.0, "2011-08-10", "z"),
        ("2011-06-30", 1.0, "2012-08-08", "a"),  # last year's figure beside the schedule
        *schedule,
    ]
    r = F.drop_dated_ahead(_rows("debt_due_1y", *due)).filter(pl.col("end") > date(2012, 1, 1))
    assert r.select("end", "val").rows() == [(date(2012, 8, 8), 2013.0)]  # the nearest year only
    # a filing that gives the item for its own period needs no other
    own = ("2012-06-30", 5.0, "2012-08-08", "a")
    r = F.drop_dated_ahead(_rows("debt_due_1y", *due, own)).filter(pl.col("end") > date(2012, 1, 1))
    assert r.select("end", "val").rows() == [(date(2012, 6, 30), 5.0)]


@pytest.mark.parametrize("item", ["cash", "shares_bs", "lease_commitments", "buyback_auth_left"])
def test_other_items_dated_ahead_are_dropped(item):
    assert F.drop_dated_ahead(_rows(item, ("2013-06-30", 5.0, "2012-08-08", "a"))).is_empty()


def test_market_cap_carries_shares_through_a_split(fund):
    p = _panel(["2016-02-22", "2016-03-01", "2016-03-02"], split_at=2)
    mc = F.line_market_cap(p, fund)
    assert mc[0, 0] == 50 * 10
    assert mc[2, 0] == 100 * 10  # 2:1 split: twice the shares at the (unchanged here) close


@pytest.mark.parametrize("wrong", ["shares_bs", "shares_wavg"])
def test_share_count_tagged_in_thousands_is_skipped(wrong):
    right = "shares_wavg" if wrong == "shares_bs" else "shares_out"
    obs = pl.DataFrame(
        {"cik": [CIK] * 2, "item": [wrong, right], "end": [date(2016, 3, 31)] * 2,
         "value": [5_000.0, 5_000_000.0], "filed": [date(2016, 5, 1)] * 2}
    ).with_columns((pl.col("filed") + pl.duration(days=1)).alias("avail"))  # fmt: skip
    p = _panel(["2016-05-10"], dv=250_000.0)  # 0.5% a day of the right figure, 500% of the wrong
    assert F.line_market_cap(p, obs)[0, 0] == 5_000_000 * 10


def test_company_market_cap_comes_from_a_credible_line():
    """Two classes of one company; shares are reported in A-class units. Priced at B the
    figure is 1000x too small (turnover implausible), so B gets the company value from A."""
    obs = pl.DataFrame(
        {"cik": [CIK], "item": ["shares_wavg"], "end": [date(2016, 3, 31)],
         "value": [1_000_000.0], "filed": [date(2016, 5, 1)]}
    ).with_columns((pl.col("filed") + pl.duration(days=1)).alias("avail"))  # fmt: skip
    d = np.array(["2016-05-10"], dtype="datetime64[D]")
    close = np.array([[150_000.0, 150.0]])
    dv = np.array([[1e8, 4e8]])  # A turns over 0.07%/day; B at its own price would be 267%
    p = Panel(
        dates=d, ids=["A", "B"], ret=np.zeros((1, 2)), logp=np.zeros((1, 2)), dv=dv,
        suspect=np.zeros((1, 2), bool), member=np.ones((1, 2), bool),
        primary=np.array([[False, True]]), sic2=np.zeros((1, 2), np.int16), cik=["42", "42"],
        formation=np.zeros(1, bool), close=close, split=np.ones((1, 2)),
    )  # fmt: skip
    line = F.line_market_cap(p, obs, [["42"], ["42"]])
    assert line[0, 0] == 1.5e11 and np.isnan(line[0, 1])
    assert F.market_cap(p, obs, [["42"], ["42"]])[0].tolist() == [1.5e11, 1.5e11]


@pytest.mark.parametrize(
    ("ours", "edgar", "same"),
    [
        (["DENTSPLY INTERNATIONAL INC"], ["DANAHER CORP /DE/"], False),
        (["L-3 COMMUNICATIONS HLDGS INC"], ["JETBLUE AIRWAYS CORP"], False),
        (["Fifth Third Bancorp"], ["COMERICA INC /NEW/"], False),
        (["CIGNA CORP"], ["Cigna Holding Co", "CIGNA CORP"], True),
        (["PG&E CORPORATION (HOLDING CO.)"], ["PG&E CORP"], True),
        (["M B N A CORP"], ["MBNA CORP"], True),
        (["AVAGO TECH LTD ORD SHS (SG)"], ["Broadcom Ltd", "Avago Technologies Ltd"], True),
        (["Bank of America Corporation"], ["BANK OF AMERICA CORP /DE/"], True),
        (["GEN ELEC CO"], ["GENERAL ELECTRIC CO"], True),
        (["M AND T BANK CORP"], ["M&T BANK CORP"], True),
        (["3M Company"], ["3M CO"], True),
        (["AMERICAN INTL GROUP INC COM STK NEW"], ["AMERICAN INTERNATIONAL GROUP INC"], True),
        (["American International Group, Inc."], ["AMERICAN INTERNATIONAL GROUP INC"], True),
        (["XL CAPITAL LTD CL-A"], ["XL CAPITAL LTD"], True),
        (["US BANCORP"], ["US BANCORP \\DE\\"], True),
        (["MONSTER WORLDWIDE INC"], ["MORGAN STANLEY"], False),
        (["MEREDITH CORP"], ["KOCH INDUSTRIES INC"], False),
        (["AMERICAN EXPRESS CO"], ["AMERICAN ELECTRIC POWER CO INC"], False),
        (["HEALTH MGMT ASSOC INC CL-A"], ["HEALTH MANAGEMENT ASSOCIATES, INC"], True),
        (["QUICKSILVER,INC."], ["QUIKSILVER INC"], True),
        (["QUICKSILVER RESOURCES INC"], ["QUIKSILVER INC"], False),
        (["ALMOST FAMILY INC"], ["AMERICAN EAGLE OUTFITTERS INC"], False),
    ],
)
def test_cik_names_must_match(ours, edgar, same):
    from veyra.sec.ciks import names_match

    assert names_match(ours, edgar) is same


def test_sue_is_the_seasonal_change_over_its_past_volatility():
    ends = pl.date_range(date(2013, 3, 31), date(2016, 3, 31), "1q", eager=True)
    ends = [e.replace(day=28) if e.month == 2 else e for e in ends]  # quarter ends
    ends = [date(e.year, e.month, 30 if e.month in (6, 9) else 31) for e in ends]
    vals = [1.0, 1.0, 1.0, 1.0, 1.1, 1.0, 1.2, 1.0, 1.2, 1.2, 1.2, 1.2, 2.0]
    q = pl.DataFrame(
        {"cik": CIK, "item": "eps", "end": ends, "value": vals,
         "filed": [e + timedelta(days=40) for e in ends]}
    )  # fmt: skip
    s = F.surprises(q).sort("end")
    d = np.array(vals[4:]) - np.array(vals[:-4])  # 0.1, 0, 0.2, 0, 0.1, 0.2, 0, 0.2, 0.8
    sd = np.std(d[-9:-1][-8:], ddof=1)
    assert s["item"][0] == "eps_sue"
    assert s["value"][-1] == pytest.approx(0.8 / sd)
    assert s["filed"][-1] == ends[-1] + timedelta(days=40)
    assert s.height == len(d) - 4  # needs 4 earlier changes


def test_predecessor_filings_count_only_while_it_was_the_securitys_cik():
    """The old entity goes on filing as another company after the ticker moves on."""
    old, new = "0000000001", "0000000002"
    obs = pl.DataFrame(
        {"cik": [old, new, old], "item": ["x"] * 3,
         "end": [date(2016, 6, 30), date(2016, 12, 31), date(2017, 3, 31)],
         "value": [1.0, 2.0, 99.0],
         "filed": [date(2016, 8, 1), date(2017, 2, 1), date(2017, 5, 1)]}
    ).with_columns((pl.col("filed") + pl.duration(days=1)).alias("avail"))  # fmt: skip
    dates = np.array(["2016-09-01", "2017-03-01", "2017-06-01"], dtype="datetime64[D]")
    bounds = [[(old, date(2004, 1, 1), date(2017, 3, 31)), (new, None, None)]]
    v, _ = F.asof(obs, "x", dates, bounds)
    assert v[:, 0].tolist() == [1.0, 2.0, 2.0]  # not the old entity's 99
    v, _ = F.asof(obs, "x", dates, [[old, new]])
    assert v[2, 0] == 99.0  # what an unbounded merge would have done


def test_announcement_counts_from_the_session_it_is_known_by():
    from datetime import datetime

    from veyra.sec import filings

    acc = pl.Series(
        [datetime(2016, 7, 26, 20, 30), datetime(2016, 7, 26, 11, 0),
         datetime(2016, 1, 26, 20, 15), datetime(2016, 7, 26, 19, 29)],
        dtype=pl.Datetime("us", "UTC"),
    )  # fmt: skip
    got = pl.select(filings.known_from(pl.lit(acc))).to_series().to_list()
    # 16:30 EDT -> next day; 07:00 EDT -> same day; 15:15 EST -> same day; 15:29 EDT -> same
    assert got == [date(2016, 7, 27), date(2016, 7, 26), date(2016, 1, 26), date(2016, 7, 26)]


def test_known_from_early_close_uses_1230():
    from datetime import datetime

    from veyra.sec import filings

    # 2019-11-29 (day after Thanksgiving) closes at 13:00: the decision is at 12:30 EST
    acc = pl.Series([datetime(2019, 11, 29, 17, 29), datetime(2019, 11, 29, 17, 30),
                     datetime(2019, 11, 29, 19, 0), datetime(2019, 11, 27, 20, 0)],
                    dtype=pl.Datetime("us", "UTC"))  # fmt: skip
    got = pl.select(filings.known_from(pl.lit(acc))).to_series().to_list()
    # 12:29 -> same day; 12:30 and 14:00 -> next day; 15:00 on a full day -> same day
    assert got == [date(2019, 11, 29), date(2019, 11, 30), date(2019, 11, 30), date(2019, 11, 27)]


def test_quarter_values_are_dated_by_the_earnings_release():
    df = pl.DataFrame(
        {"cik": [CIK] * 3, "item": ["eps_q", "eps_q", "assets"],
         "end": [date(2016, 3, 31), date(2016, 6, 30), date(2016, 6, 30)],
         "value": [1.0, 1.1, 50.0],
         "filed": [date(2016, 5, 5), date(2016, 8, 5), date(2016, 8, 5)]}
    ).with_columns((pl.col("filed") + pl.duration(days=1)).alias("avail"))  # fmt: skip
    ann = pl.DataFrame(
        {"cik": [CIK] * 3,
         "known": [date(2016, 4, 20), date(2016, 7, 8), date(2016, 7, 21)]}  # pre-announced
    )  # fmt: skip
    out = F.date_by_announcements(df, ann)
    eps = out.filter(pl.col("item") == "eps_q").sort("end")["avail"].to_list()
    assert eps == [date(2016, 4, 20), date(2016, 7, 21)]  # the latest release before the 10-Q
    assert _get(out, "assets", "2016-06-30")["avail"] == date(2016, 8, 6)  # balance sheet: 10-Q
    ev = out.filter(pl.col("item") == F.ANNOUNCEMENT_ITEM)
    assert ev["avail"].to_list() == ann["known"].to_list()
    assert ev["value"].n_unique() == 3


@pytest.mark.parametrize(
    ("end", "filed", "known", "used"),
    [
        # results of the year, released a day after the next quarter ended
        (date(2015, 3, 31), date(2015, 5, 15), date(2015, 4, 1), False),
        (date(2015, 3, 31), date(2015, 5, 15), date(2015, 4, 13), False),  # still with that 10-K
        (date(2015, 3, 31), date(2015, 5, 15), date(2015, 4, 25), True),
        (date(2015, 6, 30), date(2015, 8, 5), date(2015, 7, 8), False),  # a production update
        (date(2015, 6, 30), date(2015, 7, 14), date(2015, 7, 8), True),  # quick with its 10-Q too
        (date(2015, 6, 30), date(2015, 8, 20), date(2015, 7, 13), False),
        (date(2015, 6, 30), date(2015, 8, 5), date(2015, 7, 13), True),
        (date(2015, 6, 30), date(2015, 9, 30), date(2015, 7, 25), False),
    ],
)
def test_a_release_without_the_quarters_figures_does_not_date_them(end, filed, known, used):
    previous = (date(2014, 12, 31), date(2015, 4, 1)) if end.month == 3 else (
        date(2015, 3, 31), date(2015, 5, 15))  # fmt: skip
    df = pl.DataFrame(
        {"cik": [CIK] * 2, "item": ["eps_q"] * 2, "end": [previous[0], end], "value": [1.0, 1.1],
         "filed": [previous[1], filed]}
    ).with_columns((pl.col("filed") + pl.duration(days=1)).alias("avail"))  # fmt: skip
    out = F.date_by_announcements(df, pl.DataFrame({"cik": [CIK], "known": [known]}))
    assert _get(out, "eps_q", str(end))["avail"] == (known if used else filed + timedelta(days=1))


def test_refresh_submissions_fetches_what_changed_and_keeps_what_fails(tmp_path, monkeypatch):
    import gzip
    import json

    import httpx

    from veyra.ingest.atomic import write_json_gz
    from veyra.sec import facts
    from veyra.sec.client import SecClient

    def main(n_recent, **extra):
        files = [{"name": k + ".json", "filingCount": v} for k, v in extra.items()]
        return {"filings": {"recent": {"form": ["8-K"] * n_recent}, "files": files}}

    def read(name):
        with gzip.open(tmp_path / f"{name}.json.gz") as fh:
            return json.load(fh)

    one, two, gone = "CIK0000000001", "CIK0000000002", "CIK0000000003"
    x1, x2, y1 = f"{one}-submissions-001", f"{one}-submissions-002", f"{two}-submissions-001"
    old = {
        one: main(1, **{x1: 2, x2: 5}), x1: {"form": ["4"] * 2}, x2: {"form": ["4"] * 5},
        two: main(1, **{y1: 2}), y1: {"form": ["4"] * 2}, gone: main(1),
    }  # fmt: skip
    for name, doc in old.items():
        write_json_gz(tmp_path / f"{name}.json.gz", doc)
    new = {
        one: main(3, **{x1: 4, x2: 5, f"{one}-submissions-003": 9}),  # 003: not on disk yet
        x1: {"form": ["4"] * 4},
        two: main(3, **{y1: 4}),  # its extra page cannot be had
    }
    asked = []

    def handler(req: httpx.Request) -> httpx.Response:
        name = req.url.path.split("/")[-1].removesuffix(".json")
        asked.append(name)
        return httpx.Response(200, json=new[name]) if name in new else httpx.Response(404)

    monkeypatch.setattr(facts, "SecClient", lambda: SecClient(
        user_agent="test", max_rps=1000, transport=httpx.MockTransport(handler)))  # fmt: skip
    counts = facts.refresh_submissions(folder=tmp_path, workers=1)
    assert counts == {"main": 1, "extra": 1, "kept": 2}
    assert sorted(asked) == sorted([one, x1, two, y1, gone])  # x2 is unchanged
    assert read(one) == new[one] and read(x1) == new[x1] and read(x2) == old[x2]
    assert read(two) == old[two] and read(y1) == old[y1]  # the old pair fits together
    assert read(gone) == old[gone]


def test_an_amendment_corrects_a_share_count_from_its_own_day():
    """Kroger: 953.7 million on the cover of 2015-03-31, 491.1 million in the 10-K/A."""
    end, day = date(2015, 3, 20), lambda d: date(2015, 3, 31) + timedelta(days=d)
    facts = pl.DataFrame({
        "cik": ["0000000042"] * 3, "item": ["shares_out"] * 3, "prio": [0] * 3, "end": [end] * 3,
        "val": [953.7e6, 491.1e6, 491.1e6], "form": ["10-K", "10-K/A", "10-K/A"],
        "accn": ["a", "b", "c"], "filed": [day(0), day(2), day(9)],
    })  # fmt: skip
    am = F.share_amendments(facts)
    assert am["value"].to_list() == [491.1e6] * 2 and am["avail"].to_list() == [day(3), day(10)]
    first = pl.DataFrame({"cik": ["0000000042"], "item": ["shares_out"], "end": [end],
                          "value": [953.7e6], "avail": [day(1)]})  # fmt: skip
    dates = np.array([day(d) for d in range(6)], dtype="datetime64[D]")
    v, since = F.asof(first, "shares_out", dates, ["42"], amended=am)
    assert v[1:, 0].tolist() == [953.7e6, 953.7e6, 491.1e6, 491.1e6, 491.1e6]
    assert since[1:, 0].tolist() == [1, 1, 3, 3, 3]
    # one that repeats the first value corrects nothing
    assert F.share_amendments(facts.with_columns(val=pl.lit(5.0))).is_empty()
