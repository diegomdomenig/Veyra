# Daily alpha ideas (2026-12-13)

These are ideas only: nothing here has been built or tested. Two research agents each took half of the data and wrote one catalogue:

| file | area | ideas | conditioning ideas | other sections |
|---|---|---|---|---|
| [market_relations.md](market_relations.md) | prices, short selling, ownership, flows, seasonality, lead-lag, macro, daily signals from intraday data | 99 | 19 | 14-item data wish list, suggested screening order |
| [fundamental_alt.md](fundamental_alt.md) | earnings, analysts, news (Jev), filings text and behaviour, insiders, capital allocation, fundamentals, segments, alternative data | 130 | 25 | 23 LLM feature questions, data wish list, set-aside ideas |

Each idea records:
- the mechanism and who is on the other side;
- why the edge should persist;
- the exact local data and when it becomes known;
- a construction sketch;
- the horizon;
- overlap with the existing library;
- sources;
- a conviction score from 1 to 5.

**Citations.** Both agents ran out of web-search quota partway through, so many citations are marked as from memory ([m]/[M]) or conjectures ([c]/[C]). Check them before relying on a quoted effect size.

## Merged shortlist

This merges both top-25 lists. Ideas that appear in both are combined: `ea_seasonality` (EA4) with `ea_seasonal_quarter` (C6), and `geo_segment_mom` (SG1) with `foreign_ops_leadlag` (L2). Order is by conviction, then novelty against the library, then data readiness. The ranking is a starting point, not a test result.

| # | id | name | one line | data | horizon | conv. |
|---|---|---|---|---|---|---|
| 1 | IN1 | `insider_buy_drift` | Filtered open-market insider purchases drift for days to weeks after the Form 4 | insider trades | 3-40 d | 5 |
| 2 | FB1 | `filing_lag_chg` | Filing later than the firm's own habit signals trouble | filing timestamps | 1-3 m | 4 |
| 3 | EA13 | `nongaap_gap` | Recurring street-minus-GAAP exclusions predict lower cash flows and returns | Benzinga earnings + SEC EPS | 1-6 m | 4 |
| 4 | S2 | `svr_ex_retail` | Off-exchange short volume, net of the share that fills retail buys | FINRA short volume + tick retail volume | 1-4 w | 4 |
| 5 | EA4/C6 | `ea_seasonality` | Investors are surprised again by the seasonally large quarter | fundamentals + earnings dates | ~1 m | 4 |
| 6 | NW2 | `jev_mat_reversal` | Fade moves with no material news; follow moves the LLM calls material | Jev scores + returns | 1-5 d | 4 |
| 7 | S6 | `rule201_trigger` | Names that trigger the short-sale restriction beat near misses | minute bars | 1-2 d | 4 |
| 8 | M1 | `slot_momentum` | Momentum lives in particular intraday slots, not at the open or close | 5-min bars | 1-3 m | 4 |
| 9 | L1 | `analyst_coaction_graph` | Shared-analyst links recovered from same-day broker actions carry momentum | Benzinga analyst metadata | 1 m | 4 |
| 10 | C1 | `weekday_seasonality` | A stock's relative return on a weekday repeats on that weekday | daily returns | 1 d | 4 |
| 11 | S3 | `short_into_weakness` | Short volume on down days is informed; on up days it supplies liquidity | FINRA short volume | 1-2 w | 4 |
| 12 | S4 | `short_news_day` | Shorting on news days is far more informative | FINRA short volume + news flags | 1-4 w | 4 |
| 13 | O2 | `own_press_asym` | Holder-portfolio pressure is strongest when holders are losing, concentrated and fast-trading | 13F + returns | 1-4 w | 4 |
| 14 | EA1 | `ea_cons_surprise` | Consensus surprise dated from the announcement, not the 10-Q | Benzinga earnings | 1-60 d | 4 |
| 15 | NW1 | `jev_news_drift` | Daily LLM direction times materiality drifts, mostly on the short side | Jev scores | 1-5 d | 4 |
| 16 | AN1 | `analyst_down_drift` | Unprompted downgrades keep drifting; upgrades do not | Benzinga analyst items | 1-20 d | 4 |
| 17 | SG1/L2 | `geo_segment_mom` | Multinationals react late to returns and currencies where they sell | XBRL geographic segments + country ETFs | 1-3 m | 4 |
| 18 | SG2 | `fx_sales_shock` | Sales-weighted currency moves predict revenue surprises | segments + FX | 1-6 m | 3.5 |
| 19 | IN3 | `insider_silence` | A routine seller who stops selling is the signal | insider trades | 1-3 m | 3.5 |
| 20 | IN5 | `insider_trait` | Follow insiders whose past pre-earnings trades paid | insider trades + 8-K dates | 1-3 m | 3.5 |
| 21 | TX1 | `rf_change` | Real edits to risk factors are the live part of "lazy prices" | filings text | 1-6 m | 3.5 |
| 22 | TX7 | `pr_moving_targets` | Metrics that disappear from the earnings release were going badly | 8-K EX-99 text | 1-3 m | 3.5 |
| 23 | TX6 | `sue_txt` | Text-based surprise from the release drifts where numeric surprise no longer does | 8-K EX-99 text | 1-3 m | 3.5 |
| 24 | EA15 | `cfo_surprise_10q` | Cash-backed surprises drift; accrual-backed ones fade | fundamentals | 1-3 m | 3.5 |
| 25 | EA11 | `ea_reaction_split` | Drift follows the call-window and session parts of the earnings reaction, not the headline move | minute bars + earnings times | 2-20 d | 3.5 |
| 26 | CA9 | `runway_offering_risk` | Short cash runway plus a live shelf means an unpriced offering | company facts + events | 1-3 m | 3.5 |
| 27 | FN2 | `def_rev_growth` | Deferred-revenue growth leads sales; investors underreact | company facts | 3-6 m | 3.5 |
| 28 | FN4 | `tax_surprise` | Seasonally differenced tax expense carries earnings news | company facts | 1-3 m | 3.5 |
| 29 | FN1 | `ccc_spread` | A short cash conversion cycle earns a premium | company facts | 6-12 m | 3.5 |
| 30 | M4 | `basket_footprint_rev` | The part of a move in lockstep with the sector ETF is basket flow and reverts | 5-min stock and ETF bars | 1-5 d | 3 |
| 31 | M2 | `semibeta_spread` | Two of the four realised semibetas are priced, with opposite signs | 5-min bars | 1 m | 3 |
| 32 | F3 | `index_share_rebal` | Index funds trade share-count changes on known dates | share counts + S&P membership | 1-3 w | 3 |
| 33 | C2 | `dom_seasonality` | Relative returns repeat on the same trading day of the month | daily returns | 1 d | 3 |
| 34 | M7 | `jump_drift` | Jump returns, especially overnight ones, are under-reacted to | 5-min bars | 1-3 m | 3 |
| 35 | M5 | `retail_herding_split` | Liquidity-supplying retail buying wins; attention herding loses | tick retail volume | 1-4 w | 3 |
| 36 | O1 | `hf_qend_mark` | Hedge-fund-heavy names are marked up on quarter-end and give it back | 13F + calendar | 1 d (8×/yr) | 3 |
| 37 | F8 | `comp_window_selling` | Employees of high stock-comp firms sell when the window reopens | fundamentals + earnings dates | 4-5 d | 3 |
| 38 | O4 | `own_13f_options` | Disclosed hedge-fund puts and calls predict returns | 13F put/call rows | 1-3 m | 3 |
| 39 | R1 | `macro_shock_diffusion` | Rate-, oil- or credit-sensitive names finish reacting late | ETF bars + betas | 2-10 d | 3 |
| 40 | FB4 | `stealth_restatement` | Quietly revised prior-period numbers mark weak reporting quality | company facts (all filings) | 3-12 m | 3 |
| 41 | HC2 | `trial_quiet_termination` | Trial terminations without a press release | trials | 5-40 d | 3 |
| 42 | EV1 | `gov_distress_score` | A trailing count of governance and distress filings drifts | events + Jev 8-K types | 1-6 m | 3 |
| 43 | CA2 | `buyback_announce_cond` | Buyback drift survives only when conditioned on price, volatility and insider buying | news + events + insiders | 1-12 m | 3 |
| 44 | V1 | `left_tail_mom` | Fat recent left tails keep underperforming | daily returns | 1 m | 3 |
| 45 | C3 | `seasonal_reversal` | High returns in other calendar months predict low returns this month | daily returns | 1 m | 3 |
| 46 | M8 | `auction_dislocation_lag` | Closing-auction impact takes days to reverse | auction prints | 2-5 d | 3 |
| 47 | P2 | `vshape_overhang` | Holders sell both big winners and big losers; both then outperform | prices, turnover | 1 m | 3 |
| 48 | L7 | `competition_centrality` | Firms many others name as competitors earn a premium | 10-K competitor graph | 3-12 m | 3 |

## Data that would unlock the most

| need | ideas it unlocks | what is missing |
|---|---|---|
| Wider fundamentals extract | the FN and CA themes | 30-40 more XBRL tags. They are already in raw `companyfacts`, so this needs a build, not a download. |
| Segment and geography mapping | SG1/L2, SG2 | free-text segment labels mapped to countries and currencies; country and currency ETFs moved into the clean set |
| Broker-name parser | L1 | broker names extracted from analyst-action items |
| Options data | several ideas | the largest outside gap: no implied volatility, volume or open interest |
| Securities lending | S7 and S9 | borrow fees and utilisation |
| Analyst estimate history | consensus-surprise ideas | Benzinga consensus is a snapshot, not a history |
| Index constituents | F3 | S&P 400/600 and Russell lists |
| Hedge-fund classification for 13F filers | ownership ideas | Form ADV, which is free |

The following samples are thin in-sample:
- Short interest starts in 2017-12.
- N-PORT and the FINRA ATS weekly data have no in-sample history.
