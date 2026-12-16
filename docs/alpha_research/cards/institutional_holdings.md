# Data card: institutional holdings

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/sec/holdings13f.py`, `holdings13f_text.py`, `stakes.py`, `nport.py`, `adv.py`) and the clean tables on 2026-12-16.*

> **Coverage note.** The SEC data is being extended from the top 1,000 to the top 2,000 stocks (December 2026). Structure, fields and timing rules below are final. Row counts are approximate and will grow.

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. A filing counts for *t* if it was public by 15:30 of *t* (`known` on or before *t*). Day *t*'s own prices come only from the 15:30 snapshot (see the [intraday card](intraday.md)); earlier sessions use full daily bars.
- **When a filing becomes usable** (`known`):
  - **Filings with an acceptance time** (13D/G, and 13F of the text era, 2004-Q1 to 2013-Q1): usable on the acceptance day if accepted before 15:30 ET, otherwise from the next session.
  - **Filings with only a filing date** (13F of the machine-readable era from 2013-Q2, N-PORT, Form ADV): usable from the first session strictly after the filing date. The SEC's 13F data sets carry no acceptance time, so a 13F filed before 15:30 is still known only the next session: **ideas about the filing day itself lose up to one session** from 2013-Q2 on. (A filing accepted after 17:30 already carries the next business day as its filing date, so `known` is never early.)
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

**Fields (one row per filing × security; the same schema in both eras):**
- `filer_cik` (integer), `filer_name`
- `period` (quarter end), `filed`, `known`
- `accession`, `form` (13F-HR, 13F-HR/A), `amendment_type` (RESTATEMENT, NEW HOLDINGS, or null for an original)
- `cusip`, `security_id`, `shares`, `sh_prn` (SH shares / PRN principal amount), `value` (dollars; unit errors fixed per filing), `px_ratio` (the implied price against our close, used to flag errors)
- `put_call`: null for shares; "PUT" or "CALL" for listed options, reported as underlying value
- `discretion` (sole / shared / none) and voting authority (`vote_sole`, `vote_shared`, `vote_none`)
- `suspect`: leave these rows out of aggregates
- text era only: `source` (`edgar_text`)

**Filing-level tables:**
- **Machine-readable era** `clean/sec/filings_13f.parquet` (2013-Q2 on):
  - report type;
  - amendment number and type: RESTATEMENT replaces the report; NEW HOLDINGS adds rows;
  - confidential-treatment fields: `conf_omitted`, `conf_denied_expired`, `date_denied_expired`, `reason_non_conf`;
  - `n_other_managers`, `table_entries`, `value_total`, and unit checks (`unit_fix`, `scale_suspect`).
- **Text era** `clean/sec/13f_text/filings_13f_text.parquet` (about 122,000 filings, 2004-Q1 to 2013-Q1): the same columns plus `accepted` (exact time, from the filing header), parse checks (`parse_ratio`, `parse_quality`: `match` for 66% of filings) and `amendment_type_source` (`cover`: stated on the cover page; `inferred`: from the amendment's size against the original, for about a quarter of typed amendments).

**Text-era differences:**
- **No confidential-treatment fields.** `conf_omitted` and `conf_denied_expired` are empty before 2013-Q2, so confidential-treatment ideas start in 2013. NEW HOLDINGS amendments exist in both eras (about 3,000 text-era filings).
- **Voting and discretion are thinner:** `discretion` is filled on 88% of text-era rows and the voting columns on 51%, against every row from 2013-Q2. A thesis that uses them should start in 2013-Q2 or treat nulls as unknown.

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
- `share_pooled`, `share_ic`, `private_funds`
- `filer_kind`: `ria` (registered adviser) or `era` (exempt reporting adviser: private-fund advisers that file a short ADV); null when unmatched
- `match_how`: `cik` or `name` (how the 13F filer was linked to its ADV); `crd` (the adviser's ID); `adv_filed`, `adv_known`, `adv_age_days`, `adv_stale` (the ADV was very old; 1.6% of rows)

**Coverage and limits:**
- About 59-68% of 13F filings a year are matched to an ADV in 2004-2023 (59% in 2014, rising to 68% in 2023).
- **The unclassified group is mixed.** Of about 531,000 13F filings, 37% have no `adviser_type`: 186,000 not matched to any ADV and 11,500 matched without a type. The unmatched are partly banks, insurers, pension funds and broker-dealers (which don't file ADV, by design) and partly advisers we failed to match. The two can't be told apart from these fields. Treat "unclassified" as unknown, not as "not an adviser".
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
- **Changes:** `prev_schedule` (the holder's previous schedule for this company), and `switch`:
  - `G_to_D`: a 13G holder switching to a 13D, i.e. turning active (about 350 filings in all);
  - `D_to_G`: a 13D holder switching to a 13G, i.e. turning passive (about 190).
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

**Linking a 13D/G holder to its 13F.** `filer_cik` here (a zero-padded string) and `filer_cik` in the 13F tables (an integer) use the same EDGAR CIKs, but a blockholder often files under a different entity from its 13F manager (a fund, a general partner, a person). Matching on the CIK with leading zeros removed, **46% of 13D filings and 89% of 13G filings** have a filer CIK that also appears as a 13F filer. `filer_ciks` lists every reporting person's CIK, which may raise the match rate; names would be needed for the rest.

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

## Open questions

- **13F acceptance times from 2013-Q2.** They exist on EDGAR but are not in the data sets; fetching them would restore the same-day window for filing-day ideas. Not done.
- **13D/G to 13F linking.** The 46% / 89% CIK match rates use only `filer_cik`; matching on every `filer_ciks` entry, or on names, was not tried.
- **Unmatched advisers.** How many unclassified 13F filers are advisers we failed to match, rather than banks or insurers, is not measured.
