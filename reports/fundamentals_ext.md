# Extended fundamentals: coverage

`data/clean/sec/fundamentals_ext.parquet` (`veyra.sec.fundamentals_ext`, `uv run veyra sec fundamentals-ext`): 48 items from raw SEC company facts, 3,011,496 dated observations, 2,398 companies. Point in time by the rules of `fundamentals.parquet`: first reported value of each period, usable the day after filing; flows as 3-month quarters (`_q`) and trailing twelve months (`_ttm`).

**Coverage** is the share of universe member-months (members at each monthly formation date, every line of a company counted) whose latest available period, by the panel rule (`fundamentals.asof`: through each security's CIK history, missing once the period ended over 500 days earlier), has a value. Only dates up to 2019-12-31 are used. 2010-2011 are low for every note item because XBRL tagging of the notes was phased in (detailed note tagging began in each filer's second XBRL year, 2010 to 2012 by filer size) and 2010 is also thin for the existing items.

## Reference: items of `fundamentals.parquet`

| item | kind | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `assets` | stock | 59 | 86 | 89 | 90 | 90 | 91 | 92 | 92 | 92 | 92 |
| `revenue_q` | flow | 55 | 79 | 81 | 82 | 83 | 84 | 84 | 84 | 87 | 90 |
| `revenue_ttm` | flow | 31 | 67 | 80 | 82 | 84 | 84 | 84 | 84 | 85 | 89 |

## Working capital and backlog

| item | kind | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `payables` | stock | 42 | 67 | 73 | 74 | 75 | 76 | 76 | 76 | 76 | 76 |
| `deferred_rev_cur` | stock | 13 | 23 | 28 | 30 | 31 | 32 | 33 | 33 | 39 | 46 |
| `deferred_rev_noncur` | stock | 7 | 13 | 15 | 16 | 16 | 17 | 18 | 17 | 22 | 26 |
| `deferred_rev` | stock | 1 | 5 | 8 | 8 | 8 | 9 | 8 | 8 | 23 | 35 |
| `rpo` | stock | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 26 |
| `allowance_doubtful` | stock | 26 | 51 | 62 | 64 | 64 | 64 | 64 | 65 | 65 | 65 |
| `warranty` | stock | 3 | 12 | 18 | 19 | 19 | 18 | 17 | 17 | 17 | 17 |
| `inv_raw` | stock | 8 | 24 | 35 | 35 | 34 | 33 | 33 | 34 | 33 | 32 |
| `inv_wip` | stock | 6 | 20 | 29 | 29 | 29 | 28 | 28 | 28 | 28 | 27 |
| `inv_fg` | stock | 9 | 26 | 37 | 38 | 38 | 37 | 36 | 36 | 36 | 35 |

## Income taxes

| item | kind | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `tax_expense_q` | flow | 57 | 85 | 88 | 89 | 89 | 90 | 90 | 91 | 91 | 91 |
| `tax_expense_ttm` | flow | 34 | 74 | 87 | 89 | 89 | 90 | 91 | 91 | 91 | 92 |
| `pretax_income_q` | flow | 44 | 70 | 80 | 82 | 85 | 86 | 87 | 87 | 88 | 88 |
| `pretax_income_ttm` | flow | 24 | 56 | 78 | 82 | 84 | 86 | 87 | 88 | 88 | 89 |
| `tax_current_q` | flow | 3 | 4 | 5 | 5 | 5 | 5 | 5 | 4 | 4 | 3 |
| `tax_current_ttm` | flow | 3 | 29 | 65 | 71 | 71 | 73 | 73 | 73 | 74 | 75 |
| `tax_deferred_q` | flow | 30 | 55 | 56 | 53 | 51 | 52 | 52 | 51 | 51 | 51 |
| `tax_deferred_ttm` | flow | 25 | 64 | 81 | 83 | 84 | 85 | 85 | 84 | 84 | 85 |
| `taxes_paid_q` | flow | 17 | 37 | 44 | 45 | 46 | 46 | 47 | 47 | 46 | 47 |
| `taxes_paid_ttm` | flow | 19 | 59 | 83 | 86 | 86 | 87 | 87 | 87 | 87 | 87 |
| `tax_payable` | stock | 26 | 44 | 52 | 53 | 53 | 52 | 51 | 51 | 51 | 49 |
| `dta_gross` | stock | 1 | 24 | 57 | 63 | 65 | 67 | 68 | 70 | 72 | 72 |
| `dta_valuation_allowance` | stock | 1 | 25 | 57 | 65 | 72 | 75 | 77 | 79 | 80 | 80 |
| `unrecognized_tax_benefits` | stock | 5 | 39 | 77 | 81 | 82 | 83 | 83 | 83 | 83 | 83 |

## Stock compensation, payout and financing

| item | kind | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `sbc_q` | flow | 36 | 66 | 70 | 70 | 72 | 73 | 73 | 74 | 75 | 75 |
| `sbc_ttm` | flow | 24 | 59 | 72 | 73 | 75 | 77 | 77 | 77 | 78 | 78 |
| `sbc_expense_q` | flow | 4 | 18 | 32 | 36 | 37 | 38 | 38 | 38 | 38 | 39 |
| `sbc_expense_ttm` | flow | 1 | 18 | 41 | 50 | 51 | 53 | 54 | 55 | 56 | 57 |
| `buyback_q` | flow | 35 | 55 | 61 | 63 | 65 | 66 | 68 | 68 | 67 | 67 |
| `buyback_ttm` | flow | 27 | 52 | 61 | 64 | 66 | 67 | 69 | 69 | 67 | 69 |
| `buyback_shares_q` | flow | 3 | 16 | 31 | 32 | 33 | 33 | 34 | 33 | 31 | 33 |
| `buyback_shares_ttm` | flow | 1 | 16 | 33 | 35 | 36 | 37 | 37 | 37 | 36 | 36 |
| `buyback_auth_left` | point | 0 | 4 | 17 | 21 | 22 | 23 | 22 | 23 | 22 | 23 |
| `equity_issued_q` | flow | 17 | 27 | 27 | 25 | 26 | 27 | 27 | 26 | 25 | 24 |
| `equity_issued_ttm` | flow | 13 | 25 | 28 | 27 | 27 | 27 | 28 | 28 | 27 | 26 |
| `option_proceeds_q` | flow | 25 | 47 | 50 | 51 | 52 | 51 | 49 | 48 | 47 | 47 |
| `option_proceeds_ttm` | flow | 18 | 43 | 54 | 55 | 56 | 56 | 53 | 53 | 56 | 56 |
| `debt_issued_q` | flow | 23 | 35 | 41 | 45 | 47 | 49 | 49 | 50 | 47 | 46 |
| `debt_issued_ttm` | flow | 20 | 36 | 43 | 48 | 52 | 53 | 54 | 54 | 53 | 51 |
| `debt_repaid_q` | flow | 23 | 38 | 42 | 44 | 45 | 46 | 48 | 46 | 47 | 46 |
| `debt_repaid_ttm` | flow | 18 | 34 | 42 | 45 | 46 | 47 | 49 | 47 | 47 | 47 |
| `acquisitions_q` | flow | 25 | 41 | 46 | 48 | 49 | 52 | 54 | 53 | 52 | 52 |
| `acquisitions_ttm` | flow | 21 | 41 | 48 | 51 | 53 | 56 | 57 | 58 | 58 | 57 |

## Acquired assets, write-downs, depreciation, liquidity

| item | kind | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `goodwill` | stock | 47 | 70 | 75 | 76 | 77 | 78 | 78 | 79 | 80 | 81 |
| `intangibles` | stock | 34 | 58 | 65 | 67 | 69 | 71 | 72 | 71 | 73 | 75 |
| `goodwill_impairment_q` | flow | 3 | 5 | 9 | 10 | 12 | 12 | 14 | 14 | 15 | 15 |
| `goodwill_impairment_ttm` | flow | 4 | 12 | 19 | 20 | 23 | 27 | 30 | 32 | 33 | 34 |
| `asset_impairment_q` | flow | 7 | 15 | 18 | 19 | 20 | 19 | 21 | 23 | 23 | 22 |
| `asset_impairment_ttm` | flow | 6 | 17 | 24 | 27 | 29 | 28 | 31 | 33 | 33 | 32 |
| `restructuring_q` | flow | 12 | 19 | 22 | 25 | 27 | 27 | 28 | 29 | 28 | 27 |
| `restructuring_ttm` | flow | 6 | 16 | 21 | 25 | 27 | 26 | 28 | 30 | 30 | 28 |
| `dna_q` | flow | 38 | 65 | 70 | 71 | 72 | 74 | 74 | 74 | 74 | 74 |
| `dna_ttm` | flow | 24 | 56 | 71 | 75 | 76 | 78 | 79 | 79 | 79 | 79 |
| `st_investments` | stock | 21 | 32 | 32 | 31 | 31 | 31 | 31 | 31 | 31 | 30 |

## Debt, maturities and interest

| item | kind | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `debt_current` | stock | 35 | 54 | 57 | 57 | 58 | 61 | 62 | 61 | 60 | 59 |
| `debt_due_1y` | stock | 1 | 23 | 46 | 51 | 52 | 54 | 54 | 53 | 53 | 53 |
| `debt_due_2y` | stock | 1 | 25 | 49 | 53 | 54 | 57 | 57 | 57 | 57 | 56 |
| `debt_due_3y` | stock | 1 | 25 | 48 | 53 | 54 | 56 | 57 | 56 | 57 | 56 |
| `debt_due_4y` | stock | 1 | 24 | 47 | 53 | 53 | 57 | 57 | 56 | 56 | 56 |
| `debt_due_5y` | stock | 1 | 24 | 46 | 50 | 52 | 55 | 55 | 55 | 55 | 54 |
| `debt_due_after5y` | stock | 1 | 19 | 37 | 41 | 43 | 46 | 46 | 47 | 48 | 47 |
| `interest_expense_q` | flow | 45 | 67 | 70 | 71 | 70 | 70 | 70 | 71 | 70 | 70 |
| `interest_expense_ttm` | flow | 26 | 61 | 73 | 75 | 75 | 75 | 75 | 75 | 74 | 74 |
| `interest_paid_q` | flow | 16 | 35 | 42 | 43 | 44 | 45 | 45 | 46 | 46 | 47 |
| `interest_paid_ttm` | flow | 18 | 57 | 78 | 81 | 82 | 84 | 84 | 84 | 84 | 84 |

## Leases and pensions

| item | kind | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `lease_commitments` | stock | 1 | 26 | 59 | 65 | 68 | 69 | 69 | 70 | 71 | 83 |
| `op_lease_liab` | stock | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 51 |
| `pension_liab` | stock | 14 | 23 | 30 | 31 | 30 | 31 | 31 | 31 | 30 | 29 |

## Tags and notes

| item | tags, in order of preference | notes |
|---|---|---|
| `payables` | `AccountsPayableCurrent`, `AccountsPayableTradeCurrent` |  |
| `deferred_rev_cur` | `ContractWithCustomerLiabilityCurrent`, `DeferredRevenueCurrent`, `DeferredRevenueAndCreditsCurrent` | ASC 606 renamed deferred revenue to contract liabilities in 2018 and changed some balances on adoption: compare like with like across 2018 |
| `deferred_rev_noncur` | `ContractWithCustomerLiabilityNoncurrent`, `DeferredRevenueNoncurrent`, `DeferredRevenueAndCreditsNoncurrent` | as `deferred_rev_cur` |
| `deferred_rev` | `ContractWithCustomerLiability`, `DeferredRevenue`, `DeferredRevenueAndCredits` | total tag; rare before 2018 (most firms tag only the current part) |
| `rpo` | `RevenueRemainingPerformanceObligation` | ASC 606 disclosure, 2018 on only |
| `allowance_doubtful` | `AllowanceForDoubtfulAccountsReceivableCurrent`, `AllowanceForDoubtfulAccountsReceivable` |  |
| `warranty` | `ProductWarrantyAccrual`, `StandardProductWarrantyAccrual`, `ProductWarrantyAccrualClassifiedCurrent` | sparse, sector-specific (hardware, autos, industrials) |
| `inv_raw` | `InventoryRawMaterials`, `InventoryRawMaterialsNetOfReserves`, `InventoryRawMaterialsAndSupplies`, `InventoryRawMaterialsAndSuppliesNetOfReserves` | manufacturers; gross and net-of-reserve tags mixed |
| `inv_wip` | `InventoryWorkInProcess`, `InventoryWorkInProcessNetOfReserves` | as `inv_raw` |
| `inv_fg` | `InventoryFinishedGoods`, `InventoryFinishedGoodsNetOfReserves` | as `inv_raw` |
| `tax_expense` | `IncomeTaxExpenseBenefit`, `IncomeTaxExpenseBenefitContinuingOperations` |  |
| `pretax_income` | `IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments`, `IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest` |  |
| `tax_current` | `CurrentIncomeTaxExpenseBenefit` | 10-K footnote: use `_ttm` (the fiscal-year figure); `_q` is rare |
| `tax_deferred` | `DeferredIncomeTaxExpenseBenefit` | quarterly where it is in the cash-flow statement, else annual |
| `taxes_paid` | `IncomeTaxesPaidNet`, `IncomeTaxesPaid` | supplemental cash-flow disclosure, often annual only; refunds are negative |
| `tax_payable` | `AccruedIncomeTaxesCurrent`, `TaxesPayableCurrent` | `TaxesPayableCurrent` may include non-income taxes |
| `dta_gross` | `DeferredTaxAssetsGross` | annual (10-K tax footnote) |
| `dta_valuation_allowance` | `DeferredTaxAssetsValuationAllowance` | annual (10-K tax footnote) |
| `unrecognized_tax_benefits` | `UnrecognizedTaxBenefits` | annual (10-K tax footnote) |
| `sbc` | `ShareBasedCompensation` | cash-flow add-back; `sbc_expense` (the note) fills about 7-10 more points |
| `sbc_expense` | `AllocatedShareBasedCompensationExpense` | pre-tax expense from the note; can differ from `sbc` |
| `buyback` | `PaymentsForRepurchaseOfCommonStock`, `PaymentsForRepurchaseOfEquity` |  |
| `buyback_shares` | `TreasuryStockSharesAcquired`, `StockRepurchasedDuringPeriodShares`, `StockRepurchasedAndRetiredDuringPeriodShares` | share counts, not dollars |
| `buyback_auth_left` | `StockRepurchaseProgramRemainingAuthorizedRepurchaseAmount1`, `StockRepurchaseProgramRemainingAuthorizedRepurchaseAmount` | dated at its end whether tagged as an instant or a duration |
| `equity_issued` | `ProceedsFromIssuanceOfCommonStock` | tagged only by firms that issued: missing mostly means none |
| `option_proceeds` | `ProceedsFromStockOptionsExercised`, `ProceedsFromIssuanceOfSharesUnderIncentiveAndShareBasedCompensationPlansIncludingStockOptions`, `ProceedsFromStockPlans`, `ProceedsFromIssuanceOfSharesUnderIncentiveAndShareBasedCompensationPlans` |  |
| `debt_issued` | `ProceedsFromIssuanceOfLongTermDebt`, `ProceedsFromIssuanceOfDebt`, `ProceedsFromIssuanceOfSeniorLongTermDebt` |  |
| `debt_repaid` | `RepaymentsOfLongTermDebt`, `RepaymentsOfDebt` |  |
| `acquisitions` | `PaymentsToAcquireBusinessesNetOfCashAcquired`, `PaymentsToAcquireBusinessesGross` | event item: zero or missing in most quarters |
| `goodwill` | `Goodwill` |  |
| `intangibles` | `IntangibleAssetsNetExcludingGoodwill`, `FiniteLivedIntangibleAssetsNet` | total excluding goodwill, else finite-lived only |
| `goodwill_impairment` | `GoodwillImpairmentLoss` | event item: missing usually means no charge |
| `asset_impairment` | `AssetImpairmentCharges`, `ImpairmentOfLongLivedAssetsHeldForUse` | event item: missing usually means no charge |
| `restructuring` | `RestructuringCharges` | event item: missing usually means no charge |
| `dna` | `DepreciationDepletionAndAmortization`, `DepreciationAndAmortization`, `DepreciationAmortizationAndAccretionNet` |  |
| `st_investments` | `ShortTermInvestments`, `MarketableSecuritiesCurrent`, `AvailableForSaleSecuritiesCurrent` |  |
| `debt_current` | `DebtCurrent`, `LongTermDebtCurrent`, `LongTermDebtAndCapitalLeaseObligationsCurrent` | `DebtCurrent` (with short-term borrowings) else current maturities of long-term debt |
| `debt_due_1y` | `LongTermDebtMaturitiesRepaymentsOfPrincipalInNextTwelveMonths`, `LongTermDebtAndCapitalLeaseObligationsRepaymentsOfPrincipalInNextTwelveMonths` | maturity table, mostly annual (10-K); `debt_due_*` likewise |
| `debt_due_2y` | `LongTermDebtMaturitiesRepaymentsOfPrincipalInYearTwo`, `LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalInYearTwo` |  |
| `debt_due_3y` | `LongTermDebtMaturitiesRepaymentsOfPrincipalInYearThree`, `LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalInYearThree` |  |
| `debt_due_4y` | `LongTermDebtMaturitiesRepaymentsOfPrincipalInYearFour`, `LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalInYearFour` |  |
| `debt_due_5y` | `LongTermDebtMaturitiesRepaymentsOfPrincipalInYearFive`, `LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalInYearFive` |  |
| `debt_due_after5y` | `LongTermDebtMaturitiesRepaymentsOfPrincipalAfterYearFive`, `LongTermDebtAndCapitalLeaseObligationsMaturitiesRepaymentsOfPrincipalAfterYearFive` |  |
| `interest_expense` | `InterestExpense`, `InterestAndDebtExpense`, `InterestExpenseDebt` |  |
| `interest_paid` | `InterestPaidNet`, `InterestPaid` | supplemental cash-flow disclosure, often annual only |
| `lease_commitments` | `OperatingLeasesFutureMinimumPaymentsDue`, `LesseeOperatingLeaseLiabilityPaymentsDue` | undiscounted minimum payments: ASC 840 table before 2019, ASC 842 maturity table from 2019 (not identical) |
| `op_lease_liab` | `OperatingLeaseLiability` | ASC 842 balance, 2019 on only |
| `pension_liab` | `PensionAndOtherPostretirementDefinedBenefitPlansLiabilitiesNoncurrent`, `DefinedBenefitPensionPlanLiabilitiesNoncurrent`, `PensionAndOtherPostretirementAndPostemploymentBenefitPlansLiabilitiesNoncurrent` | recognised non-current liability; plans tagged only by plan (dimensions) are missing |

## Left out

- pension funded status (`DefinedBenefitPlanFundedStatusOfPlan`): about 10% of companies a year, most tag it only by plan; `pension_liab` is the usable proxy
- revolver headroom (`LineOfCreditFacilityRemainingBorrowingCapacity`): about 15%, mostly by facility (dimensions), which company facts leave out
- short-term debt and commercial paper flows (`ProceedsFromRepaymentsOfShortTermDebt`): about 16%
- excess tax benefit of stock compensation: abolished by ASU 2016-09 (2017)
- employee counts (`dei:EntityNumberOfEmployees`): not tagged by these filers before 2020
- shares outstanding, dividends paid, capex, R&D, SG&A, inventory, receivables: already in `fundamentals.parquet` (`shares_out`, `shares_bs`, `dividends_paid_*`, ...)
