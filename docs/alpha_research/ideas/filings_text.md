# Alpha ideas: SEC filing text (FL-T)

*Ideation agent FL-T, cluster "SEC filings, corporate events and filing text", focus: the text of 10-Ks, 10-Qs and earnings releases (card section 6, and section 1 for timing). Written 2026-12-16, before any data was seen, as if at the end of 2023. No statistic on returns was computed. Prefix `FT`.*

## Counts

First pass: **140** distinct theses. Second pass: **96** kept as full theses below, 28 merged into another thesis as a variant, 16 removed (listed in the appendix). Conditioners (16) are listed separately and are not in the counts.

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum and drift | 0 | 3 | 32 | 18 | 53 |
| Reversal and overreaction | 1 | 0 | 6 | 2 | 9 |
| Event-driven | 1 | 2 | 7 | 5 | 15 |
| Relative value | 0 | 0 | 1 | 0 | 1 |
| Risk premia and quality | 0 | 0 | 0 | 18 | 18 |
| **Total** | **2** | **5** | **46** | **43** | **96** |

Priority: 16 A, 52 B, 28 C.

Filing text is a slow source: a firm writes four releases, three 10-Qs and one 10-K a year, so most theses sit at one to twelve months. The few fast ones (FT13, FT29, FT72, FT88, FT94-FT96) use the exact acceptance time and the gap between the release and the filing.

**Reading the old results.** Text was fragile in the old library (top 1,000, 2012-2019): best variants 0.5-0.9, medians near zero. Three old ideas were clearly *negative* with the sign they were given: "upbeat releases fade" (`dx_abtone_pr`), "more constraining language is bad" (`dx_constraining_lang`) and "a growing legal section is bad" (`dx_legal_item3_growth`). I read these as evidence for the opposite mechanism (tone carries information; constrained firms earn a premium; legal text arrives after the price fell) and propose new constructions on that mechanism (FT28, FT37, FT39) instead of repeating the old ones. Elsewhere the design choices that differ from the old library are: (a) a year-ago baseline for quarterly text, (b) paragraph-level change in place of whole-section cosine, (c) signing every change measure, (d) fixed topic word lists counted against the firm's own history, and (e) separating the release-day reaction from the text signal.

## Conventions used in every construction

These are written once so that each thesis can be short. An implementer should build them as shared helpers.

**Tables.** `F` = `clean/sec/text/features.parquet` (one row per filing section). `S` = `clean/sec/text/sections/year=*/<form>.parquet` (same keys, plus `text`). `ST` = `clean/sec/text/split_status/` (`status`, `n_words_doc`). Sections: 10-K `1`, `1A`, `3`, `7`, `7A`; 10-Q `I-2` (MD&A), `II-1A`; 8-K `EX-99` (the first EX-99 exhibit of an item 2.02 8-K, EX-99.1 preferred). Amendments (10-K/A, 10-Q/A) are not in these tables.

**C1. Timing.** Every value computed from a filing is usable from that filing's `known` (acceptance before 15:30 New York: same session; otherwise the next session). Baselines are earlier filings of the same CIK, each already known. Never use `filed`, `period` or `accepted` as the availability date. Map `cik` to `security_id` with `security_ciks.parquet`; both share classes get the same value. If a CIK has two filings of one form type for one `period`, keep the first by `known`.

**C2. HOLD(h).** A filing's value is live on the daily panel from `known` for `h` sessions, or until the next filing of the same family (same form type and section) becomes known, whichever is first. After that the stock has no value (NaN, no position). "0-fill" means: universe members with no live value get 0, so the stocks with an event are traded against all the rest; used for sparse event flags.

**C3. Normalisers.**
- `RANK(x)`: cross-sectional rank over universe members with a live value that day, scaled to [−0.5, 0.5]. Unless a construction says otherwise, the final daily score is `RANK` of the described quantity with the stated sign.
- `IND(x)`: x minus the same-day median of x over live members of the same 2-digit SIC (at least 5 names; otherwise the universe median).
- `OWNZ(x, n)`: (x − mean of the firm's previous n values) / (standard deviation of those n values), previous values = same form type and section, at least 4 of them (3 for annual series), clipped to ±4. Default n = 8 for quarterly series, 5 for annual.
- `FYDM(x)`: x minus the median of x over all filings of the same form type and section that became known in the 252 sessions before this filing's `known`. Removes waves that hit every filer (new accounting standards, 2020, the November 2020 risk-factor rule).

**C4. Baselines.**
- `PREV`: the previous filing of the same form type and section by the CIK (what `F.prev_accn` points to). For a 10-K this is last year's 10-K. For a 10-Q it is the prior quarter's 10-Q (for a first-quarter 10-Q, the third-quarter 10-Q of the year before).
- `YA` (year ago): for a 10-Q, the CIK's 10-Q whose `period` is 350-380 days before this one's. For an earnings release, the CIK's release whose `known` is 335-395 days before this one's, nearest to 364 (do not rely on the 8-K `period` field, which is the event date). For a 10-K, `YA` = `PREV` if its `period` is 330-400 days earlier, else missing. If the baseline is missing the value is NaN.
- `d_ya(x)` = x(now) − x(YA). `d_prev(x)` = x(now) − x(PREV).

**C5. Text units** (from `S.text`, which is clean lines joined by line breaks; a line is a paragraph, a heading or a table row; numbers and punctuation are kept, tabs are not).
- *Tokens*: lowercase `[a-z]+`, as `veyra.sec.text_parse.tokens`. *Content words*: tokens minus the stopword list of `text_parse` and one-letter words.
- *Numeric token*: regex `\(?\$?\d[\d,]*(\.\d+)?\)?%?`.
- *Table line*: a line with fewer than 4 tokens, or with at least 3 numeric tokens and no more than 3 tokens per numeric token.
- *Prose paragraph*: a line with at least 12 tokens that is not a table line.
- *Sentence*: prose paragraphs split on `(?<=[.!?])\s+(?=[A-Z"“])`, keeping pieces of at least 5 tokens.
- *Heading*: a line of at most 15 tokens that does not end in a full stop.

**C6. Paragraph matching** between a current section text A and a baseline text B. For each prose paragraph p of A take its content-word set; `match(p)` = the highest Jaccard similarity between that set and the content-word set of any prose paragraph of B. p is **kept** if match ≥ 0.8, **edited** if 0.4 ≤ match < 0.8, **new** if match < 0.4. A paragraph of B is **dropped** if its highest match against A is < 0.4. `new_share` = words in new paragraphs / words in all prose paragraphs of A. `drop_share` = words in dropped paragraphs / words in prose paragraphs of B. Thresholds 0.4 / 0.8 are the base case; 0.3 / 0.7 is a robustness variant everywhere.

**C7. MD&A subsections** (10-K `7`, 10-Q `I-2`). A subsection starts at a heading matching its pattern and ends at the next heading matching any pattern in this list, or at the section end. If its heading is not found the subsection is missing (NaN, not news).
- `OVERVIEW`: from the section start to the first heading matching `results of operations`; if none, the first 15% of the words.
- `RESULTS`: `^(consolidated )?results of operations|^comparison of`.
- `LIQ`: `^liquidity( and capital resources)?|^capital resources|^financial condition`.
- `CAE`: `^critical accounting (policies|estimates)|^significant accounting (policies|estimates)|^use of estimates`.
- Other boundary headings: `off-balance|contractual obligations|recent(ly issued)? accounting|quantitative and qualitative|^outlook|non-gaap`.

**C8. Parts of an earnings release** (`EX-99`).
- `HEADLINE`: the lines before the first line that contains a date of the form `<Month> <d>, <yyyy>` together with `--`, a dash character, `PRNewswire`, `BUSINESS WIRE`, `GLOBE NEWSWIRE` or `Marketwire`; at most the first 6 lines. If no such line, the first 2 lines.
- `NARRATIVE`: the prose paragraphs after the headline and before the first of: a heading matching `^(about |forward-looking|safe harbor|cautionary|conference call|webcast|non-gaap|use of non-gaap|reconciliation|investor (relations )?contacts?|contacts?:)`, or the first run of 10 consecutive table lines.
- `QUOTES`: the text between double quotation marks (straight or curly) inside the narrative, pieces of at least 8 tokens.
- `SAFE`: all prose paragraphs of the whole exhibit containing `forward-looking|safe harbor|private securities litigation reform act|actual results (may|could|to) differ`.
- `TABLES`: the table lines of the whole exhibit.

**C9. The release-day reaction.** The press release often reaches the wire before the 8-K reaches EDGAR, so the reaction can fall on the session before `known`. `AR_EVT` = the stock's close-to-close return minus the same-day median return of its 2-digit SIC, summed over sessions `known − 1` and `known`. It is usable from `known + 1`. Release theses have two standard variants: **immediate** (enter at `known`, text only) and **post-reaction** (enter at `known + 1`, with the score residualised cross-sectionally on `AR_EVT` among stocks whose release became known in the last h sessions). The same definition applies to 10-K and 10-Q filings where a thesis asks for a filing-day reaction. Prices are used only this way (to control or condition), as the card allows.

**C10. Word lists.** `RATE(L, text)` = number of matches of list L per 1,000 tokens of the text. Matching is on lower-cased text with word boundaries; `*` means any word ending. Lists were written from ordinary accounting vocabulary in use well before 2012, not from outcomes. A firm's *first appearance* of L in a section = RATE > 0 now and RATE = 0 in that section of each of its previous 4 filings of the same form type (previous 2 for 10-Ks), with at least that many previous filings.

- `L_FWD` (forward-looking): `will`, `expect*`, `anticipat*`, `intend*`, `believe*`, `estimat*`, `forecast*`, `project(s|ed|ing)`, `outlook`, `guidance`, `target*`, `going forward`, `next (quarter|year|fiscal)`, `remainder of`, `full[- ]year`, `upcoming`. A *forward-looking sentence* contains one of these and does not contain `forward-looking statement`.
- `L_NONGAAP`: `non-gaap`, `adjusted`, `pro forma`, `excluding`, `ebitda`, `core (earnings|results)`, `normalized`, `organic`, `constant currency`, `free cash flow`, `cash earnings`, `underlying`.
- `L_GAAP`: `gaap` not preceded by `non-`, `net (income|loss|earnings)`, `(diluted |basic )?(earnings|loss) per share`, `operating (income|loss)`.
- `L_LIQ` (liquidity distress): `going concern`, `substantial doubt`, `forbearance`, `event of default`, `default under`, `waiver*`, `not in compliance`, `covenant (violation|breach)`, `breach of (a |the )?covenant`, `insufficient (liquidity|cash|funds)`, `liquidity constraints?`, `borrowing base (redetermination|reduction)`, `restructur* (our|the) (debt|indebtedness)`, `chapter 11`, `amend* (and extend|the credit (agreement|facility))`.
- `L_COV`: `covenants?`.
- `L_RAISE` (need for capital): `raise additional (capital|funds|financing)`, `need* (to raise |to obtain )?additional (capital|financing|funding)`, `additional (equity|debt) financing`, `seek additional`, `at-the-market`, `(fund|finance) our operations (into|through|until)`, `incurred (net )?losses since (our )?inception`, `substantial additional (capital|funding)`, `dilut*`.
- `L_SUFF` (sufficiency sentence): a sentence matching `(believe|expect|anticipate)[^.]{0,250}(sufficient|adequate)[^.]{0,250}((next|at least)[^.]{0,20}(twelve|12|eighteen|18|twenty-four|24) months|foreseeable future)`.
- `L_IMPAIR`: `impairment*`, `impaired`, `write-?(down|off)s?`, `triggering event`, `carrying (value|amount)`, `fair value[^.]{0,60}exceed*`, `reporting units?`.
- `L_RESTR`: `restructuring`, `workforce reduction`, `reduction in force`, `headcount reduction*`, `layoffs?`, `severance`, `(facility|plant|store) closures?`, `cost[- ]reduction (program|initiative|plan)s?`, `exit costs`.
- `L_MW` (control weakness): `material weakness*`, `restate*`, `not effective`, `ineffective`, `significant deficienc*`, `remediat*`.
- `L_INVEST` (investigations and suits): `subpoena*`, `civil investigative demand`, `wells notice`, `department of justice`, `grand jury`, `attorney(s)? general`, `(formal|informal|internal) (investigation|inquiry)`, `class action*`, `derivative (action|suit|complaint)s?`, `whistleblower`, `foreign corrupt practices`, `qui tam`, `consent decree`, `special committee`.
- `L_EXEC`: `interim (chief|ceo|cfo|president)`, `resign*`, `succession`, `(departure|retirement|transition) of (our|the) (chief|ceo|cfo|president|founder)`, `new (chief|ceo|cfo)`, `(chief executive|chief financial) officer` within the same sentence as `appoint*|depart*|search|transition|terminat*`.
- `L_COMP` (Li, Lundholm and Minnis): `competition`, `competitors?`, `competitive`, `competes?`, `competing`, not counted when one of `not`, `less`, `few`, `limited` occurs in the 3 tokens before.
- `L_PRICE_UP`: `price increases?`, `pricing actions?`, `(higher|increased|improved|favorable) (average )?(selling )?pric(es|ing)`, `price realization`.
- `L_PRICE_DN`: `pricing pressures?`, `price (reductions?|decreases?|erosion|concessions?|competition)`, `(lower|decreased|unfavorable) (average )?(selling )?pric(es|ing)`, `discounting`, `promotional (activity|environment|pricing)`, `markdowns?`.
- `L_COST_UP`: `(higher|increased|rising) (raw material|input|commodity|labor|wage|freight|transportation|fuel|energy)s? costs?`, `cost inflation`, `inflationary (pressures?|environment)`, `wage (inflation|pressures?)`.
- `L_DEM_UP`: `(strong|stronger|increased|robust|growing|higher) demand`, `(record|growing|higher|increased) (backlog|orders|bookings)`.
- `L_DEM_DN`: `(weak|weaker|soft|softer|lower|reduced|decreased|declining|slowing|slower) demand`, `softness`, `softening`, `(order|project|shipment|customer) (delays?|deferrals?|cancellations?|push-?outs?)`, `(lower|decreased|declining) (backlog|orders|bookings|volumes?|traffic)`, `destocking`, `(longer|elongated) sales cycles?`.
- `L_INV`: `excess (and obsolete )?inventor*`, `obsolescence`, `inventory (write-?downs?|reserves?|charges?|corrections?|build)`, `elevated inventor*`, `channel inventor*`, `slow-moving`.
- `L_AR`: `allowance for (doubtful accounts|credit losses)`, `bad debts?`, `collectab*`, `collectib*`, `extended payment terms`, `days sales outstanding`, `past due`, `customer bankruptc*`.
- `L_SUPPLY`: `shortages?`, `supply (constraints?|disruptions?)`, `capacity constraints?`, `unable to (meet|satisfy|fulfil*) demand`, `(long|longer|extended) lead times`, `sold out`, `on allocation`.
- `L_ACCT`: `change in (accounting )?(estimate|principle|method)s?`, `changed (our|the) (method|estimate|policy)`, `reclassif*`, `revis* (our )?(estimate|useful li)*`, `out-of-period`, `immaterial (error|correction)s?`, `prior[- ]period (adjustment|error)s?`.
- `L_RP`: `related part(y|ies)`.
- `L_STRAT`: `strategic alternatives`, `strategic review`, `review of strategic`, `explor* (a )?(potential |possible )?sale`, `financial advisors? to (assist|explore|evaluate)`, `unsolicited (proposal|offer|indication)`.
- `L_ACQ`: `acquisitions?`, `acquired`, `integration`, `purchase price`, `business combinations?`.
- `L_INC`: `increas*`, `higher`, `grew`, `growth`, `improv*`, `rose`, `gain*`. `L_DEC`: `decreas*`, `lower`, `declin*`, `fell`, `reduc*`, `deteriorat*`, `weaker`.
- `L_TRANS` (verifiably temporary causes): `weather`, `hurricanes?`, `storms?`, `flood*`, `wildfires?`, `calendar shift`, `timing of (easter|the holidays?|orders|shipments)`, `fewer (selling|shipping|business) days`, `(extra|53rd) week`, `strike`, `work stoppage`, `(plant|facility|mine) (outage|shutdown|fire)`.
- `L_MACRO` (vague external causes): `macroeconomic`, `economic (conditions|environment|uncertainty|headwinds)`, `challenging (environment|market|conditions)`, `headwinds?`, `market conditions`, `industry-wide`, `geopolitical`, `uncertain (environment|times)`.
- `L_FX`: `foreign (currency|exchange)`, `exchange rates?`, `constant currency`, `currency (headwinds?|translation|fluctuations?)`, `stronger (u\.s\. )?dollar`.
- `L_ONE`: `one-time`, `non-?recurring`, `unusual (items?|charges?)`, `special (items?|charges?)`, `infrequent`, `items affecting comparability`, `certain items`.
- `L_SUPER`: `record`, `strong`, `robust`, `exceptional`, `outstanding`, `tremendous`, `excellent`, `remarkable`, `stellar`, `momentum`, `best[- ]ever`, `all-time`.
- `L_REASSURE`: `remain* confident`, `confident in our`, `well[- ]positioned`, `on track`, `solid foundation`, `cautiously optimistic`, `temporary`, `transition(al)? year`, `taking (decisive )?actions?`, `despite (these|the) challenges`, `fundamentals remain`, `long[- ]term (value|growth|strategy|opportunity)`.
- `L_CONCESS`: `despite`, `however`, `although`, `notwithstanding`, `nevertheless`, `offset (in part )?by`, `partially offset`, `more than offset`.
- `L_VAGUE`: `generally`, `largely`, `substantially`, `somewhat`, `relatively`, `various`, `from time to time`, `to some extent`, `among other things`, `and other factors`, `we believe`.
- `L_BUYBACK`: `repurchas*`, `buybacks?`. `L_SUSPEND`: `(suspend*|suspension|discontinu*|paus*)[^.]{0,60}(dividends?|repurchas*)`.
- `L_CYBER`: `cyber*`, `data breach*`, `security breach*`, `hackers?`, `malware`, `ransomware`, `phishing`, `unauthorized access`, `denial[- ]of[- ]service`, `information security`.
- `L_RATE`: `interest rates?`, `libor`, `variable[- ]rate`, `floating[- ]rate`. `L_COMMOD`: `commodit*`, `raw materials?`, `crude oil`, `natural gas`, `steel`, `aluminum`, `copper`, `resin`, `fuel`, `corn`, `wheat`.

**C11. Loughran-McDonald counts.** `F` holds `lm_*` counts, `neg_share`, `tone` = (positive − negative) / words, `unc_share`. The master dictionary records the year each word was added; a point-in-time variant counts only words added on or before the filing year. Where a thesis needs tone of a part of a section (new paragraphs, a subsection, quotes), recount from `S.text` with the same lists.

**C12. Coverage.** Each thesis says which half it needs. "Top half" = judge it on ranks 1-1,000 until the text extension is finished. See "Open questions" for a selection problem in the lower half as it stands today.

---

## A. How much the text changed, and what was added or removed

#### FT1 · `tenk_stability_composite` — stable 10-Ks beat rewritten ones, all sections together
- **Thesis:** A firm that changes its annual report has something new to tell, and what must be newly disclosed is more often bad than good. Investors compare this year's document with last year's poorly, so the price adjusts over months. Averaging over sections should be steadier than any single section, which is where the old library was fragile.
- **Origin:** adapted from Cohen, Malloy and Nguyen, "Lazy Prices" (JF 2020) (checked).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `F.cos_prev`, `F.jac_prev` for 10-K sections `1`, `1A`, `7`, `7A`; each known at the 10-K's `known`.
- **Construction:** For each 10-K and each section present, z = `FYDM(cos_prev)` divided by the standard deviation of `cos_prev` over the same trailing-252-session set of filings. Score = mean of z over the sections present (at least 2). HOLD(252). High = stable = long.
- **Variants:** (a) all four sections, equal weight [expected strongest: diversifies parsing noise]; (b) `1A` and `7` only; (c) `jac_prev` in place of `cos_prev`; (d) HOLD(126); (e) `IND` in place of `FYDM`.
- **Predictions:** positive; stronger in the smaller half of the top 1,000, in firms with few 8-Ks, and in months 2-9 after the filing, not in the first days; doubt it if the sign differs between (a) and (c) or if all of it comes from the filing week.
- **Closest known factor / old idea:** `dx_rf_change` (0.87 best, 0.36 median, Item 1A only, raw cosine) and `dx_biz_desc_shift`. New: a composite across sections, with the yearly wave removed.
- **Priority:** A: the best-documented effect in this data, in a construction built to be steadier.

#### FT2 · `rf_net_additions` — more risk factors than last year
- **Thesis:** Lawyers add a risk factor when a risk has become concrete enough to create liability if left unsaid. A firm that lists more risks than last year is telling us that its outlook worsened, in a section few investors reread.
- **Origin:** adapted from Cohen, Malloy and Nguyen (2020) (checked) and Li, "Do stock market investors understand the risk sentiment of corporate annual reports?" (2006) (checked, from summaries).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `F.d_headings`, `F.n_headings`, `F.dlog_words` for 10-K `1A`; known at `known`.
- **Construction:** g = `d_headings` / (`n_headings` − `d_headings`), the growth of the count against last year's count; set missing if last year's count < 5 or |g| > 1 (a parsing change, e.g. the firm changed how it emphasises captions). Score = −`FYDM(g)`. HOLD(252).
- **Variants:** (a) g from the count [base]; (b) `dlog_words` of `1A` in place of g; (c) mean of the ranks of (a) and (b) [expected strongest: the count is noisy where captions are not emphasised]; (d) HOLD(126); (e) additions only: −max(g, 0) with 0-fill.
- **Predictions:** negative for additions; stronger where the stock did not fall in the 63 sessions before the filing (the risk is not yet in the price) and in the lower half; doubt it if (a) and (b) disagree in sign, or if the effect lives only in FY2020, when a rule change and the pandemic moved every count.
- **Closest known factor / old idea:** `dx_rf_change` used cosine similarity (unsigned). This is the direction of the change.
- **Priority:** A: signed, cheap, and already in the features table.

#### FT3 · `rf_new_paragraph_share` — genuinely new risk text, by paragraph
- **Thesis:** Cosine similarity of word counts misses what matters: a firm can reorder and reword without saying anything new, or add one new paragraph that matters a great deal. Matching paragraphs isolates text with no counterpart last year, which is the new information.
- **Origin:** new construction; mechanism from Cohen, Malloy and Nguyen (2020) (checked).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` for 10-K `1A`, this year and `PREV`; known at `known`.
- **Construction:** C6 with A = this year's `1A`, B = last year's. Score = −`FYDM(new_share)`. HOLD(252).
- **Variants:** (a) `new_share` [base]; (b) count of new paragraphs / count of prose paragraphs; (c) new paragraphs that also contain a numeric token or a capitalised word that is not sentence-initial (specific additions) [expected strongest]; (d) thresholds 0.3 / 0.7; (e) HOLD(126).
- **Predictions:** negative; stronger for (c) than (a); stronger when the 10-K is filed apart from the earnings release; doubt it if it is no better than the cosine version (FT1 restricted to `1A`), which would mean the extra work adds nothing.
- **Closest known factor / old idea:** `dx_rf_change`; the old `dx_llm_rf_specific` tried to type additions with a language model (−0.24). This needs no model.
- **Priority:** A: directly measures "new text", which the bag-of-words measure only approximates.

#### FT4 · `rf_retired_risks` — risk factors that were removed
- **Thesis:** Removing a risk factor is rare, because leaving it in costs nothing. When a firm does remove risk text, the risk has been resolved (a lawsuit settled, a debt refinanced, an approval obtained), and the market may still be discounting it.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` for 10-K `1A`, this year and `PREV`; `F.d_headings`.
- **Construction:** C6. Score = `FYDM(drop_share)`, set to missing when `new_share` > 0.5 (a full rewrite, where dropped text is not information). HOLD(252). High = much removed = long.
- **Variants:** (a) `drop_share` [base]; (b) net removal: `drop_share` − `new_share` [expected strongest]; (c) removal with a falling count: `d_headings` < 0 only; (d) HOLD(126).
- **Predictions:** positive; stronger after a year of weak returns (the risk had been priced) and for dropped paragraphs containing `L_LIQ`, `L_INVEST` or `L_COV` terms; doubt it if removal goes with poor returns, which would mean removals mark firms simplifying after shrinking.
- **Closest known factor / old idea:** none in the old library; the mirror of FT3.
- **Priority:** B: plausible and asymmetric, but removals may be mostly tidying.

#### FT5 · `rf_elaboration` — existing risks described at greater length
- **Thesis:** When a known risk grows, the firm does not add a new heading; it lengthens the paragraph under the old one. Words per risk factor rising, with the count unchanged, marks a risk that is becoming real.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `F.n_words`, `F.n_headings` for 10-K `1A`, now and `PREV`; `S.text` for the edited-paragraph variant.
- **Construction:** w = `n_words` / `n_headings` (missing if `n_headings` < 5). e = log(w now) − log(w PREV). Score = −`FYDM(e)`. HOLD(252).
- **Variants:** (a) words per heading [base]; (b) from C6: (words in edited paragraphs now − words in their matched paragraphs last year) / last year's prose words [expected strongest: does not depend on the heading count]; (c) only filings with |`d_headings`| ≤ 2; (d) HOLD(126).
- **Predictions:** negative; stronger in (c); doubt it if it is just FT2 again (correlation with FT2 above 0.7).
- **Closest known factor / old idea:** `dx_rf_change`. Separates elaboration from addition.
- **Priority:** B: a distinct margin of change that nobody separates.

#### FT6 · `rf_top_risk_change` — the first risk listed is no longer the same
- **Thesis:** Firms list their most significant risks first (the SEC asks for it). A new paragraph in the opening of Item 1A means management's view of its main risk changed.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `S.text` for 10-K `1A`, now and `PREV`.
- **Construction:** Take the first 5 prose paragraphs of at least 40 tokens in each year's `1A` (skipping any that contain `forward-looking` or `summary of risk`). Flag = 1 if at least 2 of this year's 5 have match < 0.4 against *all* of last year's `1A` paragraphs (new and placed first), else 0. Score = −flag, 0-fill, HOLD(63).
- **Variants:** (a) as above; (b) at least 1 of the first 3; (c) new against last year's first 10 only (promotion of an old risk counts too); (d) HOLD(126).
- **Predictions:** negative; stronger outside FY2020 (when a rule change made many firms add a summary); doubt it if (c), which counts mere reordering, is as strong as (a).
- **Closest known factor / old idea:** none.
- **Priority:** C: a sharp idea resting on a loose parsing rule.

#### FT7 · `tenq_mda_yoy_stability` — the quarterly MD&A against the same quarter a year ago
- **Thesis:** A 10-Q's MD&A is written from last year's same-quarter template. Comparing with the previous quarter mixes in seasonal wording and the different structure of year-to-date discussion; comparing with a year ago isolates real change. Large change predicts weak returns as in the annual case, three times a year.
- **Origin:** adapted from Cohen, Malloy and Nguyen (2020), who compare with the same quarter a year before (checked); the old library compared with the previous quarter.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` for 10-Q `I-2`, now and `YA`; known at the 10-Q's `known`.
- **Construction:** Cosine similarity of content-word counts (as `text_parse.cosine`) between this 10-Q's `I-2` and the `YA` 10-Q's `I-2`. Score = `FYDM(cos_ya)`. HOLD(63). High = stable = long.
- **Variants:** (a) cosine vs `YA` [expected strongest]; (b) 1 − `new_share` from C6 vs `YA`; (c) `F.cos_prev` (previous quarter) as the control the old library used; (d) HOLD(32); (e) mean of the last 3 quarters' (a), HOLD(126).
- **Predictions:** positive; (a) and (b) stronger than (c); stronger for 10-Qs filed more than 5 sessions after the release; doubt it if (c) beats (a).
- **Closest known factor / old idea:** `dx_unexplained_text_change` (0.62 best, 0.34 median; previous-quarter cosine, residualised on fundamentals). New baseline, no fundamentals.
- **Priority:** A: the brief's own question, with a clear reason to expect the year-ago baseline to be cleaner.

#### FT8 · `change_vs_own_habit` — a firm that rewrites when it usually doesn't
- **Thesis:** Some firms rewrite every year and some never do. The level of change is partly a habit; the news is the departure from the habit.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `F.cos_prev` for 10-K `1A` and `7`, and for 10-Q `I-2` (or the year-ago cosine of FT7).
- **Construction:** For each filing, u = −`OWNZ(cos_prev, n)` per section (n = 5 for 10-K, 8 for 10-Q); filing value = mean of u over its sections. Score = −value. HOLD(63) for 10-Q, HOLD(126) for 10-K; when both are live, use the more recent.
- **Variants:** (a) 10-K and 10-Q pooled [base]; (b) 10-K only, HOLD(252); (c) 10-Q only with the year-ago cosine [expected strongest]; (d) flag version: u > 2, 0-fill.
- **Predictions:** negative for unusual change; stronger for firms whose own history of change is very stable (small standard deviation); doubt it if the level (FT1, FT7) subsumes it.
- **Closest known factor / old idea:** `dx_pr_template_break` used the same own-history z on releases (0.50 best, −0.25 median). Here on the audited filings.
- **Priority:** B: separates habit from news; may duplicate FT1 and FT7.

#### FT9 · `idiosyncratic_change` — change that the firm's industry did not share
- **Thesis:** Much text change is common: a new accounting standard, a regulation, a shock to the industry. That part is known to everyone. Only change beyond what peers made that year is firm-specific news.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `F.cos_prev` for 10-K `1A` and `7`; 2-digit SIC from the price card.
- **Construction:** For each 10-K section, r = `cos_prev` minus the median `cos_prev` of the same section over 10-Ks of the same 2-digit SIC that became known in the 252 sessions before (at least 8 filings, else all industries). Score = mean of r over `1A` and `7`. HOLD(252). High = more stable than peers = long.
- **Variants:** (a) industry median [base]; (b) residual from a cross-sectional regression of `cos_prev` on industry dummies and log `n_words`; (c) `1A` only; (d) the common part alone (the industry median) as a placebo, which should not predict.
- **Predictions:** positive; the placebo (d) near zero; doubt it if (d) is as strong as (a), which would mean the effect is an industry effect that neutralisation will remove anyway.
- **Closest known factor / old idea:** `dx_rf_change`. Removes the industry wave.
- **Priority:** B: the portfolio is industry-neutral anyway, so the gain over FT1 may be small.

#### FT10 · `first_break_after_stability` — the first rewrite after years of copy-paste
- **Thesis:** A firm that has filed nearly the same risk factors and MD&A for three years and then changes them has had a real break: new management, a new problem or a new business. The market is least prepared for change in the firms it thinks it knows.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `F.cos_prev` for 10-K `1A` and `7`, this year and the previous three 10-Ks.
- **Construction:** For each section, q = the percentile of `cos_prev` among 10-Ks known in the trailing 252 sessions. Flag = 1 if this year's q < 0.25 and each of the previous three years' q > 0.5, in either section. Score = −flag, 0-fill, HOLD(252).
- **Variants:** (a) as above; (b) previous two years; (c) thresholds 0.2 / 0.6; (d) continuous: (mean q of previous three years) − (q now), ranked [expected strongest: more names].
- **Predictions:** negative; stronger for older, larger firms; doubt it if breaks coincide mostly with mergers (check by excluding firms with an `8k_2.01` event in the year; that exclusion is a variant to add).
- **Closest known factor / old idea:** none.
- **Priority:** B: sparse but a clean story.

#### FT11 · `new_vocabulary_share` — words the firm has never used before
- **Thesis:** New words mean new subjects. In risk factors and MD&A a new subject is usually a new problem; the share of this year's vocabulary that is absent from last year's is a model-free measure of new subjects, separate from re-weighting old ones.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` for 10-K `1A` and `7`, this year and the previous two 10-Ks; `F.cos_prev`, `F.jac_prev`.
- **Construction:** V = set of content words appearing at least twice in the section this year. V0 = set of all content words in the same section of the previous two 10-Ks. nv = |V − V0| / |V|. Score = −mean over `1A` and `7` of `FYDM(nv)`. HOLD(252).
- **Variants:** (a) as above [base]; (b) cheap proxy from features: `FYDM(cos_prev)` − `FYDM(jac_prev)`, each scaled to unit variance (high cosine with low Jaccard = few but new word types); (c) `1A` only; (d) Item `1` only with the opposite sign (new words in the business description = new products; see FT21); (e) 10-Q `I-2` against the previous 4 10-Qs, HOLD(63).
- **Predictions:** negative for `1A` and `7`; doubt it if nv is dominated by proper nouns of acquired businesses (then exclude filings with large `dlog_words`).
- **Closest known factor / old idea:** `dx_rf_change`. Measures new subjects, not the amount of editing.
- **Priority:** B: simple and distinct from cosine.

#### FT12 · `chronic_rewriters` — firms whose filings never settle
- **Thesis:** A firm that rewrites its filings heavily every year is either changing its business constantly or changing its story. Both mark low-quality, hard-to-value firms that tend to disappoint, a slow quality signal.
- **Origin:** new.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `F.cos_prev` for 10-K `1A`, `7`, `1` over the last 3 10-Ks.
- **Construction:** For each 10-K, x = mean over sections of `FYDM(cos_prev)`. Score = mean of x over the last 3 10-Ks (at least 2). HOLD(252). High = persistently stable = long.
- **Variants:** (a) 3 years [base]; (b) 5 years; (c) standard deviation of x over 5 years with negative sign (erratic); (d) excluding the latest year (pure habit, to separate from FT1).
- **Predictions:** positive; overlaps with low volatility and profitability, so judge it after neutralisation; doubt it if (d) is zero (then it is only FT1's latest year).
- **Closest known factor / old idea:** quality and low volatility. A text-based stability measure.
- **Priority:** C: likely to load on known styles.

#### FT13 · `tenq_rf_update` — a 10-Q that updates its risk factors
- **Thesis:** Most 10-Qs say "no material changes" under Item 1A. A firm that writes a real update between annual reports has a risk urgent enough that counsel would not wait for the 10-K. The 10-Q gets little attention, since the earnings release came days earlier.
- **Origin:** Filzen, "The information content of risk factor disclosures in quarterly reports" (Accounting Horizons 2015) (checked): lower returns at the filing and lower future unexpected earnings for updating firms.
- **Type · horizon:** event · weeks (and 1-3 months)
- **Inputs:** `F.n_words` and `S.text` for 10-Q `II-1A`; `ST.status`; the firm's previous 10-Qs. Known at the 10-Q's `known`.
- **Construction:** upd = 1 if the 10-Q has a `II-1A` section with `n_words` ≥ 150 and its text does not match `no material changes|not required|there have been no` in its first 60 tokens. A missing or short section counts as 0 only when the 10-Q's MD&A was parsed (`I-2` found), else missing. habit = share of the firm's previous 8 10-Qs with upd = 1 (at least 4). Score = −upd × (1 − habit), 0-fill, HOLD(21).
- **Variants:** (a) HOLD(21) [base]; (b) HOLD(63); (c) only firms with habit = 0 (first update) [expected strongest]; (d) weight by log(`n_words`); (e) HOLD(5), entry at `known`, for the immediate reaction.
- **Predictions:** negative; stronger for first-time updaters and in the lower half; stronger into the next earnings date; doubt it if firms that reprint their whole risk section every quarter (habit near 1) carry the result, which the weighting is meant to prevent.
- **Closest known factor / old idea:** `dx_rf_change` mentions non-boilerplate 10-Q updates in its description but tested the 10-K. This is the quarterly event, weighted by the firm's habit.
- **Priority:** A: a published effect, an event four times as frequent as the 10-K, and unused in the old library.

#### FT14 · `tenq_rf_new_vs_10k` — how much of the 10-Q risk text is new against the 10-K
- **Thesis:** Many firms reprint all their risk factors each quarter, so the presence of the section says little. The new information is the text with no counterpart in the last 10-K's Item 1A.
- **Origin:** new construction on Filzen (2015) (checked).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `S.text` for 10-Q `II-1A` and for the firm's latest 10-K `1A` known before the 10-Q.
- **Construction:** C6 with A = the 10-Q's `II-1A`, B = the latest 10-K `1A` plus the `II-1A` of any 10-Q known since that 10-K (so a risk added in the first quarter is not counted again in the second). n_new = words in new paragraphs. Score = −log(1 + n_new), 0-fill for firms with a parsed 10-Q in the last 63 sessions, HOLD(63).
- **Variants:** (a) as above [base]; (b) n_new scaled by the 10-K `1A` word count; (c) flag n_new ≥ 100; (d) signed by the LM tone of the new paragraphs (more negative = lower score); (e) HOLD(21).
- **Predictions:** negative; stronger than FT13 among habitual reprinters and weaker among non-reprinters (where FT13 already captures it); doubt it if n_new is mostly updated numbers in otherwise identical paragraphs (then raise the new threshold to 0.3).
- **Closest known factor / old idea:** FT13. Finds the update inside a reprinted section.
- **Priority:** B: fixes FT13's blind spot at some cost in complexity.

#### FT15 · `mda_liquidity_section_change` — the liquidity discussion is rewritten
- **Thesis:** The "Liquidity and capital resources" part of MD&A is the most template-like part. It changes when financing changes: a covenant, a refinancing, a new need for cash. Change there is more often a warning than change in the results discussion, which must change every period.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` for 10-K `7` and 10-Q `I-2`, now and baseline (`PREV` for 10-K, `YA` for 10-Q); subsection `LIQ` from C7.
- **Construction:** C6 on the `LIQ` subsections. x = `new_share` + log(words in `LIQ` now / words in `LIQ` baseline). Score = −`FYDM(x)`. HOLD(63) for 10-Q, HOLD(126) for 10-K; the more recent wins.
- **Variants:** (a) as above [base]; (b) `new_share` only; (c) length growth only; (d) signed: x × (1 if the LM `neg_share` of `LIQ` rose, else 0) [expected strongest]; (e) 10-K only, HOLD(252).
- **Predictions:** negative; stronger for firms with recent `8k_2.03` or `offering` events being absent (unexplained change) and in the lower half; doubt it if it only reflects announced refinancings.
- **Closest known factor / old idea:** `dx_unexplained_text_change`, `dx_constraining_lang`. A subsection-level measure.
- **Priority:** B: targets the part of MD&A where change is rare and meaningful; depends on heading detection.

#### FT16 · `critical_estimates_growth` — more critical accounting estimates
- **Thesis:** The "critical accounting estimates" discussion lists the judgements that most affect reported profit. A firm that adds estimates or lengthens the discussion relies more on judgement, and earnings built on judgement are less persistent.
- **Origin:** new; in the spirit of accrual-quality work.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` for 10-K `7`, now and `PREV`; subsection `CAE` from C7.
- **Construction:** g = log(words in `CAE` now / words in `CAE` last year); k = (number of headings inside `CAE` now) − (last year). Score = −(RANK(`FYDM(g)`) + RANK(k)) / 2. HOLD(252). Missing when `CAE` is not found in either year (after 2021 some firms cross-refer to the notes).
- **Variants:** (a) as above [base]; (b) g only; (c) `RATE(L_IMPAIR ∪ L_ACCT, CAE)` change; (d) level: words in `CAE` / words in MD&A, `IND`, negative sign.
- **Predictions:** negative; stronger for firms with large intangible assets (not observable here; expect it in sectors with goodwill-heavy firms); doubt it if the 2021 rule change breaks the series (then end the test at FY2020).
- **Closest known factor / old idea:** accruals and earnings quality (fundamentals cluster). A text measure of how much judgement the numbers need.
- **Priority:** B: a new angle on earnings quality.

#### FT17 · `signed_paragraph_change` — tone of what was added minus tone of what was removed
- **Thesis:** A change measure without a sign mixes good and bad news. The paragraphs that are new carry the news, and their tone gives its sign; the paragraphs that were dropped tell what no longer applies. New negative text that replaces neutral text is bad; dropped negative text is good.
- **Origin:** new (the old library listed "text change × direction" as untested).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` for 10-K `7` and 10-Q `I-2`, now and baseline (`PREV` for 10-K, `YA` for 10-Q); LM lists (C11).
- **Construction:** C6. net_new = (positive − negative LM words in new paragraphs); net_drop = same in dropped paragraphs; W = prose words in the current section. x = (net_new − net_drop) / W. Score = `OWNZ(x)` where history allows, else `FYDM(x)`. HOLD(63) for 10-Q, HOLD(126) for 10-K; the more recent wins.
- **Variants:** (a) as above [expected strongest]; (b) new paragraphs only; (c) negative words only: −(neg_new − neg_drop) / W; (d) `1A` and `7` pooled for 10-Ks; (e) HOLD(32).
- **Predictions:** positive; stronger than whole-section tone change (FT23) because unchanged boilerplate is excluded; doubt it if the unsigned `new_share` predicts as well as the signed measure.
- **Closest known factor / old idea:** `dx_mda_tone_chg` (0.68 best, 0.04 median). Tone of the changed text only.
- **Priority:** A: combines the two documented text effects (change and tone) where each alone is noisy.

#### FT18 · `quiet_change` — a rewritten filing the market did not react to
- **Thesis:** Lazy Prices reports no announcement return: the drift exists because nobody noticed. So the short should be strongest where the filing changed a lot and the price did not move, and weakest where the price already moved.
- **Origin:** adapted from Cohen, Malloy and Nguyen (2020) (checked); the interaction is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** the change measure of FT1 (10-K) or FT7 (10-Q); `AR_EVT` of the filing (C9) and the stock's trailing 63-session volatility, from the price card.
- **Construction:** c = RANK(1 − similarity) in [−0.5, 0.5] among filings known in the last h sessions; m = |`AR_EVT`| / (daily volatility × √2), capped at 3. Score = −(c + 0.5) × (1 − m / 3), entered at `known + 1`. HOLD(63).
- **Variants:** (a) as above [base]; (b) drop filings with m > 1 instead of weighting; (c) filings not accompanied by a release within ±2 sessions (pure filing days) [expected strongest]; (d) 10-K only, HOLD(126).
- **Predictions:** negative; stronger than the unconditional FT1 / FT7 per name; doubt it if the short works better among filings with a large reaction (then the mechanism is news, not inattention).
- **Closest known factor / old idea:** `dx_tenk_filing_drift` (0.01). Uses the reaction to select, not as the signal.
- **Priority:** B: tests the mechanism directly.

#### FT19 · `mda_length_growth` — the discussion gets longer
- **Thesis:** Managers need more words to explain bad or complicated results than good ones. An MD&A that grows faster than the firm's habit predicts weaker results.
- **Origin:** adapted from Li, "Annual report readability, current earnings, and earnings persistence" (JAE 2008) (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `F.dlog_words` and `F.n_words` for 10-K `7` and 10-Q `I-2`; `YA` for 10-Qs.
- **Construction:** 10-K: g = `dlog_words`. 10-Q: g = log(`n_words` now / `n_words` of `YA`). Score = −`FYDM(g)`, with |g| > 1 set to missing. HOLD(252) for 10-K, HOLD(63) for 10-Q; the more recent wins.
- **Variants:** (a) 10-K and 10-Q [base]; (b) 10-K only; (c) growth of prose words only (tables excluded) [expected strongest]; (d) shrinkage only (g < −0.15) with positive sign; (e) `OWNZ(g)`.
- **Predictions:** negative; stronger when tone also fell (see FT89); doubt it if growth mostly follows acquisitions (large `1` growth too), in which case it is the asset-growth factor.
- **Closest known factor / old idea:** investment / asset growth (a bigger firm writes more). `dx_unexplained_text_change` residualised on growth; this is the raw direction.
- **Priority:** B: simple, long-documented in levels, untested here in changes.

#### FT20 · `notes_bloat` — the rest of the 10-K grows faster than the parts we read
- **Thesis:** The whole 10-K document includes the financial statement notes, which are not cut into sections. If the document grows while business, risk and MD&A sections do not, the growth is in the notes: new contingencies, new instruments, new accounting complexity. That is where bad news is disclosed with the least prominence.
- **Origin:** new; uses a field no paper has.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `ST.n_words_doc` (whole document) and `F.n_words` of sections `1`, `1A`, `3`, `7`, `7A` for the 10-K, now and `PREV`.
- **Construction:** rest = `n_words_doc` − sum of the parsed sections' `n_words`. g = log(rest now / rest last year), missing if any of `1`, `1A`, `7` is not `found` in either year, if `status` of `7` is `found_ex13` in either year, or if |g| > 1. Score = −`FYDM(g)`. HOLD(252).
- **Variants:** (a) as above [base]; (b) g minus the log growth of the parsed sections (relative bloat) [expected strongest]; (c) level: rest / `n_words_doc`, `IND`, negative; (d) HOLD(126).
- **Predictions:** negative; stronger outside the years when a new standard lengthened every firm's notes (2018, 2019), which `FYDM` should absorb; doubt it if the series is dominated by format changes (inline XBRL from 2019-2021 should not add words, but check that `n_words_doc` did not jump).
- **Closest known factor / old idea:** none.
- **Priority:** B: a new measurement of where disclosure grows.

#### FT21 · `biz_scope_expand_shrink` — the business description expands or narrows
- **Thesis:** A firm whose business description grows and takes on new vocabulary is entering new activities; one whose description shrinks is focusing. Expansion tends to destroy value and focus to create it, as with asset growth and diversification.
- **Origin:** new; the old `dx_biz_desc_shift` treated all change alike.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `F.dlog_words` for 10-K `1`; `S.text` for the new-vocabulary share (FT11) of Item `1`.
- **Construction:** e = RANK(`FYDM(dlog_words)`) + RANK(`FYDM(nv)`), nv as in FT11 on Item `1`. Score = −e. HOLD(252).
- **Variants:** (a) as above [base]; (b) `dlog_words` only; (c) shrinkers only (`dlog_words` < −0.1 and `drop_share` > 0.15), positive, 0-fill; (d) HOLD(126).
- **Predictions:** negative for expansion; doubt it strongly if the sign flips between 2012-2019 and 2020-2023; the old unsigned version had median −0.48, so expect instability.
- **Closest known factor / old idea:** `dx_biz_desc_shift` (0.50 best, −0.48 median); investment factor. Signed by direction.
- **Priority:** C: the old relative was unstable.

#### FT22 · `abnormal_vocabulary_vs_industry` — a firm drifting away from how its industry writes
- **Thesis:** Firms in one industry describe results with a shared vocabulary. A firm whose MD&A moves away from the industry's common vocabulary is either changing its business or presenting results in an unusual way; unusual disclosure has been linked to misreporting.
- **Origin:** adapted from Hoberg and Lewis, "Do fraudulent firms produce abnormal disclosure?" (JCF 2017) (from memory).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` for 10-K `7`; 2-digit SIC. The industry vector uses only 10-Ks known before this filing's `known`.
- **Construction:** For each 10-K, v = content-word count vector of Item `7`, weighted by log(N / document frequency) computed over 10-Ks known in the trailing 252 sessions. Centroid = mean of the unit-length v over same-SIC 10-Ks known in the trailing 252 sessions (at least 8). s = cosine(v, centroid). d = s now − s computed the same way for the firm's previous 10-K at its own date. Score = `RANK(d)`. HOLD(252). High = moving toward the industry = long.
- **Variants:** (a) change d [base]; (b) level s, `IND`; (c) `1A` in place of `7`; (d) HOLD(126).
- **Predictions:** positive for convergence; doubt it if it merely tracks acquisitions. It uses other firms' text only as a yardstick for the firm's own text; peer links themselves belong to the company-links cluster.
- **Closest known factor / old idea:** none in this cluster; `rx_sim_txt_*` use similarity for peer returns, a different purpose.
- **Priority:** C: heavier to build, uncertain sign.

## B. Tone and wording

#### FT23 · `tenq_tone_yoy` — MD&A tone against the same quarter a year ago
- **Thesis:** The change in MD&A tone tells how management's own account of the business has moved, beyond the reported numbers. Prices respond to it slowly, until the next earnings announcement. Measuring against a year ago removes seasonal wording that made the old quarter-on-quarter version noisy.
- **Origin:** adapted from Feldman, Govindaraj, Livnat and Segal, "Management's tone change, post earnings announcement drift and accruals" (RAST 2010) (checked): drift from two days after the filing to the next announcement, stronger in weak information environments.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `F.tone`, `F.neg_share`, `F.n_words` for 10-Q `I-2` and 10-K `7`; `YA` (C4). Known at the filing's `known`.
- **Construction:** d = `d_ya(tone)` for 10-Qs; `d_prev(tone)` for 10-Ks. Score = `FYDM(d)` / (the firm's standard deviation of d over its previous 8 filings, floor at the cross-sectional 25th percentile of that standard deviation). HOLD(63); for 10-Ks HOLD(63) too, since the next 10-Q refreshes it.
- **Variants:** (a) as above [expected strongest]; (b) Feldman's version: tone minus the mean tone of the previous 4 filings; (c) −`d_ya(neg_share)` only (negative words are the reliable half of the dictionary); (d) tone of the `OVERVIEW` subsection only (C7); (e) point-in-time dictionary (C11); HOLD(32) and HOLD(126) as horizon checks.
- **Predictions:** positive; stronger in the lower half and for firms with few 8-Ks; concentrated between the filing and the next release; (a) better than the previous-quarter change; doubt it if (c) and (a) disagree in sign.
- **Closest known factor / old idea:** `dx_mda_tone_chg` (0.68 best, 0.04 median; previous-quarter change, own z); post-earnings drift. New baseline and scaling.
- **Priority:** A: a published effect whose old test here used the wrong baseline.

#### FT24 · `tenk_negativity_change` — the annual report turns more negative
- **Thesis:** Once a year the firm rewrites its full account. A rise in the share of negative words across the risk factors and MD&A is a broad, slow sign of deterioration that takes the following year to show in results.
- **Origin:** adapted from Loughran and McDonald, "When is a liability not a liability?" (JF 2011) (from memory), who study levels and filing returns; the change and the long horizon follow Li (2006) (checked, from summaries).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `F.lm_negative`, `F.n_words` for 10-K `1A` and `7`, now and `PREV`.
- **Construction:** For each section, d = `d_prev(neg_share)`. Score = −mean over the two sections of `FYDM(d)` / cross-sectional standard deviation of d. HOLD(252).
- **Variants:** (a) `1A` and `7` [base]; (b) `7` only; (c) `1A` only; (d) proportional change: log(`neg_share` now / `PREV`) [expected strongest, since firms differ in base level]; (e) HOLD(126).
- **Predictions:** negative for rising negativity; weaker than FT23 per unit of time but with lower turnover; doubt it if all of it sits in the first month (then it is the filing reaction, which the old library found to be nil).
- **Closest known factor / old idea:** `dx_mda_tone_chg`. Annual, two sections, negative words only.
- **Priority:** B: the plain version of a known idea, useful as a benchmark for FT17 and FT23.

#### FT25 · `uncertainty_change` — more words of uncertainty, and their later removal
- **Thesis:** When managers hedge more ("may", "uncertain", "approximately", "depends"), they see a wider range of outcomes, most of it downside they cannot yet name. Rising uncertainty wording predicts weak returns; falling wording after a high level marks resolution and predicts strong ones.
- **Origin:** adapted from Li (2006) (checked, from summaries): firms with a larger increase in risk and uncertainty words in the 10-K underperform over the next twelve months.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `F.unc_share`, `F.lm_weak_modal`, `F.n_words` for 10-K `1A`, `7` and 10-Q `I-2`.
- **Construction:** u = (`lm_uncertainty` + `lm_weak_modal`) / `n_words`. d = `d_prev(u)` for 10-Ks (mean over `1A` and `7`), `d_ya(u)` for 10-Qs. Score = −`FYDM(d)`. HOLD(252) for 10-K values, HOLD(63) for 10-Q values; the more recent wins.
- **Variants:** (a) as above [base]; (b) `unc_share` alone; (c) 10-K only [expected strongest: Li's setting]; (d) resolution: `OWNZ(u)` < −1 now and > +1 in the previous filing of the same type, long, 0-fill; (e) HOLD(126).
- **Predictions:** negative for rising uncertainty; (d) positive; stronger for firms with high return volatility; doubt it if the level of u (a volatility proxy that neutralisation removes) carries everything.
- **Closest known factor / old idea:** low volatility (level); none of the old ideas used uncertainty words.
- **Priority:** B: published, in the features table, untested here.

#### FT26 · `confidence_language` — firm commitments against hedged ones
- **Thesis:** "We will" commits; "we may" and "we believe" do not. A shift toward strong modal words and away from weak and vague ones shows that managers are willing to be held to what they say, which they do when they know the next periods are good.
- **Origin:** new; the word classes are Loughran and McDonald's (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `F.lm_strong_modal`, `F.lm_weak_modal`, `F.n_words` for 10-Q `I-2`, 10-K `7` and `EX-99`; `S.text` for `L_VAGUE`.
- **Construction:** c = (`lm_strong_modal` − `lm_weak_modal`) / `n_words` − `RATE(L_VAGUE)` / 1000. d = `d_ya(c)` (10-Q, release) or `d_prev(c)` (10-K). Score = `OWNZ(d)` where history allows, else `FYDM(d)`. HOLD(63).
- **Variants:** (a) MD&A [base]; (b) release `NARRATIVE` only [expected strongest: least lawyered]; (c) ratio: log((1 + strong) / (1 + weak)); (d) forward-looking sentences only (C10); (e) HOLD(32).
- **Predictions:** positive; stronger in the release than in filings; doubt it if strong modals mostly reflect contract language ("shall", "must") in liquidity paragraphs, in which case restrict to (d).
- **Closest known factor / old idea:** none.
- **Priority:** B: cheap and distinct from positive / negative tone.

#### FT27 · `tone_unexplained_by_price` — managers more upbeat than their share price
- **Thesis:** Tone largely follows what already happened, and the price knows that. The part of tone that past returns do not explain is management's private view. The old "abnormally upbeat releases fade" test lost money, which suggests the private view is informative, not hype.
- **Origin:** adapted from Huang, Teoh and Zhang, "Tone management" (TAR 2014) (checked), with the opposite prediction and without fundamentals.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `F.tone` for 10-Q `I-2` / 10-K `7`; from the price card: trailing 63- and 252-session returns to `known − 1`, log market cap, 2-digit SIC.
- **Construction:** On each day, among stocks whose latest MD&A became known in the last 63 sessions: regress `tone` on the 63-session return, the 252-session return, log market cap, the form type (10-K dummy) and SIC dummies; score = residual. HOLD(63).
- **Variants:** (a) MD&A [base]; (b) `EX-99` tone, entered at `known + 1` and also residualised on `AR_EVT` [expected strongest]; (c) −`neg_share` in place of `tone`; (d) residual of the *change* `d_ya(tone)`; (e) HOLD(126).
- **Predictions:** positive (information); the tone-management story predicts negative, so this is a clean two-sided test; expect positive in 2012-2019 given the old result; doubt the thesis if the sign differs between releases and filings.
- **Closest known factor / old idea:** `dx_abtone_pr` (−0.28 best: the fade lost). Same residual idea, price controls only, opposite sign.
- **Priority:** B: turns a failed old idea into a test of the opposite mechanism.

#### FT28 · `pr_tone_surprise` — a release more upbeat than the firm's own recent releases
- **Thesis:** Each firm has its own way of writing a release. A release whose tone is well above the firm's norm describes a quarter management is pleased with, in ways the headline numbers do not capture (mix, pipeline, visibility). The numbers are absorbed quickly; the soft part drifts.
- **Origin:** adapted from Demers and Vega, "Linguistic tone in earnings announcements: news or noise?" (2011) and Davis, Piger and Sedor, "Beyond the numbers" (CAR 2012) (both from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` for the `NARRATIVE` (C8), or `F.tone` for the whole exhibit; the firm's previous 8 releases. Known at the 8-K's `known`.
- **Construction:** t = (positive − negative LM words) / tokens, on the `NARRATIVE` only (tables and the safe-harbour text excluded). z = `OWNZ(t, 8)`. Score = z, immediate variant (enter at `known`). HOLD(63).
- **Variants:** (a) immediate [base]; (b) post-reaction, residualised on `AR_EVT` (C9) [expected strongest as a distinct signal]; (c) against the year-ago release: `d_ya(t)`; (d) negation-aware count: a positive word within 3 tokens after `not|no|never|less|without` counts as negative; (e) inverse-document-frequency weights computed on releases known in the prior 252 sessions; HOLD(21) and HOLD(126) as horizon checks.
- **Predictions:** positive; stronger in the lower half and when the release has no numeric outlook (soft information is all there is); survives the `AR_EVT` control at reduced size; doubt it if (b) is zero, which would make it a restatement of the announcement return.
- **Closest known factor / old idea:** post-earnings drift (`ea_return` 0.70); `dx_abtone_pr` (cross-sectional residual on fundamentals, fade). This is the own-history surprise, as continuation.
- **Priority:** A: the text analogue of an earnings surprise, never tested here as continuation.

#### FT29 · `pr_tone_vs_reaction` — upbeat words, weak reaction (and the reverse)
- **Thesis:** On the release day the market prices the numbers against consensus. When the tone surprise and the price reaction disagree, one of them is wrong. If managers' words carry information about later quarters, stocks with an upbeat release and a poor reaction recover over the following days and weeks, and downbeat releases with a strong reaction give it back.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** z from FT28; `AR_EVT` (C9), usable from `known + 1`.
- **Construction:** Among stocks whose release became known in the last 10 sessions: score = RANK(z) − RANK(`AR_EVT`). Enter at `known + 1`. HOLD(10). Others: no position.
- **Variants:** (a) HOLD(10) [base]; (b) HOLD(5); (c) HOLD(21); (d) disagreement only: keep names where the signs of z and `AR_EVT` differ and |`AR_EVT`| exceeds one daily volatility [expected strongest]; (e) weight z by the number of narrative tokens (long narratives measure tone better).
- **Predictions:** positive; stronger when the reaction was to a guidance number (see FT71) being absent; doubt it if the result equals plain short-term reversal of `AR_EVT` (test by replacing z with noise: the RANK(`AR_EVT`) term alone should do worse, since earnings-day moves usually drift, not reverse).
- **Closest known factor / old idea:** short-term reversal and post-earnings drift, in opposition. `dx_jev_mat_reversal` used news materiality; this uses the firm's own words.
- **Priority:** A: a fast signal built from text, with a sharp falsification test.

#### FT30 · `pr_vs_filing_tone_gap` — the release sounds better than the filing that follows
- **Thesis:** The release is written by investor relations; the 10-Q and 10-K MD&A are written with counsel and carry liability. When the release is much more upbeat than the filing for the same quarter, relative to the firm's usual gap, the release oversold the quarter.
- **Origin:** adapted from Davis and Tama-Sweet, "Managers' use of language across alternative disclosure outlets" (CAR 2012) (checked for existence; findings from memory: managers put less pessimistic language in releases than in MD&A, and more so when incentives are strong).
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `F.tone` / `S.text` for `EX-99` and for the 10-Q `I-2` or 10-K `7` of the same fiscal period. Pairing: the latest release known within 60 calendar days before the filing's `known` (or the same day). The signal is known at the **filing's** `known`.
- **Construction:** gap = t_release − t_mda, each on prose only. Score = −`OWNZ(gap, 8)`. HOLD(63) from the filing's `known`.
- **Variants:** (a) tone gap [base]; (b) negative-share gap only: `neg_share`(MD&A) − `neg_share`(release) [expected strongest]; (c) new negative content: LM negative words in MD&A paragraphs that are new against `YA` (C6), per 1,000 words, minus the release's negative rate; (d) filings arriving more than 5 sessions after the release; (e) HOLD(32).
- **Predictions:** negative for a wide gap; stronger when the filing comes days after the release (when both land together the market reads them together); doubt it if the gap is dominated by the level difference between 10-K and 10-Q (standardise within form type, which `OWNZ` by form does).
- **Closest known factor / old idea:** `dx_abtone_pr`. Uses the firm's own audited filing as the yardstick, not fundamentals.
- **Priority:** B: the brief's question; needs only pairing two documents.

#### FT31 · `negative_concentration` — bad words packed into a few paragraphs
- **Thesis:** When negative words are spread evenly, they are boilerplate. When they are concentrated in a few paragraphs, there is a specific problem being described. Concentration rising marks a new, identifiable issue.
- **Origin:** adapted from Allee and DeAngelis, "The structure of voluntary disclosure narratives: evidence from tone dispersion" (JAR 2015) (checked; their setting is conference calls).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` for 10-Q `I-2` and 10-K `7`; LM negative list.
- **Construction:** For each prose paragraph i, share of the section's negative words n_i / N and of its words w_i / W. Concentration H = Σ (n_i / N)² − Σ (w_i / W)² (excess Herfindahl over what length alone gives); missing if N < 20. d = `d_ya(H)` (10-Q) or `d_prev(H)` (10-K). Score = −`FYDM(d)`. HOLD(63).
- **Variants:** (a) as above [base]; (b) share of negative words in the top 3 paragraphs; (c) level H with `OWNZ`; (d) signed by the total: only when `neg_share` also rose.
- **Predictions:** negative; (d) stronger; doubt it if concentration is driven by one recurring paragraph (e.g. a standing legal description), which `d_ya` should remove.
- **Closest known factor / old idea:** none.
- **Priority:** C: an interesting structure measure with little evidence in filings.

#### FT32 · `pr_front_loading` — good words up front, bad words below
- **Thesis:** Readers and news algorithms weigh the headline and first paragraphs most. A release whose opening is far more positive than its body is arranged to produce a good first reaction; the body's content prevails over the following weeks.
- **Origin:** adapted from Bowen, Davis and Matsumoto, "Emphasis on pro forma versus GAAP earnings in quarterly press releases" (TAR 2005) (from memory) and Huang, Nekrasov and Teoh (TAR 2018) (checked).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `S.text` of `EX-99`; `HEADLINE` and `NARRATIVE` (C8).
- **Construction:** front = LM tone of `HEADLINE` plus the first 20% of `NARRATIVE` tokens; back = LM tone of the remaining 80%. g = front − back. Score = −`OWNZ(g, 8)`. Enter at `known + 1`. HOLD(42).
- **Variants:** (a) as above [base]; (b) first 10%; (c) only releases with positive `AR_EVT` (the arrangement worked) [expected strongest]; (d) HOLD(21); (e) HOLD(63).
- **Predictions:** negative; reversal within about two months, as Huang, Nekrasov and Teoh found for headline salience; stronger for stocks with high retail attention (not observable here; expect it in smaller names); doubt it if g simply tracks good quarters (then FT28 explains it and the sign will be positive).
- **Closest known factor / old idea:** `dx_abtone_pr`. Measures arrangement inside the document, not the level of tone.
- **Priority:** B: implementable now; sign may be swamped by FT28.

#### FT33 · `pr_quote_spin` — the chief executive's quote is rosier than the facts around it
- **Thesis:** The quoted remarks are the part of a release written to persuade. When the quotes are much more positive than the descriptive narrative, relative to the firm's habit, management is talking over the results.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `S.text` of `EX-99`; `QUOTES` and `NARRATIVE` (C8).
- **Construction:** q = LM tone of `QUOTES` (missing if under 40 quote tokens); b = LM tone of `NARRATIVE` minus `QUOTES`. s = q − b. Score = −`OWNZ(s, 8)`. Enter at `known + 1`. HOLD(63).
- **Variants:** (a) as above [base]; (b) `RATE(L_SUPER, QUOTES)` own z; (c) quote share of narrative tokens, own z (more talk, fewer facts); (d) only when `AR_EVT` < 0 (the market disagreed) [expected strongest]; (e) HOLD(21).
- **Predictions:** negative; doubt it if quote tone is simply the best summary of the quarter (then positive, and it becomes a variant of FT28).
- **Closest known factor / old idea:** `dx_abtone_pr`.
- **Priority:** B: cheap, novel, and informative either way.

#### FT34 · `tone_trend` — tone improving quarter after quarter
- **Thesis:** One quarter's tone is noisy. A steady improvement over a year and a half reflects a business that is turning, which the market recognises only gradually; a steady decline the reverse.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** tone of the last 6 `EX-99` narratives (FT28's t) and of the last 6 MD&As (`F.tone`, 10-K and 10-Q pooled after subtracting each form type's cross-sectional median).
- **Construction:** For each document family, slope = ordinary least-squares slope of the tone on 0..5 over the last 6 documents (at least 5), divided by the firm's standard deviation of tone over those documents. Score = mean of RANK(slope_release) and RANK(slope_mda). Updated at each new document's `known`. HOLD(126).
- **Variants:** (a) 6 documents [base]; (b) 8; (c) releases only; (d) count of consecutive year-on-year improvements (0-4) [expected strongest: robust to outliers]; (e) HOLD(252).
- **Predictions:** positive; low turnover; overlaps with price momentum, so judge after controlling for the 12-1 month return; doubt it if nothing is left after that control.
- **Closest known factor / old idea:** momentum; `dx_mda_tone_chg` (one quarter).
- **Priority:** B: a slow, smooth version that should have a better median than the one-quarter signals.

#### FT35 · `text_news_composite` — every text measure of the quarter, in one score
- **Thesis:** Each text measure is a noisy reading of the same thing: whether the quarter's disclosure brought good or bad soft news. The old results show single measures are fragile; an equal-weight composite of several, each signed in advance, should be steadier.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** from this catalogue, all known by the 10-Q / 10-K `known` for the quarter: FT28 z (release tone surprise), FT23 d (MD&A tone, year ago), FT17 x (signed paragraph change), −FT19 g (length growth), −FT13 upd (risk-factor update), FT7 (stability vs year ago), −FT25 d (uncertainty).
- **Construction:** Each component is cross-sectionally ranked to [−0.5, 0.5] among stocks with a live value (HOLD(63) each). Score = mean of the available ranks, requiring at least 3. Recomputed daily.
- **Variants:** (a) all seven [base]; (b) tone components only (FT28, FT23, FT17); (c) change components only (FT7, FT13, FT19); (d) release-day version: FT28 plus FT71, FT72, FT79 (all release measures), entered at `known`; (e) HOLD(126) per component.
- **Predictions:** positive, with a higher and steadier Sharpe than any component and a median across variants above the components' medians; doubt the whole text family if the composite is no better than its best component.
- **Closest known factor / old idea:** the old library's plan to "cluster correlated alphas into composites". Fixed weights, set before data.
- **Priority:** A: the most likely way to turn a fragile family into a usable signal.

#### FT36 · `mixed_tone_spin` — more positive words and more negative words at once
- **Thesis:** When bad news must be disclosed, managers surround it with positive framing. A simultaneous rise in both positive and negative word shares is a signature of bad news being managed; net tone hides it because the two cancel.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `F.lm_positive`, `F.lm_negative`, `F.n_words` for `EX-99` and 10-Q `I-2` / 10-K `7`; `YA`.
- **Construction:** dp = `OWNZ(d_ya(positive share))`, dn = `OWNZ(d_ya(negative share))`. m = min(dp, dn) if both > 0, else 0. Score = −m, 0-fill among stocks with a document in the last 63 sessions. HOLD(63).
- **Variants:** (a) release [base]; (b) MD&A; (c) both; (d) product dp × dn in place of min; (e) only when `AR_EVT` > 0.
- **Predictions:** negative; doubt it if "both up" simply means a longer, more discursive document (control: also require `dlog_words` < 0.2).
- **Closest known factor / old idea:** `dx_abtone_pr`.
- **Priority:** C: a conjecture.

#### FT37 · `constraint_language_premium` — firms that write about constraints earn more
- **Thesis:** Firms whose filings are dense with constraining words (covenants, obligations, restrictions, requirements) are financially constrained. Constrained firms are riskier in bad times and have been found to earn higher returns. The old test bet the other way on changes and lost consistently, which fits a premium.
- **Origin:** adapted from Buehlmaier and Whited, "Are financial constraints priced? Evidence from textual analysis" (RFS 2018) (checked: constrained firms earn higher returns, strongest for the debt-constraint measure and in large liquid stocks); word list from Bodnaruk, Loughran and McDonald (JFQA 2015) (checked).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `F.lm_constraining`, `F.n_words` for 10-K `7` (and its `LIQ` subsection from `S.text`).
- **Construction:** k = `lm_constraining` / `n_words` in Item `7`. Score = `IND(k)`. HOLD(252). High = constrained = long.
- **Variants:** (a) level, industry-adjusted [base]; (b) `LIQ` subsection only [expected strongest: nearest to debt constraints]; (c) mean of the last 2 years; (d) change `d_prev(k)` with positive sign (the reverse of the old idea); (e) whole 10-K: sum over `1A` and `7`.
- **Predictions:** positive; should survive neutralisation to size and volatility but may load on leverage and value (not in the neutralisation set, so check exposure); stronger in the top half per Buehlmaier and Whited; doubt it if returns come only in market rebounds (then it is a beta the neutralisation missed).
- **Closest known factor / old idea:** `dx_constraining_lang` (−0.43 best, −0.50 median; short rising constraint among levered firms). Opposite sign, level, all firms.
- **Priority:** B: a published premium that matches the direction of the old failure.

#### FT38 · `tone_extremes_contrarian` — the bleakest reports after a collapse, the brightest after a boom
- **Thesis:** At extremes, text follows price. After a stock has fallen far and the report is as negative as the firm has ever written, everything bad has been said and priced; the reverse at the top. Extreme tone that confirms an extreme past return marks exhaustion.
- **Origin:** new.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `F.tone` of 10-K `7` and 10-Q `I-2` with `OWNZ`; trailing 252-session return from the price card.
- **Construction:** z = `OWNZ(tone, 12)` over 10-K and 10-Q MD&A pooled (form medians removed); r = RANK of the 252-session return to `known − 1`. Long flag: z < −1.5 and r < −0.3. Short flag: z > 1.5 and r > 0.3. Score = +1 / −1 / 0, 0-fill. HOLD(126).
- **Variants:** (a) as above [base]; (b) thresholds −1 / −0.2; (c) continuous: −z × max(0, z × r × 4); (d) long side only; (e) HOLD(252).
- **Predictions:** positive (contrarian); mostly from the long side; doubt it if FT23 (tone continuation) is strong in the same names, since the two bet opposite ways at the extremes.
- **Closest known factor / old idea:** long-term reversal. Text identifies capitulation.
- **Priority:** C: conflicts with FT23 by design; worth knowing which wins at the extremes.

#### FT39 · `legal_language_after_decline` — legal text grows after the stock has already fallen
- **Thesis:** Lawsuits follow price drops, and the legal language appears in the next filing. By then the event that caused the suit is priced and the suit itself usually ends in a modest settlement. The old test shorted growing legal sections and lost, which fits this reading.
- **Origin:** new mechanism for an old idea.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `F.lm_litigious`, `F.n_words` for 10-K `1A`, `7` and `3`; 10-Q `I-2`; trailing 252-session return.
- **Construction:** l = `lm_litigious` / `n_words`, pooled over the sections present; d = `OWNZ(d_prev(l))` for 10-Ks, `OWNZ(d_ya(l))` for 10-Qs. Score = max(d, 0) × max(0, −r × 2), r = RANK of the 252-session return to `known − 1` in [−0.5, 0.5]. 0-fill. HOLD(252). High = legal text rose after a fall = long.
- **Variants:** (a) as above [base]; (b) Item `3` only: `dlog_words` > 0.3 where `status` is `found` in both years, or a section of at least 100 words where last year's was "None" or `short`; (c) without the return condition (plain reverse of the old idea); (d) HOLD(126).
- **Predictions:** positive; the return condition should matter ((a) better than (c)); doubt it if the gain disappears outside 2012-2019.
- **Closest known factor / old idea:** `dx_legal_item3_growth` (−0.24 best, −0.54 median, short). Opposite sign, conditioned on a prior fall. FT40 covers the other case (a new investigation not yet priced).
- **Priority:** C: built on the sign of an old failure, which may be noise.

## C. What the text is about

*All word lists are in C10. They are counted against the firm's own history, so a list need not be complete: it must only move when the subject becomes more or less present. Topic theses share one build (a table of `RATE(L, section)` per filing), so they are cheap to test together.*

#### FT40 · `investigation_words` — the first mention of a subpoena, an investigation or a class action
- **Thesis:** The first time a filing mentions a subpoena, a government inquiry or a class action, the matter is at its most uncertain and least understood. Lazy Prices found changes in litigation language to be among the most informative. Specific legal nouns are a cleaner marker than the general legal vocabulary, which is mostly contract language.
- **Origin:** adapted from Cohen, Malloy and Nguyen (2020) (checked: litigation and executive language changes are especially informative).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `S.text` of 10-Q `I-2`, `II-1A` and 10-K `1A`, `3`, `7`; list `L_INVEST`. Known at `known`.
- **Construction:** Per filing, n = total `L_INVEST` matches over its parsed sections; rate = n per 1,000 tokens. Event = first appearance (C10: n ≥ 2 now, n = 0 in the previous 4 quarterly filings, counting the 10-K as the fourth-quarter filing). Score = −1 for HOLD(126) after the event, 0-fill.
- **Variants:** (a) first appearance [base]; (b) continuous: −`OWNZ(rate, 8)`; (c) government terms only (`subpoena*`, `department of justice`, `grand jury`, `wells notice`, `civil investigative demand`, `attorney general`) [expected strongest]; (d) HOLD(63); (e) change in `lm_litigious` share over `1A` and `7` in place of the list (the broad version).
- **Predictions:** negative; stronger when the stock did not fall more than 10% in the 21 sessions before (not yet news) and in the lower half; (c) stronger than (e); doubt it if the first mention always follows a public announcement already in the price (compare with FT39).
- **Closest known factor / old idea:** `dx_legal_item3_growth` (section length, negative result). Specific nouns, first appearance, all sections.
- **Priority:** A: a published finding, a specific word list, an event that the old library did not test.

#### FT41 · `liquidity_distress_words` — the language of a firm running short of money
- **Thesis:** Words such as "going concern", "waiver", "forbearance" and "not in compliance" appear in MD&A before default and before the auditor says anything. MD&A wording predicts failure up to three years ahead, beyond ratios and market variables. The market for these stocks is thin and slow.
- **Origin:** Mayew, Sethuraman and Venkatachalam, "MD&A disclosure and the firm's ability to continue as a going concern" (TAR 2015) (checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of 10-Q `I-2` and 10-K `7` (and the `LIQ` subsection); list `L_LIQ`.
- **Construction:** r = `RATE(L_LIQ, MD&A)`. Score = −(RANK(r) + RANK(`d_ya(r)` or `d_prev(r)`)) / 2 among filers, with firms at r = 0 and no change tied at the top. HOLD(63) for 10-Q, HOLD(126) for 10-K; the more recent wins.
- **Variants:** (a) level plus change [base]; (b) first appearance, HOLD(126), 0-fill [expected strongest]; (c) `LIQ` subsection only; (d) hard terms only (`going concern`, `substantial doubt`, `forbearance`, `event of default`, `not in compliance`); (e) disappearance after presence, long (a rescue).
- **Predictions:** negative; concentrated in the lower half (the top half and the $5 floor leave few distressed names, so expect a thin signal); (e) positive; doubt it if it is only a high-volatility, low-price bet that neutralisation removes.
- **Closest known factor / old idea:** distress / default-risk anomaly; `dx_gov_distress_score` counted filings. This reads the words.
- **Priority:** A: strong published evidence and a natural fit for the new lower half.

#### FT42 · `liquidity_sufficiency_sentence` — the firm stops saying its cash is sufficient
- **Thesis:** Almost every MD&A contains the sentence "we believe our cash and cash flows will be sufficient to meet our needs for at least the next twelve months". Counsel removes or weakens it only when it can no longer be said safely. Its disappearance is a rare, deliberate signal.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `S.text` of 10-K `7` and 10-Q `I-2`; pattern `L_SUFF`.
- **Construction:** has = 1 if any sentence matches `L_SUFF`. Event = has = 0 now and has = 1 in each of the previous 4 quarterly filings (10-K counted as a quarter). Score = −1 for HOLD(126), 0-fill.
- **Variants:** (a) disappearance [base]; (b) weakening: the matched sentence gains a condition (`however|subject to|assuming|if we are unable|there can be no assurance` within the same or the next sentence) where it had none; (c) (a) or (b) [expected strongest: more events]; (d) horizon shortening: "twelve months" where it used to say "foreseeable future" or a longer period; (e) HOLD(252).
- **Predictions:** negative; rare events (expect tens per year), stronger in the lower half; doubt it if disappearances are mostly rewordings the pattern misses (inspect a sample of flagged filings before testing, without looking at returns).
- **Closest known factor / old idea:** `dx_runway_offering_risk` (fundamentals-based). A disclosure-based marker.
- **Priority:** B: a precise, rare signal; the regex needs a hand check.

#### FT43 · `covenant_talk` — more discussion of covenants
- **Thesis:** A firm comfortably inside its covenants mentions them once. More sentences about covenants mean the firm is close to them, is renegotiating, or has had them tightened, well before a default or an 8-K.
- **Origin:** adapted from Bodnaruk, Loughran and McDonald (2015) (checked), who use the broad constraining list; this is the narrow subject.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of 10-Q `I-2` and 10-K `7`; list `L_COV`.
- **Construction:** r = `RATE(L_COV, MD&A)`. d = `d_ya(r)` (10-Q) or `d_prev(r)` (10-K). Score = −`OWNZ(d)` where history allows, else −`FYDM(d)`. HOLD(63) / HOLD(126).
- **Variants:** (a) change [base]; (b) covenant sentences that also contain `amend*|waiv*|compliance|ratio|cushion|headroom` [expected strongest]; (c) level `IND(r)` with *positive* sign as in FT37 (premium), to separate level from change; (d) HOLD(126) for both.
- **Predictions:** negative for a rising rate; stronger where the stock has underperformed over 126 sessions; doubt it if rises mostly follow new, benign credit facilities (then exclude filings within 63 sessions after an `8k_2.03`; that exclusion uses the event table and is a variant).
- **Closest known factor / old idea:** `dx_constraining_lang` (negative result on the broad list). Narrow subject, own-history change.
- **Priority:** B: the level/change split with FT37 is the interesting test.

#### FT44 · `need_to_raise_capital` — the firm says it will need more money
- **Thesis:** Firms that will issue equity say so first, in the liquidity discussion ("we will need to raise additional capital", "sufficient to fund operations into the second quarter of next year"). Issuance is followed by weak returns, and the announcement itself costs a few percent. The text gives the warning before the shelf or the offering.
- **Origin:** new as a text signal; the issuance anomaly is standard.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `S.text` of 10-Q `I-2`, 10-K `7` and `1A`; list `L_RAISE`.
- **Construction:** r = `RATE(L_RAISE)` over MD&A (and, in variant (c), `1A`). Score = −(RANK(r) + RANK(`d_ya(r)` / `d_prev(r)`)) / 2. HOLD(63), refreshed by each filing.
- **Variants:** (a) MD&A level plus change [base]; (b) runway statements only: sentences matching `(fund|finance) our operations[^.]{0,80}(into|through|until|for at least)` with a stated horizon; parse the horizon in months where it is given as a number of months and score −1 / horizon [expected strongest]; (c) including `1A`; (d) first appearance, HOLD(126); (e) HOLD(21).
- **Predictions:** negative; concentrated in health care and technology and in the lower half; strongest in the 1-3 months before an `offering` event (the events agent can check the lead); doubt it if the signal is only "small biotech", which industry and size neutralisation remove.
- **Closest known factor / old idea:** `dx_runway_offering_risk` (0.45 best, 0.30 median; cash and burn from statements), `dx_fin_event_score`. The firm's own statement of need.
- **Priority:** A: a direct statement about a known negative event, available before the event filings.

#### FT45 · `impairment_risk_talk` — more talk of impairment before any impairment
- **Thesis:** Before writing down goodwill, a firm must first warn: the critical-estimates discussion says a reporting unit's fair value exceeds its carrying value by a small margin, or that a triggering event was assessed. The warning comes one to four quarters before the charge.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` of 10-Q `I-2` and 10-K `7`; list `L_IMPAIR`.
- **Construction:** r = `RATE(L_IMPAIR, MD&A)`. d = `d_ya(r)` / `d_prev(r)`. Score = −`OWNZ(d)` (else −`FYDM(d)`). HOLD(126).
- **Variants:** (a) change [base]; (b) cushion sentences only: `fair value[^.]{0,120}(exceed*|in excess of)[^.]{0,120}(carrying|book)` together with a percentage; score by −1 / (stated percentage) where a percentage is found in the sentence [expected strongest when present, but sparse]; (c) `triggering event|interim (impairment )?(test|assessment)` first appearance in a 10-Q, HOLD(126); (d) excluding filings where a charge is already recorded (`impairment (charge|loss) of`), to isolate warnings.
- **Predictions:** negative; stronger in (d) than without it; doubt it if the stock has always fallen before the language appears (then nothing is left to predict).
- **Closest known factor / old idea:** none in the old library; the event (8-K 2.06) belongs to the events agent.
- **Priority:** B: a real lead-lag in the accounting process.

#### FT46 · `restructuring_lifecycle` — the start and the end of a restructuring
- **Thesis:** The first mention of a restructuring programme admits that the business model needs repair, and the costs run on for longer than first stated. Once restructuring words fade from the text after years of presence, the repair is done and margins recover.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `S.text` of 10-Q `I-2`, 10-K `7` and `EX-99`; list `L_RESTR`.
- **Construction:** r = `RATE(L_RESTR)` per document. Start = first appearance (C10) in MD&A: score −1, HOLD(126). End = r < 25% of its mean over the previous 8 quarterly filings, where that mean was above the cross-sectional median of positive rates: score +1, HOLD(126). 0-fill.
- **Variants:** (a) both legs [base]; (b) start only; (c) end only [expected strongest: recovery is less noticed]; (d) the same on `EX-99`; (e) HOLD(252).
- **Predictions:** start negative, end positive; doubt it if starts are followed by good returns (markets often welcome cost cuts), in which case only (c) survives.
- **Closest known factor / old idea:** the 8-K 2.05 event (events agent); `dx_gov_distress_score`.
- **Priority:** C: two-sided story with an uncertain first leg.

#### FT47 · `control_weakness_words` — "material weakness" appears in the discussion
- **Thesis:** A material weakness in internal control or a restatement is disclosed in parts of the filing we do not parse, but firms also mention it in risk factors and MD&A. Its first appearance marks unreliable numbers; such firms have more later restatements and poorer returns.
- **Origin:** new as a text signal.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `S.text` of 10-K `1A`, `7` and 10-Q `I-2`, `II-1A`; list `L_MW`.
- **Construction:** Event = first appearance of `material weakness*|restate*|not effective` (n ≥ 2) outside sentences containing `could|may|might|if we fail|no assurance` (which are hypothetical risk language). Score = −1, HOLD(126), 0-fill.
- **Variants:** (a) as above [base]; (b) without the hypothetical filter; (c) remediation: `remediat*` with `completed|has been remediated|no longer`, long [expected weaker]; (d) HOLD(252).
- **Predictions:** negative; stronger in the lower half; the hypothetical filter should matter; doubt it if it adds nothing to the 8-K 4.02 and amendment events (`dx_restatement_shadow`).
- **Closest known factor / old idea:** `dx_restatement_shadow` (0.63), `dx_stealth_restatement` (0.83). The same subject found in text, which catches weaknesses with no 8-K.
- **Priority:** B: extends two of the better old ideas.

#### FT48 · `executive_change_language` — the filing starts talking about its leadership
- **Thesis:** Risk factors and MD&A rarely discuss named roles. New language about an interim officer, a resignation, a succession or a transition shows that leadership change is material to the business. Lazy Prices found changes in language about the chief executive and chief financial officer especially informative.
- **Origin:** adapted from Cohen, Malloy and Nguyen (2020) (checked).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` of 10-K `1A`, `7`, 10-Q `I-2`, `II-1A`; list `L_EXEC`.
- **Construction:** r = `RATE(L_EXEC)` over the filing's parsed sections; d = `d_prev(r)` (10-K) or `d_ya(r)` (10-Q). Score = −`OWNZ(d)` (else −`FYDM(d)`). HOLD(126).
- **Variants:** (a) change [base]; (b) first appearance of `interim (chief|ceo|cfo|president)`, 0-fill [expected strongest]; (c) 10-K `1A` only, where a new "dependence on our new chief executive" risk factor shows up; (d) HOLD(252).
- **Predictions:** negative; doubt it if it merely repeats the 8-K 5.02 events (the events agent's data); it should add where 5.02 cannot tell an officer from a director.
- **Closest known factor / old idea:** `dx_cfo_exit_abrupt` (0.42, with language-model scores).
- **Priority:** B: published, and it compensates for item 5.02 not naming the role.

#### FT49 · `competition_words` — the firm talks more about competition
- **Thesis:** Managers mention competition more when they feel it. More competition makes high profits fade faster, which investors extrapolate too slowly.
- **Origin:** adapted from Li, Lundholm and Minnis, "A measure of competition based on 10-K filings" (JAR 2013) (from memory): the share of competition words predicts faster mean reversion of returns on assets.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of 10-K `1`, `1A`, `7`; list `L_COMP`.
- **Construction:** r = `L_COMP` matches per 1,000 tokens over the three sections pooled. Score = −(RANK(`IND(r)`) + RANK(`d_prev(r)`)) / 2. HOLD(252).
- **Variants:** (a) level plus change [base]; (b) change only [expected strongest after industry neutralisation]; (c) Item `7` only (management's own account, not the standing list of rivals in Item 1); (d) `L_PRICE_DN` added to the list.
- **Predictions:** negative; stronger for firms that have been highly profitable (not observable here; expect it among past winners over 252 sessions); doubt it if the level is just an industry trait.
- **Closest known factor / old idea:** `dx_competition_centrality` (0.61; being named by others, links cluster). This is the firm's own wording.
- **Priority:** B: a published measure not yet tested here.

#### FT50 · `pricing_vs_cost_language` — raising prices, or absorbing costs
- **Thesis:** Whether a firm can pass on costs shows in the words before it shows in margins: "price increases" and "pricing actions" against "pricing pressure", "discounting" and "higher input costs". Net pricing language leads gross margin by a quarter or two.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of 10-Q `I-2`, 10-K `7` and `EX-99` `NARRATIVE`; lists `L_PRICE_UP`, `L_PRICE_DN`, `L_COST_UP`.
- **Construction:** n = `RATE(L_PRICE_UP)` − `RATE(L_PRICE_DN)` − `RATE(L_COST_UP)`. d = `d_ya(n)`. Score = `OWNZ(d)` (else `FYDM(d)`). HOLD(63).
- **Variants:** (a) MD&A [base]; (b) release narrative, entered at `known` [expected strongest: earlier]; (c) pricing terms only (no cost list); (d) cost terms only, negative; (e) HOLD(126).
- **Predictions:** positive; stronger in manufacturing, consumer and materials industries; stronger in 2021-2023 when costs moved, but the sign should hold in 2012-2019; doubt it if "price increases" mostly describes revenue already reported and priced.
- **Closest known factor / old idea:** gross-margin change (fundamentals cluster). The stated reason, a quarter ahead.
- **Priority:** B: an operational dictionary of the kind the general tone lists miss.

#### FT51 · `demand_language` — orders and backlog, softness and delays
- **Thesis:** Loughran-McDonald tone words are legal and financial. Operating news is told in other words: strong demand and record backlog, or softness, push-outs and destocking. Their balance is the most direct statement of the next quarter's sales.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE`, 10-Q `I-2`, 10-K `7`; lists `L_DEM_UP`, `L_DEM_DN`.
- **Construction:** b = (`RATE(L_DEM_UP)` − `RATE(L_DEM_DN)`); d = `d_ya(b)`. Score = `OWNZ(d)` (else `FYDM(d)`). HOLD(63).
- **Variants:** (a) release narrative, immediate [base]; (b) post-reaction, residualised on `AR_EVT` [expected strongest as a distinct signal]; (c) MD&A; (d) negative list only (softness is disclosed reluctantly, so its appearance is more informative); (e) HOLD(21).
- **Predictions:** positive; stronger in cyclical industries (SIC 33-38, 50-51, 73) and in the lower half; (d) carries most of it; doubt it if nothing survives the `AR_EVT` control.
- **Closest known factor / old idea:** post-earnings drift; revenue surprise (earnings cluster).
- **Priority:** B: fills the gap between tone dictionaries and the business.

#### FT52 · `inventory_trouble_words` — excess inventory, obsolescence, destocking
- **Thesis:** Inventory problems are named in the text when they are still small: reserves, slow-moving stock, channel inventory. They end in markdowns and lower production, two to three quarters later.
- **Origin:** new as text; inventory growth is a known negative signal in fundamentals.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of 10-Q `I-2`, 10-K `7`, `EX-99`; list `L_INV`.
- **Construction:** r = `RATE(L_INV)` over MD&A and release narrative of the same quarter (pooled tokens). d = `d_ya(r)`. Score = −`OWNZ(d)` (else −`FYDM(d)`). HOLD(63).
- **Variants:** (a) as above [base]; (b) first appearance, HOLD(126); (c) MD&A only; (d) restricted to SIC 20-39 and 50-59 (firms that hold inventory) [expected strongest]; (e) HOLD(126).
- **Predictions:** negative; near zero outside inventory-holding industries; doubt it if the inventory numbers already say it (compare with the fundamentals cluster's inventory signals in the cross-source round).
- **Closest known factor / old idea:** inventory growth (fundamentals cluster).
- **Priority:** B: specific, and tied to a known mechanism.

#### FT53 · `receivables_trouble_words` — collectability and bad debts
- **Thesis:** Mentions of doubtful accounts, extended payment terms and customer bankruptcies rise when sales were made to weak customers or pulled forward. Revenue of that kind reverses.
- **Origin:** new as text.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` of 10-Q `I-2`, 10-K `7`; list `L_AR`.
- **Construction:** r = `RATE(L_AR, MD&A)`; d = `d_ya(r)` / `d_prev(r)`. Score = −`OWNZ(d)` (else −`FYDM(d)`). HOLD(126).
- **Variants:** (a) change [base]; (b) `extended payment terms|days sales outstanding` only; (c) excluding the `CAE` subsection (where the allowance policy is boilerplate) [expected strongest]; (d) excluding 2020 filings (a new credit-loss standard changed the wording for everyone).
- **Predictions:** negative; doubt it if the 2020 accounting change dominates the series.
- **Closest known factor / old idea:** accruals / receivables growth (fundamentals cluster).
- **Priority:** C: plausible but the list is close to boilerplate.

#### FT54 · `supply_constraint_words` — demand the firm cannot meet
- **Thesis:** A firm that reports shortages, long lead times and capacity constraints has more demand than supply. Its sales are deferred, not lost, and it has pricing power; investors who see only the missed quarter underreact.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE`, 10-Q `I-2`, 10-K `7`; lists `L_SUPPLY`, `L_DEM_DN`.
- **Construction:** r = `RATE(L_SUPPLY)`; d = `d_ya(r)`. Score = `OWNZ(d)`, set to 0 when `RATE(L_DEM_DN)` also rose (then the shortage is not the issue). HOLD(63).
- **Variants:** (a) as above [base]; (b) without the demand filter; (c) `unable to (meet|satisfy|fulfil*) demand|sold out|capacity constraints?` only [expected strongest]; (d) HOLD(126).
- **Predictions:** positive; doubt it if shortages are the firm's *input* shortages that cut its own output and margins (then negative; (c) is the cleaner test of the demand reading).
- **Closest known factor / old idea:** none.
- **Priority:** C: the sign depends on whose shortage it is.

#### FT55 · `accounting_change_words` — changed estimates and reclassifications
- **Thesis:** A firm that reports changes in estimates, reclassifications and out-of-period corrections is adjusting its numbers at the margin. Each is immaterial by itself; a rise in such language marks low-quality earnings.
- **Origin:** new.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of 10-K `7`, 10-Q `I-2`; list `L_ACCT`.
- **Construction:** r = `RATE(L_ACCT, MD&A)`; d = `d_prev(r)` / `d_ya(r)`. Score = −`FYDM(d)`. HOLD(252) for 10-K, HOLD(63) for 10-Q; the more recent wins.
- **Variants:** (a) change, year-demeaned [base]; (b) level `IND(r)` averaged over 3 years; (c) `out-of-period|immaterial (error|correction)s?|prior[- ]period (adjustment|error)s?` only [expected strongest]; (d) excluding sentences that contain `adoption|adopted|ASU|ASC` (new standards).
- **Predictions:** negative; (d) should help; doubt it if adoption years (2018, 2019) dominate even after `FYDM`.
- **Closest known factor / old idea:** `dx_stealth_restatement` (0.83, from the numbers). The same behaviour seen in words.
- **Priority:** C: noisy language, but a cheap companion to FT47.

#### FT56 · `related_party_words` — more related-party dealings
- **Thesis:** Transactions with insiders and affiliates are a governance warning. A rise in their discussion, outside the notes where they are required, means they have become material.
- **Origin:** new.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of 10-K `1`, `1A`, `7`; list `L_RP`.
- **Construction:** r = `RATE(L_RP)` over the three sections. Score = −(RANK(`IND(r)`) + RANK(`d_prev(r)`)) / 2. HOLD(252).
- **Variants:** (a) level plus change [base]; (b) change only; (c) first appearance in `1A`, 0-fill; (d) lower half only.
- **Predictions:** negative; stronger in the lower half and in controlled companies; doubt it if the level only marks spin-offs and recent IPOs (which have transitional agreements with former parents).
- **Closest known factor / old idea:** governance measures; none in the old library.
- **Priority:** C: thin.

#### FT57 · `strategic_alternatives_phrase` — "exploring strategic alternatives"
- **Thesis:** A firm that states in its release or 10-Q that it is reviewing strategic alternatives has put itself up for sale or break-up. The outcome distribution is skewed: a deal at a premium, or a slow slide if none comes. Stated in a periodic filing, away from a headline, it is less noticed than in a dedicated announcement.
- **Origin:** new as a filing-text signal.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `S.text` of `EX-99`, 10-Q `I-2`, 10-K `1`, `7`; list `L_STRAT`.
- **Construction:** Event = first appearance of `L_STRAT` in any of the firm's documents (none in the previous 4 quarterly filings and 4 releases). Score = +1, HOLD(63), 0-fill, entered at `known + 1`.
- **Variants:** (a) long, HOLD(63) [base]; (b) HOLD(21); (c) long for 63 sessions, then short from session 64 to 252 if the phrase is still present and no `merger_communication`, `tender_offer_third_party` or `merger_proxy` event has occurred (a review that found no buyer) [expected strongest overall]; (d) conclusion language: `concluded (its|the) (review|process)|determined (not )?to (remain|continue as) (an )?independent`, short.
- **Predictions:** positive early, negative late without a deal; small sample (tens per year), stronger in the lower half; doubt it if the stock has fully jumped by `known + 1`.
- **Closest known factor / old idea:** `dx_rumor_fade` (1.49, from news). The firm's own statement, in periodic documents.
- **Priority:** B: a clear event; small sample; the news cluster may see it first.

#### FT58 · `acquisition_talk` — a firm increasingly describing itself through acquisitions
- **Thesis:** Firms that grow by acquisition explain results through deals and integration. Rising acquisition language marks rising investment and integration risk, and acquirers underperform on average.
- **Origin:** new as text; the investment and acquirer anomalies are standard.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of 10-K `7`, 10-Q `I-2`; list `L_ACQ`.
- **Construction:** r = `RATE(L_ACQ, MD&A)`. Score = −(RANK(`IND(r)`) + RANK(`d_prev(r)` / `d_ya(r)`)) / 2. HOLD(252) / HOLD(63).
- **Variants:** (a) level plus change [base]; (b) `integration` with `delay*|difficult*|higher than expected|challenges` in the same sentence (integration trouble) [expected strongest]; (c) change only; (d) level averaged over 3 years (serial acquirers).
- **Predictions:** negative; expected to load on the investment factor; doubt it if nothing remains beyond asset growth.
- **Closest known factor / old idea:** investment / asset growth; `dx_acquirer_stock_deal` (1.08, events).
- **Priority:** C: likely a proxy for a known factor.

#### FT59 · `emerging_risk_early_adopter` — the first firms in an industry to name a new risk
- **Thesis:** New risks spread through risk-factor sections over several years. A firm that adds a term while few of its peers use it is exposed to that risk specifically; a firm that adds it once most peers have is copying boilerplate. Early adoption is firm-specific bad news; late adoption is nothing.
- **Origin:** new; related to Hanley and Hoberg, "Dynamic interpretation of emerging risks in the financial sector" (RFS 2019) (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` of 10-K `1A`, all filers; 2-digit SIC. Everything is computed from filings known before the day of use.
- **Construction:** (1) Each month-end, from 10-K `1A` sections known in the trailing 252 sessions and the 252 before that, compute for each content word and each two-word phrase (both words content words) its document frequency df1 (recent year) and df0 (year before). *Emerging terms* = the 300 terms with the largest df1 − df0 among those with df0 < 0.15. No term is chosen by hand, so there is no hindsight in topics. (2) For a new 10-K, adopted = emerging terms (as of the month-end before `known`) present this year (at least twice) and absent from the firm's previous 10-K. For each adopted term, earliness = 1 − (share of same-SIC 10-Ks in the trailing 252 sessions that contain it). (3) Score = −Σ earliness over adopted terms. HOLD(252).
- **Variants:** (a) as above [base]; (b) count of adopted terms, unweighted (placebo for the earliness weight); (c) late adoptions only (earliness < 0.5), expected zero; (d) paragraph version: new `1A` paragraphs (C6) whose best match against any same-SIC peer's `1A` of the previous year is < 0.4 (text nobody in the industry had) [expected strongest but heavy to compute]; (e) top 100 terms.
- **Predictions:** negative for early adoption; (c) near zero; doubt it if (b) equals (a), meaning earliness adds nothing to FT11.
- **Closest known factor / old idea:** `dx_llm_rf_specific` (−0.24; typed additions with a language model). Data-driven typing: specific versus boilerplate by how common the term is among peers. Uses peers' text only as a yardstick.
- **Priority:** B: a new, hindsight-free way to separate real additions from boilerplate.

#### FT60 · `risk_topic_premia` — exposure to named risks as priced characteristics
- **Thesis:** How much of a firm's risk section is devoted to a given risk (technology and data security, regulation, international operations, input costs) measures its exposure to that risk. Some exposures carry a premium: firms with more cybersecurity-risk language have been found to earn higher returns.
- **Origin:** adapted from Florackis, Louca, Michaely and Weber, "Cybersecurity risk" (RFS 2023) and Lopez-Lira, "Risk factors that matter" (2023) (both from memory).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of 10-K `1A`; list `L_CYBER` and three neutral topic lists built the same way: regulation (`regulat*`, `legislation`, `compliance`), international (`international`, `foreign`, `tariffs?`, `export*`, `import*`), inputs (`L_COMMOD`, `suppliers?`, `raw materials?`).
- **Construction:** For each topic, r = `RATE(list, 1A)`; score = `IND(r)`. HOLD(252). One alpha per topic; test each as long-high (premium).
- **Variants:** (a) cyber [base, the published one]; (b) regulation; (c) international; (d) inputs; (e) cyber with `FYDM` (to remove the upward trend in the term).
- **Predictions:** positive for (a) if the premium is real; no prior for the others (they are mainly conditioners; see the conditioner section); doubt (a) if it is a technology-sector tilt that industry neutralisation removes, or if it appears only after 2018.
- **Closest known factor / old idea:** none. SEC guidance has asked for cyber-risk disclosure since 2011, so the topic is not chosen with hindsight.
- **Priority:** C: published but recent, and exposed to sector trends.

#### FT61 · `risk_disclosure_level` — firms that disclose more risk
- **Thesis:** The length and count of risk factors reflect real risk: firms that list more have higher beta and volatility afterwards. If the market prices risk, they should earn more; if investors neglect the section, less. The level, industry-adjusted, is a slow characteristic worth measuring either way.
- **Origin:** adapted from Campbell, Chen, Dhaliwal, Lu and Steele, "The information content of mandatory risk factor disclosures in corporate filings" (RAST 2014) (from memory).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `F.n_words`, `F.n_headings` for 10-K `1A`; `ST.n_words_doc`.
- **Construction:** Score = `IND(log n_words of 1A)`. HOLD(252). High = long (premium reading).
- **Variants:** (a) log words [base]; (b) `n_headings`; (c) share of the document: `n_words(1A)` / `n_words_doc` [expected strongest: removes firm size]; (d) residual on log market cap.
- **Predictions:** positive after neutralisation to beta and volatility only if the premium is not already those; I expect a small effect; doubt it if the sign differs between (a) and (c).
- **Closest known factor / old idea:** beta, volatility, size. Mostly useful as a conditioner.
- **Priority:** C: weak prior on the sign.

#### FT62 · `rf_specificity_change` — risk factors become more specific
- **Thesis:** Generic risk text has no numbers, names or dates. When risk factors gain them (an amount, a named counterparty, a date), a general risk has become a particular one. Specific disclosures are the ones the market reacts to and analysts use.
- **Origin:** adapted from Hope, Hu and Lu, "The benefits of specific risk-factor disclosures" (RAST 2016) (checked; they count named entities with a recognition tool).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` of 10-K `1A`, now and `PREV`.
- **Construction:** spec = (numeric tokens + capitalised words that are not sentence-initial and not in a fixed list of generic capitalised terms [`Company`, `SEC`, `GAAP`, `U.S.`, `United States`, `Item`, `Form`, `Act`, month names]) per 1,000 tokens of `1A` prose. d = `d_prev(spec)`. Score = −`FYDM(d)`. HOLD(252).
- **Variants:** (a) as above [base]; (b) numeric tokens only; (c) dollar amounts and percentages only [expected strongest: least affected by case conventions]; (d) specificity of *new* paragraphs (C6) minus specificity of kept ones; (e) level `IND(spec)` with positive sign (transparency).
- **Predictions:** negative for rising specificity; (e) positive or zero; doubt it if capitalisation conventions (all-caps captions) drive (a), in which case use (c).
- **Closest known factor / old idea:** `dx_llm_rf_specific`. A count-based stand-in for typing.
- **Priority:** B: published measure; no model needed.

#### FT63 · `increase_decrease_breadth` — how many things went up and how many went down
- **Thesis:** The results discussion is a list of line items that "increased" or "decreased". The balance of the two is a breadth measure of the period, across all lines management chose to discuss, and its change adds to the headline surprise.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of 10-Q `I-2`, 10-K `7` (subsection `RESULTS` if found, else the whole section); lists `L_INC`, `L_DEC`.
- **Construction:** Count only sentences whose subject is favourable when rising: sentences containing `revenue*|sales|net income|earnings|margin*|profit*|volume*|orders|backlog|bookings|cash (flow|provided)` and none of `expense*|cost*|loss*|charge*|debt|interest expense` . b = (inc − dec) / (inc + dec + 5) over those sentences. d = `d_ya(b)`. Score = `OWNZ(d)` (else `FYDM(d)`). HOLD(63).
- **Variants:** (a) as above [base]; (b) all sentences, no subject filter (cruder, more data); (c) level b, `IND`; (d) release `NARRATIVE`, immediate [expected strongest: earlier]; (e) cost-subject sentences with the opposite sign added.
- **Predictions:** positive; partly explained by the earnings surprise (cross-source control); doubt it if (b) is as good as (a), since then direction words are not being tied to what they describe.
- **Closest known factor / old idea:** post-earnings drift; fundamental momentum.
- **Priority:** B: a text-based breadth measure nobody uses.

#### FT64 · `templated_kpi_breadth` — the same sentence as last year, with different numbers
- **Thesis:** Much of MD&A and of a release is template: "We ended the quarter with 1,204 stores", "Backlog was $3.1 billion". The sentence repeats and the number changes. Comparing the numbers in matched sentences recovers operating metrics (stores, subscribers, backlog, headcount) that are in no database, and their breadth of improvement is news.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE` and 10-Q `I-2` / 10-K `7` prose, now and `YA`.
- **Construction:** (1) Mask every numeric token as `#`; two sentences match if their masked forms are identical or have token-level Jaccard ≥ 0.9, and each has 1-3 numeric tokens. (2) For each matched pair take the first numeric token of each (parsed as a number; skip if either is a year 1990-2030 or the units differ: `%` vs none, million vs billion). up = 1 if now > year-ago × 1.02, down = 1 if now < year-ago × 0.98. (3) Exclude sentences whose masked text contains `expense*|cost*|loss|debt|charge*|tax`. (4) b = (ups − downs) / (ups + downs), missing if fewer than 4 matched pairs. Score = `FYDM(b)`. HOLD(63).
- **Variants:** (a) releases and MD&A pooled [base]; (b) release only, immediate; (c) MD&A only; (d) magnitude: median log(now / year-ago) over matched pairs; (e) deterioration against the firm's previous b: `OWNZ(b)` [expected strongest].
- **Predictions:** positive; stronger for retailers, software and service firms that report unit counts; doubt it if most matches are balance-sheet amounts that simply scale with size (inspect matched sentences for a sample of filings before testing).
- **Closest known factor / old idea:** `dx_llm_moving_targets` (−0.26; metrics that vanish, by language model). A rule-based recovery of the metrics themselves.
- **Priority:** B: a new measurement that turns template text into data.

#### FT65 · `forward_looking_tone` — tone of the sentences about the future
- **Thesis:** Most MD&A describes the past, which the numbers already report. Only the forward-looking sentences carry management's expectation. Their tone predicts future earnings beyond current results.
- **Origin:** adapted from Li, "The information content of forward-looking statements in corporate filings" (JAR 2010) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of 10-Q `I-2`, 10-K `7`, `EX-99` `NARRATIVE`; list `L_FWD`; LM lists.
- **Construction:** Select forward-looking sentences (C10), excluding the `SAFE` paragraphs. ft = (positive − negative LM words) / tokens in those sentences; missing if fewer than 5 sentences. d = `d_ya(ft)`. Score = `OWNZ(d)` (else `FYDM(d)`). HOLD(63).
- **Variants:** (a) MD&A [base]; (b) release narrative [expected strongest]; (c) level ft with `OWNZ`; (d) forward-looking minus backward-looking tone (managers more hopeful about the future than the past); (e) HOLD(126).
- **Predictions:** positive; stronger than whole-section tone (FT23) per unit of signal; doubt it if (d) predicts negatively (hope against the evidence), in which case the two components should be kept apart.
- **Closest known factor / old idea:** `dx_mda_tone_chg`. Restricts tone to where expectations are stated.
- **Priority:** B: published, and a sharper cut of FT23.

#### FT66 · `forward_looking_quantity` — saying more, or less, about the future
- **Thesis:** Managers talk about the future when they like what they see, and retreat to describing the past when they do not. A fall in the share of forward-looking sentences is a quiet withdrawal of guidance.
- **Origin:** adapted from Muslu, Radhakrishnan, Subramanyam and Lim, "Forward-looking MD&A disclosures and the information environment" (Management Science 2015) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** as FT65.
- **Construction:** q = forward-looking sentences / all sentences in the release `NARRATIVE`. Score = `OWNZ(q, 8)`. HOLD(63).
- **Variants:** (a) release [base]; (b) MD&A, `d_ya`; (c) forward-looking sentences that contain a numeric token (quantified outlook) [expected strongest]; (d) falls only: min(`OWNZ`, 0).
- **Predictions:** positive; the old "firms that stop guiding" test was negative (−0.36), so the prior is weak; doubt it if falls in q are followed by good returns here too.
- **Closest known factor / old idea:** `dx_guidance_stop` (negative). Continuous, both directions.
- **Priority:** C: the nearest old idea failed.

#### FT67 · `transitory_excuse_rebound` — a weak quarter blamed on the weather
- **Thesis:** When a shortfall is caused by something verifiably temporary (a storm, a calendar shift, a plant outage, the timing of an order), the lost business returns or the comparison eases. Investors who sell on the headline number overreact.
- **Origin:** new; on attributions see Kimbrough and Wang, "Are seemingly self-serving attributions in earnings press releases plausible?" (TAR 2014) (from memory).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE`; list `L_TRANS`; `AR_EVT`.
- **Construction:** r = `RATE(L_TRANS, NARRATIVE)`, excess = r − mean of the firm's previous 8 releases' r. Event = excess > 0 with at least 2 matches, and `AR_EVT` < 0. Score = min(excess, 5) × min(−`AR_EVT` / daily volatility, 3), 0-fill, entered at `known + 1`. HOLD(63).
- **Variants:** (a) as above [base]; (b) without the `AR_EVT` condition, entered at `known`; (c) weather terms only; (d) timing terms only (`timing of (orders|shipments)`, `fewer ... days`, `extra week`) [expected strongest: purely mechanical reversal next period]; (e) HOLD(126); a further variant adds `L_FX` to the list.
- **Predictions:** positive; stronger for retailers, restaurants, insurers and industrials; doubt it if firms that blame the weather keep disappointing (then it is an excuse, and FT68 is the better reading).
- **Closest known factor / old idea:** post-earnings drift, with the opposite sign in a subset.
- **Priority:** B: a specific, testable exception to drift.

#### FT68 · `vague_macro_blame` — a weak quarter blamed on "the environment"
- **Thesis:** "Challenging macroeconomic conditions" and "headwinds" cannot be checked and say nothing about when things improve. Managers reach for them when the problem is the firm's own. Rising vague external attribution marks problems that persist.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE` and 10-Q `I-2`; list `L_MACRO`; 2-digit SIC.
- **Construction:** r = `RATE(L_MACRO)`; x = `OWNZ(r, 8)` minus the median of the same z over same-SIC releases known in the trailing 63 sessions (so that a real industry-wide downturn, which every peer mentions, cancels). Score = −x. HOLD(63).
- **Variants:** (a) as above [base]; (b) without the industry adjustment; (c) MD&A; (d) only when the narrative tone fell (`d_ya` of tone < 0) [expected strongest]; (e) HOLD(126).
- **Predictions:** negative; the industry adjustment should matter; doubt it if the unadjusted version is better (then it is an industry momentum signal).
- **Closest known factor / old idea:** post-earnings drift.
- **Priority:** C: conjecture; the list is short.

#### FT69 · `capital_return_language` — talk of buybacks, and of suspending them
- **Thesis:** Firms that discuss repurchases more are returning cash, a sign of confidence and discipline; the words appear in the release before the share count shows it. Language about suspending a dividend or buyback is the opposite and is sometimes buried in the liquidity section.
- **Origin:** new as text; the repurchase anomaly is standard.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` of `EX-99`, 10-Q `I-2`, 10-K `7`; lists `L_BUYBACK`, `L_SUSPEND`.
- **Construction:** r = `RATE(L_BUYBACK)` in the release narrative plus MD&A `LIQ` subsection. Score = RANK(`OWNZ(d_ya(r))`), minus 0.5 for 126 sessions after a first appearance of `L_SUSPEND`. HOLD(126).
- **Variants:** (a) as above [base]; (b) suspension event only, short, 0-fill [expected strongest: a discrete event]; (c) new authorisation sentences: `(authoriz*|approv*)[^.]{0,80}repurchas*[^.]{0,80}\$` first appearance, long; (d) HOLD(252).
- **Predictions:** positive for more buyback talk, negative after suspension; doubt it if the fundamentals cluster's net-issuance signals subsume it.
- **Closest known factor / old idea:** net share issuance; `dx_llm_buyback_plan` (0.24).
- **Priority:** C: mostly a faster proxy for a known factor.

#### FT70 · `capex_plan_words` — stated plans to spend more
- **Thesis:** MD&A states next year's planned capital expenditure. Firms planning large increases invest when their own prospects look best to them, which is when expected returns are low; planned investment predicts returns more sharply than past investment.
- **Origin:** new as a regex signal; the old language-model version (`dx_llm_capex_plan`) was flat.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of 10-K `7` (`LIQ` subsection) and the Q4 `EX-99`.
- **Construction:** Find sentences matching `(expect|anticipate|plan|estimate|budget)[^.]{0,120}capital expenditures?[^.]{0,120}\$\s?([\d.,]+)\s?(million|billion)` (planned) and `capital expenditures?[^.]{0,80}(were|was|totaled)[^.]{0,40}\$\s?([\d.,]+)\s?(million|billion)` (actual). g = log(planned / actual), taking the midpoint if a range is given; missing unless both are found and |g| < 1.5. Score = −`RANK(g)`. HOLD(252).
- **Variants:** (a) as above [base]; (b) direction words only: `(increase|higher|step up|accelerate)` vs `(decrease|lower|reduce|moderate)` within 80 characters of `capital expenditures` in a forward-looking sentence; (c) 10-K only; (d) HOLD(126).
- **Predictions:** negative for planned increases; sparse (expect a parsed pair for a minority of filings, mostly capital-intensive industries); doubt it if coverage is under 15% of filers.
- **Closest known factor / old idea:** investment factor; `dx_llm_capex_plan` (0.14 best).
- **Priority:** C: sparse and the old relative was flat.

## D. The earnings release itself

*Release theses use the parts defined in C8 and the two entry rules of C9. Most releases are accepted after the close or before the open, so the "immediate" variant enters at the first 15:30 after the text is public; the "post-reaction" variant enters a session later and removes the announcement return, which is the fair test of whether text adds to the earnings cluster's signals.*

#### FT71 · `guidance_revision_words` — "raises", "lowers" or "reaffirms" its outlook
- **Thesis:** A change in management's own forecast is the most direct forward statement a firm makes, and it is announced in words: the firm "raises", "lowers", "reaffirms" or "withdraws" its guidance. Forecast revisions are followed by drift in the same direction, like earnings surprises, and they are unavailable as data for most firms.
- **Origin:** new construction; drift after management forecast news is documented in the guidance literature (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99`: `HEADLINE` and `NARRATIVE`. Known at the 8-K's `known`.
- **Construction:** Let G = `guidance|outlook|forecast|expectations|range|targets?`. UP = a sentence matching `(rais|increas|lift|boost|upward)\w*[^.]{0,80}(G)` or `(G)[^.]{0,60}(rais|increas|upward)\w*`. DOWN = `(lower|reduc|cut|decreas|downward|trim)\w*[^.]{0,80}(G)` or the reverse order, or `(withdraw|suspend)\w*[^.]{0,60}(guidance|outlook)`. KEEP = `(reaffirm|reiterat|maintain|confirm)\w*[^.]{0,80}(G)`. Exclude sentences inside `SAFE`. value = +1 if UP and not DOWN; −1 if DOWN and not UP; 0 otherwise (including both). A match in the `HEADLINE` doubles the value. Score = value, 0-fill, immediate. HOLD(63).
- **Variants:** (a) immediate [base]; (b) post-reaction, residualised on `AR_EVT` [expected strongest as a distinct signal]; (c) surprise against habit: value minus the firm's mean value over its previous 8 releases (serial raisers are expected to raise); (d) KEEP as −0.25 when the previous 2 releases were UP (a raise that stopped); (e) HOLD(21) and HOLD(126).
- **Predictions:** positive; stronger for DOWN than UP (bad guidance is underreacted to more) and in the lower half; survives the `AR_EVT` control at reduced size; doubt it if (b) is zero or if the matched sentences turn out, on inspection, to be mostly about things other than the firm's own forecast (e.g. "increased demand expectations").
- **Closest known factor / old idea:** post-earnings drift; `dx_guidance_stop` (presence only, negative). Direction of the revision, from words.
- **Priority:** A: a direct, high-signal event that no table in the cluster provides.

#### FT72 · `expectation_beat_words` — "exceeded our expectations", "fell short"
- **Thesis:** Management knows its internal plan; analysts do not. When a release says results exceeded or fell short of the firm's own expectations, it reveals the surprise against the plan, which can differ from the surprise against consensus and is less visible.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `S.text` of `EX-99` `NARRATIVE` and `QUOTES`.
- **Construction:** E = `expectations|guidance|outlook|forecast|plan|anticipated|expected`. BEAT = `(exceed|surpass|outperform|ahead of|above|better than)\w*[^.]{0,60}(our|the company's|prior|previous)?\s?(E)`. MISS = `(below|short of|did not meet|fell short|shortfall|lower than|behind)[^.]{0,60}(E)` or `disappoint\w*` inside `QUOTES`. value = (+1 if BEAT) + (−1 if MISS). Score = value, 0-fill among stocks with a release in the last 21 sessions, immediate. HOLD(21).
- **Variants:** (a) immediate, HOLD(21) [base]; (b) post-reaction; (c) MISS only [expected strongest: admissions are rare and deliberate]; (d) HOLD(5); (e) HOLD(63).
- **Predictions:** positive; MISS stronger than BEAT; stronger where the release has no numeric guidance; doubt it if nothing survives the `AR_EVT` control.
- **Closest known factor / old idea:** post-earnings drift.
- **Priority:** B: simple and distinct from tone lists; depends on regex precision.

#### FT73 · `guidance_range_width` — the outlook range narrows or widens
- **Thesis:** The width of a guidance range is management's own statement of uncertainty. A range narrower than at the same point last year says visibility improved; a wider one says it worsened, before volatility shows it.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99`; forward-looking sentences (C10); `YA` release (same fiscal quarter, so the same remaining horizon).
- **Construction:** In forward-looking sentences that contain `guidance|outlook|expect*|anticipat*|forecast*` and one of `fiscal|full[- ]year|quarter|20\d\d`, extract pairs with `\$?\s?(\d[\d.,]*)\s*(million|billion|%)?\s*(to|-|–|and)\s*\$?\s?(\d[\d.,]*)\s*(million|billion|%)?`, lo and hi in the same units, 0 < (hi − lo) / mid < 0.5. w = median of (hi − lo) / mid over the release's pairs (missing if none). d = log(w / w of `YA`). Score = −`FYDM(d)`. HOLD(63).
- **Variants:** (a) year-ago comparison [base]; (b) against the previous release, only between the first three quarters' releases; (c) `OWNZ(w)` against the same fiscal quarter in the previous 3 years [expected strongest]; (d) event: range replaced by a point or by "at least" (narrow), or by no number (wide); (e) HOLD(126).
- **Predictions:** positive for narrowing; relevant only for firms that guide (roughly a third to a half of large firms; fewer in the lower half); doubt it if widening mostly reflects scale (handled by dividing by the midpoint) or if coverage is under 15% of releases.
- **Closest known factor / old idea:** `dx_guidance_stop`; volatility styles.
- **Priority:** B: a new quantity extracted from text with a clear meaning.

#### FT74 · `guidance_start_resume` — a firm starts or resumes giving a numeric outlook
- **Thesis:** A firm commits to numbers when it sees its future clearly enough to be held to them. Starting or resuming guidance marks improved visibility and usually follows a period of trouble that is ending.
- **Origin:** new; mirror of the old `guidance_stop` using the same detector (`guidance_flags` in `dx/fn_text.py`).
- **Type · horizon:** event · 3-12 months
- **Inputs:** `S.text` of `EX-99`; `guided` flag = text names an outlook or guidance and states a numeric range after an expectation verb.
- **Construction:** Event = `guided` now, and not `guided` in each of the previous 4 releases. Score = +1, 0-fill, HOLD(126).
- **Variants:** (a) as above [base]; (b) previous 8 releases; (c) entered at `known + 1` and residualised on `AR_EVT`; (d) HOLD(63).
- **Predictions:** positive. The old stop signal was negative when shorted (stoppers did well afterwards), which could mean guidance changes mark turning points in either direction; so the prior is weak. Doubt it if starters underperform.
- **Closest known factor / old idea:** `dx_guidance_stop` (−0.36 best). The opposite event.
- **Priority:** C: tests whether the old failure was about stops or about guidance events in general.

#### FT75 · `nongaap_intensity` — a release written around adjusted numbers
- **Thesis:** Firms lean on adjusted measures when the unadjusted ones look worse. The expenses they exclude tend to recur and predict lower future cash flows, which investors do not fully price. The share of the release's vocabulary devoted to adjusted measures tracks that reliance each quarter without needing the numbers.
- **Origin:** adapted from Doyle, Lundholm and Soliman, "The predictive value of expenses excluded from pro forma earnings" (RAST 2003) (from memory).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of `EX-99` (`HEADLINE`, `NARRATIVE`, `TABLES`); lists `L_NONGAAP`, `L_GAAP`.
- **Construction:** s = `L_NONGAAP` matches / (`L_NONGAAP` + `L_GAAP` matches) in `HEADLINE` plus `NARRATIVE` (missing if the denominator < 5). level = mean of s over the last 4 releases; chg = `OWNZ(s, 8)`. Score = −(RANK(`IND(level)`) + RANK(chg)) / 2. HOLD(126).
- **Variants:** (a) level plus change [base]; (b) change only [expected strongest after industry neutralisation]; (c) reconciliation size: number of table lines between a heading matching `reconciliation` and the next heading, `OWNZ` of its log; (d) first use: s > 0.2 after s = 0 in the previous 4 releases, short, 0-fill; (e) HOLD(252).
- **Predictions:** negative; stronger outside technology and health care, where adjusted measures are the norm (the industry adjustment handles the level); doubt it if the level is positive, since firms with heavy stock compensation and adjusted reporting were strong performers in the 2010s.
- **Closest known factor / old idea:** accruals and earnings quality.
- **Priority:** B: a published mechanism measured a new way.

#### FT76 · `nongaap_prominence` — the adjusted number comes first
- **Thesis:** What is placed first gets the attention. A firm that moves its adjusted figure ahead of the reported one, when it did not before, is steering readers; the first reaction is too favourable and corrects.
- **Origin:** adapted from Bowen, Davis and Matsumoto (TAR 2005) (from memory).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `S.text` of `EX-99`: `HEADLINE` and `NARRATIVE`; lists `L_NONGAAP`, `L_GAAP`.
- **Construction:** i_ng = token position of the first `L_NONGAAP` match in `HEADLINE` + `NARRATIVE`; i_g = position of the first `L_GAAP` match (each set to the token count if absent). p = (i_g − i_ng) / token count, in [−1, 1]. Score = −`OWNZ(p, 8)`, entered at `known + 1`. HOLD(42).
- **Variants:** (a) as above [base]; (b) switch event: p > 0 now and p ≤ 0 in each of the previous 4 releases, 0-fill [expected strongest]; (c) headline only: a non-GAAP term in the `HEADLINE` and no GAAP term; (d) only releases with `AR_EVT` > 0; (e) HOLD(63).
- **Predictions:** negative; weaker after May 2016, when SEC staff guidance required equal or greater prominence for GAAP measures (a pre-stated break to check); doubt it if the sign is positive both before and after 2016.
- **Closest known factor / old idea:** FT75; `dx_abtone_pr`.
- **Priority:** B: a clean presentation choice with a dated regulatory break as a natural check.

#### FT77 · `one_time_habit` — "one-time" items every quarter
- **Thesis:** A charge described as one-time, non-recurring or special should be rare. A firm that reports such items in most quarters has recurring costs it labels as exceptional; its adjusted earnings overstate what it earns.
- **Origin:** new; related to the literature on recurring special items (from memory).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of `EX-99`; lists `L_ONE`, `L_RESTR`, `L_IMPAIR`.
- **Construction:** flag = 1 if the release has at least 2 matches of `L_ONE`, or a sentence with (`L_RESTR` or `L_IMPAIR` term) and `charges?|costs?|expenses?` and a numeric token. habit = mean of flag over the last 8 releases (at least 6). Score = −`IND(habit)`. HOLD(126).
- **Variants:** (a) 8 releases [base]; (b) 12 releases; (c) mean of `RATE(L_ONE)` over 8 releases; (d) change: habit over the last 4 minus the 4 before [expected strongest after neutralisation].
- **Predictions:** negative; expect overlap with low profitability; doubt it if it vanishes after controlling for the fundamentals cluster's special-items measures (cross-source check).
- **Closest known factor / old idea:** profitability / earnings quality.
- **Priority:** B: slow, low-turnover quality signal from text alone.

#### FT78 · `record_streak_break` — the word "record" disappears
- **Thesis:** A firm that has headlined "record revenue" for several quarters stops doing so the first quarter growth falters. The word's disappearance is a discrete, objective marker of a growth streak ending, for a stock priced on that streak.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `S.text` of `EX-99`: `HEADLINE` and the first 30% of `NARRATIVE` tokens.
- **Construction:** has = 1 if the text matches `record (revenue*|sales|earnings|results|quarter|year|backlog|bookings|orders|net income|operating income|cash flow|margin*|eps|high*|levels?)`, `all-time high` or `highest[^.]{0,40}in (our|the company's) history`. streak = number of consecutive previous releases with has = 1. Event = has = 0 and streak ≥ 4. Score = −1, 0-fill, immediate. HOLD(63).
- **Variants:** (a) streak ≥ 4 [base]; (b) streak ≥ 8; (c) post-reaction; (d) continuing streak: has = 1 and streak ≥ 4, long (the momentum leg) [expected weaker but with many more names]; (e) same-quarter streak for seasonal firms: compare with releases 4, 8 and 12 back.
- **Predictions:** negative for the break; stronger for stocks with a high trailing 252-session return; doubt it if the break is always accompanied by a large negative `AR_EVT` with no drift after.
- **Closest known factor / old idea:** momentum; earnings-streak effects (earnings cluster).
- **Priority:** B: objective, discrete, and aimed at growth stocks where streaks matter.

#### FT79 · `reassurance_language` — "we remain confident" and "well positioned"
- **Thesis:** Reassurance is offered when it is needed. Phrases such as "remain confident", "well positioned", "on track" and "long-term opportunity" multiply in releases that deliver disappointing numbers; they are positive words by dictionary but mark a quarter that needed defending.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE`, `QUOTES`; list `L_REASSURE`.
- **Construction:** r = `RATE(L_REASSURE, NARRATIVE)`. Score = −`OWNZ(r, 8)`, immediate. HOLD(63).
- **Variants:** (a) immediate [base]; (b) `QUOTES` only; (c) post-reaction; (d) only when FT28's tone z ≤ 0 or `AR_EVT` < 0 (reassurance in a weak quarter) [expected strongest]; (e) the "long-term" terms only.
- **Predictions:** negative; opposite in sign to what a dictionary tone measure would give these words, so it should be negatively correlated with FT28 and add to it; doubt it if reassurance simply accompanies good quarters (positive sign).
- **Closest known factor / old idea:** post-earnings drift; `dx_abtone_pr`.
- **Priority:** B: a purpose-built list for a behaviour the tone dictionaries misread.

#### FT80 · `concession_density` — "despite", "however", "partially offset by"
- **Thesis:** A good quarter is described in plain statements. A mixed one needs concessions: "despite", "however", "partially offset by". A rise in such connectives says the quarter had more going against it than the headline shows.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE` and 10-Q `I-2` (`RESULTS` subsection); list `L_CONCESS`.
- **Construction:** r = `RATE(L_CONCESS)`. Release: score = −`OWNZ(r, 8)`. MD&A: score = −`OWNZ(d_ya(r))`. HOLD(63); the more recent document wins.
- **Variants:** (a) release [base]; (b) MD&A; (c) both averaged; (d) `despite|notwithstanding|although` only (framing words, not the accountant's "offset by").
- **Predictions:** negative; small; doubt it if "offset by" language just scales with the number of line items discussed.
- **Closest known factor / old idea:** none.
- **Priority:** C: conjecture.

#### FT81 · `safe_harbor_growth` — the cautionary paragraph gets longer
- **Thesis:** The safe-harbour paragraph is maintained by lawyers, who lengthen it and add specific cautions when they see a greater chance that forward statements will prove wrong. Its growth is a private assessment of downside risk, made by the people who know what could go wrong and placed where nobody reads.
- **Origin:** new; on firms tailoring cautionary language to litigation risk see Nelson and Pritchard, "Carrot or stick?" (2016) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99`: `SAFE` (C8), this release and the previous ones.
- **Construction:** w = tokens in `SAFE`. Score = −`OWNZ(log(1 + w), 8)`. HOLD(63). Missing if `SAFE` is empty now or in more than half of the previous 8.
- **Variants:** (a) own-history z of length [base]; (b) growth against the previous release: log(w / w_prev) > 0.15 as an event, 0-fill; (c) new cautionary content: content-word types in `SAFE` not present in the previous 4 releases' `SAFE`, count [expected strongest: additions, not reformatting]; (d) the same on the forward-looking-statements note at the start of 10-K Item `1` or `7`, if present; (e) HOLD(126).
- **Predictions:** negative; stronger for (c); stronger before large negative surprises (cross-source check); doubt it if length changes are step changes from a change of law firm with no relation to returns.
- **Closest known factor / old idea:** none; FT2 is the same idea in the 10-K's risk factors.
- **Priority:** B: uses a part of the release everyone discards.

#### FT82 · `pr_headline_salience` — many numbers in the headline
- **Thesis:** Headlines with many quantitative items draw a stronger first reaction to good news; the excess reverses over about two months, and managers use such headlines opportunistically.
- **Origin:** Huang, Nekrasov and Teoh, "Headline salience, managerial opportunism, and over- and underreactions to earnings" (TAR 2018) (checked: salience = number of quantitative items in the headline; stronger announcement return, later reversal, effective when earnings beat).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `S.text` of `EX-99`: `HEADLINE`; `AR_EVT`.
- **Construction:** N = numeric tokens in the `HEADLINE` (years 1990-2030 and quarter numbers `Q[1-4]` excluded). Score = −`OWNZ(N, 8)` × 1[`AR_EVT` > 0], 0 otherwise among recent releasers, entered at `known + 1`. HOLD(42).
- **Variants:** (a) as above [base]; (b) level N, `IND`; (c) without the `AR_EVT` condition; (d) HOLD(63); (e) N plus `L_SUPER` matches in the headline.
- **Predictions:** negative after positive reactions, nothing after negative ones; reversal complete in about two months; stronger in the lower half; doubt it if the unconditional (c) works as well, since the paper's effect is specific to good news.
- **Closest known factor / old idea:** FT32; post-earnings drift with the opposite sign in a subset.
- **Priority:** B: published and directly implementable; headline detection is the weak point.

#### FT83 · `pr_length_surprise` — a release longer than usual
- **Thesis:** Good news is short. A narrative much longer than the firm's norm has more to explain: unusual items, changes of definition, reasons for a shortfall.
- **Origin:** new for releases; follows Li (2008) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE`; `F.n_words`, `F.dlog_words` for `EX-99`.
- **Construction:** n = tokens in `NARRATIVE`. Score = −`OWNZ(log n, 8)`, immediate. HOLD(63).
- **Variants:** (a) narrative length [base]; (b) whole exhibit: `F.n_words`; (c) signed: `OWNZ(log n)` × (−sign of FT28's tone z), so a long upbeat release is long [expected strongest]; (d) unusual length either way: −|`OWNZ`| (a very short release with no quotes can also hide bad news); (e) against the same quarter a year ago (Q4 releases are longer).
- **Predictions:** negative; (e) matters because fourth-quarter releases cover the full year; doubt it if length mostly follows acquisitions or new segments.
- **Closest known factor / old idea:** `dx_pr_template_break`.
- **Priority:** B: one number per release, easy to test.

#### FT84 · `pr_number_density` — facts per word in the narrative
- **Thesis:** A narrative dense with figures reports; one with few figures persuades. When a firm that usually quantifies writes a release of adjectives, it has figures it prefers not to state.
- **Origin:** new; the hard-versus-soft distinction follows Engelberg, "Costly information processing" (2008) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE` and `TABLES`.
- **Construction:** q = numeric tokens / tokens in `NARRATIVE`. Score = `OWNZ(q, 8)`, immediate. HOLD(63).
- **Variants:** (a) as above [base]; (b) `d_ya(q)`; (c) table share: table lines / all lines of the exhibit, own z (more supplementary tables = more disclosure); (d) q of the `QUOTES` only; (e) interaction: q low and `L_SUPER` rate high, short [expected strongest].
- **Predictions:** positive for more figures; doubt it if density is driven by the number of segments reported.
- **Closest known factor / old idea:** none in the old library; the brief's seed question.
- **Priority:** B.

#### FT85 · `pr_template_break_signed` — the release changes shape, with a direction
- **Thesis:** A release that stops resembling its predecessors means something changed. The old unsigned test was unstable because the change can be good (a new growth story) or bad (a quarter that needs a different presentation). The tone surprise of the same release gives the sign.
- **Origin:** new; the old library proposed this combination and did not test it.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE`, now and `YA`; `F.cos_prev`; FT28's z.
- **Construction:** sim = cosine of content-word counts between this narrative and the `YA` narrative. brk = max(0, −`OWNZ(sim, 8)`). Score = brk × z (z = FT28's tone surprise, clipped to ±3), immediate. HOLD(63).
- **Variants:** (a) as above [base]; (b) `F.cos_prev` (previous release, whole exhibit) in place of sim; (c) unsigned −brk (the old idea, as a control); (d) `new_share` (C6) of the narrative against `YA` in place of brk [expected strongest]; (e) excluding releases within 126 sessions after an `8k_2.01` or `8k_5.02` event.
- **Predictions:** positive; better than both the unsigned break (c) and the tone surprise alone among high-break releases; doubt it if (c) and (a) are equally unstable.
- **Closest known factor / old idea:** `dx_pr_template_break` (0.50 best, −0.25 median).
- **Priority:** B: a principled repair of an unstable old idea.

#### FT86 · `pr_kpi_dropped` — rows that vanish from the tables
- **Thesis:** Firms stop reporting a metric when it stops flattering them. Comparing the row labels of this release's tables with the year-ago release finds metrics dropped and added without a language model.
- **Origin:** new construction of the old `pr_moving_targets` idea.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `TABLES`, now and `YA`.
- **Construction:** For each table line take the text before its first numeric token, lower-cased, digits and punctuation removed; keep labels of 2-10 tokens. K_now, K_ya = the label sets. drop = |K_ya − K_now| / |K_ya|; add = |K_now − K_ya| / |K_now|; missing if either set has fewer than 15 labels. Score = −`FYDM(drop − add)`. HOLD(63).
- **Variants:** (a) net [base]; (b) drop only; (c) labels outside the standard statements only (exclude labels matching a fixed list of income-statement, balance-sheet and cash-flow captions) [expected strongest: the supplementary metrics]; (d) own z of drop.
- **Predictions:** negative for net drops; the language-model version of this idea was negative when shorted (−0.26), so the prior is weak; doubt it if drops mostly reflect layout changes.
- **Closest known factor / old idea:** `dx_llm_moving_targets`.
- **Priority:** C: weak prior; cheap once tables are isolated.

#### FT87 · `self_reference_shift` — "we" gives way to "the Company"
- **Thesis:** People distance themselves from statements they are less sure of. A release that shifts from "we" and "our" toward "the Company" and passive description, against the firm's habit, is written by a management stepping back from its results.
- **Origin:** adapted from Larcker and Zakolyukina, "Detecting deceptive discussions in conference calls" (JAR 2012) (from memory; their setting is spoken calls).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `S.text` of `EX-99` `NARRATIVE`.
- **Construction:** a = count of `we|our|us|ours`; b = count of `the company|the corporation|management`. s = a / (a + b), missing if a + b < 10. Score = `OWNZ(s, 8)`. HOLD(63).
- **Variants:** (a) narrative [base]; (b) `QUOTES` only, first-person singular `i|my` against plural; (c) MD&A with `d_ya`; (d) switch event: s crosses 0.5 after 4 releases on the other side.
- **Predictions:** positive for more self-reference; small; doubt it if switches are style changes after a new communications officer.
- **Closest known factor / old idea:** none.
- **Priority:** C: weak evidence in written documents.

#### FT88 · `learned_word_weights` — let past returns say which words matter
- **Thesis:** Fixed dictionaries miss most of the words that move prices in a given industry and period, and give equal weight to words of very different importance. Weights learned from the past relation between words and returns, strictly walk-forward, make a text surprise that adapts. If investors underreact to soft information, the fitted value drifts.
- **Origin:** adapted from Jegadeesh and Wu, "Word power: a new approach for content analysis" (JFE 2013) and Ke, Kelly and Xiu, "Predicting returns with text data" (2019) (both from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `S.text` of `EX-99` `NARRATIVE` from 2004; `AR_EVT` and later industry-adjusted returns from the price card, used only as training labels for releases whose label window ended before the training date.
- **Construction:** At each year-end Y: (1) vocabulary = the 3,000 content words and two-word phrases with the highest document frequency over releases known in the previous 8 years, excluding those in fewer than 0.5% of releases. (2) Features of a release = for each term, log(1 + count) minus the firm's mean of the same over its previous 8 releases (so the model sees changes against habit, not firm style). (3) Fit a ridge regression of the label on the features over releases known in the 8 years to Y whose label window ended by Y; penalty chosen by leave-one-year-out within the training set. (4) Score releases known in year Y + 1 with the fitted model. First trained year 2008, so scores exist from 2009; evaluation is 2012-2023. Score = fitted value, entered at `known + 1`. HOLD(21).
- **Variants:** (a) label = `AR_EVT`; the fitted value is a text surprise, traded for drift after residualising on the actual `AR_EVT` [base]; (b) label = industry-adjusted return over sessions `known + 1` to `known + 63` (direct prediction) [expected strongest in sample, most at risk of overfitting]; (c) label as in (b), vocabulary restricted to the Loughran-McDonald words plus the C10 lists (a small model, harder to overfit); (d) the same on 10-K / 10-Q MD&A new paragraphs (C6), label = return from `known + 1` to `known + 126`; (e) HOLD(5) and HOLD(63).
- **Predictions:** positive; (a) should correlate with FT28 and beat it; expect the fitted weights to put negative weight on reassurance and concession words (a check on FT79, FT80); doubt it if out-of-sample performance is unstable across training-window lengths (6, 8, 10 years).
- **Closest known factor / old idea:** post-earnings drift; the language-model text scores (deferred). A transparent supervised alternative.
- **Priority:** A: the frontier version of every dictionary idea here; needs care to stay walk-forward.

## E. Readability, length and complexity

#### FT89 · `obfuscation_composite` — a worse period explained at greater length and with fewer facts
- **Thesis:** When results deteriorate, some managers make the discussion longer, vaguer and harder to follow. Longer and less readable reports go with lower and less persistent earnings. The combination of a worsening tone with a text that became longer, less quantified and more hedged marks obfuscation, as opposed to complexity that reflects a complex business.
- **Origin:** adapted from Li (JAE 2008) and Bushee, Gow and Taylor, "Linguistic complexity in firm disclosures: obfuscation or information?" (JAR 2018) (both from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `S.text` and `F` for 10-K `7` and 10-Q `I-2`, now and baseline (`PREV` / `YA`).
- **Construction:** Components, each a change against the baseline, each `RANK`ed after `FYDM`: (1) log prose words; (2) mean sentence length in tokens; (3) minus numeric tokens per prose token; (4) `RATE(L_VAGUE)` plus weak-modal share; (5) `RATE(L_CONCESS)`. obf = mean of the five ranks. bad = 1 if the tone change (FT23's d) < 0. Score = −(obf + 0.5) × bad; 0 where bad = 0. HOLD(126) for 10-K, HOLD(63) for 10-Q; the more recent wins.
- **Variants:** (a) as above [base]; (b) without the bad-period condition: −obf; (c) 10-K only, HOLD(252); (d) components (1)-(3) only; (e) bad defined by a negative 126-session return to `known − 1`.
- **Predictions:** negative; (a) stronger than (b), which would confirm that complexity matters when there is something to hide; doubt it if (b) is as strong (then it is FT19 again).
- **Closest known factor / old idea:** FT19, FT23; accruals. The interaction is the new part.
- **Priority:** B: the brief's obfuscation question, with the condition that gives it meaning.

#### FT90 · `readability_change` — harder to read than last year
- **Thesis:** Text that becomes harder to read (longer sentences, longer words) costs investors more to process, so its information reaches prices more slowly, and managers with something to hide have no reason to write clearly.
- **Origin:** Li (JAE 2008); Lo, Ramos and Rogo, "Earnings management and annual report readability" (JAE 2017); the criticism of the Fog index is Loughran and McDonald, "Measuring readability in financial disclosures" (JF 2014) (all from memory).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of 10-K `7` prose; `ST.n_words_doc`.
- **Construction:** fog = 0.4 × (mean sentence length in tokens + 100 × share of tokens with 3 or more vowel groups `[aeiouy]+`). d = `d_prev(fog)`. Score = −`FYDM(d)`. HOLD(252).
- **Variants:** (a) fog change [base]; (b) level `IND(fog)`; (c) Loughran and McDonald's proxy: `d_prev(log n_words_doc)` [expected strongest: they argue size is the better measure]; (d) mean sentence length only.
- **Predictions:** negative; small; expect (c) to overlap FT19 and FT20; doubt it if fog changes are parsing noise (sentence splitting on abbreviations).
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C: a standard measure with a weak return record.

#### FT91 · `mda_quant_density` — a discussion with fewer numbers
- **Thesis:** A discussion that quantifies its explanations ("volume added $12 million, price $4 million") can be checked. One that drops the figures while keeping the words has become less precise for a reason.
- **Origin:** new; related to Lundholm, Rogo and Zhang, "Restoring the tower of Babel" (TAR 2014) (from memory), who use numbers in text as a quality measure.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `S.text` of 10-K `7` and 10-Q `I-2` prose, now and baseline.
- **Construction:** q = numeric tokens in prose paragraphs / prose tokens. d = `d_prev(q)` or `d_ya(q)`. Score = `FYDM(d)`. HOLD(252) / HOLD(63).
- **Variants:** (a) change [base]; (b) level `IND(q)` averaged over 3 years [expected strongest as a slow quality signal]; (c) `RESULTS` subsection only; (d) dollar amounts and percentages only.
- **Predictions:** positive for more quantification; small; doubt it if q is mechanically tied to the number of segments.
- **Closest known factor / old idea:** FT84 is the release version.
- **Priority:** C.

#### FT92 · `disclosure_quality_composite` — specific, quantified, readable, forward-looking
- **Thesis:** Firms that disclose precisely are easier to value and tend to be better run; the quality of disclosure is a persistent trait that may work like other quality characteristics.
- **Origin:** new composite.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** latest 10-K sections `1A`, `7` and the last 4 `EX-99`.
- **Construction:** Mean of the `IND`-adjusted cross-sectional ranks of: (1) MD&A numeric density (FT91 q); (2) risk-factor specificity (FT62 spec); (3) share of forward-looking sentences with a numeric token in the release narrative (FT66 (c)), mean of 4 releases; (4) minus fog (FT90); (5) minus `RATE(L_VAGUE)` in MD&A; (6) minus non-GAAP share (FT75 s), mean of 4 releases. At least 4 components. HOLD(252).
- **Variants:** (a) all six [base]; (b) without (6); (c) 3-year average [expected strongest: a trait, not news]; (d) change in the composite.
- **Predictions:** positive; overlaps with profitability and low volatility; doubt it if nothing remains after neutralisation.
- **Closest known factor / old idea:** quality.
- **Priority:** C: mainly useful as a conditioner (see CN6).

#### FT93 · `complex_filing_drift` — the 10-K's own reaction continues when the 10-K is long
- **Thesis:** Investors take longer to digest a long, complex annual report, so the initial reaction to it is incomplete and continues. For short reports the reaction is complete. The old unconditional test of 10-K drift found nothing; the conditional one may.
- **Origin:** You and Zhang, "Financial reporting complexity and investor underreaction to 10-K information" (RAST 2009) (checked: drift over the 12 months after filing, stronger for longer 10-Ks).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ST.n_words_doc` for the 10-K; `AR_EVT` of the 10-K; trailing volatility. Only 10-Ks with no earnings release known within ±2 sessions.
- **Construction:** c = percentile of `n_words_doc` among 10-Ks known in the trailing 252 sessions, in [0, 1]. m = `AR_EVT` / (daily volatility × √2), clipped to ±3. Score = m × c, entered at `known + 1`. HOLD(63).
- **Variants:** (a) as above [base]; (b) top complexity tercile only; (c) complexity = 1 − similarity to last year (FT1) in place of length [expected strongest: new and long]; (d) HOLD(126); (e) 10-Qs as well.
- **Predictions:** positive; zero for short filings; doubt it if the unconditional version is as good (then length adds nothing) or if both are zero as in the old library.
- **Closest known factor / old idea:** `dx_tenk_filing_drift` (0.01 best).
- **Priority:** C: published, but the nearest old idea was flat.

## F. Fast and event-timed uses of text

#### FT94 · `filing_move_x_text_change` — fade a filing-day move when the filing says nothing new
- **Thesis:** A price move on the day a 10-K or 10-Q arrives is information if the document changed and noise if it is a copy of the last one. So the move should continue after a rewritten filing and reverse after an unchanged one. The old library's best ideas were reversal masked by whether there was news; this is the same mask built from text.
- **Origin:** new; mask logic from the old `dx_rev_material_mask` family.
- **Type · horizon:** reversal · days
- **Inputs:** the filing's similarity to its baseline (FT1 composite for 10-Ks, FT7 cosine for 10-Qs); `AR_EVT`; trailing volatility. Only filings with no earnings release known within ±1 session.
- **Construction:** s = percentile of similarity among filings of the same form type known in the trailing 252 sessions. m = `AR_EVT` / (daily volatility × √2), clipped to ±3. Score = −m if s > 2/3 (unchanged: fade); +m if s < 1/3 (rewritten: follow); 0 otherwise. Entered at `known + 1`. HOLD(5).
- **Variants:** (a) as above [base]; (b) fade leg only [expected strongest: reversal is the stronger base effect at this horizon]; (c) follow leg only; (d) continuous: −m × (2s − 1); (e) HOLD(3) and HOLD(10).
- **Predictions:** positive; the fade leg should beat plain 5-day reversal on the same names; doubt it if the two legs have the same sign of return (then text does not separate news from noise).
- **Closest known factor / old idea:** short-term reversal; `dx_rev_material_mask` (2.41, with news and model scores). Text as the materiality mask. The signal's direction comes from price, conditioned by text; if the owner prefers, it can be moved to the cross-source round.
- **Priority:** B: borrows the old library's strongest pattern.

#### FT95 · `tenq_news_beyond_release` — what the 10-Q says that the release did not
- **Thesis:** The 10-Q arrives days or weeks after the release and is assumed to contain nothing new. Paragraphs in its MD&A that appear neither in last year's 10-Q nor in this quarter's release are new information that arrived with little attention; their tone gives the direction.
- **Origin:** new.
- **Type · horizon:** event · days
- **Inputs:** `S.text` of the 10-Q `I-2` (or 10-K `7`), its `YA`, and the `EX-99` of the same quarter (latest release known within 60 calendar days before the filing). Only filings whose `known` is at least 2 sessions after the release's `known`.
- **Construction:** P = prose paragraphs of the MD&A that are new against `YA` (C6, match < 0.4) and also have match < 0.4 against every prose paragraph of the release. x = (positive − negative LM words in P) / (prose words in the MD&A). Score = RANK(x) among such filings known in the last 5 sessions. Entered at `known`. HOLD(5).
- **Variants:** (a) as above [base]; (b) negative words only: −(negative words in P) / prose words [expected strongest]; (c) unsigned: −(words in P) / prose words; (d) adding FT13's risk-factor update flag as −0.5; (e) HOLD(10) and HOLD(21).
- **Predictions:** positive for (a), negative news dominating; stronger the longer the gap to the release and for firms with few analysts (not observable here; expect the lower half); doubt it if P is mostly routine liquidity and accounting-policy text that releases never contain (then restrict P to the `OVERVIEW` and `RESULTS` subsections).
- **Closest known factor / old idea:** `dx_ea_concurrent_filing` (earnings cluster) used whether the filing came with the release; this uses what it added.
- **Priority:** B: a fast event defined by content, in a filing the market treats as stale.

#### FT96 · `pre_earnings_text_warning` — carry the 10-Q's warnings into the next earnings date
- **Thesis:** Lazy Prices found that the return to text changes accrues when the information is later revealed, especially at earnings; Feldman and co-authors found tone-change drift running up to the next announcement; Filzen found risk-factor updates precede negative earnings shocks. So the bad-text signal from the latest filing should pay most in the days before and at the next release, and holding it only then saves turnover and risk.
- **Origin:** new timing; mechanisms from Cohen, Malloy and Nguyen (2020), Feldman et al. (2010), Filzen (2015) (all checked).
- **Type · horizon:** event · weeks
- **Inputs:** (1) The firm's past release dates from the filing index (8-K item 2.02, `veyra.sec.filings.announcements()`), used only to project the next date. (2) From the latest 10-Q or 10-K known at least 10 sessions earlier: FT13 upd, FT17 x, FT19 g, FT25 d, FT41 change, FT40 event.
- **Construction:** Expected date E = the `known` of the release for the same fiscal quarter a year earlier (the firm's release 4 back) + 364 calendar days, rolled to a session. Window = sessions E − 10 to the earlier of E + 1 and the session a new item 2.02 8-K becomes known (inclusive). warn = mean of ranks of: upd × (1 − habit), −x, g, d, change in `RATE(L_LIQ)`, investigation event; each as defined in its thesis, sign set so that high = bad. Score = −warn inside the window; no position outside.
- **Variants:** (a) window E − 10 to the release [base]; (b) exit at E − 1 (run-up only, no announcement risk); (c) E − 5 to release + 2 [expected strongest: centred on the news]; (d) warn = FT13 only; (e) warn from the latest 10-K only, used at all four of the following releases.
- **Predictions:** negative for high warn; per-day return several times that of the same signal held continuously; stronger in the lower half; doubt it if the continuous-hold versions earn the same per day (then timing adds nothing).
- **Closest known factor / old idea:** `dx_rev_pending_mask` (pending events as a mask); earnings-announcement premium (earnings cluster). Exact earnings dates belong to the earnings cluster; here the date is only projected from the firm's own filing history.
- **Priority:** A: concentrates slow text signals where the literature says they pay.

---

## Conditioners

*Variables that may not predict returns alone but should change how strongly other signals work. Each is a daily value per stock, built with the conventions above and usable from the `known` of the filing it comes from. No sign is predicted.*

#### CN1 · `text_staleness` — sessions since the firm last said anything
- **What:** Sessions since the latest of the firm's 10-K, 10-Q or earnings release became known (0 to about 65).
- **Inputs:** `known` of each document in `F`.
- **Construction:** age = today − latest `known`, in sessions; also as a fraction of the firm's usual gap between releases.
- **Should strengthen / weaken:** Price reversal should be stronger when age is high (moves without firm news); text and earnings drift signals should decay with age; momentum may be cleaner late in the quarter.

#### CN2 · `boilerplate_stickiness` — a firm whose filings barely change
- **What:** Mean `cos_prev` of 10-K `1A` and `7` over the last 3 years, and the share of this year's prose paragraphs that are **kept** (C6).
- **Inputs:** `F.cos_prev`; `S.text`.
- **Construction:** mean of `FYDM(cos_prev)` over 3 years; kept-share from C6.
- **Should strengthen / weaken:** A low-information disclosure environment: slower diffusion, so momentum, post-earnings drift and analyst-revision signals should be stronger; text-change signals (FT1, FT10) are rarer but should be stronger when they fire.

#### CN3 · `uncertainty_level` — how hedged the firm's language is
- **What:** (`lm_uncertainty` + `lm_weak_modal`) / words in MD&A and risk factors, industry-adjusted.
- **Inputs:** `F`, latest 10-K and 10-Q.
- **Construction:** `IND` of the share; mean of the last 4 filings.
- **Should strengthen / weaken:** Hard-to-value firms: stronger drift after earnings and analyst changes, stronger overreaction and reversal after news-free moves, weaker value signals.

#### CN4 · `filing_complexity` — the size of the document
- **What:** log `n_words_doc` of the latest 10-K, residualised on log market cap and industry.
- **Inputs:** `ST.n_words_doc`; market cap at `known`.
- **Construction:** cross-sectional residual among 10-Ks of the trailing 252 sessions.
- **Should strengthen / weaken:** Underreaction to anything in the filings (FT1-FT20, FT93) and to earnings; fundamentals-based signals may work more slowly.

#### CN5 · `readability` — sentence length
- **What:** Mean sentence length and the fog proxy of FT90 for the latest MD&A.
- **Inputs:** `S.text`.
- **Construction:** `IND` of the level.
- **Should strengthen / weaken:** As CN4; also weakens dictionary tone signals (long legal sentences dilute them).

#### CN6 · `disclosure_precision` — numbers and specifics per word
- **What:** The composite of FT92, or its parts: numeric density of MD&A and release narrative; risk-factor specificity.
- **Inputs:** `S.text`.
- **Construction:** as FT92, 3-year average.
- **Should strengthen / weaken:** Precise disclosers are priced faster: weaker drift, weaker text-change effects; tone signals more reliable because the words are tied to facts.

#### CN7 · `release_richness` — how much the earnings release contains
- **What:** Narrative tokens, table lines and number of quotes in the firm's releases, own 8-release average.
- **Inputs:** `S.text` of `EX-99`.
- **Construction:** `IND` of each; a first principal component as a single index.
- **Should strengthen / weaken:** Thin releases leave more for the 10-Q to reveal (FT95 stronger) and for the earnings surprise to drift; rich ones make the release day the main information event.

#### CN8 · `guides_flag` — the firm gives a numeric outlook
- **What:** Share of the last 4 releases with a numeric outlook (`guidance_flags` in `dx/fn_text.py`).
- **Inputs:** `S.text` of `EX-99`.
- **Construction:** mean of `guided` over 4 releases; ≥ 0.75 = guider.
- **Should strengthen / weaken:** For guiders the earnings surprise is smaller and guidance words (FT71, FT73) carry the news; for non-guiders tone and demand language (FT28, FT51) should matter more, and analyst signals may be noisier.

#### CN9 · `tenq_redundancy` — how much of the 10-Q repeats the release
- **What:** Share of 10-Q MD&A prose paragraphs with match ≥ 0.4 against the same quarter's release or last year's 10-Q.
- **Inputs:** `S.text`; pairing as FT30.
- **Construction:** 4-quarter average per firm.
- **Should strengthen / weaken:** Low redundancy makes the 10-Q day an information event: filing-day signals (FT94, FT95) stronger, post-release reversal signals should wait for the filing.

#### CN10 · `market_risk_exposure_words` — what Item 7A talks about
- **What:** `RATE(L_RATE)`, `RATE(L_FX)`, `RATE(L_COMMOD)` in 10-K `7A` (and `1A`), and whether 7A states a sensitivity (`a (hypothetical )?(10|100)[^.]{0,40}(percent|%|basis points?)[^.]{0,120}\$`).
- **Inputs:** `S.text` of 10-K `7A`, `1A`.
- **Construction:** `IND` of each rate; a 0/1 sensitivity flag.
- **Should strengthen / weaken:** Scales a stock's response to rate, currency and commodity moves in the macro cluster's signals; firms with a stated sensitivity and hedging language should respond less.

#### CN11 · `risk_factor_load` — how much risk the firm lists
- **What:** `n_headings` and words of 10-K `1A`, and `1A` words as a share of the document (FT61).
- **Inputs:** `F`, `ST`.
- **Construction:** `IND` of each.
- **Should strengthen / weaken:** Riskier, more complex firms: stronger momentum and drift, larger reactions to events; a proxy for litigation risk, under which bad news tends to be released earlier.

#### CN12 · `document_disagreement` — release and filing tell different stories
- **What:** |own-z of release tone − own-z of MD&A tone| for the same quarter (FT30's parts, unsigned).
- **Inputs:** `F.tone` / `S.text`.
- **Construction:** absolute gap, 4-quarter average and latest.
- **Should strengthen / weaken:** Weakens single-document tone signals (FT23, FT28); may strengthen reversal after the release (the first reading was incomplete).

#### CN13 · `litigious_level` — a firm that writes like its lawyers
- **What:** `lm_litigious` / words in MD&A and risk factors, industry-adjusted.
- **Inputs:** `F`.
- **Construction:** `IND`, mean of 2 years.
- **Should strengthen / weaken:** Firms under litigation risk disclose bad news earlier: weaker negative drift, smaller surprise on bad events; tone dictionaries less reliable (legal words count as negative).

#### CN14 · `forward_looking_share` — how much the firm talks about the future
- **What:** Forward-looking sentences / all sentences in MD&A and the release narrative (FT66's q).
- **Inputs:** `S.text`.
- **Construction:** `IND`, 4-quarter mean.
- **Should strengthen / weaken:** A richer information environment: weaker post-earnings drift and analyst-revision drift; forward-looking tone (FT65) is measurable only where this is high.

#### CN15 · `nongaap_reliance` — adjusted measures dominate the release
- **What:** FT75's s, 4-release mean.
- **Inputs:** `S.text` of `EX-99`.
- **Construction:** `IND`.
- **Should strengthen / weaken:** Where high, GAAP-based fundamentals signals (profitability, accruals, earnings surprise on reported figures) are noisier and consensus is formed on adjusted figures; value signals on reported earnings weaken.

#### CN16 · `tone_volatility` — an erratic communicator
- **What:** Standard deviation of release-narrative tone over the last 8 releases.
- **Inputs:** `S.text` of `EX-99`.
- **Construction:** raw and `IND`.
- **Should strengthen / weaken:** Scales every own-history tone signal (a given surprise means less for an erratic firm; `OWNZ` already does this, so use the level to down-weight); may mark firms where the market discounts management's words, so text drift is weaker.

---

## Cross-source ideas

*These need a source outside this cluster's card. One line each, for the cross-source agent.*

1. **Text surprise × earnings surprise** (earnings): FT28 / FT51 / FT71 against SUE and revenue surprise. Agreement (both up) should drift most; a beat with a downbeat release should fade. The proper test of whether text adds to the numbers.
2. **Tone unexplained by fundamentals** (fundamentals): the Huang-Teoh-Zhang residual of tone on profitability, growth, size and accruals, tested both ways (FT27 uses only price).
3. **Tone change × accruals** (fundamentals): Feldman et al. report that tone change adds to accruals and surprises; the triple sort.
4. **Text change × insider selling** (insider): a rewritten 10-K (FT1-FT3) preceded by officer sales in the prior 63 sessions; an unchanged one with insider buying.
5. **Text change × short interest** (short selling): rising short interest into a filing with new risk text; or new risk text with *no* rise in shorts (not yet noticed).
6. **Text signals × analyst coverage** (analyst): all drift theses should be stronger with thin coverage; and tone change that analysts' revisions did not follow.
7. **Need-for-capital words × cash runway × shelf on file** (fundamentals, events): FT44 with quarters of cash from the statements and a live S-3: a full predictor of the next offering.
8. **Item 7A exposure words × macro moves** (macro): CN10 as a firm-level sensitivity to rate, currency and commodity shocks; trade the exposed firms after the shock.
9. **Liquidity-distress words × leverage and coverage** (fundamentals): FT41 / FT43 where the ratios are still fine (words lead) against where they are already bad (priced).
10. **Non-GAAP language × the size of the GAAP gap** (fundamentals, earnings estimates): FT75 with the actual difference between adjusted and reported earnings.
11. **Guidance words × analyst revisions** (analyst, earnings): FT71 raises that analysts' estimates did not follow within 5 sessions.
12. **Investigation words × news** (news): first mentions (FT40) with no news story in the prior 63 sessions (unreported) against already-reported ones (FT39's case).
13. **Inventory and receivables words × the balance sheet** (fundamentals): FT52 / FT53 where inventory or receivables days have not yet risen.
14. **Impairment talk × goodwill and market-to-book** (fundamentals): FT45 where goodwill is large and market value has fallen below book.
15. **Topic words spreading through an industry** (company links): a firm's suppliers, customers or rivals adopting demand-softness, pricing-pressure or shortage language (FT50, FT51, FT54) before the firm itself reports.
16. **Release tone × news tone on the day** (news): the firm's own tone against the press's tone about the release.
17. **Text materiality as a reversal mask** (price): FT94's mask applied to the price cluster's short-term reversal on all filing days, and CN1 on all days.
18. **Text-predicted earnings-date behaviour** (earnings): FT96 with true expected dates and the earnings cluster's pre-announcement signals.
19. **Learned word weights on 8-K and news text** (news; 8-K text when available): FT88's method on other documents.
20. **Stated capital-spending plans × actual investment** (fundamentals): FT70's planned-versus-actual ratio against the investment factor.

## For the other filings agent (FL-E)

*Ideas met along the way whose signal is the event or its timing, not the text.*

- **Gap between the release and the 10-Q / 10-K**, against the firm's own habit, and whether the periodic report is filed with the release or weeks later. FT30, FT95 and CN9 use the gap only to pair documents.
- **Time of day and day of week of the periodic report**, crossed with whether the text changed a lot: a heavily rewritten 10-K accepted on a Friday evening or on a peak filing day. The text measure is FT1 / FT7; the timing is FL-E's.
- **Lead of text warnings over event filings:** does FT44 (need for capital) rise before `offering` and `shelf_registration` events, FT45 (impairment talk) before `8k_2.06`, FT46 before `8k_2.05`, FT48 before `8k_5.02`, FT57 before merger events? If so the event-based ideas can be conditioned on "was it flagged in text beforehand".
- **Number of EX-99 exhibits on an item 2.02 8-K** (a supplement or presentation alongside the release) and item 7.01 filed the same day: a count from the filing index, as a measure of how much the firm discloses at earnings.
- **A 10-K whose MD&A moves between the main document and EX-13**, or a section that turns into a cross-reference: a structural event, not text news, but it may mark a change of filer status or of counsel.
- **NT 10-K / NT 10-Q notices followed by a heavily rewritten report** (the reason for lateness shows up as text change): an events idea that could borrow FT1 as a modifier.

## Open questions and data we lack

**Possible errors or gaps in the card and brief**

1. **Selection in the lower half (important).** The card says text was "built for the top 1,000" and covers about 42% of security-months at ranks 1,001-2,000. The fetch list (`veyra.sec.text.targets`) is every 10-K, 10-Q and earnings 8-K since 2004 of every CIK in the security map, over the whole history, and that map was built for the securities of the earlier top-1,000 universe. So a rank-1,500 stock has text today because it was, or later became, a top-1,000 name. For a stock whose membership came later, having text at all is information from the future. Until the extension is finished, text theses should be judged on ranks 1-1,000, and lower-half results labelled as selected. No thesis here uses "has text" as a signal.
2. **The 8-K `period` field.** The card lists `period` for all forms. In the code it is EDGAR's `reportDate`, which for an 8-K is the event date, not the fiscal quarter. Year-ago matching for releases therefore uses `known` (C4). A fiscal-period key on releases (from the paired 10-Q / 10-K) would make pairing exact.
3. **Only the first EX-99 is parsed.** The card describes `EX-99` as "the earnings press release"; the code keeps one exhibit per 8-K (EX-99.1 preferred). Where the release is EX-99.2, or a slide deck is EX-99.1, the text is something else. A check of the share of `EX-99` rows that look like a release (dateline present) would help; FT82 and C8 depend on it.
4. **No table structure in the text.** Lines are kept but cells are not marked (tabs are collapsed), so tables are detected by number density (C5). A per-line flag for "table row" and "emphasised" from the parser would make C5, C8, FT64 and FT86 much more reliable. Emphasis is computed at parse time for risk-factor counts and then dropped.
5. **Risk-factor captions are counted, not stored.** `n_headings` relies on emphasised lines. Storing the caption strings would allow exact added / removed risk factors (FT2-FT6) in place of paragraph matching. The count is also exposed to formatting changes; FT2 drops implausible jumps.
6. **Comparison base for 10-Qs.** As the card says, `cos_prev` for a 10-Q is against the previous quarter. For a first-quarter 10-Q that is the third quarter of the year before. Several old ideas used it; FT7 and FT23 rebuild the year-ago base.
7. **Lazy Prices and risk factors.** The brief's first seed says the effect may sit in risk factors. The published abstract emphasises MD&A, and language about litigation and the executive team; the risk-factor emphasis is in the working paper. FT1 therefore pools sections and FT40 / FT48 target the two named subjects.

**Known breaks to handle in testing**

- Risk factors exist only from fiscal 2005. In November 2020 the SEC changed the risk-factor rule (headings, a summary if the section is long), which moved counts and structure for fiscal 2020 10-Ks, on top of pandemic additions. In 2021 the MD&A rule changed (the contractual-obligations table was dropped; critical estimates were codified). New revenue, lease and credit-loss standards changed wording in 2018, 2019 and 2020. `FYDM` and `IND` are there for this; results should be shown with and without fiscal 2020.
- Mild look-ahead in the Loughran-McDonald lists. The master file records when each word was added, so a point-in-time count is possible (C11) and should be a standard variant of every tone thesis.
- The release often reaches the wire before EDGAR. `known` is therefore conservative, and the reaction can precede it (C9). A wire timestamp for the release (the earnings cluster may have one) would allow same-day entry.
- A 15:30 price on the `known` day would let post-reaction variants enter one session earlier.

**Data that would make this source more useful**

- **Item 8 notes and Item 9A** (controls) of the 10-K, and **Part II Item 2** of the 10-Q. Contingencies, going-concern notes, segment notes and control weaknesses are in parts we do not cut; FT20 and FT47 work around this.
- **Earnings-call transcripts.** Much of the tone literature (tone dispersion, deception, vagueness, analyst questions) is on calls; several theses here (FT31, FT33, FT87) are adaptations to written text and would be stronger on calls.
- **8-K body text for non-earnings items**, and the deferred language-model scores, for the same word-list and learned-weight methods (FT40, FT57, FT88).
- **Comment-letter (CORRESP / UPLOAD) release dates.** With a true public date, a comment letter about revenue recognition or non-GAAP measures would be a natural companion to FT55 and FT75.
- **A paragraph-level table** (filing, section, paragraph number, hash of the masked text, word count, table flag). Almost every new construction here (C6) needs it; building it once makes the whole catalogue cheap.
- **Text for the lower half**, built from point-in-time membership, which is where the brief expects inattention effects to be largest.

---

## Appendix: the first pass, and what the second pass did

First pass: 140 theses. 96 are the full theses above.

**Merged into another thesis as a variant (28):**

| First-pass idea | Now in |
|---|---|
| Risk-factor additions that copy peers versus novel ones (paragraph level) | FT59 (d) |
| Cosine-versus-Jaccard gap as "few but new words" | FT11 (b) |
| 10-Q MD&A length growth against a year ago | FT19 |
| Shrinking sections as withheld disclosure | FT19 (d) |
| Risk-factor count level | FT61 (b) |
| Risk-factor words as a share of the document | FT61 (c) |
| Uncertainty resolution after a high level | FT25 (d) |
| Negation-adjusted tone | FT28 (d) |
| Term-weighted (inverse document frequency) tone | FT28 (e) |
| Level of negative words in the 10-K | FT27 (c) |
| Vague and hedging words | FT26 |
| "We believe" intensity | FT26 (in `L_VAGUE`) |
| Change in broad litigious-word share | FT40 (e) |
| Item 3 going from "None" to a real section | FT39 (b) |
| Head-count reduction language | FT46 (in `L_RESTR`) |
| Size of the non-GAAP reconciliation | FT75 (c) |
| An unusually terse release | FT83 (d) |
| "Long-term" deflection language | FT79 (e) |
| Guidance withdrawn or suspended | FT71 (in DOWN) |
| Tone of the MD&A overview only | FT23 (d) |
| Release similarity to the year-ago release | FT85 |
| Blaming currency | FT67 (variant with `L_FX`) |
| Dividend or buyback suspension language | FT69 (b) |
| Learned word weights on 10-K changes | FT88 (d) |
| Negative content of the 10-Q beyond the release, as a tone gap | FT30 (c) |
| Constraining-language change among unlevered firms | FT37 (d) |
| 10-K text signal switched on at the next fiscal-quarter releases | FT96 (e) |
| Soft-information catch-up in the first days after a release | FT29 (b) |

**Removed (16):**

| First-pass idea | Reason |
|---|---|
| Firms that stop guiding | Exact repeat of `dx_guidance_stop` |
| Employee growth read from Item 1 | Exact repeat of `dx_emp_growth_text`, nothing new to add |
| Whole-document 10-K similarity | Plain known version; replaced by section and paragraph measures |
| Comment-letter text and topics | Public date unknown (card caveat) and text not parsed |
| Word lists on non-earnings 8-K text | Text not available this round |
| Tone and vagueness of earnings calls | No transcripts |
| Control-weakness and auditor language from Item 9A; contingency notes | Sections not parsed |
| A section going missing as a signal | A parsing outcome, not news (card caveat) |
| MD&A moving to or from EX-13 | Structural; passed to FL-E |
| Item 7A appearing or disappearing | Driven by filer-status exemptions, not by the firm's risk |
| Text change timed by filing hour or weekday | FL-E's focus; passed on |
| Topic lists for themes that became prominent late in the sample | Hindsight in the choice of topic; FT59 does this without choosing |
| Redaction markers in exhibits | Exhibits not parsed |
| Convergence of a firm's text toward named peers | Company-links cluster |
| Wording about losing a major customer | Company-links cluster (`major_customers`) |
| Typing new risk factors with a language model | Language-model features not available this round |
