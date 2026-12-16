# Data card: SEC filings, corporate events and filing text

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/sec/filings.py`, `events.py`, `index_changes.py`, `merger_terms.py`, `eightk.py`, `r2_overnight.py`, `text.py`, `text_parse.py`; dividend matching in `src/veyra/research/alphas/dx/fl_div.py`) and the clean tables on 2026-12-16.*

> **Coverage note.** The SEC data is being extended from the top 1,000 to the top 2,000 stocks (December 2026). The filing index, the event calendar and the dividend data already cover the top 2,000. **Filing text does not yet**, and what exists for ranks 1,001-2,000 is a biased sample: see section 6 and [decision 3](../decisions.md). Structure, fields and timing rules below are final. Row counts are approximate and will grow.

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. A filing or event counts for *t* if it was public by 15:30 of *t* (`known` on or before *t*). Day *t*'s own prices come only from the 15:30 snapshot (see the [intraday card](intraday.md)); earlier sessions use full daily bars.
- **When a filing becomes usable** (`known`):
  - **With an EDGAR acceptance time** (almost every filing from 2008, and most before): the acceptance day if accepted before 15:30 New York time, otherwise the next day; never before the filing date; rolled forward to a trading session.
  - **Without one:** the session after the filing date.
  - **Always** use `known`, never `filed`, `report` or `period`.
- **Most filings land after the close.** Share of filings accepted in each part of the day, 2012-2023:

  | Form | Before 09:30 | 09:30-15:29 | 15:30-15:59 | 16:00 on |
  |---|---|---|---|---|
  | 8-K | 27% | 13% | 1% | 59% |
  | 10-K | 12% | 20% | 4% | 65% |
  | 10-Q | 12% | 24% | 3% | 61% |
  | 424B5 (offering) | 28% | 13% | 2% | 58% |

  A filing accepted after 15:30 is first usable at the next session's 15:30, after the market has had a full overnight and morning to react. Filings accepted before the open or during the session are usable the same day.
- **Nothing is overwritten.** Amendments are separate rows with their own dates.
- **Securities.** Filings are filed by a company (CIK). We map CIKs to our `security_id` with `security_ciks.parquet`, which follows a company across holding-company reorganisations. The map is fitted on the whole history: the identity uses hindsight, but the filings and dates do not. Both share classes of one company get the same rows.
- **Research window.** 2012-2023. Data before 2012 may be used for lookbacks and base rates. Nothing from 2024 on may be used.

## 1. The filing index: every EDGAR filing of our companies

**Table** `clean/sec/filings.parquet`: one row per filing, about 6.9M rows, about 260,000-320,000 a year in 2012-2023 from about 3,200-3,500 CIKs. Complete from 2008; earlier years can miss old filings of very active filers.

**Fields:**
- `cik`, `accn` (accession number), `form`
- `filed` (filing date), `accepted` (EDGAR acceptance time, UTC)
- `report`: EDGAR's "period of report". For 10-K and 10-Q, the fiscal period end. For 8-K, the date of the earliest event reported, as typed by the filer. There is one date per filing, so in an 8-K with several items it is the earliest item's event, not each item's own.
- `items`: for 8-Ks, the comma-separated item numbers (e.g. "2.02,9.01").
- There is **no exhibit list**: which exhibits an 8-K carries (EX-99 press release, EX-17 director's resignation letter, EX-10 contracts) is not recorded.

There is no `security_id` or `known` column: map `cik` through `security_ciks.parquet` and apply the timing rule above (`veyra.sec.events.known_expr`).

**What it holds.** Every form type, not just events. Among the most common:
- Form 4 (insider trades; see the insider card), 8-K, 424B2, SC 13G/A, 10-Q, 10-K, Form 3, 6-K, FWP;
- proxies: DEF 14A, DEFA14A, PRE 14A;
- registration and offerings: S-1, S-3, S-4, S-8, 424B3, 424B5, POS AM, EFFECT (the SEC's notice that a registration statement is effective; in the index from 2006, about 750-1,200 a year, and only in the index, not in the event calendar);
- others: 11-K (employee plans), ARS (annual report to holders), SD (conflict minerals), CT ORDER (confidential-treatment orders), CORRESP and UPLOAD (SEC comment-letter correspondence), 13F-HR (if the company is itself a manager).

**Useful timing facts (2012-2023):**
- 8-K: `filed` minus `report` has median 0 days; 13% are filed more than 4 days after the event they report. It depends on the item (calendar days, per item an 8-K carries):
  - 2.02 (earnings), 7.01 and 8.01: median 0 days; 3%, 6% and 11% more than 4 days.
  - Event items (1.01, 2.01, 2.03, 3.02, 5.02, 5.03, 5.07 and others): median 1-2 days; 20-28% more than 4 days (the deadline is four *business* days, so weekends add to it). Over 30 days: under 1%.
  - So `report` is a usable event date for most items, but it is the filer's own statement and, for multi-item 8-Ks, the earliest event.
- 10-Q: filed a median 36 days after the period end (10th-90th percentile 27-41).
- 10-K: a median 58 days (46-75).
- Earnings announcements are 8-Ks with item 2.02: about 135,000 in 2012-2023 for our CIKs. `veyra.sec.filings.announcements()` gives `(cik, accepted, known)` per announcement. The earnings calendar and surprise data belong to another cluster.

**Caveats:**
- **CORRESP and UPLOAD** (comment letters between a company and SEC staff) are released to the public by the SEC some time after a review closes. Their `filed` and `accepted` here are the same day and may be the submission date, not the release date (not verified). Treat their public date as unknown: don't use them, or use a long, conservative lag and say so.

## 2. The event calendar: what happened to each company

**Table** `clean/sec/events.parquet`: one row per (event filing or 8-K item, security). About 1.6M rows in all, 2004 onward, about 5,200 securities. In 2012-2023, about 520,000 rows fall on days when the security was a universe member.

**Fields:**
- `security_id`, `cik`
- `event_type` (below), `form`, `item` (8-K item number), `amendment`
- `filed`, `accepted`, `known`, `event_date` (the filing date, except for the derived IPO and lock-up rows)
- `accn`
- **Multi-party filings** (13D/G, tender offers, Rule 425, contested proxies):
  - `role`: our company is the `subject`, the `filer`, or unresolved (`party`);
  - `side`: `target`, `acquirer` or `dissident`;
  - `counterparty_cik`, `counterparty`: the other side, e.g. the bidder.
- `note_program`: a bank's structured-note programme (50 or more 424B2 a year). Their 424B2 rows are removed; their 424B5 rows stay, flagged.
- `estimated`: a lock-up expiry using the 180-day default (see below).
- `detail`: e.g. `legacy item 5` for pre-August-2004 8-K item numbers mapped to today's, or `lockup_days=180`.
- `source`: `full_index`, `submissions`, both, or `derived`.

**Event types, with rows a year on universe members (2012-2023 average):**

| Group | `event_type` | Meaning | Rows a year |
|---|---|---|---|
| 8-K items | `8k_1.01` | material agreement | ~2,800 |
| | `8k_1.02` | termination of a material agreement | ~320 |
| | `8k_1.03` | bankruptcy or receivership | ~2 |
| | `8k_2.01` | acquisition or disposition completed | ~440 |
| | `8k_2.03` | new direct financial obligation (debt) | ~1,400 |
| | `8k_2.04` | triggering event (debt acceleration) | ~30 |
| | `8k_2.05` | exit or restructuring costs | ~140 |
| | `8k_2.06` | material impairment | ~50 |
| | `8k_3.01` | delisting notice or transfer | ~120 |
| | `8k_3.02` | unregistered sale of equity | ~260 |
| | `8k_3.03` | modification of holders' rights | ~220 |
| | `8k_4.01` | auditor change | ~60 |
| | `8k_4.02` | non-reliance on past financials (restatement) | ~23 |
| | `8k_5.01` | change in control | ~90 |
| | `8k_5.02` | officer or director change | ~4,800 |
| | `8k_5.03` | charter or bylaw amendment, fiscal-year change | ~760 |
| | `8k_5.04` | benefit-plan trading suspension | ~30 |
| | `8k_5.05` | code of ethics change | ~30 |
| | `8k_5.07` | shareholder vote results (from 2010) | ~2,000 |
| | `8k_5.08` | shareholder director nominations (from late 2011) | ~9 |
| | `8k_7.01` | Regulation FD disclosure | ~5,800 |
| | `8k_8.01` | other events | ~5,800 |
| | `8k_1.04`, `8k_1.05`, `8k_5.06` | mine safety (from 2012), cybersecurity (from 18 Dec 2023: 2 rows in the window), shell status | rare |
| Offerings | `offering` | 424B2/424B4/424B5 prospectus | ~1,200 |
| | `resale_offering` | 424B7 (selling holders) | ~110 |
| | `shelf_registration` | S-3, S-3ASR, F-3 | ~500 |
| | `registration` | S-1, F-1 | ~17 |
| M&A | `merger_communication` | Rule 425 | ~2,200 |
| | `merger_proxy` | PREM14A, DEFM14A and C versions; `side` by heuristic | ~120 |
| | `merger_registration` | S-4, F-4 (acquirer) | ~250 |
| | `tender_offer_third_party` | SC TO-T | ~250 |
| | `tender_offer_issuer` | SC TO-I (self-tender) | ~90 |
| | `tender_offer_response` | SC 14D9 (target) | ~120 |
| | `going_private` | SC 13E3 | ~36 |
| Contests | `proxy_fight` | DFAN14A, PREC14A, DEFC14A and others | ~420 |
| Stakes | `stake_13d`, `stake_13g` | 5% holders | ~1,300, ~9,600 |
| Distress and structure | `late_filing` | NT 10-K, NT 10-Q | ~65 |
| | `periodic_amendment` | 10-K/A, 10-Q/A | ~270 |
| | `delisting` | Form 25 | ~200 |
| | `deregistration` | Form 15 | ~90 |
| | `spinoff_registration` | Form 10 | ~9 |
| Insiders | `form_144` | notice of a proposed insider sale | see caveats |
| Listings (derived) | `ipo_registration`, `ipo`, `lockup_expiry`, `spinoff_listing` | see below | ~65-100 IPOs a year (all new listings, not only members) |

Left out: item 2.02 (earnings, in the filing index), item 9.01 (exhibits), 13G and Form 144 rows where our company is the filer (asset managers' and insiders' own filings).

**IPOs and lock-ups** (`clean/sec/events_ipos.parquet`, one row per security of our CIK map, i.e. ever in the universe, first trading after February 2004; about 2,600 rows):
- `kind`: `ipo` (final prospectus 424B4/424B1 from 7 days before to 3 after the first trade; about 1,580), `spinoff` (Form 10 in the two prior years; about 220), `registered_other` (an S-1 but no final prospectus: direct listings, SPAC mergers, uplistings; about 340), `other` (about 460).
- **No SPAC kind.** A de-SPAC'd company usually lands in `registered_other` (54 in 2020 and 34 in 2021, against 4-17 in other years) or `other`. Nothing marks a stock as a former SPAC.
- **No spin-off parent.** The Form 10 is filed by the spin-off itself; nothing links it to its parent. A parent can only be guessed (e.g. the parent's 8-K items 2.01 or 8.01 near the distribution, or the bars' spin-off split factor on the parent's ex-date). See the open questions.
- `first_date`, and the accession, CIK and dates of the pricing prospectus (`pricing_*`), the registration (`reg_*`) and the Form 10 (`form10_*`).
- Event rows: `ipo_registration` (first public S-1/F-1); `ipo` (first trading day, known that day); `lockup_expiry` (pricing date plus the lock-up length parsed from the prospectus, rolled to the next session). The length was parsed for about 95% of IPOs; the rest use 180 days (`estimated`). A parsed length is known once the prospectus is public, often one to three days after the first trade.
- **A new listing enters the universe only after about a year.** Eligibility needs a bar on 240 of the last 252 sessions (`src/veyra/universe.py`). For listings of 2010-2022, the first membership month began at least 344 calendar days after the first trade; the median was about 450 days for IPOs and 364 for spin-offs. So:
  - the first year of trading is never tradable; IPO ideas start at the stock's first anniversary at the earliest;
  - **no lock-up expiry in 2012-2023 fell while the stock was a member** (0 of about 950). Lock-up ideas can't be traded on the issuer; they could only feed peers or conditioners.

**Parties** (`clean/sec/events_parties.parquet`, about 1.2M rows): every party of each multi-party filing that involves our companies: `accn`, `form`, `filed`, `cik`, `company`, `role` (subject / filer / party) and `basis`, the rule that assigned the role: `header` (from the filing header), `single`, `periodic` (the only party filing periodic reports), `manager` (the only one not filing 13F), `prefix`, `activity`. Checked on 149 filings against their headers, the rules agreed on 147.

**Caveats:**
- **13D/13G stakes** are richer in the institutional-holdings card (`stakes_filings.parquet`, with stake size and intent flags). Ideas built on stakes belong to that cluster; here use them only as one event among others.
- **Form 144** became mandatory to file electronically in 2023: about 100-400 rows a year to 2022, then about 21,000 in 2023. Before 2023 it is far too sparse to use. Insider trades themselves are in the insider card.
- `role`, `side` and the merger-proxy side are heuristics. A merger proxy is called `acquirer` when the company filed an S-4 from 180 days before to 30 days after, else `target`.
- An 8-K reporting several items gives several rows with the same `accn`. Count filings, not rows, when measuring how often a firm files.
- Pre-2008 rows without an acceptance time (about 3% in 2004-2007) are known the session after the filing date.
- Counts include all mapped securities, members or not. Filter to universe members on `known` (`veyra.sec.events.member_events`).

## 3. Index membership (S&P 500 and Russell)

There is **no vendor membership list** for either index. We have the S&P 500 change events and an estimate of membership built from them, and the Russell reconstitution calendar; Russell membership is estimated from our own market-cap ranking ([decision 6](../decisions.md)). Code: `src/veyra/sec/index_changes.py` (tables), `src/veyra/research/alphas/dx/fl_events.py` (S&P 500 estimate), `src/veyra/research/intraday/alphas/r2_flows.py` and `src/veyra/research/intraday/calendar.py` (Russell proxy, event-day flags).

### S&P 500 changes

**Table** `clean/sec/events_sp500.parquet`: one row per (change, side), from Wikipedia's "Historical components of the S&P 500" changes table. 784 rows in all. **Usable from 2007**: 2005 has 4 rows and 2006 only 2 (the page is incomplete there), and rows before 2005 are not mapped to our securities. 2007-2011: 16-38 rows a year; 2012-2023: 509 rows (256 adds, 253 deletions), 30-59 a year.

**Fields:**
- `security_id`, `ticker`, `name`, `action` (`add` / `delete`), `reason`, `source`
- `announced`: the earliest citation date (mostly S&P Dow Jones Indices press releases) from 60 days before the effective date to the effective date. 94% of 2012-2023 rows have one (`announce_basis = 'citation'`; `'none'` otherwise).
- `known`: the session after `announced` (S&P publishes after the close, about 17:15 ET), capped at `effective`. Without a citation date, `known` is the effective date (conservative).
- `effective`: the change applies before the open of this session. `last_before`: the session before it; index funds trade at its close.
- `trade_day`, `trade_basis`, `trade_volume_ratio`: see caveats.
- Tickers are mapped to securities on `last_before`; 99% are mapped in 2012-2023 (84% in 2011).

**Known against effective (2012-2023):** `known` falls a median 6 calendar days before `effective` (10th-90th percentile 0-11). On 11% of rows `known` equals `effective`: no lead time.

**Point-in-time membership estimate** (`sp500_members_pit` in `fl_events.py`; `sp500_member_panel` caches it on the panel). For each session *t* and security:
- its status is that of its latest change public by *t* (add → in, delete → out), dated at the earlier of `known` and `effective`;
- securities with no change public yet are filled by point-in-time market cap at *t*, largest first, until 500 names are in.

Nothing after *t* is used. It is an estimate: long-standing members never removed enter only through the market-cap fill, and the fill can pick large firms that S&P would not add (eligibility rules, share classes). `sp500_eligible` in the same file adds rule proxies (market cap at least the 10th percentile of estimated members, positive trailing and latest-quarter GAAP net income) for "eligible but not yet added" ideas.

**Do not use `r2_flows.sp500_members`**: it sets a security's status before its first change from that change, so it knows which names will be added later.

### Russell reconstitution

**Table** `clean/sec/events_russell.parquet`: one row per reconstitution (June each year; a second one in December from 2026). Fields:
- `recon` (e.g. `2015-06`);
- `rank_day`: the day market caps are measured. The last business day of May to 2016; a day in early May in 2017-2022; the last business day of April from 2023;
- `preliminary`: the first add/delete lists, published after the close (the second Friday of June to 2016, by rule of thumb; five Fridays before `effective` from 2017);
- `effective`: after the close of this session (the last Friday of June, or the Friday before when that is the 29th or 30th); changes apply from the next session's open, so index funds trade at the close of `effective`;
- `basis`: `rule` (2004-2016, from the ground rules), `recalled_unverified` (2017-2021), `confirmed` (2022 on, from FTSE Russell releases); `source`.

**Timing.** The whole calendar is published in advance, so `rank_day`, `preliminary` and `effective` can be used as known dates from the start of each year. FTSE Russell's own lists are public from the session after `preliminary`, but we don't have them.

**Membership estimate ([decision 6](../decisions.md)).** Russell 1000/2000 membership is estimated from our own market-cap ranking on the rank day (the decision says end of May, Russell's rank-day rule; see the open questions for the 2017-2023 rank days). The existing proxy is `russell_migrations` in `r2_flows.py`:
- company market cap (point in time, one share class per company) ranked on `rank_day` among every security that was a universe member from 2011 on;
- the Russell 1000/2000 break sits near **our rank 900**, not 1,000, because Russell's ranking also includes REITs and other companies our universe drops;
- banding approximates Russell's rule from 2007: a member stays in its index unless it moves outside ranks 750-1,080;
- output: predicted moves down to the Russell 2000 (net index buying) and up to the Russell 1000 (net selling) at each June reconstitution.

It can estimate only the 1000/2000 boundary. The bottom of the Russell 2000 (about rank 3,000) is far below our top 2,000 by dollar volume and can't be estimated.

### Event-day flags

`calendar.calendar(sessions)` in `research/intraday/calendar.py` flags each session as `russell` (an `effective` date) and `sp_change` (an S&P 500 `trade_day`), plus option expiry, quarterly expiry, month and quarter ends and MSCI rebalance days. **`sp_change` is built on `trade_day` and so carries its hindsight** (below): use it to label the past, not to time a trade.

### Caveats

- **`trade_day` uses hindsight.** The source is unsure whether "effective" means the first session under the new membership or the last before it. `trade_day` picks whichever of the two had the bigger volume spike (`trade_basis = 'volume'`; `'default'`, i.e. `last_before`, without bars), which is known only after that day. In 2012-2023 it picks `effective` on 12% of rows. Use it to label a past event, never to time a trade before it. For timing, assume index funds trade at the close of `last_before`, and test `effective` as a variant.
- Many deletions are companies being acquired; they may stop trading soon after.
- Only S&P 500 changes are covered: no S&P 400/600, no Nasdaq-100.

## 4. Merger terms (extracted by a language model)

**Table** `clean/sec/merger_terms.parquet`: about 900 rows, one per (8-K, security), for 8-Ks with item 1.01 whose text names a merger agreement and per-share consideration. Read from the 8-K and its press release (EX-99) by a language model (`openai/gpt-4.1-mini`, temperature 0), so values are as stated in the filing and can contain extraction errors.

**Fields:** `accn`, `cik`, `security_id`, `accepted`, `known`, `model`, `is_merger_agreement`, `filer_role` (acquirer ~540 / target ~340 / merger of equals / other), `target`, `acquirer` (names), `structure` (merger ~780 / tender offer ~120), `consideration`, `cash_per_share`, `exchange_ratio`, `ratio_fixed`, `price_per_share` (headline value per target share; filled for 45%), `premium_pct` (only when stated; 9%), `deal_value_usd_m`, `expected_close` (free text), `termination_fee_usd_m` (68%), `reverse_termination_fee_usd_m`.

**Coverage: thin.** About 80-150 deals a year in 2012-2019, and only 16 in 2020-2021. Nothing after 2021. Only securities of the earlier top-1,000 universe. Mark any thesis on it as *short history, small sample*.

## 5. 8-K text and language-model scores: not available this round

- Raw text (the 8-K items and the EX-99 press release) is on disk for non-earnings 8-Ks of the earlier top-1,000 universe (about 1,900 securities), 2012-2021: about 24,000 accepted during the session and 77,000 overnight. Also on disk: the cover pages of 424B prospectuses (about 13,000) and of NT 10-K/10-Q notices (about 550). There is no clean table of this text.
- Language-model scores of 8-Ks (Jev) and filing-text features (`text_llm.py`) exist but are **deferred by the owner: they are not available to this round.**
- If a thesis needs 8-K body text, note it under "Open questions and data we lack". Build theses on 8-K items (section 2) instead.
- The same goes for 8-K **exhibit types** (e.g. an EX-17 resignation letter from a departing director): not in any table.

## 6. Filing text: sections, tone and change

The text of every 10-K, 10-Q and 8-K earnings release (item 2.02) of our CIKs, from 2004, cut into sections.

> **Coverage: built for the old top 1,000, and biased below it ([decision 3](../decisions.md)).** Text was fetched only for companies that were ever in the old top 1,000. In 2012-2023, a parsed 10-K exists for about 91% of security-months at ranks 1-1,000 but only about 42% at ranks 1,001-2,000 (about 64% of all members). The 42% are not a random sample: they are the lower-half names that were once large or liquid enough for the old universe. **No text alpha is tested until the SEC extension has fetched text for every company ever in the top 2,000, delisted ones included**, and that has been verified. Write theses for the whole universe and say whether a thesis needs the lower half.

**Sections** `clean/sec/text/sections/year=<Y>/<10-K|10-Q|8-K>.parquet`: one row per (filing, section), about 470,000 rows. Fields: `cik`, `accn`, `form`, `form_type`, `filed`, `accepted`, `known`, `period`, `section`, `source` (which document it came from, e.g. `10-K`, `EX-13`, `EX-99.1`), `n_words`, `n_headings`, `text` (the clean section text).
- `period` is EDGAR's period of report: the fiscal period end for 10-K and 10-Q, but **the event date for an 8-K** (for an earnings release, usually the release day), not the fiscal quarter. Link a release to its quarter through the next 10-Q/10-K or the fundamentals card.
- **Only one EX-99 per 8-K is parsed**: the first EX-99.1, else the first other EX-99.x. Usually that is the press release, but not always (some firms put the release in EX-99.2, or attach slides or a CFO commentary as EX-99.1). Other exhibits are on disk, unparsed.
- **`text` is plain lines**: one line per paragraph, heading or table row, with no markers for tables, cells or emphasis. Bold or italic is used only to count risk factors (`n_headings`) and is not stored. Ideas on the share of numbers or tables in a document must work from these lines or re-parse the raw documents (`data/raw/sec/text/filings/`).

| Form | `section` | Content | Found in 2012-2023 |
|---|---|---|---|
| 10-K | `1` | Business | 98-99% |
| 10-K | `1A` | Risk factors (required from FY2005) | 99% |
| 10-K | `3` | Legal proceedings | 52-61% (often a cross-reference) |
| 10-K | `7` | MD&A | 99% |
| 10-K | `7A` | Market risk | 84-85% |
| 10-Q | `I-2` | MD&A | 99% |
| 10-Q | `II-1A` | Risk factors (often "no material changes") | 43-57% |
| 8-K | `EX-99` | The earnings press release | 99% |

`n_headings` (risk-factor sections only) counts the risk factors: emphasised lines of 5 to 80 words. Older 10-Ks that put MD&A in the annual report to holders (EX-13) are parsed from it.

**Features** `clean/sec/text/features.parquet`: one row per section, same keys. Per row:
- `n_words`, `n_headings`;
- Loughran-McDonald word counts: `lm_negative`, `lm_positive`, `lm_uncertainty`, `lm_litigious`, `lm_strong_modal`, `lm_weak_modal`, `lm_constraining`;
- shares: `neg_share` (negative / words), `tone` ((positive − negative) / words), `unc_share`;
- change against the previous filing of the same form type and section by the same CIK: `prev_accn`, `prev_filed`, `cos_prev` (cosine similarity of content-word counts, the "lazy prices" measure), `jac_prev` (Jaccard), `dlog_words` (change in log length), `d_headings` (change in risk-factor count).

About 91-97% of rows have a previous filing to compare with. A 10-Q is compared with the previous 10-Q (usually the prior quarter), not the same quarter a year before; a thesis wanting the year-ago comparison must build it from the sections table.

**Status** `clean/sec/text/split_status/`: per filing and section, `found`, `found_ex13`, `short`, `by_reference` or `missing`, plus `n_words_doc` (whole-document length).

**Caveats:**
- **Mild look-ahead in the dictionary.** The Loughran-McDonald lists are the 1993-2025 master version, which includes words added after a filing was written.
- Section splitting is heuristic. Item 3 is often a cross-reference to a note, and 10-Q risk factors are often one line, so "missing" or "short" is common and not itself news.
- **Major customers** (`clean/sec/text/major_customers.parquet`, sentences like "customer X was 21% of net sales") and **text similarity between companies** belong to the company-links cluster. Ideas about a firm's own text belong here.

## 7. Dividends and splits

**Cash dividends.**
- In the daily bars: `dividend` (cash going ex that session) and `ret` (total return). Known at the ex-date at the latest.
- In the vendor's dividend records `raw/dividends.parquet` (Massive; about 740,000 rows for every US ticker, including funds): `ticker`, `ex_dividend_date`, `declaration_date`, `record_date`, `pay_date`, `cash_amount`, `currency`, `frequency` (0, 1, 2, 4, 12 a year...), `distribution_type` (recurring, special, supplemental, irregular, unknown).
- Matched to our securities on (ticker, ex-date) as in `dx/fl_div.py`: about 97-100% of members' bar dividends match. Members pay about 3,900-4,200 dividends a year (about 1,040-1,110 payers).
- **History depth:** the vendor records start in 2003-2004 (about 14,500-26,600 a year in 2004-2011, all tickers) and the bars' `dividend` from 2004. So a firm's dividend record (streaks of raises, a regular payment schedule) has up to eight years of history by 2012.

**When a dividend is known:**
- From the first session **after** `declaration_date` (declarations often come after the close).
- **Declaration dates are missing before mid-2012**: present for about 25% of members' dividends in 2012, then 92-100% from 2013. Without one, a dividend is known only at its ex-date.

**Splits** (`raw/splits.parquet`, Massive; and `split_factor` in the bars): `execution_date`, `split_from`, `split_to`, `adjustment_type` (forward_split, reverse_split, stock_dividend). **There is no announcement date**, so only the execution day is known. Announcement timing would need news (another cluster).

**Caveats:**
- The vendor records are a snapshot fetched in December 2026. `distribution_type` and `frequency` are the vendor's present labels; when each label could first have been known is not recorded.
- Records are keyed by ticker; tickers are reused. Always match on (ticker, ex-date) through the bars, never on ticker alone.

## 8. Also available to this cluster

From the price card:
- daily returns, prices and dollar volume;
- 2-digit SIC industry;
- point-in-time market cap, for scaling and conditioning.

These may scale or condition filing signals. An idea whose signal comes mainly from prices belongs in the price cluster.

## Open questions

- **Spin-off parents.** No field links a spin-off to its parent. Can the parent be found reliably (the parent's split factor on the distribution day in the bars, its 8-K items 2.01/8.01, the Form 10's text)? Not built.
- **Russell rank day.** Decision 6 says to rank at the end of May. The table's `rank_day` is the end of May only to 2016; it is early May in 2017-2022 (unverified for 2017-2021) and the end of April from 2023. The existing proxy uses `rank_day`. Confirm with the owner which to use.
- **Wrong EX-99.** How often the parsed EX-99 is not the earnings press release is not measured.
- **SPACs.** Former SPACs can't be told apart from other `registered_other` and `other` listings without the SIC history (6770, blank checks) or the S-4/merger records; not checked.
