"""Lines of earnings releases (``sec.release_lines``) and the numbers checked against the reports
(``research.released``)."""

from dataclasses import replace
from datetime import UTC, date, datetime, timedelta

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.research import figures, leak, released
from veyra.research.alphas.base import Ctx
from veyra.sec import release_lines as R
from veyra.sec import text as T

ONE = """Acme Reports Third Quarter Results
Sales rose 12% to $1.2 billion, and net cash provided by operating activities was $102 million.
ACME INC. CONDENSED CONSOLIDATED BALANCE SHEETS
(In thousands, except share data)
October 31, 2013 January 31, 2013
Current assets
Accounts receivable, net (1) 15,047 13,783
Inventories 40,440 39,271
Goodwill — 871
Total assets $ 87,338 $ 83,318
CONDENSED CONSOLIDATED STATEMENTS OF CASH FLOWS
(In thousands)
Nine Months Ended October 31,
2013 2012
Changes in inventories (1,169 ) 2,050
Net cash (used in) provided by
operating activities (1,234 ) 5,678
Net cash used in investing activities (3,210 ) (4,321 )
"""

# the cells of a table on lines of their own, two periods, a change in percent
CELLS = """Consolidated Statements of Operations
(in millions)
Three Months Ended
Six Months Ended
June 30,
June 30,
2022
2021
2022
2021
Gross profit
$
110.5
$
100.0
$
210.5
$
190.0
Gross margin 41.2 % 40.1 % 40.9 % 39.9 %
Operating income $ 20.0 $ 18.0 11.1 %
Segment Results
Widgets 1,200 1,100
Gadgets 300 400
Outlook for 2022
Gadget growth 3 % to 5 %
"""


def _rows(text):
    return pl.DataFrame(R.parse(text), schema={c: R.SCHEMA[c] for c in R.OWN}, orient="row")


def test_a_release_of_lines():
    x = _rows(ONE)
    one = lambda item, pair=0: x.filter((pl.col("item") == item) & (pl.col("pair") == pair)).row(0, named=True)  # noqa: E731
    assert x.filter(pl.col("item") == "cfo").height == 1  # not the sentence
    cfo = one("cfo")
    assert (cfo["value"], cfo["prior"], cfo["unit"], cfo["quarters"]) == (-1234, 5678, 1000, 3)
    assert (cfo["period"], cfo["prior_period"]) == (date(2013, 10, 31), date(2012, 10, 31))
    assert cfo["table"] == "cash_flow" and cfo["checked"] == "headings"
    inv = one("inventory")
    assert (inv["value"], inv["prior"], inv["quarters"], inv["table"]) == (40440, 39271, 0, "balance")
    assert (inv["period"], inv["prior_period"], inv["checked"]) == (date(2013, 10, 31), date(2013, 1, 31), "headings")
    assert (one("receivables")["value"], one("receivables", 0)["label"]) == (15047, "Accounts receivable, net (1)") or (
        one("receivables", 1)["value"] == 15047)  # (a mark behind the name may count as a number)
    assert (one("goodwill")["value"], one("goodwill")["prior"]) == (0, 871)
    assert one("cfi")["value"] == -3210


def test_cells_on_lines_of_their_own_and_percent():
    x = _rows(CELLS)
    g = x.filter((pl.col("item") == "gross_profit") & ~pl.col("percent"))
    assert g["value"].to_list() == [110.5, 100.0, 210.5] and g["prior"].to_list() == [100.0, 210.5, 190.0]
    assert g["quarters"].to_list() == [1, None, 2] and g["checked"].to_list() == ["headings", "no", "headings"]
    assert g["decimals"][0] == 1 and g["digits"][0] == 4 and g["unit"][0] == 1e6
    m = x.filter((pl.col("item") == "gross_profit") & pl.col("percent"))
    assert m["value"][0] == 41.2 and m["prior"][0] == 40.1
    op = x.filter(pl.col("item") == "op_income")
    assert op.select("value", "prior").rows() == [(20.0, 18.0)]  # the change is no third column
    s = x.filter(pl.col("item") == "segment")
    assert s.select("label", "value", "prior").rows() == [("Widgets", 1200, 1100), ("Gadgets", 300, 400)]
    out = x.filter(pl.col("item") == "guidance")
    assert out.select("value", "prior", "percent").rows() == [(3, 5, True)]


@pytest.mark.parametrize(("label", "item"), [
    ("Net cash provided by (used in) operating activities", "cfo"),
    ("Cash flow from operations", "cfo"),
    ("Net cash used in operating activities - discontinued operations", None),
    ("Net cash used in investing activities - continuing operations", "cfi"),
    ("Purchases of property, plant & equipment", "capex"),
    ("Property, plant and equipment, net", "capex"),  # (the check tells it from the spending)
    ("Trade accounts receivable, less allowance", "receivables"),
    ("Deferred revenue, current portion", "deferred_revenue"),
    ("Total backlog", "backlog"),
    ("Something else", None),
])  # fmt: skip
def test_names(label, item):
    assert R.item_of(label) == item


def _texts(tmp_path, rows):
    f = tmp_path / "sections" / "year=2013" / "8-K.parquet"
    f.parent.mkdir(parents=True, exist_ok=True)
    pl.DataFrame(rows, schema={"cik": pl.String, "accn": pl.String, "accepted": pl.Datetime("us", "UTC"), "text": pl.String},
                 orient="row").with_columns(
        pl.col("accepted").dt.date().alias("filed"), pl.col("accepted").dt.date().alias("known"),
        pl.lit("EX-99").alias("section")).write_parquet(f)  # fmt: skip


def test_build_adds_what_is_new(tmp_path, monkeypatch):
    monkeypatch.setattr(T, "CLEAN", tmp_path)
    monkeypatch.setattr(R, "FOLDER", tmp_path / "release_lines")
    a = ("0000000001", "A", datetime(2013, 11, 20, 12, tzinfo=UTC), ONE)
    _texts(tmp_path, [a])
    assert R.build([2013, 2014], workers=1) == {2013: 1}
    one = pl.read_parquet(R.path(2013))
    assert one.schema == pl.Schema(R.SCHEMA) and set(one["accn"]) == {"A"}
    _texts(tmp_path, [a, ("0000000002", "B", datetime(2013, 11, 21, 12, tzinfo=UTC), CELLS)])
    assert R.build([2013], workers=1) == {2013: 1}
    both = pl.read_parquet(R.path(2013))
    assert both.filter(pl.col("accn") == "A").equals(one) and "B" in both["accn"]
    R.build([2013], rebuild=True, workers=1)
    assert pl.read_parquet(R.path(2013)).equals(both)
    assert R.of_day(date(2013, 11, 21)).sort(R.SORTED).equals(both)
    assert set(R.of_day(date(2013, 11, 22))["accn"]) == {"B"}


QUARTERS = [date(2010, 3, 31), date(2010, 6, 30), date(2010, 9, 30), date(2010, 12, 31), date(2011, 3, 31)]


@pytest.fixture
def world(tmp_path, monkeypatch):
    """A made-up panel whose first company reported 10, 20, 30, 40, 50 million of cash flow, 45 days after each
    quarter, and a function that writes its releases."""
    p, snap, _ = leak.synthetic(T=420, N=4, seed=3)
    p = replace(p, cik=[f"{k:010d}" for k in range(1, p.N + 1)])
    days = p.dates.astype("datetime64[D]")
    row = lambda d: int(np.searchsorted(days, np.datetime64(d)))  # noqa: E731
    obs = [[0, row(q + timedelta(45)), (q - date(1970, 1, 1)).days, 1e7 * (k + 1)] for k, q in enumerate(QUARTERS)]
    obs = [o for o in obs if o[1] < p.T]
    monkeypatch.setattr(figures, "research_dir", lambda: tmp_path / "research")
    monkeypatch.setattr(figures, "_FOLDERS", {})
    monkeypatch.setattr(figures, "_rows", lambda p, t, names, at: {n: np.array(obs, float) for n in names})
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)

    def write(*releases):
        rows = [{"cik": p.cik[0], "accn": f"R{k}", "filed": at.date(), "accepted": at, "known": at.date(),
                 "text": f"Statements of Cash Flows\n(in millions)\nNet cash provided by operating activities {line}"}
                for k, (at, line) in enumerate(releases)]  # fmt: skip
        x = R.frame(pl.DataFrame(rows, schema_overrides={"accepted": pl.Datetime("us", "UTC")}))
        f = tmp_path / "clean/sec/text/release_lines/2011.parquet"
        f.parent.mkdir(parents=True, exist_ok=True)
        x.write_parquet(f)
        return Ctx(p, snapshot=snap), row

    return write


def test_released_takes_only_what_last_year_confirms(world):
    at = datetime(2011, 4, 27, 11, tzinfo=UTC)  # 7:00 in New York; the quarter of March, before its report
    c, row = world((at, "55.0 10.0"))
    t = row(at.date())
    for kind in ("close", "open"):
        got = released.first(c.view("open") if kind == "open" else c, "cfo_q")
        assert np.isnan(got.value[t - 1, 0]) and got.value[t, 0] == pytest.approx(55e6)
        assert got.age[t, 0] == 0 and got.age[t + 3, 0] == 3 and got.early[t, 0]
        assert np.isnan(got.value[:, 1:]).all()
        filed = row(QUARTERS[4] + timedelta(45))
        assert np.isnan(got.value[filed, 0]) and got.early[filed, 0]  # the report has it now
        assert got.age[filed, 0] == filed - t  # but it was no news
    c, _ = world((at, "55 10\nNet cash provided by operating activities 55.2 10.0"))
    assert released.first(c, "cfo_q").value[t, 0] == pytest.approx(55.2e6)  # the more exact line
    none = replace(c.p, cik=[None] * c.p.N)  # (a made-up panel has no companies)
    assert np.isnan(released.first(Ctx(none, snapshot=c._snapshot), "cfo_q").value).all()
    c, _ = world((at, "55.0 11.5"))  # not last year's number: another line
    assert np.isnan(released.first(c, "cfo_q").value).all()


def test_released_after_the_decision_counts_on_the_next(world):
    at = datetime(2011, 4, 27, 14, tzinfo=UTC)  # 10:00: after the opening auction's decision
    c, row = world((at, "55.0 10.0"))
    t = row(at.date())
    assert released.first(c, "cfo_q").age[t, 0] == 0
    o = released.first(c.view("open"), "cfo_q")
    assert np.isnan(o.value[t, 0]) and o.age[t + 1, 0] == 0


def test_released_takes_the_year_to_date_apart(world):
    at = datetime(2011, 2, 10, 12, tzinfo=UTC)  # the year 2010 was not preceded by reports: no check, no number
    c, _ = world((at, "100.0 90.0"))
    assert np.isnan(released.first(c, "cfo_q").value).all()
