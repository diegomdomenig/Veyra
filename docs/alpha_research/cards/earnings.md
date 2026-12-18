# Data card: earnings calendar and estimates

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/benzinga/earnings.py`, `src/veyra/benzinga/common.py`, `src/veyra/sec/filings.py`, `src/veyra/sec/fundamentals.py`, `src/veyra/research/alphas/dx/_ev_earn.py`) and the clean tables on 2026-12-16.*

> **Licence.** The Benzinga data is licensed for individual use. Describe fields, never quote record text.

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. A release counts for *t* if it was public by 15:30 of *t* (`known_best` or the 8-K's `known` on or before *t*). Day *t*'s own prices come only from the 15:30 snapshot (see the [intraday card](intraday.md)); earlier sessions use full daily bars. Most releases come before the open or after the close:
  - a release before the open is usable the same session, and its reaction so far is the overnight return into *t*'s open plus the open-to-15:30 move;
  - a release after the close is usable the next session. Don't use day *t*'s return as the reaction to an after-close release on day *t*.
- **Two sources of release timing:**
  - Benzinga's calendar: date, time, consensus and actuals;
  - SEC 8-K item 2.02 filings: the exact acceptance time.

  Section 3 says which to trust when.
- **Consensus is not point in time ([decision 2](../decisions.md)).** Benzinga keeps one version of each record, the latest. There is no history of estimate revisions and no analyst count or dispersion (section 1). Records edited more than two years after the release disagree with SEC first-reported EPS far more often, so edits rewrote values. Decision 2 sets the rules:
  - consensus surprise may be used, but every consensus-based alpha must also hold on records last edited within 30 days of the release, and on 2019-2023 alone; an edge that comes mostly from late-edited records is treated as look-ahead and dropped;
  - don't filter the live signal on `updated_after_days` (it is known only today); use it for diagnosis only;
  - pair every consensus surprise with a consensus-free one: the seasonal change from SEC first-reported numbers (`eps_sue`, `revenue_sue`) and the announcement-day reaction.
  - Ideas that need the consensus **as it stood before the release** (pre-release positioning on the expected surprise) can't be built: the stored value may have been edited after the release.
- **Research window.** 2012-2023. Data before 2012 may be used for lookbacks. Nothing from 2024 on may be used.

## 1. Benzinga earnings calendar: `clean/benzinga/earnings.parquet`

One row per release (company × fiscal period), about 300k rows for all US tickers, release dates 2010-2028 (future dates are scheduled releases as of the download). Each row is the record's **latest version**.

**Identity:**
- `benzinga_id`, `ticker`, `company_name`
- `security_id`: our security. Benzinga files old releases under the company's latest ticker, so the security is found through the ticker's holder on the release date, its latest holder, and company names. `map_method` (latest / pit / name / none) records how. 94-98% of 2012-2023 records are mapped.
- `cik`

**Timing:**
- `date`, `time`: New York wall-clock time. `time` = 00:00 means unknown.
- `time_known`, `announced_at` (UTC)
- `known`: first session a 15:30 decision can use the release. If the time is unknown, the session after `date`.
- **`known_best`: use this for trading.**
  - From 2015, it is `known`.
  - Before 2015, or when the time is unknown, it is the date of an 8-K item 2.02 filed within a day, where there is one.
  - At any date, an 8-K item 2.02 filed from a day before to 7 days after Benzinga's date overrides Benzinga's time when it is later, unless a Benzinga Earnings-channel article (at most 2 tickers, published 0-60 minutes after Benzinga's time, before the 8-K) confirms it.
- `date_status`: projected or confirmed, **as of the last update**.

**Period:** `fiscal_year`, `fiscal_period` (Q1-Q4; a few FY and H1), `currency` (almost all USD). **There is no fiscal period end date.** To get it (for example to build an expected release date as "period end plus the firm's usual lag"), link the record to the XBRL quarter (section 3, `earnings.sec_quarter_eps`), whose `end` is the period end.

**Numbers:**
- EPS: `actual_eps`, `estimated_eps` (consensus), `previous_eps` (same quarter a year earlier), `eps_surprise`, `eps_surprise_percent`.
- Revenue: `actual_revenue`, `estimated_revenue`, `previous_revenue`, `revenue_surprise`, `revenue_surprise_percent`.
- `eps_method` (gaap / adj / ffo) and `revenue_method`: **filled only from 2020** (53% in 2020, nearly all from 2021). Before that, whether a figure is GAAP or adjusted is unknown.
- **Use the `*_eps_raw` columns.** Benzinga restates EPS for some later splits, inconsistently. `actual_eps_raw`, `estimated_eps_raw`, `previous_eps_raw` and `eps_surprise_raw` are in the share basis of the release date, comparable with that day's price. Supporting fields:
  - `split_after`: the factor;
  - `split_source`: how it was chosen. `sec` = matched to SEC quarterly EPS; `last_updated` = every split up to the record's last update; `none` = no later split.
  - `sec_eps`: the SEC quarterly EPS used for the check.
  - **Direction:** `split_after` is new shares per old share, the product of the later splits Benzinga applied, and `*_raw` = stored value × `split_after`. 11.6% of 2012-2023 records have `split_after` ≠ 1 (`sec` 4,813 records, `last_updated` 31,202; `none` 183,410).
  - **One factor for all four columns.** The factor is fitted on `actual_eps` against SEC EPS and applied to `estimated_eps`, `previous_eps` and `eps_surprise` too. `previous_eps_raw` is therefore in the share basis of the release date, as Benzinga showed it then; a split between the year-ago quarter and the release is not undone (it shouldn't be, since the comparison is made at the release).
  - **Cent rounding.** Benzinga rounds after adjusting, so where `split_after` > 1 the `_raw` values are not whole cents and can be off by up to half a cent times the factor (Apple's Q4 2012: 0.31 × 28 = 8.68 against 8.67 reported). Ideas about one- or two-cent beats should use records with `split_after` = 1, or compare `actual` and `estimated` on the same adjusted basis (the surprise sign is unaffected).

**Other fields:**
- `importance`: Benzinga's 0-5 score. Not documented; 0 for most records.
- `notes`: free text, in 13% of records. Don't quote it.
- `last_updated`, `updated_after_days`: when the record was last edited, and how long after the release.

**Audit against the 8-K:** `sec_accepted`, `sec_known`, `sec_gap_days`, `sec_same_day`, `sec_session_agree`, `sec_known_agree`, `sec_minus_bz_minutes`.

**Coverage of universe members** (share of member × calendar quarters with a record; ranks 1-1,000 / 1,001-2,000):

| Year | Any actual EPS | Consensus EPS | Consensus revenue |
|---|---|---|---|
| 2011 | 3 / 1 | 0 / 0 | 0 / 0 |
| 2012 | 66 / 55 | 41 / 33 | 40 / 33 |
| 2013 | 95 / 91 | 90 / 82 | 85 / 75 |
| 2016 | 97 / 96 | 94 / 91 | 94 / 90 |
| 2020 | 98 / 97 | 94 / 88 | 94 / 88 |
| 2023 | 99 / 98 | 98 / 94 | 98 / 92 |

So **2012 is partial and consensus is thin in it; the data is dense from 2013.** A member-quarter without a consensus is a firm no analyst covers in Benzinga's data, more often in the smaller half.

**History depth.** Records start in 2010-2011 and are dense only from 2013. A statistic over a firm's last 8 releases (surprise volatility, beat streaks, a track record) is fully populated only from about 2015; in 2012-2014 it rests on fewer releases. Say what a thesis does with short histories (minimum count, or fall back to the XBRL quarters, which start in 2009-2011).

**Timing of releases** (universe members, time known):
- about 45-57% before the open;
- 43-55% after the close;
- under 1% during the session.

The pre-open share falls over the years.

**How reliable the release time is:**

| Years | Releases with a time | Benzinga and 8-K give the same usable session |
|---|---|---|
| 2012 | 61% | 79% |
| 2013 | 65% | 90% |
| 2014 | 72% | 92% |
| 2015 on | 95-100% | 94-98% |

This is why `known_best` takes the 8-K before 2015.

**How stale the values may be:**
- **Edited long after the release.** The share of records last updated more than 180 days after the release: 61-75% for 2012-2014, 20-28% for 2015-2018, 6-17% for 2019-2023. Many pre-2020 records were edited years later in bulk passes, so stored consensus and actuals may not be what was known at the release. [Decision 2](../decisions.md) found that records edited more than two years after the release disagree with SEC first-reported EPS far more often, with more exact meets and fewer beats; see the General rules for what follows.
- **Was the consensus itself back-filled?** Unknown. A record's presence of a consensus may come from a later edit. In 2012, 88% of records last edited within two years of the release have a consensus, against 45% of those edited later; from 2013 the two groups are much closer (for example 77% and 74% in 2013). This doesn't settle it either way (open question).
- **`date_status` is not a history.** In 2012-2014, 28-43% of past releases are still marked projected; under 2% from 2015 and none from 2019. Whether or when a date was confirmed in advance is not recorded.
- **No point-in-time schedule.** There is no record of when a release date was announced or changed. An "expected date" must be derived from past releases, e.g. the same quarter last year plus 364 days, as the old library did. Never use the scheduled future records.

**Pending rebuild ([decision 6](../decisions.md)).** This table was built on 2026-12-10, before the SEC data was extended to the top 2,000. Its `cik` and `sec_*` columns, and so the 8-K part of `known_best`, are filled for about 98% of releases by ranks 1-1,000 but only about 44% by ranks 1,001-2,000. For pre-2015 releases of smaller names, `known_best` is therefore mostly Benzinga's own date. The current SEC filing index (section 2) does have the 8-Ks for both halves (about 84% of releases in each half have one within a day), so a thesis can take the date from there.

## 2. SEC earnings releases: 8-K item 2.02

**Source:** the EDGAR filing index `clean/sec/filings.parquet`: every filing of our companies, about 6.9M rows, 5,500 CIKs, 1993 on. Covers the top 2,000.

**Fields:**
- `cik`, `accn`, `form`, `filed`, `report` (the event date)
- `accepted`: exact acceptance time, UTC
- `items`: the 8-K items in the filing, comma-separated

**Earnings releases** are 8-Ks that report item 2.02, "results of operations and financial condition". `filings.announcements()` gives one row per release: `cik`, `accepted`, `known`. The same events are in `fundamentals.parquet` as item `earnings_ann`.
- **2012-2023:** about 135k such 8-Ks from about 4,000 CIKs, plus about 1,200 8-K/As.
- **Acceptance times** (New York): 38% before 09:30, 7.5% from 09:30 to 15:30, 0.5% from 15:30 to 16:00, 54% after 16:00. The 8-K is often filed a little after the press release.
- **Co-filed items:**
  - 9.01 (exhibits) in almost all;
  - 7.01 (Regulation FD disclosure, often guidance or a presentation) in about 18%;
  - 8.01 (other events) in about 7%;
  - 5.02 (officer or director changes) in about 3%.
- **Not every item 2.02 is a quarterly release.** Pre-announcements and updates of results also use it. The fundamentals pipeline uses the latest 2.02 before the 10-Q for this reason.
  - **How many?** There is no pre-announcement flag. As an upper bound: of company × calendar quarters with an item 2.02 8-K in 2012-2023, 91% have exactly one, 8% have two and about 1% three or more (122,765 company-quarters). Some second filings are a regular release falling in the same calendar quarter as the previous one, or an investor-day update, so the true count of pre-announcements is lower. A thesis must define a pre-announcement by a fixed rule (for example an item 2.02 8-K more than N days before the firm's usual release date, built from past releases only).

**Known rule:** the acceptance day if accepted before 15:30 New York time, else the next session.

**`report` (the 8-K's period of report)** is the date of the earliest event the 8-K reports, as the filer states it. For an item 2.02 8-K it is normally the release date: in 2012-2023 it equals the filing date for 85% of them and is at most one day earlier for 94%. It is not a fiscal period end. Never use it for timing; use `accepted` / `known`.

**Also in this index:**
- 10-Q and 10-K filing times, so the gap between the release and the full statements;
- late-filing notices: NT 10-Q (about 1,400) and NT 10-K (about 1,100) in 2012-2023, from about 650 companies each.

## 3. Which date to use

- **Benzinga from 2015, the 8-K before.** Use `known_best`, or the 8-K's `known` directly when the Benzinga record has no 8-K match (the smaller half, until the rebuild).
- **Releases with no 8-K** within a day before to 7 days after (about 16% of Benzinga releases): use Benzinga's `known`. Its time is reliable from 2015.
- **Linking a Benzinga record to the XBRL quarter:** the latest quarter ending in the 120 days before the release date, whose 10-Q or 10-K was filed between 3 days before and 75 days after it (`earnings.sec_quarter_eps`).

## 4. Also available to this cluster

- **From the fundamentals card:** quarterly EPS, revenue and net income as first reported, and their seasonal surprises (`eps_sue`, `revenue_sue`), all dated by the 8-K release. Everything else in the statements, dated by the 10-Q or 10-K. Use these to judge the quality of a beat, compare the consensus surprise with a statistical one, or see what the 10-Q adds after the release.
- **From the price card:** daily returns, prices and volume, so reactions around the release (announcement return, abnormal volume, overnight against intraday) and the run-up before it. Price-based reaction measures are fine here when the release defines the event. An idea whose signal is mainly a price pattern belongs in the price cluster.
- 2-digit SIC industry, for peers and industry-wide earnings seasons.

## Open questions

- **Back-filled consensus.** Whether a consensus that exists today also existed at the release can't be told from the stored record. Decision 2's checks (records edited within 30 days; 2019-2023 alone) are the guard.
- **Which value was edited.** For late-edited records we can't tell whether the consensus, the actual or both changed ([decision 2](../decisions.md)).
- **Pre-announcements** have no flag; the count above is an upper bound.
