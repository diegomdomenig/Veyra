# Data card: alternative data

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/alt/`: `fda.py`, `trials.py`, `patents.py`, `patent_classes.py`, `contracts.py`, `lobbying.py`, `congress.py`, `congress_votes.py`, `wikipedia.py`, and the name matchers `sponsors.py` and `names.py`) and the clean tables on 2026-12-16.*

> **Coverage note.** FDA, clinical-trial and patent tables were rebuilt for the top 2,000 on 2026-12-16 (the top-1,000 versions are kept in `u1000/` folders). The government tables already cover the top 2,000. **Wikipedia page views cover only the former top-1,000 names**: the re-pull for the new names is deferred. Row counts are approximate.

## General rules

- **When a row becomes usable** (`known`): every table has a `known` column, the first session whose 15:30 decision may use the row. Almost no source gives a time of day, so most events are known **the session after their date**. Exceptions are listed per source. Always use `known`, never the event's economic date.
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
| FDA adverse-event counts | `fda/faers_quarterly.parquet` | full | about 11-22 a year | yes |
| Clinical trials | `trials/events.parquet` | full | 240-400 a year | yes |
| Patents | `patents/weekly.parquet` and others | full (data end 2024-12) | about 1,100-1,250 a year | yes |
| DoD contract announcements | `gov/dod_contracts.parquet` | **2012-2021 only** | about 140-175 a year | yes |
| Federal contract obligations | `gov/usaspending_actions.parquet` | **actions through 2021-12 only** | about 720-850 a year | yes |
| Lobbying | `gov/lobbying.parquet` | full | about 1,100-1,400 a year | yes |
| Congressional trades | `gov/congress_trades.parquet` | **filings from 2014** | about 640-1,300 a year | yes |
| Wikipedia page views | `wikipedia/pageviews.parquet` | full (data end 2024-02) | about 1,400-1,550 a year | **no: former top 1,000 only** |

**Contracts stop at 2021.** The DoD and USAspending data were only downloaded through 2021. Theses on them can be tested on 2012-2021, not 2022-2023.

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

**`recalls.parquet`** (about 91k rows, from 2012-06): drug, device and food recalls. `classification` (Class I most serious, III least), `status`, `voluntary_mandated`, `distribution_pattern`, `product_quantity`, `reason_for_recall` (text), `recall_initiation_date`, `report_date`. `known` = the session after the weekly enforcement report's `report_date`. Mapped rows are mostly device Class II.

**`device_510k.parquet`** (clearances) and **`device_pma.parquet`** (premarket approvals and supplements): `product_code`, `advisory_committee`, `clearance_type` or `supplement_type`, `date_received`, `decision_date`, `original`. `known`: original PMAs the session after the decision; 510(k)s and PMA supplements the decision date + 7 days, rolled to the next session.

**`faers_quarterly.parquet`**: adverse-event reports first received per quarter, by brand (`subset` = all or serious), with the quarter's total. `known` = quarter end + 120 days. Mapped through the brand's current sponsor.

## 2. Clinical trials

Source: ClinicalTrials.gov API v2, every study with an industry sponsor or collaborator (about 171k), **one snapshot taken 2026-12-10**. There is no record history.

**`studies.parquet`**: one row per study, as it reads today: phase, conditions, interventions, enrollment, status, `why_stopped` (text), start, primary completion (actual or anticipated: `primary_completion_type`), completion, and the first-posted, results-posted and last-update dates.

**`study_sponsors.parquet`**: study × sponsor × role (lead or collaborator) × security.

**`events.parquet`** (about 130k mapped rows, 2004 on): study × event × security, with `known`. In 2012-2023:

| Event | Rows | Date used | Timing quality |
|---|---|---|---|
| `registered` | about 33k | first posting | exact (session after) |
| `results_posted` | about 16k | first results posting | exact |
| `completed` | about 25k | **last update** of the record | late: an upper bound |
| `terminated`, `withdrawn`, `suspended` | about 6k | **last update** of the record | late: an upper bound |

**Caveats:**
- **Stopped and completed events are dated late.** The current record can't say when the status changed, only that it was public by the last update. `known` is never early but can be years late for records edited since. `primary_completion_date` (when actual) gives the economic timing; `known` gives tradability.
- **Everything else is today's version**: phase, enrollment, conditions, sponsor names, and *anticipated* completion dates. A pre-merger trial now listed under the acquirer is credited to it unless an alias window fixes it.
- Events carry `phase` (about 15k Phase 3 rows in 2012-2023) and `role` (lead about two-thirds, collaborator one-third).

## 3. Patents

Source: USPTO PatentsView final release (**grants through 2024-12-31**; newer grants need an account we don't have) and the Kogan-Papanikolaou-Seru-Stoffman (KPSS) patent values.

**Tables (`clean/alt/patents/`):**
- `patent_firms.parquet` (about 6.9M rows, about 2.0M mapped): patent × assignee. `patent_date`, `known`, `filing_date`, `num_claims`, `organization`, `share` (1 / number of assignees), `map_method`, `xi_nominal`, `xi_real` (KPSS economic value, $M), `xi_known`, `cites_total` (**not point in time**: citations through 2024).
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
- Fields: `action_date`, awarding and funding agency, recipient and parent names as reported, `obligation`, `base_and_all_options_value`, `naics_code`, `product_or_service_code`, `new_award`, `dod`, `initial_report`, `last_modified`.
- **Timing:** DoD actions are hidden from public view for 90 days, so `known` = the session after max(initial report, action date) + 90 days for DoD, + 5 days for civilian agencies.
- **Caveat:** values are current, with later corrections applied, not as first published.

## 5. Lobbying

`gov/lobbying.parquet` (about 1.7M filings, about 290k mapped): quarterly Lobbying Disclosure Act reports, 2001 on (House bulk files complete from 2013; earlier years from archived Senate files).
- Fields: `registrant`, `client`, `self_filer` (the firm lobbies for itself: `amount` is its total lobbying spend; otherwise the outside firm's income from this client), `report_year`, `quarter`, `report_type`, `amendment`, `termination`, `no_activity`, `amount`, `issue_codes` (general areas such as DEF, TAX, HCR), `issues` (specific text), `agencies`, `n_lobbyists`, `covered_lobbyists` / `n_covered` (lobbyists who held a government position).
- **Timing:** filings cluster on the deadline evening (20 days after quarter end), so `known` = the session after the filing date. Amendments and late filings are separate rows.
- **Use:** for a quarter's spend as of *t*, keep per report the latest filing with `known` ≤ *t* (`veyra.alt.lobbying.quarterly(asof=...)` does this).

## 6. Congressional trades, votes and committees

> **Private research only.** These reports may not be used for any commercial purpose (Ethics in Government Act). Describe and use them in research; never reproduce rows.

**`gov/congress_trades.parquet`** (about 72k transactions, 81% mapped): periodic transaction reports of House members and Senators, **filing dates from 2014-01**.
- Fields: `chamber`, `member`, `filing_date`, `transaction_date`, `notification_date`, `owner` (self, spouse, joint, child), `ticker`, `asset_name`, `asset_type`, `type` (purchase, full or partial sale, exchange), `amount_low` / `amount_high` (disclosed range), `lag_days`.
- **Mapping:** by the ticker as of the transaction date (96% of mapped rows), else by name.
- **Timing:** `known` = the session after the filing date, never the transaction date. Trades must be filed within 45 days, but the median lag is about 27 days and the 90th percentile about 8 months.
- **Gaps:** paper filings (scans) are indexed but not parsed. The Senate site drops reports of Senators six years after they leave office, so early years miss departed members.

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
