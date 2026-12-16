# Alpha ideas: SEC filings and corporate events, events and calendar (FL-E)

*Ideation agent FL-E, written 2026-12-16 as if at the end of 2023. No return data was looked at. Sources: the data card `docs/alpha_research/cards/filings_events.md`, the brief `docs/alpha_research/briefs/filings_events.md`, and the code in `src/veyra/sec/events.py`, `index_changes.py` and `research/alphas/dx/fl_div.py` (for exact fields). Papers marked "checked" were found by web search during this session; the rest are from memory.*

First pass: 142 theses. Second pass: 96 survive (46 were merged into variants or removed; see the appendix). Conditioners are listed separately and are not in the counts.

## Counts of surviving theses

| Type | Count | | Horizon | Count |
|---|---|---|---|---|
| Event-driven | 56 | | Days (up to a week) | 4 |
| Risk premia and quality | 16 | | Weeks (1-4) | 17 |
| Momentum and drift | 12 | | 1-3 months | 43 |
| Reversal and overreaction | 9 | | 3-12 months | 32 |
| Relative value and pairs | 3 | | | |
| **Total** | **96** | | **Total** | **96** |

Priority: 8 A, 49 B, 39 C. Conditioners: 16.

## Conventions used in every block

These definitions are shared, so that each block can stay short. An implementer should read them first.

- **Timing.** `t0(e)` is the event's `known` session (`veyra.sec.events.known_expr`; never `filed`, `report` or `event_date`). A score on session t is traded at the close of t and earns the return from close t to close t+1. A score "from t0" therefore first earns close t0 to close t0+1.
- **Members.** Events are filtered to universe members on `known` (`member_events`). Both share classes of a company get the same score.
- **Painting.** `box(e, a, b)` = 1 on sessions t with a <= t - t0(e) < b (counted in sessions), else 0. `decay(e, h)` = 0.5^((t - t0)/h) for t >= t0, else 0. A stock's score is the sum over its events. **Stocks with no live event get 0, not missing**, unless a block says otherwise.
- **Filing, not row.** A "filing" is a distinct `accn`. The "item set" of an 8-K is the set of `item` values over the rows with that `accn`, plus `2.02` and `9.01` if they appear in the `items` string of `filings.parquet`. Amendments (`amendment` true, or form `8-K/A`) are excluded unless a block says otherwise.
- **Dedup.** Events of the same type by the same CIK within 5 sessions count once (the first), unless stated.
- **Earnings day (`EA`).** An 8-K is `EA` if its item set contains 2.02, or the CIK has a 2.02 8-K whose `known` is within +-1 session of t0 (`veyra.sec.filings.announcements()`). "Non-EA" means not `EA`.
- **Annual-meeting day (`AM`).** An 8-K is `AM` if the same CIK has an `8k_5.07` row whose `known` is within +-5 sessions of t0.
- **Day-0 reaction `r0(e)`.** The stock's return on session t0 (close t0-1 to close t0) minus the equal-weighted mean return that day of universe members in its 2-digit SIC. It is known only after the close of t0, so **any score that uses r0 starts at t0+1**. `sigma_i` is the standard deviation of the stock's industry-adjusted daily return over the 63 sessions ending t0-1. `z0(e) = clip(r0/sigma_i, -3, 3)`. (If a 15:30 price on t0 is available from the price cluster, the one-day wait could be removed; that is a later variant, not assumed here.)
- **Prior return `pre(e, n)`.** Industry-adjusted cumulative return over sessions t0-n to t0-1.
- **Own baseline.** "Against the firm's own history" always uses only filings with `known` before the window being scored, and requires at least 504 sessions between the CIK's first filing in `filings.parquet` and t; otherwise the score is 0.
- **Pre-sample.** Events from 2004-2011 may be used to fit base rates and weights. Any fitted quantity is refit on an expanding window that ends before the day being scored.
- **`z(x)`** is a cross-sectional z-score among members on the day, winsorised at +-3.
- **Financials.** "Non-financial" means 2-digit SIC outside 60-67.
- **Deal spells** (used in FL61-FL70). A *target spell* for a security starts at its first target-side event (`side = target` on `merger_communication` or `tender_offer_third_party`; any `tender_offer_response`; `merger_proxy` with side `target`; `going_private`) after 252 sessions without one. It ends at the first of: an `8k_2.01` or `8k_5.01` by the CIK, a `delisting`, the last bar, a termination (an `8k_1.02` by the CIK that is not followed by 2.01, 5.01 or Form 25 within 10 sessions), or 378 sessions. An *acquirer spell* starts at the first acquirer-side event (`merger_registration`; `side = acquirer` on `merger_communication` or `tender_offer_third_party`) after 252 quiet sessions and ends at an `8k_2.01` by the CIK (completion), a termination as above, or 378 sessions. A spell is a **stock deal** if the acquirer has a `merger_registration` (S-4, F-4) in it, a **cash tender** if the acquirer is on an SC TO-T and has no S-4. Roles are heuristics: every deal thesis must be read with a hand check of 30 random spells.
- **Regular dividends** (used in FL89-FL96). Built point-in-time from the bars' `dividend`, matched on (ticker, ex-date) to the vendor record for `declaration_date` and `pay_date`. A dividend is *regular* if its amount is within 0.5x to 2x the previous regular amount and its ex-date is within 20 days of the firm's modal spacing over the prior 8 payments. The vendor's `distribution_type` and `frequency` labels are **not** used (they are a 2026 snapshot). A dividend is known from the first session after `declaration_date`; without one, only at the ex-date.

---

## A. What an 8-K item says on its own

#### FL1 · `item502_standalone_departure` — officer or director change filed with nothing else
- **Thesis:** A 5.02 filed outside the annual meeting and outside earnings, with no other news in the same filing, is more often an unplanned departure than a planned succession. The market cannot tell from the headline and under-reacts.
- **Origin:** new construction (departure literature: Warner, Watts & Wruck 1988, from memory)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `events.parquet` rows `8k_5.02` and the full item set per `accn`; `known`.
- **Construction:** Event set = 8-Ks whose item set contains 5.02 and is a subset of {5.02, 7.01, 8.01, 9.01}, non-EA, non-AM. Score = -sum box(e, 0, 42).
- **Variants:** (a) H = 21, 42, 84; (b) burst only: weight = number of qualifying filings in the last 42 sessions, zero if fewer than 2; (c) item set exactly {5.02} or {5.02, 9.01} (no accompanying press release under 7.01/8.01, i.e. not a staged succession). Strongest expected: (c) at 42.
- **Predictions:** negative. Stronger in ranks 1,001-2,000 (few officers, each matters), for filings accepted after 16:00, and after poor prior returns. Doubt it if the whole effect sits on t0 itself or if it is positive in large caps (planned successions dominating).
- **Closest known factor / old idea:** `dx_cfo_exit_abrupt` (0.42, needed language-model scores). Here the item set alone stands in for "no story".
- **Priority:** B. Many events (4,800 rows a year), crude label; cheap to test.

#### FL2 · `officer_churn_rate` — management turnover against the firm's own habit
- **Thesis:** A firm changing officers and directors much more often than it used to is unstable (strategy disputes, board pressure, failing results). The level is slow information that single-event studies miss.
- **Origin:** new
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `8k_5.02` filings, `known`.
- **Construction:** n = number of non-AM 5.02 filings in the trailing 252 sessions. base = mean yearly count over sessions t-1008 to t-253. x = (n - base)/sqrt(base + 1). Score = -z(x).
- **Variants:** window 126, 252, 504; level n instead of abnormal x; z within size half (ranks 1-1,000 and 1,001-2,000). Strongest expected: 252 abnormal.
- **Predictions:** negative. Stronger in small firms and after weak 12-month returns. Doubt it if the sign differs between 2012-2019 and 2020-2023, or if it disappears after controlling for 12-month momentum.
- **Closest known factor / old idea:** `dx_eightk_intensity` counts all 8-Ks (positive); this isolates one mandatory item and expects the opposite sign.
- **Priority:** B. Slow, low turnover, orthogonal to price signals.

#### FL3 · `restructuring_turn_205` — a restructuring charge as a dated trough
- **Thesis:** A 2.05 filing marks the moment management admits the problem and cuts costs. Analysts take time to credit the savings, so the months after the initial reaction see a recovery.
- **Origin:** adapted from the restructuring literature (Brickley & Van Drunen 1990, from memory); the dated-trough use is new.
- **Type · horizon:** reversal and overreaction · 3-12 months
- **Inputs:** `8k_2.05`, `known`; daily returns for `pre`.
- **Construction:** Events = first 2.05 filing by a CIK in any 126-session window. Score = +box(e, 21, 210).
- **Variants:** (a) end at 147, 210, 273; (b) start at 0 instead of 21; (c) only if pre(e, 126) < 0; (d) a second 2.05 within 252 sessions of the first gets -1 instead of +1 (repeat restructurers have not turned). Strongest expected: (c).
- **Predictions:** positive. Stronger after poor prior returns and in ranks 1-1,000 (cost programmes are credible). Doubt it if it is negative in both sub-periods, or if it is only the long-term reversal factor (test with that control).
- **Closest known factor / old idea:** long-term reversal. The item gives an exact start date and a reason.
- **Priority:** B.

#### FL4 · `impairment_drift_206` — off-cycle impairments
- **Thesis:** An impairment concluded outside the normal reporting cycle (that is when a 2.06 8-K is required) is unexpected bad news about asset values. Investors discount it as "non-cash", and the earnings consequences arrive later.
- **Origin:** new construction (write-off drift: Bartov, Lindahl & Ricks 1998, from memory)
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `8k_2.06`, item sets, `known`.
- **Construction:** Events = 8-Ks containing 2.06. Score = -sum box(e, 1, 64).
- **Variants:** H = 21, 63, 126; non-EA only; weight by -z0(e) only when r0 < 0 (follow the reaction); 2.06 with 2.05 in the same filing as a separate flag. Strongest expected: non-EA at 63.
- **Predictions:** negative. Stronger in asset-heavy industries and small firms. Doubt it if positive after the first week ("big bath" relief), which would move the idea to FL3's logic.
- **Closest known factor / old idea:** none in the old library; partly investment/asset-growth.
- **Priority:** B. Only about 50 a year, so noisy.

#### FL5 · `trigger_event_204` — debt acceleration events
- **Thesis:** A triggering event that accelerates an obligation is a creditor losing patience, a sharper distress marker than leverage ratios.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `8k_2.04`, `8k_2.03`, `8k_1.01`, `known`.
- **Construction:** Events = 8-Ks containing 2.04, excluding those where the same CIK has a 2.03 or 1.01 known in the 10 sessions up to t0 (those are refinancings and voluntary redemptions). Score = -sum box(e, 0, 63).
- **Variants:** no exclusion; require pre(e, 126) < 0; H = 21, 63, 126.
- **Predictions:** negative. Doubt it if the excluded (refinancing) group shows the same return, which would mean the item does not separate distress from routine calls.
- **Closest known factor / old idea:** distress; component of FL73.
- **Priority:** C. About 30 a year and mixed content.

#### FL6 · `listing_notice_301` — exchange deficiency notices, sorted by what surrounds them
- **Thesis:** A 3.01 notice is bad when it stems from late or unreliable accounts, harmless when it is a board vacancy or a voluntary transfer. The neighbouring filings tell which.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `8k_3.01`, item sets, `late_filing`, `8k_4.02`, `8k_4.01`, `known`.
- **Construction:** For each 3.01 filing, class as of each day t using only filings known by t: *accounts* if the CIK has a `late_filing`, 4.02 or 4.01 known within the prior 42 sessions or since t0; *board* if the same `accn` contains 5.02; else *unclassified*. Score = -1 (accounts), 0 (board), -0.5 (unclassified), each times box(e, 0, 63).
- **Variants:** accounts class only; H = 42, 63, 126; treat a `delisting` (Form 25) within 30 sessions with no deal spell as a transfer and reset to 0.
- **Predictions:** negative for the accounts class. Doubt it if the board class is just as negative.
- **Closest known factor / old idea:** component of `dx_gov_distress_score`; here split by context.
- **Priority:** C.

#### FL7 · `rights_plan_303` — a defence adopted outside the calendar
- **Thesis:** A board adopts a rights plan (3.03, usually with 1.01 or 5.03) when it sees someone accumulating shares or expects an approach. The filing is an early, public tell of takeover or activist interest.
- **Origin:** new use; poison-pill literature (Comment & Schwert 1995, from memory) finds pills predict bids.
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `8k_3.03`, item sets, M&A event types, `known`.
- **Construction:** Events = 8-Ks whose item set contains 3.03 and at least one of {1.01, 5.03}, non-AM, with no deal spell open and no merger event in the prior 126 sessions. Score = +sum box(e, 0, 126).
- **Variants:** H = 63, 126, 252; only when pre(e, 63) < 0 (a pill adopted after a fall protects a low price); only ranks 1,001-2,000.
- **Predictions:** positive. First-stage check that uses no returns: the share of events followed by a `stake_13d`, `proxy_fight` or target-side event within 126 sessions should be well above the base rate. Doubt the thesis if it is not.
- **Closest known factor / old idea:** none.
- **Priority:** C. 3.03 also covers preferred issues and reincorporations; the item-pair filter is rough.

#### FL8 · `auditor_change_401` — auditor changes, weighted by season and company kept
- **Thesis:** Auditor changes outside the normal rotation season, or by firms with accounting warnings, signal disagreement or risk shedding by the auditor. The news is dull and slowly priced.
- **Origin:** adapted from auditor-resignation studies (Shu 2000, from memory)
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `8k_4.01`, 10-K `known` dates from `filings.parquet`, warning events.
- **Construction:** Events = 4.01 filings, first per CIK per 63 sessions. Weight w = 1; x1.5 if t0 is more than 60 sessions after the CIK's latest 10-K (off-season); x1.5 if the CIK has a `late_filing`, `periodic_amendment` or 4.02 known in the prior 252 sessions. Score = -sum w box(e, 0, 126).
- **Variants:** unweighted; H = 63, 126, 252; ranks 1,001-2,000 only.
- **Predictions:** negative. Stronger in small firms. Doubt it if the off-season weight does not help.
- **Closest known factor / old idea:** component of `dx_gov_distress_score`.
- **Priority:** B. About 60 a year in the top 1,000; more with 2,000.

#### FL9 · `restatement_resolution` — the limbo after a non-reliance notice, and its end
- **Thesis:** After a 4.02 notice, a stock is uninvestable for many holders until restated numbers exist. The limbo is weak; the arrival of the restated report removes the uncertainty and brings buyers back.
- **Origin:** new (the second phase); first phase follows the restatement literature (Palmrose, Richardson & Scholz 2004, from memory)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `8k_4.02`, `periodic_amendment`, 10-K/10-Q rows in `filings.parquet`, all with `known`.
- **Construction:** Phase 1 from t0 of the 4.02: score -1 until the resolution day or 126 sessions. Resolution day = `known` of the first 10-K/A, 10-Q/A, 10-K or 10-Q by the CIK after t0. Phase 2: +box(resolution, 0, 42).
- **Variants:** phase 2 only; phase-2 H = 21, 42, 84; require phase 1 to have lasted more than 21 sessions.
- **Predictions:** negative in limbo, positive after resolution. Doubt it if phase 2 is negative (the restated numbers are themselves bad news on average).
- **Closest known factor / old idea:** `dx_restatement_shadow` (0.63) is phase 1. Phase 2, with the opposite sign, is the addition.
- **Priority:** B. Sparse (about 23 a year) but a clean two-sided design.

#### FL10 · `termination_alone_102` — an agreement ended with nothing replacing it
- **Thesis:** A 1.02 with a 1.01 or 2.03 beside it is a refinancing. A 1.02 alone is a lost contract, a cancelled facility or a partner walking away, and it is rarely headline news.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `8k_1.02`, item sets, deal spells, `known`.
- **Construction:** Events = 8-Ks containing 1.02 whose item set has neither 1.01 nor 2.03, where the CIK has no 1.01 or 2.03 known in the 3 sessions up to t0 and no open deal spell (deal terminations go to FL70). Score = -sum box(e, 0, 63).
- **Variants:** H = 21, 63, 126; non-financial only (banks terminate facilities routinely); x(-z0) when r0 < 0, starting t0+1.
- **Predictions:** negative. Stronger in small firms and in industries with concentrated customers. Doubt it if the refinancing group (1.02 with 1.01/2.03) looks the same.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### FL11 · `agreement_flow_101` — commercial agreements against the firm's own rate
- **Thesis:** A firm signing material commercial agreements faster than usual is winning business; the revenue shows up quarters later.
- **Origin:** new
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `8k_1.01`, item sets, M&A events.
- **Construction:** Commercial 1.01 = 8-K containing 1.01, without 2.03, 3.02, 2.01, 1.02 or 5.02, and with no M&A event of the CIK known within 5 sessions before t0. n = count in the trailing 126 sessions; base = mean 126-session count over the prior 756 sessions. Score = z((n - base)/sqrt(base + 1)).
- **Variants:** windows 63, 126, 252; level n; non-financial only.
- **Predictions:** positive. Stronger in small firms where one contract matters. Doubt it if negative (agreements being mostly credit amendments in disguise).
- **Closest known factor / old idea:** `dx_eightk_intensity`; this is one item, cleaned of financing and deals.
- **Priority:** C. The item is a mixed bag without text.

#### FL12 · `new_debt_net_203` — new borrowing, net of refinancing
- **Thesis:** Firms that keep adding debt underperform, as with other external financing. A 2.03 without a matching termination is new money; one with a 1.02 is a rollover and says little.
- **Origin:** adapted from Spiess & Affleck-Graves 1999 and Billett, Flannery & Garfinkel 2006 (from memory)
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `8k_2.03`, `8k_1.02`, item sets.
- **Construction:** Over the trailing 252 sessions, n = sum of weights of 8-Ks containing 2.03: weight 1 if the item set lacks 1.02, 0.25 if it has it. Non-financial, non-utility (SIC 49) firms only; others get 0. Score = -z(n) within 2-digit SIC.
- **Variants:** windows 126, 252, 504; new-money only; abnormal against the firm's prior 3-year mean.
- **Predictions:** negative. Stronger for small, unprofitable firms. Doubt it if it is fully explained by the asset-growth factor.
- **Closest known factor / old idea:** investment and net-issuance factors; `dx_fin_event_score` (0.85 best, 0.33 median) pooled all financing events. This separates debt and nets out rollovers.
- **Priority:** B.

#### FL13 · `serial_acquirer_201` — firms that keep closing acquisitions
- **Thesis:** Serial acquirers grow assets through purchases and tend to disappoint; each completion is dated by a 2.01.
- **Origin:** adapted from the asset-growth and serial-acquirer literature (Fuller, Netter & Stegemoller 2002, from memory)
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `8k_2.01`, acquirer-side events, `8k_2.03`, `8k_3.02`.
- **Construction:** A 2.01 by a CIK with no open target spell is *acquisition-like* if the CIK has an acquirer-side event, a 2.03 or a 3.02 known in the prior 126 sessions; otherwise *unclassified* (may be a disposal). n = number of acquisition-like 2.01 filings in the trailing 504 sessions. Score = -log(1 + n).
- **Variants:** windows 252, 504, 756; add +0.5 x count of unclassified 2.01s (disposals increase focus); binary n >= 3.
- **Predictions:** negative for n. Doubt it if the unclassified group has the same sign (then the item cannot separate buying from selling).
- **Closest known factor / old idea:** asset growth; `dx_acquirer_stock_deal` (1.08) covers public stock deals only.
- **Priority:** B.

#### FL14 · `defence_tell_503` — off-cycle bylaw amendments
- **Thesis:** Boards tighten bylaws (advance-notice rules, meeting procedures) when they expect a challenge. Like FL7, the amendment leaks that pressure is building, before any contest is public.
- **Origin:** new
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `8k_5.03`, `8k_5.07`, item sets, IPO dates.
- **Construction:** Events = 8-Ks containing 5.03 without 3.03, non-EA, with no 5.07 by the CIK within 21 sessions before t0, no open deal spell, and more than 252 sessions since any `ipo` or `spinoff_listing`. Score = +sum box(e, 0, 126).
- **Variants:** H = 63, 126, 252; only firms with pre(e, 252) < 0 (underperformers attract activists).
- **Predictions:** positive, weakly. First-stage check without returns: elevated frequency of `proxy_fight` or `stake_13d` in the next 126 sessions. Doubt it if the first stage fails, or if the return is negative (entrenchment discount).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### FL15 · `annual_meeting_runup` — good news before the annual meeting
- **Thesis:** Managers face holders at the annual meeting and tend to release favourable news in the weeks before it. Meeting dates recur yearly, so the window is predictable.
- **Origin:** Dimitrov & Jain 2011, "It's Showtime" (checked: positive abnormal returns in the 40 days before the meeting)
- **Type · horizon:** event-driven · weeks
- **Inputs:** `8k_5.07` `known` dates of prior years.
- **Construction:** For each CIK with a 5.07 last year: M = last year's 5.07 `known` date + 364 days, rolled to a session (if several, the one closest to the median day-of-year of the prior 3 years). Score = +1 on sessions M-40 to M-1, cut off the session after this year's 5.07 becomes known.
- **Variants:** windows 40, 20, 10; weight by -rank of pre(M-40, 126) (the paper finds it for poor performers); drop sessions within 2 of an earnings 8-K.
- **Predictions:** positive. Stronger for poor performers and firms with a contest. Doubt it if it vanishes once earnings days are dropped.
- **Closest known factor / old idea:** earnings-announcement premium (overlap in spring). No old idea.
- **Priority:** B. Broad (about 2,000 meetings a year), cheap, calendar-driven.

#### FL16 · `special_meeting_vote` — vote results away from the annual meeting
- **Thesis:** A second vote in a year, outside any merger, is usually approval of more authorised shares, a reverse split or a new equity plan. Each gives the board room to dilute.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `8k_5.07` dates, deal spells.
- **Construction:** Usual meeting day = median day-of-year of the CIK's 5.07 filings in the prior 3 years. Event = a 5.07 more than 45 days from that day, with no deal spell open or closed in the prior 252 sessions. Score = -sum box(e, 0, 63).
- **Variants:** H = 21, 63, 126; require an `offering` or 3.02 in the prior 504 sessions (capital-hungry firms).
- **Predictions:** negative. Doubt it if fewer than about 20 events a year remain.
- **Closest known factor / old idea:** issuance. No old idea.
- **Priority:** C.

## B. Combinations, timing and attention

#### FL17 · `turnaround_combo` — new management plus a clean-out
- **Thesis:** When an officer change and a restructuring or impairment come close together, a new team is clearing the decks. Expectations are reset low and later results beat them.
- **Origin:** adapted from the "big bath" on management change literature (Murphy & Zimmerman 1993, from memory)
- **Type · horizon:** reversal and overreaction · 3-12 months
- **Inputs:** `8k_5.02`, `8k_2.05`, `8k_2.06`, `known`.
- **Construction:** Event = a non-AM 5.02 filing and a 2.05 or 2.06 filing by the same CIK with `known` dates within 126 sessions of each other; t0 = the later of the two. Score = +box(e, 21, 273).
- **Variants:** only the order 5.02 first, then the charge (new broom); end at 147 or 273; require pre(e, 252) < 0. Strongest expected: 5.02 first.
- **Predictions:** positive. Doubt it if the opposite order (charge first, then departure) does as well, since that order is closer to FL18's accountability story.
- **Closest known factor / old idea:** long-term reversal; FL3.
- **Priority:** B.

#### FL18 · `accountability_cluster` — an officer change next to an accounting warning
- **Thesis:** Item 5.02 does not say who left or why, but a departure within weeks of a restatement, a late filing, an amended quarter or an auditor change is very unlikely to be routine. The pair is a strong sign that the accounting problem is serious.
- **Origin:** new
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `8k_5.02`, `8k_4.02`, `8k_4.01`, `late_filing`, `periodic_amendment` (form 10-Q/A), `known`.
- **Construction:** A-events = {4.02, `late_filing`, 10-Q/A, 4.01}. B-events = non-AM 5.02 filings. A cluster forms on the day both an A and a B event are known with `known` dates within 63 sessions of each other; t0 = the later date. Weight = number of distinct A types in the 126 sessions to t0. Score = -sum weight x decay(e, 63).
- **Variants:** half-life 42, 63, 126; narrow A = {4.02, `late_filing`}; order split (B before A, A before B).
- **Predictions:** negative. Stronger in small firms. Doubt it if a 5.02 adds nothing to the A event alone (compare with FL34 and FL9 on the same names).
- **Closest known factor / old idea:** `dx_gov_distress_score`, `dx_cfo_exit_abrupt`. The pairing replaces the language-model label.
- **Priority:** A. A specific, rare, hard-to-misread combination.

#### FL19 · `convert_item_triple` — convertible issues found from items alone
- **Thesis:** A filing that reports new debt (2.03) and an unregistered equity sale (3.02) together is almost always a privately placed convertible. Issuers time these after run-ups, and they are followed by weak returns for months.
- **Origin:** adapted from Spiess & Affleck-Graves 1999 and Lewis, Rogalski & Seward 2001 (from memory); the item-based identification is new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** item sets containing 2.03 and 3.02, `known`.
- **Construction:** Events = non-financial 8-Ks whose item set contains both 2.03 and 3.02 (same `accn`, or two 8-Ks of the CIK known within 3 sessions). Score = -sum box(e, 0, 42).
- **Variants:** H = 10, 21, 42, 126; weight x2 when pre(e, 63) > +20%; skip the first 5 sessions.
- **Predictions:** negative. Stronger after run-ups and for small growth firms. Doubt it if it is positive in 2020-2023.
- **Closest known factor / old idea:** `dx_convert_hedge_pressure` went long for 3-10 sessions after 424B convertibles and lost steadily (-0.98). This takes the opposite side, a longer horizon, and catches 144A deals that have no prospectus. The sign is informed by that old result, so the sub-period check matters.
- **Priority:** B.

#### FL20 · `pipe_private_placement` — unregistered equity sales
- **Thesis:** Firms selling equity privately get a positive first reaction (a sophisticated buyer vouches for them), but the sale usually follows poor operations and is followed by underperformance.
- **Origin:** Hertzel, Lemmon, Linck & Rees 2002 (checked)
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `8k_3.02`, item sets, deal spells.
- **Construction:** Events = 8-Ks containing 3.02, without 2.03 and without 2.01, with no acquirer or target spell open. Score = -sum box(e, 5, 194).
- **Variants:** end at 131, 194, 257; start at 0; count over 504 sessions instead of a box (serial placers); ranks 1,001-2,000 only.
- **Predictions:** negative after the first week. Doubt it if the sign is positive in the small half, where the certification story should be strongest.
- **Closest known factor / old idea:** net issuance; `dx_fin_event_score`. Adds the skip of the positive first week and the separation from convertibles (FL19) and deals (FL21).
- **Priority:** B.

#### FL21 · `stock_paid_private_deal` — acquisitions paid with unregistered shares
- **Thesis:** A 3.02 beside a 2.01 or a deal 1.01 means the firm bought something and paid in its own shares, without an S-4. Managers pay in stock when they think it is dear.
- **Origin:** new construction, by analogy with stock-financed public deals (Loughran & Vijh 1997, from memory)
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `8k_3.02`, `8k_2.01`, `8k_1.01`, `merger_registration`.
- **Construction:** Events = 8-Ks containing 3.02 and 2.01, or a 3.02 filing with a 2.01 by the same CIK known within 21 sessions before it; no `merger_registration` in the prior 252 sessions. Score = -sum box(e, 0, 126).
- **Variants:** H = 63, 126, 252; include 3.02 + 1.01 pairs with no 2.03.
- **Predictions:** negative. Doubt it: studies of private targets bought with stock find positive announcement returns (Chang 1998, from memory), so a positive sign would not be a surprise.
- **Closest known factor / old idea:** `dx_acquirer_stock_deal` (1.08) for registered deals. This is the unregistered cousin.
- **Priority:** C.

#### FL22 · `low_attention_reaction_drift` — reactions to filings nobody was watching
- **Thesis:** A reaction to a filing that arrived when few were watching (Friday evening, before a holiday, late at night) is incomplete and continues.
- **Origin:** adapted from DellaVigna & Pollet 2009 (earnings on Fridays, from memory). Segal & Segal 2016 (checked) find managers do push bad 8-K news after hours but find **no** differential under-reaction, so the prior is modest.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `accepted` (convert to New York time), item sets, `known`, daily returns.
- **Construction:** For non-EA 8-Ks whose item set is not a subset of {5.07, 9.01}: L(e) = 1 if accepted on a Friday at or after 16:00, or after 16:00 on the last session before a market holiday, or after 17:30 on any day; else 0. Score = sum (L(e) - 0.5) x z0(e) x box(e, 1, 11).
- **Variants:** H = 5, 10, 21; low-attention leg only (L x z0); L defined by Friday only; require |z0| > 1.
- **Predictions:** positive: continuation for L = 1 relative to L = 0. Stronger in ranks 1,001-2,000. Doubt it if the L = 1 and L = 0 legs drift equally.
- **Closest known factor / old idea:** `dx_ea_return_busy` (0.72, earnings); news momentum. This is the non-earnings, time-of-day version.
- **Priority:** B.

#### FL23 · `habit_break_evening_filing` — a firm that files late in the day when it normally doesn't
- **Thesis:** Timing is only suspicious against a firm's own habit. A firm that usually files in business hours and suddenly files a mandatory item on a Friday night is choosing low attention, and it does so for bad news.
- **Origin:** new (firm-relative version of the strategic-timing literature)
- **Type · horizon:** event-driven · weeks
- **Inputs:** `accepted`, item sets, `known`.
- **Construction:** For each CIK, late share = fraction of its non-EA 8-Ks in the prior 504 sessions (at least 8) accepted after 17:00 or on a Friday after 16:00. Event = a late filing by a firm with late share below 20%, whose item set contains at least one of {1.02, 2.04, 2.05, 2.06, 3.01, 4.01, 4.02, 5.02}. Score = -sum box(e, 0, 21).
- **Variants:** threshold 10%, 20%, 30%; H = 5, 21, 42; any item, not only the listed ones.
- **Predictions:** negative. Doubt it if the return is all on t0 (priced at once), or if habitual late filers show the same thing.
- **Closest known factor / old idea:** none.
- **Priority:** B. A new, cheap use of the acceptance stamp.

#### FL24 · `late_8k_event` — an 8-K filed after its four-day deadline
- **Thesis:** Missing the four-business-day deadline means the firm either sat on the news or lacks the controls to report it. Both are bad signs, and the delay itself gets no headline.
- **Origin:** new (Lerman & Livnat 2010, checked, document compliance with the window and drift after some items, not this signal)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `filings.parquet` `report` and `filed` for 8-Ks, item sets, `known`.
- **Construction:** g = business days from `report` to `filed`. Event = a non-amendment 8-K with g > 4 whose item set contains a mandatory item (any item in sections 1-5 except 5.07). Score = -sum min(g - 4, 20)/20 x box(e, 0, 42).
- **Variants:** binary weight; g > 10 only; H = 21, 42, 84; only the bad-capable items of FL23.
- **Predictions:** negative. Stronger in small firms. Doubt it if lateness is concentrated in items where `report` is not a real event date (check the item mix of late filings first).
- **Closest known factor / old idea:** `dx_filing_lag_chg` (0.33) used 10-K/10-Q lags. The 8-K lag is new.
- **Priority:** B. 13% of 8-Ks are late, so plenty of events.

#### FL25 · `late_8k_habit` — chronic lateness as a quality trait
- **Thesis:** A firm that is often late with 8-Ks has weak reporting controls. Weak controls predict restatements and surprises; the trait is slow and unpriced.
- **Origin:** new
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** as FL24.
- **Construction:** share = fraction of the CIK's mandatory-item 8-Ks in the trailing 504 sessions with g > 4 (at least 6 filings, else 0 score). Score = -z(share) within size half.
- **Variants:** windows 252, 504, 1008; mean of min(g, 30); change in share against the previous window.
- **Predictions:** negative. Doubt it if it is only a small-cap or low-quality proxy (check loadings on size and profitability).
- **Closest known factor / old idea:** quality. No old idea.
- **Priority:** B.

#### FL26 · `eightk_amendment_correction` — amended 8-Ks that correct rather than complete
- **Thesis:** Most 8-K/As are routine completions (deal financials, pay details, the auditor's letter). The rest correct an earlier disclosure, and an amended earnings release corrects reported numbers. Corrections are bad news about reliability.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** form `8-K/A` rows in `filings.parquet` with `items`; `events.parquet` rows with `amendment` true.
- **Construction:** Events = 8-K/A filings whose items, excluding 9.01, are not a subset of the routine set {2.01, 5.02, 5.07, 4.01}. Weight 2 if the items include 2.02 (amended earnings release), else 1. Score = -sum weight x box(e, 0, 42).
- **Variants:** 2.02 amendments only; H = 21, 42, 84.
- **Predictions:** negative. Doubt it if 2.02 amendments turn out to be mostly re-filed exhibits (sample 20 by hand first).
- **Closest known factor / old idea:** `dx_restatement_shadow`, `dx_stealth_restatement` (needed statements).
- **Priority:** C.

#### FL27 · `item_bundling` — bad-capable items buried among voluntary ones
- **Thesis:** Managers bundle bad news with other items so that it draws less notice; a filing with a mandatory bad-capable item and voluntary items together is processed slowly.
- **Origin:** adapted from Segal & Segal 2016 (checked: firms bundle; the paper finds no mispricing, so low prior)
- **Type · horizon:** event-driven · weeks
- **Inputs:** item sets, `known`.
- **Construction:** Events = non-EA 8-Ks with at least 3 items other than 9.01, including at least one of {1.02, 2.04, 2.05, 2.06, 3.01, 4.01, 4.02, 5.02} and at least one of {7.01, 8.01}. Score = -sum box(e, 1, 22).
- **Variants:** x(-z0) when r0 < 0; EA filings as a separate set (see FL45); H = 10, 21, 42.
- **Predictions:** negative. Doubt it if indistinguishable from the same items filed alone.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### FL28 · `rare_item_reaction_drift` — follow reactions to filings that are unusual for the firm
- **Thesis:** An item a firm rarely files is real news; an item it files every month is routine. Reactions to rare items are under-reactions and continue, while reactions on routine-filing days are mostly noise and fade.
- **Origin:** new. Rarity of the item for that firm replaces the language-model "materiality" label of the old masked-reversal ideas.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** item sets and `known` for all non-EA 8-Ks; daily returns.
- **Construction:** For firm i and item k: rate = (count of i's 8-Ks containing k in the prior 756 sessions + the universe's average count of k per firm-year over the same window)/4, in filings a year. Surprisal s_k = -ln(rate/252). For a filing, s(e) = max of s_k over its items except 9.01. Standardise s across all non-EA 8-Ks of the prior 252 sessions to a 0-1 rank u(e). Score = sum (u(e) - 0.5) x z0(e) x box(e, 1, 11).
- **Variants:** H = 5, 10, 21; rare leg only (u > 0.67, weight z0); sum of s_k instead of max; require |z0| > 1.
- **Predictions:** positive. Stronger in ranks 1,001-2,000 and for after-close acceptances. Doubt it if continuation is the same for rare and routine filings (then it is generic news momentum and belongs to the price cluster).
- **Closest known factor / old idea:** `dx_rev_material_mask` (2.41, with news, links and language-model scores). This needs only the item list.
- **Priority:** A. The old result suggests materiality masks are where filings add most; this is the text-free version.

#### FL29 · `filing_free_move_reversal` — reversal only where no filing explains the move
- **Thesis:** A price move with no filing behind it is more likely liquidity than information and reverses; a move on a filing day is information and should not be faded.
- **Origin:** adapted from the old masked-reversal family; filing-only mask is new.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** `filings.parquet` (all forms, `known`), daily returns.
- **Construction:** R = industry-adjusted return over sessions t-5 to t-1. F = 1 if the CIK has a *substantive* filing known in t-5 to t: any 8-K except item sets within {9.01}, 10-K, 10-Q, any event type in `events.parquet` except `stake_13g`. Score = -R x (1 - F) + 0.5 x R x F.
- **Variants:** window 1, 3, 5; reversal leg only; F from 8-Ks only.
- **Predictions:** positive. Stronger in ranks 1,001-2,000. Doubt it if it is no better than plain reversal over the same window.
- **Closest known factor / old idea:** short-term reversal; `dx_rev_material_mask`, `dx_jev_mat_reversal`. The price part belongs to the price cluster; the mask is ours.
- **Priority:** B.

#### FL30 · `report_gap_leak` — what the price did between the event and its filing
- **Thesis:** When an 8-K is filed days after the event, some people knew first. The move in the gap shows the sign of the news; the filing makes it public and the move continues.
- **Origin:** new
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `report`, `filed`, `known`, daily returns.
- **Construction:** For non-EA 8-Ks with at least 2 business days from `report` to `filed` and a mandatory item: LR = industry-adjusted return from the close before `report` to the close of t0-1, divided by sigma_i x sqrt(number of sessions), clipped at +-3. Score = sum LR x box(e, 0, 10).
- **Variants:** gap >= 4; H = 5, 10, 21; only |LR| > 1.
- **Predictions:** positive. Doubt it if negative (the gap move is over-reaction to rumour that the filing deflates).
- **Closest known factor / old idea:** short-horizon momentum.
- **Priority:** C.

## C. Disclosure habits and the timing of periodic reports

#### FL31 · `voluntary_disclosure_abnormal` — talking more or less than usual
- **Thesis:** Items 7.01 and 8.01 are voluntary. Managers volunteer when the news is good and go quiet when it is bad, so a firm's voluntary filing rate against its own habit leads its results.
- **Origin:** adapted from the bad-news-withholding literature (Kothari, Shu & Wysocki 2009, from memory); own-baseline construction is new.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** item sets and `known` of non-EA 8-Ks; deal spells.
- **Construction:** Voluntary filing = non-EA 8-K whose item set is within {7.01, 8.01, 9.01}, with no M&A event of the CIK known within 5 sessions (deal communications excluded). V = count in the trailing 63 sessions. base = mean of the 8 non-overlapping 63-session counts before that. Score = z((V - base)/sqrt(base + 1)).
- **Variants:** (a) windows 21, 63, 126; (b) 7.01 only, 8.01 only; (c) silence: -min(sessions since the last voluntary filing / the firm's median gap over the prior 504 sessions, 5), for firms with at least 6 such filings in that window; (d) voluntary share of all non-EA 8-Ks in 126 sessions, against its own prior level. Strongest expected: (a) at 63 and (c).
- **Predictions:** positive (more talk, better returns; silence, worse). Stronger in ranks 1,001-2,000 and for firms that usually file often. Doubt it if the sign is negative in both sub-periods (a surge being damage control or pre-offering marketing).
- **Closest known factor / old idea:** `dx_eightk_intensity` (1.06 best, 0.77 median: the level of all 8-Ks over six months). This uses voluntary items only, measured against the firm itself, with earnings and deal days removed.
- **Priority:** A. The closest old idea was among the best pure filing ideas, and this is a cleaner measurement of the same behaviour.

#### FL32 · `standalone_regfd_presentation` — a presentation furnished on its own
- **Thesis:** A 7.01 filed alone, before or during the session, is typically slides for a conference or investor meeting. Firms seek meetings when they have a story to tell, and the meetings draw attention and coverage.
- **Origin:** adapted from Green, Jame, Markov & Subasi 2014 (checked: conference firms gain coverage and liquidity; the abnormal-return result was not confirmed in the search) and Bushee, Jung & Miller 2011 (from memory)
- **Type · horizon:** event-driven · weeks
- **Inputs:** item sets, `accepted`, `known`.
- **Construction:** Events = non-EA 8-Ks with item set within {7.01, 9.01}, accepted before 15:30 New York time. Score = +sum box(e, 0, 10).
- **Variants:** H = 5, 10, 21; first such filing after 63 sessions without one; exclude firms with an open, unused shelf (FL49's flag), for whom the roadshow may precede an offering.
- **Predictions:** positive. Stronger in small, thinly covered firms. Doubt it if the open-shelf subgroup is negative enough to flip the total.
- **Closest known factor / old idea:** `dx_eightk_intensity`.
- **Priority:** B.

#### FL33 · `recurring_event_premium` — scheduled non-earnings disclosures that can be predicted
- **Thesis:** Some firms disclose on a fixed yearly or monthly date (investor day, annual outlook, monthly operating data). As with earnings dates, a predictable information day should carry a premium in the days before it: attention rises and uncertainty is about to resolve.
- **Origin:** new, by analogy with the earnings-announcement premium (Frazzini & Lamont 2007; Savor & Wilson 2016; from memory)
- **Type · horizon:** event-driven · days
- **Inputs:** `known` dates and item sets of non-EA voluntary 8-Ks (as in FL31), prior years only.
- **Construction:** Yearly: a voluntary filing in year y-1 is *recurring* if year y-2 also had one within +-7 calendar days of the same date. Predicted date P = last year's date + 364 days. Score = +1 from the session 5 before P until the session after the actual filing becomes known, or P + 7 calendar days if none comes. Monthly: for firms with at least 10 voluntary filings in the prior 252 sessions and a gap standard deviation under 5 days, P = last filing + median gap; score +1 on the 2 sessions before P.
- **Variants:** require 3 matching prior years instead of 2; lead of 3, 5, 10 sessions; yearly only; monthly only.
- **Predictions:** positive. Stronger for small firms and for yearly events. Doubt it if the effect disappears once sessions within 5 days of earnings are removed.
- **Closest known factor / old idea:** earnings-announcement premium. Nothing in the old library.
- **Priority:** B. New, and the prediction uses only past dates, so timing is clean.

#### FL34 · `nt_late_filing_drift` — after a late-filing notice
- **Thesis:** An NT filing says the accounts are not ready. Prices fall at once, but the deeper problems the notice signals keep emerging over the following months.
- **Origin:** Bartov & Konchitchki 2017 (checked: immediate drop, worse for 10-Q, evidence of continued underperformance over the next year)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `late_filing` rows (`form` NT 10-K or NT 10-Q), `known`.
- **Construction:** Events = non-amendment NT filings. Weight 1.5 for NT 10-Q, 1 for NT 10-K. Score = -sum weight x decay(e, 42).
- **Variants:** half-life 21, 42, 84; equal weights; first NT in 504 sessions only; box(e, 0, 126).
- **Predictions:** negative. Stronger for NT 10-Q, for ranks 1,001-2,000, and for repeat filers. Doubt it if the whole return sits in t0 to t0+1.
- **Closest known factor / old idea:** component of `dx_gov_distress_score`; `dx_filing_lag_chg` (0.33) measured lag changes, not the notice.
- **Priority:** A. Documented, exact timing, and the wider universe roughly doubles the events (about 65 a year in the top 1,000).

#### FL35 · `nt_cure_or_fail` — whether the late report arrives within the grace period
- **Thesis:** The NT buys 15 days (10-K) or 5 days (10-Q). A report that arrives in time ends the worry; one that does not turns a delay into a real failure, with exchange notices and covenant trouble to follow.
- **Origin:** new extension of Bartov & Konchitchki 2017 (checked)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `late_filing`; 10-K and 10-Q rows of `filings.parquet`; `filed`, `known`.
- **Construction:** For an NT filed on day d: grace end G = d + 14 calendar days (NT 10-K) or d + 4 (NT 10-Q). Watch for the first 10-K (or 10-Q) of the CIK with `filed` > d. If its `known` is on or before the session after G: *cured*, score +box(arrival, 0, 21). If not known by the session after G: *failed*, score -1 from that session until arrival (at most 126 sessions), then +box(arrival, 0, 21).
- **Variants:** failed leg only; relief H = 10, 21, 42; no relief leg.
- **Predictions:** failed leg negative, relief legs positive. Doubt it if cured firms keep falling (the NT, not the outcome, carries the news).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### FL36 · `release_to_report_gap` — the report takes longer after the earnings release than it used to
- **Thesis:** The gap between a firm's earnings release and its 10-Q or 10-K is set by its close and audit routine. A gap much longer than the same quarter a year ago means the auditors or the lawyers needed more time.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** 2.02 8-Ks (`announcements()`), 10-Q and 10-K rows with `report`, `accepted`, `known`.
- **Construction:** Pair each 10-Q/10-K with the CIK's latest 2.02 8-K accepted in the 60 days before it; gap = calendar days between acceptances. Reference = the gap for the same fiscal quarter one year earlier. (1) *Overdue flag*: once (days since this quarter's release) exceeds reference + 5 with no report yet, score -1 until the report is known. (2) *After filing*: score -clip(gap - reference, -20, 20)/20 x box(report, 0, 42).
- **Variants:** flag only; 10-K only; reference = median of the prior 4 same-form gaps; H = 21, 42, 63.
- **Predictions:** negative for a widening gap. Doubt it if firms that file release and report together (gap 0) dominate and the measure has little spread; then restrict to firms with a reference gap of at least 3 days.
- **Closest known factor / old idea:** `dx_filing_lag_chg` (0.33) measured from the period end, which mixes in a later earnings date. `dx_ea_concurrent_filing` (0.61) used whether the two land together. This isolates the close-and-audit step.
- **Priority:** B.

#### FL37 · `periodic_acceptance_time_shift` — a 10-K or 10-Q filed much later in the day than usual
- **Thesis:** Firms file periodic reports at a habitual hour. A report that lands hours later than usual, or just before EDGAR's cut-off, was finished in a rush.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `accepted` (New York clock time) of 10-K and 10-Q filings.
- **Construction:** h = acceptance hour as a decimal. ref = median h over the CIK's prior 8 periodic filings (at least 4). Event if h - ref >= 3, or h >= 17.5 while ref < 17. Score = -sum box(e, 0, 42).
- **Variants:** threshold 2, 3, 5 hours; continuous (h - ref)/5 clipped to +-1 (earlier than usual scores positive); H = 21, 42, 63.
- **Predictions:** negative. Doubt it if the effect is the same for filings that are later in the *calendar* but not in the day (then FL36 and the old lag idea already cover it).
- **Closest known factor / old idea:** `dx_filing_lag_chg`. The clock-time dimension is unused so far.
- **Priority:** B. Costs almost nothing to build.

#### FL38 · `deadline_hugging_trait` — habitual distance from the filing deadline
- **Thesis:** Firms that file well before the deadline have clean, fast closes. Firms that always file on the last day have stretched finance teams. The level is a slow quality trait.
- **Origin:** new as a level (the change was tested in the old library)
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** 10-K and 10-Q `report`, `filed`; point-in-time market cap (for filer status).
- **Construction:** Deadline days after period end: 10-K 60 / 75 / 90 and 10-Q 40 / 40 / 45 for market cap >= $700M / $75-700M / below, using market cap on the period-end date. slack = deadline - (`filed` - `report`), in days. Trait = mean slack over the CIK's last 8 periodic filings known by t. Score = z(trait) within size half.
- **Variants:** last 4, 8, 12 filings; share of filings with slack <= 1; 10-K only.
- **Predictions:** positive for slack. Doubt it if it is only size and profitability (check loadings).
- **Closest known factor / old idea:** `dx_filing_lag_chg` (0.33, changes). Quality.
- **Priority:** C.

#### FL39 · `amended_periodic_split` — amended 10-Qs and off-season 10-K/As
- **Thesis:** A 10-Q/A is nearly always a correction of numbers. A 10-K/A filed about 120 days after year end only adds proxy information and is harmless; one filed at any other time is a correction.
- **Origin:** new split of an old idea
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `periodic_amendment` rows with `form`, `filed`; the `report` of the amended filing from `filings.parquet`.
- **Construction:** Weight: 10-Q/A = 1; 10-K/A with (`filed` - `report`) in 100-125 days = 0.25; other 10-K/A = 1. Skip amendments within 126 sessions after a 4.02 by the CIK (already known; see FL9). Score = -sum weight x box(e, 0, 84).
- **Variants:** 10-Q/A only; H = 42, 84, 126; drop the Part III class entirely.
- **Predictions:** negative. Doubt it if the Part III class is as negative as the rest (then the split adds nothing).
- **Closest known factor / old idea:** `dx_restatement_shadow` (0.63) pooled non-reliance notices and all amendments.
- **Priority:** B.

#### FL40 · `pre14a_nonroutine_proposal` — a preliminary proxy means a non-routine vote
- **Thesis:** A preliminary proxy (PRE 14A) is required only when holders vote on more than routine business. Outside deals and contests, that usually means more authorised shares, a reverse split or a charter change, weeks before the vote.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `filings.parquet` rows with `form` = PRE 14A; `proxy_fight` and deal events.
- **Construction:** Events = PRE 14A filings by CIKs with no `proxy_fight`, no deal spell and no `merger_proxy` in the prior 126 sessions, and that filed a PRE 14A in at most 1 of the prior 3 years. Score = -sum box(e, 0, 63).
- **Variants:** H = 42, 63, 126; weight 2 if the CIK has an `offering` or 3.02 in the prior 504 sessions; no habit filter.
- **Predictions:** negative. Stronger for capital-hungry small firms. Doubt it if the effect is confined to habitual PRE 14A filers.
- **Closest known factor / old idea:** issuance. Nothing in the old library.
- **Priority:** B.

#### FL41 · `defa14a_solicitation` — a company campaigning for votes
- **Thesis:** Extra soliciting material (DEFA14A) beyond the usual notice means management fears losing a vote: on pay, on directors, on a proposal. That is a governance problem visible before the result.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `filings.parquet` rows with `form` = DEFA14A; deal events.
- **Construction:** n = DEFA14A filings in the trailing 42 sessions by CIKs with no deal spell or `merger_proxy` in the prior 126 sessions. base = the CIK's mean count in the same calendar window in the prior 3 years. x = clip(n - base - 1, 0, 5). Score = -x, held while x > 0 and for 42 sessions after it returns to 0 (carry the last positive x).
- **Variants:** exclude firms with a `proxy_fight` (those go to FL71); binary; hold 21 or 63.
- **Predictions:** negative. Doubt it if contest firms (excluded) carried all of it.
- **Closest known factor / old idea:** governance. No old idea.
- **Priority:** C.

#### FL42 · `proxy_date_slip` — the proxy statement is late
- **Thesis:** A firm that has not filed its proxy statement when it normally would is postponing its annual meeting. Boards postpone meetings when there is something unresolved: a deal, a fight, an accounting issue.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `filings.parquet` rows with `form` = DEF 14A, `filed`; deal spells; 10-KT filings.
- **Construction:** ref = median day-of-year of the CIK's DEF 14A in the prior 3 years (at least 2). From the first session after ref + 21 days with no DEF 14A filed this cycle: score -1 until the DEF 14A is known, capped at 126 sessions. Skip CIKs with an open target spell (targets skip meetings) or a 10-KT in the prior 504 sessions.
- **Variants:** grace 14, 21, 42 days; continue 21 sessions after the proxy arrives.
- **Predictions:** negative. Doubt it if most flagged firms turn out to be undisclosed deal targets that then rise (the sign would flip; look at the share that become targets within 126 sessions).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### FL43 · `s8_registration` — registering more shares for employee plans
- **Thesis:** An S-8 registers shares for stock compensation. Filing them more often than usual means the firm is paying more in stock, a quiet form of issuance.
- **Origin:** new
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `filings.parquet` rows with `form` = S-8.
- **Construction:** n = S-8 filings in the trailing 252 sessions; base = yearly mean over the prior 756 sessions. Score = -z(n - base). Skip the first 504 sessions after an IPO (new issuers always file).
- **Variants:** level n; binary first S-8 in 756 sessions; window 504.
- **Predictions:** negative. Doubt it if it is the net-issuance factor and nothing more.
- **Closest known factor / old idea:** net issuance.
- **Priority:** C.

#### FL44 · `comment_letter_lagged` — SEC review correspondence, used with a year's lag
- **Thesis:** A long exchange of letters with SEC staff means the accounting or disclosure was questioned. The card warns that the public date is unknown, so the letters are used only as a slow trait, a year late.
- **Origin:** adapted from Cassell, Dreher & Myers 2013 (from memory)
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `filings.parquet` rows with `form` = UPLOAD or CORRESP, `filed`. **Timing: assumed public no later than 252 sessions after `filed`; this is a guess and must be verified against EDGAR release dates before the result is trusted.**
- **Construction:** n = number of UPLOAD filings with `filed` between t-756 and t-252 sessions. Score = -z(n) within size half.
- **Variants:** CORRESP count; rounds per review (letters within 120 days of each other count as one review; use the largest); lag 378.
- **Predictions:** negative. Doubt it if larger firms (reviewed at least every three years by rule) drive it mechanically.
- **Closest known factor / old idea:** `dx_redaction_ct_order` (a different SEC interaction, -0.65).
- **Priority:** C. Kept only because the lag makes it safe; low expectations.

#### FL45 · `earnings_8k_item_bundle` — bad non-earnings items filed on earnings day
- **Thesis:** When an earnings 8-K also carries a restructuring, an impairment, a departure or a terminated agreement, the headline surprise crowds out the second piece of news, which is priced later.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `filings.parquet` `items` of 8-Ks containing 2.02; other 8-Ks of the CIK known the same session.
- **Construction:** Events = earnings announcements where the union of items across the CIK's 8-Ks known on t0 contains any of {2.05, 2.06, 5.02, 4.02, 1.02}. Score = -sum box(e, 1, 43).
- **Variants:** (a) H = 21, 42, 63; (b) 5.02 only; (c) interaction: -box when r0 < 0, +box when r0 > 0 ("clean-out welcomed"); (d) 2.05 or 2.06 only.
- **Predictions:** negative. Separation from the earnings surprise: the score does not use it; the test should report the result within terciles of r0 and, later, of the surprise from the earnings cluster. Doubt it if it is zero within r0 terciles.
- **Closest known factor / old idea:** post-earnings drift; `dx_ea_concurrent_filing`.
- **Priority:** B.

#### FL46 · `fiscal_year_change` — transition reports
- **Thesis:** Changing the fiscal year breaks comparability for a year. Firms rarely do it without a reason, and sometimes the reason is to blur a weak period.
- **Origin:** new
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `filings.parquet` rows with `form` in {10-KT, 10-QT}.
- **Construction:** Events = first transition report of a CIK in 756 sessions, excluding CIKs with a 2.01 or closed acquirer spell in the prior 252 sessions (post-merger alignment). Score = -sum box(e, 0, 252).
- **Variants:** no exclusion; H = 126, 252.
- **Predictions:** negative. Doubt it: very few events (probably under 20 a year); treat any result as anecdotal.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### FL47 · `busy_day_filing_drift` — filings that land on the most crowded days
- **Thesis:** On days when hundreds of firms report, each filing gets less attention and its reaction is less complete.
- **Origin:** adapted from Hirshleifer, Lim & Teoh 2009 (earnings on busy days, from memory)
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `filings.parquet` for the daily count; non-EA 8-Ks and 10-K/10-Q filings as events; daily returns.
- **Construction:** B(t) = number of distinct CIKs with a 10-K, 10-Q or 2.02 8-K known on t; b(t) = its percentile within the trailing 252 sessions. For each non-EA 8-K with a mandatory item and each 10-K/10-Q not filed on an earnings day: Score = sum (b(t0) - 0.5) x z0(e) x box(e, 1, 11).
- **Variants:** 8-Ks only; periodic reports only; B counted within the stock's 2-digit SIC; H = 5, 10, 21.
- **Predictions:** positive. Stronger for small firms. Doubt it if busy days are simply earnings-season days and the effect is a seasonal.
- **Closest known factor / old idea:** `dx_ea_return_busy` (0.72) for earnings; `dx_tenk_filing_drift` (0.01) was the unconditional 10-K reaction.
- **Priority:** B.

## D. Raising and returning capital

#### FL48 · `shelf_unscheduled` — a shelf registration that is not a routine renewal
- **Thesis:** A new S-3 says the firm wants the option to sell securities soon. Automatic shelves renewed on their three-year cycle say nothing; a non-automatic shelf, an early renewal, or an S-1 by a listed firm says a lot.
- **Origin:** adapted from the shelf-registration literature (Autore, Kumar & Shome 2008, from memory)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `shelf_registration` rows with `form`; `registration` rows; IPO dates.
- **Construction:** Weight: S-3 or F-3 = 1; S-3ASR or F-3ASR = 1 if the CIK's previous automatic shelf was filed less than 900 days earlier, else 0; `registration` (S-1, F-1) more than 252 sessions after the security's first trade = 1.5. Amendments excluded. Score = -sum weight x decay(e, 42).
- **Variants:** half-life 21, 42, 84; non-automatic only; ranks 1,001-2,000 only.
- **Predictions:** negative. Stronger for small, loss-making firms and after run-ups. Doubt it if the automatic-renewal class (weight 0) shows the same return.
- **Closest known factor / old idea:** `dx_fin_event_score` (0.85 best, 0.33 median) pooled shelves with everything else.
- **Priority:** B.

#### FL49 · `shelf_runup_hazard` — an open shelf and a rising price
- **Thesis:** A firm with a fresh, unused shelf holds an option to issue, and it exercises after a run-up. The pair (open shelf, recent run-up) predicts an offering, its discount, and the weak returns after it.
- **Origin:** new construction on the market-timing literature (Loughran & Ritter 1995, from memory)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `shelf_registration`, `offering` (excluding `note_program`), `known`; daily returns.
- **Construction:** Open(i, t) = 1 if the CIK has a non-automatic `shelf_registration` known in the prior 252 sessions and no `offering` known since it. U = z of the industry-adjusted return over the 63 sessions to t-1. Score = -Open x max(U, 0).
- **Variants:** run-up window 21, 63, 126; count automatic shelves filed in the prior 1,095 days as open; multiply by 1.5 if the CIK had an `offering` in the prior 756 sessions (known issuer); binary top quintile of U.
- **Predictions:** negative. Stronger in SIC 28, 36, 38, 73 and in ranks 1,001-2,000. First-stage check without returns: the offering rate in the next 42 sessions should rise with the score. Placebo: the same run-up without an open shelf should not show the effect. Doubt it if the placebo matches.
- **Closest known factor / old idea:** `dx_runway_offering_risk` (0.45, used cash runway from statements). This uses the legal ability to issue plus the incentive.
- **Priority:** A. Clear mechanism, a testable first stage, and thousands of firm-months.

#### FL50 · `shelf_lapse` — letting a shelf expire
- **Thesis:** A shelf lasts three years. A firm that had one and does not replace it is telling the market it has no plan to sell securities: the mirror image of issuance.
- **Origin:** new
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `shelf_registration` dates, `late_filing`.
- **Construction:** For each shelf, expiry X = `filed` + 1,095 days. If the CIK files no new `shelf_registration` between X - 126 sessions and X + 63 sessions, flag at X + 63. Skip CIKs with a `late_filing` in the 252 sessions before X (they lost eligibility rather than chose). Score = +box(flag, 0, 252).
- **Variants:** only CIKs that renewed at least once before; H = 126, 252.
- **Predictions:** positive, weakly. Doubt it if lapsers are mostly firms acquired or shrinking out of eligibility.
- **Closest known factor / old idea:** net issuance, inverted.
- **Priority:** C.

#### FL51 · `effect_notice_window` — the day a shelf becomes usable
- **Thesis:** A non-automatic shelf cannot be used until the SEC declares it effective. Firms that needed money have been waiting for that day, so offerings cluster right after it.
- **Origin:** new
- **Type · horizon:** event-driven · weeks
- **Inputs:** `filings.parquet` rows with `form` = EFFECT; `shelf_registration`; `offering`.
- **Construction:** Match each EFFECT of a CIK to its most recent non-automatic `shelf_registration` in the prior 126 sessions, with no S-4 or S-1 filed in between. Score = -box(effect, 0, 21), set to 0 once an `offering` is known.
- **Variants:** H = 10, 21, 42; x max(U, 0) as in FL49.
- **Predictions:** negative. Doubt it if EFFECT rows are missing for many shelves (check coverage by year before testing).
- **Closest known factor / old idea:** FL49; none old.
- **Priority:** C.

#### FL52 · `serial_issuer` — how often the firm has come to market
- **Thesis:** Firms that raise equity again and again are funding losses. The count of offerings is known the day each happens, long before share counts are reported.
- **Origin:** adapted from the net-issuance literature (Pontiff & Woodgate 2008, from memory)
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `offering` (non-`note_program`; forms 424B5, 424B4; 424B2 only for non-financials), FL20's private placements.
- **Construction:** Collapse offerings of a CIK less than 10 sessions apart into one (at-the-market supplements). n = collapsed offerings plus private placements in the trailing 504 sessions. Score = -log(1 + n).
- **Variants:** windows 252, 504, 756; binary n >= 3; exclude the latest 63 sessions (to separate the trait from event drift); non-financial only.
- **Predictions:** negative. Stronger in small growth firms. Doubt it if nothing remains after the net-issuance factor from statements.
- **Closest known factor / old idea:** net issuance; `dx_fin_event_score`.
- **Priority:** B.

#### FL53 · `offering_prior_return_split` — rescue offerings against opportunistic ones
- **Thesis:** An offering after a long fall removes a funding worry and lets the stock recover. An offering after a run-up is the firm selling high. The same event has opposite meanings depending on the path into it.
- **Origin:** new (context: DeAngelo, DeAngelo & Stulz 2010, from memory, on issuers that would otherwise run out of cash)
- **Type · horizon:** reversal and overreaction · 1-3 months
- **Inputs:** `offering` rows (not `resale_offering`, not `note_program`), `known`; daily returns.
- **Construction:** Events = first collapsed offering (as FL52) per CIK per 21 sessions. P = pre(e, 126); zP = P divided by the cross-sectional standard deviation of 126-session industry-adjusted returns on t0, clipped at +-2. Score = sum (-zP) x box(e, 1, 64).
- **Variants:** H = 21, 63, 126; prior window 63, 252; rescue leg only (P < 0).
- **Predictions:** positive (after a fall: up; after a run-up: down). Placebo: the same score on non-issuers should be weaker. Doubt it if the placebo is equal (then it is ordinary reversal).
- **Closest known factor / old idea:** `dx_secondary_supply_recovery` (-0.06, unconditional rebound sized by the day-0 fall).
- **Priority:** B.

#### FL54 · `offering_rhythm_hazard` — the firm's own financing clock
- **Thesis:** Cash-burning firms raise money at a fairly regular interval. When the usual interval has passed, an offering is due, and the price does not fully reflect it.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** collapsed offerings and private placements (FL52), `known`.
- **Construction:** For CIKs with at least 3 such events in the prior 1,260 sessions, each at least 42 sessions apart: m = median interval; a = sessions since the last. Score = -1 while 0.8m <= a <= 1.5m, else 0; reset when a new offering is known.
- **Variants:** band 0.7m-1.3m; at least 2 events; x max(U21, 0) with a 21-session run-up.
- **Predictions:** negative. First-stage check without returns: the offering rate inside the band against outside. Doubt it if the first stage is flat.
- **Closest known factor / old idea:** `dx_runway_offering_risk` (0.45, statement-based).
- **Priority:** B.

#### FL55 · `resale_sequence` — which sale by the holders this is
- **Thesis:** A sponsor sells down in several blocks. The first resale prospectuses warn of more to come; by the third or fourth the overhang is nearly gone and the stock is freed.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `resale_offering` (424B7), IPO `first_date`.
- **Construction:** k = ordinal of the resale offering for the CIK within the trailing 756 sessions (collapse those within 5 sessions). Score = -box(e, 0, 21) if k <= 2; +box(e, 5, 68) if k >= 3.
- **Variants:** threshold k >= 2; only securities within 1,260 sessions of an `ipo`; late leg only.
- **Predictions:** early sales negative, late sales positive. Doubt it if both legs have the same sign.
- **Closest known factor / old idea:** `dx_secondary_holder_sale` (-0.14) treated every sale alike.
- **Priority:** C.

#### FL56 · `registered_debt_fwp` — registered bond deals found from term sheets
- **Thesis:** A free-writing prospectus with a prospectus supplement on the same day is a registered bond deal. Like other external financing, heavy bond issuance is followed by weak equity returns.
- **Origin:** adapted from Spiess & Affleck-Graves 1999 (from memory)
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `filings.parquet` rows with `form` = FWP; `offering` rows (424B2, 424B5); `note_program`.
- **Construction:** Bond deal = a non-financial, non-`note_program` CIK with an FWP and a 424B2 or 424B5 known within 2 sessions of each other. n = bond deals in the trailing 252 sessions. Score = -z(n) within 2-digit SIC.
- **Variants:** union with FL12's new-debt count; box(e, 0, 126) per deal; exclude deals within 126 sessions of an acquirer spell (deal financing).
- **Predictions:** negative, weakly. Doubt it for large investment-grade issuers, where borrowing often funds buybacks.
- **Closest known factor / old idea:** investment; FL12.
- **Priority:** C.

#### FL57 · `self_tender_confirmed` — issuer tenders the market reads as a real buyback
- **Thesis:** A self-tender for shares at a premium signals undervaluation. But SC TO-I also covers option exchanges and note tenders, which carry no such signal. A positive day-0 reaction separates the real ones.
- **Origin:** adapted from Lakonishok & Vermaelen 1990 and Peyer & Vermaelen 2009 (from memory)
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `tender_offer_issuer` (non-amendment), daily returns.
- **Construction:** Events = first SC TO-I of a CIK in 126 sessions with r0 > +2%. Score = +sum box(e, 1, 127).
- **Variants:** threshold 0%, 2%, 4%; H = 63, 126, 252; ranks 1,001-2,000 only.
- **Predictions:** positive. Doubt it if it is just continuation of any +2% day (placebo: +2% days on other filings).
- **Closest known factor / old idea:** `dx_issuer_tender_asr` (-0.23, unconditional). The reaction filter is the change.
- **Priority:** C.

#### FL58 · `going_private_bump` — insider-led buyouts
- **Thesis:** In a going-private deal the buyer is an insider who bids low. Special committees and minority holders often win a higher price, so the target carries a spread plus an option on a bump.
- **Origin:** adapted from the freeze-out literature (Bates, Lemmon & Linck 2006; Subramanian 2007; from memory)
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** `going_private` (SC 13E3), target spells.
- **Construction:** Score = +1 from t0 + 1 of the first SC 13E3 until the target spell ends, capped at 189 sessions.
- **Variants:** cap 126, 252; skip if an SC TO-T by an unrelated bidder exists; start at t0.
- **Predictions:** positive, small, steady. Doubt it if a few broken deals erase it (about 36 events a year).
- **Closest known factor / old idea:** merger arbitrage; FL64.
- **Priority:** C.

#### FL59 · `raise_to_return_switch` — from raising capital to returning it
- **Thesis:** A firm that used to sell equity and now starts paying it back has crossed from cash-consuming to cash-generating. That change of regime is under-noticed because each event alone looks small.
- **Origin:** new
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** collapsed offerings and private placements; regular-dividend series; `tender_offer_issuer`.
- **Construction:** Eligible = CIK with at least one offering or private placement between t-1260 and t-252 sessions and none since. Event = its first regular dividend declaration in 1,260 sessions, or an SC TO-I. Score = +sum box(e, 0, 252).
- **Variants:** dividend trigger only; H = 126, 252.
- **Predictions:** positive. Doubt it if it is the profitability factor relabelled.
- **Closest known factor / old idea:** `dx_div_change_drift` (initiations), profitability.
- **Priority:** C.

#### FL60 · `ipo_anniversary_supply` — one year after the IPO
- **Thesis:** Twelve months after listing a firm becomes eligible for a shelf, and early holders' gains become long-term for tax. Both bring supply: follow-on registrations and insider selling cluster just after the anniversary.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `events_ipos.parquet` (`kind` = ipo, `first_date`).
- **Construction:** A = `first_date` + 365 days, rolled to a session. Score = -1 on sessions A-10 to A+42.
- **Variants:** window to A+21 or A+63; x max(z of return since `first_date`, 0) (winners have gains to realise); only if no `offering` or `resale_offering` since the IPO.
- **Predictions:** negative. First-stage check without returns: `shelf_registration` and `resale_offering` rates by month since IPO should peak in months 12-14. Doubt it if they do not.
- **Closest known factor / old idea:** IPO underperformance; lock-up expiry (FL78).
- **Priority:** B. A dated, rule-driven supply event that is not in the old library.

## E. Mergers and contests

Deal spells, stock deals and cash tenders are defined in the conventions. All `merger_terms` theses are **short history, small sample** (about 80-150 deals a year in 2012-2019, 16 in 2020-2021, none after, earlier top-1,000 names only).

#### FL61 · `acquirer_pressure_release` — the acquirer after a stock deal closes
- **Thesis:** In a stock deal, arbitrageurs short the acquirer for the whole pending period. At the close they cover with the shares they receive, the pressure ends, and the acquirer's price recovers.
- **Origin:** adapted from Mitchell, Pulvino & Stafford 2004 (checked: price pressure on stock-deal acquirers from arbitrage shorting, short-lived, and pressure around closings)
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** acquirer spells flagged as stock deals; the `8k_2.01` that ends the spell, `known`.
- **Construction:** tc = `known` of the completing 2.01. Score = +box(tc, 0, 21).
- **Variants:** H = 5, 10, 21; weight by target size over acquirer size when the target is one of our securities (via `counterparty_cik`), else 1; cash tenders as a placebo (no shorting, so no effect expected).
- **Predictions:** positive. Stronger when the target is large relative to the acquirer. Doubt it if the cash-tender placebo is equal, or if the sign is negative (long-run post-merger weakness starting at once).
- **Closest known factor / old idea:** `dx_acquirer_stock_deal` (1.08, six months around stock deals). This is a short window tied to the completion date, with a flow story.
- **Priority:** B.

#### FL62 · `cash_tender_acquirer` — acquirers that pay cash through a tender offer
- **Thesis:** Paying cash signals the bidder thinks its own shares are worth keeping; cash tender acquirers have outperformed for a year or more.
- **Origin:** Loughran & Vijh 1997 (from memory)
- **Type · horizon:** momentum and drift · 3-12 months
- **Inputs:** `tender_offer_third_party` rows with `role` = filer (`side` = acquirer); `merger_registration`.
- **Construction:** Events = start of a cash-tender acquirer spell. Score = +sum box(e, 5, 257).
- **Variants:** H = 126, 252; include acquirer spells with no S-4 and a 2.03 within 63 sessions (debt-financed mergers); require the acquirer to be at least 5x the target by market cap when the target is known.
- **Predictions:** positive. Doubt it if role errors are common: check that the filer on SC TO-T is the operating bidder and not a shell subsidiary (the parent's CIK may be missing from the row).
- **Closest known factor / old idea:** `dx_acquirer_stock_deal` is the opposite case.
- **Priority:** B.

#### FL63 · `acquirer_reaction_continuation` — the market's first verdict on a deal
- **Thesis:** The acquirer's reaction on announcement is the market's estimate of value created or destroyed. It under-reacts: badly received deals keep losing (integration problems, break risk, later write-offs), well received ones keep gaining.
- **Origin:** new construction on a known pattern (Rau & Vermaelen 1998, from memory)
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** start of acquirer spells; `merger_terms` rows with `filer_role` = acquirer as an alternative start date; daily returns.
- **Construction:** Score = sum z0(e) x box(e, 1, 64), with e the first event of the acquirer spell.
- **Variants:** H = 21, 63, 126; negative reactions only; stock deals only; start from the `merger_terms` 8-K where available (earlier than the first 425 in some deals).
- **Predictions:** positive (continuation). Stronger for stock deals and large targets. Doubt it if day 0 of the spell is not the announcement day (compare spell starts with `merger_terms` dates on the overlap; if they differ by more than a session in over 20% of cases, use `merger_terms` only).
- **Closest known factor / old idea:** `dx_acquirer_stock_deal`; news momentum.
- **Priority:** B.

#### FL64 · `target_pending_carry` — holding targets until the deal closes
- **Thesis:** A target trades below the offer because the deal may break. Bearing that risk has paid a steady premium.
- **Origin:** Mitchell & Pulvino 2001 (from memory)
- **Type · horizon:** risk premia and quality · 1-3 months
- **Inputs:** target spells.
- **Construction:** Score = +1 from t0 + 1 of the spell start to the spell end.
- **Variants:** (a) tender-offer targets only (SC TO-T or SC 14D9 in the spell: fast, rarely fail); (b) from the definitive proxy (form DEFM14A) on; (c) skip the first 5 sessions; (d) drop spells older than 252 sessions. Strongest expected: (a).
- **Predictions:** positive, small, low volatility. Note that neutralising to beta and volatility changes what this earns; report it both ways. Doubt it if breaks in the small half dominate.
- **Closest known factor / old idea:** merger arbitrage. `dx_rumor_fade` (1.49) worked on rumours from news, a different stage.
- **Priority:** B. Also needed as a mask (see conditioners).

#### FL65 · `merger_spread_cash` — the spread to the stated cash price
- **Thesis:** For cash deals the spread to the offer price is the market's price of break risk. Wider spreads pay more on average, up to the point where the spread says the deal is in trouble.
- **Origin:** Mitchell & Pulvino 2001; Baker & Savasoglu 2002 (from memory). *Short history, small sample.*
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** `merger_terms.parquet`: `known`, `filer_role`, `consideration`, `cash_per_share`, `price_per_share`, `termination_fee_usd_m`, `deal_value_usd_m`; target spells; daily close.
- **Construction:** For rows with `filer_role` = target, cash consideration and a price P (`price_per_share`, else `cash_per_share`): spread(t) = P / close(t-1) - 1, while the target spell is open. Score = clip(spread, 0, 0.15) if 0 < spread <= 0.30; 0 otherwise.
- **Variants:** (a) multiply by min(`termination_fee_usd_m`/`deal_value_usd_m`, 0.05)/0.03 (commitment); (b) include spreads above 30% at the cap; (c) negative spreads (price above the offer, a higher bid expected): score +0.05; (d) spread divided by spell age in years (crude annualisation).
- **Predictions:** positive. Doubt it if extraction errors in P are frequent: require |spread| < 50% on the first day and check 30 rows by hand.
- **Closest known factor / old idea:** none in the old library (terms were not used).
- **Priority:** B, on a short sample.

#### FL66 · `stock_deal_pair_spread` — target against acquirer at a fixed exchange ratio
- **Thesis:** With a fixed ratio, the target is worth ratio x acquirer price plus cash. The gap is the classic paired arbitrage.
- **Origin:** Mitchell, Pulvino & Stafford 2004 (checked). *Short history, small sample.*
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** `merger_terms`: `exchange_ratio`, `ratio_fixed`, `cash_per_share`; `events.parquet` `counterparty_cik` on the 425 rows of the spell to link target and acquirer securities; closes; market cap.
- **Construction:** For deals with `ratio_fixed` true and both sides among our securities: implied = `exchange_ratio` x acquirer close + (`cash_per_share` or 0). s = implied / target close - 1, on closes of t-1. Score: target +clip(s, 0, 0.15); acquirer -clip(s, 0, 0.15) x min(target cap / acquirer cap, 1).
- **Variants:** target leg only; require 0 < s < 0.30; hold only after the definitive proxy.
- **Predictions:** positive on the pair. Doubt it if fewer than about 15 pairs a year can be linked.
- **Closest known factor / old idea:** `dx_acquirer_stock_deal` (acquirer leg).
- **Priority:** C. Tiny sample.

#### FL67 · `deal_age_hazard` — time passing is news
- **Thesis:** The chance a deal completes in the coming weeks rises and then falls with its age. Investors under-use the calendar: they are too cautious while completion is most likely and too hopeful about deals that have dragged on.
- **Origin:** Giglio & Shue 2014 (checked: the completion hazard is hump-shaped and predicts returns)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** target spells with their outcomes, from 2004.
- **Construction:** On spells that ended before the fitting date (expanding window, refit each January, starting with 2004-2011): hazard h(a) = share of spells alive at age a (in 21-session buckets) that complete in the next 21 sessions, separately for tender-offer spells and others. Score for a target at age a = (h(a) - mean of h over live spells that day) / standard deviation, from t0 + 1.
- **Variants:** stale leg only: -1 when a exceeds the 90th percentile of completed-spell lengths; fixed rule: +1 for a in 42-126, -1 for a > 252; merger spells only.
- **Predictions:** positive. Doubt it if spell ends are badly dated (a 2.01 by the target is often missing because the target stops filing; then use the last bar as completion).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### FL68 · `deal_milestones` — steps that lower the risk
- **Thesis:** Each formal step (definitive proxy mailed, holder vote passed) removes a way for the deal to fail. Spreads should narrow at each; if arbitrage capital is slow, they narrow over days.
- **Origin:** new
- **Type · horizon:** event-driven · weeks
- **Inputs:** `merger_proxy` rows with `form` = DEFM14A; `8k_5.07` by target or acquirer inside a spell; target spells.
- **Construction:** Milestones inside an open target spell: first DEFM14A by the target; a 5.07 by the target; a 5.07 by the linked acquirer. Score for the target = +sum box(milestone, 0, 10).
- **Variants:** H = 5, 10, 21; DEFM14A only; number of 425 filings in the trailing 21 sessions as a (negative) measure of how hard the parties are campaigning.
- **Predictions:** positive, small. Doubt it if indistinguishable from FL64 on the same days.
- **Closest known factor / old idea:** FL64.
- **Priority:** C.

#### FL69 · `contested_bid` — a second bidder or holders opposing the price
- **Thesis:** When a second party files on the same target, or holders campaign against the deal, the price is in play: the target tends to get more, the bidder tends to overpay.
- **Origin:** adapted from the bidding-contest literature (Bradley, Desai & Kim 1988, from memory)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `counterparty_cik` on SC TO-T and 425 rows; `proxy_fight` rows on the target inside a spell.
- **Construction:** Contest day = the first day a target spell has two distinct `counterparty_cik` values within 126 sessions (ignoring pairs where one name contains the other, a parent and its merger subsidiary), or a `proxy_fight` row with the target as subject. Score: target +box(contest, 0, 42); the latest bidder among our securities -box(contest, 0, 42).
- **Variants:** target leg only; two-bidder contests only.
- **Predictions:** target positive, bidder negative. Doubt it: rare, and subsidiary CIKs will create false second bidders; hand-check every event.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### FL70 · `failed_deal_aftermath` — after a deal is called off
- **Thesis:** When a deal breaks, arbitrageurs sell the target at any price. A cash bid has also shown that an informed buyer valued the firm above its old price, and that revaluation persists. An acquirer whose deal the market disliked is relieved.
- **Origin:** Malmendier, Opp & Saidi 2016 (checked: targets of failed cash bids keep about +15%, stock-bid targets return to the old level)
- **Type · horizon:** reversal and overreaction · 1-3 months
- **Inputs:** spells ended by termination (conventions); spell type (cash tender, stock deal); r0 at the acquirer's spell start.
- **Construction:** Termination is confirmed 10 sessions after the 1.02 (no completion seen). Target: +box(confirm, 0, 63) for cash deals (acquirer filed no S-4), 0 for stock deals. Acquirer: +box(1.02 date, 1, 43) if its z0 at spell start was below -1.
- **Variants:** all targets regardless of payment; H = 42, 63, 126; no confirmation wait for the acquirer leg.
- **Predictions:** positive on both legs. Doubt it if a 1.02 inside a spell is usually unrelated to the deal (a credit agreement ended on completion): check that terminated spells are not followed by a delisting within 63 sessions.
- **Closest known factor / old idea:** `dx_rumor_fade` (1.49, rumours that go nowhere, from news) is the nearest; this is the formal-agreement stage.
- **Priority:** B.

#### FL71 · `proxy_fight_onset` — the first dissident filing
- **Thesis:** A dissident who files proxy material has committed money and reputation to change the company. Targets gain during campaigns, through settlements, strategy changes and sales.
- **Origin:** adapted from Mulherin & Poulsen 1998 and Brav, Jiang, Partnoy & Thomas 2008 (from memory)
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `proxy_fight` rows with `role` = subject (`side` = target); `8k_5.08`.
- **Construction:** Event = first `proxy_fight` row with the security as target, or an `8k_5.08`, after 504 sessions without either. Score = +decay(e, 63).
- **Variants:** half-life 42, 63, 126; only when the first filing is dissident-authored (forms DFAN14A, PREC14A, DEFC14A with a `counterparty_cik`); weight x1.5 if pre(e, 252) < 0.
- **Predictions:** positive. Stronger for underperformers and smaller firms. Doubt it if all the gain precedes t0 (the 13D came earlier; that part belongs to the institutional-holdings cluster).
- **Closest known factor / old idea:** activism (13D) studies; nothing in the old filings library.
- **Priority:** B.

#### FL72 · `proxy_fight_outcome` — settled, won or lost
- **Thesis:** A quick settlement puts the dissident's people on the board and change follows. A fight that goes to a vote and leaves the board unchanged ends with the activist leaving and the premium fading.
- **Origin:** adapted from Bebchuk, Brav, Jiang & Keusch 2020, "Dancing with activists" (from memory)
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `proxy_fight` rows and forms; `8k_5.02`; `8k_5.07`.
- **Construction:** Contest spell = from onset (FL71) until 42 sessions pass with no `proxy_fight` row. *Settled* = a 5.02 by the target known between onset and spell end, and no form DEFC14A filed. *Voted* = a DEFC14A exists and a 5.07 follows; then *dissident seated* if a 5.02 is known within 10 sessions after the 5.07, else *management won*. Score: settled +box(end, 0, 126); dissident seated +box(5.07, 0, 126); management won -box(5.07, 0, 126).
- **Variants:** settled leg only; H = 63, 126, 252.
- **Predictions:** as signed. Doubt it: three heuristics stacked. Hand-check 30 contests before believing any number.
- **Closest known factor / old idea:** none.
- **Priority:** C.

## F. Distress and exit

#### FL73 · `surprisal_warning_score` — a running count of warnings, weighted by rarity
- **Thesis:** Warning filings arrive one at a time and each is shrugged off. Their accumulation is the signal, and a rare warning should count for more than a common one.
- **Origin:** new construction of an old idea
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `late_filing`, `8k_4.02`, `8k_4.01`, `8k_2.04`, `8k_2.06`, `8k_3.01`, `8k_5.04`, `8k_5.05`, 10-Q/A, late 8-Ks (FL24's events), 5.02 bursts (two or more FL1 events in 42 sessions), all with `known`.
- **Construction:** For type k: p_k = share of member firm-years with at least one event of type k, estimated on 2004-2011 and re-estimated each January on all earlier years. w_k = -ln(p_k). Score = -sum over events of w_k x 0.5^((t - t0)/126).
- **Variants:** half-life 63, 126, 252; equal weights; breadth (number of distinct types alive in 252 sessions) instead of the weighted sum; without the 5.02 bursts and late 8-Ks (the "classic" set).
- **Predictions:** negative. Stronger in ranks 1,001-2,000. Doubt it if it is no better than its single best component, or if breadth 1 and breadth 3 look alike.
- **Closest known factor / old idea:** `dx_gov_distress_score` (0.95 best, 0.59 median, with language-model scores). This uses no text, weights by measured rarity, and adds lateness and bursts.
- **Priority:** A. The old version was among the best event ideas; this one is reproducible from the item list alone and extends to 2,000 names.

#### FL74 · `bad_event_hazard` — predicting the next bad filing from the chain so far
- **Thesis:** Bad events come in chains (restructuring, impairment, departure, late filing). The market prices each as it lands and gives too little weight to what the chain so far implies about the next link.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** all event types with `known`, from 2004. No returns are used in fitting.
- **Construction:** Target y(i, t) = 1 if the security has an event in FL73's set, or a collapsed offering (FL52), known in the next 63 sessions. Features = for each `event_type`, an indicator of at least one event in the trailing 252 sessions, plus the same for 63 sessions. Fit a logistic regression each January on month-end observations from all earlier years (first fit: 2004-2011). Score = -z(predicted probability).
- **Variants:** target horizon 21, 63, 126; target without offerings; a plain transition table (probability by the last event type) instead of the regression.
- **Predictions:** negative. Doubt it if the fitted probability is just the count of past events (then FL73 already has it); compare the two directly.
- **Closest known factor / old idea:** `dx_gov_distress_score`; `dx_runway_offering_risk`.
- **Priority:** B. The frontier version of the distress score.

#### FL75 · `exit_forms` — delisting and deregistration filings outside a deal
- **Thesis:** A Form 15 or Form 25 on a company that is not being acquired means it is leaving a market or going dark, and holders who cannot own unlisted shares must sell.
- **Origin:** adapted from Leuz, Triantis & Wang 2008 (from memory)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `delisting`, `deregistration`, target spells, `8k_3.01`.
- **Construction:** Events = Form 15 or Form 25 rows on a member with no target spell in the prior 252 sessions and no 2.01 or 5.01 known in the prior 21. Score = -sum box(e, 0, 63).
- **Variants:** Form 15 only; skip Form 25s preceded by a 3.01 within 30 sessions (announced transfers); require pre(e, 126) < 0.
- **Predictions:** negative. Doubt it: most rows will be for a class of notes or preferred, or a move between exchanges. Sample 30 before testing; if fewer than a third concern the common stock, drop the idea.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### FL76 · `reverse_split_drift` — after a reverse split
- **Thesis:** A reverse split is done to stay listed or look respectable. It fixes the price, not the business, and the stocks keep falling.
- **Origin:** Kim, Klein & Rosenfeld 2008 (checked: negative abnormal returns over three years after reverse splits)
- **Type · horizon:** momentum and drift · 3-12 months
- **Inputs:** `raw/splits.parquet` rows with `adjustment_type` = reverse_split, `execution_date` (known that day), matched to securities through the bars' `split_factor`.
- **Construction:** Score = -sum box(execution, 0, 252).
- **Variants:** H = 63, 126, 252; weight 1.5 for ratios of 1-for-5 or steeper; members in ranks 1,001-2,000 only.
- **Predictions:** negative. Doubt it if the $5 price floor leaves only the healthier cases (few events in the universe).
- **Closest known factor / old idea:** distress; `dx_split_announce_drift` (-0.65) was forward splits from news.
- **Priority:** B.

#### FL77 · `forward_split_fade` — the weeks after a forward split takes effect
- **Thesis:** Forward splits follow long run-ups and draw retail attention that peaks when the split takes effect. With the event over, attention moves on.
- **Origin:** new timing (execution day, since no announcement date exists); the ex-date effect itself is Grinblatt, Masulis & Titman 1984 (from memory)
- **Type · horizon:** reversal and overreaction · 1-3 months
- **Inputs:** `raw/splits.parquet` rows with `adjustment_type` in {forward_split, stock_dividend}, `execution_date`.
- **Construction:** Events = forward splits of at least 3-for-2, and stock dividends of at least 10%. Score = -sum box(execution, 1, 43).
- **Variants:** H = 21, 42, 126; only if pre(execution, 126) is in the top third of the cross-section; a separate +1 on the session before execution (to hold through the ex-day, which has historically been positive).
- **Predictions:** negative after execution; the ex-day leg positive. Doubt it if the post-execution return is positive (the classic split drift of Ikenberry, Rankine & Stice 1996, from memory).
- **Closest known factor / old idea:** `dx_split_announce_drift` (-0.65 when long after the announcement). The sign here leans on that result, so the sub-period check matters.
- **Priority:** C.

## G. New listings

A new listing joins the universe only at a monthly rebuild, so every score below is non-zero only once the security is a member. "Age" is sessions since `first_date` in `events_ipos.parquet`.

#### FL78 · `lockup_predrift` — into the lock-up expiry
- **Thesis:** When the lock-up ends, insiders and venture funds can sell. The date is in the prospectus, yet prices still fall into and at the expiry.
- **Origin:** Field & Hanka 2001 (checked: three-day abnormal return of about -1.5%, a lasting 40% rise in volume, larger for venture-backed firms)
- **Type · horizon:** event-driven · weeks
- **Inputs:** `lockup_expiry` rows: `event_date` (the expiry X), `known` (once the prospectus is public), `estimated`.
- **Construction:** Score = -1 on sessions X-10 to X-1 (so the last return earned is the expiry day's), for securities that are members and whose `lockup_expiry` row is known by then.
- **Variants:** lead 5, 10, 21 sessions; parsed lengths only (`estimated` false); weight by max(z of return since `first_date`, 0) + 0.5 (insiders with gains sell more); skip securities with an `offering` or `resale_offering` before X (an early release already happened).
- **Predictions:** negative. Stronger for big winners since the IPO and for parsed dates. Doubt it if the estimated-date group is as strong as the parsed group (the date would not be doing the work).
- **Closest known factor / old idea:** not in the old library. Short-horizon, flow-driven.
- **Priority:** A. Documented, exact dates parsed for about 95% of IPOs, and the names are in the wider universe by then.

#### FL79 · `lockup_post_supply` — the weeks after the expiry
- **Thesis:** Venture funds distribute shares to their investors over weeks after the lock-up ends, and those investors sell. Supply keeps coming after the expiry day.
- **Origin:** adapted from Field & Hanka 2001 (checked) and Brav & Gompers 2003 (from memory)
- **Type · horizon:** event-driven · weeks
- **Inputs:** as FL78; daily returns.
- **Construction:** Score = -box(X, 1, 22).
- **Variants:** H = 10, 21, 42; x the same winner weight as FL78; rebound version: +box(X, 1, 22) only when the industry-adjusted return over X-10 to X was below -10%.
- **Predictions:** negative, weaker than FL78. Doubt it if positive (the drop is anticipation and reverses).
- **Closest known factor / old idea:** FL78.
- **Priority:** C.

#### FL80 · `ipo_seasoning` — the first three years
- **Thesis:** Newly listed firms are sold at optimistic prices in favourable windows and disappoint as they season.
- **Origin:** Ritter 1991; Loughran & Ritter 1995 (from memory)
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `events_ipos.parquet`: `kind` = ipo, `first_date`; counts of IPOs by date; pricing and registration dates.
- **Construction:** Score = -1 if 126 <= age < 756, else 0.
- **Variants:** (a) 252-756 and 126-504; (b) weight by the percentile of the number of IPOs in the 126 sessions around `first_date` against all earlier 126-session windows (hot-market cohorts); (c) weight by speed: 1.5 if the time from the first public S-1 (`ipo_registration`) to `first_date` was under 30 days (hot deals); (d) linear fade from -1 at 126 to 0 at 756.
- **Predictions:** negative. Stronger for hot-market cohorts. Doubt it if nothing is left after neutralising size, volatility and industry (the known result is concentrated in small growth firms).
- **Closest known factor / old idea:** net issuance, small growth. Not in the old library as an age rule.
- **Priority:** B.

#### FL81 · `spinoff_child` — spun-off companies after the forced selling
- **Thesis:** Holders of the parent receive shares they did not choose and often cannot keep. They sell in the first weeks; freed from the parent, the new firm then does better than expected.
- **Origin:** Cusatis, Miles & Woolridge 1993 (checked; McConnell, Ozbilgin & Wahal 2001 could not reproduce the excess returns on a later sample)
- **Type · horizon:** momentum and drift · 3-12 months
- **Inputs:** `events_ipos.parquet`: `kind` = spinoff, `first_date`.
- **Construction:** Score = +1 if 42 <= age < 504, else 0.
- **Variants:** 21-252; 63-756; x1.5 if the industry-adjusted return over the first 42 sessions was negative (more forced selling).
- **Predictions:** positive. Doubt it: about 15 spin-offs a year, so the test has little power; the disputed literature is a second reason.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** B.

#### FL82 · `shell_exit_506` — companies that listed by merging with a shell
- **Thesis:** A firm that reaches the market through a blank-cheque merger skips the scrutiny of an IPO, arrives with heavy dilution from sponsor shares and warrants, and has underperformed badly on average. Item 5.06 (change in shell status) dates the merger exactly.
- **Origin:** Klausner, Ohlrogge & Ruan 2022, "A sober look at SPACs"; Gahng, Ritter & Zhang 2023 (from memory)
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `8k_5.06` rows, `known`; `events_ipos.parquet` `kind` = registered_other as a second marker.
- **Construction:** Event = first 5.06 filing of a CIK. Score = -box(e, 5, 504).
- **Variants:** H = 252, 504; union with `kind` = registered_other listings (age 21-504); 2020-2023 against earlier years reported separately.
- **Predictions:** negative. Doubt it if nearly all events fall in 2020-2022 (then it is one episode, not a pattern); report the count by year first.
- **Closest known factor / old idea:** FL80; net issuance.
- **Priority:** B.

#### FL83 · `spinoff_parent` — the parent after the separation
- **Thesis:** Parents that shed a business become more focused and have also outperformed.
- **Origin:** Cusatis, Miles & Woolridge 1993 (checked, with the same later dispute)
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** spin-off `first_date` D; `8k_2.01` of other CIKs; market cap. **The parent is not recorded in the data: this uses a heuristic link.**
- **Construction:** Candidate parent = a member whose CIK has an 8-K containing 2.01 known between D-2 and D+4 sessions, and whose market cap on D-5 is at least 2x the spin-off's first-day market cap. If exactly one candidate exists, score it +box(D, 5, 257); if none or several, no score.
- **Variants:** also accept a candidate in the same 2-digit SIC with any 8-K in the window; H = 126, 252.
- **Predictions:** positive. Doubt it unless a hand check of 20 links finds at least 16 correct.
- **Closest known factor / old idea:** none.
- **Priority:** C. The link is the problem; see open questions.

#### FL84 · `early_followon_before_lockup` — a secondary sale before the lock-up ends
- **Thesis:** Underwriters waive a lock-up early only when the stock has run and demand is strong. Insiders who sell at that moment are selling high.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `offering` (form 424B4 after `first_date`), `resale_offering`; `lockup_expiry` date X.
- **Construction:** Event = an `offering` with form 424B4, or a `resale_offering`, known more than 20 sessions after `first_date` and before X. Score = -sum box(e, 0, 42).
- **Variants:** H = 21, 42, 84; skip the 5 sessions after the event.
- **Predictions:** negative. Doubt it if positive (the waiver is a sign of quality and momentum continues).
- **Closest known factor / old idea:** `dx_secondary_holder_sale` (-0.14).
- **Priority:** C.

## H. Index events

#### FL85 · `sp500_add_window` — additions from the announcement to the funds' close
- **Thesis:** Index funds must buy at the close before the effective date. What is left of the index effect after the overnight jump should sit in the sessions before that close.
- **Origin:** Beneish & Whaley 1996 (from memory); Greenwood & Sammon (checked: the addition effect fell from about 7% in the 1990s to under 1% in 2010-2020, partly because most additions now migrate from the MidCap 400)
- **Type · horizon:** event-driven · days
- **Inputs:** `events_sp500.parquet`: `action` = add, `known`, `last_before`, `announce_basis`. `trade_day` is **not** used (hindsight).
- **Construction:** For rows with `announce_basis` = citation and `known` < `last_before`: score = +1 on sessions `known` to `last_before` - 1 (the last return earned ends at the close of `last_before`).
- **Variants:** last 2 sessions only; additions that were not members of our universe's top 600 by market cap 126 sessions earlier (less likely to be MidCap migrations, so the demand is not offset); test `effective` in place of `last_before`.
- **Predictions:** positive, small. Doubt it: the published decline says little is left, and about 20 usable additions a year give little power.
- **Closest known factor / old idea:** `dx_sp500_event_path` (0.06) covered deletions and the post-add reversal, timed with the hindsight `trade_day`. This is the pre-effective leg with clean timing.
- **Priority:** C.

#### FL86 · `sp500_delete_rebound` — deleted stocks, timed without hindsight
- **Thesis:** Funds must sell a deleted stock at one close. The selling pushes the price below value, and it recovers over the following weeks.
- **Origin:** Chen, Noronha & Singal 2004 (from memory)
- **Type · horizon:** reversal and overreaction · 1-3 months
- **Inputs:** `events_sp500.parquet`: `action` = delete, `reason`, `known`, `last_before`; deal spells.
- **Construction:** Keep deletions whose `reason` does not match acqui|merg|purchas|private|bankrupt (case-insensitive) and whose security has no open target spell. Score = -1 on `known` to `last_before` - 1; +1 on `last_before` to `last_before` + 42.
- **Variants:** rebound leg only; H = 21, 42, 84; weight by market cap / 21-session dollar volume (days of selling).
- **Predictions:** positive on both legs. Doubt it: the old version found almost nothing.
- **Closest known factor / old idea:** `dx_sp500_event_path` (0.06). Changes: timing from `last_before`, and deleted names now stay in the 2,000-stock universe instead of dropping out of the top 1,000.
- **Priority:** C.

#### FL87 · `russell_proxy_predrift` — predicted movers across the Russell 1000/2000 line
- **Thesis:** A stock that drops from the bottom of the Russell 1000 to the top of the Russell 2000 goes from a tiny index weight to a large one and gets net buying; the reverse move gets net selling. Membership follows market-cap rank on a known day, so movers can be guessed from point-in-time market cap.
- **Origin:** Chang, Hong & Liskovich 2015 (checked)
- **Type · horizon:** event-driven · weeks
- **Inputs:** `events_russell.parquet`: `rank_day`, `preliminary`, `effective`; point-in-time market cap on each rank day (summed over a company's share classes). **There is no membership list; this is an approximation.**
- **Construction:** On each `rank_day` R, rank companies by market cap among all US common stocks in the price data (not only members). Predicted member of the Russell 1000 this year = rank <= 1,000. Use last year's predicted membership as the starting state. Banding (in force since 2007): a company changes index only if its rank is beyond the line by more than 150 places (down-mover: last year in, this year rank > 1,150; up-mover: last year out, rank < 850). Score: down-movers +1, up-movers -1, on sessions R+1 to `effective` - 1.
- **Variants:** start at the session after `preliminary` (lists public) instead of R+1; band 100, 150, 250; weight by market cap / 21-session dollar volume; add new entrants at the bottom (rank moving inside 3,000) as +1 where they are universe members.
- **Predictions:** positive. Stronger for less liquid names. Doubt it if the predicted lists are poor: compare a recent year's predictions with the published lists (a one-off manual check) before trusting it. Dates for 2017-2021 are marked unverified.
- **Closest known factor / old idea:** `dx_index_share_rebal` (0.46, quarterly share-count changes). Russell reconstitution was not in the old library.
- **Priority:** B.

#### FL88 · `russell_post_reversal` — after the reconstitution
- **Thesis:** The buying and selling in FL87 is forced and bunched at one close. Prices that were pushed should drift back in July.
- **Origin:** adapted from Madhavan 2003 (from memory)
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** as FL87.
- **Construction:** Score: down-movers -1, up-movers +1, on sessions `effective` to `effective` + 21.
- **Variants:** H = 10, 21, 42; only movers whose return over R+1 to `effective` had the sign FL87 predicts.
- **Predictions:** positive. Doubt it if FL87 shows no pre-drift (nothing to reverse).
- **Closest known factor / old idea:** short-term reversal after a flow event.
- **Priority:** B.

## I. Dividends and splits

Regular dividends and their timing are defined in the conventions. Declaration dates exist from about 2013, so declaration-timed theses run on 2013-2023 (2014-2023 when they need the prior year's declaration date).

#### FL89 · `div_change_declared` — the size of a dividend change, on the declaration
- **Thesis:** Boards change the regular dividend only when they expect the new level to last, so a change carries their view of future earnings, and prices adjust to it slowly.
- **Origin:** Michaely, Thaler & Womack 1995; Benartzi, Michaely & Thaler 1997 (from memory)
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** regular-dividend series with declaration dates; `known` = session after `declaration_date`.
- **Construction:** g = regular amount / previous regular amount - 1. Initiation (no dividend in the prior 756 sessions): g = +0.5. Surprise = g - median of the firm's g on its raise declarations in the prior 5 years (0 if none). Weight = clip(surprise, -0.5, 0.5), doubled when g < 0. Score = sum weight x box(e, 0, 63). Declarations with g = 0 and surprise = 0 give no event.
- **Variants:** raw g instead of the surprise; non-EA declarations only; cuts only; H = 21, 63, 126.
- **Predictions:** positive. Stronger for cuts and for non-EA declarations (not swamped by earnings). Doubt it if nothing remains after removing earnings days.
- **Closest known factor / old idea:** `dx_div_change_drift` (0.35, discrete initiations, large raises and cuts over 3-6 months). This is continuous, measured against the firm's own habit, and timed at the declaration.
- **Priority:** B.

#### FL90 · `off_cycle_raise` — a raise outside the usual quarter
- **Thesis:** Most firms raise once a year in the same quarter. A raise in a different quarter, or a second raise within a year, breaks routine: the board could not wait.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** regular-dividend series with declaration dates.
- **Construction:** Raise quarter = the calendar quarter in which the firm declared a raise in at least 2 of the prior 3 years. Event = a raise (g > 0) declared in another quarter, or a raise within 200 sessions of the previous raise, for firms with a raise quarter. Score = +sum box(e, 0, 63).
- **Variants:** H = 21, 63, 126; weight by g; firms with a raise quarter in 3 of 3 years.
- **Predictions:** positive. Doubt it if indistinguishable from on-cycle raises of the same size.
- **Closest known factor / old idea:** `dx_div_raise_miss` (0.18) is the mirror image (the raise that did not come).
- **Priority:** B.

#### FL91 · `declaration_delay` — the dividend declaration is late
- **Thesis:** Boards declare on a regular schedule. When the usual date passes with no declaration, the board is deliberating, and what boards deliberate about is cutting. Lateness is public the moment the date passes, before any cut is announced.
- **Origin:** new for dividends; by analogy with earnings-date delays (Bagnoli, Kross & Watts 2002; Johnson & So 2018; from memory)
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `declaration_date` history of regular dividends (2013 on).
- **Construction:** For payers with at least 6 dated declarations whose year-over-year date shifts have a standard deviation under 6 days: expected date E = the same quarter's declaration date last year + 364 days. From the first session after E + 7 calendar days with no new declaration known: score -1; after E + 30 days: -2 (probable omission). Reset to 0 when a declaration becomes known, or after 63 sessions.
- **Variants:** grace 5, 7, 14 days; E = previous declaration + the firm's median gap; early leg: +box(e, 0, 21) for a declaration at least 7 days before E; no regularity filter.
- **Predictions:** negative. First-stage check without returns: cuts and omissions should be far more common after a late declaration. Doubt it if the first stage is flat, or if delays come mostly from deal targets (exclude open target spells).
- **Closest known factor / old idea:** `dx_div_raise_miss` (0.18) waited for the missing raise; this acts on the missing declaration itself.
- **Priority:** A. New, a clean no-look-ahead trigger, about 1,100 payers, and a testable first stage.

#### FL92 · `special_dividend_window` — large one-off dividends
- **Thesis:** A large special dividend shows excess cash and draws buyers who want the payout. The stock is supported into the ex-date and loses that support after it.
- **Origin:** adapted from DeAngelo, DeAngelo & Skinner 2000 (from memory)
- **Type · horizon:** event-driven · weeks
- **Inputs:** bar `dividend`, declaration and ex-dates; own rule for "special" (not the vendor label).
- **Construction:** Special = a dividend that is not regular (conventions) and whose amount / close on the declaration day is at least 2%. Score = +1 on sessions t0 to ex-2; -box(ex, 0, 10).
- **Variants:** yield threshold 1%, 2%, 5%; pre-ex leg only; post-ex leg only.
- **Predictions:** positive before, negative after. Doubt it if special dividends ahead of deals or spin-offs (return of capital) dominate; exclude open deal spells.
- **Closest known factor / old idea:** `div_month` (-0.26), `dx_short_exdiv_cover` (-0.18).
- **Priority:** C.

#### FL93 · `declaration_to_ex_carry` — the plain run-up to the ex-date
- **Thesis:** Dividend-seeking investors buy before the ex-date and sell after, with no news involved.
- **Origin:** Hartzmark & Solomon 2013 (checked: abnormal returns before the ex-day and reversal after, larger where demand for dividends is higher)
- **Type · horizon:** event-driven · weeks
- **Inputs:** regular dividends with ex-date, declaration `known`, amount; close.
- **Construction:** y = amount / close on t0, capped at 5%. k = 5. Score = +y on sessions max(t0, ex-k-1) to ex-2; -y on sessions ex to ex+k-1.
- **Variants:** k = 3, 5, 10; top third of payers by y only; ranks 1,001-2,000 only; pre-leg only.
- **Predictions:** positive. Stronger for high yields. Doubt it: the old relatives were negative.
- **Closest known factor / old idea:** `dx_short_exdiv_cover` (-0.18) multiplied the same legs by short-volume pressure; `div_month` (-0.26) was monthly and predicted. This is the unconditioned daily version, mainly so the library has the baseline.
- **Priority:** C.

#### FL94 · `ex_day_capture` — holding through the ex-day
- **Thesis:** On the ex-day prices fall by less than the dividend, because the marginal holder is taxed on it. A total-return holder earns the difference.
- **Origin:** Elton & Gruber 1970 (from memory)
- **Type · horizon:** event-driven · days
- **Inputs:** ex-dates and amounts; declaration `known`; for the predicted variant, last year's ex-dates only.
- **Construction:** Score = +y (as FL93) on session ex-1, for dividends known by then.
- **Variants:** predicted ex-date = last year's same-quarter ex-date + 364 days, rolled to a session, for regular payers (this allows 2012 and needs no declaration); y threshold 0.5%, 1%; monthly payers separately.
- **Predictions:** positive, small. Doubt it if costs are the whole story (report gross and turnover as usual; it is a one-day hold).
- **Closest known factor / old idea:** `dx_div_paydate_drip` (0.59) is the pay-date cousin.
- **Priority:** C.

#### FL95 · `div_streak_threshold` — years of consecutive raises
- **Thesis:** A long run of yearly raises marks a durable business, and rule-based dividend-growth indices add a stock when its run reaches a fixed length, which brings predictable buying.
- **Origin:** new (the index-threshold part); quality part is standard
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** regular-dividend series, summed by calendar year, known at each ex-date (or declaration).
- **Construction:** streak = number of consecutive completed calendar years in which the sum of regular dividends rose. (a) Quality: score = z(min(streak, 25)) among payers, 0 for non-payers. (b) Threshold: +box(d, 0, 252) where d is the first session of the year after the streak reaches 10.
- **Variants:** threshold 5, 10, 25; (a) only; (b) only.
- **Predictions:** positive. Doubt it for (b) unless the dividend history is long and clean enough to count ten years in 2012 (ticker reuse makes long histories risky); (a) will load on low volatility and profitability.
- **Closest known factor / old idea:** quality, low volatility.
- **Priority:** C.

#### FL96 · `div_cadence_change` — paying more or less often
- **Thesis:** Moving from yearly to quarterly payments, or adding payments, is a commitment to steadier payouts; dropping payments is a retreat that can hide a cut.
- **Origin:** new
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** ex-dates of all cash dividends of a security (own count, not the vendor's `frequency`).
- **Construction:** f_prev = number of regular payments in sessions t-504 to t-253; f_now = number in t-252 to t. Event on the day f_now first differs from f_prev by at least 1 payment and the yearly total amount has not fallen (for an increase) or has not risen (for a decrease). Score = sign(f_now - f_prev) x box(e, 0, 126).
- **Variants:** increases only; H = 63, 126, 252.
- **Predictions:** positive for increases. Doubt it: few events.
- **Closest known factor / old idea:** `dx_div_change_drift`.
- **Priority:** C.

---

## Conditioners

Variables not expected to predict returns alone, but to change how well other signals work. Same conventions as above. No sign prediction; "Affects" says which signals each should strengthen or weaken.

#### FLC1 · `pending_target_flag` — the stock is pinned to a deal price
- **Thesis:** Once a firm agreed to be bought, its price follows the offer, not its fundamentals or its recent path.
- **Origin:** new as a conditioner (old `dx_rev_pending_mask`, 1.64, used pending events of several kinds)
- **Inputs:** target spells (conventions).
- **Construction:** 1 while a target spell is open, else 0. Second column: spell age in sessions.
- **Variants:** tender-offer spells only; cash deals only where `merger_terms` covers them.
- **Affects:** switches off reversal, momentum, value and fundamental signals for the stock (they see a jump and a flat line and misread both). Strengthens nothing; it is a mask.
- **Priority:** A.

#### FLC2 · `acquirer_pending_flag` — an acquirer in an open stock deal
- **Thesis:** The acquirer's price is under arbitrage shorting and moves with the target's.
- **Origin:** new
- **Inputs:** acquirer spells flagged as stock deals.
- **Construction:** 1 while the spell is open.
- **Variants:** all acquirer spells.
- **Affects:** weakens short-term reversal and short-interest signals (the shorts are hedges, not views); strengthens nothing.
- **Priority:** B.

#### FLC3 · `days_since_substantive_filing` — how stale the public record is
- **Thesis:** With no recent filing, a price move is less likely to be information.
- **Origin:** new
- **Inputs:** `known` of substantive filings (FL29's definition).
- **Construction:** Sessions since the CIK's last substantive filing, capped at 63, divided by the firm's own median gap over the prior 504 sessions.
- **Variants:** 8-Ks only; raw sessions.
- **Affects:** strengthens short-term reversal when high; strengthens drift and news-momentum signals when low.
- **Priority:** A.

#### FLC4 · `filing_news_intensity` — how much the firm is filing right now
- **Thesis:** A burst of non-routine filings marks a period when the firm's value is being re-examined.
- **Origin:** new
- **Inputs:** non-EA 8-Ks with a mandatory item; all `events.parquet` types except `stake_13g`.
- **Construction:** Number of distinct such filings in the trailing 21 sessions, minus the firm's mean 21-session count over the prior 504 sessions.
- **Variants:** 63 sessions; number of distinct event types instead of filings.
- **Affects:** strengthens momentum and drift; weakens reversal and slow value or quality signals (the fundamentals they rely on are changing).
- **Priority:** B.

#### FLC5 · `last_filing_attention` — when the latest news arrived
- **Thesis:** News that arrived when few were watching is priced more slowly.
- **Origin:** DellaVigna & Pollet 2009 (from memory); Segal & Segal 2016 (checked) for the timing facts
- **Inputs:** `accepted` of the latest substantive filing; FL47's daily count B(t).
- **Construction:** Two columns for the latest substantive filing in the past 10 sessions: L (FL22's low-attention flag) and b (FL47's busy-day percentile). Missing if no such filing.
- **Variants:** latest earnings 8-K only.
- **Affects:** strengthens post-event drift signals of every kind (earnings, guidance, deals); weakens reversal.
- **Priority:** B.

#### FLC6 · `acceptance_hour_bucket` — before the open, in the session, after the close
- **Thesis:** A filing before the open gets a full session of trading before our 15:30 signal; one after the close gets an overnight and most of a session; one in the session may be only minutes old.
- **Origin:** new (data-specific)
- **Inputs:** `accepted` in New York time.
- **Construction:** For the latest substantive filing known today: category {pre-open, 09:30-12:00, 12:00-15:30, prior day after 15:30}; plus minutes between acceptance and 15:30 on t0.
- **Variants:** none.
- **Affects:** tells any event signal how much of the reaction is already in the price at entry; short-horizon event signals should be stronger for the freshest filings.
- **Priority:** B.

#### FLC7 · `listing_age` — how long the stock has traded
- **Thesis:** Young listings have short histories, concentrated holders and pending supply.
- **Origin:** standard
- **Inputs:** `events_ipos.parquet` `first_date`, `kind`.
- **Construction:** min(sessions since `first_date`, 1,260)/1,260; plus `kind` as a category (ipo, spinoff, registered_other, other, seasoned).
- **Variants:** flag for age < 252.
- **Affects:** weakens signals needing long lookbacks (12-month momentum, multi-year fundamentals, own-baseline event signals); strengthens issuance and supply signals.
- **Priority:** B.

#### FLC8 · `lockup_window_flag` — close to a lock-up expiry
- **Thesis:** Around the expiry, supply dominates the price.
- **Origin:** Field & Hanka 2001 (checked)
- **Inputs:** `lockup_expiry`.
- **Construction:** 1 on sessions X-21 to X+21, with the signed distance to X as a second column.
- **Variants:** parsed dates only.
- **Affects:** weakens momentum longs and reversal longs on recent IPOs; strengthens short-side signals.
- **Priority:** C.

#### FLC9 · `open_shelf_flag` — the firm can issue at any time
- **Thesis:** A firm with an effective, unused shelf can sell stock into any rally.
- **Origin:** new
- **Inputs:** `shelf_registration`, `offering`.
- **Construction:** FL49's Open flag; second column: 1 if any shelf (automatic included) was filed in the prior 1,095 days.
- **Variants:** non-automatic only.
- **Affects:** weakens momentum longs and positive-news drift (rallies get sold into); strengthens overvaluation and issuance signals.
- **Priority:** B.

#### FLC10 · `dividend_state` — payer status and the place in the dividend cycle
- **Thesis:** Payers attract different holders, and shorting is costlier near an ex-date.
- **Origin:** standard
- **Inputs:** regular-dividend series; predicted next ex-date (last year's + 364 days).
- **Construction:** Columns: payer flag (a regular dividend in the prior 400 days); trailing 12-month yield; sessions to the predicted next ex-date.
- **Variants:** streak length (FL95).
- **Affects:** weakens short-side signals in the 5 sessions before an ex-date; payer status strengthens quality and low-volatility signals and weakens distress signals.
- **Priority:** B.

#### FLC11 · `index_event_window` — forced index trading is near
- **Thesis:** In the days around an index change, flows move prices regardless of signals.
- **Origin:** standard
- **Inputs:** `events_sp500.parquet` (`known`, `last_before`); `events_russell.parquet` (`rank_day`, `effective`).
- **Construction:** S&P: 1 from `known` to `last_before` + 5 for the affected security. Russell: for all securities, 1 from `rank_day` to `effective` + 10, times FL87's distance to the line (closer = larger).
- **Variants:** S&P only.
- **Affects:** weakens every signal inside the window; strengthens short-term reversal just after it.
- **Priority:** C.

#### FLC12 · `market_event_heat` — how busy the new-issue and deal markets are
- **Thesis:** Waves of IPOs, offerings and deals mark optimistic markets; waves of late filings and warnings mark stress.
- **Origin:** Baker & Wurgler 2006 use IPO counts in their sentiment index (from memory)
- **Inputs:** `ipo`, `offering`, start of target spells, FL73's warning events, all by `known`.
- **Construction:** Four market-wide daily series: counts in the trailing 63 sessions of IPOs, collapsed offerings, new target spells and warning events, each divided by the number of members and expressed as a percentile of its own trailing 5 years. The same value for every stock; industry versions use the 2-digit SIC.
- **Variants:** 126 sessions; industry level only.
- **Affects:** high issuance heat strengthens issuance, overvaluation and IPO-age signals; high warning heat strengthens distress and quality signals and weakens reversal.
- **Priority:** B.

#### FLC13 · `disclosure_regularity` — a steady or an erratic discloser
- **Thesis:** For a firm that discloses on a steady rhythm, a departure from it is informative; for an erratic one it is not.
- **Origin:** new
- **Inputs:** `known` of voluntary 8-Ks (FL31's definition).
- **Construction:** Coefficient of variation of the gaps between voluntary filings over the prior 504 sessions (at least 6 filings); plus the yearly count.
- **Variants:** earnings 8-K dates instead.
- **Affects:** low variation strengthens FL31, FL33 and other own-baseline signals; a high count marks a rich information environment, which weakens drift signals.
- **Priority:** C.

#### FLC14 · `warning_breadth_level` — how many kinds of warning are alive
- **Thesis:** A firm with several live warnings is in an uncertain state where news is read differently.
- **Origin:** new
- **Inputs:** FL73's events.
- **Construction:** Number of distinct warning types with an event in the trailing 252 sessions (0 to about 6).
- **Variants:** FL73's weighted score, unsigned.
- **Affects:** strengthens bad-news drift and weakens reversal longs (falling knives); weakens value signals (cheap for a reason).
- **Priority:** B.

#### FLC15 · `contest_flag` — an activist or a proxy fight is active
- **Thesis:** In a contest, returns depend on the campaign, not the factor exposures.
- **Origin:** new
- **Inputs:** `proxy_fight`, `8k_5.08`, FL72's contest spells.
- **Construction:** 1 while a contest spell is open and for 63 sessions after.
- **Variants:** add 126 sessions after any `stake_13d` on the security (the event only; stake details belong to the institutional cluster).
- **Affects:** weakens reversal and short-side quality signals; strengthens value signals (the activist is forcing the gap to close).
- **Priority:** C.

#### FLC16 · `earnings_bundle_flag` — the earnings release came with other items
- **Thesis:** An earnings day with extra items is two pieces of news at once.
- **Origin:** new
- **Inputs:** `items` of 2.02 8-Ks and same-session 8-Ks (FL45).
- **Construction:** For the latest earnings announcement: number of items other than 2.02, 7.01 and 9.01 in the day's 8-Ks; plus a flag for FL45's bad-capable set.
- **Variants:** flag for 8.01 present (often a buyback or dividend announcement).
- **Affects:** changes post-earnings drift: the surprise is a noisier summary of the day when the flag is set, so surprise-based drift should be weaker and reaction-based drift stronger.
- **Priority:** B.

---

## Cross-source ideas

Ideas that need data outside this card. One or two lines each, for the cross-source agent.

1. **Who left (5.02) + insider trades.** A standalone 5.02 (FL1) where officers sold in the prior 90 days, or where a Form 4 filer stops filing afterwards (which identifies the person and the role). *Insider cluster.*
2. **Open shelf x cash runway x short interest.** FL49 sharpened by quarters of cash left and by rising short interest ahead of the deal. *Financial statements, short selling.*
3. **Offering day x borrow.** Whether the weak returns after convertibles and offerings (FL19, FL52) are stronger where shorting is costly. *Short selling.*
4. **Event contagion through real links.** Impairments (2.06), restatements (4.02), restructurings (2.05) and takeover bids spreading to text-similar peers, customers and suppliers. Not possible here: with industry neutralisation, a 2-digit SIC peer signal is removed. *Company-links cluster.*
5. **Announcement dates from news.** Split announcements, deal announcements earlier than the first filing, spin-off parents, special-dividend reasons. *News cluster.*
6. **Lock-up expiry x who holds.** FL78 by venture backing and insider ownership, from Form 3/4 and 13F. *Insider and institutional clusters.*
7. **S&P 500 slot openings.** When a member becomes a deal target (target spell), a slot will open at completion; candidates ranked by size and eligibility. Needs a membership list and profitability. *Index membership data, financial statements.*
8. **Russell movers x passive ownership.** FL87 scaled by the passive share of each stock and by float. *Institutional cluster.*
9. **Earnings surprise x bundled items.** FL45 and FLC16 with the real surprise; dividend declarations (FL89-FL91) on earnings days against the surprise. *Earnings cluster.*
10. **Merger spread x implied volatility.** FL65 against the option market's view of break risk. *Options data, if any.*
11. **Form 144 x Form 4** (2023 on): a notice of intended sale precedes the sale by days. *Insider cluster.*
12. **Proxy fight x stake.** FL71 by the dissident's stake size, track record and the time since its 13D. *Institutional cluster.*
13. **Late filing x accruals and auditor.** FL34 and FL36 by accrual quality and auditor size. *Financial statements.*
14. **Day-0 reaction to 15:30.** Every `z0` signal here waits a day. With intraday prices the reaction of filings accepted before 15:30 can be measured the same day. *Price cluster (intraday).*
15. **Attention x coverage.** FL22, FL28 and FL47 by analyst coverage and news volume. *Earnings/estimates, news.*
16. **Pay-date reinvestment by holder type.** Dividends paid to funds that reinvest across their whole portfolio on the pay date (aggregate pay-date flow, not own-stock DRIP). *Institutional cluster.*

## For another agent

- **FL-T (filing text):** the reason given on NT 10-K/10-Q cover pages (text on disk, about 550); the 8-K body for 5.02 (who left, "to pursue other interests" against a named successor), 4.01 (disagreements with the auditor), 1.01/1.02 (what kind of agreement), 3.01 (which listing rule), 8.01 (buyback authorisations); 424B cover pages (amount, security type, at-the-market against marketed deal); the stated reason in 10-K/A and 10-Q/A explanatory notes.
- **Institutional holdings:** 13D filings as the first step of FL7, FL14, FL71 and FL72; 13D amendments during a contest or deal spell; passive ownership for FL85-FL88.
- **Earnings:** 2.02 8-Ks filed well away from the firm's usual announcement date (pre-announcements); the release-to-report gap (FL36) combined with the surprise; annual-meeting run-up (FL15) against the earnings calendar.
- **Insider:** Form 144 from 2023; insider sales after lock-up expiry (FL78-FL79) and after the IPO anniversary (FL60).
- **Company links:** peers and partners of firms with FL73 warnings, of deal targets and of failed deals (FL70).

## Open questions and data we lack

**Unclear or possibly wrong in the card and brief**
1. **Spin-off parents.** The card lists "spin-off parents against spin-offs" (brief) but no field links a spin-off to its parent. FL83 falls back on a weak heuristic. A parent CIK per spin-off (from the Form 10 text or the parent's 8-K) would fix it.
2. **`report` on 8-Ks.** FL24, FL25 and FL30 rely on `report` being the event date for every item. Is that true for multi-item 8-Ks (the card says "earliest event") and for 5.07? A check of late filings by item is needed first.
3. **EFFECT forms.** The card lists EFFECT among the forms held but not from which year it is complete (FL51).
4. **De-SPACs and SPACs.** It is not stated whether SPAC shells count as common stocks in the universe before their merger, or how `events_ipos.kind` treats a SPAC's own IPO against its later merger. FL82 uses item 5.06 to avoid the question.
5. **Dividend history depth.** How far back the matched dividend series goes for members (FL95 needs ten or more years; own-baseline dividend rules need at least three).
6. **Universe entry of new listings.** How many sessions after `first_date` a typical IPO becomes a member (the trailing dollar-volume window). This decides how much of FL78 and FL80 is testable.
7. **CORRESP/UPLOAD public dates.** As the card says, unverified. FL44's 252-session lag is a guess.
8. **Split records.** Whether `raw/splits.parquet` `execution_date` always equals the bar date carrying the `split_factor` (FL76, FL77).

**Data that would make this cluster more useful**
1. **8-K exhibit types per filing** (from the EDGAR index, no text needed). EX-99 says a press release was attached; EX-10 a contract; EX-16 the old auditor's letter; **EX-17 a director's resignation letter, filed only when the director left over a disagreement**. This alone would sharpen FL1, FL8, FL11 and FL18 more than any other cheap addition.
2. **Who and what in item 5.02:** role (CEO, CFO, director), departure against appointment. Deferred language-model scores would supply it.
3. **Offering terms:** amount raised, security type (common, convertible, debt), at-the-market against marketed, discount. The 424B cover pages on disk hold most of it. Needed to scale FL19, FL49, FL52, FL53 by size.
4. **Merger terms for all years and all 2,000 names** (the table stops in 2021 and covers the old top 1,000), with a deal identifier linking target and acquirer and an outcome field (completed, terminated, date).
5. **Index membership lists:** S&P 500 constituents by day, S&P 400/600 changes, Russell 1000/2000 members each June.
6. **Split and special-dividend announcement dates.**
7. **Filer status** (large accelerated, accelerated, other) from the 10-K cover page, for exact deadlines (FL38).
8. **Annual meeting date** from the DEF 14A (FL15, FL42), and the list of proposals (FL40).
9. **Lock-up details:** shares locked up against float, staged releases, venture backing.
10. **Buyback authorisations and their size** (8.01 text), the missing half of "returning capital".
11. **Point-in-time labels for dividends** (special, frequency) in place of the 2026 snapshot.
12. **The 15:30 price on the `known` day**, to measure reactions without waiting a session.

---

## Appendix: first-pass ideas merged or removed (46)

**Merged into a surviving thesis as a variant (24)**

| First-pass idea | Now in |
|---|---|
| Silence since the last voluntary 8-K | FL31 variant (c) |
| Mandatory against voluntary item mix | FL31 variant (d) |
| Friday-only filing flag | FL22 variant |
| Pre-holiday filings | FL22 definition of L |
| Late-night acceptance (after 17:30) on its own | FL22, FL23 |
| 5.08 shareholder nominations as an event | FL71 onset |
| 5.05 ethics waivers, 5.04 plan blackouts | FL73 components |
| Tender-offer targets against merger targets | FL64 variant (a) |
| Termination-fee size as commitment | FL65 variant (a) |
| Reverse termination fee | FL65 (same construction, acquirer side; too thin alone) |
| Intensity of Rule 425 communications | FL68 variant |
| S-1 filed by an already listed firm | FL48 weight |
| Unused shelf ageing | FL49 (the Open flag expires at 252 sessions) |
| At-the-market issuance streams | FL52 collapse rule |
| Dividend initiations | FL89 |
| Dividend omissions | FL91 (-2 after 30 days) |
| Recovery after a dividend cut | FL89 variant (cuts only) |
| Small stock dividends | FL77 |
| IPO registration-to-pricing speed | FL80 variant (c) |
| Hot-market IPO cohorts | FL80 variant (b), FLC12 |
| Direct listings and uplistings | FL82 variant |
| NT 10-Q against NT 10-K | FL34 weights |
| Auditor change after a late filing | FL8 weight, FL18 |
| Second restructuring within a year | FL3 variant (d) |

**Removed (22)**

| First-pass idea | Reason |
|---|---|
| Item 1.03 bankruptcy filings | About 2 a year; the stock leaves the universe |
| Item 5.01 change in control | Marks a deal's completion; no holding period left |
| Items 1.04 (mine safety) and 1.05 (cybersecurity) | No story for the first; the second starts 18 Dec 2023 |
| IPO quiet-period expiry (day 25) | The stock is not yet a universe member |
| First-day and first-month IPO returns | Same |
| Confidential-treatment orders (CT ORDER) | Exact repeat of `dx_redaction_ct_order`, no new mechanism |
| Reporting lag change from the period end | Exact repeat of `dx_filing_lag_chg` |
| Pay-date reinvestment | Exact repeat of `dx_div_paydate_drip` |
| Predicted dividend month | Exact repeat of `div_month` |
| Rebound after an offering sized by the day-0 fall | Exact repeat of `dx_secondary_supply_recovery` |
| Post-effective reversal of S&P additions | Exact repeat of part of `dx_sp500_event_path` |
| All-item 8-K count level | Exact repeat of `dx_eightk_intensity` |
| Industry merger waves by 2-digit SIC | Removed by industry neutralisation; moved to cross-source 4 |
| Peer contagion of restatements and impairments by SIC | Same |
| S&P 500 slot openings from pending targets | Needs a membership list; cross-source 7 |
| Form 144 sale notices | One year of data (2023) |
| 13D and 13G filings as events | Institutional-holdings cluster |
| Off-schedule earnings 8-Ks (pre-announcements) | Earnings cluster |
| 11-K, SD and ARS filing timing | No defensible story |
| Comment letters used at their `filed` date | Look-ahead; only the lagged FL44 kept |
| Trades timed on S&P `trade_day` | Hindsight field |
| Forward-split announcement drift | No announcement date in the data |
