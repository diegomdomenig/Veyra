"""Extended point-in-time fundamentals: accounting items beyond ``veyra.sec.fundamentals``.

An additive layer for the accounting-mechanism (FN) and capital-allocation (CA) ideas in
``docs/daily_ideas/fundamental_alt.md``: payables, deferred revenue and remaining performance
obligations, tax items, stock compensation, buybacks, issuance and debt flows, goodwill and
impairments, debt maturities, interest, leases and pensions. The existing tables are not
touched; this module reads the same raw company-facts files and reuses the existing build's
rules, so an item here behaves exactly like one in ``fundamentals.parquet``.

1. ``extract`` keeps the tags listed in ``ITEMS`` from 10-K and 10-Q filings (amendments and
   transition reports included): one row per reported value, **every vintage** (each filing
   of a period's value with its ``filed`` date), so restatements can be studied.
   -> ``data/clean/sec/facts_ext.parquet`` (the layout of ``facts.parquet``)
2. ``build`` applies ``veyra.sec.fundamentals``' rules: the first-reported value of each
   period wins (``first_reported``), whichever of the item's tags carried it; flows become
   3-month quarters (direct, year-to-date differences, or the annual figure minus three
   quarters: ``quarters``) and trailing-twelve-month sums or the annual figure (``ttm``),
   as ``<item>_q`` and ``<item>_ttm``; balance-sheet items are instants. Every observation
   is usable from the day after its filing date (``avail``).
   -> ``data/clean/sec/fundamentals_ext.parquet`` (cik, item, end, value, filed, avail)
3. ``panel_arrays`` lays items on a research panel through each security's CIK history,
   exactly as ``fundamentals.panel_arrays`` does (``fundamentals.asof``). Nothing is cached.

Item kinds: ``flow`` (durations), ``stock`` (instants), ``point`` (a balance reported either
as an instant or as a duration, dated at its end: the remaining buyback authorisation).
"""

from __future__ import annotations

import gzip
import json
import logging
import shutil
import tempfile
from concurrent.futures import ProcessPoolExecutor
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.sec import fundamentals as F
from veyra.sec.facts import FACTS_DIR, UNIVERSE

log = logging.getLogger(__name__)

CLEAN_DIR = F.CLEAN_DIR
FACTS_EXT_PATH = CLEAN_DIR / "facts_ext.parquet"
FUND_EXT_PATH = CLEAN_DIR / "fundamentals_ext.parquet"
REPORT_PATH = config.REPORTS_DIR / "fundamentals_ext.md"

G, USD, SH = F.G, F.USD, F.SH

# item -> (kind, [(taxonomy, tag, unit), ...] in order of preference), as ``fundamentals.ITEMS``
ITEMS: dict[str, tuple[str, list[tuple[str, str, str]]]] = {
    # ---- working capital and revenue backlog (FN1, FN2, FN3, FN6, FN7, FN8)
    "payables": ("stock", [
        (G, "AccountsPayableCurrent", USD),
        (G, "AccountsPayableTradeCurrent", USD),
    ]),
    "deferred_rev_cur": ("stock", [
        (G, "ContractWithCustomerLiabilityCurrent", USD),  # ASC 606 (2018 on)
        (G, "DeferredRevenueCurrent", USD),  # before
        (G, "DeferredRevenueAndCreditsCurrent", USD),
    ]),
    "deferred_rev_noncur": ("stock", [
        (G, "ContractWithCustomerLiabilityNoncurrent", USD),
        (G, "DeferredRevenueNoncurrent", USD),
        (G, "DeferredRevenueAndCreditsNoncurrent", USD),
    ]),
    "deferred_rev": ("stock", [
        (G, "ContractWithCustomerLiability", USD),
        (G, "DeferredRevenue", USD),
        (G, "DeferredRevenueAndCredits", USD),
    ]),
    "rpo": ("stock", [(G, "RevenueRemainingPerformanceObligation", USD)]),
    "allowance_doubtful": ("stock", [
        (G, "AllowanceForDoubtfulAccountsReceivableCurrent", USD),
        (G, "AllowanceForDoubtfulAccountsReceivable", USD),
    ]),
    "warranty": ("stock", [
        (G, "ProductWarrantyAccrual", USD),
        (G, "StandardProductWarrantyAccrual", USD),
        (G, "ProductWarrantyAccrualClassifiedCurrent", USD),
    ]),
    "inv_raw": ("stock", [
        (G, "InventoryRawMaterials", USD),
        (G, "InventoryRawMaterialsNetOfReserves", USD),
        (G, "InventoryRawMaterialsAndSupplies", USD),
        (G, "InventoryRawMaterialsAndSuppliesNetOfReserves", USD),
    ]),
    "inv_wip": ("stock", [
        (G, "InventoryWorkInProcess", USD),
        (G, "InventoryWorkInProcessNetOfReserves", USD),
    ]),
    "inv_fg": ("stock", [
        (G, "InventoryFinishedGoods", USD),
        (G, "InventoryFinishedGoodsNetOfReserves", USD),
    ]),
    # ---- income taxes (FN4, FN5, FN16)
    "tax_expense": ("flow", [
        (G, "IncomeTaxExpenseBenefit", USD),
        (G, "IncomeTaxExpenseBenefitContinuingOperations", USD),
    ]),
    "pretax_income": ("flow", [
        (G, "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments", USD),
        (G, "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest", USD),
    ]),
    "tax_current": ("flow", [(G, "CurrentIncomeTaxExpenseBenefit", USD)]),
    "tax_deferred": ("flow", [(G, "DeferredIncomeTaxExpenseBenefit", USD)]),
    "taxes_paid": ("flow", [
        (G, "IncomeTaxesPaidNet", USD),
        (G, "IncomeTaxesPaid", USD),
    ]),
    "tax_payable": ("stock", [
        (G, "AccruedIncomeTaxesCurrent", USD),
        (G, "TaxesPayableCurrent", USD),
    ]),
    "dta_gross": ("stock", [(G, "DeferredTaxAssetsGross", USD)]),
    "dta_valuation_allowance": ("stock", [(G, "DeferredTaxAssetsValuationAllowance", USD)]),
    "unrecognized_tax_benefits": ("stock", [(G, "UnrecognizedTaxBenefits", USD)]),
    # ---- stock compensation, payout and financing (CA1, CA4, CA6, CA13, CA14, FN11)
    # Two items, not one fallback chain: the cash-flow add-back is year-to-date and the note
    # is often 3-month, so a chain would alternate tags quarter by quarter (31% of quarters)
    # and the two can differ (capitalised compensation, tax effects).
    "sbc": ("flow", [(G, "ShareBasedCompensation", USD)]),  # cash-flow add-back
    "sbc_expense": ("flow", [(G, "AllocatedShareBasedCompensationExpense", USD)]),  # note
    "buyback": ("flow", [
        (G, "PaymentsForRepurchaseOfCommonStock", USD),
        (G, "PaymentsForRepurchaseOfEquity", USD),
    ]),
    "buyback_shares": ("flow", [
        (G, "TreasuryStockSharesAcquired", SH),
        (G, "StockRepurchasedDuringPeriodShares", SH),
        (G, "StockRepurchasedAndRetiredDuringPeriodShares", SH),
    ]),
    "buyback_auth_left": ("point", [
        (G, "StockRepurchaseProgramRemainingAuthorizedRepurchaseAmount1", USD),
        (G, "StockRepurchaseProgramRemainingAuthorizedRepurchaseAmount", USD),
    ]),
    "equity_issued": ("flow", [(G, "ProceedsFromIssuanceOfCommonStock", USD)]),
    "option_proceeds": ("flow", [
        (G, "ProceedsFromStockOptionsExercised", USD),
        (G, "ProceedsFromIssuanceOfSharesUnderIncentiveAndShareBasedCompensationPlansIncludingStockOptions", USD),
        (G, "ProceedsFromStockPlans", USD),
        (G, "ProceedsFromIssuanceOfSharesUnderIncentiveAndShareBasedCompensationPlans", USD),
    ]),
    "debt_issued": ("flow", [
        (G, "ProceedsFromIssuanceOfLongTermDebt", USD),
        (G, "ProceedsFromIssuanceOfDebt", USD),
        (G, "ProceedsFromIssuanceOfSeniorLongTermDebt", USD),
    ]),
    "debt_repaid": ("flow", [
        (G, "RepaymentsOfLongTermDebt", USD),
        (G, "RepaymentsOfDebt", USD),
    ]),
    "acquisitions": ("flow", [
        (G, "PaymentsToAcquireBusinessesNetOfCashAcquired", USD),
        (G, "PaymentsToAcquireBusinessesGross", USD),
    ]),
    # ---- acquired assets, write-downs, depreciation, liquidity (EV3, EV4, EV5, CA9)
    "goodwill": ("stock", [(G, "Goodwill", USD)]),
    "intangibles": ("stock", [
        (G, "IntangibleAssetsNetExcludingGoodwill", USD),
        (G, "FiniteLivedIntangibleAssetsNet", USD),
    ]),
    "goodwill_impairment": ("flow", [(G, "GoodwillImpairmentLoss", USD)]),
    "asset_impairment": ("flow", [
        (G, "AssetImpairmentCharges", USD),
        (G, "ImpairmentOfLongLivedAssetsHeldForUse", USD),
    ]),
    "restructuring": ("flow", [(G, "RestructuringCharges", USD)]),
    "dna": ("flow", [
        (G, "DepreciationDepletionAndAmortization", USD),
        (G, "DepreciationAndAmortization", USD),
        (G, "DepreciationAmortizationAndAccretionNet", USD),
    ]),
    "st_investments": ("stock", [
        (G, "ShortTermInvestments", USD),
        (G, "MarketableSecuritiesCurrent", USD),
        (G, "AvailableForSaleSecuritiesCurrent", USD),
    ]),
    # ---- debt, maturities and interest (FN12)
    "debt_current": ("stock", [
        (G, "DebtCurrent", USD),
        (G, "LongTermDebtCurrent", USD),
        (G, "LongTermDebtAndCapitalLeaseObligationsCurrent", USD),
    ]),
    "debt_due_1y": ("stock", [
        (G, "LongTermDebtMaturitiesRepaymentsOfPrincipalInNextTwelveMonths", USD),
        (G, "LongTermDebtAndCapitalLeaseObligationsRepaymentsOfPrincipalInNextTwelveMonths", USD),
    ]),
    "debt_due_2y": ("stock", [
        (G, "LongTermDebtMaturitiesRepaymentsOfPrincipalInYearTwo", USD),
        (G, "LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalInYearTwo", USD),
    ]),
    "debt_due_3y": ("stock", [
        (G, "LongTermDebtMaturitiesRepaymentsOfPrincipalInYearThree", USD),
        (G, "LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalInYearThree", USD),
    ]),
    "debt_due_4y": ("stock", [
        (G, "LongTermDebtMaturitiesRepaymentsOfPrincipalInYearFour", USD),
        (G, "LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalInYearFour", USD),
    ]),
    "debt_due_5y": ("stock", [
        (G, "LongTermDebtMaturitiesRepaymentsOfPrincipalInYearFive", USD),
        (G, "LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalInYearFive", USD),
    ]),
    "debt_due_after5y": ("stock", [
        (G, "LongTermDebtMaturitiesRepaymentsOfPrincipalAfterYearFive", USD),
        (G, "LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalAfterYearFive", USD),
    ]),
    "interest_expense": ("flow", [
        (G, "InterestExpense", USD),
        (G, "InterestAndDebtExpense", USD),
        (G, "InterestExpenseDebt", USD),
    ]),
    "interest_paid": ("flow", [
        (G, "InterestPaidNet", USD),
        (G, "InterestPaid", USD),
    ]),
    # ---- off-balance-sheet obligations (FN15)
    "lease_commitments": ("stock", [
        (G, "OperatingLeasesFutureMinimumPaymentsDue", USD),  # ASC 840, before 2019
        (G, "LesseeOperatingLeaseLiabilityPaymentsDue", USD),  # ASC 842, 2019 on
    ]),
    "op_lease_liab": ("stock", [(G, "OperatingLeaseLiability", USD)]),  # ASC 842, 2019 on
    "pension_liab": ("stock", [
        (G, "PensionAndOtherPostretirementDefinedBenefitPlansLiabilitiesNoncurrent", USD),
        (G, "DefinedBenefitPensionPlanLiabilitiesNoncurrent", USD),
        (G, "PensionAndOtherPostretirementAndPostemploymentBenefitPlansLiabilitiesNoncurrent", USD),
    ]),
}  # fmt: skip

KINDS = ("flow", "stock", "point")
OUT_SCHEMA = {
    "cik": pl.String, "item": pl.String, "end": pl.Date, "value": pl.Float64,
    "filed": pl.Date, "avail": pl.Date,
}  # fmt: skip


def output_items(items: dict = ITEMS) -> list[str]:
    """Item names as they appear in the built table (flows as ``_q`` and ``_ttm``)."""
    out = []
    for name, (kind, _) in items.items():
        out += [f"{name}_q", f"{name}_ttm"] if kind == "flow" else [name]
    return out


# --------------------------------------------------------------------------- 1. extract


def _wanted(items: dict) -> dict[tuple[str, str], list[tuple[str, int, str]]]:
    out: dict[tuple[str, str], list[tuple[str, int, str]]] = {}
    for item, (_, tags) in items.items():
        for prio, (tax, tag, unit) in enumerate(tags):
            out.setdefault((tax, tag), []).append((item, prio, unit))
    return out


def parse_document(doc: dict, cik: str, items: dict = ITEMS) -> list[dict]:
    """Rows for the tags in ``items`` from one company-facts document (every filing of every
    value, as ``fundamentals.parse_document`` does for its own items)."""
    rows = []
    facts = doc.get("facts") or {}
    for (tax, tag), uses in _wanted(items).items():
        node = (facts.get(tax) or {}).get(tag)
        if not node:
            continue
        units = node.get("units") or {}
        for item, prio, unit in uses:
            for f in units.get(unit) or []:
                if f.get("form") not in F.FORMS or f.get("val") is None:
                    continue
                rows.append(
                    {"cik": cik, "item": item, "prio": prio, "tag": tag,
                     "start": f.get("start"), "end": f["end"], "val": float(f["val"]),
                     "form": f["form"], "accn": f.get("accn"), "filed": f["filed"]}
                )  # fmt: skip
    return rows


def _parse_file(path: Path) -> pl.DataFrame:
    with gzip.open(path, "rb") as fh:
        doc = json.loads(fh.read())
    return F.to_frame(parse_document(doc, path.name[3:13]))


def extract(workers: int = 2, chunk: int = 250) -> int:
    """Parse every company-facts file, ``chunk`` files at a time (so memory stays small),
    into ``facts_ext.parquet``, sorted by CIK. Returns the row count."""
    files = sorted(FACTS_DIR.glob("CIK*.json.gz"))
    log.info("extracting %d items from %d company-facts files", len(ITEMS), len(files))
    tmp = Path(tempfile.mkdtemp(prefix=".facts_ext_", dir=CLEAN_DIR))
    try:
        parts = []
        with ProcessPoolExecutor(max_workers=workers) as ex:
            for i in range(0, len(files), chunk):
                frames = list(ex.map(_parse_file, files[i : i + chunk], chunksize=8))
                part = tmp / f"part{i:06d}.parquet"
                pl.concat(frames).sort("cik", maintain_order=True).write_parquet(part)
                parts.append(part)
        out = tmp / "facts_ext.parquet"
        if parts:
            pl.scan_parquet(parts).sink_parquet(out, compression="zstd", row_group_size=200_000)
        else:
            F.to_frame([]).write_parquet(out)
        out.replace(FACTS_EXT_PATH)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    n = pl.scan_parquet(FACTS_EXT_PATH).select(pl.len()).collect().item()
    log.info("facts_ext: %d rows", n)
    return n


# --------------------------------------------------------------------------- 2. build


def build_frame(facts: pl.DataFrame, items: dict = ITEMS) -> pl.DataFrame:
    """Dated observations (``OUT_SCHEMA``) from extracted facts, by the rules of
    ``veyra.sec.fundamentals.build``: first-reported values, 3-month quarters and TTM sums
    for flows, instants for stocks, usable from the day after filing."""
    if facts.is_empty():
        return pl.DataFrame(schema=OUT_SCHEMA)
    kinds = {k: v[0] for k, v in items.items()}
    fr = F.first_reported(facts).with_columns(pl.col("item").replace_strict(kinds).alias("kind"))
    out = []

    flows = fr.filter((pl.col("kind") == "flow") & pl.col("start").is_not_null())
    q = F.quarters(flows.drop("kind"))
    out.append(q.with_columns(pl.col("item") + "_q"))
    out.append(F.ttm(q, flows.drop("kind")).with_columns(pl.col("item") + "_ttm"))

    stocks = fr.filter((pl.col("kind") == "stock") & pl.col("start").is_null())
    out.append(stocks.select("cik", "item", "end", pl.col("val").alias("value"), "filed"))

    # a balance some filers tag as an instant and others as a duration ending on the date:
    # the first filed wins, then the instant, then the shortest duration
    points = (
        fr.filter(pl.col("kind") == "point")
        .with_columns((pl.col("end") - pl.col("start")).dt.total_days().fill_null(-1).alias("d"))
        .sort("filed", "d")
        .unique(["cik", "item", "end"], keep="first", maintain_order=True)
    )
    out.append(points.select("cik", "item", "end", pl.col("val").alias("value"), "filed"))

    return (
        pl.concat([o.select("cik", "item", "end", "value", "filed") for o in out])
        .with_columns((pl.col("filed") + timedelta(days=1)).alias("avail"))
        .sort("cik", "item", "end")
        .cast(OUT_SCHEMA)
    )


def build(facts: pl.DataFrame | None = None, write: bool = True, ciks_per_chunk: int = 250):
    """The extended fundamentals table from ``facts`` (default: ``facts_ext.parquet``, read
    ``ciks_per_chunk`` companies at a time; every step is per company)."""
    if facts is not None:
        df = build_frame(facts)
    else:
        lf = pl.scan_parquet(FACTS_EXT_PATH)
        ciks = lf.select(pl.col("cik").unique()).collect()["cik"].sort().to_list()
        frames = []
        for i in range(0, len(ciks), ciks_per_chunk):
            part = ciks[i : i + ciks_per_chunk]
            frames.append(build_frame(lf.filter(pl.col("cik").is_in(part)).collect()))
        df = pl.concat(frames) if frames else pl.DataFrame(schema=OUT_SCHEMA)
    if write:
        write_parquet_atomic(df, FUND_EXT_PATH)
        log.info("fundamentals_ext: %d observations, %d companies", df.height, df["cik"].n_unique())
    return df


# --------------------------------------------------------------------------- 3. panel


def load(items: list[str] | None = None) -> pl.DataFrame:
    """The built table, only ``items`` if given."""
    lf = pl.scan_parquet(FUND_EXT_PATH)
    if items is not None:
        lf = lf.filter(pl.col("item").is_in(items))
    return lf.collect()


def panel_arrays(p, items: list[str], fund: pl.DataFrame | None = None, ciks=None):
    """Items as dense (T, N) arrays on panel ``p``: at each session the value of the latest
    period available by then, NaN when that period ended over ``fundamentals.STALE_DAYS``
    earlier (``fundamentals.asof``, through every CIK each security filed under)."""
    from veyra.sec import ciks as cik_hist

    fund = load(items) if fund is None else fund
    ciks = cik_hist.for_ids(p.ids) if ciks is None else ciks
    return {it: F.asof(fund, it, p.dates, ciks)[0] for it in items}


# --------------------------------------------------------------------------- coverage

COVERAGE_LAST = date(2019, 12, 31)  # research window: coverage never looks past this


def coverage(
    fund: pl.DataFrame | None = None,
    items: list[str] | None = None,
    first_year: int = 2010,
    last_year: int = 2019,
) -> pl.DataFrame:
    """Share of universe member-months with a value of each item, by year: at each monthly
    formation date, members whose latest available period (``fundamentals.asof``, the panel
    rule, 500-day staleness) has a value. Dates after 2019-12-31 are never used."""
    from veyra.sec import ciks as cik_hist

    last = min(date(last_year, 12, 31), COVERAGE_LAST)
    u = (
        pl.read_parquet(UNIVERSE, columns=["formation_date", "security_id", "member"])
        .filter(
            pl.col("member")
            & (pl.col("formation_date") >= date(first_year, 1, 1))
            & (pl.col("formation_date") <= last)
        )
        .unique(["formation_date", "security_id"])
    )
    dates = sorted(u["formation_date"].unique().to_list())
    ids = sorted(u["security_id"].unique().to_list())
    di = {d: i for i, d in enumerate(dates)}
    ii = {s: j for j, s in enumerate(ids)}
    mask = np.zeros((len(dates), len(ids)), bool)
    mask[[di[d] for d in u["formation_date"]], [ii[s] for s in u["security_id"]]] = True
    years = np.array([d.year for d in dates])
    d64 = np.array(dates, dtype="datetime64[D]")
    ciks = cik_hist.for_ids(ids)
    if fund is None:
        fund = pl.scan_parquet(FUND_EXT_PATH).filter(pl.col("avail") <= last).collect()
    else:
        fund = fund.filter(pl.col("avail") <= last)
    items = output_items() if items is None else items
    rows = []
    for it in items:
        v, _ = F.asof(fund, it, d64, ciks)
        have = np.isfinite(v) & mask
        row = {"item": it}
        for y in range(first_year, last_year + 1):
            m = years == y
            row[str(y)] = float(have[m].sum() / max(mask[m].sum(), 1))
        rows.append(row)
    return pl.DataFrame(rows)


# --------------------------------------------------------------------------- report

THEMES = {
    "Working capital and backlog": [
        "payables", "deferred_rev_cur", "deferred_rev_noncur", "deferred_rev", "rpo",
        "allowance_doubtful", "warranty", "inv_raw", "inv_wip", "inv_fg",
    ],
    "Income taxes": [
        "tax_expense", "pretax_income", "tax_current", "tax_deferred", "taxes_paid",
        "tax_payable", "dta_gross", "dta_valuation_allowance", "unrecognized_tax_benefits",
    ],
    "Stock compensation, payout and financing": [
        "sbc", "sbc_expense", "buyback", "buyback_shares", "buyback_auth_left", "equity_issued",
        "option_proceeds", "debt_issued", "debt_repaid", "acquisitions",
    ],
    "Acquired assets, write-downs, depreciation, liquidity": [
        "goodwill", "intangibles", "goodwill_impairment", "asset_impairment", "restructuring",
        "dna", "st_investments",
    ],
    "Debt, maturities and interest": [
        "debt_current", "debt_due_1y", "debt_due_2y", "debt_due_3y", "debt_due_4y",
        "debt_due_5y", "debt_due_after5y", "interest_expense", "interest_paid",
    ],
    "Leases and pensions": ["lease_commitments", "op_lease_liab", "pension_liab"],
}  # fmt: skip

NOTES = {
    "deferred_rev_cur": "ASC 606 renamed deferred revenue to contract liabilities in 2018 and "
    "changed some balances on adoption: compare like with like across 2018",
    "deferred_rev_noncur": "as `deferred_rev_cur`",
    "deferred_rev": "total tag; rare before 2018 (most firms tag only the current part)",
    "rpo": "ASC 606 disclosure, 2018 on only",
    "warranty": "sparse, sector-specific (hardware, autos, industrials)",
    "inv_raw": "manufacturers; gross and net-of-reserve tags mixed",
    "inv_wip": "as `inv_raw`",
    "inv_fg": "as `inv_raw`",
    "tax_current": "10-K footnote: use `_ttm` (the fiscal-year figure); `_q` is rare",
    "tax_deferred": "quarterly where it is in the cash-flow statement, else annual",
    "taxes_paid": "supplemental cash-flow disclosure, often annual only; refunds are negative",
    "tax_payable": "`TaxesPayableCurrent` may include non-income taxes",
    "dta_gross": "annual (10-K tax footnote)",
    "dta_valuation_allowance": "annual (10-K tax footnote)",
    "unrecognized_tax_benefits": "annual (10-K tax footnote)",
    "sbc": "cash-flow add-back; `sbc_expense` (the note) fills about 7-10 more points",
    "sbc_expense": "pre-tax expense from the note; can differ from `sbc`",
    "buyback_shares": "share counts, not dollars",
    "buyback_auth_left": "dated at its end whether tagged as an instant or a duration",
    "equity_issued": "tagged only by firms that issued: missing mostly means none",
    "acquisitions": "event item: zero or missing in most quarters",
    "goodwill_impairment": "event item: missing usually means no charge",
    "asset_impairment": "event item: missing usually means no charge",
    "restructuring": "event item: missing usually means no charge",
    "intangibles": "total excluding goodwill, else finite-lived only",
    "debt_current": "`DebtCurrent` (with short-term borrowings) else current maturities "
    "of long-term debt",
    "debt_due_1y": "maturity table, mostly annual (10-K); `debt_due_*` likewise",
    "interest_paid": "supplemental cash-flow disclosure, often annual only",
    "lease_commitments": "undiscounted minimum payments: ASC 840 table before 2019, ASC 842 "
    "maturity table from 2019 (not identical)",
    "op_lease_liab": "ASC 842 balance, 2019 on only",
    "pension_liab": "recognised non-current liability; plans tagged only by plan "
    "(dimensions) are missing",
}

LEFT_OUT = [
    "pension funded status (`DefinedBenefitPlanFundedStatusOfPlan`): about 10% of companies "
    "a year, most tag it only by plan; `pension_liab` is the usable proxy",
    "revolver headroom (`LineOfCreditFacilityRemainingBorrowingCapacity`): about 15%, mostly "
    "by facility (dimensions), which company facts leave out",
    "short-term debt and commercial paper flows (`ProceedsFromRepaymentsOfShortTermDebt`): "
    "about 16%",
    "excess tax benefit of stock compensation: abolished by ASU 2016-09 (2017)",
    "employee counts (`dei:EntityNumberOfEmployees`): not tagged by these filers before 2020",
    "shares outstanding, dividends paid, capex, R&D, SG&A, inventory, receivables: already in "
    "`fundamentals.parquet` (`shares_out`, `shares_bs`, `dividends_paid_*`, ...)",
]

REFERENCE_ITEMS = ("assets", "revenue_q", "revenue_ttm")  # from fundamentals.parquet


def _pct(x: float) -> str:
    return f"{100 * x:.0f}"


def write_report(path: Path | None = None) -> Path:
    """Items x years coverage of universe member-months, 2010-2019, as markdown."""
    path = REPORT_PATH if path is None else path
    cov = coverage()
    ref = coverage(
        fund=pl.scan_parquet(F.FUND_PATH).filter(pl.col("item").is_in(REFERENCE_ITEMS)).collect(),
        items=list(REFERENCE_ITEMS),
    )
    years = [c for c in cov.columns if c != "item"]
    byname = {r["item"]: r for r in pl.concat([ref, cov]).iter_rows(named=True)}
    fund = pl.scan_parquet(FUND_EXT_PATH)
    n_rows = fund.select(pl.len()).collect().item()
    n_ciks = fund.select(pl.col("cik").n_unique()).collect().item()
    head = "| item | kind | " + " | ".join(years) + " |"
    sep = "|---|---|" + "---|" * len(years)

    def line(name: str, kind: str) -> str:
        r = byname[name]
        return f"| `{name}` | {kind} | " + " | ".join(_pct(r[y]) for y in years) + " |"

    out = [
        "# Extended fundamentals: coverage",
        "",
        "`data/clean/sec/fundamentals_ext.parquet` (`veyra.sec.fundamentals_ext`, "
        "`uv run veyra sec fundamentals-ext`): "
        f"{len(ITEMS)} items from raw SEC company facts, {n_rows:,} dated observations, "
        f"{n_ciks:,} companies. Point in time by the rules of `fundamentals.parquet`: first "
        "reported value of each period, usable the day after filing; flows as 3-month "
        "quarters (`_q`) and trailing twelve months (`_ttm`).",
        "",
        "**Coverage** is the share of universe member-months (members at each monthly "
        "formation date, every line of a company counted) whose latest available period, by "
        "the panel rule (`fundamentals.asof`: through each security's CIK history, missing "
        "once the period ended over 500 days earlier), has a value. Only dates up to "
        "2019-12-31 are used. 2010-2011 are low for every note item because XBRL tagging of "
        "the notes was phased in (detailed note tagging began in each filer's second XBRL "
        "year, 2010 to 2012 by filer size) and 2010 is also thin for the existing items.",
        "",
        "## Reference: items of `fundamentals.parquet`",
        "",
        head,
        sep,
        *[line(n, "stock" if n == "assets" else "flow") for n in REFERENCE_ITEMS],
    ]
    for theme, names in THEMES.items():
        out += ["", f"## {theme}", "", head, sep]
        for n in names:
            kind = ITEMS[n][0]
            for o in output_items({n: ITEMS[n]}):
                out.append(line(o, kind))
    out += ["", "## Tags and notes", "", "| item | tags, in order of preference | notes |",
            "|---|---|---|"]  # fmt: skip
    for names in THEMES.values():
        for n in names:
            tags = ", ".join(f"`{t}`" for _, t, _ in ITEMS[n][1])
            out.append(f"| `{n}` | {tags} | {NOTES.get(n, '')} |")
    out += ["", "## Left out", "", *[f"- {x}" for x in LEFT_OUT]]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return path
