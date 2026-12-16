# Alpha ideas: alternative data (AL)

*Ideation agent AL, 2026-12-16. Written before any data was seen, with no knowledge from 2024 on. First pass: 177 ideas. Second pass: 116 theses and 24 conditioners survive; the 61 removed or merged are listed at the end.*

## Counts of surviving theses

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum and drift | 0 | 6 | 14 | 14 | 34 |
| Reversal and overreaction | 3 | 1 | 2 | 2 | 8 |
| Event-driven | 2 | 8 | 21 | 7 | 38 |
| Relative value and pairs | 3 | 8 | 1 | 4 | 16 |
| Risk premia and quality | 0 | 0 | 0 | 20 | 20 |
| **Total** | **8** | **23** | **38** | **47** | **116** |

By source: FDA drugs 13, FDA devices 8, recalls 7, adverse events 3, clinical trials 15, patents 23, federal contracts 14, lobbying 11, Congress 9, Wikipedia 11, within-cluster combinations 2.

Conditioners (24) are listed separately after the theses. Priorities: 8 A, 52 B, 56 C.

## Shared definitions

Every thesis refers to these. An implementer should build them once.

**D0. Row convention.** The score in row *t* is traded at the close of session *t*. It may use any record whose `known` ≤ *t* and daily bars through *t*−1. KPSS values need `xi_known` ≤ *t*. Wikipedia views use `known_lag2` ≤ *t*. Never use an event's economic date as its known date. Nothing dated 2024 or later is read.

**D1. Company level.** A company is the set of securities sharing the universe's company key (`cik`); matched rows with `n_lines` > 1 are one event. Everything is computed per company. The score goes to the company's line with the highest `dv63`; its other lines are missing.

**D2. Prices.**
- `ar[t]` = `ret[t]` minus the equal-weighted mean `ret[t]` of universe members in the same `sic2` (at least 8 names; else all members).
- `σ63[t]` = standard deviation of `ar` over *t*−63 … *t*−1. `dv63[t]` = mean dollar volume over the same sessions. `mcap[t]` = point-in-time market cap at the close of *t*−1.
- `avol[t]` = log(dollar volume[*t*] / `dv63[t]`).
- For an event with known session *k*: because sources carry no time of day, the event may have become public during session *k*−1 or after its close. `REACT` = `ar[k−1] + ar[k]`, `RZ` = `REACT` / (√2·`σ63[k−1]`); both are usable from row *k*+1. `PRE(n)` = sum of `ar` over *k*−1−*n* … *k*−2. Exceptions: DoD announcements (17:00 release) and lobbying and congressional filings (evening or undated) use `REACT` = `ar[k]`; patent grants (public at 00:01 on the grant date *g*) use `REACT3` = `ar[g] + ar[g+1] + ar[g+2]`, usable from row *g*+3.

**D3. Eligible sets.** Most sources cover part of the universe. Each thesis names an eligible set `E`; names outside it are missing (no position). All are point in time (rows with `known` ≤ *t*):
- `E_drug`: at least one mapped row in `approvals` or one lead-sponsor `registered` trial, known in the trailing 5 years.
- `E_dev`: at least one mapped 510(k) or PMA decision known in the trailing 5 years.
- `E_fda`: `E_drug` ∪ `E_dev` ∪ companies with a mapped recall known in the trailing 5 years.
- `E_pat`: at least 5 patents (`weekly.patents`) known in the trailing 3 years.
- `E_gov`: at least $5M of mapped obligations known in the trailing 3 years, or a mapped DoD announcement in that window. *Short history: 2012-2021.*
- `E_lob`: at least one mapped lobbying filing known in the trailing 2 years.
- `E_wiki`: securities with views on at least 200 of the trailing 365 days. **Former top-1,000 names only.**
- `E_all`: the whole universe (congressional trades; filings from 2014).

**D4. From an event to a daily score.** A value *x* is placed at a start row *s*.
- `HOLD(x, s, H)`: the score is *x* in rows *s* … *s*+*H*−1. `DECAY(x, s, H)`: *x*·(1 − (*t*−*s*)/*H*) in the same rows.
- Several live events of one company add up, unless the thesis says the newest replaces the older.
- **Names in `E` with no live event have score 0 and stay in the cross-section** (they are the control group; this is what makes a one-sided event tradable after neutralisation). Names outside `E` are missing.
- On days with fewer than 3 live events or fewer than 30 names in `E`, the score is 0 for all. Report the daily number of live names with each result.
- A construction that uses `REACT` starts at *s* = *k*+1; one that doesn't starts at *s* = *k*.

**D5. Slow signals.** `SLOW(x, E, f)`: *x* is recomputed on the first session of each week (*f* = W) or month (*f* = M) from records known by then, for every company in `E`, turned into a percentile rank within `E` minus 0.5, and carried daily until the next recomputation. Fewer than 30 names in `E`: 0 for all.

**D6. Helpers.**
- `SURGE(c, λ)` = (*c* − *λ*) / √(*λ* + 1), a Poisson-style surprise for counts: *c* is the count in a recent window of length *a*, *λ* = (count in the base window of length *b* that ends where the recent one starts) × *a*/*b*.
- `own_z(x; n, m)` = (*x* − mean of the company's previous *n* values) / max(their std, a floor given in the thesis), needing at least *m* values.
- `pct_E(x)` = percentile rank within `E` that day, minus 0.5. `ihs` = inverse hyperbolic sine. All ratios to `mcap` are winsorised at the 1st and 99th percentile of `E`.

**D7. Name-match strictness.** Alias tables were written in 2026. Every thesis's best variant should be re-run once with strict matches only (`map_method` / `match_how` = `exact`; for patents also drop `kpss_permno`). This is not repeated under each thesis's variants. A thesis that works only with aliases is doubtful.

**D8. Patents.**
- Company-week series from `weekly`: `n` = `patents_frac`, `cl` = `claims`, `cr` = `cites_received` (known on the grant date), `xi` = `xi_nominal` (from `xi_known`). `N_w`, `CL_w`, `CR_w`, `XI_w` are sums over the trailing *w* weeks.
- `STOCK[t]` = sum of `n` over the trailing 10 years.
- **Technology vector** `TV_i[t]`: from `firm_cpc` rows known by *t* with `patent_date` in the trailing 5 years; class = `cpc_subclass`; each patent contributes `share` split equally over its distinct subclasses; `source = at_issue` for grants from 2013, `current` before (mild taxonomy hindsight in 2012-2017 windows); normalised to sum 1. Rebuilt monthly.
- `TECHSIM(i, j)` = cosine of `TV_i` and `TV_j`, for companies in `E_pat`. **Technology peers** of *i*: the 30 companies with the highest `TECHSIM` (at least 0.15), weights proportional to `TECHSIM`. `TECHPEER(x)_i` = weighted mean of *x* over them.
- **Citation links** from `firm_citation_links` (`self_cite` false, known in the trailing 5 years): `UP(i)` = companies *i* cites, weights ∝ `cites`; `DOWN(i)` = companies citing *i*, weights ∝ `cites`.
- Never use `cites_total` (counts through 2024).

**D9. Trials.**
- `REG` = `events` rows with `event = registered`, `role = lead`, `study_type` interventional. Their `known` is exact. Phase buckets: early (`EARLY_PHASE1`, `PHASE1`), mid (`PHASE2`), late (`PHASE3`, which includes Phase 2/3), post (`PHASE4`), `NA` (device and behavioural).
- Fields safe to use with a registration: `phase`, `conditions`, lead sponsor (today's version, rarely edited; mild hindsight). **Never** use with a registration: `enrollment`, `status`, `why_stopped`, `primary_completion_date`, collaborators (all today's version and informative about the future).
- Condition key: each element of `conditions`, lower-cased, punctuation and extra spaces removed; drop "healthy", "healthy volunteers". `CV_i[t]` = the company's vector over condition keys from its `REG` rows of the trailing 5 years (each trial split equally over its conditions; late-phase trials count double), normalised. `CONDSIM(i, j)` = cosine. **Condition peers**: the 20 companies with the highest `CONDSIM` (at least 0.10), weights ∝ `CONDSIM`.
- `STOP` = lead rows with `event` in terminated, withdrawn, suspended. Their date is an upper bound. `timely` = 0 ≤ `known` − `primary_completion_date` ≤ 180 days (terminated, suspended) or `known` − registration `known` ≤ 365 days (withdrawn). **Selection warning:** a timely date means the record was not edited afterwards, which is known only in 2026 and is more likely for sponsors that later disappeared or never posted results. Any negative drift after timely stops is partly this selection. Report timely and all stops side by side.

**D10. Government.** *Short history: all contract theses run on 2012-2021.*
- DoD row value: `A` = `amount_share` (the company's share of the face value). New award = `modification` false.
- USAspending: `OBL(i, window; t)` = sum of `obligation` over mapped actions with `action_date` in the window and `known` ≤ *t*. Values are current, not as first published (mild hindsight).
- **Government profile** `GV_i[t]`: vector of the trailing-3-year known obligations over (`awarding_sub_agency_name` × first two characters of `product_or_service_code`), normalised. `GOVSIM` = cosine; **government peers**: top 20 with `GOVSIM` ≥ 0.15.
- Lobbying spend `LQ(i, q; t)`: per registrant-client report (`senate_id`, `report_year`, `quarter`) keep the latest filing with `known` ≤ *t*. If the company has a `self_filer` report for *q*, spend = its `amount` (it already includes fees paid to outside firms); else spend = sum of outside registrants' `amount`. (`lobbying.quarterly()` sums both and double-counts; don't use its `amount` as is.) `OUT` = the outside part. A quarter is first used on the session after the 20th day following quarter end, and updated as late filings and amendments become known.

**D11. Congress.** *Private research only; no rows are reproduced here.* `CT` = `congress_trades` rows with a `security_id`, `asset_type` common stock, `type` purchase or sale (full or partial). `dir` = +1 purchase, −1 sale. `amt` = geometric mean of `amount_low` and `amount_high` (`amount_low`·2 if the top is missing). `k` = `known`. Drop repeats of the same member, security, `transaction_date`, `type` and range (amendments), keeping the earliest `k`. Members are identified by `bioguide` through `congress_member_link`.

**D12. Wikipedia.** **Former top-1,000 names only**; every Wikipedia thesis is restricted to `E_wiki`.
- `v[d]` = `views` on calendar day *d* (variant: `views_desktop`), usable from `known_lag2`. `lv` = log(1 + *v*).
- `base[d]` = median of `lv` over days *d*−56 … *d*−8 of the same kind (weekday or weekend), at least 20 days. `A[d]` = `lv[d]` − `base[d]`. `AX[d]` = `A[d]` − the median of `A[d]` across `E_wiki` (removes bot bursts and site-wide shifts).
- Windows restart when `page_id` changes and at 2015-05-01 (definition break), so there is no signal for 8 weeks after either. Missing days are skipped, not zero.
- `ATT_n[t]` = mean of `AX` over the last *n* calendar days usable at *t*. `ATTZ_n` = `ATT_n` / max(1.4826·MAD of the company's daily `AX` over the trailing 180 days, 0.10)·√*n*.
- `ATTRES_n`: the residual of `ATTZ_n` in a daily cross-sectional regression within `E_wiki` on (i) the sum of |`ar`|/`σ63` and (ii) the mean `avol` over the sessions inside the same *n* days. This is attention not explained by price moves or trading.

---

## A. FDA: drug approvals, rejections and generics

Eligible set `E_drug` unless stated. `MAT` = `approvals` rows with `material` true and `status = AP`. A company's *first* material approval = no earlier `MAT` row for it since 2002. Caveat for the whole section: `sponsor_current` means an approval can be credited to a later acquirer of the drug; the D7 strict run matters here.

#### AL1 · `fda_decision_reaction_drift` — the reaction to an FDA decision continues
- **Thesis:** An approval or rejection changes a drug company's value by an amount that takes analysts weeks to settle (label details, launch timing, pricing). The first two-day move is an under-reaction to the decision's sign.
- **Origin:** adapted from the post-announcement-drift literature; Sharma & Lacey (2004) on approval and rejection reactions (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `MAT` rows and mapped `crls` rows (`known` = session after the action or letter date; CRL disclosure is assumed); `ar`, `σ63`.
- **Construction:** for each event, `x` = clip(`RZ`, ±4) if |`RZ`| ≥ 1, else 0. `DECAY(x, k+1, 20)`. Two events of one company inside 5 sessions: keep the larger |`RZ`|.
- **Variants:** (a) `DECAY` 20; (b) `HOLD` 10; (c) `DECAY` 40; (d) approvals only; (e) CRLs plus the next approval of the same `application_numbers` (the overhang clearing). Expect (a).
- **Predictions:** positive (returns continue in the direction of the reaction). Stronger in ranks 1,001-2,000 and for companies with at most 3 earlier material approvals. Doubt it if large reactions reverse within 5 sessions.
- **Closest known factor / old idea:** post-earnings drift; old `dx_fda_approval_drift` (0.25) took every approval as good news. This signs the event by the market's own reaction and adds rejections.
- **Priority:** A. Fixes the old idea's main weakness, an unsigned event.

#### AL2 · `fda_first_approval_transition` — a first approval is the top for a development-stage company
- **Thesis:** A company's first approval turns a story stock into a launch stock. Event-driven holders sell, a financing often follows, and early sales usually trail the hopes that built up before the decision.
- **Origin:** new (practitioner lore, "sell the news").
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `MAT` rows; the company's approval history since 2002; `mcap`.
- **Construction:** `x` = −1 for a first material approval of a company whose `mcap` rank is below the `E_drug` median, else 0. `HOLD(x, k+1, 63)`.
- **Variants:** (a) first approval; (b) first or second; (c) scaled by `PRE(60)`/`σ63` when positive (the bigger the run-up, the more negative); (d) `HOLD` 126. Expect (c).
- **Predictions:** negative. Stronger after a large run-up and in ranks 1,001-2,000. Doubt it if first approvals drift up as later ones do.
- **Closest known factor / old idea:** old `dx_fda_approval_drift` with the opposite sign for one subset; long-run underperformance after equity issues.
- **Priority:** B. Clear mechanism; about 10-25 events a year.

#### AL3 · `fda_approval_runup_reversal` — approvals that were bought in advance
- **Thesis:** When a stock has run up into its decision date, the approval is already in the price and the holders who came for the event leave. The same approval after a flat or falling stock is a surprise.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `MAT` rows; `ar`, `σ63`.
- **Construction:** `U` = `PRE(20)` / (√20·`σ63[k−1]`). `x` = −clip(`U`, ±3). `HOLD(x, k+1, 15)`.
- **Variants:** run-up window 10 / 20 / 40 sessions; `U` + `RZ` (run-up including the reaction); original approvals only. Expect 20 sessions, original approvals.
- **Predictions:** negative loading on the run-up: high run-up falls, low run-up rises. Stronger for small companies. Doubt it if AL1 absorbs it (the effect is only the reaction).
- **Closest known factor / old idea:** short-term reversal, conditioned on a dated catalyst having passed.
- **Priority:** B.

#### AL4 · `fda_novel_priority_approval` — novel drugs under priority review
- **Thesis:** A new molecular entity approved under priority review addresses an unmet need: uptake and pricing are better than for a standard-review drug, and forecasts catch up over the first quarters.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `MAT` rows with `submission_type = ORIG`; `submission_class` (TYPE 1), `review_priority`, `application_type`; `mcap`.
- **Construction:** `q` = 1 + [TYPE 1 or BLA] + [`review_priority` = PRIORITY]. `x` = `q` / (1 + number of the company's original approvals in the trailing 5 years). `HOLD(x, k, 63)`.
- **Variants:** (a) as above; (b) `q` only; (c) priority NMEs only (0/1); (d) `HOLD` 126. Expect (a).
- **Predictions:** positive. Stronger for mid-sized companies, for which one drug matters. Doubt it if standard-review approvals do as well.
- **Closest known factor / old idea:** old `dx_fda_approval_drift`; this ranks approvals by novelty and by importance to the company.
- **Priority:** B.

#### AL5 · `fda_label_expansion_flow` — steady efficacy supplements
- **Thesis:** Each efficacy supplement widens an approved drug's market at low risk. Companies that keep winning them compound revenue in a way that draws less notice than new-drug approvals.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `approvals` rows with `submission_class = EFFICACY`, `status = AP`; the company's count of distinct NDA/BLA `application_number`s with any approval known by *t*.
- **Construction:** `x` = (efficacy supplements known in the trailing 24 months) / √(1 + number of distinct NDA/BLAs held). `SLOW(x, E, M)` with `E` = companies in `E_drug` holding at least 3 NDA/BLAs.
- **Variants:** window 12 / 24 / 36 months; `SURGE` of the trailing 12 months against the previous 36; priority-review supplements only. Expect 24 months.
- **Predictions:** positive. Stronger among large and mid caps. Doubt it if the sign flips between 12 and 36 months.
- **Closest known factor / old idea:** quality. No old idea.
- **Priority:** B.

#### AL6 · `fda_approval_cadence` — approvals against the company's own cadence
- **Thesis:** R&D productivity shows up as approvals arriving faster or slower than the company's own past rate. Investors anchor on the long-run rate and update slowly.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `MAT` rows with `submission_type = ORIG`.
- **Construction:** `x` = `SURGE`(original approvals in the trailing 24 months, rate from the 72 months before). `SLOW(x, E, M)`, `E` = companies with at least 2 original approvals in the trailing 8 years.
- **Variants:** recent window 12 / 24 / 36 months; each approval weighted by `q` of AL4; share of priority-review approvals in the trailing 5 years instead of the count. Expect 24 months, weighted.
- **Predictions:** positive; the low end (a drought) is the stronger leg. Doubt it if it is only a size effect within `E`.
- **Closest known factor / old idea:** none in the old library; investment and profitability factors are the nearest.
- **Priority:** B.

#### AL7 · `fda_anda_flow` — a generic maker's approval flow
- **Thesis:** A generic manufacturer's revenue growth is its flow of ANDA approvals. Approvals are posted without a press release, so a rise against the company's own rate reaches estimates late.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `approvals` rows with `application_type = ANDA`, `submission_type = ORIG`, `status = AP`; `known` = Drugs@FDA posting rule.
- **Construction:** `x` = `SURGE`(ANDA approvals known in the trailing 6 months, rate from the 24 months before). `SLOW(x, E, M)`, `E` = companies with at least 6 ANDA approvals in the trailing 3 years.
- **Variants:** 3 / 6 / 12 months; count per `mcap`; only approvals for which fewer than 4 other ANDA holders exist for the same `active_ingredients` (see AL11). Expect 6 months.
- **Predictions:** positive. Doubt it if it reverses in 2016-2019, when generic price deflation dominated the group.
- **Closest known factor / old idea:** old `dx_device_clearance_flow` is the device analogue. `E` is small (10-25 companies).
- **Priority:** C. Thin cross-section.

#### AL8 · `fda_first_generic_winner` — the first generic for a molecule
- **Thesis:** The first approved generic of a drug earns most of that product's lifetime generic profit, often with 180 days of exclusivity. The approval is posted quietly.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** ANDA rows with `status = AP`; `active_ingredients` (sorted, joined as a key) over all sponsors, mapped or not.
- **Construction:** an ANDA approval is *first* if no ANDA with the same ingredient key had `status = AP` and an `action_date` more than 30 days earlier. `x` = 1 / (1 + the company's ANDA approvals in the trailing 12 months). `HOLD(x, k, 63)`, `E` as in AL7.
- **Variants:** first only; first or within 30 days of the first; unweighted; `HOLD` 126. Expect the weighted first-wave version.
- **Predictions:** positive. Doubt it if later-wave approvals do as well.
- **Closest known factor / old idea:** old `dx_generic_entry_anda` looked at the brand side; this is the entrant.
- **Priority:** C.

#### AL9 · `fda_brand_cliff_relief` — the brand owner after generics arrive
- **Thesis:** Loss of exclusivity is dated years ahead and over-discounted. When the first generic is finally approved the uncertainty ends, and the brand owner recovers.
- **Origin:** new; it reverses the old idea, whose short-the-brand variants had a negative median.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** first-wave ANDA approvals (AL8) and the NDA holder of the same ingredient key (`application_type = NDA`, mapped company; current holder, so hindsight in who is credited).
- **Construction:** for each first-wave generic approval, find mapped NDA holders with the same ingredient key and an original approval at least 5 years earlier. `x` = +1 / (number of distinct ingredient keys in the holder's NDAs)^0.5. `HOLD(x, k, 42)`.
- **Variants:** `HOLD` 21 / 42 / 84; only holders whose `PRE(120)` is negative; unweighted. Expect the negative-run-up subset.
- **Predictions:** positive. Stronger for holders with few products. Doubt it if the sign is negative in both sub-periods (then the old short thesis was right and merely noisy).
- **Closest known factor / old idea:** old `dx_generic_entry_anda` (0.04 best, −0.22 median) with the opposite sign.
- **Priority:** C.

#### AL10 · `fda_tentative_anda_queue` — generics queueing against a brand
- **Thesis:** A tentative approval means a generic is ready and waits only for a patent or exclusivity to lapse. A growing queue against a company's drugs dates and sizes the coming revenue loss before it is in the numbers.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** ANDA rows with `status = TA` (assumed present; the source lists tentative approvals) and the NDA holders as in AL9.
- **Construction:** for each mapped NDA holder, `Q` = number of distinct ANDA sponsors with a tentative approval known in the trailing 24 months against any of its ingredient keys, with no full approval yet. `x` = −`Q` / √(number of the holder's ingredient keys). `SLOW(x, E, M)`, `E` = mapped NDA holders with at least 2 NDAs.
- **Variants:** 12 / 24 / 36 months; count of ingredient keys under attack instead of sponsors; change in `Q` over 12 months. Expect the 12-month change.
- **Predictions:** negative. Doubt it if AL9's relief already shows before entry.
- **Closest known factor / old idea:** old `dx_generic_entry_anda` used full approvals; this is the earlier warning.
- **Priority:** C.

#### AL11 · `fda_generic_crowding` — crowded or uncrowded generic approvals
- **Thesis:** A generic approval is worth much with two competitors and little with ten. The mix of a manufacturer's recent approvals tells its future margins.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** ANDA `AP` rows for all sponsors; ingredient key.
- **Construction:** for each of the company's ANDA approvals known in the trailing 18 months, `c` = number of other sponsors with an approved ANDA for the same key at that date. `x` = mean of 1 / (1 + `c`). `SLOW(x, E, M)`, `E` as in AL7.
- **Variants:** 12 / 18 / 36 months; share with `c` ≤ 3; sum instead of mean. Expect the mean over 18 months.
- **Predictions:** positive. Doubt it if the sum (plain volume) does better.
- **Closest known factor / old idea:** profitability. No old idea.
- **Priority:** C.

#### AL12 · `fda_safety_supplement_flow` — unannounced safety supplements
- **Thesis:** Labeling and risk-programme supplements are posted without announcement. A burst across a company's drugs usually means new safety language, which precedes lower use and litigation.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `approvals` rows with `submission_type = SUPPL` and `submission_class` LABELING or REMS (exact class labels to be read from the table); `known` by the posting rule.
- **Construction:** `x` = −`SURGE`(such supplements known in the trailing 3 months, rate from the 24 months before), set to 0 when below 1. `SLOW(x, E, M)`, `E` = companies with at least 3 NDA/BLAs.
- **Variants:** (a) labeling and REMS; (b) REMS only; (c) supplements hitting at least 3 distinct applications in 30 days (a class-wide label change); (d) manufacturing (CMC) supplements with a positive sign, as a capacity signal. Expect (c).
- **Predictions:** negative for (a)-(c). Doubt it if labeling supplements turn out to be routine noise with no sign.
- **Closest known factor / old idea:** none.
- **Priority:** C. The class codes are coarse.

#### AL13 · `fda_rival_approval_spillover` — an approval for a rival in the same disease
- **Thesis:** An approval in a disease area takes future patients from companies still running late-stage trials there, and analysts adjust the laggards' forecasts slowly.
- **Origin:** adapted from Krieger (2021), "Trials and Terminations" (checked): competitors learn from each other's project outcomes; here the outcome is an approval and the response is the rival's price.
- **Type · horizon:** relative value · weeks
- **Inputs:** `MAT` original approvals; `studies.interventions` and `conditions` to link the approved drug to diseases; `REG` rows of other companies.
- **Construction:** for an approval, take its `active_ingredients` and `brand_names`; find the sponsor's own trials whose `interventions` contain one of them (case-insensitive) and that were registered before the approval; their condition keys are the drug's diseases. Rivals = other companies in `E_drug` with a late-phase `REG` row in one of those condition keys in the trailing 4 years. `x` = −1 / (number of the rival's distinct condition keys in that window)^0.5. `HOLD(x, k, 20)`.
- **Variants:** `HOLD` 10 / 20 / 40; rivals with mid-phase trials too; priority-review approvals only; sign flipped for rivals whose own trial uses the same intervention name (validation). Expect priority approvals, 20 sessions.
- **Predictions:** negative for rivals. Stronger for rivals with a narrow pipeline. Doubt it if rivals rise (the approval validates the whole field).
- **Closest known factor / old idea:** industry lead-lag. No old idea.
- **Priority:** C. The text link is rough.

## B. FDA: devices

Eligible set `E_dev`. Traditional clearances = `device_510k` rows with `clearance_type` Traditional (Special and Abbreviated 510(k)s are mostly small modifications).

#### AL14 · `dev_clearance_surge` — clearances against the company's own rate
- **Thesis:** New clearances are next year's product launches. They are posted in a weekly FDA list, not announced, so a faster pace reaches forecasts late.
- **Origin:** new construction of old `dx_device_clearance_flow`.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** traditional clearances; `known` = decision date + 7 days.
- **Construction:** `x` = `SURGE`(traditional clearances known in the trailing 6 months, rate from the 30 months before). `SLOW(x, E, M)`, `E` = companies with at least 4 clearances in the trailing 3 years.
- **Variants:** 3 / 6 / 12 months; all clearance types; counted by distinct `product_code`. Expect 6 months, traditional.
- **Predictions:** positive. Stronger for small and mid caps. Doubt it if "all types" beats traditional (then it measures company size or tinkering).
- **Closest known factor / old idea:** old `dx_device_clearance_flow` (0.38). This uses a count surprise and drops minor modifications.
- **Priority:** B.

#### AL15 · `dev_new_product_code` — a clearance in a product code new to the company
- **Thesis:** A first clearance in a product code means the company enters a market it didn't serve. That adds revenue; one more clearance in an old code mostly replaces it.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `device_510k` and `device_pma` rows with `product_code`; the company's code history since 2002.
- **Construction:** an event is a clearance or original PMA whose `product_code` the company has never had before, for companies with at least 5 earlier decisions. `x` = 1 / √(number of the company's distinct codes). `HOLD(x, k, 63)`.
- **Variants:** new `product_code`; new `advisory_committee` (a new medical specialty: rarer, larger); `HOLD` 126; unweighted. Expect new code, weighted.
- **Predictions:** positive. Stronger for focused companies. Doubt it if entry into a new specialty is negative (diversification away from the core).
- **Closest known factor / old idea:** old `dx_device_clearance_flow` counted all clearances alike.
- **Priority:** B.

#### AL16 · `dev_review_time` — how long the FDA takes with the company's submissions
- **Thesis:** Clean submissions clear fast. Review times that lengthen against the company's own past and against the product code's norm point to quality-system or evidence problems, which delay launches.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `date_received`, `decision_date`, `product_code` of 510(k) rows; both dates are known at `known`.
- **Construction:** `d` = `decision_date` − `date_received`. `r` = log(`d`) − log(median `d` of all applicants' clearances in the same `advisory_committee` known in the trailing 3 years). `x` = −(mean `r` over the company's clearances known in the trailing 12 months − mean `r` over the 36 months before). `SLOW(x, E, M)`, at least 3 clearances in each window.
- **Variants:** change (above); level (−mean `r`, trailing 24 months); traditional only; share of clearances taking more than 180 days. Expect the change.
- **Predictions:** positive for faster reviews. Doubt it if the level works and the change doesn't (then it is product mix).
- **Closest known factor / old idea:** quality. No old idea.
- **Priority:** B. A field nobody uses.

#### AL17 · `dev_pma_original_drift` — an original premarket approval
- **Thesis:** An original PMA is the device equivalent of a new-drug approval and is rare. Adoption is slow and sales forecasts are raised over the following quarters.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `device_pma` rows with `original` true (`known` = the session after the decision); `expedited`.
- **Construction:** `x` = (1 + [`expedited`]) / (1 + the company's original PMAs in the trailing 5 years) + 0.5·clip(`RZ`, ±3). `HOLD(x, k+1, 63)`.
- **Variants:** without the reaction term (start at *k*); reaction term only; `HOLD` 21 / 126. Expect the full version.
- **Predictions:** positive. Stronger in ranks 1,001-2,000. Doubt it if the reaction term carries everything (then it is AL1 for devices).
- **Closest known factor / old idea:** old `dx_fda_approval_drift` covered drugs only.
- **Priority:** B. About 40 mapped companies a year.

#### AL18 · `dev_pma_supplement_mix` — product-improving PMA supplements
- **Thesis:** Panel-track and 180-day supplements change a device's design or indications; 30-day notices change a factory. A rise in the first kind is a product cycle that the market sees only when sales arrive.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `device_pma` rows with `original` false; `supplement_type`, `supplement_reason`; `known` = decision + 7 days.
- **Construction:** product supplements = `supplement_type` containing "Panel Track" or "180" (exact labels to be read from the table). `x` = `SURGE`(product supplements known in the trailing 6 months, rate from the 30 months before). `SLOW(x, E, M)`, `E` = companies with at least 10 PMA supplements in the trailing 3 years.
- **Variants:** product supplements; supplements whose `supplement_reason` mentions indications or labeling expansion; manufacturing-site changes (`supplement_reason` with "location"), expected neutral or negative; 12-month window. Expect product supplements, 6 months.
- **Predictions:** positive. Doubt it if manufacturing notices predict as well (then it is activity, not products).
- **Closest known factor / old idea:** old `dx_device_clearance_flow` ignored PMA supplements.
- **Priority:** C.

#### AL19 · `dev_competitor_entry` — new entrants in the company's product codes
- **Thesis:** Each clearance granted to another applicant in a company's core product codes is a new competitor or an upgraded rival. Entry is visible in the weekly list long before market shares move.
- **Origin:** new.
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** all 510(k) rows (mapped or not) by `product_code` and `applicant`; the company's own code weights.
- **Construction:** `w_c` = the company's share of its clearances in code *c* over the trailing 5 years. `e_c` = `SURGE`(clearances in *c* to other applicants known in the trailing 12 months, rate from the 36 months before). `x` = −Σ `w_c`·`e_c`. `SLOW(x, E, M)`.
- **Variants:** all other applicants; applicants new to the code only; 6-month window; codes where the company holds more than 20% of trailing clearances. Expect new applicants only.
- **Predictions:** negative for the incumbent. Doubt it if the sign is positive (entry marks a growing market).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### AL20 · `dev_clearance_drought` — an unusually long gap since the last clearance
- **Thesis:** A company that cleared products at a steady pace and then stops has an ageing portfolio or trouble with the FDA. A count surprise handles this poorly at low rates; the waiting time measures it directly.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** traditional clearances and their `known` dates.
- **Construction:** `g` = days since the company's last clearance became known; `m` = its mean gap over the previous 12 clearances (at least 6). `x` = −max(0, `g`/`m` − 2), capped at −5. Carried daily for companies in `E_dev`; 0 otherwise.
- **Variants:** threshold 1.5 / 2 / 3 mean gaps; all clearance types; exit when a new clearance is known. Expect threshold 2.
- **Predictions:** negative. Doubt it if droughts precede acquisitions of the company (positive returns).
- **Closest known factor / old idea:** the low end of old `dx_device_clearance_flow`.
- **Priority:** C.

#### AL21 · `dev_denovo_novelty` — a De Novo grant
- **Thesis:** A De Novo grant creates a new device class with the company as its only member until followers clear against it. That is a head start the weekly list doesn't advertise.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `device_510k` rows with `decision_code` for De Novo (DENG) or `clearance_type` De Novo; `known` = decision + 7 days.
- **Construction:** `x` = 1 per event. `HOLD(x, k, 63)`.
- **Variants:** `HOLD` 21 / 63 / 126; plus `expedited` PMAs; weighted by 1/√(company's distinct codes). Expect 63.
- **Predictions:** positive. Doubt it if there are fewer than about 5 mapped events a year (then fold into AL15).
- **Closest known factor / old idea:** AL15; this is the rarer, stronger case.
- **Priority:** C. Few events.

## C. FDA: recalls

Eligible set `E_fda`. Recalls start 2012-06. A recall *event* is one `event_id` (it can hold many product rows); its class is the most serious `classification` among its rows; its `known` is the earliest among its rows. `gap` = `report_date` − `recall_initiation_date` in days: the company's own notice usually comes first, so a long gap means old news.

#### AL22 · `rec_severe_event` — a serious, wide recall
- **Thesis:** A Class I or nationwide recall brings lost sales, remediation cost and litigation that unfold over months. The enforcement report is the first standard, classified record of it.
- **Origin:** Jarrell & Peltzman (1985) on recall losses; Thirumalai & Sinha (2011) on device recalls (both from memory). Timing and severity weights are new.
- **Type · horizon:** event · weeks
- **Inputs:** `recalls`: `classification`, `distribution_pattern`, `voluntary_mandated`, `recall_initiation_date`, `report_date`, `kind`.
- **Construction:** `sev` = 3 for Class I, 1 for Class II, 0 for Class III; +1 if `distribution_pattern` contains "nationwide" or "worldwide" or names more than 20 states; +1 if `voluntary_mandated` is not voluntary. `x` = −`sev` / log(`mcap` in $M), for events with `sev` ≥ 2. `HOLD(x, k, 20)`.
- **Variants:** (a) as above; (b) Class I only; (c) only `gap` ≤ 30 days (fresh); (d) only `gap` > 60 days with the sign flipped (old news, over-discounted); (e) `HOLD` 40. Expect (c).
- **Predictions:** negative for fresh events. Stronger for small companies and for drugs and devices than food. Doubt it if fresh and stale events behave alike.
- **Closest known factor / old idea:** old `dx_recall_cluster` (0.78) counted repeats over months; this is the single severe event over weeks.
- **Priority:** B.

#### AL23 · `rec_event_surge` — recall events against the company's own rate
- **Thesis:** Repeated recalls reveal a quality system that is failing. Investors treat each recall as isolated, so the pattern is priced late.
- **Origin:** new construction of old `dx_recall_cluster`, without financial statements.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** recall events by company, with class.
- **Construction:** weighted count `c` = Σ (3 Class I, 1 Class II, 0.25 Class III) over events known in the trailing 6 months; `λ` from the 24 months before (history shorter than 12 months: use the median rate of `E_fda` companies with recalls). `x` = −`SURGE`(`c`, `λ`), 0 when `c` = 0. `SLOW(x, E_fda, M)`.
- **Variants:** 3 / 6 / 12 months; unweighted events; distinct product rows instead of events; device events only. Expect 6 months, weighted.
- **Predictions:** negative. Stronger for mid and small caps. Doubt it if product rows beat events (then it measures catalogue size).
- **Closest known factor / old idea:** old `dx_recall_cluster`. This scales by the company's own recall history, not by sales, and counts events, not rows.
- **Priority:** A. The old result was among the strongest of the cluster and this needs no other source.

#### AL24 · `rec_quality_system_reason` — recalls caused by how things are made
- **Thesis:** A recall for sterility, contamination or failed specifications points to the plant and predicts warning letters, supply gaps and blocked approvals. A recall for a labeling error is a one-off.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `reason_for_recall` (text), `kind`, `classification`.
- **Construction:** an event is *systemic* if its reason matches any of: "cgmp", "gmp deviation", "steril", "contaminat", "particulate", "out of specification", "failed", "impurit", "stability", "microbial", "software" (devices). It is *benign* if it matches only "label", "mislabel", "packag", "undeclared" (food). `x` = −(systemic events − 0.5·benign events) known in the trailing 12 months, divided by √(1 + all events in the 36 months before). `SLOW(x, E_fda, M)`.
- **Variants:** systemic only; drug recalls of ANDA holders only (a plant problem also stalls their approvals); 6 / 12 / 24 months. Expect systemic only, 12 months.
- **Predictions:** negative. Doubt it if benign recalls are as bad as systemic ones.
- **Closest known factor / old idea:** old `dx_recall_cluster` ignored the reason text.
- **Priority:** B.

#### AL25 · `rec_competitor_gain` — a rival's serious recall
- **Thesis:** When a device is pulled, hospitals switch to the nearest substitute. The beneficiary is not mentioned in the recall and its gain shows only in later sales.
- **Origin:** new.
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** device recall events (`kind` = device) of mapped companies; `device_510k` / `device_pma` `product_code` histories to define who competes with whom (recalls carry no product code).
- **Construction:** `DV_i` = the company's vector over `product_code` from its device decisions of the trailing 5 years. `DEVSIM` = cosine. For each device event with `sev` ≥ 3 (AL22) at company *j*, each other company *i* in `E_dev` with `DEVSIM(i, j)` ≥ 0.2 gets `x` = `DEVSIM(i, j)`. `HOLD(x, k, 63)`.
- **Variants:** `sev` ≥ 2 / 3; `HOLD` 21 / 63 / 126; only when the recalling company is larger than the peer. Expect `sev` ≥ 3, 63 sessions.
- **Predictions:** positive for the peer. Doubt it if peers fall with the recalling company (the category is tainted).
- **Closest known factor / old idea:** none; the brief lists competitor spillover as untouched.
- **Priority:** B.

#### AL26 · `rec_clean_streak` — a quality problem that stopped
- **Thesis:** After a run of recalls the stock carries a quality discount. A full year without a new event says the remediation worked, and the discount closes slowly because nobody announces the absence of recalls.
- **Origin:** new.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** recall events by company.
- **Construction:** `x` = +1 for a company with at least 4 events (or 1 Class I) known in months −36 … −12 and none in the trailing 12 months, scaled by its earlier count/4 (cap 3). Else 0. `SLOW(x, E_fda, M)`.
- **Variants:** quiet period 9 / 12 / 18 months; device companies only; require `PRE(250)` < 0 at the time the streak completes. Expect 12 months.
- **Predictions:** positive. Doubt it if these companies simply sell fewer products.
- **Closest known factor / old idea:** the mirror image of old `dx_recall_cluster`.
- **Priority:** C.

#### AL27 · `rec_food_class1` — a Class I food recall
- **Thesis:** A pathogen or allergen recall hits a food brand's sales for a quarter or two and can spread to more products. Food stocks are held for stability, so holders react late.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `recalls` with `kind` = food; `classification`, `reason_for_recall`, `product_quantity`.
- **Construction:** events with Class I and a reason matching "listeria", "salmonella", "e. coli", "botulin" or "foreign" (foreign material). `x` = −1; −2 if a second such event of the same company is known within 60 days. `HOLD(x, k, 20)`. `E` = companies with a mapped food recall in the trailing 5 years, or `sic2` = 20.
- **Variants:** pathogens only; all Class I food; `gap` ≤ 21 days; `HOLD` 40. Expect pathogens, fresh.
- **Predictions:** negative. Doubt it if the stock has already fallen and rebounds (then use the stale-news reversal of AL22 (d)).
- **Closest known factor / old idea:** none.
- **Priority:** C. Few mapped events.

#### AL28 · `rec_termination_resolution` — a recall closed by the FDA
- **Thesis:** The FDA terminates a recall when the product is recovered and the cause fixed. For a serious recall this removes an overhang, and nobody reports it.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `termination_date`, `classification`. **Timing is uncertain:** the table holds the record's current status, and we don't know when the termination was posted. Proposed safe lag: usable from the session after `termination_date` + 30 days.
- **Construction:** events with `sev` ≥ 3 (AL22) and a `termination_date`. `x` = +1. `HOLD(x, s, 63)` with *s* = the lagged date.
- **Variants:** lag 30 / 60 days; all Class I and II; only terminations within 18 months of initiation (fast fixes). Expect 30 days, fast fixes.
- **Predictions:** positive. Doubt it if the result depends on the lag (a sign of a timing leak).
- **Closest known factor / old idea:** none.
- **Priority:** C. Dating needs checking against archived enforcement reports.

## D. FDA: adverse-event reports

**Coverage is thin:** about 11-22 mapped companies a year, all large drug makers. Eligible set `E_faers` = companies with mapped brands in at least 6 of the last 8 known quarters. Scores are ranks among these few names (the 30-name minimum of D5 is waived; use at least 8); expect noisy results. `R(b, q)` = `reports` of brand *b* in quarter *q* (`subset` = all), `S(b, q)` the same for `subset` = serious, `T(q)` = `quarter_total`. A quarter is known 120 days after its end. Brands map to the current sponsor (hindsight in who is credited).

#### AL29 · `faers_volume_share_growth` — report volume as a usage gauge
- **Thesis:** The number of reports naming a drug rises with the number of patients on it. A company whose brands gain share of all reports is gaining prescriptions.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `faers_quarterly` (`subset` = all), `known`.
- **Construction:** `sh(q)` = Σ over the company's brands of `R(b, q)` / `T(q)`. `x` = log(`sh` of the last 2 known quarters) − log(`sh` of the same 2 quarters a year earlier). `SLOW(x, E_faers, M)`.
- **Variants:** 2 / 4 quarters; non-serious reports only (`R` − `S`), which follow volume more closely than harm; brands at least 3 years old only (no launch effects). Expect 2 quarters, non-serious.
- **Predictions:** positive. Doubt it if the sign is negative (then reports measure harm, and AL30 is the only FAERS idea).
- **Closest known factor / old idea:** revenue momentum. The brief lists adverse events as untouched.
- **Priority:** C. Tiny cross-section and a 4-month lag.

#### AL30 · `faers_serious_mix` — a rising share of serious reports
- **Thesis:** When the serious share of a drug's reports climbs against its own history, a safety problem is forming. Label warnings, lower use and lawsuits follow over quarters.
- **Origin:** new; the pharmacovigilance practice of disproportionality, applied to the company's stock.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `faers_quarterly`, both subsets.
- **Construction:** per brand, `m(q)` = `S`/`R` (at least 50 reports). `z_b` = `own_z`(`m`; 8, 6; floor 0.02) on the latest known quarter. `x` = −Σ_b `w_b`·`z_b`, `w_b` = brand's share of the company's reports over the last 4 known quarters. `SLOW(x, E_faers, M)`.
- **Variants:** weighted mean (above); the worst brand's `z_b` among brands with `w_b` ≥ 0.15; serious count growth relative to `T(q)` growth; 2-quarter average. Expect the worst major brand.
- **Predictions:** negative for a rising serious share. Doubt it if AL29's volume effect swamps it.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL31 · `faers_launch_curve` — a new drug's reports against the usual launch path
- **Thesis:** In a drug's first two years, reports track uptake. A launch running above the usual path of earlier launches is beating expectations before prescription data reach the consensus.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `faers_quarterly` by brand; the brand's first quarter with reports; `approvals` to date the launch.
- **Construction:** a *launch brand* has its first reports within the last 8 known quarters and an original approval within 12 months before them. `age` = quarters since first reports. `u` = log(`R(b, q)`/`T(q)`) − median of the same quantity at the same `age` over all brands in the table (mapped or not) launched in the previous 8 years. `x` = Σ `u` over the company's launch brands, divided by √(number of the company's brands). `SLOW(x, E_faers, M)`; companies without a launch brand get 0.
- **Variants:** level `u`; change in `u` over 2 quarters; priority-review launches only. Expect the change.
- **Predictions:** positive. Doubt it if a high path means a safety problem (check against AL30 for the same brand).
- **Closest known factor / old idea:** none.
- **Priority:** C. Needs enough brands in the table to build the reference path.

## E. Clinical trials

Eligible set `E_drug`. See D9 for what may be used when. All counts use lead-sponsor rows.

#### AL32 · `trial_ph3_start` — a new Phase 3 programme
- **Thesis:** Registering a Phase 3 trial commits hundreds of millions on the strength of Phase 2 data the company has seen in full. Registrations are rarely announced with the same weight as results, so the confidence they reveal is under-weighted.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `REG` rows with late phase; `known` exact.
- **Construction:** `x` = 1 / (1 + number of the company's late-phase `REG` rows in the trailing 3 years). `HOLD(x, k, 63)`. Several registrations within 10 sessions count once (one programme often has two or three pivotal trials).
- **Variants:** weighted (above); unweighted; only a condition key new to the company's late-phase history; `HOLD` 21 / 126. Expect weighted.
- **Predictions:** positive. Stronger for mid and small caps. Doubt it if the return comes entirely in the 20 sessions before registration (the decision was already announced).
- **Closest known factor / old idea:** none; the old library used only terminations.
- **Priority:** A. Exact dates, hundreds of events a year, untouched.

#### AL33 · `trial_phase_progression` — a programme that moves up a phase
- **Thesis:** A later-phase trial in a disease where the company ran the earlier phase means the earlier trial succeeded by the company's own judgement, sometimes before its results are published.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `REG` rows; condition keys; phase buckets.
- **Construction:** a progression is a mid-phase `REG` whose condition key matches an early-phase `REG` of the same company registered 6-60 months earlier, or a late-phase `REG` matching a mid-phase one likewise. `x` = 1 (early→mid) or 2 (mid→late), divided by √(1 + the company's `REG` rows in the trailing 3 years). `HOLD(x, k, 63)`.
- **Variants:** mid→late only; both; the reverse signal: −1 when a mid-phase trial registered 48-60 months ago has had no later-phase follow-up and no results posted (a silent drop), held 126 sessions; `HOLD` 126. Expect mid→late.
- **Predictions:** positive; the silent-drop variant negative. Doubt it if AL32 does as well without the matching step.
- **Closest known factor / old idea:** AL32; this requires evidence of an internal go decision.
- **Priority:** B.

#### AL34 · `trial_registration_surge` — trial starts against the company's own rate
- **Thesis:** A company starts more trials when its science is working and its funding is secure, and fewer when either fails. The count is public, free and ignored.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `REG` rows.
- **Construction:** `x` = `SURGE`(`REG` rows known in the trailing 6 months, rate from the 30 months before). `SLOW(x, E, M)`, `E` = companies with at least 6 `REG` rows in the trailing 3 years.
- **Variants:** all phases; mid and late only; early only (a leading indicator of the pipeline two years out); Phase 4 only (a marketing push behind a launched drug); 12-month window. Expect mid and late.
- **Predictions:** positive; the low end (a company that stops starting trials) is the stronger leg. Doubt it if high starts predict negative returns among small caps (cash burn).
- **Closest known factor / old idea:** investment factor (opposite sign expected: here investment follows good news).
- **Priority:** B.

#### AL35 · `trial_late_stage_mix_shift` — a pipeline that is maturing
- **Thesis:** As a pipeline's weight moves from early to late phase, cash flows come nearer and risk falls. The shift is gradual and has no announcement date.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `REG` rows by phase bucket.
- **Construction:** `L(window)` = (late + 0.5·mid) / (early + mid + late) among `REG` rows of the window. `x` = `L`(trailing 24 months) − `L`(the 36 months before), at least 4 rows in each. `SLOW(x, E, M)`.
- **Variants:** change (above); level; windows 12 / 36; excluding Phase 4 and `NA`. Expect the change.
- **Predictions:** positive. Doubt it if the level works and the change doesn't (large-company effect).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL36 · `trial_stop_timely` — a trial stopped, dated when we can date it
- **Thesis:** Stopping a mid- or late-stage trial is bad news that companies often bury in a registry update. Where the price didn't move, the news hasn't been read.
- **Origin:** new construction of old `dx_trial_quiet_termination`, with price in place of news to define "quiet".
- **Type · horizon:** event · weeks
- **Inputs:** `STOP` rows, `timely` only (D9 selection warning); `phase`; `ar`, `σ63`.
- **Construction:** for timely stops with phase mid or late: `quiet` = 1 if the sum of `ar` from the session after `primary_completion_date` to *k*−1 is above −1.5·`σ63`·√(sessions in that span). `x` = −`quiet`·(2 if late, 1 if mid) / √(1 + the company's `REG` rows in the trailing 3 years). `HOLD(x, k, 30)`.
- **Variants:** quiet only; all timely stops; terminated, withdrawn and suspended separately; `HOLD` 10 / 60; all stops whatever the staleness (expected to be useless: a check on the dating). Expect quiet, late-phase, terminated.
- **Predictions:** negative. Stronger for small pipelines. Doubt it, and suspect the selection, if stale stops "work" as well or if the effect is concentrated in companies that later left the universe.
- **Closest known factor / old idea:** old `dx_trial_quiet_termination` (0.43) needed news and LLM scores.
- **Priority:** B. Sound story, fragile dating.

#### AL37 · `trial_stop_reason` — why the trial was stopped
- **Thesis:** "Lack of efficacy" and "safety" damage the asset. "Business decision" and "funding" at a small company signal a cash problem. "Slow enrolment" is neutral. The registry's free text separates these and no feed carries it.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `studies.why_stopped` joined to timely `STOP` rows. The text is today's version; it is normally entered with the stop, so the hindsight is small but not zero.
- **Construction:** classify by keywords. *Science*: "efficacy", "futility", "safety", "adverse", "toxicity", "dsmb", "interim analysis", "risk/benefit". *Money*: "business", "strategic", "funding", "financial", "sponsor decision", "portfolio", "priorit". *Neutral*: "enrol", "accrual", "recruit", "covid", "pandemic", "supply". `x` = −2 (science), −1 (money, company below the `E_drug` median `mcap`), 0 otherwise; no reason given = −0.5. `HOLD(x, k, 63)`.
- **Variants:** science only; money only, small companies; late-phase only; `HOLD` 21 / 126. Expect science, late-phase.
- **Predictions:** negative for science and money, none for neutral. Doubt it if neutral reasons are as negative (then the reason text adds nothing to AL36).
- **Closest known factor / old idea:** old `dx_trial_quiet_termination`; this reads the stated reason.
- **Priority:** B.

#### AL38 · `trial_results_post_speed` — how soon results are posted
- **Thesis:** The law gives a year to post results. Companies post good pivotal results early, alongside their regulatory filing, and leave poor ones to the deadline or beyond.
- **Origin:** new; reporting-delay literature on bad news (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `results_posted` events (exact `known`); `primary_completion_date`, which is actual and fixed once results exist; `phase`.
- **Construction:** `lag` = results posting date − `primary_completion_date` in days, for lead trials of phase mid or late. `x` = +1 if `lag` ≤ 240, −1 if `lag` ≥ 450, else 0, divided by √(1 + the company's results postings in the trailing 3 years). `HOLD(x, k, 63)`.
- **Variants:** thresholds 240/450 and 180/540; late-phase only; the company's median `lag` over the trailing 3 years as a slow score (prompt reporters as a quality trait). Expect late-phase with 240/450.
- **Predictions:** positive for fast, negative for slow. Doubt it if nothing shows: top-line results are public long before posting, so the signal rests on what the delay says about the company.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL39 · `trial_condition_crowding` — diseases everyone is piling into
- **Thesis:** When the number of sponsors running trials in a disease jumps, each programme's expected share and price fall. Companies whose pipelines sit in crowding diseases are valued on yesterday's competition.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** all `study_sponsors` lead rows with `first_post_date` (every industry sponsor, mapped or not) and their condition keys; `CV_i`.
- **Construction:** for condition key *c*: `g_c` = log(1 + distinct lead sponsors registering mid- or late-phase trials in *c* in the trailing 24 months) − log(1 + the same in the 24 months before). `x` = −Σ_c `CV_i`(c)·`g_c`. `SLOW(x, E, M)`.
- **Variants:** sponsors (above); trials instead of sponsors; 12 / 24 / 36 months; only conditions with at least 5 sponsors. Expect sponsors, 24 months.
- **Predictions:** negative for crowding. Doubt it if crowded diseases outperform (capital follows real breakthroughs); then keep it with the opposite sign as a field-momentum measure.
- **Closest known factor / old idea:** none.
- **Priority:** B. A competitive measure nobody publishes.

#### AL40 · `trial_rival_stop_spillover` — a rival drops out of the company's disease
- **Thesis:** A stopped late-stage trial removes a future competitor. Peers in the same disease benefit, though if the failure discredits a shared approach they suffer.
- **Origin:** adapted from Krieger (2021) (checked): a competitor's failure in the same market is good news, in the same technology bad news. We can measure only the market.
- **Type · horizon:** relative value · weeks
- **Inputs:** timely `STOP` rows of phase mid or late with a science reason (AL37) or no reason; condition keys; `CV_i`.
- **Construction:** for a stop at company *j* in condition key *c*, each other company *i* with a mid- or late-phase `REG` row in *c* in the trailing 4 years gets `x` = +`CV_i`(c). `HOLD(x, k, 20)`.
- **Variants:** `HOLD` 10 / 20 / 40; late-phase stops only; sign flipped when *i* and *j* share an intervention name in `studies.interventions` (same drug class by name). Expect late-phase, 20 sessions.
- **Predictions:** positive for market rivals. Doubt it if rivals fall on average (technology learning dominates, as in Krieger).
- **Closest known factor / old idea:** none.
- **Priority:** C. Rests on stop dating.

#### AL41 · `trial_condition_peer_momentum` — disease-area peers lead
- **Thesis:** Two companies working on the same diseases share news on science, pricing and regulators, but SIC codes put all drug makers in one bucket. Returns of a company's disease-area peers reach it with a lag.
- **Origin:** adapted from Lee, Sun, Wang & Zhang (2019), "Technological links and predictable returns" (checked), with trial conditions in place of patent classes.
- **Type · horizon:** relative value · weeks
- **Inputs:** condition peers (D9), rebuilt monthly; `ar`.
- **Construction:** `P_i[t]` = weighted mean over condition peers of their sum of `ar` over *t*−*L* … *t*−1. `x` = `P_i` − 0.5·(the company's own sum of `ar` over the same window). `pct_E(x)` daily, `E` = companies with at least 3 condition peers.
- **Variants:** *L* = 5 / 10 / 21; without subtracting own return; peers weighted by `CONDSIM`/`σ63`; only peers larger than the company. Expect *L* = 10.
- **Predictions:** positive. Stronger for small companies with large peers. Doubt it if it is no better than the mean return of all `sic2` = 28 names.
- **Closest known factor / old idea:** industry momentum and lead-lag; the peer set is new.
- **Priority:** A. A new peer graph for the sector where SIC is least informative.

#### AL42 · `trial_condition_peer_reversion` — a gap against disease-area peers closes
- **Thesis:** Over a few days, a company's move away from its disease-area peers without an event of its own is mostly liquidity and reverts.
- **Origin:** new; standard pairs logic with a new peer set.
- **Type · horizon:** relative value · days
- **Inputs:** condition peers; `ar`; the company's own alt-data events (any FDA or trial event with `known` in the window).
- **Construction:** `d` = (own sum of `ar` over *t*−3 … *t*−1) − `β`·(weighted peer sum over the same sessions), `β` = slope of own on peer daily `ar` over the trailing 126 sessions, clipped to [0, 2]. `x` = −`d` / (`σ63`·√3). Set `x` = 0 if the company has an FDA or trial event known in *t*−3 … *t*. `pct_E(x)` daily.
- **Variants:** window 2 / 3 / 5 sessions; without the event filter; only pairs with `CONDSIM` ≥ 0.3. Expect 3 sessions with the filter.
- **Predictions:** positive (gaps close). Doubt it if plain industry-relative reversal does as well.
- **Closest known factor / old idea:** short-term reversal; the peer set and event filter are new.
- **Priority:** B.

#### AL43 · `trial_new_indication_marketed` — a pivotal trial for an approved drug in a new disease
- **Thesis:** A Phase 3 trial of an already approved drug in a new disease has a far higher chance of success than a new molecule and can double the drug's market. It is registered years before the supplement is filed.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** late-phase `REG` rows; `studies.interventions`; the company's approved `brand_names` and `active_ingredients` with approval `known` before the registration; its earlier condition keys.
- **Construction:** an event is a late-phase `REG` whose `interventions` contain one of the company's approved brands or ingredients and whose condition key is absent from the company's `REG` rows before it. `x` = 1 / √(number of the company's NDA/BLAs). `HOLD(x, k, 126)`.
- **Variants:** `HOLD` 63 / 126 / 252; any condition (not only new); drugs approved in the last 5 years only. Expect new condition, 126.
- **Predictions:** positive. Stronger for companies with few products. Doubt it if AL32 without the matching does as well.
- **Closest known factor / old idea:** AL5 measures the same strategy at its end; this at its start.
- **Priority:** C.

#### AL44 · `trial_expected_readout_runup` — the weeks before a likely readout
- **Thesis:** Small drug stocks run up into pivotal readouts as event buyers arrive, whatever the result. We can't see planned completion dates point in time, but a trial's typical length by phase and disease dates the window roughly.
- **Origin:** new construction of a practitioner pattern (the "catalyst run-up").
- **Type · horizon:** event · weeks
- **Inputs:** late-phase `REG` rows; `studies.start_date` (today's version: the actual start replaces the planned one; mild hindsight); durations of earlier trials: `primary_completion_date` − `start_date` for late-phase trials of the same condition key whose results were posted before *t* (so the duration was known), at least 10 trials, else all late-phase trials.
- **Construction:** expected readout `X` = `start_date` + median duration + 60 days. Window: sessions from `X` − 90 calendar days to `X` − 20, closed early if a `results_posted` or `STOP` event of the trial is known. `x` = +1 / (1 + the company's late-phase `REG` rows in the trailing 4 years) inside the window. Companies below the `E_drug` median `mcap` only.
- **Variants:** window (−90, −20) / (−60, −10); the 75th percentile duration instead of the median; all sizes. Expect (−90, −20), small companies.
- **Predictions:** positive inside the window. Doubt it if the result is insensitive to shifting the window by ±6 months (then it is a generic small-biotech effect).
- **Closest known factor / old idea:** pre-earnings run-up. No old idea.
- **Priority:** C. The date is an estimate; also a conditioner (see end).

#### AL45 · `trial_pipeline_per_mcap` — late-stage pipeline per dollar of market value
- **Thesis:** A late-stage programme is an option. A company with many of them per dollar of market value is cheap on its pipeline, a measure that ordinary value ratios can't see in companies without earnings.
- **Origin:** new; a value measure for development-stage companies.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `REG` rows, mid and late phase, trailing 4 years; distinct condition keys; `mcap`.
- **Construction:** `n` = number of distinct (condition key, phase bucket) pairs among the company's mid- and late-phase `REG` rows of the trailing 4 years, late counting 2. `x` = log(1 + `n`) − log(`mcap`), residualised each month on log(`mcap`) within `E`. `SLOW(x, E, M)`, `E` = `E_drug` companies below the 80th `mcap` percentile of `E_drug`.
- **Variants:** with and without residualising; late-phase only; trials instead of distinct programmes. Expect residualised, distinct programmes.
- **Predictions:** positive. Doubt it if it is only size: the residualised version should keep its sign.
- **Closest known factor / old idea:** value and size.
- **Priority:** B.

#### AL46 · `trial_device_pivotal_start` — a device maker starts a pivotal study
- **Thesis:** For a device company a registered interventional study of a device is usually the pivotal trial for a PMA or a new indication, the costliest step before approval.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `REG` rows with `phase = NA` and `studies.intervention_types` containing DEVICE; `E_dev`.
- **Construction:** `x` = 1 / (1 + the company's such rows in the trailing 3 years). `HOLD(x, k, 126)`. `E` = `E_dev`.
- **Variants:** `HOLD` 63 / 126; `SURGE` over 12 months against 36; companies with an original PMA history only. Expect `HOLD` 126.
- **Predictions:** positive. Doubt it if the large device makers, which register many small studies, drive it.
- **Closest known factor / old idea:** AL32 for devices.
- **Priority:** C.

## F. Patents: flow, value and quality

Eligible set `E_pat` unless stated. See D8. Two facts shape this section:
- A grant is the end of a 2-3 year examination whose application was usually published at 18 months. The news in a grant is that the right now exists and how broad it is, so these are slow-diffusion and quality ideas, not surprises.
- **What the KPSS value is.** For a grant day, the summed value of a company's patents is a fixed increasing function of its three-day idiosyncratic return times its market cap. So `xi`/`mcap` for a week depends on the grant-window return alone, not on how many patents were granted. A trailing sum of `xi`/`mcap` is therefore close to "number of grant weeks, weighted by a positive function of each week's return". AL47 and AL48 separate these parts; AL48 needs no KPSS file and covers every company, not the 26-36% of company-weeks with a KPSS value.

#### AL47 · `pat_kpss_value_quiet` — valuable grants on quiet days
- **Thesis:** The market's own estimate of a grant's value is only partly priced on the day when few are watching. The rest arrives as the technology shows up in products.
- **Origin:** Kogan, Papanikolaou, Seru & Stoffman (2017) for the value measure (from memory); new construction of old `dx_patent_grant_low_attn` with trading volume in place of news.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `weekly.xi_nominal` (from `xi_known`), `mcap`, `avol`.
- **Construction:** per grant week *g* with a value: `v` = `xi` / `mcap[g]`; `quiet` = 1 if the mean `avol` over *g* … *g*+2 is at or below 0. `x` = Σ `v`·`quiet` over grant weeks with `xi_known` in the trailing 26 weeks. `SLOW(x, E, W)`, `E` = `E_pat` companies with any KPSS value in the trailing 2 years.
- **Variants:** 13 / 26 / 52 weeks; without the quiet filter; the largest single week instead of the sum; `x` residualised on AL48's `G` over the same weeks (what the value adds beyond the return it is built from). Expect 26 weeks, quiet.
- **Predictions:** positive. Stronger for companies with few grant weeks a year. Doubt it if the residualised variant is flat (then AL48 is the real signal) or if it works only on the KPSS-covered subset by construction.
- **Closest known factor / old idea:** old `dx_patent_grant_low_attn` (1.10 best, 1.05 median). Momentum, through the grant-window return.
- **Priority:** A. The steadiest old result in the cluster; the variants say what it was made of.

#### AL48 · `pat_grant_window_return` — the market's verdict on grant days, for every company
- **Thesis:** The return in the three days after a grant is the market's reading of what was granted. It is small, drowned by other news, and followed up slowly. Summed over a half-year of grant days it is a clean measure of how the company's new rights were received.
- **Origin:** new; it rebuilds the information in the KPSS value from our own returns, for all companies.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `weekly` grant dates with `patents` > 0; `ar`, `σ63`.
- **Construction:** per grant week, `r_g` = `REACT3` / (√3·`σ63[g]`), clipped to ±4. `G` = Σ `r_g` over grant weeks *g* with *g*+3 ≤ *t* in the trailing 26 weeks, divided by √(number of such weeks). `SLOW(G, E, W)`.
- **Variants:** (a) signed sum; (b) positive parts only, Σ max(`r_g`, 0) (the KPSS shape); (c) weeks with at least the company's median batch size only; (d) excluding the latest 2 weeks; (e) 13 / 52 weeks. **Placebo to report beside it:** the same sum on non-grant Tuesdays of the same company. Expect (c).
- **Predictions:** positive, and larger than the placebo. Stronger for companies in ranks 1,001-2,000 and for low-`avol` grant days. Doubt it if the placebo is as strong (then it is ordinary momentum sampled on Tuesdays).
- **Closest known factor / old idea:** momentum (6-month), sampled on dated information events; old `dx_patent_grant_low_attn`.
- **Priority:** A. New, cheap, universe-wide, and it explains the best old patent result.

#### AL49 · `pat_grant_surge` — grants against the company's own rate
- **Thesis:** A step-up in grants means the R&D of three years ago was productive and is now protected. Analysts model R&D spending, not output.
- **Origin:** new construction; patent-count literature (e.g. Deng, Lev & Narin 1999, from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `weekly.patents_frac`, `claims`.
- **Construction:** `x` = `SURGE`(`N_26`, rate from the 156 weeks before). `SLOW(x, E, W)`.
- **Variants:** 13 / 26 / 52 weeks; claims-weighted (`CL`); utility patents only (from `patent_firms.patent_type`). Expect 26 weeks, claims-weighted.
- **Predictions:** positive. Stronger outside the largest patentees, whose counts are managed to a budget. Doubt it if the sign differs between 13 and 52 weeks.
- **Closest known factor / old idea:** old `dx_innov_efficiency` needed R&D spend; this is the output side alone.
- **Priority:** B.

#### AL50 · `pat_claims_yield` — protected inventions per dollar of market value
- **Thesis:** Claims measure how much ground a company's patents cover. A lot of recent claims per dollar of market value is a cheap stock of intangible assets that book value misses.
- **Origin:** adapted from the R&D-to-market-value effect (Chan, Lakonishok & Sougiannis 2001, from memory), with output in place of spending.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `CL_156` (three years of claims), `mcap`, `sic2`.
- **Construction:** `x` = log(1 + `CL_156`) − log(`mcap`), residualised each month on log(`mcap`) within `E_pat`. `SLOW(x, E_pat, M)`.
- **Variants:** claims / patent counts; 3 / 5 years; the change in mean claims per patent (52 weeks against the 156 before) as a breadth trend. Expect claims, 3 years.
- **Predictions:** positive. Doubt it if the unresidualised version is all size.
- **Closest known factor / old idea:** value; old `dx_innov_efficiency` (0.55 best, 0.23 median).
- **Priority:** B.

#### AL51 · `pat_citation_inflow_accel` — others build on the company's patents faster
- **Thesis:** Each new patent that cites the company's portfolio is evidence its technology matters now. Citation counts are tallied by academics years later; nobody watches the weekly flow.
- **Origin:** Gu (2005) and Hirschey & Richardson (2004) on citations and returns (from memory); the point-in-time weekly flow is new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `weekly.cites_received` (known when the citing patent is granted); `STOCK`.
- **Construction:** `x` = `SURGE`(`CR_26`, rate from the 104 weeks before). The cross-sectional rank removes the market-wide trend in citations. `SLOW(x, E, W)`, `E` = `E_pat` companies with `STOCK` ≥ 20.
- **Variants:** 26 / 52 weeks; citations from other universe companies only (`firm_citation_links`, `self_cite` false); the number of distinct citing companies in the trailing 52 weeks against the 104 before (breadth); `CR_52` / `STOCK` as a level. Expect the 52-week breadth version.
- **Predictions:** positive. Stronger for small and mid caps. Doubt it if it only tracks the company's own grant surge (AL49); report the correlation.
- **Closest known factor / old idea:** quality. Not in the old library.
- **Priority:** B. Unclear whether `cites_received` includes self-citations; the links variant avoids the question.

#### AL52 · `pat_cited_by_rival_or_outsider` — who is building on the company's patents
- **Thesis:** Citations from product-market rivals mean rivals are inventing around the company. Citations from other industries mean its technology is finding new uses, which the company can license or enter.
- **Origin:** new.
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** `firm_citation_links` (`self_cite` false), `sic2` of citing and cited company.
- **Construction:** `IN` = `SURGE` of cites from same-`sic2` companies (trailing 52 weeks against the 156 before); `OUT` = the same from other `sic2`. `x` = `OUT` − `IN`. `SLOW(x, E, M)`, `E` = companies cited by at least 5 universe companies in the trailing 3 years.
- **Variants:** `OUT` − `IN`; each alone (`OUT` positive, `IN` negative); 104-week window; rival defined by `TECHSIM` ≥ 0.4 in place of `sic2`. Expect `OUT` alone.
- **Predictions:** positive for `OUT`, negative for `IN`. Doubt it if both have the same sign (then only AL51 matters).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### AL53 · `pat_cited_by_giant` — a giant starts citing a small company
- **Thesis:** When a very large company begins to cite a small one's patents, it is working in that niche. For the small company that means a licensee, a partner or an acquirer.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `firm_citation_links` with `known`; `mcap` of both sides.
- **Construction:** an event at week *g*: a citing company with `mcap` at least 20 times the cited company's reaches 3 cumulative cites to it within 13 weeks, with no link between the two in the previous 5 years. `x` = 1. `HOLD(x, g, 63)`. `E` = `E_pat` companies below the `E_pat` median `mcap`.
- **Variants:** ratio 10 / 20 / 50; number of distinct giants citing in the trailing 52 weeks as a slow score; `HOLD` 126; negative sign when the giant is in the same `sic2` (it is a competitor arriving). Expect ratio 20, other `sic2`.
- **Predictions:** positive, less so or negative for same-industry giants. Doubt it if fewer than about 50 events a year.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL54 · `pat_exploitation_selfcite` — companies that build on their own patents
- **Thesis:** A company that mostly cites its own earlier patents is refining what it already sells. That pays sooner and more surely than exploration, and the market prefers the more exciting explorers.
- **Origin:** Fitzgerald, Balsmeier, Fleming & Manso (2021), "Innovation search strategy and predictable returns" (checked).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `us_citations` (citing → cited patent) joined to `patent_firms` on both sides; grants of the trailing 3 years.
- **Construction:** `x` = (backward citations from the company's patents granted in the trailing 3 years to patents assigned to the same company) / (all their backward citations). `SLOW(x, E, M)`, at least 10 patents. Cited patents granted before 2000 are outside `patent_firms` and count as not own (a small understatement for old portfolios).
- **Variants:** 3 / 5 years; residualised on log(`STOCK`); combined with the share of grants in the company's existing classes (1 − the novelty of AL66). Expect 3 years, residualised.
- **Predictions:** positive. Doubt it if it is a large-portfolio effect: the residualised version must hold.
- **Closest known factor / old idea:** profitability. Not in the old library.
- **Priority:** B.

#### AL55 · `pat_originality` — patents that draw on many fields
- **Thesis:** Inventions that combine knowledge from many technology classes are harder to value and to copy. The market discounts what it finds hard to judge.
- **Origin:** Hirshleifer, Hsu & Li (2018), "Innovative originality, profitability, and stock returns" (checked).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `us_citations`; `cpc_current` subclass of each cited patent (cited patents predate `at_issue`; the reclassification hindsight is in the taxonomy only).
- **Construction:** per patent, `o` = number of distinct `cpc_subclass` (first-listed class) among the patents it cites. `x` = mean `o` over the company's patents granted in the trailing 5 years, minus the mean `o` of all patents granted in the same years with the same first-listed subclass. `SLOW(x, E, M)`, at least 10 patents.
- **Variants:** 3 / 5 years; 1 − Herfindahl of cited classes instead of the count; without the class adjustment. Expect the class-adjusted count, 5 years.
- **Predictions:** positive. Stronger for companies with low visibility. Doubt it if it is negatively related to AL54 and only one of the two survives.
- **Closest known factor / old idea:** quality. Not in the old library.
- **Priority:** B.

#### AL56 · `pat_fast_grant_share` — patents the company paid to get quickly
- **Thesis:** Since late 2011 a company can pay for prioritised examination and have a patent in under a year. It does so for inventions tied to a product about to ship or a dispute about to start. Continuations filed to fence a successful product are also granted fast. Both mark value.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `patent_firms.filing_date`, `patent_date`, `patent_type`; known at the grant.
- **Construction:** utility patents only. `fast` = `patent_date` − `filing_date` ≤ 365 days. `x` = (fast share of grants in the trailing 52 weeks) − (fast share in the 156 weeks before), at least 5 grants in each window. `SLOW(x, E, M)`.
- **Variants:** change (above); level; threshold 365 / 540 days; count of fast grants per log(`mcap`). Expect the change.
- **Predictions:** positive. Stronger in electronics, software and devices than in drugs. Doubt it if the level works and the change doesn't (an industry habit).
- **Closest known factor / old idea:** none.
- **Priority:** B. A field no paper has used for returns, as far as I know.

#### AL57 · `pat_design_flow` — design patents as a product-launch calendar
- **Thesis:** A design patent protects the look of a product and is granted about when the product reaches shelves. A jump in design grants marks a product refresh before it is in sales.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `patent_firms` rows with `patent_type` = design, by company and grant week.
- **Construction:** `x` = `SURGE`(design patents in the trailing 26 weeks, rate from the 156 weeks before). `SLOW(x, E, W)`, `E` = companies with at least 5 design patents in the trailing 3 years.
- **Variants:** 13 / 26 / 52 weeks; consumer industries only (`sic2` 20-39 consumer goods, 50-59 trade); design share of all grants. Expect 26 weeks.
- **Predictions:** positive. Stronger for consumer hardware, apparel, vehicles and housewares. Doubt it if it merely follows AL49.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### AL58 · `pat_expiry_cliff` — the share of the portfolio about to expire
- **Thesis:** A patent expires 20 years after filing. When a large, much-cited slice of a portfolio lapses within two years, pricing power goes with it. The date is public for two decades and still under-weighted outside the well-known drug cases.
- **Origin:** new as a broad cross-sectional signal; the patent-cliff literature covers drugs.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `patent_firms.filing_date` (utility patents); point-in-time citation counts per patent from `us_citations` joined to the citing patent's grant date (never `cites_total`).
- **Construction:** `w_p` = 1 + citations received by patent *p* from patents granted by *t*. Expiry = `filing_date` + 20 years. `x` = −Σ `w_p` over patents expiring in (*t*, *t* + 24 months] / Σ `w_p` over patents not yet expired. `SLOW(x, E, M)`.
- **Variants:** 12 / 24 / 36 months ahead; unweighted; `sic2` 28 and 38 only. Expect 24 months, weighted.
- **Predictions:** negative for a large expiring share. Doubt it before about 2016: the table starts with grants of 2000, so patents filed before roughly 1996 are missing and early expiries are undercounted. Read 2016-2023 as the main test.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### AL59 · `pat_small_innovator` — small companies that patent
- **Thesis:** Small companies with patents earn more than small companies without, with no more risk: investors don't credit them for innovation that large companies get credit for.
- **Origin:** Stoffman, Woeppel & Yavuz (2022), "Small innovators: no risk, no return" (from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `weekly.patents`; universe rank.
- **Construction:** `E` = universe ranks 1,001-2,000. `x` = log(1 + `N_52`) for these names, 0 for non-patentees. `SLOW(x, E, M)`.
- **Variants:** any patent (0/1); log count; first grant in at least 5 years as an event held 126 sessions. Expect 0/1.
- **Predictions:** positive. Doubt it if it disappears within `sic2`.
- **Closest known factor / old idea:** size and R&D effects.
- **Priority:** C. Published and simple, but the smaller half is new to us.

#### AL60 · `pat_weekly_batch_event` — an unusually large batch on grant day
- **Thesis:** Grants are public at one minute past midnight on Tuesday. A batch far above the company's weekly norm is news that the tape absorbs over the following days.
- **Origin:** new.
- **Type · horizon:** event · days
- **Inputs:** `weekly.patents_frac`, known on the grant-date session *g* (before the 15:30 decision).
- **Construction:** `z` = `SURGE`(`n` this week, `N_52`/52 from the previous 52 weeks). `x` = min(`z`, 5) if `z` ≥ 2, else 0. `HOLD(x, g, 5)`.
- **Variants:** `HOLD` 3 / 5 / 10; claims-weighted; companies below the `E_pat` median `mcap`; `x` multiplied by sign(`ar[g]`), started at *g*+1. Expect small companies, 5 sessions.
- **Predictions:** positive. Doubt it if the whole effect is on the grant day itself.
- **Closest known factor / old idea:** AL49 at a weekly scale.
- **Priority:** C.

#### AL61 · `pat_prior_art_recency` — building on recent inventions
- **Thesis:** A company whose patents cite recent prior art is working at the moving edge of its field. One that cites old art is maintaining mature technology.
- **Origin:** new as a return signal.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `us_citations`; grant dates of cited patents from `patent_firms` (grants from 2000; older cited patents count as old).
- **Construction:** `x` = share of backward citations, from the company's patents granted in the trailing 3 years, to patents granted at most 5 years before the citing patent; minus the same share for all patents of the same first-listed `cpc_subclass` and years. `SLOW(x, E, M)`.
- **Variants:** 5 / 8 year cut-off; without the class adjustment; median citation age. Expect the class-adjusted share.
- **Predictions:** positive. Doubt it if it is the opposite of AL54 (self-citers cite old own patents) and loses to it.
- **Closest known factor / old idea:** growth. None in the old library.
- **Priority:** C.

## G. Patents: technology links and technology mix

#### AL62 · `tech_peer_momentum` — returns of technology peers lead
- **Thesis:** Companies that patent in the same classes are exposed to the same technical news, often across industry lines. Investors who follow an industry miss the link, so a company's price follows its technology peers with a lag.
- **Origin:** Lee, Sun, Wang & Zhang (2019), "Technological links and predictable returns" (checked): monthly, with patent-class overlap. Here daily, with point-in-time `at_issue` classes and shorter lookbacks.
- **Type · horizon:** relative value · weeks
- **Inputs:** technology peers (D8), rebuilt monthly; `ar`.
- **Construction:** `x` = `TECHPEER`(sum of `ar` over *t*−*L* … *t*−1). `pct_E(x)` daily, `E` = `E_pat` companies with at least 5 technology peers.
- **Variants:** *L* = 5 / 21 / 63; peers outside the company's own `sic2` only (the pure technology link); similarity on `cpc_group`; each peer's return multiplied by the focal company's technology focus (1 − number of classes holding half its patents / 20). Expect *L* = 21, and the outside-industry version as the cleanest test.
- **Predictions:** positive. Stronger for technology-focused, small, low-attention companies (as in the paper). Doubt it if the outside-industry version is flat (then it is industry momentum).
- **Closest known factor / old idea:** industry momentum. The brief lists technology peers as untouched.
- **Priority:** A. Published at monthly frequency with a large effect; daily point-in-time timing is what we add.

#### AL63 · `tech_peer_reversion` — a gap against technology peers closes
- **Thesis:** A company that moves away from its technology peers for a few days without news of its own is mostly being pushed by flows, and comes back.
- **Origin:** new; pairs logic on a peer set built from patents.
- **Type · horizon:** relative value · days
- **Inputs:** technology peers; `ar`; the company's own grant weeks.
- **Construction:** `d` = (own sum of `ar` over *t*−3 … *t*−1) − `β`·(`TECHPEER` sum over the same sessions), `β` from the trailing 126 sessions, clipped to [0, 2]. `x` = −`d` / (`σ63`·√3). `pct_E(x)` daily.
- **Variants:** 2 / 3 / 5 sessions; peers with `TECHSIM` ≥ 0.4 only; peers outside own `sic2` only; `x` set to 0 in the company's grant weeks with a large batch (AL60). Expect 3 sessions.
- **Predictions:** positive. It should add to industry-relative reversal: report the correlation with it. Doubt it if it adds nothing.
- **Closest known factor / old idea:** short-term reversal.
- **Priority:** B.

#### AL64 · `cite_link_momentum` — returns along citation links
- **Thesis:** A citation is a directed link: the citing company builds on the cited one's technology. Good news for the source of a technology is news for those who depend on it, and success among a company's followers confirms the value of what they follow.
- **Origin:** new; directed version of technology-link momentum.
- **Type · horizon:** relative value · weeks
- **Inputs:** `UP(i)` and `DOWN(i)` from `firm_citation_links` (D8); `ar`.
- **Construction:** `x_up` = weighted mean over `UP(i)` of their sum of `ar` over *t*−*L* … *t*−1; `x_down` likewise over `DOWN(i)`. Score = `pct_E(x_up)`, `E` = companies with at least 3 linked companies and 10 cites.
- **Variants:** upstream; downstream; the mean of both; *L* = 5 / 21; links between different `sic2` only. Expect upstream, *L* = 21.
- **Predictions:** positive. Stronger when the cited company is much larger than the citing one. Doubt it if it is the same as AL62 (correlation above 0.8).
- **Closest known factor / old idea:** AL62; supplier-customer momentum in spirit.
- **Priority:** B.

#### AL65 · `tech_spillover_surge` — a wave of invention next door
- **Thesis:** When companies close to a company in technology space patent more, the knowledge it can draw on grows, and its own products improve later. The benefit is diffuse and unpriced.
- **Origin:** adapted from Bloom, Schankerman & Van Reenen (2013) on technology spillovers (from memory) and a 2022 Journal of Accounting and Economics paper on technology spillover and returns ("Learning from the Joneses"; title seen, not read).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `TECHSIM`, `N_52`, `STOCK` of all `E_pat` companies.
- **Construction:** pool `S_i` = Σ_j `TECHSIM(i, j)`·`STOCK_j` over all *j* ≠ *i*. `x` = log(`S_i[t]`) − log(`S_i[t − 52 weeks]`), with `TECHSIM` held at its value at *t* in both terms (so the change is in the peers' output, not in the map). `SLOW(x, E_pat, M)`.
- **Variants:** stock growth (above); peers' `N_52` surge (`TECHPEER` of AL49's score); peers' citation inflow (`TECHPEER` of AL51's score); peers outside own `sic2`. Expect the peers' grant surge.
- **Predictions:** positive. Doubt it if the sign is negative within the same `sic2` and positive outside (then rivalry dominates nearby; see AL69).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### AL66 · `tech_new_class_entry` — a company moving into unfamiliar technology
- **Thesis:** Patents in classes new to a company are exploration. It is exciting, it is priced early, and it pays off less often than investors assume.
- **Origin:** the exploration side of Fitzgerald, Balsmeier, Fleming & Manso (2021) (checked).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `firm_cpc` (`at_issue` from 2013), `cpc_subclass`, `share`.
- **Construction:** `nov` = share of the company's grants (by `share`) in the trailing 52 weeks whose first-listed `cpc_subclass` holds none of its patents from the 10 years before. `x` = −`nov`. `SLOW(x, E, M)`, at least 10 grants in the window.
- **Variants:** `cpc_subclass` / `cpc_group`; 52 / 104 weeks; cosine distance between the technology vector of the last 2 years and that of the 5 years before (a pivot measure); only novelty in classes that are *not* hot (AL67 below its median). Expect subclass, 104 weeks.
- **Predictions:** negative for explorers. Doubt it if explorers outperform in 2020-2023 only (a regime effect).
- **Closest known factor / old idea:** investment factor.
- **Priority:** B.

#### AL67 · `tech_hot_class_exposure` — exposure to fast-growing technology classes
- **Thesis:** A class whose grants are growing fast across all inventors is a field where demand and capital are heading. A company already established there rides the wave.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** class of every US patent (`cpc_at_issue` from 2013, `cpc_current` before) with grant dates from `patent_firms` (all assignees); `TV_i`.
- **Construction:** `h_c` = log(grants in subclass *c* in the trailing 52 weeks) − log(a third of grants in the 156 weeks before), for classes with at least 200 grants a year. `x` = Σ_c `TV_i`(c)·`h_c`, with `TV_i` built from grants at least 52 weeks old (established presence, not chasing). `SLOW(x, E, M)`.
- **Variants:** 52 / 104-week class growth; `cpc_group`; class growth measured by the number of distinct assignees; `TV_i` from the latest year only (chasers), expected weaker or negative. Expect established presence, 104 weeks.
- **Predictions:** positive for established presence. Doubt it if the sign is negative (hot classes are crowded and overpriced); the chaser variant should then be more negative.
- **Closest known factor / old idea:** growth and momentum at the theme level.
- **Priority:** C. The sign is honestly uncertain.

#### AL68 · `tech_class_share_gain` — winning share of the patents in its own classes
- **Thesis:** A company whose share of new grants in its core classes rises is out-inventing its rivals there. Product share follows patent share with a lag of years.
- **Origin:** new.
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** all patents by class and week; the company's grants by class.
- **Construction:** `s_c(window)` = the company's grants in subclass *c* / all grants in *c*. `x` = Σ_c `TV_i`(c)·[log(`s_c` over the trailing 104 weeks + 0.001) − log(`s_c` over the 156 weeks before + 0.001)], over classes with `TV_i`(c) ≥ 0.05. `SLOW(x, E, M)`.
- **Variants:** 52 / 104 weeks; `cpc_group`; top 3 classes only. Expect 104 weeks.
- **Predictions:** positive. Doubt it if it is the same as AL49 (it should differ when the whole class is surging).
- **Closest known factor / old idea:** AL49; this is relative to the field.
- **Priority:** C.

#### AL69 · `tech_rival_blocking_grant` — a close rival wins a patent the market likes
- **Thesis:** In a narrow field a strong patent for one company blocks the others. When the market greets a rival's grant with a jump, the nearest companies have lost ground, and that is priced slowly because nothing names them.
- **Origin:** new; the rivalry side of the spillover literature.
- **Type · horizon:** event · weeks
- **Inputs:** grant weeks and `REACT3` of company *j*; `TECHSIM`; `sic2`.
- **Construction:** an event at *j*: `r_g` (AL48) ≥ 2 in a grant week. Each *i* with `TECHSIM(i, j)` ≥ 0.4 and the same `sic2` gets `x` = −`TECHSIM(i, j)`·min(`r_g`, 4). `HOLD(x, g+3, 10)`. `E` = `E_pat`.
- **Variants:** same `sic2` / any; `HOLD` 5 / 10 / 20; the opposite sign for peers in other `sic2` (spillover); requiring *i*'s own `ar` over *g* … *g*+2 to be above −1·`σ63` (not yet reacted). Expect same `sic2`, not yet reacted.
- **Predictions:** negative for same-industry neighbours. Doubt it if neighbours rise with the rival (AL62 then covers it).
- **Closest known factor / old idea:** AL62 with the opposite sign in a narrow setting.
- **Priority:** C.

## H. Federal contracts

***Short history: every thesis in this section is tested on 2012-2021 only.*** Eligible set `E_gov`. See D10. Two timing facts drive the constructions:
- DoD announcements are public at 17:00 and usable the next session; USAspending shows DoD actions only after 90 days and civilian actions after about 5.
- Because of those delays, windows are defined **by `known` date**, not by action date: "obligations known in the trailing 126 sessions" against "obligations known in the same 126 sessions a year earlier". Both sides then carry the same delays.

#### AL70 · `dod_new_award_surprise` — new single-winner awards against the company's own run rate
- **Thesis:** Only some announcements are news. Modifications fund work already won and shared ceilings promise nothing. A new award to one company, large against what it usually wins, is unexpected revenue that analysts add slowly.
- **Origin:** new construction of old `dx_dod_award_surprise`; Palkar, Larson & Larson (2012) study military award announcements over −1 to +60 days (title checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `dod_contracts`: `amount_share`, `modification`, `multiple_award`, `known`; `mcap`.
- **Construction:** `W` = sum of `A` over the company's new, single-awardee rows known in the trailing 42 sessions. `M` = the company's median 42-session `W` over the trailing 3 years. `x` = (`W` − `M`) / `mcap`. `SLOW(x, E, W)`, `E` = companies with at least 6 DoD rows in the trailing 3 years.
- **Variants:** (a) new single-awardee; (b) all rows (the old idea); (c) scaled by the company's announced total of the trailing 12 months instead of `mcap`; (d) 21 / 63 sessions. Expect (a) with 42 sessions.
- **Predictions:** positive, and (a) above (b). Stronger for companies with high announced value relative to `mcap`. Doubt it if (b) is as good (then filtering adds nothing).
- **Closest known factor / old idea:** old `dx_dod_award_surprise` (0.28) used all announcements.
- **Priority:** B.

#### AL71 · `dod_award_quiet_reaction` — a large award the price ignored
- **Thesis:** The list comes out after the close, mixed with dozens of routine items. When an award that is large for the company draws no move the next session, it hasn't been read.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `dod_contracts`; `REACT` = `ar[k]`, `σ63`; `mcap`.
- **Construction:** for rows with `A` / `mcap` ≥ 0.5%: `quiet` = 1 if |`ar[k]`| < 0.5·`σ63[k]`. `x` = `quiet`·min(`A`/`mcap`, 5%)/1%. `HOLD(x, k+1, 20)`.
- **Variants:** thresholds 0.25% / 0.5% / 1%; new awards only; `x` = `ar[k]`/`σ63` for all large awards (continuation of the reaction, in place of the quiet filter); former top-1,000 names with `ATTRES_3` ≤ 0 around *k* (no attention; D12). Expect quiet, new awards.
- **Predictions:** positive. Doubt it if quiet awards do no better than awards with a reaction.
- **Closest known factor / old idea:** AL70; the old best patent idea used the same "valuable but unnoticed" logic.
- **Priority:** B.

#### AL72 · `dod_idiq_ceiling_fade` — a huge shared ceiling makes a headline
- **Thesis:** A multiple-award contract announces a ceiling in the billions that is shared by many companies and guarantees almost nothing. A stock that jumps on the headline gives the jump back.
- **Origin:** new.
- **Type · horizon:** reversal · days
- **Inputs:** `dod_contracts`: `multiple_award`, `n_awardees`, `amount` (the shared ceiling); `ar[k]`, `σ63`; `mcap`.
- **Construction:** rows with `multiple_award` true, `n_awardees` ≥ 3 and `amount` / `mcap` ≥ 2%. `x` = −`ar[k]`/`σ63[k]` if `ar[k]` ≥ 1·`σ63[k]`, else 0. `HOLD(x, k+1, 5)`.
- **Variants:** `n_awardees` ≥ 3 / 5 / 10; any reaction sign; `HOLD` 3 / 10; ranks 1,001-2,000 only. Expect `n_awardees` ≥ 5, small companies.
- **Predictions:** negative after a jump. Doubt it if jumps on single-awardee awards reverse as much (then it is plain short-term reversal).
- **Closest known factor / old idea:** short-term reversal, conditioned on a known empty headline.
- **Priority:** C.

#### AL73 · `dod_award_drought` — an unusually long silence
- **Thesis:** A contractor that appeared in the list every few weeks and then stops has lost recompetes or its programmes are winding down. Nothing announces an award that didn't happen.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** the company's DoD rows and their `known`; days with a captured page (`dod_pages`), so that missing captures aren't read as silence.
- **Construction:** `g` = captured release days since the company's last row; `m` = its mean gap over the previous 12 rows. `x` = −min(max(0, `g`/`m` − 2), 5), for companies with at least 12 rows in the trailing 3 years; 0 otherwise.
- **Variants:** threshold 2 / 3; new awards only; the value version: announced `A` over the trailing 6 months against the 24 months before, negative side only. Expect the value version.
- **Predictions:** negative. Doubt it if silence precedes large awards (lumpy programmes).
- **Closest known factor / old idea:** the low end of old `dx_dod_award_surprise`.
- **Priority:** C.

#### AL74 · `dod_text_contract_type` — what the award paragraph says
- **Thesis:** The paragraph states how many offers were received, the pricing type, the completion date and whether the buyer is a foreign government. A competitive win against several bidders is a surprise; a long, sole-source, cost-plus award is sure margin for years. Neither is in any data feed.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `dod_contracts.text`, `A`, `modification`; `mcap`.
- **Construction:** from `text`: `offers` = the number in "(N) offers|bids|proposals (was|were) received" (words or digits); `sole` = "sole-source", "sole source" or "not competitively procured"; `cost` = "cost-plus"; `fixed` = "firm-fixed-price"; `fms` = "foreign military sales"; `dur` = years from `release_date` to the date in "expected to be completed (by|in) …". For new awards: `x` = √(`A`/`mcap` in %)·(1 + 0.5·[`offers` ≥ 3] + 0.5·[`dur` ≥ 3] + 0.25·[`fms`]). `HOLD(x, k, 63)`.
- **Variants:** competitive wins only (`offers` ≥ 3); sole-source only; long duration only; `fixed` against `cost`; FMS only. Expect competitive wins.
- **Predictions:** positive; competitive wins above sole-source (more surprise). Doubt it if the text terms add nothing to √(`A`/`mcap`).
- **Closest known factor / old idea:** old `dx_dod_award_surprise` used amounts only.
- **Priority:** B. The text is unused and specific.

#### AL75 · `dod_rival_award_loss` — the companies that didn't win
- **Thesis:** A large competitive award has losers, and they are the winner's nearest government peers. The announcement names only the winner.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** new single-awardee rows with `A` ≥ $100M and `offers` ≥ 2 (AL74); government peers (D10).
- **Construction:** for such an award to company *j*: each *i* with `GOVSIM(i, j)` ≥ 0.3 and at least 6 DoD rows in the trailing 3 years gets `x` = −`GOVSIM(i, j)`·min(`A`/`mcap_i`, 10%)/1%. `HOLD(x, k, 20)`.
- **Variants:** `A` ≥ 50 / 100 / 250 $M; unscaled; `HOLD` 10 / 40; peers in the same `sic2` only. Expect $100M, scaled.
- **Predictions:** negative for peers. Doubt it if peers rise (a big award signals a growing budget line: AL79).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL76 · `gov_obligation_surprise` — obligations as they become known
- **Thesis:** Obligations are money committed to the company, a direct read on coming revenue. The old test scaled them by reported revenue and failed; measured by known date, year on year, and against market value, the civilian part is fresh by days.
- **Origin:** new construction of old `dx_gov_obligation_growth`.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `usaspending_actions`: `obligation`, `known`, `dod`; `mcap`.
- **Construction:** `K_now` = sum of `obligation` with `known` in the trailing 126 sessions; `K_prev` = the same for the 126 sessions ending 252 sessions ago. `x` = (`K_now` − `K_prev`) / `mcap`. `SLOW(x, E_gov, M)`.
- **Variants:** (a) all agencies; (b) civilian only (`dod` false); (c) DoD only; (d) growth rate (`K_now` − `K_prev`) / (½(`K_now` + `K_prev`) + $1M); (e) 63 / 252 sessions. Expect (b).
- **Predictions:** positive. Stronger for companies with `K_now`/`mcap` above the `E_gov` median. Doubt it if negative again in every variant: then obligations lag what the market already knows.
- **Closest known factor / old idea:** old `dx_gov_obligation_growth` (−0.11 best). Revenue momentum.
- **Priority:** B.

#### AL77 · `gov_book_to_bill` — the value of new awards against money being spent
- **Thesis:** A new award's base-and-all-options value is the backlog it adds; obligations are backlog being worked off. A ratio above one means the government business is growing for years ahead.
- **Origin:** new; the book-to-bill ratio of defence analysts, built from public actions for every contractor.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `base_and_all_options_value` of `new_award` actions; `obligation` of all actions; by `known`.
- **Construction:** `B` = sum of `base_and_all_options_value` over new awards known in the trailing 252 sessions; `O` = sum of `obligation` over all actions known in the same sessions. `x` = log((`B` + $1M) / (`O` + $1M)). `SLOW(x, E, M)`, `E` = `E_gov` companies with `O` ≥ $20M.
- **Variants:** 126 / 252 / 504 sessions; adding positive `base_and_all_options_value` on modifications (options added); the change in `x` over a year; `B`/`mcap`. Expect 252 sessions.
- **Predictions:** positive. Doubt it if one giant ceiling drives a company's score: winsorise each award at 10 times the company's trailing-year `O`.
- **Closest known factor / old idea:** none. Order-backlog effects (cross-source with fundamentals).
- **Priority:** B. Unclear whether the field is a change or a running total on modifications; new awards avoid the question.

#### AL78 · `gov_dod_hidden_flow` — small DoD actions revealed after 90 days
- **Thesis:** DoD actions below the announcement threshold are never in the daily list. They become public in bulk 90 days later, with no headline. Their sum is revenue information released to nobody in particular.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `usaspending_actions` with `dod` true and |`obligation`| < $6.5M; `known`.
- **Construction:** `H_now` = sum of such obligations with `known` in the trailing 63 sessions; `H_prev` = the same a year earlier. `x` = (`H_now` − `H_prev`) / `mcap`. `SLOW(x, E, M)`, `E` = `E_gov` companies with DoD obligations in the trailing 3 years.
- **Variants:** 63 / 126 sessions; growth rate; new awards only; against all DoD actions (does the hidden part add anything?). Expect 63 sessions.
- **Predictions:** positive, and stronger than the announced part over the same horizon. Doubt it if the announced part does as well.
- **Closest known factor / old idea:** AL76; this isolates the part with no announcement.
- **Priority:** B.

#### AL79 · `gov_customer_demand_momentum` — the company's agencies are spending more
- **Thesis:** When an agency's total buying of a product line grows, every supplier of that line will see it, whoever wins the next award. The agency total is public but nobody maps it to stocks.
- **Origin:** adapted from Belo, Gala & Li (2013) on government spending and returns, and customer momentum (Cohen & Frazzini 2008); both from memory.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** all `usaspending_actions` (every recipient, mapped or not) by cell = `awarding_sub_agency_name` × first two characters of `product_or_service_code`; `GV_i`.
- **Construction:** for each cell, `D_c` = log(obligations known in the trailing 252 sessions, excluding company *i*'s own) − log(the same a year earlier), for cells above $50M a year. `x` = Σ_c `GV_i`(c)·`D_c`. `SLOW(x, E_gov, M)`.
- **Variants:** cell by sub-agency × product line (above); sub-agency only; product line only; `naics_code`; `funding_agency_name`; `x` multiplied by government intensity (trailing-year obligations / `mcap`). Expect sub-agency × product line, intensity-weighted.
- **Predictions:** positive. Stronger for companies with high government intensity. Doubt it if own-obligation growth (AL76) absorbs it.
- **Closest known factor / old idea:** old `dx_gov_dependency` (0.46 best, 0.10 median) measured exposure, not the customer's direction.
- **Priority:** B.

#### AL80 · `gov_share_gain` — winning share inside its own cells
- **Thesis:** A contractor taking a larger share of its agencies' spending is winning recompetes and new work from rivals. That is skill and position, and it persists.
- **Origin:** new.
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** as AL79.
- **Construction:** `s_c` = the company's share of cell *c*'s obligations. `x` = Σ_c `GV_i`(c)·[log(`s_c` over the trailing 252 known sessions + 0.001) − log(`s_c` over the 252 before + 0.001)], over cells with `GV_i`(c) ≥ 0.05. `SLOW(x, E_gov, M)`.
- **Variants:** 252 / 504 sessions; new awards only; top 3 cells. Expect 252.
- **Predictions:** positive. Doubt it if it equals AL76 minus AL79 with nothing of its own.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL81 · `gov_termination_event` — a contract terminated or money taken back
- **Thesis:** A termination for default or cause, or a large de-obligation, is the government cancelling work. It appears as a coded line in a database, days to months later, and is rarely reported.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `action_type_code` (termination for default, for cause, for convenience: exact codes to be read from the table), `obligation` < 0, `known`, `dod`; `mcap`.
- **Construction:** event = an action coded as a termination, or with `obligation` ≤ −max($10M, 0.2% of `mcap`). `x` = −2 for default or cause, −1 for convenience or a plain de-obligation. `HOLD(x, k, 63)`.
- **Variants:** default and cause only; de-obligations only; civilian only (fresh by days; DoD ones are 90 days old); `HOLD` 21 / 126. Expect civilian.
- **Predictions:** negative. Doubt it if de-obligations are routine close-outs with no sign (then keep terminations only).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### AL82 · `gov_peer_momentum` — companies that share a government customer
- **Thesis:** An IT integrator and a shipbuilder with the same Navy customer share budget news, though no industry code links them.
- **Origin:** adapted from Lee, Sun, Wang & Zhang (2019) (checked), with a shared-customer profile in place of patents.
- **Type · horizon:** relative value · weeks
- **Inputs:** government peers (D10), rebuilt quarterly; `ar`.
- **Construction:** `x` = weighted mean over government peers of their sum of `ar` over *t*−*L* … *t*−1. `pct_E(x)` daily, `E` = `E_gov` companies with at least 3 peers and trailing-year obligations / `mcap` ≥ 1%.
- **Variants:** *L* = 5 / 21; peers outside own `sic2`; threshold on government intensity 1% / 5%. Expect *L* = 21, outside `sic2`.
- **Predictions:** positive. Stronger the more government-dependent the company. Doubt it if the outside-industry version is flat.
- **Closest known factor / old idea:** industry momentum.
- **Priority:** C. Few names with high dependence.

#### AL83 · `gov_first_award_entrant` — a company's first sizeable federal award
- **Thesis:** A first award opens a customer that pays reliably and renews. For a commercial company it is a new line of business, announced nowhere prominent.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** the company's first mapped action or DoD row of at least $10M, with no mapped obligations in the 5 years before. Testable from 2015 (history starts 2010).
- **Construction:** `x` = 1. `HOLD(x, k, 126)`. `E` = `E_all`.
- **Variants:** threshold $5M / $10M / $25M; first DoD award for a company with only civilian history; scaled by min(award/`mcap`, 5%). Expect $10M.
- **Predictions:** positive. Doubt it if most events are name-matching artefacts (an alias that starts on a date): check with strict matches.
- **Closest known factor / old idea:** none.
- **Priority:** C.

## I. Lobbying

Eligible set `E_lob`. See D10 for `LQ`. Lobbying is tested on the full 2012-2023. Most filings arrive on the deadline evening, so a quarter's information lands on one session; scores change on the session after each deadline (about the 21st of January, April, July and October).

#### AL84 · `lob_intensity_level` — lobbying spend per dollar of market value
- **Thesis:** Lobbying is an investment in future rules, taxes and contracts. Its pay-off is uncertain and off the books, and the market gives little credit for it.
- **Origin:** Chen, Parsley & Yang (2015), "Corporate lobbying and firm performance" (checked): high lobbying intensity is followed by outperformance over three years. Later work disputes the sign.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `LQ` of the last 4 known quarters; `mcap`.
- **Construction:** `x` = log(1 + Σ `LQ`) − log(`mcap`), residualised on log(`mcap`) within `E_lob`. `SLOW(x, E_lob, M)`.
- **Variants:** 4 / 8 quarters; self-filers only; years of unbroken lobbying in place of spend; within `sic2`. Expect 4 quarters.
- **Predictions:** positive. Stronger in regulated industries (health, finance, energy, defence). Doubt it if it is a size or industry effect: the residualised, within-industry version must hold.
- **Closest known factor / old idea:** none in the old library; the brief lists lobbying as untouched.
- **Priority:** B.

#### AL85 · `lob_spend_spike` — a sudden jump in spend
- **Thesis:** A company raises its lobbying sharply when something specific is at stake, and that is more often a threat than a prize. The filing shows how seriously management takes it before the issue is in the news.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `LQ(q)` by quarter as first known; own history.
- **Construction:** `z` = `own_z`(log(1 + `LQ(q)`); 8, 6; floor 0.15) at the quarter's first use *s*. `x` = −min(`z`, 4) if `z` ≥ 1.5, else 0. `HOLD(x, s, 63)`.
- **Variants:** spikes only (above); spikes together with a new issue code (AL88); spike in `OUT` only (hired help); both tails (`x` = −`z`). Expect spikes with a new issue code.
- **Predictions:** negative. Doubt it if positive in both sub-periods: then spikes are benefit-seeking and the sign should be flipped and kept.
- **Closest known factor / old idea:** none.
- **Priority:** B. The sign is the question; either answer is usable.

#### AL86 · `lob_new_outside_registration` — a newly hired lobbying firm
- **Thesis:** A company with a settled lobbying operation hires an additional outside firm for a particular fight. The first report naming the new pair dates the problem.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** the first filing of each (`registrant`, `client`) pair mapped to the company, `self_filer` false; `n_covered`; the company's history. If registration forms are in the table (to be checked: the card describes quarterly reports only), use their `known`, which is not tied to the deadline and is fresher.
- **Construction:** for companies with at least 4 earlier quarters of filings: `n` = new outside registrants first known in the trailing 63 sessions. `x` = −`n` / √(1 + outside registrants in the 4 quarters before). `HOLD` through the 63 sessions.
- **Variants:** all new registrants; only those with `n_covered` > 0 (well-connected firms cost more and are hired for serious matters); only those whose `issue_codes` are new to the company; opposite sign for `issue_codes` in the benefit list of AL88. Expect new issue codes.
- **Predictions:** negative. Doubt it if the sign is positive for most issue codes.
- **Closest known factor / old idea:** AL85 in dollars; this is the discrete event.
- **Priority:** B.

#### AL87 · `lob_revolving_door_hire` — more former officials on the team
- **Thesis:** Lobbyists who held government posts bring access. A company that adds them is buying influence that works, and it shows up in outcomes over the next year.
- **Origin:** adapted from Blanes i Vidal, Draca & Fons-Rosen (2012), "Revolving door lobbyists" (from memory), which values the connection; the stock-return test is new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `lobbyists`, `covered_lobbyists` (name lists) per filing; latest filing per report.
- **Construction:** `c(window)` = distinct covered names / distinct lobbyist names across the company's reports in the window. `x` = `c`(last 2 known quarters) − `c`(quarters 5-8 back). `SLOW(x, E, M)`, `E` = companies with at least 5 distinct lobbyists.
- **Variants:** change in share; level; count of covered names appearing for the first time; self-filer reports only (in-house hires). Expect first-time covered names.
- **Predictions:** positive. Doubt it if it only mirrors AL85.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### AL88 · `lob_issue_category_entry` — the first time a company lobbies on an issue
- **Thesis:** New issue codes say what has changed for the company. Appropriations, defence or tax codes mean it is seeking a benefit; consumer-safety, tort, labour or environment codes mean it is defending against one.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `issue_codes` of each known quarter against the company's previous 8 quarters.
- **Construction:** a code is new if absent from all 8 earlier quarters. Benefit list: BUD, DEF, HOM, AER, GOV, SCI, TRA, ROD, TAX. Threat list: CSP, TOR, LBR, ENV, CAW, LAW, CIV, BNK, TRD. `x` = (new benefit codes − new threat codes) / √(1 + codes in the history). `HOLD(x, s, 126)` from the quarter's first use.
- **Variants:** signed (above); benefit only; threat only; TAX alone; TRD alone; the unsigned count of new codes (breadth), expected negative. Expect threat only.
- **Predictions:** positive for benefit, negative for threat. Doubt it if the two lists don't separate; the lists are a judgement made before seeing data and should not be re-fitted.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL89 · `lob_new_regulator_contact` — lobbying an enforcement agency for the first time
- **Thesis:** A company doesn't start talking to the Justice Department, the FTC or a safety regulator without a reason: an investigation, a merger review or a rule aimed at it.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `agencies` per filing against the previous 8 quarters.
- **Construction:** enforcement bodies: names containing "Justice", "Federal Trade Commission", "Securities & Exchange", "Consumer Financial Protection", "Environmental Protection", "Consumer Product Safety", "Highway Traffic Safety", "Occupational Safety", "Federal Communications". `x` = −min(number newly contacted, 3). `HOLD(x, s, 63)`.
- **Variants:** all listed; Justice and FTC only; "Food & Drug" for `E_fda` companies below the median `mcap`, with a positive sign (approaching a regulatory milestone); any new agency. Expect Justice and FTC.
- **Predictions:** negative, except the FDA variant. Doubt it if large companies, which contact everyone, drive it.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL90 · `lob_stop` — a company that stops lobbying
- **Thesis:** Closing a lobbying operation is a cost cut made under pressure, or a sign the company no longer has anything to defend.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `LQ` history; `termination`, `no_activity`.
- **Construction:** for a company with positive `LQ` in each of 8 consecutive quarters: event when the latest quarter, 30 days after its deadline, shows `LQ` = 0 (no report, or only `no_activity` or `termination` reports). `x` = −1. `HOLD(x, s, 126)`.
- **Variants:** full stop; a cut of at least 50% on the year before; termination reports from all outside firms at once. Expect the 50% cut (more events).
- **Predictions:** negative. Doubt it if stops follow acquisitions of the company (remove names with a pending deal: cross-source).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL91 · `lob_initiation` — a company's first lobbying report
- **Thesis:** Companies start lobbying when they have become large enough to be regulated or to win public business. Those that start do better afterwards than similar companies that don't.
- **Origin:** Hill, Kelly, Lockhart & Van Ness (2013), "Determinants and effects of corporate lobbying" (from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** the company's first mapped filing with a positive `amount`, none in the previous 5 years (filings from 2001).
- **Construction:** `x` = 1. `DECAY(x, k, 252)`. `E` = `E_all`.
- **Variants:** `DECAY` 126 / 252; self-filer initiation only (an in-house office is a commitment); scaled by first-year spend / `mcap`. Expect 252.
- **Predictions:** positive. Doubt it if negative in technology and health care (starting to lobby because scrutiny has arrived).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL92 · `lob_issue_peer_momentum` — companies lobbying on the same bills
- **Thesis:** Companies that lobby on the same bills are exposed to the same political outcome, across industries. When Washington news moves some of them, the rest follow.
- **Origin:** adapted from Lee, Sun, Wang & Zhang (2019) (checked), with a political-exposure profile.
- **Type · horizon:** relative value · weeks
- **Inputs:** `issues` text (bill numbers by the pattern "H.R. n", "S. n", "H.J.Res. n"), `issue_codes`, `amount`, trailing 8 quarters; `ar`.
- **Construction:** `BV_i` = vector over bill numbers, each filing's `amount` split equally over the bills it names. `LOBSIM` = cosine. Peers: top 20 with `LOBSIM` ≥ 0.2 **outside the company's `sic2`**. `x` = weighted mean of peers' sum of `ar` over *t*−*L* … *t*−1. `pct_E(x)` daily, `E` = companies with at least 3 peers.
- **Variants:** bills (above); `issue_codes` in place of bills (coarser, more names); *L* = 5 / 21; peers in any industry. Expect bills, *L* = 21.
- **Predictions:** positive. Doubt it if bill overlap just picks the largest companies, which lobby on everything: weight each bill by the inverse of the number of companies naming it.
- **Closest known factor / old idea:** industry momentum.
- **Priority:** C.

#### AL93 · `lob_leads_awards` — a contractor lobbying harder on appropriations
- **Thesis:** A contractor raises its lobbying on budget and defence issues when a programme decision is near. On average the money follows, a year or so later.
- **Origin:** new; joins two tables of this cluster.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** filings whose `issue_codes` include BUD, DEF, HOM, AER or GOV; `LQ` restricted to them; `E_gov` membership (held at its last value after 2021, since contract data stop there).
- **Construction:** `x` = `own_z`(log(1 + restricted spend over the last 2 known quarters); 8 half-years, 4; floor 0.15). `SLOW(x, E, M)`, `E` = `E_gov` ∩ `E_lob`.
- **Variants:** own z-score; year-on-year growth; filings naming a defence agency in `agencies`; lobbying dollars per dollar of trailing obligations (level). Expect year-on-year growth.
- **Predictions:** positive. On 2012-2021 the mechanism can be checked directly: the score should lead AL76's obligation growth by 2-6 quarters. Doubt it if it doesn't.
- **Closest known factor / old idea:** AL85, restricted to where the pay-off is measurable.
- **Priority:** B.

#### AL94 · `lob_late_amended` — late and corrected reports
- **Thesis:** A company that files its own lobbying reports late, or has to correct the amounts, has weak internal controls. The same weakness shows elsewhere.
- **Origin:** new; by analogy with late SEC filers.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `self_filer` reports: `filing_date` against the deadline (quarter end + 20 days); `amendment` rows whose `amount` differs from the original by at least 10%.
- **Construction:** `x` = −(late reports (more than 5 days after the deadline) + amended reports) over the trailing 8 quarters / 8. `SLOW(x, E, M)`, `E` = self-filers.
- **Variants:** late only; amended only; 4 / 8 quarters. Expect late only.
- **Predictions:** negative. Doubt it if lateness is common and uninformative (more than a fifth of filers).
- **Closest known factor / old idea:** quality.
- **Priority:** C.

## J. Congress

***Private research only (Ethics in Government Act). Fields are described; no rows are reproduced.*** Filings from 2014, so tests run 2014-2023, and theses that need a member's history start in 2016. Eligible set `E_all`: a company with no qualifying trade has score 0. See D11. Every date used is the filing's `known`, never the transaction date; the transaction date enters only as a property of a trade already disclosed. Published evidence for the years after the STOCK Act is weak (Belmont, Sacerdote, Sehgal & Van Hoek 2022, checked: little sign of skill, though sold stocks did worse), so the plain versions rank low and the conditioned ones carry the hope.

#### AL95 · `cong_net_breadth` — how many members are buying against selling
- **Thesis:** One member's trade is noise. Several members independently buying the same stock in the same weeks share a source: a briefing, a committee, a home-state employer.
- **Origin:** Ziobrowski et al. (2004, 2011) on congressional portfolios (from memory); new construction of old `dx_congress_cluster`.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `CT`: member, `dir`, `k`, `owner`, `chamber`, `transaction_date`.
- **Construction:** `B`, `S` = distinct members with a purchase, a sale known in the trailing 63 sessions. `NB` = (`B` − `S`) / √(`B` + `S` + 1). `x` = `NB` − the mean of `NB` at the 8 previous quarter-ends (the stock's usual level: large companies are always being traded by someone). Daily.
- **Variants:** (a) net, own-history adjusted; (b) purchases only, unadjusted (the old idea); (c) sales only; (d) clusters by transaction date: at least 3 members with `transaction_date` within 10 days of each other, counted once all are known; (e) `owner` self only; (f) 21 / 126 sessions. Expect (d).
- **Predictions:** positive. Stronger outside the 100 largest companies. Doubt it if (b) and (a) are both flat.
- **Closest known factor / old idea:** old `dx_congress_cluster` (0.23 best, 0.12 median).
- **Priority:** C.

#### AL96 · `cong_committee_linked` — trades by members who oversee the company
- **Thesis:** A member of the committee that writes a company's rules or funds its contracts knows things about it that other members don't. Their trades in such companies are the informed subset.
- **Origin:** adapted from the committee-power literature (e.g. Cohen, Coval & Malloy 2011, from memory); the link built from the company's own contracts and lobbying is new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `CT`; `committee_spells` (member on the committee at `transaction_date`; spells from 2012-11, late by days to weeks, never early); `committees.name`, `jurisdiction`; the company's DoD and lobbying records (this cluster).
- **Construction:** a trade is *linked* if the member sits on a committee matched to the company by this map, fixed before testing:
  - Armed Services and Appropriations ↔ companies with at least 6 DoD rows or DoD obligations ≥ 1% of `mcap` in the trailing 3 years (membership held after 2021);
  - Energy and Commerce, Ways and Means, Senate HELP and Finance ↔ `E_fda`;
  - any committee ↔ companies whose lobbying `issue_codes` of the trailing 8 quarters include the committee's area: Financial Services and Banking ↔ FIN, BAN, INS; Energy ↔ ENG, FUE; Agriculture ↔ AGR; Transportation and Commerce ↔ TRA, AVI, RRR, TEC; Judiciary ↔ CPT.
  
  `x` = Σ `dir`·(1 + [`title` contains Chair or Ranking]) over linked trades known in the trailing 63 sessions.
- **Variants:** linked (above); **unlinked trades as the placebo**; leadership only; subcommittee level (committee codes with digits); purchases only; `HOLD` 126. Expect linked purchases.
- **Predictions:** positive, and clearly above the placebo. Doubt it if linked and unlinked trades perform alike.
- **Closest known factor / old idea:** old `dx_congress_cluster` treated all members alike; the brief lists committee-linked trades as untouched.
- **Priority:** B. The one congressional idea with a specific information channel.

#### AL97 · `cong_conviction_size` — a trade much larger than the member's usual
- **Thesis:** Most disclosed trades are small and routine. A trade several times the member's normal size is a decision someone thought about.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `amt`, member history (at least 10 earlier trades in the previous 3 years; from 2016).
- **Construction:** `c` = log(`amt` / the member's median `amt` over earlier trades). `x` = Σ `dir`·`c` over trades with `c` ≥ log 4 known in the trailing 63 sessions.
- **Variants:** relative size (above); absolute: `amount_low` ≥ $100k / $250k; purchases only. Expect relative, purchases.
- **Predictions:** positive. Doubt it if absolute size does better (then it picks wealthy members, not conviction).
- **Closest known factor / old idea:** insider-trade size effects.
- **Priority:** C.

#### AL98 · `cong_new_position_exit` — first purchases and complete sales
- **Thesis:** Opening a position in a stock never held before, or selling all of one, takes a view. Topping up and trimming don't.
- **Origin:** new; by analogy with opportunistic against routine insider trades (Cohen, Malloy & Pomorski 2012, from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `CT` history per member and security; `type` (full or partial sale). From 2016.
- **Construction:** *first* = a purchase with no earlier trade by that member in that company. *exit* = a full sale. `x` = (number of first purchases − number of exits) known in the trailing 63 sessions. Drop members with more than 200 trades in the previous year (managed accounts).
- **Variants:** first purchases only; exits only; several same-direction trades by one member within 30 days (building or unwinding); without the managed-account filter. Expect exits.
- **Predictions:** positive for firsts, negative for exits. Doubt it if routine trades do as well.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL99 · `cong_member_skill` — follow the members whose past trades worked
- **Thesis:** If any members trade on better information, they are the same ones year after year. A running score of each member's past disclosed trades picks them out without knowing why.
- **Origin:** new for Congress; standard for analysts and insiders.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `CT`; `ar` after each past trade's `k`. From 2016.
- **Construction:** for member *m* at *t*: over the member's trades with `k` ≤ *t* − 84 sessions, `s_m` = mean of `dir`·(sum of `ar` over *k*+1 … *k*+63)/(`σ63`·√63), times *n*/(*n* + 20) with *n* the number of such trades (at least 10). `x` = Σ `dir`·`s_m` over trades known in the trailing 63 sessions.
- **Variants:** shrinkage constant 10 / 20 / 40; purchases only; members in the top fifth of `s_m` only; skill measured from the transaction date instead (what the member earned, not what a follower could). Expect top fifth.
- **Predictions:** positive if skill persists. Doubt it if `s_m` has no persistence from one half of a member's history to the other.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL100 · `cong_unrealised_info` — disclosed trades that haven't paid off yet
- **Thesis:** By the time a trade is disclosed, weeks have passed. If the stock has already moved the member's way, whatever they knew is in the price. If it hasn't, it may still be ahead.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `transaction_date`, `k`, `dir`; `ar`, `σ63`.
- **Construction:** `u` = `dir`·(sum of `ar` from the session after `transaction_date` to *k*−1) / (`σ63`·√(sessions in that span)). `x` = `dir`·clip(1 − `u`, 0, 2), for trades with a span of at least 5 sessions. `HOLD(x, k, 42)`.
- **Variants:** continuous (above); binary (`u` ≤ 0); purchases only; spans of at least 20 sessions; linked trades of AL96 only. Expect purchases, binary.
- **Predictions:** positive. Doubt it if trades that already paid (`u` > 1) continue as strongly (then it is momentum).
- **Closest known factor / old idea:** short-term reversal on the buy side: the variant on linked trades separates information from that.
- **Priority:** B. Uses the disclosure delay instead of suffering from it.

#### AL101 · `cong_disclosure_pop_reversal` — the copy-trade bump fades
- **Thesis:** Disclosures are now tracked and copied by retail accounts. In a thinly traded stock the copying moves the price on the day after filing, and the move has nothing behind it.
- **Origin:** new.
- **Type · horizon:** reversal · days
- **Inputs:** purchases in `CT`; `ar[k]`, `σ63`, `dv63`.
- **Construction:** for a purchase whose company is in the lower half of the universe by `dv63`: if `ar[k]` ≥ 1.5·`σ63[k]`, `x` = −`ar[k]`/`σ63[k]`. `HOLD(x, k+1, 5)`.
- **Variants:** 2020 on only (when trackers became popular); members in the top tenth by number of trades in the past year; any reaction sign; `HOLD` 3 / 10. Expect 2020 on.
- **Predictions:** negative after the bump, and absent before 2020. Doubt it if the reversal equals that of any 1.5-σ day.
- **Closest known factor / old idea:** short-term reversal.
- **Priority:** C.

#### AL102 · `cong_filing_lag` — trades disclosed past the legal limit
- **Thesis:** The law allows 45 days. A purchase disclosed later than that was either forgotten or kept quiet; the second kind is worth more.
- **Origin:** new; the brief's question.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `lag_days`, `dir`, `k`.
- **Construction:** `x` = Σ `dir` over trades with `lag_days` > 45 known in the trailing 63 sessions.
- **Variants:** late (> 45); very late (> 90); prompt (≤ 10) as the comparison; purchases only; late trades by members with no other late filing in 2 years (not habitually late). Expect not-habitually-late purchases.
- **Predictions:** positive for late purchases relative to prompt ones. Doubt it if late trades are simply stale (no effect) or if habitual latecomers drive it.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL103 · `cong_pre_vote_trades` — trades made just before a relevant vote
- **Thesis:** A member who trades a company shortly before voting on a bill that affects its sector has acted with the bill in mind. The trade is disclosed after the vote, when the bill's effect on the company is still being worked out.
- **Origin:** new; the brief's question.
- **Type · horizon:** event · weeks
- **Inputs:** `CT`; `vv_rollcalls` (`date`, `vote_question`, `vote_desc`, `dtl_desc`, known the session after) and `vv_votes` through `congress_member_link.icpsr`.
- **Construction:** relevant votes: `vote_question` on passage, concurrence or a conference report, with a description matching a sector's keywords, fixed before testing: defence ("defense authorization", "defense appropriations") ↔ the DoD companies of AL96; health ("medicare", "prescription drug", "health care") ↔ `E_fda`; finance ("bank", "financial", "securities") ↔ `sic2` 60-62; energy ("energy", "oil", "pipeline") ↔ `sic2` 13, 29, 49. A trade qualifies if the member voted on such a bill within 30 days after `transaction_date`. `x` = Σ `dir` over qualifying trades. `HOLD(x, k, 20)`.
- **Variants:** all qualifying; purchases by yea voters and sales by nay voters only; 14 / 30 / 60 days; committee-linked members only. Expect purchases by yea voters.
- **Predictions:** positive. Doubt it if there are too few events to tell (likely; report the count).
- **Closest known factor / old idea:** none.
- **Priority:** C.

## K. Wikipedia page views

**Every thesis here covers the former top-1,000 names only** (`E_wiki`; the new ranks 1,001-2,000 have no views yet). See D12 for `AX`, `ATTZ`, `ATTRES` and the restart at the 2015-05 definition break. Views of calendar day *d* are used from `known_lag2`. Articles often serve as brand pages, so attention is to the name, not only the stock. Results should be read for 2012-2015-04, 2015-07-2019 and 2020-2023 separately.

#### AL104 · `wiki_unexplained_attention` — attention with no price move behind it, as good news
- **Thesis:** People read about a company before they buy it, and far more people can buy than can short. A rise in readers that neither the price nor the volume explains is the start of buying interest, or of news that insiders to the story already expect.
- **Origin:** Da, Engelberg & Gao (2011), "In search of attention", and Barber & Odean (2008) (from memory): attention predicts higher prices over the next two weeks. The old library tested the opposite sign and was wrong-way in every variant. Moat et al. (2013) (checked) studied index-level falls after views of financial topic pages, a different object.
- **Type · horizon:** drift · weeks
- **Inputs:** `ATTRES_n` (views, `ar`, `avol`).
- **Construction:** `x` = clip(`ATTRES_3`, ±4). `pct_E(x)` daily within `E_wiki`.
- **Variants:** *n* = 1 / 3 / 7; *n* = 28 (a slow build); spikes only (`ATTRES_3` ≥ 2, held 10 sessions); `ATTZ_3` without residualising (the old signal with its sign flipped); `views_desktop`. Expect *n* = 3.
- **Predictions:** positive for 1-4 weeks. Stronger in the lower half of the former top 1,000 and for consumer-facing names. Doubt it if the sign differs between 2015-2019 and 2020-2023, or if it lives only in the 2014-07 to 2015-04 bot-burst months.
- **Closest known factor / old idea:** old `dx_wiki_abn_attention` (−1.03 best, −1.11 median with a negative sign) and `dx_attention_no_materiality` (1.22, with news). This is the in-cluster version: attention unexplained by price and volume.
- **Priority:** A. The old result is a strong, consistent effect with the sign now set by a mechanism.

#### AL105 · `wiki_attention_move_reversal` — a big move that everyone watched
- **Thesis:** When a large price move comes with a crowd of readers, individuals are trading on it, and they push it too far.
- **Origin:** adapted from Da, Engelberg & Gao (2011) and Barber & Odean (2008), from memory.
- **Type · horizon:** reversal · days
- **Inputs:** `ATTZ_3`; `ar`, `σ63`.
- **Construction:** `m` = (sum of `ar` over *t*−2 … *t*−1) / (`σ63`·√2). If |`m`| ≥ 2: `x` = −`m`·min(max(`ATTZ_3`, 0), 4)/2, placed at *t*. `HOLD(x, t, 5)`.
- **Variants:** 1 / 2 / 3-session moves; up moves only; down moves only; mobile-led attention only (AL107). Expect up moves.
- **Predictions:** reversal that grows with attention; stronger after up moves. Doubt it if the reversal is no larger than for big moves with average attention.
- **Closest known factor / old idea:** short-term reversal; attention says when it is stronger.
- **Priority:** B.

#### AL106 · `wiki_quiet_move_drift` — a big move nobody looked up
- **Thesis:** A large move with no rise in readers was made by a few informed traders. The rest of the market hasn't noticed, and the move continues.
- **Origin:** adapted from the limited-attention literature (Hirshleifer, Lim & Teoh 2009, from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** as AL105.
- **Construction:** with `m` as in AL105 and |`m`| ≥ 2: if `ATTZ_3` ≤ 0, `x` = `m`, else 0. `DECAY(x, t, 20)`.
- **Variants:** `ATTZ_3` ≤ 0 / ≤ −0.5; also requiring mean `avol` ≤ 0.5 over the move; `DECAY` 10 / 40. Expect `ATTZ_3` ≤ 0.
- **Predictions:** continuation. Together with AL105 the prediction is a slope: the more attention, the less continuation. Doubt it if quiet moves reverse as much as watched ones.
- **Closest known factor / old idea:** momentum and short-term reversal, split by attention.
- **Priority:** B.

#### AL107 · `wiki_desktop_vs_mobile` — who is reading: desks or phones
- **Thesis:** A professional researching a company reads at a desk; the public reads on a phone. A rise in desktop readers that phones don't share is institutional homework, which precedes informed buying.
- **Origin:** adapted from Ben-Rephael, Da & Israelsen (2017) on institutional against retail attention (from memory); the device split on Wikipedia is new.
- **Type · horizon:** event · weeks
- **Inputs:** `views_desktop` and `views` − `views_desktop`, from 2015-07 (after the break, when both count people).
- **Construction:** build `ATTZ_3` separately on the desktop series (`AD`) and the rest (`AM`). `x` = clip(`AD` − `AM`, ±4). `pct_E(x)` daily.
- **Variants:** the difference; desktop spike with phones flat (`AD` ≥ 2 and `AM` < 1), held 10 sessions; phone spike with desktop flat, negative sign, held 5 sessions; weekdays only. Expect the desktop-only spike.
- **Predictions:** positive for desktop-led attention; phone-led attention neutral to negative. Doubt it if the two series are too correlated to separate (above 0.9).
- **Closest known factor / old idea:** none; the brief's question.
- **Priority:** B.

#### AL108 · `wiki_weekday_vs_weekend` — working-day readers against weekend readers
- **Thesis:** The same split by time: weekday readers include professionals, weekend readers are the public. It works across the whole sample, before and after 2015.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `AX` by day of week.
- **Construction:** each Tuesday (when Sunday's views pass `known_lag2`): `WD` = mean `AX` over the last 5 weekdays, `WE` = mean `AX` over the last weekend, each divided by its own 180-day MAD. `x` = clip(`WD` − `WE`, ±4), carried for 5 sessions.
- **Variants:** one week (above); 4-week average (a slow shift in audience); the weekend term alone (see AL112). Expect the 4-week average.
- **Predictions:** positive for weekday-led attention. Doubt it if it disagrees in sign with AL107 after 2015.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### AL109 · `wiki_yoy_growth` — more readers than a year ago
- **Thesis:** For a company whose article is its brand page, year-on-year growth in readers follows growth in customers and comes before reported sales.
- **Origin:** new construction of old `dx_wiki_demand_trend`, with seasonal matching and redirects.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `views`, `views_redirects`; the same days a year earlier.
- **Construction:** `x` = log(1 + sum of *v* over the trailing 28 days) − log(1 + the sum over the same 28 days a year earlier), minus the `E_wiki` median of that difference. Not computed when the two windows straddle 2015-05-01 or a `page_id` change. `SLOW(x, E_wiki, W)`.
- **Variants:** 28 / 91 days; `views_redirects` only (searches by product, brand or former name); consumer industries only; the change in `x` over 13 weeks. Expect redirects, 91 days.
- **Predictions:** positive. Stronger for consumer-facing names. Doubt it if it works only outside consumer industries (then it is attention, not demand, and AL104 covers it).
- **Closest known factor / old idea:** old `dx_wiki_demand_trend` (0.15 best, −0.08 median).
- **Priority:** C.

#### AL110 · `wiki_neglect_premium` — companies people have stopped reading about
- **Thesis:** A company whose readership has sunk well below its own past is off the radar. Neglected stocks are cheap for that reason and recover as attention returns.
- **Origin:** adapted from Fang & Peress (2009) on media coverage and the neglected-firm effect (from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `views` over the trailing 91 days and the 3 years before (at least 1 year), not straddling the break.
- **Construction:** `x` = −[log(median daily *v* over the trailing 91 days) − log(median daily *v* over the earlier window)], minus the `E_wiki` median. `SLOW(x, E_wiki, M)`.
- **Variants:** 1 / 3 years of history; 91 / 182 recent days; only names with `PRE(250)` < 0 (neglected and fallen). Expect 3 years.
- **Predictions:** positive for falling attention. Doubt it if it is a loser-reversal effect only (check against 12-month return).
- **Closest known factor / old idea:** long-term reversal.
- **Priority:** C.

#### AL111 · `wiki_peer_attention_spill` — a crowd at a competitor's page
- **Thesis:** When a competitor's page fills with readers on a day its stock moves, the news is often about the industry. The company's own stock catches up over the next days.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** `ATTZ_2` and `ar` of peers: the 10 `E_wiki` names in the same `sic2` with the highest daily `ar` correlation over the trailing 252 sessions.
- **Construction:** for each peer *j* with `ATTZ_2` ≥ 2: `e_j` = (sum of `ar_j` over the 2 sessions) / (`σ63_j`·√2). `x_i` = mean of `e_j` over such peers, for companies whose own `ATTZ_2` < 1; else 0. `HOLD(x, t, 3)`.
- **Variants:** `sic2` peers; technology peers (D8); `ATTZ` threshold 2 / 3; `HOLD` 5. Expect `sic2` peers, 3 sessions.
- **Predictions:** positive (the company follows the watched peer). Doubt it if peer returns without the attention filter do as well.
- **Closest known factor / old idea:** industry lead-lag.
- **Priority:** C.

#### AL112 · `wiki_weekend_attention` — weekend readers, Monday buyers
- **Thesis:** Individuals research at the weekend and trade in the following days. Unusual weekend readership is a preview of their orders.
- **Origin:** new.
- **Type · horizon:** event · days
- **Inputs:** `AX` on Saturday and Sunday.
- **Construction:** `w` = mean `AX` over the last weekend / the 180-day MAD of weekend `AX`. `x` = clip(`w`, ±4), placed on Tuesday (Sunday's views pass `known_lag2`). `HOLD(x, Tuesday, 3)`.
- **Variants:** Tuesday start with `known_lag2`; Monday start with `known` (one day in thirty is late: report both); held 5 sessions; names with a negative Friday `ar` only (dip buyers). Expect the Monday start.
- **Predictions:** positive for a few sessions. Doubt it if the Monday-start result vanishes with the safe lag.
- **Closest known factor / old idea:** AL104 on a fixed weekly clock.
- **Priority:** C.

#### AL113 · `wiki_attention_after_drop` — readers who don't go away after bad news
- **Thesis:** After a sharp fall, attention normally fades in two or three days. When it stays high for a week, the story is still developing, and more of it is bad.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `AX`, `ATTZ`; `ar`, `σ63`.
- **Construction:** event: sum of `ar` over 2 sessions ≤ −3·`σ63`·√2, ending at session *e*. `P` = (mean `AX` over calendar days 3-7 after *e*) / max(mean `AX` over days 0-2, 0.2). `x` = −clip(`P`, 0, 2), placed at the first session where day 7 has passed `known_lag2`. `HOLD(x, s, 15)`.
- **Variants:** fall threshold 2 / 3 σ; persistence over days 3-7 / 5-14; the mirror after sharp rises (positive sign). Expect 3 σ, days 3-7.
- **Predictions:** negative for persistent attention. Doubt it if persistent attention marks dip-buying and the stock rebounds.
- **Closest known factor / old idea:** post-event drift.
- **Priority:** C.

#### AL114 · `wiki_glamour_level` — famous for its size
- **Thesis:** Companies with far more readers than their size warrants are household names. Familiar stocks are over-owned by individuals and earn less.
- **Origin:** adapted from Fang & Peress (2009), from memory.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** median daily `views` over the trailing 91 days; `mcap`; `sic2`.
- **Construction:** `x` = −(log(median *v*) residualised on log(`mcap`) and `sic2` dummies across `E_wiki` that month). The comparison is within one day's definition of views, so the 2015 break doesn't matter except for windows that straddle it. `SLOW(x, E_wiki, M)`.
- **Variants:** with and without `sic2` dummies; `views_article` only (excluding redirects); 182-day median. Expect with dummies.
- **Predictions:** negative for famous names. Doubt it if it is just the low-volatility or quality factor (famous names are large, stable brands).
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C.

## L. Combinations within this cluster

#### AL115 · `pat_value_low_wiki_attention` — well-received grants that drew no readers
- **Thesis:** The old library's best patent result paired a valuable grant with little news. Page views give the same "nobody noticed" test without the news source.
- **Origin:** new construction of old `dx_patent_grant_low_attn`.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** grant weeks and `r_g` (AL48); `ATTRES_3` measured on the days *g* … *g*+2 (usable from *g*+4). **Former top-1,000 names only.**
- **Construction:** `x` = Σ max(`r_g`, 0)·[`ATTRES_3` ≤ 0] over grant weeks in the trailing 26 weeks with *g*+4 ≤ *t*. `SLOW(x, E, W)`, `E` = `E_pat` ∩ `E_wiki`.
- **Variants:** `r_g` (above); KPSS `xi`/`mcap` in place of `r_g`; `ATTZ_3` in place of the residual; the complement (grants with attention), expected weaker. Expect `r_g` with the residual.
- **Predictions:** positive, and above its complement. Doubt it if grants with and without attention do alike.
- **Closest known factor / old idea:** old `dx_patent_grant_low_attn` (1.10); AL47, AL48.
- **Priority:** B.

#### AL116 · `rec_then_replacement_clearance` — the fix reaches the market
- **Thesis:** After a serious device recall the company must redesign and re-clear the product. The new clearance is the moment the lost sales can come back, and it sits unannounced in the weekly list.
- **Origin:** new; joins the recall and device tables.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** device recall events with `sev` ≥ 3 (AL22) or a recall surge (AL23 score ≤ −2); later traditional 510(k) clearances or product-type PMA supplements (AL18) of the same company.
- **Construction:** event: the first such clearance or supplement known 2-18 months after the recall event. `x` = +1. `HOLD(x, k, 126)`. `E` = `E_dev`.
- **Variants:** first clearance; a clearance whose `device_name` or `trade_name` shares a word of at least 6 letters with the recall's `product_description`; `HOLD` 63. Expect the name-matched version.
- **Predictions:** positive. Doubt it if clearances after recalls do no better than clearances in general (AL14).
- **Closest known factor / old idea:** AL26; this has a dated trigger.
- **Priority:** C.

---

## Conditioners

Variables that may not predict returns alone but should change how strongly other signals work. Each is a daily value per company (or per day, where stated), built point in time under D0-D12. No sign is predicted.

#### ALC1 · `wiki_attention_state` — how closely the stock is being watched now
- **Measures:** current abnormal readership. *Former top-1,000 names only.*
- **Inputs · timing:** `ATTZ_3`, `ATTZ_7` (D12), from `known_lag2`.
- **Construction:** `ATTZ_3`, clipped to ±4; also its 20-session mean.
- **Variants:** 1 / 3 / 7 days; `ATTRES_3`; an indicator for `ATTZ_3` ≥ 2.
- **Should strengthen / weaken:** strengthens short-term reversal and reactions to scheduled events (earnings, FDA decisions); weakens drift after news (fast pricing). Low values should strengthen every slow-diffusion signal in this file (AL47, AL48, AL62, AL71).
- **Origin:** Da, Engelberg & Gao (2011), from memory.

#### ALC2 · `wiki_desktop_share` — professional share of the audience
- **Measures:** the share of readers at desks, against the company's norm. *Former top-1,000 only; from 2015-07.*
- **Inputs · timing:** `views_desktop` / `views` over the trailing 28 days, from `known_lag2`.
- **Construction:** the share, minus the company's 1-year median share, minus the day's cross-sectional median.
- **Variants:** 7 / 28 / 91 days; weekdays only; the level, ranked within `sic2`.
- **Should strengthen / weaken:** a high share should strengthen drift after information events and weaken reversal; a low (phone-led) share should strengthen reversal and sentiment effects.
- **Origin:** new.

#### ALC3 · `wiki_attention_volatility` — how spiky a company's readership is
- **Measures:** the tendency to attract bursts of attention. *Former top-1,000 only.*
- **Inputs · timing:** daily `AX` over the trailing 180 days.
- **Construction:** 1.4826·MAD of `AX`; also the number of days with `AX` above 3 MADs.
- **Variants:** 90 / 180 / 365 days; share of spikes that fell on days with negative `ar`.
- **Should strengthen / weaken:** strengthens reversal and lottery-type effects; weakens momentum.
- **Origin:** new.

#### ALC4 · `wiki_market_attention` — the public's attention to stocks in general
- **Measures:** a daily, market-wide reading of how many people are looking companies up. One value per day.
- **Inputs · timing:** the cross-sectional median of `A[d]` over `E_wiki` (the term D12 removes), from `known_lag2`.
- **Construction:** the median, smoothed over 5 days, as a z-score against its trailing year. Unusable from 2014-07 to 2015-06 (bot bursts, then the break).
- **Variants:** median / 75th percentile; desktop only; phone only.
- **Should strengthen / weaken:** high values (crowded, retail-heavy markets) should strengthen reversal and weaken slow fundamental signals.
- **Origin:** new.

#### ALC5 · `wiki_visibility` — a household name or not
- **Measures:** long-run readership relative to size. *Former top-1,000 only.*
- **Inputs · timing:** AL114's residual before the sign flip.
- **Construction:** as AL114, carried monthly.
- **Variants:** with / without `sic2` dummies.
- **Should strengthen / weaken:** low visibility should strengthen drift and lead-lag signals (earnings drift, technology-peer momentum); high visibility should strengthen sentiment and reversal signals.
- **Origin:** Fang & Peress (2009), from memory.

#### ALC6 · `pat_tech_focus` — how concentrated the company's technology is
- **Measures:** whether the company is a specialist or a conglomerate in technology space.
- **Inputs · timing:** `TV_i` (D8), monthly.
- **Construction:** Herfindahl of `TV_i`; missing outside `E_pat`.
- **Variants:** on `cpc_subclass` / `cpc_group`; number of classes holding half the patents.
- **Should strengthen / weaken:** high focus should strengthen technology-peer momentum (as Lee et al. found), AL65-AL69 and any industry-relative signal.
- **Origin:** Lee, Sun, Wang & Zhang (2019), checked.

#### ALC7 · `pat_tech_uniqueness` — how far the company stands from everyone else
- **Measures:** absence of close technology peers; hard-to-value technology.
- **Inputs · timing:** `TECHSIM` (D8), monthly.
- **Construction:** 1 − the mean `TECHSIM` to the company's 10 nearest companies.
- **Variants:** 5 / 10 / 30 nearest; within `sic2` only.
- **Should strengthen / weaken:** high uniqueness should strengthen slow-information signals (drift after earnings and news) and weaken pairs and peer-relative signals (no good hedge).
- **Origin:** new.

#### ALC8 · `pat_intensity` — an innovation-driven company or not
- **Measures:** patent output relative to size.
- **Inputs · timing:** `N_156`, `mcap`.
- **Construction:** log(1 + `N_156`) residualised on log(`mcap`) across the universe; non-patentees take the lowest value.
- **Variants:** patents / claims; 3 / 5 years; an indicator for `E_pat`.
- **Should strengthen / weaken:** should strengthen signals on intangibles (R&D, growth, analyst disagreement) and weaken book-value signals, which miss these companies' assets.
- **Origin:** new.

#### ALC9 · `pat_citation_centrality` — a hub in the citation network
- **Measures:** how many companies build on this one's patents.
- **Inputs · timing:** `firm_citation_links` of the trailing 5 years (`self_cite` false), by `known`.
- **Construction:** PageRank of the company in the directed company graph (edge from citing to cited, weight = `cites`), recomputed quarterly.
- **Variants:** PageRank; number of distinct citing companies; out-degree (dependence on others).
- **Should strengthen / weaken:** hubs should lead: their news should predict linked companies (strengthens AL64 from the hub's side); high dependence on others should strengthen the company's response to upstream returns.
- **Origin:** new.

#### ALC10 · `pat_grant_week_flag` — a grant day for this company
- **Measures:** a dated, recurring information event.
- **Inputs · timing:** `weekly`, known on the grant date.
- **Construction:** 1 on the session of a grant date with `patents` > 0 and the two after; the week's `SURGE` (AL60) as intensity.
- **Variants:** any grant / large batch only.
- **Should strengthen / weaken:** should weaken short-term reversal on those sessions (moves carry information) and strengthen momentum-type signals.
- **Origin:** new.

#### ALC11 · `gov_dependence` — how much of the company is government business
- **Measures:** exposure to federal demand. *Contract data 2012-2021; hold the last value after.*
- **Inputs · timing:** obligations known in the trailing 252 sessions; `mcap`.
- **Construction:** `ihs`(obligations / `mcap`); 0 outside `E_gov`.
- **Variants:** DoD only / civilian only; 1 / 3 years.
- **Should strengthen / weaken:** high dependence should weaken sensitivity to the business cycle (defensive in downturns), strengthen every thesis of section H, and change behaviour around budget deadlines and shutdowns (cross-source with macro dates).
- **Origin:** old `dx_gov_dependency`, without financial statements.

#### ALC12 · `gov_agency_concentration` — one customer or many
- **Measures:** concentration of government business in a single buying office.
- **Inputs · timing:** `GV_i` (D10).
- **Construction:** Herfindahl of `GV_i` over sub-agencies.
- **Variants:** by sub-agency / by product line / by single largest contract's share of trailing obligations.
- **Should strengthen / weaken:** high concentration should strengthen AL73, AL79, AL81 and reactions to single awards; low concentration should weaken them.
- **Origin:** new.

#### ALC13 · `gov_fiscal_calendar` — where we are in the federal fiscal year
- **Measures:** the spending rush before 30 September and the lull after. One value per day.
- **Inputs · timing:** the calendar; the number and value of DoD rows in the trailing 20 release days against the trailing year.
- **Construction:** (i) sessions to 30 September; (ii) z-score of trailing-20-day announced value.
- **Variants:** calendar only; flow only; an August-September indicator.
- **Should strengthen / weaken:** in the rush, single awards carry less information (AL70, AL71 weaker) and droughts carry more (AL73 stronger).
- **Origin:** new.

#### ALC14 · `lob_political_exposure` — how much policy matters to the company
- **Measures:** a revealed measure of regulatory and political stakes.
- **Inputs · timing:** AL84's residual; number of distinct `issue_codes` over 8 quarters.
- **Construction:** AL84's residual, carried monthly; 0 outside `E_lob`.
- **Variants:** spend / issue breadth / share of spend through outside firms.
- **Should strengthen / weaken:** high exposure should strengthen reactions around elections, roll-call votes and rule deadlines (cross-source with macro), and strengthen AL96 and AL103.
- **Origin:** new.

#### ALC15 · `lob_issue_heat` — the company's issues are in play
- **Measures:** whether total lobbying on the company's issue areas, by all clients, is surging.
- **Inputs · timing:** all filings (mapped or not) by `issue_codes`, amount split equally over a filing's codes; the company's own code weights over 8 quarters.
- **Construction:** `heat_c` = log(total spend on code *c* in the last 2 known quarters) − log(the same a year earlier). Company value = weighted mean of `heat_c` by its own code weights.
- **Variants:** dollars / number of filers; 2 / 4 quarters.
- **Should strengthen / weaken:** high heat means policy uncertainty: it should strengthen volatility and dispersion-related signals and AL85, AL86, AL88, and weaken slow fundamental signals whose pay-off depends on the rules staying put.
- **Origin:** new.

#### ALC16 · `cong_trading_activity` — how much Washington trades the stock
- **Measures:** breadth of congressional trading in the company. *From 2014; private research only.*
- **Inputs · timing:** `CT`, by `k`.
- **Construction:** distinct members with any trade known in the trailing 252 sessions, residualised on log(`mcap`).
- **Variants:** members / trades; 1 / 2 years; purchases only.
- **Should strengthen / weaken:** should strengthen AL95-AL103 (more trades, less noise) and mark names exposed to copy-trading flows (AL101).
- **Origin:** new.

#### ALC17 · `cong_disagreement` — members on both sides
- **Measures:** whether members are buying and selling the same stock at once.
- **Inputs · timing:** `B`, `S` of AL95.
- **Construction:** min(`B`, `S`) / max(`B` + `S`, 1), trailing 63 sessions.
- **Variants:** 63 / 126 sessions; by dollar ranges.
- **Should strengthen / weaken:** high disagreement should weaken AL95 and AL97.
- **Origin:** new.

#### ALC18 · `trial_pipeline_concentration` — a one-drug company or a portfolio
- **Measures:** how binary the company's future is.
- **Inputs · timing:** `CV_i` (D9); count of distinct late-phase programmes (AL45's `n`).
- **Construction:** Herfindahl of `CV_i`; and 1 / (1 + late-phase programmes).
- **Variants:** conditions / programmes; late phase only.
- **Should strengthen / weaken:** high concentration should strengthen every event thesis of sections A and E (AL1-AL4, AL32, AL36, AL44) and weaken price-based mean-reversion (jumps are information).
- **Origin:** new.

#### ALC19 · `trial_readout_window` — a pivotal result is probably near
- **Measures:** estimated event risk from AL44.
- **Inputs · timing:** AL44's expected readout date `X`.
- **Construction:** 1 from `X` − 90 to `X` + 60 calendar days, weighted by 1 / (1 + late-phase programmes).
- **Variants:** window widths; small companies only.
- **Should strengthen / weaken:** should weaken reversal and pairs signals (AL42, AL63) and strengthen volatility-related signals.
- **Origin:** new.

#### ALC20 · `fda_event_density` — how much regulatory news the company has had lately
- **Measures:** the recent rate of dated FDA and trial events.
- **Inputs · timing:** all mapped rows of sections A-E with `known` in the trailing 63 sessions.
- **Construction:** `SURGE`(events in 63 sessions, rate from the 2 years before).
- **Variants:** drugs / devices / trials separately; material events only.
- **Should strengthen / weaken:** high density should strengthen momentum and weaken reversal for the company (its moves are news-driven).
- **Origin:** new.

#### ALC21 · `rec_quality_regime` — a company with a recall habit
- **Measures:** long-run recall frequency.
- **Inputs · timing:** recall events known in the trailing 3 years (from 2012-06, so full from 2015-06).
- **Construction:** weighted events (AL23 weights) / log(`mcap`); 0 for `E_fda` companies with none.
- **Variants:** 2 / 3 / 5 years; Class I only.
- **Should strengthen / weaken:** a poor record should strengthen negative-news drift and weaken the reaction to any single new recall (AL22), which is then expected.
- **Origin:** new.

#### ALC22 · `faers_brand_concentration` — dependence on one drug
- **Measures:** concentration of patient exposure across the company's brands. *About 11-22 companies.*
- **Inputs · timing:** `R(b, q)` of the last 4 known quarters.
- **Construction:** Herfindahl of the company's reports across brands.
- **Variants:** all / serious reports; top brand's share.
- **Should strengthen / weaken:** high concentration should strengthen AL9, AL10, AL30 and any event tied to the main brand.
- **Origin:** new.

#### ALC23 · `alt_footprint_breadth` — how many public registers the company appears in
- **Measures:** the richness of the non-financial information environment.
- **Inputs · timing:** membership of `E_drug`, `E_dev`, `E_pat`, `E_gov`, `E_lob`, recalls, and congressional trades in the trailing 2 years.
- **Construction:** the count of sources (0-7), residualised on log(`mcap`).
- **Variants:** count / indicators per source.
- **Should strengthen / weaken:** a broad footprint means more information outside filings and analyst reports: it should strengthen slow-diffusion signals and weaken signals built on accounting numbers alone.
- **Origin:** new.

#### ALC24 · `alt_days_since_event` — how long since anything was recorded
- **Measures:** staleness of the company's alternative-data trail.
- **Inputs · timing:** the latest `known` over all mapped rows of sections A-I.
- **Construction:** log(1 + sessions since the latest event), for companies in any eligible set.
- **Variants:** by source; material events only.
- **Should strengthen / weaken:** long silences should strengthen the drought theses (AL6, AL20, AL73) and weaken event-drift theses; a fresh event should weaken short-term reversal.
- **Origin:** new.

---

## Cross-source ideas

These need a source outside this cluster's card. One line each, for the cross-source agent.

1. **Patents per R&D dollar** (fundamentals): grants, claims, citation inflow (AL51) and grant-window value (AL48) per dollar of R&D of two to three years earlier. Old `dx_innov_efficiency`.
2. **Government share of revenue** (fundamentals, earnings): trailing obligations / revenue as exposure; obligations known in a quarter against consensus revenue as a nowcast placed in the pre-earnings window, civilian actions first.
3. **Attention before earnings** (earnings calendar): AL104 inside the pre-release window; ALC1 as an amplifier of the earnings reaction and a damper of the drift.
4. **Attention without news** (news): `ATTRES` further residualised on article counts; the old `dx_attention_no_materiality`.
5. **Unannounced regulatory events** (news): trial stops, 510(k)s, ANDA approvals and recalls with no press release within three days, against those with one.
6. **Peers' earnings through the new peer graphs** (earnings): earnings surprises of technology peers (D8), condition peers (D9) and government peers (D10) predicting the focal company's returns and its own next surprise.
7. **Peers' analyst revisions** (analyst actions) through the same three graphs.
8. **FDA and trial events with cash runway** (fundamentals): a first approval when cash covers less than four quarters of burn (an equity issue follows: stronger AL2); a "funding" stop reason (AL37) with low cash.
9. **Congress with insiders and location** (insider trades, filings): members and insiders buying the same stock in the same quarter; members trading companies headquartered in their state.
10. **Legislating stock prices** (filing or bill text, links): votes of legislators whose states depend on an industry, as in Cohen, Diether & Malloy (2013, from memory). Needs a bill-to-industry map and state industry weights.
11. **Lobbying against disclosed risks** (filing text): a new issue code or regulator contact (AL88, AL89) that has no counterpart in the risk-factor text: an undisclosed threat.
12. **Awards passed down the supply chain** (company links, BEA tables): a large new DoD award (AL70, AL74) predicting the awardee's suppliers.
13. **Recalls with short interest** (short selling): a recall surge (AL23) where short interest is still low, against one already crowded.
14. **Adverse events with product sales** (fundamentals segments): weight brands by revenue instead of report counts in AL29-AL31.
15. **Cited-by-giant and takeovers** (filings events): AL53 as a predictor of becoming an acquisition target.
16. **Expiry cliff with margins** (fundamentals): AL58 matters most where gross margin is high.
17. **Attention with shorting** (short selling): unexplained attention (AL104) together with a rise in short-sale volume is the negative kind.
18. **Trial starts as demand for research services** (links, macro): the industry-wide count of new trial registrations as a nowcast for contract-research and laboratory-tools names.
19. **Design patents and launches** (news, fundamentals): AL57 against revenue seasonality and product-launch news.
20. **Awards and coverage** (analyst actions): AL71 for contractors with few analysts.

---

## Open questions and data we lack

**Would add most:**
- **ClinicalTrials.gov record histories.** Every registered study has an archive of its past versions. For mid- and late-phase trials of mapped sponsors it would give exact dates for stops and completions, the planned completion date as it stood on any day, enrolment and collaborators as they stood, and status changes. It would rescue the removed trial ideas (partnerships, readout calendar, enrolment) and remove the selection problem in AL36, AL37 and AL40.
- **Contracts for 2022-2023**, and more USAspending fields that exist but were not kept: period-of-performance dates (recompete timing), extent competed, number of offers, pricing type, sub-awards.
- **Page views for ranks 1,001-2,000**, where attention effects should be larger.
- **FDA calendar and enforcement:** PDUFA goal dates and advisory-committee meetings; the Orange Book (patent and exclusivity expiry by drug, first filers); warning letters, inspection outcomes and import alerts; device adverse events (MAUDE); a product code or NDC on recalls.
- **Patent applications at 18 months** (pre-grant publications), which is when the market first sees an invention; reassignments; maintenance-fee lapses (a company abandoning patents); PTAB challenges.

**Smaller additions:** FAERS for more companies and by brand for unmapped sponsors; lobbying registrations (LD-1) with their own dates and contribution reports (LD-203); parsed paper filings and annual holdings for Congress; Wikipedia edit counts and views of product and executive pages.

**Unclear or apparently wrong in the card or brief:**
1. **Trial stops and completions.** The card says their dates are late. It doesn't say that the rows with a *usable* date are a selected sample: a date close to the event means the record was never edited again, which is known only today and is likelier for failed programmes and for sponsors that disappeared. For `completed` it is worse: a completed trial that later posts results always has a late date, so timely completions are trials that never posted results. I removed completion-based ideas and flagged the stop-based ones.
2. **Collaborators are today's list.** The brief's partnership question ("a small firm whose trial gains a large-firm collaborator") can't be answered without look-ahead: a partner added in 2017 appears on the 2015 registration. Removed.
3. **Recalls have no product code**, so "competitors in the same product code" (brief) has to go through the company's device clearances (AL25).
4. **FAERS coverage** of "about 11-22 a year": is that companies, and how were brands chosen? Three theses rest on it and may be too thin to read.
5. **`lobbying.quarterly()` sums a self-filer's total and its outside firms' income**, which double-counts if the self-filer total already includes outside fees (as the card's wording implies). D10 defines spend to avoid this; worth confirming.
6. **Fields in the tables but not on the card**, used here and to be confirmed: recalls `event_id`, `termination_date`, `center_classification_date`; 510(k) `decision_code`, `third_party`; PMA `expedited`, `supplement_reason`; patents `patent_type`; USAspending `action_type_code`, `transaction_description`; `congress_filings.filed_at` (a time stamp that could make `known` same-day for filings before 15:30).
7. **Not stated:** whether `approvals.status` includes tentative approvals (AL10 needs them) and which `submission_class` labels exist (AL12); whether `weekly.cites_received` includes self-citations; whether `base_and_all_options_value` and DoD `amount` on modifications are increments or running totals; the values of `congress_trades.type`; what `views_desktop` counted before 2015-05.
8. **KPSS value.** The card gives the timing but not the consequence of the method: per grant day the value over market cap is a function of the three-day return alone. Any "value" signal is partly a return signal; AL48 makes that explicit.
9. **Papers from 2024 or later in the literature search.** A 2024 paper on Wikipedia page views and returns appeared in the search results, and so did two later items on defence awards and congressional trades. I did not open them and cite none. The search summary did show the Wikipedia paper's headline (rising views, higher returns), so that exposure should be known: the sign of AL104 comes from the brief's old wrong-way result and from Da, Engelberg & Gao (2011), and the thesis closest to the 2024 paper, AL109, is left at priority C.

---

## Removed or merged in the second pass (61 of 177)

**Merged into a surviving thesis as a variant (36):** priority-review share as approval quality → AL6; reaction to rejections and the approval that follows one → AL1; manufacturing-supplement flow → AL12; device submission rate from `date_received` → AL14; recall scope, FDA-mandated recalls, stale-report reversal → AL22 (three ideas); drug recalls at generic makers → AL24; single-brand serious-report spike → AL30; withdrawn-before-enrolment pruning → AL36; Phase 4 push, registration drought → AL34 (two); silent programme drop → AL33; single blockbuster grant, value against own history → AL47 (two); breadth of citing companies, citations to young patents → AL51 (two); claims-per-patent trend → AL50; downstream citation momentum → AL64; class-level technology momentum, cross-industry-only technology peers → AL62 (two); technology pivot → AL66; first-ever patent → AL59; product-line demand momentum → AL79; options added by modifications → AL77; continuation of the award reaction and awards without page-view attention → AL71; outside-firm share of spend → AL85, AL86; years of continuous lobbying → AL84; issue-code breadth → AL88; FDA lobbying by small health companies → AL89; leadership trades → AL96; sale clusters, transaction-date clusters, owner and chamber splits → AL95 (three); slow attention build → AL104; redirect-share spikes and attention-share growth → AL109.

**Removed: look-ahead that can't be fixed with the data we have (7):** trial enrolment at registration (today's value reveals early stops); partnerships read from collaborator lists (today's list); `completed` events as readout signals (selected on never posting results); active-pipeline counts from status or actual completion dates; a readout calendar from anticipated completion dates (replaced by AL44's estimate); patent quality weighted by `cites_total`; ideology scores of trading members (estimated on whole careers).

**Removed: the data can't support it (7):** adverse-event report counts as brand weights for all companies (11-22 covered); a stand-alone signal on complete response letters (2-18 a year); recompete risk (no period-of-performance field); recall spillover by the recall's own product code (none exists; rebuilt as AL25); small-business set-aside share; third-party 510(k) review share (no story); DoD correction rows.

**Removed: a plain known factor or removed by neutralisation (5):** raw patent count (size); raw lobbying dollars (size); raw page-view level across the 2015 break (brand size and a definition change); congressional buying by sector (industry-neutralised away); the September obligation rush as a calendar trade (subsumed by AL76, kept as ALC13).

**Moved to cross-source (6):** patents per R&D dollar; government share of revenue and obligations against consensus; attention before earnings; attention without news and quiet terminations by news; votes of interested legislators and home-state trades; trial starts as demand for research services.
