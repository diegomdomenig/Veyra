# Cluster brief: SEC filings, corporate events and filing text

*Filings are a large source with two different halves: **events** (what a company filed, when, and which 8-K items it reported) and **text** (what its 10-K, 10-Q and earnings releases say). One agent covering both would drift toward the obvious event ideas, so the cluster is split across **two ideation agents**. They share the data card and this brief; each takes one focus and writes its own file. Read the shared instructions and the data card first.*

| Agent | Focus | Card sections | Output file | ID prefix |
|---|---|---|---|---|
| FL-E | Events and calendar: 8-K items, offerings, M&A, contests, distress, IPOs and lock-ups, index changes, dividends and splits, filing timing | 1-5, 7 | `docs/alpha_research/ideas/filings_events.md` | `FL` |
| FL-T | Filing text: sections, tone, length and change of 10-Ks, 10-Qs and earnings releases | 6 (and 1 for timing) | `docs/alpha_research/ideas/filings_text.md` | `FT` |

Stay in your focus. If an idea clearly belongs to the other agent, list it briefly at the end under **"For the other filings agent"** instead of developing it. Ideas that combine an event with the text around it go to FL-T if the text carries the signal.

**Not in this cluster:**
- 13D/13G stakes: the institutional-holdings cluster.
- Insider Forms 3, 4 and 5: the insider cluster. Form 144 is listed here but is only usable in 2023.
- Earnings dates and surprises: the earnings cluster. Earnings-release *text* is in FL-T.
- Major customers and text similarity *between* companies: the company-links cluster.
- Language-model features of filings and 8-Ks are **not available this round**.

## What this data is good for

Filings are the legal record of what a company did and said, each stamped with an exact acceptance time. That gives two things prices and news don't:

- **Clean event timing.** Most filings land after the close (about 60% of 8-Ks), so the first tradeable moment is well defined. The gap between the event (`report`) and the filing is itself measurable.
- **Firm behaviour you can count.** How often a firm files, which items, whether it raises money, who it fights, and how its words change from one filing to the next.

Expect:
- **fast ideas** (days to weeks) around the filing moment;
- **slow ideas** (one to twelve months) from accumulated behaviour, such as a history of financings, governance trouble or drifting language.

## Questions to start from, per focus

These are starting points, not a checklist. Go well beyond them.

**FL-E: events and calendar**

*What an 8-K item says before anyone explains it*
- Which items predict returns on their own, and in which direction: departures (5.02), new debt (2.03), restructuring (2.05), impairments (2.06), delisting notices (3.01), rights changes (3.03), auditor changes (4.01), non-reliance (4.02), triggering events (2.04)?
- Do combinations matter? A 5.02 filed together with 2.05, or a 1.01 with 2.03, may mean something different from each alone.
- Does the time of acceptance (before the open, intraday, after the close, Friday evening, before a holiday) change the reaction or the drift? Bad news may be filed when attention is low.
- What does a late 8-K (filed well after its `report` date) say? What does an amendment (8-K/A) say?

*Disclosure habits*
- How often a firm files voluntary items (7.01 Regulation FD, 8.01 other events), against its own history. Is more disclosure good (transparency) or a sign of something to manage? What does a firm going quiet mean?
- Reporting lag: 10-K and 10-Q filed earlier or later than the firm's own habit, NT late-filing notices, 10-K/A and 10-Q/A.
- Filing-season crowding: firms that file on the busiest days of the deadline may get less attention.

*Raising and returning capital*
- The financing chain: shelf registration (S-3) → takedown (424B5) → resale by holders (424B7); unregistered equity sales (3.02); new debt (2.03). Which links predict returns, and over what horizon? The issuance anomaly is well known; what does exact timing add?
- Shelf capacity as an option to issue: firms with a fresh shelf and a recent price run-up.
- Self-tenders (SC TO-I) and going-private transactions (SC 13E3).

*Mergers and contests*
- Targets and acquirers through the deal: 425 communications, S-4, merger proxies, tender offers (SC TO-T, SC 14D9). Paying in stock against paying in cash. How does the acquirer's stock behave between announcement and close?
- Merger arbitrage from `merger_terms`: the spread to `price_per_share`, termination fees, expected close. Small sample: mark these *short history*.
- Peers of targets: does a deal re-rate rivals? Industry from the price card is allowed for this.
- Proxy fights (DFAN14A and others), shareholder nominations (5.08) and vote-result filings (5.07): what happens before and after a contest?

*Distress and exit*
- Delisting notices, Form 25 and Form 15, debt acceleration, impairments, restructurings, bankruptcy filings (rare). Is there a slow drift before or after?
- A running count of warning events per firm, as a distress score.

*New listings*
- IPOs and spin-offs: how a listing's origin shapes its second and later years. There is no field linking a spin-off to its parent.
- **A new listing enters the universe only after about a year** (240 bars in the last 252 sessions). Its first year, and its lock-up expiry, are never tradable on the stock itself; use them as history, as conditioners or for peers.

*Index events*
- S&P 500 additions and deletions from announcement (`known`) to effective date and after. The well-known effect has shrunk; what is left, and where (announcement day, run-up, reversal after the effective date)? A point-in-time membership estimate exists (card section 3).
- Russell reconstitution: the dates are known in advance. Membership is estimated from our own market-cap ranking on the rank day (decision 6; card section 3). What happens to stocks predicted to cross the 1000/2000 boundary, from rank day to effective date and after?

*Dividends and splits*
- The declaration-to-ex window, ex-day and pay-date effects, initiations, omissions, cuts, large raises, special dividends, and a missed regular raise. Declaration dates exist only from about 2013.
- Splits: only the execution day is known. Reverse splits as a distress marker?

**FL-T: filing text**

*How much the text changed*
- "Lazy prices": firms whose 10-K or 10-Q barely change tend to do better than those that change a lot. Which section carries it (risk factors, MD&A, business, legal), and how does it combine with tone?
- Direction of change, not just size: added risk factors (`d_headings`), longer sections (`dlog_words`), more uncertainty or litigation words.
- A 10-Q is compared with the previous quarter in the features table. Is the same quarter a year ago a better baseline (it removes seasonal wording)? The sections table allows it.

*Tone and wording*
- Tone levels and changes in MD&A, risk factors and the earnings release. Negative, uncertainty, litigious, modal and constraining word shares.
- The gap between the earnings release and the 10-Q or 10-K that follows: is a release more upbeat than the filing written by the lawyers?
- Length and complexity as obfuscation: long, hard-to-read MD&A after a bad quarter.

*What the text is about*
- Word counts on topics: guidance and forward-looking language, non-GAAP terms, restructuring, liquidity and going-concern words, rates, currencies or commodities in market risk (7A). Choose word lists that would have made sense at the time (see pitfalls).
- Business-description drift: a firm changing what it says it does.
- Legal proceedings growing or shrinking.

*The earnings release itself*
- Length, the share of numbers against words, how many metrics it reports, and whether its structure breaks from the last release.
- Text features as a modifier of the earnings surprise. The surprise itself is in another cluster; put those combinations under "Cross-source ideas".

*Text as a conditioner*
- Stable, boilerplate text as a low-information environment.
- High uncertainty wording as a reason to expect stronger drift or reversal in other signals.

## Pitfalls specific to this data

- **Time of day.** Scores are computed at 15:30 and filled at the close ([decision 1](../decisions.md)). Most filings are accepted after 15:30 and are usable only at the next session. Use `known`, never `filed`.
- **Earnings day overlaps everything.** Many 7.01 and 8.01 items, and the earnings release, come on the earnings day. Say how a thesis separates its effect from the earnings surprise.
- **Rows are not filings.** One 8-K with three items gives three rows. Count `accn` when measuring frequency.
- **Heuristic roles.** `role`, `side` and the merger-proxy side are inferred. Say how a thesis tolerates errors.
- **Item 5.02 does not say who left.** Without 8-K text (not available this round) you cannot tell a CEO from a director.
- **Form 144** is usable only in 2023. **Merger terms** cover 2012-2019 well and stop in 2021.
- **S&P `trade_day` uses hindsight** (picked by volume), and so does the calendar's `sp_change` flag. Time trades from `known` and `last_before`. The S&P change table is usable from 2007. Russell membership is our own estimate, valid only near the 1000/2000 boundary.
- **8-K `report` is the earliest event of the filing**, as typed by the filer; in the text tables an 8-K's `period` is that event date, not a fiscal quarter.
- **Dividends:** before 2013, most dividends are known only at the ex-date. Vendor labels such as "special" are a 2026 snapshot.
- **Text coverage in ranks 1,001-2,000 is thin and biased** (about 42% have a parsed 10-K, and only names once in the old top 1,000 were fetched). No text alpha is tested until the SEC extension covers every company ever in the top 2,000 ([decision 3](../decisions.md)). Say which half a text thesis needs.
- **Earnings-release text:** only the first EX-99 of each 8-K is parsed (usually the release, not always), and section text has no table or emphasis markers.
- **Hindsight in word lists.** Don't pick topics because they became important later (for example, themes that took off after 2023). The Loughran-McDonald lists themselves include some words added after the filing.
- **Missing sections.** Item 3 and 10-Q risk factors are often cross-references or one line. "Not found" is a parsing outcome, not news.
- **Acquired firms leave.** Targets stop trading at the close of a deal; their final returns are in the bars, but holding periods end early.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map, not a target. Some strong ones also used other data, shown in the "Other data" column.

- **The strongest rows in the filings table are mostly not filings ideas.** Peer momentum and lead-lag over text-similarity, competitor and customer links (`rx_sim_txt_*`, `rx_comp_*`, `rx_supply_*`, about 0.5-2.3) belong to the company-links cluster. The masked-reversal ideas (`dx_rev_material_mask` 2.41, `dx_rev_pending_mask` 1.64) combined short-term reversal with news, language-model scores, links and pending events; filings were one input among several.
- **Best pure event ideas:** paying for acquisitions with shares (`dx_acquirer_stock_deal`, 1.08 best, 0.79 median), how often a firm files 8-Ks (`dx_eightk_intensity`, 1.06 / 0.77), a running count of warning filings (`dx_gov_distress_score`, 0.95 / 0.59, with language-model scores), financing events (`dx_fin_event_score`, 0.85 / 0.33) and restatements (`dx_restatement_shadow` 0.63; `dx_stealth_restatement` 0.83 with financial statements).
- **Weak or negative events:** reporting-lag changes (0.33), CFO exits (0.42), rivals of deal targets (0.14), the 10-K reaction (0.01), secondary offerings and sponsor sell-downs (−0.06, −0.14), self-tenders (−0.23), firms that stop guiding (−0.36), confidential-treatment redactions (−0.65) and convertible-hedge pressure (−0.98).
- **Text was fragile:** best variants reached 0.5-0.9 (risk-factor edits 0.87, MD&A tone change 0.68, unexplained MD&A change 0.62), but medians were near zero or negative (0.04 to 0.36, business-description shift −0.48). Legal-section growth, constraining language, upbeat releases and hiring language were negative. The language-model text ideas were near zero or negative.
- **Dividends and index events were weak:** the pay-date reinvestment effect was the best (0.59 / 0.56), dividend changes 0.35, the S&P 500 event path 0.06, the S&P eligibility queue −0.22, split announcements −0.65.

The old results cover the top 1,000 only. Ranks 1,001-2,000 are new to the library, and smaller firms usually get less attention, so event drifts may be stronger there.

### The 72 old ideas that used sec filings & text data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_rev_material_mask` | Reversal x materiality | Peer & link graphs, News, LLM scores | 1d | 2.41 | 2.38 | 6 |
| `rx_sim_txt_leadlag_xown` | Text-based (TNIC) peer momentum | Peer & link graphs | 1d | 2.29 | 2.29 | 1 |
| `rx_sim_txt_rev1_vs` | Text-based (TNIC) peer momentum | Peer & link graphs | 1d | 2.21 | 2.21 | 1 |
| `rx_supply_comptext_sprev1` | Text-based (TNIC) peer momentum | Peer & link graphs | 1d | 2.18 | 2.18 | 1 |
| `rx_comp_spread_1d` | Lead-lag and information propagation | Peer & link graphs | 1d | 1.97 | 1.97 | 1 |
| `dx_rev_material_mask_newsgraph` | Reversal x materiality | Peer & link graphs, News, LLM scores | 1d | 1.87 | 1.69 | 6 |
| `dx_rev_material_mask_fund` | Reversal x materiality | Peer & link graphs, Financial statements, News, LLM scores | 1d | 1.77 | 1.56 | 6 |
| `rx_comp_any_leadlag_1d` | Lead-lag and information propagation | Peer & link graphs | 1d | 1.73 | 1.73 | 1 |
| `dx_rev_pending_mask` | Reversal x pending event | Peer & link graphs, Earnings calendar & estimates, Insider trades | 1d | 1.64 | 1.48 | 6 |
| `rx_sim_txt_rev10_o3` | Text-based (TNIC) peer momentum | Peer & link graphs | 1w | 1.52 | 1.52 | 1 |
| `dx_rumor_fade` | takeover rumours that go nowhere | News, Daily prices & volume | 2w | 1.49 | 1.42 | 6 |
| `rx_comp_leadlag_1d` | Lead-lag and information propagation | Peer & link graphs | 1d | 1.44 | 1.44 | 1 |
| `rx_supply_cust_sprev1` | Customer/supplier momentum | Peer & link graphs | 1d | 1.42 | 1.42 | 1 |
| `rx_comp_bad_leadlag_1d` | Event-conditioned propagation | Peer & link graphs | 1d | 1.40 | 1.40 | 1 |
| `rx_supply_cocust_sprev1` | Customer/supplier momentum | Peer & link graphs | 1d | 1.40 | 1.40 | 1 |
| `rx_supply_sib_sprev1` | Customer/supplier momentum | Peer & link graphs | 1d | 1.40 | 1.40 | 1 |
| `rx_supply_prop1d_combo` | Customer/supplier momentum | Peer & link graphs | 1d | 1.39 | 1.39 | 1 |
| `rx_sim_txt_mom_combo_xown` | Text-based (TNIC) peer momentum | Peer & link graphs | 1-3m | 1.29 | 1.29 | 1 |
| `rx_sim_txt_mom_combo` | Text-based (TNIC) peer momentum | Peer & link graphs | 1-3m | 1.26 | 1.26 | 1 |
| `rx_supply_tp_1d` | Customer/supplier momentum | Peer & link graphs | 1d | 1.22 | 1.22 | 1 |
| `rx_comp_xsic_leadlag_1d` | Lead-lag and information propagation | Peer & link graphs | 1d | 1.21 | 1.21 | 1 |
| `rx_comp_any_mom_12_1` | Text-based (TNIC) peer momentum | Peer & link graphs | 1m | 1.13 | 1.13 | 1 |
| `rx_comp_sym_mom_12_1` | Text-based (TNIC) peer momentum | Peer & link graphs | 1m | 1.12 | 1.12 | 1 |
| `dx_acquirer_stock_deal` | paying with shares |  | 6m | 1.08 | 0.79 | 6 |
| `dx_eightk_intensity` | how often the firm files 8-Ks |  | 6m | 1.06 | 0.77 | 6 |
| `rx_comp_sym_mom_12_1_xown` | Text-based (TNIC) peer momentum | Peer & link graphs | 1m | 1.03 | 1.03 | 1 |
| `rx_sim_rd_mom12_1` | Technology-link momentum | Peer & link graphs | 1-3m | 1.01 | 1.01 | 1 |
| `rx_supply_custx_1d` | Customer/supplier momentum | Peer & link graphs | 1d | 1.01 | 1.01 | 1 |
| `dx_gov_distress_score` | a running count of warning filings | LLM scores | 3m | 0.95 | 0.59 | 6 |
| `rx_supply_cust_1d` | Customer/supplier momentum | Peer & link graphs | 1d | 0.94 | 0.94 | 1 |
| `rx_supply_sib_1d` | Customer/supplier momentum | Peer & link graphs | 1d | 0.93 | 0.93 | 1 |
| `rx_supply_part_1d` | Customer/supplier momentum | Peer & link graphs | 1d | 0.91 | 0.91 | 1 |
| `dx_insider_sell_cluster_redact` | discretionary selling by several officers + Redaction x short interest or insider selling | Insider trades | 2m | 0.90 | 0.64 | 6 |
| `rx_comp_mut_mom_6m` | Text-based (TNIC) peer momentum | Peer & link graphs | 1m | 0.88 | 0.88 | 1 |
| `dx_insider_sell_cluster_offer` | discretionary selling by several officers + Insider buys x buyback | Insider trades | 2m | 0.87 | 0.52 | 6 |
| `dx_rf_change` | risk-factor edits |  | 1-6m | 0.87 | 0.36 | 6 |
| `dx_fin_event_score` | financing events as they happen |  | 1-6m | 0.85 | 0.33 | 6 |
| `dx_jev_mat_reversal` | fade moves without material news, follow moves with it | News, LLM scores, Daily prices & volume | 1w | 0.84 | 0.25 | 6 |
| `dx_stealth_restatement` | prior-period numbers that change quietly | Financial statements | 6m | 0.83 | 0.38 | 6 |
| `rx_supply_part_mom63` | Customer/supplier momentum | Peer & link graphs | 1m | 0.76 | 0.76 | 1 |
| `rx_supply_part39_mom63` | Customer/supplier momentum | Peer & link graphs | 1m | 0.75 | 0.75 | 1 |
| `dx_ea_return_busy` | consensus surprise from the announcement + Drift x attention | Daily prices & volume, Earnings calendar & estimates | 1-3m | 0.72 | 0.69 | 6 |
| `dx_customer_conc_change` | losing or gaining a major customer |  | 3-6m | 0.71 | 0.41 | 6 |
| `ea_return` | SUE + revenue surprise + announcement return | Daily prices & volume | 1-3m | 0.70 | 0.70 | 1 |
| `dx_mda_tone_chg` | change in MD&A tone |  | 1-3m | 0.68 | 0.04 | 6 |
| `dx_restatement_shadow` | after a non-reliance notice or an amended report |  | 4m | 0.63 | 0.41 | 6 |
| `dx_unexplained_text_change` | MD&A change that events do not explain |  | 1-3m | 0.62 | 0.34 | 6 |
| `dx_competition_centrality` | being named as a competitor | Peer & link graphs | 3-12m | 0.61 | 0.58 | 6 |
| `dx_ea_concurrent_filing` | drift when the 10-K or 10-Q lands with the release | Earnings calendar & estimates | 1m | 0.61 | 0.31 | 6 |
| `rx_supply_supp_ewm10` | Customer/supplier momentum | Peer & link graphs | 2w | 0.53 | 0.53 | 1 |
| `rx_supply_part_ewm10` | Customer/supplier momentum | Peer & link graphs | 2w | 0.51 | 0.51 | 1 |
| `dx_biz_desc_shift` | the business description changes |  | 3-12m | 0.50 | −0.48 | 6 |
| `dx_pr_template_break` | the release stops looking like the last one |  | 1-3m | 0.50 | −0.25 | 6 |
| `dx_runway_offering_risk` | who has to raise equity next | Financial statements | 1-3m | 0.45 | 0.30 | 6 |
| `dx_cfo_exit_abrupt` | the CFO leaves without a story | LLM scores | 2m | 0.42 | 0.41 | 6 |
| `dx_filing_lag_chg` | reporting lag against the firm's own habit |  | 2m | 0.33 | 0.12 | 6 |
| `dx_llm_buyback_plan` | announcements, conditioned | LLM scores | 3-12m | 0.24 | 0.17 | 6 |
| `dx_llm_capex_plan` | stated investment plans | LLM scores | 3-12m | 0.14 | −0.03 | 6 |
| `dx_rival_deal_spillover` | rivals of acquisition targets | Peer & link graphs | 1-6m | 0.14 | 0.09 | 6 |
| `dx_tenk_filing_drift` | the reaction to the 10-K itself | Daily prices & volume | 2m | 0.01 | −0.13 | 6 |
| `dx_secondary_supply_recovery` | after a block of new supply | Daily prices & volume | 3-10d | −0.06 | −0.22 | 6 |
| `dx_emp_growth_text` | hiring from the 10-K |  | 6-12m | −0.13 | −0.32 | 6 |
| `dx_secondary_holder_sale` | sponsors selling down |  | 1-3m | −0.14 | −0.30 | 6 |
| `dx_issuer_tender_asr` | tenders and accelerated repurchases |  | 1-6m | −0.23 | −0.37 | 6 |
| `dx_legal_item3_growth` | legal proceedings section |  | 3-12m | −0.24 | −0.54 | 6 |
| `dx_llm_rf_specific` | what the new risk factor is about | LLM scores | 1-6m | −0.24 | −0.44 | 6 |
| `dx_llm_moving_targets` | metrics that disappear from the release | LLM scores | 1-3m | −0.26 | −0.45 | 6 |
| `dx_abtone_pr` | abnormally upbeat earnings releases | Earnings calendar & estimates | 1-3m | −0.28 | −0.36 | 6 |
| `dx_guidance_stop` | firms that stop guiding |  | 3-6m | −0.36 | −0.37 | 6 |
| `dx_constraining_lang` | covenant and obligation language |  | 3-12m | −0.43 | −0.50 | 6 |
| `dx_redaction_ct_order` | confidential treatment of contract terms |  | 6m | −0.65 | −0.82 | 6 |
| `dx_convert_hedge_pressure` | convertible issuance and the hedgers' short (crossover) |  | 1-2w | −0.98 | −1.07 | 6 |

### The 9 old ideas that used dividends & index events data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_div_paydate_drip` | dividend reinvestment on the pay date |  | 1w | 0.59 | 0.56 | 6 |
| `dx_index_share_rebal` | quarterly share-count rebalances | Institutional ownership, Financial statements | 1-3w | 0.46 | 0.32 | 6 |
| `dx_div_change_drift` | initiations, large raises and cuts |  | 3-6m | 0.35 | 0.33 | 6 |
| `dx_div_raise_miss` | the raise that did not come |  | 1-3m | 0.18 | 0.15 | 6 |
| `dx_sp500_event_path` | from announcement to effective date and after |  | 1-3m | 0.06 | 0.04 | 6 |
| `dx_short_exdiv_cover` | covering ahead of ex-dividend dates | Short selling | 1-2w | −0.18 | −0.61 | 6 |
| `dx_sp500_queue` | the eligibility queue for S&P 500 addition | Financial statements | 1-3m | −0.22 | −0.25 | 6 |
| `div_month` | Dividend month premium |  | 2w | −0.26 | −0.26 | 1 |
| `dx_split_announce_drift` | forward splits | News | 1m | −0.65 | −0.81 | 6 |
