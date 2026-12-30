"""Point-in-time fundamentals from SEC company facts.

Three steps, each a pure function of the one before:

1. ``extract`` reads the raw company-facts documents and keeps the tags listed in ``ITEMS``
   from 10-K and 10-Q filings (and their amendments and transition reports): one row per
   reported value with its period (``start``, ``end``), the form, accession number and the
   date it was ``filed``. -> ``data/clean/sec/facts.parquet``
2. ``build`` turns those into dated observations, each usable from the session after it was
   filed (``avail``). Every value is taken **as first reported**: the earliest filing of a
   period's value wins, so later restatements never leak backwards.
     Which value counts, and when, never depends on a filing that came later.
   - Flows (income and cash-flow items) become 3-month quarters: reported directly, or the
     difference of two year-to-date values with the same start (cash-flow statements are
     year-to-date only, and Q4 is the annual figure minus nine months). A quarter is known
     once both parts are. Then ``<item>_ttm`` sums four consecutive quarters (or takes the
     annual figure), and ``<item>_q`` keeps the quarter.
   - Balance-sheet items are instants (``end`` = balance-sheet date).
   - ``shares_out`` is the cover-page share count (dated at the cover date), ``shares_bs``
     the balance-sheet count, ``shares_wavg`` the weighted-average basic shares of the
     latest period.
   Tags are tried in the order listed, per period, so a company that moved from
   ``SalesRevenueNet`` to ``RevenueFromContractWithCustomer...`` in 2018 keeps one series.
   -> ``data/clean/sec/fundamentals.parquet`` (cik, item, end, value, filed, avail)
3. ``panel_arrays`` lays chosen items on the research panel: for each session, the value of
   the latest period whose observation was available by then, or NaN if that period ended
   more than ``STALE_DAYS`` earlier. Share counts are carried forward through later splits,
   and ``mcap`` = shares x close.
"""

from __future__ import annotations

import gzip
import json
import logging
from concurrent.futures import ProcessPoolExecutor
from datetime import timedelta
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.sec.facts import FACTS_DIR

log = logging.getLogger(__name__)

CLEAN_DIR = config.DATA_DIR / "clean" / "sec"
FACTS_PATH = CLEAN_DIR / "facts.parquet"
FUND_PATH = CLEAN_DIR / "fundamentals.parquet"

FORMS = {"10-K", "10-Q", "10-K/A", "10-Q/A", "10-KT", "10-QT", "10-KT/A", "10-QT/A"}
QUARTER_DAYS = (80, 100)
YEAR_DAYS = (350, 380)
GAP_DAYS = (75, 125)  # from one quarter's end to the next (up to 17 weeks in some calendars)
STALE_DAYS = 500  # a value whose period ended longer ago than this is treated as missing
SHARES_STALE_DAYS = 200

G = "us-gaap"
USD = "USD"
SH = "shares"
ITEMS: dict[str, tuple[str, list[tuple[str, str, str]]]] = {
    # flows: income statement and cash flows
    "revenue": ("flow", [
        (G, "Revenues", USD),
        (G, "RevenueFromContractWithCustomerExcludingAssessedTax", USD),
        (G, "SalesRevenueNet", USD),
        (G, "RevenueFromContractWithCustomerIncludingAssessedTax", USD),
        (G, "SalesRevenueGoodsNet", USD),
        (G, "SalesRevenueServicesNet", USD),
    ]),
    "cogs": ("flow", [
        (G, "CostOfRevenue", USD),
        (G, "CostOfGoodsAndServicesSold", USD),
        (G, "CostOfGoodsSold", USD),
        (G, "CostOfServices", USD),
    ]),
    "gross_profit": ("flow", [(G, "GrossProfit", USD)]),
    "op_income": ("flow", [(G, "OperatingIncomeLoss", USD)]),
    "net_income": ("flow", [
        (G, "NetIncomeLoss", USD),
        (G, "ProfitLoss", USD),
        (G, "NetIncomeLossAvailableToCommonStockholdersBasic", USD),
    ]),
    "eps": ("flow", [
        (G, "EarningsPerShareDiluted", "USD/shares"),
        (G, "EarningsPerShareBasicAndDiluted", "USD/shares"),
        (G, "EarningsPerShareBasic", "USD/shares"),
    ]),
    "rnd": ("flow", [(G, "ResearchAndDevelopmentExpense", USD)]),
    "sga": ("flow", [(G, "SellingGeneralAndAdministrativeExpense", USD)]),
    "cfo": ("flow", [
        (G, "NetCashProvidedByUsedInOperatingActivities", USD),
        (G, "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations", USD),
    ]),
    "capex": ("flow", [
        (G, "PaymentsToAcquirePropertyPlantAndEquipment", USD),
        (G, "PaymentsToAcquireProductiveAssets", USD),
    ]),
    "dividends_paid": ("flow", [
        (G, "PaymentsOfDividendsCommonStock", USD),
        (G, "PaymentsOfDividends", USD),
    ]),
    # instants: balance sheet
    "assets": ("stock", [(G, "Assets", USD)]),
    "liabilities": ("stock", [(G, "Liabilities", USD)]),
    "equity": ("stock", [
        (G, "StockholdersEquity", USD),
        (G, "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest", USD),
    ]),
    "cash": ("stock", [
        (G, "CashAndCashEquivalentsAtCarryingValue", USD),
        (G, "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents", USD),
        (G, "Cash", USD),
    ]),
    "current_assets": ("stock", [(G, "AssetsCurrent", USD)]),
    "current_liabilities": ("stock", [(G, "LiabilitiesCurrent", USD)]),
    "lt_debt": ("stock", [
        (G, "LongTermDebtNoncurrent", USD),
        (G, "LongTermDebt", USD),
        (G, "LongTermDebtAndCapitalLeaseObligations", USD),
    ]),
    "inventory": ("stock", [(G, "InventoryNet", USD)]),
    "receivables": ("stock", [(G, "AccountsReceivableNetCurrent", USD)]),
    "ppe": ("stock", [(G, "PropertyPlantAndEquipmentNet", USD)]),
    # share counts
    "shares_out": ("cover", [("dei", "EntityCommonStockSharesOutstanding", SH)]),
    "shares_bs": ("stock", [(G, "CommonStockSharesOutstanding", SH)]),
    "shares_wavg": ("avg", [
        (G, "WeightedAverageNumberOfSharesOutstandingBasic", SH),
        (G, "WeightedAverageNumberOfDilutedSharesOutstanding", SH),
    ]),
}  # fmt: skip

FACT_SCHEMA = {
    "cik": pl.String, "item": pl.String, "prio": pl.Int8, "tag": pl.String,
    "start": pl.Date, "end": pl.Date, "val": pl.Float64, "form": pl.String,
    "accn": pl.String, "filed": pl.Date,
}  # fmt: skip


# --------------------------------------------------------------------------- 1. extract


def _wanted(items: dict) -> dict[tuple[str, str], list[tuple[str, int, str]]]:
    out: dict[tuple[str, str], list[tuple[str, int, str]]] = {}
    for item, (_, tags) in items.items():
        for prio, (tax, tag, unit) in enumerate(tags):
            out.setdefault((tax, tag), []).append((item, prio, unit))
    return out


def parse_document(doc: dict, cik: str, items: dict | None = None) -> list[dict]:
    """Rows for the tags in ``items`` (default ``ITEMS``) from one company-facts document:
    every filing of every value of a 10-K or 10-Q form (``FORMS``)."""
    rows = []
    facts = doc.get("facts") or {}
    for (tax, tag), uses in _wanted(ITEMS if items is None else items).items():
        node = (facts.get(tax) or {}).get(tag)
        if not node:
            continue
        units = node.get("units") or {}
        for item, prio, unit in uses:
            for f in units.get(unit) or []:
                if f.get("form") not in FORMS or f.get("val") is None:
                    continue
                rows.append(
                    {"cik": cik, "item": item, "prio": prio, "tag": tag,
                     "start": f.get("start"), "end": f["end"], "val": float(f["val"]),
                     "form": f["form"], "accn": f.get("accn"), "filed": f["filed"]}
                )  # fmt: skip
    return rows


def _parse_file(path: Path) -> list[dict]:
    with gzip.open(path, "rb") as fh:
        doc = json.loads(fh.read())
    return parse_document(doc, path.name[3:13])


def to_frame(rows: list[dict]) -> pl.DataFrame:
    if not rows:
        return pl.DataFrame(schema=FACT_SCHEMA)
    df = pl.DataFrame(
        rows, schema={k: (pl.String if v == pl.Date else v) for k, v in FACT_SCHEMA.items()}
    )
    return df.with_columns(pl.col(c).str.to_date() for c in ("start", "end", "filed"))


def extract(workers: int = 6) -> pl.DataFrame:
    files = sorted(FACTS_DIR.glob("CIK*.json.gz"))
    log.info("extracting %d company-facts files", len(files))
    frames = []
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for rows in ex.map(_parse_file, files, chunksize=16):
            frames.append(to_frame(rows))
    df = pl.concat(frames) if frames else to_frame([])
    write_parquet_atomic(df, FACTS_PATH)
    log.info("facts: %d rows, %d companies", df.height, df["cik"].n_unique())
    return df


# --------------------------------------------------------------------------- 2. build


# Items filers date ahead of the filing on purpose, or by habit, with the right value: such a row
# is the filing's own figure. Of the filings with one, the value was closer to the next filing's
# than the previous filing's was in 77 of 112 (share counts; 12 equal) and 7 of 22 (debt due;
# 15 equal). Lease commitments and the buyback authorisation left did not pass (6 of 11, 4 of 9).
DATED_AHEAD = (
    "shares_out",  # the cover date, often typed as the month's end
    *(f"debt_due_{y}" for y in ("1y", "2y", "3y", "4y", "5y", "after5y")),  # the year it falls due
)
OWN_PERIOD_DAYS = 200  # a filing's own period ended at most this long before it


def drop_dated_ahead(facts: pl.DataFrame) -> pl.DataFrame:
    """``facts`` without the periods that end after their own filing was usable. Such a date is
    a typing error, or the day of something agreed but still to come (a repurchase, a purchase
    of a company): the row would hide the true quarters until then, and stand in for the true
    value of the period it names. The items of ``DATED_AHEAD`` are kept, dated at the filing,
    unless the filing also gives the item for its own period; of several, the nearest."""
    ahead = pl.col("end") > pl.col("filed") + timedelta(days=1)
    good = facts.filter(~ahead)
    own = good.filter(pl.col("end") >= pl.col("filed") - timedelta(days=OWN_PERIOD_DAYS))
    filing = ["cik", "item", "accn", "filed"]
    kept = (
        facts.filter(ahead & pl.col("item").is_in(DATED_AHEAD))
        .join(own, on=filing, how="anti")
        .filter(pl.col("end") == pl.col("end").min().over(filing))
        .with_columns(pl.col("filed").alias("end"))
    )
    return pl.concat([good, kept])


def first_reported(facts: pl.DataFrame) -> pl.DataFrame:
    """One value per (cik, item, start, end): the first one filed, whichever of the item's
    tags carried it (the tag order breaks ties within a filing). Choosing the preferred tag
    first would date a period by a later filing whenever a company switched tags, since the
    new tag reaches old periods only as comparatives. Mistyped periods are left out first
    (``drop_dated_ahead``)."""
    return (
        drop_dated_ahead(facts)
        .sort("filed", pl.col("form").str.contains("/A"), "prio", "accn", "val")
        .unique(["cik", "item", "start", "end"], keep="first", maintain_order=True)
        .select("cik", "item", "start", "end", "val", "filed")
    )


def _first_filed(df: pl.DataFrame, *ties: pl.Expr) -> pl.DataFrame:
    """One row per (cik, item, end): the first filed, then the first by ``ties``. What was
    known at a date then never depends on a later filing."""
    return (
        df.sort("cik", "item", "end", "filed", *ties)
        .unique(["cik", "item", "end"], keep="first", maintain_order=True)
        .select("cik", "item", "end", "value", "filed")
    )


def _late(c: str) -> pl.Expr:
    return -pl.col(c).cast(pl.Int32)  # sorts the latest date first


def _with_earlier(df: pl.DataFrame, q: pl.DataFrame, end: str, days: tuple[int, int], tag: str):
    """``df`` joined to the quarters of ``q`` that end ``days`` before its date ``end``, as
    ``e<tag>``, ``v<tag>`` and ``f<tag>`` (end, value, filed). A quarter with two such (the
    same one, dated a few days apart by two filings) gives two rows."""
    month = lambda c: pl.col(c).dt.year().cast(pl.Int32) * 12 + pl.col(c).dt.month()  # noqa: E731
    back = pl.int_ranges(month(end) - days[1] // 28 - 1, month(end) - days[0] // 31 + 1)
    r = q.select("cik", "item", month("end").alias("_m"), pl.col("end").alias(f"e{tag}"),
                 pl.col("value").alias(f"v{tag}"), pl.col("filed").alias(f"f{tag}"))  # fmt: skip
    return (
        df.with_columns(back.alias("_m"))
        .explode("_m")
        .join(r, on=["cik", "item", "_m"])
        .filter((pl.col(end) - pl.col(f"e{tag}")).dt.total_days().is_between(*days))
        .drop("_m")
    )


def quarters(flows: pl.DataFrame) -> pl.DataFrame:
    """3-month values (cik, item, end, value, filed) from first-reported duration facts."""
    d = flows.with_columns((pl.col("end") - pl.col("start")).dt.total_days().alias("days"))
    lo, hi = QUARTER_DAYS
    direct = d.filter(pl.col("days").is_between(lo, hi)).select(
        "cik", "item", "end", pl.col("val").alias("value"), "filed", "start", e1="start"
    )
    a = d.select("cik", "item", "start", pl.col("end").alias("e1"), pl.col("val").alias("v1"),
                 pl.col("filed").alias("f1"))  # fmt: skip
    b = d.select("cik", "item", "start", pl.col("end").alias("e2"), pl.col("val").alias("v2"),
                 pl.col("filed").alias("f2"))  # fmt: skip
    derived = (
        a.join(b, on=["cik", "item", "start"])
        .filter((pl.col("e2") - pl.col("e1")).dt.total_days().is_between(lo, hi))
        .select(
            "cik",
            "item",
            pl.col("e2").alias("end"),
            (pl.col("v2") - pl.col("v1")).alias("value"),
            pl.max_horizontal("f1", "f2").alias("filed"),
            "start",
            "e1",
        )  # fmt: skip
    )
    q = _first_filed(
        pl.concat([direct.with_columns(way=0), derived.with_columns(way=1)]),
        pl.col("way"), _late("start"), _late("e1"),
    )  # fmt: skip
    # Q4 when only 3-month figures were reported: the annual figure minus the three quarters
    annual = d.filter(pl.col("days").is_between(*YEAR_DAYS)).select(
        "cik", "item", pl.col("start").alias("ys"), pl.col("end").alias("ye"),
        pl.col("val").alias("yv"), pl.col("filed").alias("yf"),
    )  # fmt: skip
    for k, end in (("3", "ye"), ("2", "e3"), ("1", "e2")):
        annual = _with_earlier(annual, q, end, GAP_DAYS, k)
    inside = annual.filter(
        (pl.col("e1") - pl.col("ys")).dt.total_days().is_between(*GAP_DAYS)
    ).select(
        "cik",
        "item",
        pl.col("ye").alias("end"),
        (pl.col("yv") - (pl.col("v1") + pl.col("v2") + pl.col("v3"))).alias("value"),
        pl.max_horizontal("yf", "f1", "f2", "f3").alias("filed"),
        "ys",
        *["e1", "e2", "e3"],
    )
    inside = _first_filed(inside, *map(_late, ("ys", "e3", "e2", "e1")))
    return _first_filed(
        pl.concat([q.with_columns(way=0), inside.with_columns(way=1)]), pl.col("way")
    )


def ttm(q: pl.DataFrame, flows: pl.DataFrame) -> pl.DataFrame:
    """Trailing-twelve-month sums of four consecutive quarters, or the annual figure."""
    s = q
    for k, end in (("3", "end"), ("2", "e3"), ("1", "e2")):
        s = _with_earlier(s, q, end, GAP_DAYS, k)
    four = s.filter((pl.col("end") - pl.col("e1")).dt.total_days().is_between(250, 290)).select(
        "cik",
        "item",
        "end",
        (pl.col("v1") + pl.col("v2") + pl.col("v3") + pl.col("value")).alias("value"),
        pl.max_horizontal("filed", "f1", "f2", "f3").alias("filed"),
        *["e1", "e2", "e3"],
    )
    four = _first_filed(four, *map(_late, ("e3", "e2", "e1")))
    annual = flows.filter(
        (pl.col("end") - pl.col("start")).dt.total_days().is_between(*YEAR_DAYS)
    ).select("cik", "item", "end", pl.col("val").alias("value"), "filed", "start")
    annual = _first_filed(annual, _late("start"))
    return _first_filed(
        pl.concat([four.with_columns(way=0), annual.with_columns(way=1)]), pl.col("way")
    )


def gross_profit_fallback(q: pl.DataFrame) -> pl.DataFrame:
    """Quarters plus gross profit = revenue - cost of revenue, known once both parts are. Of
    the tagged and the computed figure of a quarter the first filed counts, and the tagged one
    when both came the same day: many companies never tag ``GrossProfit``, and others tag a
    quarter only a year later, as a comparative."""
    part = lambda it: q.filter(pl.col("item") == it).select("cik", "end", "value", "filed")  # noqa: E731
    gp = (
        part("revenue")
        .join(part("cogs"), on=["cik", "end"], suffix="_c")
        .select(
            "cik",
            pl.lit("gross_profit").alias("item"),
            "end",
            pl.col("value") - pl.col("value_c"),
            pl.max_horizontal("filed", "filed_c").alias("filed"),
        )
    )
    return _first_filed(
        pl.concat([q.with_columns(way=0), gp.select(q.columns).with_columns(way=1)]), pl.col("way")
    )


def share_splits() -> pl.DataFrame:
    """(cik, date, split): new shares per old share of every real split of a company's lines,
    effective that session. Two share classes that split together count once."""
    from veyra.benzinga.earnings import CIK_GRACE_DAYS, load_splits
    from veyra.sec import ciks as cik_hist

    grace = pl.duration(days=CIK_GRACE_DAYS)
    c = pl.read_parquet(cik_hist.PATH, columns=["security_id", "cik", "first", "last"])
    return (
        load_splits()
        .join(c, on="security_id")
        .filter(
            (pl.col("first").is_null() | (pl.col("date") >= pl.col("first") - grace))
            & (pl.col("last").is_null() | (pl.col("date") <= pl.col("last") + grace))
        )
        .sort("cik", "date", "security_id")
        .unique(["cik", "date"], keep="first", maintain_order=True)
        .select("cik", "date", "split")
    )


def adjust_eps(q: pl.DataFrame, splits: pl.DataFrame) -> pl.DataFrame:
    """The ``eps`` rows of ``q`` on one share basis: each value times the splits effective by its
    filing (a report is on the share basis of its filing date). Only the ratio of two quarters
    means anything, and it uses the splits between their filings, so nothing later is read."""
    k = splits.sort("date").with_columns(pl.col("split").cum_prod().over("cik").alias("k"))
    e = q.filter(pl.col("item") == "eps").sort("filed")
    return (
        e.join_asof(k.select("cik", "date", "k"), left_on="filed", right_on="date", by="cik",
                    strategy="backward", check_sortedness=False)
        .with_columns(pl.col("value") * pl.col("k").fill_null(1.0))
        .select(q.columns)
    )  # fmt: skip


SUE_ITEMS = ("eps", "revenue")
SUE_WINDOW, SUE_MIN = 8, 4
SUE_DAYS = 770  # ``SUE_WINDOW`` quarters


def surprises(q: pl.DataFrame) -> pl.DataFrame:
    """``<item>_sue``: the change of a quarter from the same quarter a year earlier, over the
    standard deviation of that change in the previous ``SUE_WINDOW`` quarters (at least
    ``SUE_MIN``), the seasonal random walk of Bernard and Thomas (1989). Dated by the later
    filing of the two quarters, and made only of what was filed by then. EPS must be on one
    share basis (``adjust_eps``)."""
    key = ["cik", "item", "end"]
    q = q.filter(pl.col("item").is_in(SUE_ITEMS)).select(*key, "value", "filed")
    d = _first_filed(
        _with_earlier(q, q, "end", YEAR_DAYS, "4").with_columns(
            pl.col("value") - pl.col("v4"), pl.max_horizontal("filed", "f4").alias("filed")
        ),
        _late("e4"),
    )
    past = d.select("cik", "item", pl.col("end").alias("e"), pl.col("value").alias("p"),
                    pl.col("filed").alias("f"))  # fmt: skip
    sd = (
        d.join(past, on=["cik", "item"])
        .filter(
            (pl.col("e") < pl.col("end"))
            & ((pl.col("end") - pl.col("e")).dt.total_days() <= SUE_DAYS)
            & (pl.col("f") <= pl.col("filed"))
        )
        .sort(*key, "e")
        .group_by(key, maintain_order=True)
        .agg(pl.col("p").tail(SUE_WINDOW).std().alias("sd"), pl.len().alias("n"))
        .filter((pl.col("n") >= SUE_MIN) & (pl.col("sd") > 0))
    )
    return d.join(sd, on=key).select(
        "cik", pl.col("item") + "_sue", "end", pl.col("value") / pl.col("sd"), "filed"
    ).sort(key)  # fmt: skip


# quarter values an earnings release reports, so known from the announcement
ANNOUNCED_ITEMS = (
    "eps_q", "eps_adj_q", "revenue_q", "net_income_q", "eps_sue", "revenue_sue",
)  # fmt: skip
ANNOUNCEMENT_ITEM = "earnings_ann"
# When a release does not carry the quarter's figures. Tested by looking for the revenue, net
# income and EPS in the text of 22,234 releases of 2009-2026: found in 9 of 10 of them, but in
# 4 of 68 that came with the previous quarter's filing (days after that filing):
PREVIOUS_QUARTER = (-7, 13)
# and in 8 of 110, 39 of 79 and 3 of 13 that came sooner after the period's end than the first
# number of days and longer before the filing than the second (sales or production updates).
UPDATE_ONLY = ((10, 14), (14, 30), (30, 60))


def date_by_announcements(df: pl.DataFrame, ann: pl.DataFrame) -> pl.DataFrame:
    """Make ``ANNOUNCED_ITEMS`` available from the earnings release that reported them: the
    latest announcement known by the time the 10-Q/10-K was (``avail``) and after the
    period ended. The latest, not the first, so a partial pre-announcement does not date
    the full results. One that came with the previous quarter's filing, or that can only be
    an early update (``UPDATE_ONLY``), dates nothing: the quarter is known at its filing.
    Then add the announcements themselves as ``earnings_ann`` (value: the day number of the
    session it is known from, so every announcement is a new value)."""
    ann = ann.select("cik", pl.col("known").alias("ann")).sort("ann")
    of = df.filter(pl.col("item").is_in(ANNOUNCED_ITEMS))
    ends = of.select("cik", "end", "filed", item=pl.lit("")).with_columns(value=pl.lit(0.0))
    ends = _first_filed(ends)
    previous = (
        _with_earlier(ends, ends, "end", GAP_DAYS, "p")
        .filter(pl.col("fp") <= pl.col("filed"))
        .group_by("cik", "end")
        .agg(pl.col("fp").min())
    )
    after_end = (pl.col("ann") - pl.col("end")).dt.total_days()
    to_filing = (pl.col("filed") - pl.col("ann")).dt.total_days()
    after_previous = (pl.col("ann") - pl.col("fp")).dt.total_days()
    not_it = pl.any_horizontal(
        after_previous.is_between(*PREVIOUS_QUARTER).fill_null(False),
        *[(after_end < a) & (to_filing > b) for a, b in UPDATE_ONLY],
    )
    hit = (
        of.join(previous, on=["cik", "end"], how="left")
        .sort("avail")
        .join_asof(
            ann,
            left_on="avail",
            right_on="ann",
            by="cik",
            strategy="backward",
            check_sortedness=False,
        )  # both sorted globally, so within each CIK
        .with_columns(
            pl.when((after_end > 0) & ~not_it)
            .then(pl.min_horizontal("ann", "avail"))
            .otherwise(pl.col("avail"))
            .alias("avail")
        )
    )
    events = ann.select(
        "cik",
        pl.lit(ANNOUNCEMENT_ITEM).alias("item"),
        pl.col("ann").alias("end"),
        pl.col("ann").cast(pl.Int32).cast(pl.Float64).alias("value"),
        (pl.col("ann") - timedelta(days=1)).alias("filed"),
        pl.col("ann").alias("avail"),
    )
    rest = df.filter(~pl.col("item").is_in(ANNOUNCED_ITEMS))
    return pl.concat([rest, hit.select(df.columns), events.select(df.columns)]).sort(
        "cik", "item", "end"
    )


def build(
    facts: pl.DataFrame | None = None,
    write: bool = True,
    announcements: pl.DataFrame | None = None,
    splits: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """Fundamentals from ``facts`` (default: the extracted table). Quarter values are dated
    by ``announcements`` (default, when reading from disk: ``veyra.sec.filings``).
    ``eps_adj_q`` is ``eps_q`` on one share basis (``adjust_eps``, with ``splits``; default,
    when reading from disk: ``share_splits``): use it to compare quarters."""
    if facts is None:
        from veyra.sec import filings

        facts = pl.read_parquet(FACTS_PATH)
        if announcements is None and filings.FILINGS_PATH.exists():
            announcements = filings.announcements()
        if splits is None:
            splits = share_splits()
    kinds = {k: v[0] for k, v in ITEMS.items()}
    fr = first_reported(facts).with_columns(pl.col("item").replace_strict(kinds).alias("kind"))
    out = []

    flows = fr.filter((pl.col("kind") == "flow") & pl.col("start").is_not_null())
    q = gross_profit_fallback(quarters(flows))
    out.append(q.with_columns(pl.col("item") + "_q"))
    out.append(ttm(q, flows).with_columns(pl.col("item") + "_ttm"))
    eps = q.filter(pl.col("item") == "eps")
    if splits is not None:
        eps = adjust_eps(q, splits)
    out.append(eps.with_columns(pl.lit("eps_adj_q").alias("item")))
    out.append(surprises(pl.concat([q.filter(pl.col("item") != "eps"), eps])))

    stocks = fr.filter(pl.col("kind").is_in(["stock", "cover"]) & pl.col("start").is_null())
    out.append(stocks.select("cik", "item", "end", pl.col("val").alias("value"), "filed"))

    avg = fr.filter((pl.col("kind") == "avg") & pl.col("start").is_not_null())
    # of the periods first filed the same day, the shortest describes the date best
    out.append(_first_filed(avg.rename({"val": "value"}), pl.col("end") - pl.col("start")))

    df = (
        pl.concat([o.select("cik", "item", "end", "value", "filed") for o in out])
        .with_columns((pl.col("filed") + timedelta(days=1)).alias("avail"))
        .sort("cik", "item", "end")
    )
    if announcements is not None:
        df = date_by_announcements(df, announcements)
    if write:
        write_parquet_atomic(df, FUND_PATH)
        log.info("fundamentals: %d observations, %d companies", df.height, df["cik"].n_unique())
    return df


# --------------------------------------------------------------------------- 3. panel


def _step_arrays(avail, end, value, amended=None):
    """The step function of what was known: at each ``avail`` date, the latest period end
    known so far (an older period's late arrival does not replace a newer one). ``amended``
    marks values that replace the one of the same period."""
    amended = np.zeros(len(end), bool) if amended is None else amended
    o = np.lexsort((amended, end, avail))
    av, en, v, am = avail[o], end[o], value[o], amended[o]
    keep = en >= np.maximum.accumulate(en)
    av, en, v, am = av[keep], en[keep], v[keep], am[keep]
    first = np.ones(len(en), bool)
    first[1:] = (en[1:] != en[:-1]) | am[1:]  # a period already known keeps its first value
    return av[first], en[first], v[first]


Bound = tuple[str, object, object]  # (10-digit CIK, first, last availability or None)


def _cik_lists(ciks) -> list[list[Bound]]:
    """Each security's CIKs as (cik, lo, hi) bounds on the availability of its filings."""
    out = []
    for c in ciks:
        cs = c if isinstance(c, list) else ([c] if c else [])
        bs = set()
        for x in cs:
            k, lo, hi = x if isinstance(x, tuple) else (x, None, None)
            if k and str(k).isdigit():
                bs.add((f"{int(k):010d}", lo, hi))
        out.append(sorted(bs, key=lambda b: b[0]))
    return out


def _within(part, lo, hi):
    av = part[0]
    keep = np.ones(len(av), bool)
    if lo is not None:
        keep &= av >= np.datetime64(lo, "D")
    if hi is not None:
        keep &= av <= np.datetime64(hi, "D")
    return tuple(a[keep] for a in part)


def share_amendments(facts: pl.DataFrame | None = None) -> pl.DataFrame:
    """(cik, item, end, value, avail) of the cover-page and balance-sheet share counts that an
    amended report (10-K/A, 10-Q/A) corrected: another value than the first one reported for the
    date, known from the day after the amendment was filed. Kroger's 10-K of 2015-03-31 gave
    953.7 million shares, its amendment a day later 491.1 million."""
    if facts is None:
        facts = pl.scan_parquet(FACTS_PATH).filter(pl.col("item").is_in(SHARE_ITEMS[:2])).collect()
    x = drop_dated_ahead(facts.filter(pl.col("item").is_in(SHARE_ITEMS[:2]), pl.col("val") > 0))
    key = ["cik", "item", "end"]
    first = (
        x.sort("filed", pl.col("form").str.contains("/A"), "prio", "accn", "val")
        .unique(key, keep="first", maintain_order=True)
        .select(*key, pl.col("val").alias("_v"), pl.col("accn").alias("_a"))
    )
    return (
        x.filter(pl.col("form").str.contains("/A"))
        .sort("filed", "accn", "prio", "val")
        .unique([*key, "accn"], keep="first", maintain_order=True)
        .join(first, on=key)
        .filter(pl.col("accn") != pl.col("_a"), (pl.col("val") / pl.col("_v") - 1).abs() > 1e-4)
        .select(*key, pl.col("val").alias("value"),
                (pl.col("filed") + timedelta(days=1)).alias("avail"))
    )  # fmt: skip


def asof(
    fund: pl.DataFrame, item: str, dates: np.ndarray, ciks, stale: int = STALE_DAYS,
    amended: pl.DataFrame | None = None,
) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """Dense (T, N) values of ``item`` and the session index from which each value was
    available (-1 where none). ``ciks`` gives each security's CIK, or a list of every CIK it
    has filed under, each a CIK or (cik, lo, hi) bounds on when its filings count
    (``veyra.sec.ciks.for_ids``): their filings are merged, latest period winning. Rows whose
    period ends after they became available (a mistyped date) are ignored: they would hide
    every later period until then. ``amended`` (``share_amendments``): values that replace the
    first reported one of the period from their own availability on."""
    T = len(dates)
    lists = _cik_lists(ciks)
    vals = np.full((T, len(lists)), np.nan)
    since = np.full((T, len(lists)), -1, dtype=np.int64)
    want = sorted({b[0] for cs in lists for b in cs})
    obs = fund.with_columns(pl.lit(False).alias("_am"))
    if amended is not None:
        cols = ["cik", "item", "end", "value", "avail", "_am"]
        obs = pl.concat([
            obs.select(cols), amended.with_columns(pl.lit(True).alias("_am")).select(cols)
        ])  # fmt: skip
    obs = obs.filter(
        (pl.col("item") == item) & pl.col("cik").is_in(want) & (pl.col("end") <= pl.col("avail"))
    )
    if obs.is_empty():
        return vals, since
    groups = {
        k: (g["avail"].to_numpy().astype("datetime64[D]"),
            g["end"].to_numpy().astype("datetime64[D]"), g["value"].to_numpy(),
            g["_am"].to_numpy())
        for (k,), g in obs.partition_by("cik", as_dict=True).items()
    }  # fmt: skip
    d64 = dates.astype("datetime64[D]")
    done: dict[tuple[Bound, ...], tuple[np.ndarray, np.ndarray]] = {}
    for j, cs in enumerate(lists):
        key = tuple(b for b in cs if b[0] in groups)
        if not key:
            continue
        if key not in done:
            parts = [_within(groups[k], lo, hi) for k, lo, hi in key]
            av, en, v = _step_arrays(*(np.concatenate([q[i] for q in parts]) for i in range(4)))
            if len(av) == 0:  # every filing outside its CIK's bounds
                done[key] = (np.full(T, np.nan), np.full(T, -1, dtype=np.int64))
                vals[:, j], since[:, j] = done[key]
                continue
            i = np.searchsorted(av, d64, side="right") - 1  # last step available by then
            ok = i >= 0
            ii = np.where(ok, i, 0)
            fresh = ok & ((d64 - en[ii]).astype(np.int64) <= stale)
            done[key] = (
                np.where(fresh, v[ii], np.nan),
                np.where(fresh, np.searchsorted(d64, av[ii]), -1),
            )
        vals[:, j], since[:, j] = done[key]
    return vals, since


def panel_arrays(
    p, items: list[str], fund: pl.DataFrame | None = None, ciks=None
) -> dict[str, np.ndarray]:
    """Items as dense (T, N) arrays aligned with panel ``p``; ``mcap`` is added when asked.
    ``ciks`` defaults to every CIK each security has filed under."""
    from veyra.sec import ciks as cik_hist

    fund = pl.read_parquet(FUND_PATH) if fund is None else fund
    ciks = cik_hist.for_ids(p.ids) if ciks is None else ciks
    out: dict[str, np.ndarray] = {}
    for it in items:
        if it != "mcap":
            out[it] = asof(fund, it, p.dates, ciks)[0]
    if "mcap" in items:
        out["mcap"] = market_cap(p, fund, ciks)
    return out


SHARE_ITEMS = ("shares_out", "shares_bs", "shares_wavg")  # in order of preference


def market_cap(p, fund: pl.DataFrame, ciks=None, amended: pl.DataFrame | None = None) -> np.ndarray:
    """Company market cap, on every line of the company that session (``Panel.company``):
    the figure of its most liquid line that has a credible one. Classes trade at different
    prices, so a count in one class's units gives a credible figure only on that line. Which
    counts are credible: ``veyra.sec.caps``. ``ciks`` defaults to ``sec.ciks.for_ids``,
    ``amended`` to ``share_amendments`` of the facts on disk."""
    from veyra.research.panel import company_best
    from veyra.sec import caps, fsds
    from veyra.sec import ciks as cik_hist

    ciks = cik_hist.for_ids(p.ids) if ciks is None else ciks
    classes = None
    if fsds.CLASS_SHARES_PATH.exists() and fsds.CLASS_MAP_PATH.exists():
        classes = fsds.class_market_cap(p, ciks=ciks, with_since=True)
    if amended is None and FACTS_PATH.exists():
        amended = share_amendments()
    dv = caps.mean_dv(p.dv.astype(np.float64))
    mc = np.full(p.ret.shape, np.nan)
    # In this order, each for the gaps of the one before: the sum over the classes of the notes
    # data sets' cover pages (V, STZ, BRK... report one class to company facts, or none), where
    # the latest cover gives one; the company's reported count; the last credible count where the
    # latest reports give none.
    got = _settled(p, fund, ciks, classes, amended)
    for x in (got.classes, got.reported, got.carried):
        liq = np.where(np.isfinite(x), np.nan_to_num(dv), -1.0)
        company_best(p, x, liq, np.isfinite(p.close))
        mc = np.where(np.isfinite(mc), mc, x)
    return mc


def line_market_cap(p, fund: pl.DataFrame, ciks=None, classes=None) -> np.ndarray:
    """Shares times the line's own close, NaN where no count gives a credible figure. The
    count is the first credible one (``veyra.sec.caps``) of the cover-page count, the
    balance-sheet count and weighted-average basic shares, each carried through later splits."""
    return _settled(p, fund, ciks, classes).reported


BLOCK = 500  # lines settled at a time, to bound memory


def _settled(p, fund: pl.DataFrame, ciks, classes, amended: pl.DataFrame | None = None):
    """``caps.settle`` of the counts in ``fund``."""
    from veyra.sec import caps

    fund = fund.filter(pl.col("item").is_in(SHARE_ITEMS))
    ciks = p.cik if ciks is None else ciks
    out = caps.Settled(*(np.full(p.ret.shape, np.nan) for _ in caps.Settled._fields))
    split = caps.share_splits(p.split, p.dates, p.ids)
    for a in range(0, p.ret.shape[1], BLOCK):
        cols = slice(a, a + BLOCK)
        counts = [asof(fund, item, p.dates, ciks[cols], stale=SHARES_STALE_DAYS, amended=amended)
                  for item in SHARE_ITEMS]  # fmt: skip
        if classes is not None:  # counts of a company with tracking stocks are not one stock's
            not_its = classes.grouped[:, cols]
            counts = [(np.where(not_its, np.nan, v), np.where(not_its, -1, s)) for v, s in counts]
        part = caps.settle(
            p.dates, p.close[:, cols].astype(np.float64),
            caps.mean_dv(p.dv[:, cols].astype(np.float64)), split[:, cols], counts,
            None if classes is None else (classes.mcap[:, cols], classes.since[:, cols],
                                          classes.pages[cols]),
        )  # fmt: skip
        for whole, x in zip(out, part, strict=True):
            whole[:, cols] = x
    return out
