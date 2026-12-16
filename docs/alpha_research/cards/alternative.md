# Data card: alternative data

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/alt/`: `fda.py`, `trials.py`, `patents.py`, `patent_classes.py`, `contracts.py`, `lobbying.py`, `congress.py`, `congress_votes.py`, `wikipedia.py`, and the name matchers `sponsors.py` and `names.py`) and the clean tables on 2026-12-16.*

> **Coverage note.** FDA, clinical-trial and patent tables were rebuilt for the top 2,000 on 2026-12-16 (the top-1,000 versions are kept in `u1000/` folders). The government tables already cover the top 2,000. **Wikipedia page views cover only the former top-1,000 names**: the re-pull for the new names is deferred. Row counts are approximate.

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. A row counts for *t* if it was public by 15:30 of *t* (`known` on or before *t*). Day *t*'s own prices come only from the 15:30 snapshot (see the [intraday card](intraday.md)); earlier sessions use full daily bars.
- **When a row becomes usable** (`known`): every table has a `known` column, the first session whose 15:30 decision may use the row. Almost no source gives a time of day, so most events are known **the session after their date**, and an event can never be placed before or after 15:30 within its own day. The only times of day are the DoD's fixed 17:00 release, the patent grant at 00:01 on Tuesdays, and two stored but unused stamps (Senate trade filings' `filed_at`, lobbying's `signed`; see sections 5 and 6). Always use `known`, never the event's economic date.
- **Matching names to stocks uses hindsight.** Most sources carry company names, not identifiers. Names are matched to our `security_id` at the event date by rules (exact, prefix, curated alias), and each row records how (`map_method` or `match_how`). The rules and alias tables were written in 2026:
  - `veyra.alt.sponsors` (FDA, trials, patents): about 470 curated aliases — subsidiaries, former names, acquired companies with deal-closing dates, and big foreign firms marked as outside the universe;
  - `veyra.alt.names` (contracts, lobbying, congress): about 115 aliases, e.g. defence subsidiaries with the dates each parent owned them.

  The **dates** of events don't use hindsight, but **which** subsidiaries we knew to look for does. Restrict to `exact` matches for a stricter test.
- **Company level.** A match goes to every share class of the company; `n_lines` counts them. Use one line per company.
- **Research window.** 2012-2023. Earlier data may be used for lookbacks. Nothing from 2024 on may be used.

## Coverage at a glance

| Source | Table | 2012-2023 coverage | Mapped securities | Top 2,000? |
|---|---|---|---|---|
| FDA drug approvals | `clean/alt/fda/approvals.parquet` | full | about 60-70 a year | yes |
| FDA recalls | `fda/recalls.parquet` | from 2012-06 | about 75-105 a year | yes |
| FDA device clearances and approvals | `fda/device_510k.parquet`, `device_pma.parquet` | full | about 80 and 40 a year | yes |
| FDA complete response letters | `fda/crls.parquet` | full but **thin** | 1-10 a year | yes |
| FDA adverse-event counts | `fda/faers_quarterly.parquet` | full but **thin** | 13-21 companies a year | yes |
| Clinical trials | `trials/events.parquet` | full | 240-400 a year | yes |
| Patents | `patents/weekly.parquet` and others | full (data end 2024-12) | about 1,100-1,250 a year | yes |
| DoD contract announcements | `gov/dod_contracts.parquet` | **2012-2021 only** | about 140-175 a year | yes |
| Federal contract obligations | `gov/usaspending_actions.parquet` | **actions through 2021-12 only** | about 720-850 a year | yes |
| Lobbying | `gov/lobbying.parquet` | full | about 1,100-1,400 a year | yes |
| Congressional trades | `gov/congress_trades.parquet` | **filings from 2014** | about 640-1,300 a year | yes |
| Wikipedia page views | `wikipedia/pageviews.parquet` | full (data end 2024-02) | about 1,400-1,550 a year | **no: former top 1,000 only** |

**Contracts stop at 2021.** The DoD and USAspending data were only downloaded through 2021 (last DoD release 2021-12-21; last USAspending action date 2021-12-31). Until the planned re-pull of 2022-2023 ([decision 6](../decisions.md)), theses on them can be tested on 2012-2021 only.

## 1. FDA actions

Source: openFDA bulk files (Drugs@FDA, enforcement reports, device PMA and 510(k)), the CRL transparency file, and FAERS counts through the API. Sponsor, applicant and recalling-firm names are matched with `veyra.alt.sponsors`; `security_id` is null for firms outside the universe (most rows).

**`approvals.parquet`** (about 190k rows, about 24k mapped): one row per drug application submission.
- `application_number`, `application_type` (NDA, ANDA = generic, BLA = biologic), `submission_type` (original or supplement), `submission_class` (TYPE 1 = new molecular entity, EFFICACY, LABELING, ...), `review_priority`, `status`
- `action_date`, `first_doc_date` (first posted letter or label), `doc_lag_days`
- `brand_names`, `active_ingredients`, `sponsor_name`
- `material`: original NDA/BLA approvals and efficacy supplements (about 140-200 mapped a year in 2017-2023)
- `known`, `known_basis`:
  - material approvals: the session after the action date (companies or the FDA announce them);
  - others are not announced and become public when Drugs@FDA posts them: the session after the first document date if within 7 days, else action date + 7 days.
- `sponsor_current`: **the sponsor is the current application holder**, not the holder on the action date. An old approval of a drug later acquired can be credited to the acquirer.

**`crls.parquet`** (about 500 letters from 2002, about 150 mapped): complete response letters (rejections). The FDA published them only from 2025-07, so `known` = the session after the letter date **assumes the company disclosed it**. Mapped letters number 2-18 a year in 2012-2023: too few for a stand-alone signal.

**`recalls.parquet`** (about 91k rows, from 2012-06): drug, device and food recalls. `kind` (drug, device, food), `recall_number`, `event_id` (groups the products of one recall), `recalling_firm`, `manufacturer_names`, `classification` (Class I most serious, III least), `status`, `voluntary_mandated`, `country`, `distribution_pattern`, `product_description` and `reason_for_recall` (text), `product_quantity`, `recall_initiation_date`, `center_classification_date`, `report_date`, `termination_date`. `known` = the session after the weekly enforcement report's `report_date`. Mapped rows are mostly device recalls (about 16k of 21k mapped; drug and food about 2k each), mostly Class II.
- **No product code** (and no NDC) on recalls. Linking a recall to competitors' products must go through the firm's device clearances (`product_code` in the 510(k) and PMA tables) or the text.
- `status` and `termination_date` are today's values: a recall's termination is not dated point in time. Don't use them as events.

**`device_510k.parquet`** (clearances) and **`device_pma.parquet`** (premarket approvals and supplements): `product_code`, `advisory_committee`, `date_received`, `decision_date`, `decision_code`. 510(k) only: `k_number`, `applicant`, `device_name`, `clearance_type`, `third_party` (reviewed by an accredited third party). PMA only: `pma_number`, `supplement_number`, `supplement_type`, `supplement_reason`, `trade_name`, `generic_name`, `expedited`, `original`. `known`: original PMAs the session after the decision; 510(k)s and PMA supplements the decision date + 7 days, rolled to the next session.

**`faers_quarterly.parquet`**: adverse-event reports first received per quarter, by brand (`subset` = all or serious), with the quarter's total (`quarter_total`). Fields: `year`, `quarter`, `subset`, `brand`, `reports`, `quarter_total`, `quarter_end`, `known`, `sponsor_name`, `security_id`, `map_method`, `n_lines`. `known` = quarter end + 120 days.
- **Thin by construction.** openFDA's count endpoint (no API key) returns only the **top 999 brands** per quarter and subset. A brand is mapped only if it belongs to a single NDA/BLA sponsor (current holder) and is not an ingredient name. In 2012-2023, 366 of about 2,400 brands map to a sponsor, and **13-21 universe companies a year** have counts (the "11-22" of the table above counts companies). Small brands below the top 999 are missing, not zero.

## 2. Clinical trials

Source: ClinicalTrials.gov API v2, every study with an industry sponsor or collaborator (about 171k), **one snapshot taken 2026-12-10**. There is no record history.

**`studies.parquet`**: one row per study, as it reads today: `lead_sponsor`, `lead_class`, `collaborators`, `collaborator_classes`, `phase`, `conditions`, `interventions`, `enrollment` and `enrollment_type`, `status`, `why_stopped` (text), `start_date`, `primary_completion_date` (actual or anticipated: `primary_completion_type`), `completion_date`, `first_submit_date`, `first_post_date`, results-posted and last-update dates, `has_results`, `snapshot`.

**`study_sponsors.parquet`**: study × sponsor × role (lead or collaborator) × security. **The collaborator list is today's**: a partner added in 2017 appears on a 2015 registration.

**`events.parquet`** (about 130k mapped rows, 2004 on): study × event × security, with `known`. In 2012-2023:

| Event | Rows | Date used | Timing quality |
|---|---|---|---|
| `registered` | about 33k | first posting | exact (session after) |
| `results_posted` | about 16k | first results posting | exact |
| `completed` | about 25k | **last update** of the record | late: an upper bound |
| `terminated`, `withdrawn`, `suspended` | about 6k | **last update** of the record | late: an upper bound |

**What may be used ([decision 4](../decisions.md)):**
- **Don't use** stop and completion dates (`completed`, `terminated`, `withdrawn`, `suspended` events, `primary_completion_date`, `completion_date`) or collaborator lists. They are today's records, not point in time. Ideas resting on them are dropped.
  - Why: the current record can't say when the status changed, only that it was public by the last update (`date_basis = last_update_bound`). Worse, rows with a *timely* date are a selected sample: the record was never edited again, which is known only today. A completed trial that later posts results always has a late date.
- **Keep** only ideas built on fields fixed when they were posted: registration (`registered` event, first posting, exact), phase, and results posting (`results_posted`, exact). Sponsor only where the name aliases date the ownership. **Don't use** enrollment or start date (today's values: actual enrollment and actual start for finished trials).
- Point-in-time history (ClinicalTrials.gov change records) may be added later if trial ideas prove useful.

**Caveats:**
- **"Registration-time" fields are still today's values.** `enrollment` is the actual count for finished trials (`enrollment_type` = ACTUAL for about 101k completed and 15k terminated studies; withdrawn studies show 0), and the estimate only for trials still open. `start_date` may have been updated from anticipated to actual. Phase rarely changes. Sponsor names are today's, mapped at the event date: a pre-merger trial now listed under the acquirer is credited to it unless an alias window fixes it. See the open questions.
- Events carry `phase` (about 15k Phase 3 rows in 2012-2023) and `role` (lead about two-thirds, collaborator one-third).

## 3. Patents

Source: USPTO PatentsView final release (**grants through 2024-12-31**; newer grants need an account we don't have) and the Kogan-Papanikolaou-Seru-Stoffman (KPSS) patent values.

**Tables (`clean/alt/patents/`):**
- `patent_firms.parquet` (about 6.9M rows, about 2.0M mapped): patent × assignee. `patent_id`, `patent_type` (utility, design, plant, reissue), `patent_date`, `known`, `filing_date`, `num_claims`, `organization`, `assignee_type`, `share` (1 / number of assignees), `map_method`, `xi_nominal`, `xi_real` (KPSS economic value, $M), `xi_known`, `cites_total` (**not point in time**: citations through 2024).
- `weekly.parquet` (about 790k rows): security × grant week. `patents`, `patents_frac`, `claims`, `xi_nominal`, `xi_real`, `cites_received` (citations granted that week to the firm's earlier patents: point in time), `known`, `xi_known`.
- `firm_cpc.parquet`: technology classes (CPC subclass and group) of each firm patent, `source` = `at_issue` (as printed, from 2013) or `current` (reclassified).
- `firm_citation_links.parquet` (about 1.8M rows): firm-to-firm citations, citing and cited security, dated by the citing grant, self-citations flagged.
- Also: the full US citation graph (`us_citations/`), CPC titles, WIPO technology fields.

**Timing:**
- Grants are published on Tuesdays at 00:01 ET, so a grant is known on its grant-date session.
- KPSS value uses the stock's return over the grant day and the next two sessions, so `xi_known` is the third session after the grant. Its parameters are fitted on the full sample (mild hindsight).
- A citation is known when the citing patent is granted.

**Caveats:**
- **Mapping:** name rules, plus a bridge through KPSS `permno` for subsidiaries (`map_method = kpss_permno`, about 9% of mapped rows). The assignee is the one printed on the grant; later reassignments are not applied.
- **KPSS value is missing for most security-weeks** (it needs a CRSP permno): about 26-36% of security-weeks with grants have it in 2012-2023.
- `current` CPC uses later reclassification (hindsight in the taxonomy, not the dates). Prefer `at_issue` from 2013.

## 4. Federal contracts

**DoD announcements** — `gov/dod_contracts.parquet` (about 51k rows, about 18k mapped). Each business day at 17:00 ET the DoD lists every contract action of $7.5M or more ($6.5M before 2018, $7M before 2020). Pages come from the Internet Archive; about 240-250 days a year are captured, 2010-01 to **2021-12**.
- Fields: `release_date`, `company`, `amount` (face value; for multiple-award contracts the shared ceiling), `amount_share`, `n_awardees`, `multiple_award`, `modification`, `small_business`, `agency`, `contract_numbers`, `text` (the award paragraph).
- **Timing:** released at 17:00, after the decision, so `known` is the next session. Corrections are separate rows.

**USAspending** — `gov/usaspending_actions.parquet` (about 4.1M rows, about 1.3M mapped): federal contract actions on awards of $1M or more, **action dates 2010-01 to 2021-12**.
- Fields: `action_date`, `award_id_piid`, `parent_award_id_piid`, `modification_number`, `action_type_code`, `transaction_description` (text), awarding and funding agency, recipient and parent names as reported, `obligation`, `base_and_all_options_value`, `naics_code`, `product_or_service_code`, `new_award`, `dod`, `initial_report`, `last_modified`. No period-of-performance field.
- **Timing:** DoD actions are hidden from public view for 90 days, so `known` = the session after max(initial report, action date) + 90 days for DoD, + 5 days for civilian agencies.
- **Caveat:** values are current, with later corrections applied, not as first published.

## 5. Lobbying

`gov/lobbying.parquet` (about 1.7M filings, about 290k mapped): quarterly Lobbying Disclosure Act reports, 2001 on (House bulk files complete from 2013; earlier years from archived Senate files).
- Fields: `registrant`, `client`, `self_filer` (the firm lobbies for itself: `amount` is its total lobbying spend; otherwise the outside firm's income from this client), `income`, `expenses`, `report_year`, `quarter`, `report_type`, `amendment`, `termination`, `no_activity`, `amount`, `issue_codes` (general areas such as DEF, TAX, HCR), `issues` (specific text), `agencies`, `lobbyists` and `n_lobbyists`, `covered_lobbyists` / `n_covered` (lobbyists who held a government position), `filing_date`, `signed`.
- **Quarterly reports (LD-2) only.** `report_type` is Q1-Q4 with suffixes for amendments (`A`) and terminations (`T`), plus a few mid-year and year-end codes. Registrations (LD-1) and contribution reports (LD-203) are not in the table, so a new client-registrant pair first appears at its first quarterly report.
- **Timing:** filings cluster on the deadline evening (20 days after quarter end), so `known` = the session after the filing date. Amendments and late filings are separate rows. `signed` holds a time on the filing date, but many are midnight and the time zone is undocumented; `known` ignores it.
- **Use:** for a quarter's spend as of *t*, use `veyra.alt.lobbying.quarterly(asof=...)`. It keeps per report the latest filing with `known` ≤ *t*, then gives one row per security × quarter.
  - **`amount` = the larger of the in-house figure and the sum of outside fees**, not their sum. The LDA requires a company's in-house expense report to include what it pays outside lobbying firms, and those firms also report that income, so adding the two would count it twice. The parts are kept as `inhouse_amount` (the company's own reports) and `outside_amount` (outside firms' income from it).
  - In 2012-2023, 37% of company-quarters have both parts. In 96.6% of those the in-house figure is at least the outside sum. Summing the two would overstate total spend by 27% ($16.8bn against $13.3bn), and by a median 36% where both exist.
  - Other columns: `n_registrants`, `issue_codes` (the union over reports), `n_covered`, `known` (when the last counted filing became public).

## 6. Congressional trades, votes and committees

> **Private research only.** These reports may not be used for any commercial purpose (Ethics in Government Act). Describe and use them in research; never reproduce rows.

**`gov/congress_trades.parquet`** (about 72k transactions, 81% mapped): periodic transaction reports of House members and Senators, **filing dates from 2014-01**.
- Fields: `chamber`, `member`, `filing_date`, `transaction_date`, `notification_date`, `owner` (self, spouse, joint, child), `ticker`, `asset_name`, `asset_type`, `type` (purchase, full or partial sale, exchange), `amount_low` / `amount_high` (disclosed range), `lag_days`.
- **Mapping:** by the ticker as of the transaction date (96% of mapped rows), else by name.
- **Timing:** `known` = the session after the filing date, never the transaction date. Trades must be filed within 45 days, but the median lag is about 27 days and the 90th percentile about 8 months.
- **Gaps:** paper filings (scans) are indexed but not parsed. The Senate site drops reports of Senators six years after they leave office, so early years miss departed members.
- **`gov/congress_filings.parquet`** lists every filing (`chamber`, `doc_id`, `member`, `office`, `filing_date`, `filed_at`, `electronic`, `amendment`, `status`: parsed, empty, paper, not downloaded). `filed_at` is a time stamp for 74% of Senate filings and none of the House's; its time zone is undocumented. `known` ignores it (session after the filing date).

**Votes and committees** (`gov/vv_*.parquet`, `legislators.parquet`, `committee_spells.parquet`, `congress_member_link.parquet`): every roll-call vote (known the session after), legislators, and committee membership spells from snapshots starting 2012-11 (late by days to weeks, never early). `congress_member_link` links trading members to their legislator id. NOMINATE ideology scores are estimated on whole careers (hindsight): description only.

## 7. Wikipedia page views

`wikipedia/pageviews.parquet` (about 6.4M rows, 2012-01 to 2024-02): daily views of each company's English Wikipedia article plus its redirects.
- Fields: `security_id`, `date`, `page_id`, `title_set`, `views`, `views_desktop`, `views_article`, `views_redirects`, `source`, `known`, `known_lag2`.
- **Timing:** views for UTC day *d* are posted about 03:00 UTC on *d*+1, so `known` is the first session on or after *d*+1. About one day in thirty is posted late; `known_lag2` (*d*+2) is the robust choice.
- **Coverage: former top-1,000 names only.** About 2,050 securities are mapped to articles through Wikidata (by CIK, ISIN, ticker or name), and about 1,900 have views. The new ranks 1,001-2,000 have no page views yet.

**Caveats:**
- **Definition break at 2015-05.** Before: legacy counts of every desktop request, bots included, no mobile. After: human users on desktop, mobile web and app. `views_desktop` is the closer like-for-like series. Compare within a security, against a trailing window, not levels across the break.
- **Bot bursts and market-wide level shifts** in the legacy counts (2014-07 to 2015-04). Use logs, medians and the day's cross-sectional median.
- Missing days: 2013-10-23/24 and five days in 2014-12 are absent, not zero.
- **Article changes:** a security can switch article (Google to Alphabet in 2015-10). Restart trailing windows when `page_id` changes.
- **The map uses hindsight** (Wikidata and page histories as downloaded).
- Company articles often double as brand articles, so views measure attention to the name, not only the stock.

## 8. Also available to this cluster

From the price card:
- daily returns, prices and dollar volume;
- 2-digit SIC industry;
- point-in-time market cap, used for scaling (award value or patent value over market cap).

These may scale or condition alternative-data signals. Industry-level supplier/customer structure from BEA input-output tables (`clean/alt/bea/`) belongs to the company-links cluster. Ideas that need news, earnings or fundamentals (e.g. R&D spend, government share of revenue) go under cross-source ideas.

## Open questions

- **Trial enrollment, start date and sponsor as "registration-time" fields.** Decision 4 keeps them, but the snapshot holds today's values (actual enrollment for finished trials, updated start dates, current sponsor names). Only the ClinicalTrials.gov change records would give the values as registered. Until then, treat enrollment of finished trials as look-ahead, or use it only through coarse buckets and say so.
- **`filed_at` (Senate trades) and `signed` (lobbying):** if their time zone were confirmed, filings before 15:30 could be known the same session. Not used now.
