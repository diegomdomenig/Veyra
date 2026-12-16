# Data card: SEC filings, corporate events and filing text

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/sec/filings.py`, `events.py`, `index_changes.py`, `merger_terms.py`, `eightk.py`, `r2_overnight.py`, `text.py`, `text_parse.py`; dividend matching in `src/veyra/research/alphas/dx/fl_div.py`) and the clean tables on 2026-12-16.*

> **Coverage note.** The SEC data is being extended from the top 1,000 to the top 2,000 stocks (December 2026). The filing index, the event calendar and the dividend data already cover the top 2,000. **Filing text does not yet**: see section 6. Structure, fields and timing rules below are final. Row counts are approximate and will grow.

## General rules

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
- `report`: EDGAR's "period of report". For 10-K and 10-Q, the fiscal period end. For 8-K, the date of the earliest event reported.
- `items`: for 8-Ks, the comma-separated item numbers (e.g. "2.02,9.01").

There is no `security_id` or `known` column: map `cik` through `security_ciks.parquet` and apply the timing rule above (`veyra.sec.events.known_expr`).

**What it holds.** Every form type, not just events. Among the most common:
- Form 4 (insider trades; see the insider card), 8-K, 424B2, SC 13G/A, 10-Q, 10-K, Form 3, 6-K, FWP;
- proxies: DEF 14A, DEFA14A, PRE 14A;
- registration and offerings: S-1, S-3, S-4, S-8, 424B3, 424B5, POS AM, EFFECT;
- others: 11-K (employee plans), ARS (annual report to holders), SD (conflict minerals), CT ORDER (confidential-treatment orders), CORRESP and UPLOAD (SEC comment-letter correspondence), 13F-HR (if the company is itself a manager).

**Useful timing facts (2012-2023):**
- 8-K: `filed` minus `report` has median 0 days; 13% are filed more than 4 days after the event they report.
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

**IPOs and lock-ups** (`clean/sec/events_ipos.parquet`, one row per security first trading after February 2004; about 2,500 by 2023):
- `kind`: `ipo` (final prospectus 424B4/424B1 from 7 days before to 3 after the first trade; about 1,500), `spinoff` (Form 10 in the two prior years; about 210), `registered_other` (an S-1 but no final prospectus: direct listings, SPAC mergers, uplistings; about 330), `other` (about 440).
- `first_date`, and the accession, CIK and dates of the pricing prospectus, the registration and the Form 10.
- Event rows: `ipo_registration` (first public S-1/F-1); `ipo` (first trading day, known that day); `lockup_expiry` (pricing date plus the lock-up length parsed from the prospectus, rolled to the next session). The length was parsed for about 95% of IPOs; the rest use 180 days (`estimated`). A parsed length is known once the prospectus is public, often one to three days after the first trade.
- A new listing is not in the universe on its first day; it enters only after a monthly rebuild. Lock-up expiries can fall while it is a member.

**Parties** (`clean/sec/events_parties.parquet`, about 1.2M rows): every party of each multi-party filing that involves our companies: `accn`, `form`, `filed`, `cik`, `company`, `role` (subject / filer / party) and `basis`, the rule that assigned the role: `header` (from the filing header), `single`, `periodic` (the only party filing periodic reports), `manager` (the only one not filing 13F), `prefix`, `activity`. Checked on 149 filings against their headers, the rules agreed on 147.

**Caveats:**
- **13D/13G stakes** are richer in the institutional-holdings card (`stakes_filings.parquet`, with stake size and intent flags). Ideas built on stakes belong to that cluster; here use them only as one event among others.
- **Form 144** became mandatory to file electronically in 2023: about 100-400 rows a year to 2022, then about 21,000 in 2023. Before 2023 it is far too sparse to use. Insider trades themselves are in the insider card.
- `role`, `side` and the merger-proxy side are heuristics. A merger proxy is called `acquirer` when the company filed an S-4 from 180 days before to 30 days after, else `target`.
- An 8-K reporting several items gives several rows with the same `accn`. Count filings, not rows, when measuring how often a firm files.
- Pre-2008 rows without an acceptance time (about 3% in 2004-2007) are known the session after the filing date.
- Counts include all mapped securities, members or not. Filter to universe members on `known` (`veyra.sec.events.member_events`).

## 3. Index membership: S&P 500 changes and Russell reconstitution

**S&P 500** (`clean/sec/events_sp500.parquet`): one row per (change, side), from Wikipedia's "Historical components of the S&P 500" changes table. About 30-60 rows a year in 2012-2023.
- `security_id`, `ticker`, `name`, `action` (`add` / `delete`), `reason`
- `announced`: the earliest citation date (mostly S&P Dow Jones Indices press releases) from 60 days before the effective date. 91% of rows have one (`announce_basis = 'citation'`).
- `known`: the session after `announced` (S&P publishes after the close, about 17:15). Without a citation date, `known` is the effective date (conservative).
- `effective`, `last_before` (the session before `effective`)
- `trade_day`, `trade_basis`, `trade_volume_ratio`: see caveats.
- Tickers are mapped to securities on `last_before`; 95-100% are mapped in 2012-2023.

**Russell** (`clean/sec/events_russell.parquet`): one row per annual reconstitution: `rank_day`, `preliminary` (first add/delete lists, published after the close) and `effective` (after the close), with `basis` and `source`. **It is a calendar only: there is no Russell membership list.** Dates for 2004-2016 follow the published rule; 2017-2021 are marked `recalled_unverified`; 2022 on are confirmed from FTSE Russell releases.

**Caveats:**
- **`trade_day` uses hindsight.** The source is unsure whether "effective" means the first session under the new membership or the last before it. `trade_day` picks whichever of the two had the bigger volume spike, which is known only after that day. Use it to label a past event, never to time a trade before it. For timing, assume index funds trade at the close of `last_before`, and test `effective` as a variant.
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

## 6. Filing text: sections, tone and change

The text of every 10-K, 10-Q and 8-K earnings release (item 2.02) of our CIKs, from 2004, cut into sections.

> **Coverage: built for the top 1,000.** In 2012-2023, a parsed 10-K exists for about 91% of security-months at ranks 1-1,000 but only about 42% at ranks 1,001-2,000 (about 64% of all members). It may be extended. Write theses for the whole universe, but expect the lower half to be thin and say whether a thesis needs it.

**Sections** `clean/sec/text/sections/year=<Y>/<10-K|10-Q|8-K>.parquet`: one row per (filing, section), about 470,000 rows. Fields: `cik`, `accn`, `form`, `form_type`, `filed`, `accepted`, `known`, `period`, `section`, `source` (which document it came from), `n_words`, `n_headings`, `text` (the clean section text).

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
