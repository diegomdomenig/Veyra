# Data card: institutional holdings

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/sec/holdings13f.py`, `holdings13f_text.py`, `stakes.py`, `nport.py`, `adv.py`) and the clean tables on 2026-12-16.*

> **Coverage note.** The SEC data is being extended from the top 1,000 to the top 2,000 stocks (December 2026). Structure, fields and timing rules below are final. Row counts are approximate and will grow.

## General rules

- **When a filing becomes usable** (`known`):
  - **Filings with an acceptance time** (13D/G): usable on the acceptance day if accepted before 15:30 ET, otherwise from the next session.
  - **Filings with only a filing date** (13F data sets, N-PORT, Form ADV): usable from the first session strictly after the filing date.
  - **Always** use `known`, never the report date or period.
- **Nothing is overwritten.** Amendments are separate records with their own `known` date. To see what was public on a date, use only records with `known` on or before that date.
- **Securities.** Rows are mapped to our `security_id`. The CUSIP-to-security map is fitted on the whole history: the identity uses hindsight, but holdings and dates do not.
- **Research window.** 2012-2023. Data before 2012 may be used for lookbacks and track records. Nothing from 2024 on may be used.

## 1. 13F holdings: what managers own each quarter

Institutional managers with over $100M in US equities report their long positions within 45 days of each quarter end.

| | Machine-readable era | Text era |
|---|---|---|
| Table | `clean/sec/holdings_13f.parquet` | `clean/sec/13f_text/holdings_13f_text.parquet` |
| Periods | 2013-Q2 to now | 2004-Q1 to 2013-Q1 |
| Rows | about 86M | about 38M |
| Notes | | Parsed from filing text; leave out rows flagged `suspect` (3.7%) |

**Fields (one row per filing × security):**
- `filer_cik`, `filer_name`
- `period` (quarter end), `filed`, `known`
- `accession`, `form`, `amendment_type`
- `security_id`, `shares`, `value` (dollars; unit errors fixed per filing)
- `put_call`: null for shares; "PUT" or "CALL" for listed options, reported as underlying value
- `discretion` (sole / shared / none) and voting authority (`vote_sole`, `vote_shared`, `vote_none`)
- `suspect`: leave these rows out of aggregates

**Filing-level table** `clean/sec/filings_13f.parquet`:
- report type;
- amendment number and type: RESTATEMENT replaces the report; NEW HOLDINGS adds rows;
- confidential-treatment fields: `conf_omitted`, `date_denied_expired`;
- `n_other_managers`, `table_entries`, `value_total`.

**What 13F does and doesn't show:**
- Long positions only. No shorts, no cash, no non-US securities.
- Quarter-end snapshots: trades within the quarter are invisible.
- A 45-day lag. Most filers file near the deadline; some file early, and early filing is itself information.
- Positions can be withheld under confidential treatment and disclosed months later in a NEW HOLDINGS amendment. These delayed disclosures are a distinct event.
- Some managers file for many affiliates, and some use `shared` discretion; counting both can double-count a position.
- Passive giants (index-fund families) hold almost everything. Separate passive from active holders before reading meaning into changes.

**Timing:** Q4 holdings (period 31 Dec) are mostly known in mid-February. Use `known` row by row.

## 2. Who the managers are: Form ADV classification

Advisers registered with the SEC file Form ADV, which describes their business. We link 13F filers to their ADV and classify them point in time.

**Tables:**
- `clean/sec/adv/filer_class_13f.parquet`: one row per 13F filing, carrying the latest ADV known at that filing's `known` date, and `adv_age_days` showing how old it was.
- `clean/sec/adv/adv_filings.parquet`: every ADV filing, 2000-2024, plus monthly rosters from 2025.

**Fields:**
- `adviser_type`:
  - `hedge_fund`: hedge funds are at least half of assets;
  - `private_fund`: pooled vehicles are a majority;
  - `mutual_fund`: registered funds are a majority;
  - `other`.
- `hf_share`, `hf_any`
- `raum`: regulatory assets under management
- `share_pooled`, `share_ic`, `n_private_funds`, `n_hedge_funds`

**Coverage and limits:**
- About 60% of 13F filings are matched to an ADV.
- Banks, insurers, pension funds and broker-dealers don't file ADV, so they stay unclassified (null) by design.
- Fund-type detail starts in November 2011; before that, only a weaker pooled-majority split is possible.

## 3. 13D/13G: holders of 5% or more

Any holder crossing 5% of a company files a 13D (activist intent) or a 13G (passive) and amends it as the stake changes.

**Table** `clean/sec/stakes_filings.parquet`: one row per filing, 2004 to now, about 150k rows.

**Fields:**
- **Identity and timing:** `security_id`, `form` and `schedule` (13D or 13G), `amendment`, `amendment_no`, `filed`, `accepted` (exact time), `known`, `event_date` (the date of the triggering purchase).
- **Holders:** `filer_cik`, `filer_name` (and all `filer_names`), `group_members`, `person_types`, `n_persons`.
- **Stake size:**
  - `percent` and `shares` of the main reporting person;
  - `percent_last` and `shares_last` of the last cover page;
  - `below5`: the stake fell below 5%, an exit.
- **Changes:** `prev_schedule`, and `switch`: a 13G holder switching to a 13D, i.e. turning active.
- **Intent flags from Item 4 text** (whether stated or not):
  - `flag_board`: board seats;
  - `flag_strategic`: strategic review;
  - `flag_sale`: sale of the company;
  - `flag_buyback`: buybacks or capital return;
  - `flag_management`: management change;
  - `flag_deal`: merger or voting agreement;
  - `flag_engagement`: a letter to the board.
- `item4`: the raw Item 4 text.
- `known_activist`: matched against a hand-made list of famous activists. **The list uses hindsight**, because it names who became famous. Use it only as a filter for comparison, never as a signal.

**Persons** `clean/sec/stakes_persons.parquet`: one row per reporting person on each filing, with name, type, shares and percent.

**Timing:** use `known`, which is based on `accepted`. 13Ds must be filed within 10 days of crossing 5% (5 business days from 2024); `event_date` to `filed` measures how long the market was in the dark.

## 4. N-PORT: quarterly mutual-fund and ETF holdings, monthly flows

**Short history: starts September 2019,** so only about four years fall in the research window. Signals from this source can't be tested before 2020, and the results will be noisier.

**Tables:**
- **Only quarter-end holdings are public.** Funds report every month, but only the report for the last month of each fund's *fiscal* quarter is published; the other two months stay private. Fiscal quarters differ across funds, so report dates fall in every month, but each fund's holdings are seen four times a year. The flows of all three months of the quarter arrive with that report.
- `clean/sec/nport_holdings/*.parquet`: one row per fund × fiscal quarter-end × security. Fields: `series_id`, `report_date`, `known`, `security_id`, `shares`, `value`, `pct_nav` (weight in the fund), `payoff` (long or short), `net_assets`.
- `clean/sec/nport_funds.parquet`: one row per fund report, with total and net assets, monthly sales, reinvestment and redemption flows, and monthly returns.
- `clean/sec/nport_flows.parquet`: one row per fund × month, with `net_flow` and `flow_rate`.
- `clean/sec/nport_fit.parquet`: per security × month, **flow-induced trading**: the buying or selling that fund flows force on the stock, given who holds it (Lou 2012 style). Fields: `fit`, `fit_value`, `n_funds`.

**Timing:** known about 56 days after the report date. Use `known`.

## 5. Also available to this cluster

From the price card:
- daily returns, prices and dollar volume;
- 2-digit SIC industry;
- point-in-time market cap, used for scaling (ownership as % of shares, position value vs market cap).

These may be used to scale or condition ownership signals. An idea whose signal comes mainly from prices belongs in the price cluster.
