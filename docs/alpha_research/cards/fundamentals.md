# Data card: fundamentals (XBRL statements)

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/sec/fundamentals.py`, `fundamentals_ext.py`, `facts.py`, `fsds.py`, `src/veyra/research/fund.py`, `src/veyra/research/alphas/dx/_fn_data.py`) and the clean tables on 2026-12-16.*

> **Coverage note.** The SEC data is being extended from the top 1,000 to the top 2,000 stocks (December 2026). The company-facts tables (sections 1-4) already cover the top 2,000. The segment and share-class tables (sections 5-6) still cover only companies from the top-1,000 universe; they will be extended. Structure, fields and timing rules below are final. Row counts are approximate.

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. A value counts for *t* if it was public by 15:30 of *t* (`avail` on or before *t*, by the rules below). Day *t*'s own prices come only from the 15:30 snapshot (see the [intraday card](intraday.md)); earlier sessions use full daily bars.
- **Source.** SEC XBRL "company facts": every value a company tagged in its 10-K and 10-Q filings (amendments and transition reports included), with the period it covers and the date it was filed. XBRL was phased in by company size over 2009-2011, so data starts in 2009 and is thin until 2011.
- **When a value becomes usable** (`avail`):
  - **Default:** the calendar day after the 10-Q or 10-K filing date. A filing on Monday is usable at Tuesday's session, a filing on Friday at Monday's. This holds even if the filing was accepted early in the day, so it is conservative.
  - **Earnings items dated by the release:** `eps_q`, `revenue_q`, `net_income_q`, `eps_sue` and `revenue_sue` are usable from the earnings release (8-K item 2.02) if one came after the period end and before the 10-Q. The release counts from its acceptance day if accepted before 15:30 New York time, else from the next session. The latest release before the 10-Q is used, so a partial pre-announcement does not date the full results.
    - About 77% of quarters (2011-2023) are dated this way. When they are, the median lead over the 10-Q date is 2-3 days.
    - **Fiscal Q4 is dated by the release too**, when one came after the fiscal year end and before the 10-K. For quarters ending 2012-2023, 82% of fiscal Q4 `eps_q`, `revenue_q` and `net_income_q` values are release-dated (against 75% of other quarters), with a median lead of 8-9 days over the 10-K (2 days for other quarters over the 10-Q).
    - Every other item, including `_ttm` sums and the cash-flow statement, waits for the 10-Q or 10-K.
  - **A quantity built from several items is usable only when all its inputs are:** date it by the latest `avail` of its inputs.
- **As first reported.** For each period, the value in the first filing that reported it wins. Later restatements and amendments never replace it in the built tables. Every vintage is kept separately (section 4).
- **Filing lag** (first filing of each balance sheet, 2012-2023): median 36 days from period end to a 10-Q (90th percentile 43), 59 days to a 10-K (90th percentile 91). Values are usable one day later. So fiscal Q4 numbers other than the release-dated ones arrive about three weeks later than other quarters'.
- **Fiscal years.** About 77% of company-years end their fiscal year in December; January (5%), September (5%), June (4%) and March (3%) are next. On a given date, two companies' "latest quarter" can end in different months.
- **Securities.** Values are keyed by CIK. Each security is mapped to every CIK it has filed under (for example, after a reorganisation under a new holding company), and a predecessor CIK counts only around the months it was the security's CIK. All share classes of one company get the same company figures.
- **Research window.** 2012-2023. Data before 2012 may be used for lookbacks. Nothing from 2024 on may be used.

## 1. Core statements: `clean/sec/fundamentals.parquet`

**Layout:** one row per company × item × period end: `cik`, `item`, `end` (period end), `value`, `filed`, `avail`. About 5.4M rows, 5,000 CIKs.

**How items are built from tags:** each item has a list of US-GAAP tags tried in order, per period. A company that moved from `SalesRevenueNet` to `RevenueFromContractWithCustomer...` in 2018 keeps one `revenue` series.

**Coverage** below is the share of universe member-months (top 2,000, every share-class line counted) where the latest available period has a value, by the panel rule (section 7). Flows are shown as `_q` / `_ttm`.

| Item | What it is | 2012 | 2016 | 2020 | 2023 |
|---|---|---|---|---|---|
| `revenue` | revenue (6 tags) | 78 / 73 | 82 / 81 | 87 / 87 | 87 / 87 |
| `cogs` | cost of revenue | 57 / 52 | 57 / 57 | 59 / 58 | 55 / 55 |
| `gross_profit` | tagged, else revenue − cost of revenue | 58 / 53 | 60 / 59 | 62 / 60 | 58 / 56 |
| `op_income` | operating income | 72 / 66 | 75 / 75 | 75 / 74 | 75 / 75 |
| `net_income` | net income to the parent, else including minorities | 87 / 82 | 91 / 91 | 92 / 92 | 93 / 93 |
| `eps` | diluted EPS, else basic-and-diluted, else basic (see "Which tag wins" below) | 86 / 80 | 90 / 89 | 90 / 90 | 90 / 90 |
| `rnd` | R&D expense | 24 / 29 | 27 / 36 | 31 / 40 | 31 / 40 |
| `sga` | SG&A expense, one tag only (`SellingGeneralAndAdministrativeExpense`); see below on R&D | 44 / 41 | 46 / 45 | 46 / 46 | 46 / 46 |
| `cfo` | operating cash flow | 87 / 81 | 91 / 90 | 92 / 92 | 93 / 93 |
| `capex` | purchases of PP&E (positive) | 79 / 73 | 84 / 84 | 84 / 85 | 82 / 83 |
| `dividends_paid` | common dividends paid (positive) | 45 / 43 | 51 / 51 | 50 / 51 | 49 / 50 |
| `assets` | total assets | 87 | 91 | 92 | 93 |
| `liabilities` | total liabilities (many firms don't tag it: use assets − equity) | 58 | 66 | 71 | 74 |
| `equity` | shareholders' equity, else including minorities | 87 | 91 | 92 | 93 |
| `cash` | cash and equivalents (restricted cash included under the 2018 tag) | 86 | 89 | 91 | 93 |
| `current_assets`, `current_liabilities` | not tagged by banks and insurers | 75 | 77 | 77 | 78 |
| `lt_debt` | long-term debt: mixes "excluding" and "including" the current portion (see below) | 62 | 69 | 69 | 70 |
| `inventory` | inventory, net | 54 | 54 | 52 | 52 |
| `receivables` | trade receivables, net | 56 | 59 | 61 | 61 |
| `ppe` | PP&E, net (one tag; the 2023 drop is explained below) | 83 | 87 | 88 | 80 |
| `shares_out` | cover-page shares outstanding, dated at the cover date (median 6 days before filing, so after the period end) | 82 | 83 | 82 | 81 |
| `shares_bs` | balance-sheet shares outstanding | 58 | 64 | 67 | 66 |
| `shares_wavg` | weighted-average basic shares of the period, else diluted | 84 | 85 | 82 | 91 |
| `eps_sue` | standardised unexpected EPS (section 2) | 68 | 88 | 88 | 88 |
| `revenue_sue` | standardised unexpected revenue | 61 | 79 | 84 | 85 |
| `earnings_ann` | one row per 8-K item 2.02 release. `end` and `avail` = the session it is usable from; `value` = that session's date as a day count since 1970-01-01, so every release is a new value. Use it for "days since the last release" or as an event flag. | about 11,000 releases a year (all CIKs), late 2004 on | | | |

Every flow item (here and in section 3) has both `<item>_q` and `<item>_ttm` rows, including `eps_ttm`, which is in the table but not on the ready-made panel list (section 7). Balance-sheet items have neither suffix.

**Which tag wins.** For each period, the first filing that reported it wins; within that filing, the tag order breaks ties. Shares of first-reported values, filings 2012-2023 (from `facts.parquet`, which keeps the `tag`; `fundamentals.parquet` does not):
- `eps`: diluted 84%, basic-and-diluted 15.5%, basic only 1%. So `eps` is in effect diluted EPS.
- `shares_wavg`: basic 98.6%, diluted 1.4% (only where basic is not tagged).
- `lt_debt`: `LongTermDebtNoncurrent` 64%, `LongTermDebt` 20%, `LongTermDebtAndCapitalLeaseObligations` 16%. The first and third exclude the current portion (the third includes finance leases); `LongTermDebt` by its US-GAAP definition **includes** current maturities. 38% of filings that tag a debt figure tag more than one of these, so the noncurrent figure wins there. For a clean concept, rebuild from `facts.parquet` by tag, or add `debt_current` (section 3) only where the noncurrent tag won.
- `net_income`: `NetIncomeLoss` 89%, `ProfitLoss` (includes minorities) 7%, to common 4%.
- `cash`: plain cash and equivalents 94%; the restricted-cash tag only where the plain one is missing (5%).

**`sga` and R&D.** `sga` is a single tag; there are no fallbacks for firms that report selling and G&A on separate lines, or only total operating expenses, which is why coverage is under half. R&D has its own tag (`rnd`). In 26% of first-reported periods with either item, both are tagged as separate values. Whether a firm's SG&A line includes R&D depends on how it presents its income statement; we have no flag for it (open question below).

**`ppe` in 2021-2023.** From 2019 (ASC 842) some firms tag net PP&E together with finance-lease right-of-use assets under a different tag (`PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAsset...`), which we don't extract. In a random sample of 600 company-facts files, 21 companies used only that tag in their 2021 filings and 33 in 2023 (against about 300 using the plain tag). This is the likely main cause of the fall from 88% to 80%.

## 2. How quarters, TTM and surprises are derived

- **Quarters (`<item>_q`):** a 3-month value (80-100 days) reported directly, or the difference of two year-to-date values with the same start. The cash-flow statement is year-to-date only, so its quarters are all derived. Fiscal Q4 is the annual figure minus the first three quarters (or minus the nine-month year-to-date figure). A derived quarter is usable when both of its filings are, or from the release for the five release-dated items (General rules).
  - Per-share items don't add across quarters when the share count changes, so a derived Q4 `eps_q` is the annual EPS minus the nine-month EPS, not the true Q4 EPS. The error is small unless the share count moved a lot during the year.
- **TTM (`<item>_ttm`):** the sum of four consecutive quarters, or the annual figure. Usable when the latest of its quarters is (never dated by the release).
- **Balance-sheet items** are values at the balance-sheet date.
- **Gross profit** is revenue minus cost of revenue where `GrossProfit` itself was not tagged.
- **`eps_sue`, `revenue_sue`:** the quarter minus the same quarter a year earlier, divided by the standard deviation of that change over the previous 8 quarters (at least 4). Seasonal random walk, Bernard and Thomas (1989). Usable from the release.
- **Odd values:** quarters derived from year-to-date differences can be slightly negative when a year-to-date figure was reclassified (1-7% of quarters for payment and charge items).

## 3. Extended items: `clean/sec/fundamentals_ext.parquet`

48 more items with the same layout and the same rules. About 4.8M rows, 4,300 CIKs. **No release dating:** every item counts from its 10-Q or 10-K.

Coverage, share of universe member-months as above (flows `_q` / `_ttm`):

| Theme | Item | 2012 | 2016 | 2020 | 2023 |
|---|---|---|---|---|---|
| Working capital and backlog | `payables` | 69 | 73 | 73 | 73 |
| | `deferred_rev_cur` (contract liabilities from 2018) | 28 | 33 | 45 | 47 |
| | `deferred_rev_noncur` | 14 | 18 | 24 | 25 |
| | `deferred_rev` (total; rare before 2018) | 7 | 8 | 33 | 34 |
| | `rpo` (remaining performance obligations; 2018 on) | 0 | 0 | 22 | 23 |
| | `allowance_doubtful` | 58 | 64 | 62 | 62 |
| | `warranty` | 16 | 17 | 16 | 16 |
| | `inv_raw`, `inv_wip`, `inv_fg` | 24-31 | 28-35 | 29-34 | 28-34 |
| Income taxes | `tax_expense` | 85 / 80 | 88 / 89 | 88 / 90 | 90 / 91 |
| | `pretax_income` | 79 / 73 | 86 / 86 | 86 / 87 | 86 / 87 |
| | `tax_current` (annual: use `_ttm`) | 4 / 50 | 4 / 71 | 3 / 73 | 3 / 73 |
| | `tax_deferred` | 57 / 73 | 52 / 83 | 47 / 82 | 47 / 83 |
| | `taxes_paid` (cash; often annual) | 44 / 73 | 49 / 85 | 50 / 84 | 53 / 85 |
| | `tax_payable` | 45 | 47 | 43 | 46 |
| | `dta_gross`, `dta_valuation_allowance` (annual) | 42-43 | 68-73 | 74-78 | 77-81 |
| | `unrecognized_tax_benefits` (annual) | 58 | 78 | 79 | 80 |
| Stock pay, payout, financing | `sbc` (cash-flow add-back) | 71 / 69 | 75 / 78 | 78 / 80 | 79 / 81 |
| | `sbc_expense` (from the note; can differ from `sbc`) | 28 / 31 | 40 / 53 | 44 / 57 | 45 / 61 |
| | `buyback` (dollars paid) | 54 / 52 | 60 / 62 | 60 / 61 | 63 / 65 |
| | `buyback_shares` (shares bought) | 23 / 25 | 31 / 32 | 27 / 31 | 29 / 32 |
| | `buyback_auth_left` (remaining authorisation) | 12 | 19 | 19 | 23 |
| | `equity_issued` | 26 / 26 | 27 / 28 | 25 / 27 | 23 / 27 |
| | `option_proceeds` | 51 / 51 | 52 / 56 | 48 / 54 | 46 / 52 |
| | `debt_issued` | 33 / 34 | 41 / 45 | 39 / 43 | 39 / 45 |
| | `debt_repaid` | 37 / 36 | 43 / 44 | 43 / 43 | 41 / 41 |
| | `acquisitions` (cash paid for businesses) | 42 / 42 | 50 / 53 | 49 / 53 | 47 / 51 |
| Acquired assets, write-downs | `goodwill` | 70 | 76 | 77 | 77 |
| | `intangibles` (excluding goodwill) | 62 | 70 | 73 | 73 |
| | `goodwill_impairment` | 7 / 15 | 14 / 30 | 19 / 36 | 16 / 36 |
| | `asset_impairment` | 15 / 20 | 22 / 33 | 23 / 33 | 23 / 35 |
| | `restructuring` | 18 / 17 | 24 / 24 | 24 / 23 | 23 / 24 |
| | `dna` (depreciation and amortisation) | 68 / 66 | 72 / 77 | 73 / 78 | 73 / 78 |
| | `st_investments` | 28 | 28 | 24 | 23 |
| Debt and interest | `debt_current` | 49 | 53 | 52 | 51 |
| | `debt_due_1y` … `debt_due_5y` (maturity table, mostly annual) | 33-35 | 47-49 | 45-48 | 44-47 |
| | `debt_due_after5y` | 27 | 39 | 37 | 36 |
| | `interest_expense` | 67 / 66 | 69 / 73 | 66 / 71 | 67 / 70 |
| | `interest_paid` (cash; often annual) | 41 / 68 | 47 / 81 | 50 / 81 | 52 / 82 |
| Leases and pensions | `lease_commitments` (undiscounted; table changes in 2019) | 47 | 71 | 88 | 87 |
| | `op_lease_liab` (on balance sheet from 2019) | 0 | 0 | 86 | 87 |
| | `pension_liab` (non-current; plans tagged only by plan are missing) | 24 | 26 | 24 | 22 |

**Not available:** pension funded status, revolver headroom and short-term debt flows (too sparse or tagged only by dimension); employee counts (not tagged before 2020). **No retained earnings item** in either table, although about 95% of companies tag it (`RetainedEarningsAccumulatedDeficit`, in a 600-company sample of the raw files); a thesis that needs it (e.g. a distress score) must ask for it to be extracted.

## 4. Every vintage: `clean/sec/facts.parquet` and `facts_ext.parquet`

The raw extracted values behind sections 1 and 3: one row per filing × tag × period (`cik`, `item`, `prio` (tag order), `tag`, `start`, `end`, `val`, `form`, `accn`, `filed`). About 11.4M and 7.6M rows.

- Every filing of a value is kept. A 10-Q repeats the same quarter of last year, and a 10-K repeats earlier years, so most flow values are reported more than once.
- Forms: 10-Q (69%), 10-K (30%), 10-Q/A and 10-K/A (about 1.5%), 10-KT and 10-QT (transition periods, after a change of fiscal year).
- **How often later filings differ from the first report** (same tag, filings 2012-2023):

| Item | Periods reported again | Last report differs from first | Differs by more than 5% |
|---|---|---|---|
| `revenue` | 68% | 8% | 4% |
| `op_income` | 77% | 12% | 6% |
| `net_income` | 74% | 7% | 3% |
| `sga` | 76% | 14% | 5% |
| `cfo` | 66% | 9% | 3% |
| `assets` | 33% | 5% | 0.6% |
| `equity` | 58% | 6% | 1.5% |
| `eps`, `shares_wavg` | 74% | 5-6% | 3-4% (mostly split restatements) |
| `shares_out` (cover page) | 2% | 0.2% | 0.1% |

  Changes in EPS and share counts are mostly later splits (median change 25-50%). Elsewhere they come from restatements, reclassifications, discontinued operations and acquisitions.
- Use `filed` as the date a vintage became public (plus one day, as above).
- **Pairing values from one filing.** `accn` (accession number) identifies the filing. It is only in these vintage tables, not in `fundamentals.parquet`. To compare the cover-page share count with the balance-sheet count of the same 10-Q, or any two items from one filing, join on `cik` and `accn` here.
- `tag` says which US-GAAP tag carried each value, so tag switches and the winning tag (section 1) can be read here.

## 5. Segments: `clean/sec/fsds/segments.parquet`

From the SEC's Financial Statement and Notes data sets, which keep each fact's dimensions. About 4.1M rows, 2,200 CIKs, filings from mid-2009. **For now this covers only companies from the top-1,000 universe.**

**Fields:** `cik`, `accn`, `form`, `item`, `tag`, `custom` (company-defined tag; 0.1%), `end` (rounded to a month end by the SEC), `qtrs` (0 = balance-sheet value, 1 = quarter, 2-3 = year to date, 4 = year), `axis` and `member` (the segment), `axis2` and `member2` (a second segment axis, e.g. business × geography; 25% of rows), `consolidation` (operating segments, eliminations, corporate, reconciling items), `value`, `period`, `fp`, `filed`, `accepted`, `known`.

**Axes and how many companies use them** (revenue; companies per filing year, 2012 → 2023):
- `BusinessSegments`: about 920-1,000 companies a year. Median 3 segments per company-quarter (mean 3.8).
- `Geographical`: 590 → 930. Members mix ISO country codes (US, CA, GB, CN), regions (Europe, EMEA, AsiaPacific) and catch-alls (NonUs, OtherCountries).
- `ProductOrService`: about 190-300 until 2017, about 1,000 from 2018 (revenue disaggregation required by ASC 606).
- `MajorCustomers`: 20-120 companies; members are often anonymous (CustomerA) or a type (USGovernment).

**Items:** revenue (2,170 companies), operating income (1,040), assets (1,160), depreciation (1,030), pretax income (560), long-lived assets (800), gross profit (390), capex (470).

**Caveats:**
- Member names are chosen by the company and change when it resegments. Totals, eliminations and corporate lines appear as members too; filter on `consolidation` and member names.
- A 10-K repeats earlier years with its own accession. For as-first-reported values, take the first `known` per period (`fsds.first_reported_segments` does this).
- A few rows come from 8-K, 20-F and amendments; filter `form` as needed.

**Timing:** `known` uses the filing's acceptance time: the acceptance day if accepted before 15:30 New York time, else the next session.

## 6. Share counts by class and market cap

- **`clean/sec/fsds/class_shares.parquet`** (about 1M rows, 2,500 CIKs, top-1,000 companies for now): share counts by class of stock from each filing. Tags: cover-page count, balance-sheet count, weighted-average basic and diluted. `member` null is the company total; otherwise the class. Fields include `asof` (the count's date), `known`.
- **`clean/sec/fsds/class_map.parquet`** (about 23k rows, 420 companies): each class mapped to the security that trades it, with the evidence (`method`) and a dollar-volume check (`valid`).
- **Point-in-time market cap (`mcap` on the panel):**
  - shares × that day's close;
  - shares are the cover-page count, else the balance-sheet count, else weighted-average shares, carried through later splits, and treated as missing after 200 days;
  - a count is used only if the implied market cap is plausible against the line's 63-day dollar volume (daily turnover between 0.002% and 50%), which catches counts tagged in thousands or in another class's units;
  - one company figure for all its share classes, taken from its most liquid credible line; multi-class gaps are filled from `class_shares` (unlisted classes valued one-for-one).
  - Coverage measured on the top 1,000 (primary lines, 2012-2019): 89-91%. Not yet measured on the top 2,000.
  - **At 15:30.** On the 15:30 panel (`exec1530.Ctx1530`) market cap is rescaled to the 15:30 price: the close-based figure times `last_1530 / close`. Under [decision 1](../decisions.md), day *t*'s market cap is shares × the last trade before 15:30; earlier days use their close.

## 7. What an alpha sees

- **The panel rule** (`fundamentals.asof`): at each session, the value of the latest period whose observation was available by then.
  - An older period arriving late does not replace a newer one.
  - A period already known keeps its first value.
  - A value is treated as missing once its period ended more than 500 days earlier (200 days for share counts).
- **Ready on the panel** through `Ctx.fund(item)` (`veyra.research.fund.ITEMS`): `mcap`; the balance-sheet items; the `_ttm` flows; `revenue_q`, `net_income_q`, `eps_q`, `eps_sue`, `revenue_sue`, `earnings_ann`.
- **Everything else** (other `_q` items, the extended items, lagged quarters, ratios) is built per company × period end and laid on the panel with the helpers in `dx/_fn_data.py`:
  - `wide` puts items side by side;
  - `lag_join` adds the same company's value from k quarters earlier;
  - `max_avail` dates a combination by its latest input;
  - `lay` puts it on the panel.

  A thesis may use any item in sections 1, 3, 5 and 6, and the vintages in section 4.

## 8. Caveats

- **Missing is not zero.** Event items (impairments, restructuring, acquisitions, equity issuance) are mostly tagged only when non-zero. Payment items are often tagged only when the firm paid.
- **Annual-only items.** Tax footnotes, maturity tables, current tax and, for about half of firms, taxes and interest paid come once a year with the 10-K. Use `_ttm` for these; `_q` exists only where the firm reports quarterly.
- **Accounting changes inside the window:**
  - ASC 606 (2018) renamed deferred revenue to contract liabilities, changed balances on adoption and added `rpo`;
  - ASC 842 (2019) put operating leases on the balance sheet (`op_lease_liab`) and changed the lease-commitment table;
  - from 2018 the cash tag includes restricted cash;
  - the 2017 tax act distorts tax items in late 2017 and 2018;
  - 2017-2018 presentation changes recast prior-period comparatives for most firms: tax effects of stock pay moved into operating cash flow (ASU 2016-09), cash-flow classification and restricted cash (ASU 2016-15 and 2016-18), and pension cost moved out of operating income (ASU 2017-07). Changes in `cfo` or `op_income` between first-reported and later vintages around these years are mostly mechanical, not news.
  - Adoption follows each firm's fiscal year, not 1 January. **There is no adoption flag.** A firm's adoption date can be inferred from the data: the first filing that uses an ASC 606 revenue tag (`RevenueFromContractWithCustomer...`, the `tag` column of `facts.parquet`), the first `rpo` value, or the first `op_lease_liab` value (ASC 842). Some firms adopted early; some recast prior years, others did not.
- **What the release contained.** Only `eps_q`, `revenue_q`, `net_income_q` and the two surprises are dated by the release. We don't parse the release itself, so there is no flag for whether it included a balance sheet or cash-flow statement; those items always wait for the 10-Q or 10-K, even when the release showed them.
- **Fallback tags mix close concepts** in a few items (`debt_current`, `intangibles`, `tax_payable`, gross or net inventory). Within a company the winning tag changes between consecutive periods in under 4% of cases for most items, 6-8% for `dna`, `interest_paid`, `asset_impairment`, `buyback_shares` and `lease_commitments`.
- **Banks and insurers** don't tag current assets, current liabilities, cost of revenue or gross profit, and their "revenue" is not comparable to industrial firms'.
- **Split basis.** First-reported EPS and share counts are in the share basis of their own date. Compare them across a split only after adjusting with the price data's split factors.
- **Who is missing:** Canadian and other foreign filers (40-F, 20-F), banks that file with the FDIC, multi-class companies that tag share counts only by class (partly recovered by section 6), and a few securities whose CIK history could not be rebuilt.
- **Early years are thinner.** TTM sums and surprises need several quarters of XBRL history, so 2012 coverage is lower (`revenue_ttm` 73%, `eps_sue` 68%). 2010-2011 are usable only as lookback.

## 9. Also available to this cluster

- From the price card: daily returns, prices, dollar volume, splits and cash dividends, 2-digit SIC industry. Use them to scale (market cap, enterprise value, price ratios) or condition fundamental signals. An idea whose signal comes mainly from prices belongs in the price cluster.
- The EDGAR filing index `clean/sec/filings.parquet`: form, filing date, acceptance time and 8-K items of every filing of our companies, 1993 on. Use it for filing-timing ideas: how fast a firm files, amendments, late-filing notices (NT 10-Q, NT 10-K), the gap between the release and the 10-Q. Filing text belongs to the filings cluster.

## Open questions

- **SG&A and R&D.** Whether a firm's `sga` includes R&D can't be read from the tables. Where both `sga` and `rnd` are tagged they are separate values, but a firm that presents R&D inside SG&A may tag the combined line as SG&A. A thesis that adds or subtracts R&D should say how it treats firms with `sga` but no `rnd`.
- **Market cap on the top 2,000.** Point-in-time `mcap` coverage has been measured on the top 1,000 only (89-91%). Measure it for ranks 1,001-2,000 when the top-2,000 panel is built.
- **`ppe` after 2019.** Adding the finance-lease PP&E tag as a fallback would restore coverage but mix concepts. Not done.
- **Retained earnings** is not extracted (section 3).
