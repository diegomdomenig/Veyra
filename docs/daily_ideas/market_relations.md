# Daily alpha ideas: market, relationships and flows

**Written:** 2026-12-13. **Scope:** ideation only. Nothing here was implemented or backtested, and no data after 2019-12-31 was read (data checks were schemas, row counts and first dates up to 2019).

**Companion file:** `docs/daily_ideas/fundamental_alt.md` (fundamentals, filings text, insiders, news and earnings, alternative data). Crossovers with that area are marked "crossover".

## 1. Preface

### Approach

I read the README, `docs/research_ideas.md`, `reports/alpha_library.md`, `reports/relations.md`, `reports/intraday/ix.md` and the intraday summaries first, so that each idea below is either new to the project or an explicit extension of something already built. I then looked for edge in three places:

1. **Data the library has not touched.** The library has no alpha built on FINRA short-sale volume, short interest, fails-to-deliver, 13F characteristics (only the 13F holder graph), 13D/13G stakes, S&P 500 events, the macro tables or the Cboe indexes. Each of these has published evidence and a known counterparty.
2. **Data combinations few others have.** Our tick-trade summary carries sub-penny retail volume, the TRF share, auction prints and 15:30 snapshots for every member-session from 2010. Joined to FINRA short volume, 13F filer portfolios, 5-minute ETF bars and the ALFRED release calendar, it supports signals that the standard academic panels (CRSP, TAQ in isolation, 13F in isolation) cannot build. These are the highest-value ideas and are marked novelty "high".
3. **Results the project has already produced.** Three in-house facts shaped the list:
   - Slow propagation along specific links is the strongest thing found so far (`rx_own_press_peer21_orth` gross 1.67, `rx_sim_txt_mom_combo_xown` 1.29). So I propose new link types (analyst co-action, foreign operations, equity stakes, board interlocks, common blockholders) and sharper versions of the holder-pressure signal.
   - In this universe momentum lives in the intraday return, not the overnight one (`mom_id_12m` gross 0.77, `mom_on_12m` −0.07, `tug_12m` −1.00). That is the Barardehi, Bogousslavsky and Muravyev result, and it invites a finer decomposition by time of day.
   - Monthly same-calendar seasonality is strong before costs (`seasonality` gross 1.27 at 10% turnover), yet no daily-frequency seasonality (weekday, day of month, seasonal reversal) has been built.

### Themes I find most promising

- **Short-sale flow, cleaned.** FINRA's daily file is off-exchange only and mixes directional shorting with wholesalers shorting to fill retail buys. We hold the retail buy volume for the same venue, so we can separate the two. The directional part should carry the classic negative signal; the facilitation part carries the retail signal.
- **Forced and rule-driven trading.** Rule 201 short-sale restrictions, quarter-end marking by hedge funds, index share rebalances, post-blackout employee selling, month-end cash needs. Each has a dated trigger, a counterparty who is not optimising price, and a short holding period.
- **Holder-side pressure.** Extending the 13F holder-portfolio signal by holder type, by sign and by stress regime.
- **Time-of-day structure aggregated to daily signals.** Slot-decomposed momentum, realised semibetas, the ETF "basket footprint" and jump drift. These extend the ix set and do not repeat it.
- **Daily seasonality.** Same-weekday and same-day-of-month return persistence, seasonal reversal and earnings-quarter seasonality.
- **Macro as a cross-sectional lead-lag.** Our 5-minute bars of TLT, HYG, LQD, GLD, USO and the sector ETFs give same-day macro factor returns at 15:30, which the FRED closes (known the next session) cannot. Exposure times shock, within industry, tests delayed reaction.

### How the ideas relate to the library

- **Not duplicated:** every `rx_*` and `ix_*` alpha, and the ix and rx "did not work" lists. Where an idea is close to a failed screen I say so and say what is different.
- **Known and probably crowded:** days to cover, 52-week-high events, betting against correlation, MAX-style lottery signals, Russell reconstitution, activist 13D drift. They are included at lower conviction because none is in the library and each is cheap to test.
- **Selection rule respected:** ideas are ranked on expected gross edge. Where a signal is fast, the cost lever is named (slow leg, combiner, 15:30 or auction execution) and the idea is kept.

### Data facts that constrain the list (checked locally, dates ≤ 2019)

| Dataset | First usable date | Consequence |
|---|---|---|
| FINRA daily short volume | 2009-08 | full in-sample; off-exchange only; known the next session |
| FINRA short interest | 2017-12-29 | only 2018-2019 in-sample (48 settlement dates); short-interest ideas are flagged "thin sample" |
| Fails-to-deliver | late 2008 | published about 2-5 weeks late; slow signals only |
| 13F holdings | XML from 2013-Q2 (5,400-7,000 filers a year); text era 2004-2013-Q1, largest filers first | 2012 and early 2013 lean toward large managers |
| 13D/13G stakes | about 600-750 13D and 5,400-6,600 13G filings a year, 2010-2019 | good |
| S&P 500 adds and drops | 2008 on, 16-30 a year | small event sample |
| N-PORT fund holdings and flows | 2019-Q4 | no in-sample history: fund-flow ideas are on the wish list |
| FINRA ATS weekly | 2021-12 | no in-sample history |
| Cboe put/call ratios | to 2019-10-04 | usable in-sample, dead after |
| Cboe indexes | VIX, SKEW 1990; VVIX 2006; VIX3M, RVX, VXN 2009; VIX9D 2011 | good |
| Tick-trade summary | auction prints from 2010; odd lots from 2013-12-09 | retail measures change in December 2013 |
| 5-minute bars | 2011-2021, members plus 31-33 ETFs | intraday-derived daily signals start 2011 |
| Options, securities lending, ETF holdings and flows, closing-imbalance feeds | none | wish list |

### Conventions

- **Timing.** "Known at close t" means usable for a trade at the close of session t under the harness's same-close convention. Anything from the trade summary without a `_1530` suffix, the FINRA short-volume file and every FRED daily close is known only at t+1.
- **Evidence tags.** [v] = bibliographic record and abstract checked this session through RePEc, Crossref or the publisher (the web-search quota ran out, so discovery searches were limited; effect sizes are quoted only where an abstract states them). [m] = from memory, not re-checked. [c] = my own conjecture, no direct published test that I know of.
- **Conviction** is 1-5 for "gross edge exists in our universe and window". **Novelty** is against our library and catalogue, not against the literature.
- **SVR** = FINRA short volume / FINRA total volume for the day. **TRF** = off-exchange trade reporting facility. **IS** = in-sample (2012-2019).

## 2. Top 25

Ranked by my judgement of expected value: conviction, novelty against the library, and how well our data fits.

| # | id | name | thesis in one line | data | horizon | novelty | conv. |
|---|---|---|---|---|---|---|---|
| 1 | S2 | `svr_ex_retail` | Off-exchange short volume net of the part that only fills retail buys is the directional short signal | FINRA short volume + tick retail volume | 1-4 w | high | 4 |
| 2 | O2 | `own_press_asym` | Holder-portfolio pressure is strongest when holders are losing, concentrated and fast-trading | 13F + returns | 1-4 w | med | 4 |
| 3 | M1 | `slot_momentum` | Momentum sits in specific intraday slots; the open and the close are noise or reversal | 5-min bars, auction prints | 1-3 m | high | 4 |
| 4 | S6 | `rule201_trigger` | A 10% intraday drop bans aggressive shorting until the next close; triggered names beat near-misses | minute bars, FINRA short-exempt | 1-2 d | high | 4 |
| 5 | L1 | `analyst_coaction_graph` | Stocks whose broker actions arrive on the same days share an analyst; shared-analyst momentum is the umbrella spillover | Benzinga analyst-action metadata | 1 m | high | 4 |
| 6 | L2 | `foreign_ops_leadlag` | Multinationals react late to returns in the countries where they sell | XBRL geographic segments + country ETF bars | 1-4 w | high | 4 |
| 7 | C1 | `weekday_seasonality` | A stock's relative return on a weekday repeats on the same weekday for years | daily returns | 1 d | high | 4 |
| 8 | S3 | `short_into_weakness` | Shorts that demand liquidity on down days are informed; shorts into strength supply liquidity | FINRA short volume + returns | 1-2 w | high | 4 |
| 9 | S4 | `short_news_day` | Shorting on news days is two to four times as informative | FINRA short volume + news flags | 1-4 w | high | 4 |
| 10 | M4 | `basket_footprint_rev` | The part of a move that arrives in lockstep with the sector ETF is basket flow and reverts | 5-min stock and ETF bars | 1-5 d | high | 3 |
| 11 | M2 | `semibeta_spread` | Only two of the four realised semibetas are priced, with opposite signs | 5-min stock and SPY bars | 1 m | high | 3 |
| 12 | F3 | `index_share_rebal` | Index funds must trade share-count changes on known dates; drift before, reversal after | EDGAR share counts, S&P membership, 13F | 1-3 w | high | 3 |
| 13 | C2 | `dom_seasonality` | Relative returns repeat on the same trading day of the month (cash-flow calendars) | daily returns | 1 d | high | 3 |
| 14 | M7 | `jump_drift` | Jump returns, overnight ones most, are under-reacted to for one to three months | 5-min bars, auction prints | 1-3 m | med | 3 |
| 15 | M5 | `retail_herding_split` | Retail buying that supplies liquidity predicts gains; retail herding into attention predicts losses | tick retail volume | 1-4 w | med | 3 |
| 16 | V1 | `left_tail_mom` | Stocks with fat recent left tails keep underperforming | daily returns | 1 m | med | 3 |
| 17 | O1 | `hf_qend_mark` | Hedge-fund-heavy names are marked up on the quarter's last day and give it back the next | 13F + calendar | 1 d, 8 days a year | high | 3 |
| 18 | F8 | `comp_window_selling` | When the trading window reopens after earnings, employees of high stock-compensation firms sell | fundamentals (crossover) + earnings dates | 4-5 d | high | 3 |
| 19 | C3 | `seasonal_reversal` | High returns in other calendar months predict low returns this month | daily returns | 1 m | med | 3 |
| 20 | M8 | `auction_dislocation_lag` | Closing-auction price impact takes three to five days to reverse | auction prints | 2-5 d | med | 3 |
| 21 | O4 | `own_13f_options` | Hedge funds' disclosed puts and calls predict returns and volatility | 13F `put_call` rows | 1-3 m | high | 3 |
| 22 | R1 | `macro_shock_diffusion` | Within an industry, the more rate-, oil- or credit-sensitive names finish reacting a few days late | ETF bars + rolling betas | 2-10 d | high | 3 |
| 23 | C6 | `ea_seasonal_quarter` | Firms announce their seasonally best quarter and investors are still surprised | fundamentals (crossover) + earnings dates | 1-3 w | med | 3 |
| 24 | P2 | `vshape_overhang` | Holders sell both big winners and big losers; both then outperform | prices, VWAP, turnover | 1 m | med | 3 |
| 25 | L7 | `competition_centrality` | Firms many others name as a competitor earn a premium | 10-K competitor graph (built) | 3-12 m | med | 3 |

Near misses: R3 `fomc_constrained_lag`, O8 `short_term_inst_flow`, S10 `arb_net_position` (thin short-interest sample), P1 `ma_distance`, O3 `conf_reveal`, F7 `tom_cash_reversal`, S1 `svr_slow`.

## 3. Catalogue

99 ideas in ten themes. Each has the same eight fields.

---

### S. Short selling and settlement

Nothing in the library uses short-sale data. The FINRA daily file runs from August 2009, covers every member, and is public by 18:00, so every signal here is lagged one session by construction. Two cautions apply to the whole family. First, the file is off-exchange only, and Reed, Samadi and Sokobin (2020) [v] find exchange shorts more informative than dark-pool shorts. Second, a large share of off-exchange short volume is market makers shorting to fill buy orders, so the raw level is not "share of volume sold short" (the README says the same).

#### S1 · `svr_slow` — the persistent level of short-sale flow

- **Thesis and mechanism.** Short sellers are informed about fundamentals and overpricing. In the public-disclosure era the predictive part of shorting flow is its slow level, not its daily shocks: Wang, Yan and Zheng find the level predicts negative returns with slow decay over about a year, while abnormal short-term flow predicts nothing. The other side is long-only holders and retail buyers who do not condition on shorting. Arbitrage is limited because acting on it means joining a short that is already crowded and borrow-constrained.
- **Persistence and decay.** The data has been free and daily since 2009, so the fast component was competed away; the slow one survives because it is a costly short. Risk: it is partly the low-vol and quality factors seen through shorting.
- **Data and timing.** `data/clean/finra/short_volume/<year>.parquet` (`short_volume`, `total_volume`, `known`). Known at t+1. Before 2018-08 the file is summed from venue files; check for venue-coverage breaks.
- **Construction and variants.** Minus the 63-session mean of SVR, ranked within industry and residualised on size, volatility and TRF share. Variants: 21, 126 and 252 sessions; SVR against the stock's own two-year mean; shorted shares over shares outstanding (turnover form).
- **Horizon / turnover / capacity.** 1-6 months; about 2-3% a day; large.
- **Overlap.** `ivol`, `bab`, `gross_prof` (shorts target junk). Should add after the style regression because it carries positioning information.
- **Evidence.** Wang, Yan, Zheng (2020), "Shorting flows, public disclosure, and market efficiency", JFE [v] ([RePEc](https://ideas.repec.org/a/eee/jfinec/v135y2020i1p191-212.html)); Boehmer, Jones, Zhang (2008), "Which Shorts Are Informed?", JF: heavily shorted stocks underperform by 1.16% over 20 days on NYSE order data [v] ([RePEc](https://ideas.repec.org/a/bla/jfinan/v63y2008i2p491-527.html)).
- **Conviction / novelty.** 3 / medium (E18 in the catalogue, never built).

#### S2 · `svr_ex_retail` — short volume net of retail-buy facilitation

- **Thesis and mechanism.** When a retail customer buys through a wholesaler, the wholesaler often sells short to fill the order and covers later. That print is in the FINRA file as short volume, but it marks buying, not bearish positioning. So raw SVR is the sum of two things with opposite implications: directional shorting (bearish) and retail-buy facilitation (bullish at short horizons, as `ix_retail_oib_*` shows). We hold sub-penny retail buy volume for the same venue and day, so we can split them. The directional residual should be a cleaner, stronger version of S1 and of the classic daily shorting result.
- **Persistence and decay.** Building it needs tick-level sub-penny classification joined to the FINRA file. Most users of the free file do not have that, and most TAQ users do not use the FINRA file. Risk: the sub-penny classifier catches only about a third of retail trades and mis-signs some, so the purge is partial.
- **Data and timing.** FINRA short volume; trade summary `retail_buy_volume`, `retail_sell_volume`, `trf_volume_share`, `volume` (`data/clean/intraday/trades/parts`). Both known at t+1. Odd lots enter the tape on 2013-12-09: fit the purge separately before and after.
- **Construction and variants.** Each session, cross-sectional regression of SVR on retail buy volume over TRF volume, retail sell share, TRF share and controls; the residual is directional shorting. Signal: minus its 5- to 21-session mean. Variants: (a) a per-stock rolling regression; (b) the fitted facilitation part as its own positive signal; (c) the difference between the two; (d) restrict to days when retail share is low.
- **Horizon / turnover / capacity.** 1-4 weeks at 21 sessions; 4-8% a day; good.
- **Overlap.** The fitted part overlaps `ix_retail_oib_*`; the residual should be near zero correlation with it by construction and low against the library.
- **Evidence.** [c] for the decomposition: no academic split of the FINRA file into market-maker and directional shorts was found. Supporting: SqueezeMetrics, "Short Is Long" (2018): on 12.7 million stock-days a short share of 50% or more goes with a +0.118% open-to-close return against −0.059% below, contemporaneously ([PDF](https://squeezemetrics.com/monitor/download/pdf/short_is_long.pdf)) [v]; FINRA Information Notice 5/10/19 on reading the file ([link](https://www.finra.org/rules-guidance/notices/information-notice-051019)) [v]; Diether, Lee, Werner (2009) for the directional signal [v].
- **Conviction / novelty.** 4 / high.

#### S3 · `short_into_weakness` — liquidity-demanding against liquidity-supplying shorts

- **Thesis and mechanism.** Most short volume is contrarian: it rises after and during price increases and supplies liquidity to buyers. A minority shorts into falling prices, pays the spread and demands liquidity; those traders hold negative information. The daily file cannot sign individual trades, but the interaction of abnormal SVR with the day's return separates the two regimes. Abnormal shorting on a down day is bearish beyond the day; abnormal shorting on an up day is mostly liquidity supply and carries little.
- **Persistence and decay.** The split is not visible in the headline number that screens and data vendors publish. Risk: on down days Rule 201 and risk limits change who can short, so calibrate away from −10% days (S6).
- **Data and timing.** FINRA short volume; daily returns. Known at t+1.
- **Construction and variants.** z of SVR against its own 63-session mean and deviation, times an indicator or smooth function of the day's industry-relative return being negative; sum over 5-10 sessions; negate. Variants: use the 09:30-15:30 return; require volume above median; use S2's directional residual in place of raw SVR.
- **Horizon / turnover / capacity.** 1-2 weeks; 8-12% a day; good.
- **Overlap.** It is short-term continuation on losers, so it is negatively correlated with `rev_5d`. That makes it a useful conditioner for the reversal family: do not buy losers that were shorted on the way down.
- **Evidence.** Diether, Lee, Werner (2009), "Short-Sale Strategies and Return Predictability", RFS [v] ([RePEc](https://ideas.repec.org/a/oup/rfinst/v22y2009i2p575-607.html)); Comerton-Forde, Jones, Putniņš (2016), JFE: liquidity-supplying and liquidity-demanding shorts behave oppositely [v] ([RePEc](https://ideas.repec.org/a/eee/jfinec/v121y2016i3p546-568.html)). The daily-file construction is [c].
- **Conviction / novelty.** 4 / high.

#### S4 · `short_news_day` — shorting on news days (crossover)

- **Thesis and mechanism.** Short sellers' edge is mostly in processing public news faster and better, not in private information. The relation between shorting and future returns is about twice as strong on news days and four times on negative-news days. So abnormal shorting on a day with firm news is a read of skilled interpretation that the price has not fully absorbed. The other side is investors anchored on the headline.
- **Persistence and decay.** Needs news timestamps mapped to securities plus short flow, and patience: the drift is slow. Risk: the Benzinga archive is headline-only for half the items before 2018, so the news flag is coarse.
- **Data and timing.** FINRA short volume; Benzinga `news_tickers.parquet` for a news-day flag (no article text is used); 8-K and earnings dates as further flags. Short volume is known at t+1, the news flag at t.
- **Construction and variants.** Abnormal SVR on sessions flagged as news days, summed over 21 sessions with decay, negated. Variants: negative-return news days only; earnings days against other news; weight by the article count against the stock's own norm.
- **Horizon / turnover / capacity.** 1-4 weeks; 4-6% a day; good.
- **Overlap.** `ea_return`, `sue_rev`; the companion area's news-sentiment ideas. The short-flow conditioning is the new part.
- **Evidence.** Engelberg, Reed, Ringgenberg (2012), "How are shorts informed?", JFE [v] ([RePEc](https://ideas.repec.org/a/eee/jfinec/v105y2012i2p260-278.html)).
- **Conviction / novelty.** 4 / high.

#### S5 · `short_pre_ea` — abnormal shorting before earnings (crossover)

- **Thesis and mechanism.** Some short sellers anticipate bad earnings from channel checks, peers' results and guidance tone. Abnormal shorting in the five sessions before an expected announcement predicts the announcement return and the drift after. The other side is holders who keep positions through the event.
- **Persistence and decay.** Event risk deters arbitrage: a pre-earnings short faces gap risk both ways. Risk: the 2004 evidence is from Nasdaq order data; in the off-exchange file, retail call-substitute buying before earnings inflates facilitation shorts, so use the S2 residual.
- **Data and timing.** FINRA short volume; expected announcement dates (Benzinga `known_best`, or last year's date). Known at t+1.
- **Construction and variants.** For names expected to report within 5 sessions: minus the abnormal directional SVR over the prior 5 sessions. Hold through the announcement and 5-20 sessions after. Variants: interact with peers' already-reported surprises; only names with high short interest (2018 on).
- **Horizon / turnover / capacity.** 1-4 weeks; low, event-driven; fine.
- **Overlap.** `rx_event_ea_own13f_pre`, `ea_return`. Low: nothing uses pre-event positioning.
- **Evidence.** Christophe, Ferri, Angel (2004), "Short-selling prior to earnings announcements", JF: 913 Nasdaq firms, abnormal shorting in the five days before earnings relates to post-announcement returns [v] (DOI 10.1111/j.1540-6261.2004.00681.x).
- **Conviction / novelty.** 3 / medium.

#### S6 · `rule201_trigger` — the short-sale circuit breaker

- **Thesis and mechanism.** Since February 2011, when a stock trades 10% or more below the previous close, short sales may execute only above the national best bid for the rest of that day and all of the next. Aggressive shorting is removed by rule for up to two sessions. Triggered names therefore lose marginal selling pressure that near-miss names (down 9.0-9.9%) keep. A same-hour discontinuity study finds 8% less short volume and a 35 bp higher daily return at the threshold, with no reversal when the restriction lifts. The other side is would-be shorts who are barred, not persuaded.
- **Persistence and decay.** The cause is a regulation, not a mispricing that capital can remove; the trigger is mechanical and public, but the effect needs intraday lows to identify and occurs on days when most desks are cutting risk. Risk: few events in calm years; the result must beat the plain "big no-news losers bounce" effect the intraday team found (candidate C2').
- **Data and timing.** Trade summary `low_1530` and `low` against the previous official close; minute bars for the trigger time; FINRA `short_exempt_volume` as a check (it should rise on trigger days). A trigger before 15:30 is known at close t. Use unadjusted prices and apply split and dividend adjustments to the reference close as the exchanges do.
- **Construction and variants.** Event score: +1 for names that touched −10% before 15:30, held from close t to close t+1. Control: names whose low was between −8% and −10%. Variants: (a) trigger time (early triggers restrict longer); (b) no-news against news days; (c) the day-two leg, when the restriction started the previous afternoon; (d) the signal expressed as "exclude triggered names from short books".
- **Horizon / turnover / capacity.** 1-2 days; an event sleeve of perhaps 1-5 names a day in normal markets and many in sell-offs; capacity limited by the names' liquidity on stress days.
- **Overlap.** `rev_1d`, the intraday C2' fade. The discontinuity design isolates what is new.
- **Evidence.** Barardehi, Bird, Karolyi, Ruchti (2025), "Are Short-Selling Restrictions Effective?", Management Science 71(5) [v] ([RePEc](https://ideas.repec.org/a/inm/ormnsc/v71y2025i5p3829-3851.html)); Jain, Jain, McInish (2012), Financial Review, for the rule's design [v].
- **Conviction / novelty.** 4 / high.

#### S7 · `ftd_constraint` — fails-to-deliver as a short-constraint gauge

- **Thesis and mechanism.** Persistent fails mean borrow is scarce or expensive. Scarce borrow keeps pessimists out, so the price reflects optimists (Miller). Stocks reaching threshold-level fails are overvalued and later fall as the constraint eases. Fails are also a free proxy for lending-market tightness, which we cannot observe.
- **Persistence and decay.** The short is the expensive one by definition, so the gross edge persists and the net edge depends on borrow cost. Risk: in the top 1000, threshold-level fails are rare; the signal may be sparse. The data arrives 2-5 weeks late.
- **Data and timing.** `data/clean/sec/ftd.parquet` (`quantity`, `settlement_date`, `known`); shares outstanding from fundamentals. Use only rows with `known` ≤ t. Fails below 10,000 shares are missing before 2008-09-16.
- **Construction and variants.** Minus the mean of fails over shares outstanding in the latest published half-month; a flag for five or more consecutive settlement days above 0.5% of shares (reconstructed threshold status). Variants: fails over float; fails over average volume; the change against the previous half-month; interact with S1.
- **Horizon / turnover / capacity.** 1-3 months; low; the short leg is constrained by borrow.
- **Overlap.** `ivol`, `max5`, and S9. Mostly a conditioner for other short legs (see K7).
- **Evidence.** Autore, Boulton, Braga-Alves (2015), "Failures to deliver, short sale constraints, and stock overvaluation", Financial Review [v] ([RePEc](https://ideas.repec.org/a/bla/finrev/v50y2015i2p143-172.html)); Stratmann, Welborn (2016), "Informed short selling, fails-to-deliver, and abnormal returns", J. Empirical Finance [v] ([RePEc](https://ideas.repec.org/a/eee/empfin/v38y2016ipap81-102.html)).
- **Conviction / novelty.** 2 / medium.

#### S8 · `si_dtc` — days to cover and short-interest changes (thin sample)

- **Thesis and mechanism.** Days to cover (short interest over average daily volume) measures the cost of exiting a short, so shorts accept a high value only with strong conviction. It predicts returns better than short interest over shares.
- **Persistence and decay.** Well known and widely used; the edge left is probably in the short leg's borrow cost. Risk: only 2018-2019 in-sample, 48 settlement dates, so any result has wide error bars; treat the literature as the prior.
- **Data and timing.** `data/clean/finra/short_interest.parquet`; published on the 7th business day after settlement, usable the session after (`known`). Recompute days to cover from our own volume.
- **Construction and variants.** Minus short interest over the 21-session mean volume as of settlement. Variants: the change between consecutive reports; short interest over float; decay the signal between reports.
- **Horizon / turnover / capacity.** 2-8 weeks; 1-2% a day; large.
- **Overlap.** S1 (the flow that builds the stock), `ivol`.
- **Evidence.** Hong, Li, Ni, Scheinkman, Yan (2015), "Days to Cover and Stock Returns", NBER WP 21166: 1.2% a month long-short [v] ([RePEc](https://ideas.repec.org/p/nbr/nberwo/21166.html)); Boehmer, Huszár, Wang, Zhang, Zhang (2022), RFS: days to cover and utilisation are the most robust predictors across 38 countries [v].
- **Conviction / novelty.** 3 for the effect, 2 for our ability to confirm it in-sample / low.

#### S9 · `short_utilisation` — short interest against lendable supply (thin sample)

- **Thesis and mechanism.** What binds is demand against supply. Lendable supply comes mainly from institutional holders, above all index and quasi-index funds. High short interest with low institutional ownership means the lending market is tight, the marginal pessimist is shut out, and the stock is overpriced. Anomaly short legs earn their returns in these "special" names.
- **Persistence and decay.** The trade is costly exactly where it pays. Risk: thin short-interest history; 13F ownership is a noisy proxy for lendable shares.
- **Data and timing.** Short interest (2018 on); 13F holdings as of each date via `holdings_asof`; for 2012-2017 a proxy built from cumulated S2 directional short volume.
- **Construction and variants.** Minus short interest over institutional shares held. Variants: supply from passive filers only (the three largest index managers by positions); holder concentration (few lenders means recall risk); interaction with S7.
- **Horizon / turnover / capacity.** 1-3 months; low; borrow-constrained.
- **Overlap.** S8, `ivol`. Its main use is as a conditioner (K7).
- **Evidence.** Asquith, Pathak, Ritter (2005), JFE [v]; Beneish, Lee, Nichols (2015), "In short supply", JAE [v] ([RePEc](https://ideas.repec.org/a/eee/jaecon/v60y2015i2p33-57.html)); Prado, Saffi, Sturgess (2016), RFS: concentrated-ownership stocks earn an extra −0.47% in the week after a shorting-demand shock [v]; Drechsler, Drechsler (2014), NBER WP 20282 [v].
- **Conviction / novelty.** 3 / medium.

#### S10 · `arb_net_position` — hedge-fund holdings minus short interest (thin sample)

- **Thesis and mechanism.** Hedge funds express views on both sides. Abnormal hedge-fund ownership (longs) minus abnormal short interest (shorts) is the net position of arbitrage capital in a stock. Opposite moves in the two are informed demand; moves in the same direction are hedging or liquidity. The other side is slower institutions and retail.
- **Persistence and decay.** Needs a hedge-fund classification of 13F filers plus short interest; both are public with lags, which leaves the edge to those who join them. Risk: thin short-interest sample; classification by name and behaviour is noisy (wish list W6 would fix it).
- **Data and timing.** 13F holdings with `known`; short interest; a filer classification from portfolio behaviour (turnover, concentration, position count). 2012-2017 can use the S2 short-flow stock as a stand-in.
- **Construction and variants.** z of the change in hedge-fund ownership minus z of the change in short interest, both against their own four-quarter means. Variants: levels; only the cases where the two disagree in sign.
- **Horizon / turnover / capacity.** 1-3 months; 1-2% a day; large.
- **Overlap.** `rx_own_press_*` uses the same filers but their returns, not their trades. Low overlap expected.
- **Evidence.** Chen, Da, Huang (2019), "Arbitrage Trading: The Long and the Short of It", RFS [v] ([RePEc](https://ideas.repec.org/a/oup/rfinst/v32y2019i4p1608-1646..html)); Jiao, Massa, Zhang (2016), "Short selling meets hedge fund 13F", JFE: about 10% a year [v] ([RePEc](https://ideas.repec.org/a/eee/jfinec/v122y2016i3p544-567.html)).
- **Conviction / novelty.** 3 / high.

#### S11 · `implied_covering` — covering pressure inferred from flow against stock (thin sample)

- **Thesis and mechanism.** Between two short-interest reports, the change in the stock equals new shorts minus covers. Daily short volume bounds the new shorts. A large fall in short interest despite heavy short volume means heavy covering: buying by traders who must buy. If covering comes in waves (risk limits, squeezes, recalls), the latest window's implied covering predicts more of it, and predicts weakness once it ends.
- **Persistence and decay.** Risk: the off-exchange file covers under half of volume and includes intraday round trips, so the inferred level is noisy; use ranks. Only 2018-2019.
- **Data and timing.** Short interest and its `known`; FINRA short volume cumulated between settlement dates.
- **Construction and variants.** Implied covering = cumulated directional short volume (scaled up by the inverse TRF share) minus the change in short interest, over shares outstanding. Signal sign to be tested: positive for the two weeks after the report (covering continues), negative after. Variants: only names up over the window (squeeze) or down (profit taking).
- **Horizon / turnover / capacity.** 1-2 weeks; low; fine.
- **Overlap.** S8's change variant.
- **Evidence.** [c].
- **Conviction / novelty.** 2 / high.

#### S12 · `peer_short_flow` — shorting in a stock's peers

- **Thesis and mechanism.** Short sellers act on industry-level information and place the trade where borrow is cheap and liquidity deep, not in every affected name. Abnormal shorting across a stock's close peers therefore carries information about the stock that its own short flow may not show. The slow propagation the rx round found for returns should hold for positioning.
- **Persistence and decay.** Needs a specific peer graph and daily short data. Risk: it is an industry signal, and the evaluator's industry neutralisation removes the between-industry part; the test is whether text peers add within SIC2.
- **Data and timing.** FINRA short volume; the 10-K text-peer graph from `rx/_sim_build` or `edges_tnic3`. Known at t+1.
- **Construction and variants.** Minus the peer mean (top 10 text peers, excluding the stock) of abnormal directional SVR over 21 sessions, residualised on own abnormal SVR. Variants: SIC2-level mean evaluated market-neutral; peers outside SIC3; short-interest version from 2018.
- **Horizon / turnover / capacity.** 1-3 months; 2-4% a day; large.
- **Overlap.** `rx_sim_txt_mom_combo_xown` (peers' returns). Peers' positioning is a different input.
- **Evidence.** Huszár, Tan, Zhang (2017), "Do short sellers exploit industry information?", J. Empirical Finance: the most-shorted stocks in the most-shorted industries earn 1.535% lower abnormal returns over six months [v] ([RePEc](https://ideas.repec.org/a/eee/empfin/v41y2017icp118-139.html)).
- **Conviction / novelty.** 3 / high.

#### S13 · `short_weekend` — weekday pattern in heavily shorted names

- **Thesis and mechanism.** A short position cannot be managed over the weekend, so speculative shorts cover on Friday and re-open on Monday. Heavily shorted stocks should show relatively high Friday and low Monday returns.
- **Persistence and decay.** It is a risk-management habit, not a view. Risk: documented on 1990s data; weekend risk is now hedgeable with options and extended hours.
- **Data and timing.** A slow short-pressure measure (S1 or S8) known before the day; the calendar.
- **Construction and variants.** On the Thursday close, long the top short-pressure decile into Friday's close; on the Friday close, short it into Monday's close. Variants: pre-holiday sessions; high-volatility names only.
- **Horizon / turnover / capacity.** 1 day, two days a week; high turnover on those days; fine.
- **Overlap.** C1 `weekday_seasonality` and C5 would absorb part of it; test jointly.
- **Evidence.** Chen, Singal (2003), "Role of speculative short sales in price formation: the case of the weekend effect", JF [v] ([RePEc](https://ideas.repec.org/a/bla/jfinan/v58y2003i2p685-705.html)).
- **Conviction / novelty.** 2 / medium.

#### S14 · `short_exdiv_cover` — covering ahead of ex-dividend dates

- **Thesis and mechanism.** A short seller pays the dividend to the lender and, for a special or high dividend, faces recall as lenders pull shares to capture it. Shorts in high-yield, heavily shorted names therefore cover in the days before the ex-date, adding to the pre-ex-date buying. After the ex-date the shorts return.
- **Persistence and decay.** Risk: `div_month` (predicted ex-dates) has gross −0.26 here, so the plain dividend-month premium did not replicate; this is a narrower claim on a different cross-section.
- **Data and timing.** `data/raw/dividends.parquet` (`declaration_date`, `ex_dividend_date`, `cash_amount`); S1 or S8. The ex-date is known from the declaration.
- **Construction and variants.** For declared dividends: yield times short pressure, long over the 5 sessions before the ex-date, short over the 5 after. Variants: specials only; fall in SVR as confirmation.
- **Horizon / turnover / capacity.** 5-10 days; event-driven; fine.
- **Overlap.** `div_month`.
- **Evidence.** [c]; the general pre-ex-date pressure is Hartzmark, Solomon (2013) [m].
- **Conviction / novelty.** 2 / medium.


---

### O. Ownership: 13F portfolios and 5% holders

The library uses 13F only as a graph (`rx_own_*`). The ideas here use what individual filers hold, change and disclose. Common requirements: leave out `suspect` rows and, for ownership measures, option rows; use `known` (first session after filing; the text era uses acceptance time); and classify filers by behaviour, since we have no hedge-fund list. A workable point-in-time classification needs only the filer's own history: position count, portfolio turnover, concentration, and share of names held by the largest index managers. I call filers with fewer than about 200 positions and high turnover "fast active" below.

#### O1 · `hf_qend_mark` — quarter-end marking and its reversal

- **Thesis and mechanism.** Hedge funds report to investors on quarter-end prices. Some push up the closing prices of their illiquid, concentrated holdings in the last minutes of the quarter. Stocks in the top quartile of hedge-fund ownership earn about +0.30% abnormal on the last day and lose 0.25% the next. The other side is anyone trading at the close that day; the motive is fee and ranking, not value.
- **Persistence and decay.** The incentive recurs every quarter. Risk: the sample ends around 2010; the SEC has since brought marking-the-close cases, and closing auctions are deeper, so expect less. Only eight trading days a year.
- **Data and timing.** 13F holdings as public before the quarter's last session (the previous quarter's filings, 45-135 days old); the calendar. Known days ahead.
- **Construction and variants.** Score = share of a stock's shares held by fast active filers, times small size or low volume. Long from the close of the second-to-last session to the last close; short from the last close to the next. Variants: month-ends; filers whose quarter is near a high-water mark or just below zero; the 15:30 execution panel for the entry.
- **Horizon / turnover / capacity.** 1 day, twice a quarter; capacity small, the affected names are the less liquid part of the universe.
- **Overlap.** F5 `qend_window_dressing`; none in the library.
- **Evidence.** Ben-David, Franzoni, Landier, Moussawi (2013), "Do Hedge Funds Manipulate Stock Prices?", JF [v] ([RePEc](https://ideas.repec.org/a/bla/jfinan/v68y2013i6p2383-2434.html)); Carhart, Kaniel, Musto, Reed (2002), "Leaning for the Tape", JF [v].
- **Conviction / novelty.** 3 / high.

#### O2 · `own_press_asym` — holder-portfolio pressure, by sign, holder type and regime

- **Thesis and mechanism.** `rx_own_press_peer21_orth` is the best alpha in the library: the 21-session return of the other stocks held by a stock's active 13F holders predicts its return. The likely cause is that holders' gains and losses drive their capital and risk budgets, which they then spread across the book. If so, the effect should be stronger (a) when holders are losing, since deleveraging is forced and buying is optional; (b) for holders that are concentrated, leveraged and fast-trading; (c) for stocks that are a large and liquid part of those holders' books, which get sold first; and (d) when funding is tight. Each prediction is a test of the mechanism and a way to sharpen the signal.
- **Persistence and decay.** The inputs are public but the computation is heavy and the holdings are stale by 45-135 days, which deters most users. Risk: the split variants are many; fix the four cuts in advance and register them.
- **Data and timing.** `holdings_13f.parquet`, text-era holdings, the `own13f` graph builders in `rx/_own_build.py`; returns. Known at close t.
- **Construction and variants.** Rebuild the pressure signal with holder weights: (a) separate sums over holders with negative and positive trailing 21-session portfolio returns; (b) weight by concentration and turnover; (c) scale by the stock's share of each holder's book over its liquidity rank in that book; (d) interact with the VIX level or HYG drawdown. Keep the own-return and SIC2 orthogonalisation.
- **Horizon / turnover / capacity.** 1-4 weeks; about 6% a day, as the parent; large.
- **Overlap.** High with the parent by design. The value is a stronger, better-understood version and a crash indicator for it.
- **Evidence.** In-house: `reports/relations/own.md`. Related: Antón, Polk (2014), "Connected Stocks", JF [v] (their reversal version is absent in our data); Coval, Stafford (2007), JFE [v]. Caution from Wardlaw (2020), JF [v]: flow-pressure measures that embed the stock's own return are mechanical; ours uses the holders' other stocks, which avoids that.
- **Conviction / novelty.** 4 / medium.

#### O3 · `conf_reveal` — positions released from confidential treatment

- **Thesis and mechanism.** A manager may ask the SEC to keep a position out of the public 13F while it is being built. Managers ask for this for their most information-sensitive positions, and those positions outperform for up to a year. When the position is later added by a NEW HOLDINGS amendment, the market learns what a skilled manager thought worth hiding. The other side is investors who read only original filings.
- **Persistence and decay.** Amendments arrive at odd dates, months late, and few systems parse them. Risk: sparse (a few hundred positions a year across all filers, fewer in our universe), and the SEC has granted fewer requests since about 2010.
- **Data and timing.** `filings_13f.parquet` (`amendment_type`, `conf_denied_expired`, `date_denied_expired`, `conf_omitted`), `holdings_13f.parquet` rows of NEW HOLDINGS amendments with their own `known`.
- **Construction and variants.** Event score at `known`: revealed position value over the stock's market cap, summed over filers, held 63-126 sessions with decay. Variants: only positions the filer still holds in its latest regular filing; weight by the filer's past revealed-position performance.
- **Horizon / turnover / capacity.** 3-6 months; very low; fine.
- **Overlap.** O5, O6. None in the library.
- **Evidence.** Agarwal, Jiang, Tang, Yang (2013), "Uncovering Hedge Fund Skill from the Portfolio Holdings They Hide", JF [v] ([RePEc](https://ideas.repec.org/a/bla/jfinan/v68y2013i2p739-783.html)).
- **Conviction / novelty.** 3 / high.

#### O4 · `own_13f_options` — disclosed puts and calls

- **Thesis and mechanism.** 13F filers must list exchange-traded options on 13F securities, with a put or call flag. Hedge funds use options for directional and volatility bets where leverage or limited loss matters, which is where their information is strongest. Disclosed call positions predict higher returns, puts lower returns, and both predict volatility. Few users keep these rows; most ownership datasets drop them.
- **Persistence and decay.** The rows are messy (value is the underlying's notional, not the premium) and are ignored by standard vendors. Risk: many put rows are hedges of long stock by the same filer; net them. The published sample ends in 2006.
- **Data and timing.** `holdings_13f.parquet` where `put_call` is set; the same filer's stock rows; `known`.
- **Construction and variants.** Per stock: (calls − puts) notional over market cap across fast active filers, counting a put only where the filer holds no offsetting stock ("naked" put) and a call only where it is not a covered write (unknowable, so test both ways). Variants: changes against the previous quarter; count of filers; straddle holders (both sides) as a volatility signal for K-type conditioning.
- **Horizon / turnover / capacity.** 1-3 months; low; large.
- **Overlap.** None. A volatility forecast from the straddle variant would help size reversal signals.
- **Evidence.** Aragon, Martin (2012), "A unique view of hedge fund derivatives usage: Safeguard or speculation?", JFE: a tracking portfolio on disclosed option holdings earns 1.55% abnormal through quarter-end, sample 1999-2006 [v] ([RePEc](https://ideas.repec.org/a/eee/jfinec/v105y2012i2p436-456.html)).
- **Conviction / novelty.** 3 / high.

#### O5 · `filing_day_copycat` — the days after a skilled filer discloses

- **Thesis and mechanism.** When a well-followed manager's 13F shows a new position, copycat investors buy over the following days. There is abnormal volume and a positive return right after disclosure. For a daily book the tradable part is the first few sessions; published evidence finds little long-run benefit from copying.
- **Persistence and decay.** Attention-driven and recurring. Risk: the effect may be immediate (after-hours on the filing evening), in which case a next-close entry is late; test the gap against the day.
- **Data and timing.** 13F `known`; new positions = held now, absent in the previous filing; a point-in-time "followed" score per filer.
- **Construction and variants.** Score at `known`: new-position value over market cap, weighted by the filer's following. Proxies for following, all point in time: assets, concentration, past filing-day volume response in its new names, and counts of the filer's name in news metadata (crossover). Hold 3-10 sessions. Variants: exits and large cuts as the short side; fade after day 10.
- **Horizon / turnover / capacity.** 3-10 days, bunched around the four filing deadlines; fine.
- **Overlap.** O6, O7. The intraday round found a strong reaction to Form 4 purchases; this is the institutional analogue.
- **Evidence.** Brown, Schwarz, "Do Market Participants Care about Portfolio Disclosure? Evidence from Hedge Funds' 13F Filings", working paper [v for existence; effect sizes not checked] (SSRN 1683628).
- **Conviction / novelty.** 3 / high.

#### O6 · `best_ideas_conviction` — managers' largest active bets

- **Thesis and mechanism.** A manager's information is concentrated in a few positions; the rest of the book is there for diversification and liquidity. The position with the largest weight relative to what size and benchmark would imply is the best idea, and best ideas outperform the rest of the same book by about 3-4% a year. The other side is the diluted consensus.
- **Persistence and decay.** Managers cannot concentrate further because of risk limits and career risk, so the information stays under-expressed. Risk: 13F shows only long US positions; a top holding may be half of a pair.
- **Data and timing.** 13F holdings as of `known`; market caps.
- **Construction and variants.** Per filer, tilt = portfolio weight minus market-cap weight within its holdings, scaled by the stock's volatility; per stock, the count or sum of top-3 tilts across fast active filers, over the number of filers holding it. Variants: only filers with fewer than 100 positions; newly promoted best ideas; residualise on momentum (managers add to winners).
- **Horizon / turnover / capacity.** 1-3 months; 1-2% a day; large.
- **Overlap.** `mom_12_1` and quality; O12 (crowding) is the same object with the opposite sign in stress.
- **Evidence.** Antón, Cohen, Polk, "Best Ideas", working paper (SSRN 1364827) [v for existence; I could not confirm a journal version]; Cao, Chen, Goetzmann, Liang (2018), FAJ: undervalued stocks with high hedge-fund ownership earn 0.40% a month [v].
- **Conviction / novelty.** 3 / medium.

#### O7 · `skill_weighted_own` — judging stocks by who holds them

- **Thesis and mechanism.** A manager is skilled if his holdings resemble those of managers with good records. Turned around: a stock is attractive if it is held, and overweighted, by managers whose past picks did well. The measure pools information across thousands of portfolios, which no single filing shows.
- **Persistence and decay.** Computation-heavy and needs clean filer histories. Risk: skill estimates from 13F snapshots are noisy; shrink hard.
- **Data and timing.** 13F panel; for each filer, the trailing 12-quarter characteristic-adjusted return of its disclosed positions measured from each `known` date (so it is achievable).
- **Construction and variants.** Stock score = Σ over holders of (holder's tilt in the stock × holder's shrunk past alpha). Variants: skill measured only on new positions; skill by industry; exclude the stock's own contribution to each holder's record.
- **Horizon / turnover / capacity.** 1-3 months; low; large.
- **Overlap.** O6. Moderate with momentum.
- **Evidence.** Cohen, Coval, Pástor (2005), "Judging Fund Managers by the Company They Keep", JF [v] ([RePEc](https://ideas.repec.org/a/bla/jfinan/v60y2005i3p1057-1096.html)).
- **Conviction / novelty.** 2 / medium.

#### O8 · `short_term_inst_flow` — trading by high-turnover institutions

- **Thesis and mechanism.** Institutions that turn their books over quickly trade on short-lived information; their quarterly net buying predicts returns over the next quarters without reversal. Slow institutions' trades do not. The other side is the slow institutions and retail.
- **Persistence and decay.** The information is 45 or more days old when filed, yet published evidence finds it still predictive. Risk: stronger in small and growth stocks; expect a fraction in the top 1000.
- **Data and timing.** 13F; filer turnover from its own trailing four quarters (point in time).
- **Construction and variants.** Change in shares held by top-tercile-turnover filers over shares outstanding, from the two latest public quarters. Variants: fast minus slow net buying (disagreement between types); entries and exits only; drop the largest quasi-indexers.
- **Horizon / turnover / capacity.** 1-3 months; 1-2% a day; large.
- **Overlap.** `rx_own_press_hiturn_spread21` uses the same filers' returns; this uses their trades.
- **Evidence.** Yan, Zhang (2009), "Institutional Investors and Equity Returns: Are Short-term Institutions Better Informed?", RFS [v] ([RePEc](https://ideas.repec.org/a/oup/rfinst/v22y2009i2p893-924.html)); Bushee (2001), Contemporary Accounting Research, for the classification [v].
- **Conviction / novelty.** 3 / medium.

#### O9 · `breadth_change` — change in the number of holders

- **Thesis and mechanism.** When few investors can short, a stock with bad news loses holders: those who would be short simply leave. A fall in the breadth of ownership therefore signals that negative views are being kept out of the price. Falling breadth predicts low returns.
- **Persistence and decay.** Rests on short-sale constraints, which bind less in our universe than in the original sample. Risk: weak in large caps; the measure is mechanically related to momentum.
- **Data and timing.** 13F: count of filers holding the stock, over filers present in both quarters.
- **Construction and variants.** Change in breadth between the two latest public quarters, residualised on momentum and size. Variants: breadth among active filers only; interact with S9 (should work only where shorting is constrained).
- **Horizon / turnover / capacity.** 3-12 months; very low; large.
- **Overlap.** `mom_12_1`.
- **Evidence.** Chen, Hong, Stein (2002), "Breadth of ownership and stock returns", JFE: the bottom change-in-breadth decile underperforms the top by 6.38% over 12 months [v] ([RePEc](https://ideas.repec.org/a/eee/jfinec/v66y2002i2-3p171-205.html)).
- **Conviction / novelty.** 2 / medium.

#### O10 · `inst_persistence_flip` — institutional demand: with it for a quarter, against it for a year

- **Thesis and mechanism.** Institutions herd, and their buying persists for several quarters because mandates and flows are slow. That demand moves prices. Net institutional demand predicts returns positively over the next quarter and strongly negatively over the next year or more; stocks bought persistently for many quarters underperform. The other side early is the seller to the herd; later it is the herd itself.
- **Persistence and decay.** Career concerns make managers join the herd. Risk: long-horizon effects are hard to confirm on eight years.
- **Data and timing.** 13F aggregate shares held by all filers, eight or more quarters of history.
- **Construction and variants.** Fast leg: last quarter's change in aggregate institutional ownership (positive). Slow leg: minus the count of consecutive quarters of net buying, or minus the four-quarter cumulative change lagged one quarter. Variants: by filer type; on the short leg of other anomalies (institutions buy the overvalued leg).
- **Horizon / turnover / capacity.** 1 quarter and 1-2 years; very low; large.
- **Overlap.** `asset_growth`, long-term reversal style, momentum.
- **Evidence.** Edelen, Ince, Kadlec (2016), "Institutional investors and stock return anomalies", JFE [v] ([RePEc](https://ideas.repec.org/a/eee/jfinec/v119y2016i3p472-488.html)); Dasgupta, Prat, Verardo (2011), "Institutional Trade Persistence and Long-term Equity Returns", JF [v].
- **Conviction / novelty.** 2 / medium.

#### O11 · `flow_explained_return` — splitting a price move by whether holders' trading explains it

- **Thesis and mechanism.** If demand for individual stocks is inelastic, a quarter's return has two parts: the part matched by institutional net buying (price pressure, which decays over a year or two) and the rest (news, which does not). Standard momentum mixes them. The flow-matched part should continue while the flows persist and then reverse; the unmatched part should show clean continuation.
- **Persistence and decay.** Requires the full 13F cross-section and patience. Risk: buying and returns are jointly determined; the split is a statistical projection, and 13F misses retail, foreign and short positions.
- **Data and timing.** 13F aggregate change in shares per stock per quarter; quarterly returns; all as of `known`.
- **Construction and variants.** Each quarter, cross-sectional regression of the stock's return on aggregate institutional net buying over shares outstanding; fitted part F, residual U. Signal: +U over the last 2-4 quarters, −F lagged 2-6 quarters. Variants: use only flow-forced filers (those with large changes in total 13F value); use O2's holder pressure as the instrument for forced trading.
- **Horizon / turnover / capacity.** 3-12 months; very low; large.
- **Overlap.** `mom_12_1`, `mom_resid`; the split should improve both.
- **Evidence.** Lou (2012), "A Flow-Based Explanation for Return Predictability", RFS [v]; Gabaix, Koijen (2021), NBER WP 28967 [v]; Koijen, Richmond, Yogo (2024), REStud [v]. The stock-level split from 13F alone is [c].
- **Conviction / novelty.** 2 / high.

#### O12 · `hf_crowding_unwind` — crowded hedge-fund longs under funding stress

- **Thesis and mechanism.** Names held by many concentrated, leveraged funds earn a premium in calm times (they are best ideas) and are sold together when those funds lose money or funding tightens. Days-to-liquidate (aggregate fast-active holdings over daily volume) measures the exit queue. The signal is conditional: short crowded names only when the holders' own book is falling and volatility is rising.
- **Persistence and decay.** Crowding is the cost of sharing good ideas; it cannot be arbitraged away, only timed. Risk: the conditional sample is small (August 2015, early 2016, Q4 2018 in-sample); risk of fitting three episodes.
- **Data and timing.** 13F; volume; O2's holder-return series; VIX or HYG bars for the trigger.
- **Construction and variants.** Crowding = Σ fast-active holdings over 21-session average volume. Signal = −crowding × max(0, −holders' 5-session portfolio return z) × stress indicator. Variants: unconditional crowding as a risk factor to neutralise; comovement-based crowding (pairwise residual correlation among a filer cluster's holdings).
- **Horizon / turnover / capacity.** 1-10 days in stress, otherwise flat; fine.
- **Overlap.** O2 (the negative-holder leg), O6.
- **Evidence.** Sias, Turtle, Zykaj (2016), "Hedge Fund Crowds and Mispricing", Management Science: hedge-fund demand shocks predict returns positively and their portfolios are largely independent [v], which argues for conditioning; Khandani, Lo (2011) on August 2007 [m].
- **Conviction / novelty.** 2 / medium.

#### O13 · `activist_13d_drift` — after an activist's first 13D

- **Thesis and mechanism.** An activist 13D brings about a 7% abnormal return around filing, with no reversal over the following year, and the campaign then produces news (board seats, sale processes, buybacks) for months. For a next-close entry the question is the drift after day 0. The other side is holders who sell into the pop.
- **Persistence and decay.** Campaign outcomes are uncertain and slow. Risk: well known; the drift after the first day is modest and concentrated in campaigns that end in a sale. `KNOWN_ACTIVISTS` is hindsight and must not be used.
- **Data and timing.** `stakes_filings.parquet`: original 13D, `known`, `percent`, `flag_board`, `flag_sale`, `flag_strategic`, `flag_buyback`, `flag_deal` (exclude), `person_types`.
- **Construction and variants.** Event score at `known` for first-time 13Ds with any activist-intent flag and no deal flag; hold 63-252 sessions with decay. Variants: point-in-time filer record (mean return after its earlier 13Ds); stake increases in later amendments; target vulnerability from the companion area's fundamentals.
- **Horizon / turnover / capacity.** 3-12 months; very low; a handful of universe names a month.
- **Overlap.** None.
- **Evidence.** Brav, Jiang, Partnoy, Thomas (2008), "Hedge Fund Activism, Corporate Governance, and Firm Performance", JF [v] ([RePEc](https://ideas.repec.org/a/bla/jfinan/v63y2008i4p1729-1775.html)).
- **Conviction / novelty.** 3 / low (E-family in the catalogue, not built).

#### O14 · `stake_switch_exit` — 13G to 13D switches and block exits

- **Thesis and mechanism.** A holder who refiles from 13G (passive) to 13D has decided to seek influence: the same information as a new activist stake, with less attention because the holder was already known. The reverse switch and a drop below 5% mark the end of a campaign or of a conviction position. Evidence on returns after exits is thin; one study finds no abnormal negative returns after activist exits, so the short side is a test, not a prior.
- **Persistence and decay.** Switches are a few dozen a year and need the filing history per holder and target. Risk: tiny samples.
- **Data and timing.** `stakes_filings.parquet`: `switch`, `prev_schedule`, `below5`, `percent_last`, `known`.
- **Construction and variants.** +1 at a 13G→13D switch, held 63-126 sessions; −1 at a drop below 5% by a holder that had filed a 13D, held 21-63. Variants: percent change in amendments as a continuous signal; exits after a price run (profit taking) against exits after a loss (giving up).
- **Horizon / turnover / capacity.** 1-6 months; very low; small.
- **Overlap.** O13.
- **Evidence.** [c] for the switch (no dedicated paper found); Bebchuk, Brav, Jiang (2015), NBER WP 21227, on exits [v].
- **Conviction / novelty.** 2 / high.

#### O15 · `feb_13g_dump` — the annual 13G amendment season

- **Thesis and mechanism.** Passive 5% holders must amend their 13G within 45 days of year-end, so mid-February brings several thousand filings in a few days, each stating a holder's exact percentage. That is far more precise and more timely than 13F for the largest positions, and it arrives when attention is on earnings. Large increases by active institutional holders and large cuts should carry the same information as O8, weeks before the 13F cycle shows the whole picture.
- **Persistence and decay.** Volume of filings on the same days overwhelms manual readers. Risk: index managers file most of them, and their changes are flow-driven noise; filter by person type and by the filer's 13F behaviour.
- **Data and timing.** `stakes_filings.parquet` (13G/A, `percent`, `percent_last`, `person_types`, `known`).
- **Construction and variants.** Σ over non-index filers of the change in percent held since the filer's previous 13G for that stock, at `known`; hold 21-63 sessions. Variants: new 5% holders only; exits below 5%; quarter-month 13G filings (10% crossings are due within 10 days of the month end).
- **Horizon / turnover / capacity.** 1-3 months, concentrated in February; low; large.
- **Overlap.** O8.
- **Evidence.** [c].
- **Conviction / novelty.** 2 / high.

#### O16 · `activism_threat` — peers of targets and vulnerable firms

- **Thesis and mechanism.** After an activist targets one firm, similar firms respond to the threat: they raise payouts, cut costs and improve returns, and their valuations rise over the following quarters. Separately, institutional selling of a stock raises the chance it becomes a target, because a dispersed, exiting base is easier to win over. Both give a slow positive signal for firms that look like recent targets.
- **Persistence and decay.** The repricing follows real policy changes, which take quarters. Risk: an industry-level effect that neutralisation may remove; small.
- **Data and timing.** `stakes_filings.parquet` for campaigns; the text-peer graph; O8's institutional selling.
- **Construction and variants.** Peer mean over the top 10 text peers of an indicator "activist 13D in the last 252 sessions", times the stock's own vulnerability (low valuation and payout from the companion area, or recent net institutional selling). Variants: only campaigns that won a board seat.
- **Horizon / turnover / capacity.** 6-12 months; very low; large.
- **Overlap.** `value_composite`.
- **Evidence.** Gantchev, Gredil, Jotikasthira (2019), "Governance under the Gun", Review of Finance [v]; Gantchev, Jotikasthira (2018), "Institutional Trading and Hedge Fund Activism", Management Science [v].
- **Conviction / novelty.** 2 / medium.

#### O17 · `benchmark_intensity` — changes in benchmarked ownership

- **Thesis and mechanism.** A stock's weight across the benchmarks that managers are measured against creates inelastic demand for it: benchmarked managers hold it to limit tracking error whatever its price. A rise in that intensity raises the price now and lowers expected returns after. With our data the measurable part is the share held by index and closet-index filers.
- **Persistence and decay.** Demand is contractual. Risk: slow, small, and close to the size and index-membership effects.
- **Data and timing.** 13F: holdings by filers classified as quasi-indexers (very many positions, low turnover, weights close to market-cap weights); S&P 500 membership.
- **Construction and variants.** Minus the four-quarter change in the share of the company held by quasi-indexers. Variants: level (as lendable supply, positive for short-leg efficiency, see K7); around index additions (F2).
- **Horizon / turnover / capacity.** 6-12 months; very low; large.
- **Overlap.** Size, `net_issuance`.
- **Evidence.** Pavlova, Sikorskaya (2023), "Benchmarking Intensity", RFS [v] ([RePEc](https://ideas.repec.org/a/oup/rfinst/v36y2023i3p859-903..html)).
- **Conviction / novelty.** 2 / medium.

---

### F. Index events, supply events and calendar-driven flows

Each idea here has a trader who must act on a date and does not optimise the price. The intraday round tested several at the auction (`reports/intraday/r2_flows.md`); these are the multi-day, close-to-close versions.

#### F1 · `sp500_queue` — the eligibility queue for S&P 500 addition

- **Thesis and mechanism.** Additions are chosen from firms that meet published rules: US domicile, market cap above a stated minimum, positive GAAP earnings over the latest quarter and the latest four quarters, adequate float and liquidity. Most vacancies come from mergers and are filled within days. A large firm that has just become eligible, typically by turning its trailing four-quarter GAAP earnings positive, has a high chance of being the next name. Anticipatory buying lifts it before the announcement.
- **Persistence and decay.** The committee has discretion, so it is a probability, not a schedule. Risk: the announcement effect fell to 0.8% in the last decade, and migrations from the S&P 400 have close to none; the edge is in names outside all S&P indexes.
- **Data and timing.** Membership from `events_sp500.parquet` and the stored historical components; market cap, float proxy and GAAP earnings from fundamentals (crossover), as first reported.
- **Construction and variants.** Probability score for non-members: passes every rule × size rank among eligible non-members × recency of becoming eligible × sector under-representation against the index. Variants: only names not in the S&P 400 or 600 (needs those lists, W4); weight by expected index demand over volume.
- **Horizon / turnover / capacity.** 1-3 months; very low; large.
- **Overlap.** Size, momentum, profitability changes.
- **Evidence.** Greenwood, Sammon (2025), "The Disappearing Index Effect", JF: 7.6% in the 1990s, 0.8% in the last decade [v] ([RePEc](https://ideas.repec.org/a/bla/jfinan/v80y2025i2p657-698.html)). The queue model is [c].
- **Conviction / novelty.** 2 / medium.

#### F2 · `sp500_event_path` — from announcement to effective date and after

- **Thesis and mechanism.** Index funds trade at the close on the effective date; arbitrageurs buy at the announcement and sell to them. The path has three parts: a jump at the announcement (not capturable at the next close), drift to the effective date (now small), and a partial reversal after. Deletions are asymmetric: they fall into the effective date and recover over the following weeks, because the selling is forced and no one is benchmarked to hold them. The intraday round found deletions falling a further 40 bp from 15:30 to the close on the trade day.
- **Persistence and decay.** The deletion rebound persists because deleted names are small, falling and unloved. Risk: 16-30 events a year each side; many deletions are mergers (exclude) or leave our universe.
- **Data and timing.** `events_sp500.parquet`: `announced`, `known`, `effective`, `trade_day`, `reason`.
- **Construction and variants.** Deletions not caused by a merger: short from `known` to the trade-day close, long for 21-63 sessions after. Additions: short for 5-10 sessions after the effective date. Variants: scale by index demand over volume; skip additions that come from the S&P 400.
- **Horizon / turnover / capacity.** Days to 3 months; very low; small.
- **Overlap.** `rev_21d` (deletions are losers).
- **Evidence.** Chen, Noronha, Singal (2004), JF: permanent gain for additions, no permanent loss for deletions [v for citation]; Greenwood, Sammon (2025) [v]; in-house `r2_flows.md` M9a.
- **Conviction / novelty.** 2 / low (E16).

#### F3 · `index_share_rebal` — quarterly share-count rebalances

- **Thesis and mechanism.** Index providers update each member's share count on a schedule: large changes soon after they occur, small ones accumulated to the quarterly rebalance on the third Friday of March, June, September and December. Index funds then buy net issuers and sell net repurchasers in proportion to the change, at the close, whatever the price. The required trade is predictable weeks ahead from share counts filed with the SEC. Prices should drift in the direction of the trade before the date and partly reverse after, and the funds end up on the wrong side of issuance (buying issuers, which then underperform).
- **Persistence and decay.** The amounts per name are small and the calendar is fragmented, so it gets less attention than additions. Risk: for most names the change is a fraction of a percent of shares; the signal is concentrated in the few with large changes. Our share counts are cover-page figures with their own timing noise.
- **Data and timing.** EDGAR cover-page and balance-sheet share counts with filing dates (`fundamentals`, `fsds/class_shares.parquet`); S&P 500 membership; index-fund ownership share from 13F (O17's filers); the rebalance calendar.
- **Construction and variants.** Expected index trade over 21-session volume = (change in shares since the previous rebalance reference) × (quasi-indexer share of ownership) / volume. Long positive values for the 10 sessions before the rebalance; short them for 10 sessions after. Variants: only changes above 1% of shares; Russell's June reconstitution as a separate event; a longer short on issuers after the date (overlaps `net_issuance`).
- **Horizon / turnover / capacity.** 1-3 weeks, four times a year; low; fine.
- **Overlap.** `net_issuance` (gross 0.20) at the slow end; the dated flow is new.
- **Evidence.** Sammon, Shim (2025), "Index Rebalancing and Stock Market Composition: Do Index Funds Incur Adverse Selection Costs?", working paper (SSRN 5080459) [v for existence; I have not confirmed its numbers]. The pre- and post-date trade is [c].
- **Conviction / novelty.** 3 / high.

#### F4 · `russell_band_migration` — predicted moves across the Russell 1000/2000 line

- **Thesis and mechanism.** Russell ranks by market cap on a day in May and reconstitutes in late June. A stock that moves from the bottom of the 1000 to the top of the 2000 goes from a tiny weight in one benchmark to a large weight in another, so benchmarked and passive money must buy it; the reverse move is sold. Membership can be predicted from rank-day market caps and the banding rule. Our universe straddles the line.
- **Persistence and decay.** The most crowded index trade there is; much of the move now happens before rank day. Risk: decayed; one event a year, eight in-sample.
- **Data and timing.** `events_russell.parquet` (rank day, preliminary lists, effective date); market cap from fundamentals for all securities near the line, including non-members of our universe for ranking.
- **Construction and variants.** Predict membership from total market cap rank on rank day with the 2.5% cumulative-cap band; long predicted 1000→2000 movers and short 2000→1000 from rank day to the effective close; reverse for 10 sessions after. Variants: start one month before rank day using current ranks and distance to the line; scale by benchmark-weight change over volume.
- **Horizon / turnover / capacity.** 4-8 weeks, once a year; low; moderate.
- **Overlap.** Size.
- **Evidence.** Chang, Hong, Liskovich (2015), "Regression Discontinuity and the Price Effects of Stock Market Indexing", RFS [v].
- **Conviction / novelty.** 2 / low (E15).

#### F5 · `qend_window_dressing` — reported holdings and the turn of the quarter

- **Thesis and mechanism.** Managers who report holdings at quarter-end prefer to show winners and not losers. In the last sessions of a quarter they add to winners and drop losers; the pressure reverses in the first sessions of the next quarter. The other side is anyone providing liquidity to a trade with no information in it. The evidence is mixed: one study of daily institutional trades finds no window dressing and attributes year-end price inflation to a lack of selling.
- **Persistence and decay.** Agency-driven and recurring. Risk: disputed; if it exists it is small in liquid names.
- **Data and timing.** Quarter-to-date returns; institutional ownership from 13F; the calendar.
- **Construction and variants.** In the last 5 sessions of a quarter: long quarter-to-date winners and short losers, scaled by the share held by active filers. In the first 5 sessions of the next quarter: the reverse. Variants: fund fiscal year-ends (October, December) only; year-to-date returns in December.
- **Horizon / turnover / capacity.** 5 days, eight windows a year; fine.
- **Overlap.** `rev_21d`, `mom_12_1`, O1.
- **Evidence.** Lakonishok, Shleifer, Thaler, Vishny (1991), AER [v]; Agarwal, Gay, Ling (2014), RFS [v]; against: Hu, McLean, Pontiff, Wang (2014), RFS [v].
- **Conviction / novelty.** 2 / medium.

#### F6 · `tax_loss_owner_calendar` — tax-loss selling by owner type

- **Thesis and mechanism.** Investors realise losses before their tax year ends. Most mutual funds have an October fiscal year-end, so fund-held losers are sold in October and recover in November; individuals sell in December and the names recover in early January. The owner type tells which calendar applies to a stock.
- **Persistence and decay.** The tax code sets the dates. Risk: the fund effect was strongest right after the 1986 Act and faded; large caps show little January effect.
- **Data and timing.** Year-to-date returns (and distance below the 252-session high); the share held by mutual-fund-like 13F filers against retail (one minus institutional ownership, or the tick retail share).
- **Construction and variants.** From October 15 to 31: short year-to-date losers with high fund ownership; first half of November: long them. From December 10 to 31: short losers with high retail ownership; first 10 sessions of January: long. Variants: scale by the size of the loss and by turnover since the high (how many holders are under water, see P2).
- **Horizon / turnover / capacity.** 2-3 weeks, twice a year; low; large.
- **Overlap.** `rev_21d`, `hi52`, P2.
- **Evidence.** Gibson, Safieddine, Titman (2000), "Tax-Motivated Trading and Price Pressure", JFQA [v] ([RePEc](https://ideas.repec.org/a/cup/jfinqa/v35y2000i03p369-386_00.html)).
- **Conviction / novelty.** 2 / medium.

#### F7 · `tom_cash_reversal` — month-end cash needs

- **Thesis and mechanism.** Pension payments, salaries and fund distributions fall at month-end, and with multi-day settlement institutions must sell a few sessions before. The selling depresses prices ahead of the turn of the month and the proceeds, once paid out and reinvested, lift them after. Stocks held most by the institutions with these cash cycles should show the pattern most, and short-term reversal strategies should earn most across those days.
- **Persistence and decay.** Payment calendars do not move. Risk: the settlement cycle shortened in September 2017 (three days to two), which shifts the window and gives a natural test; the cross-sectional part of the published evidence is weaker than the market-level part.
- **Data and timing.** The calendar; 13F ownership by mutual-fund-like filers; returns.
- **Construction and variants.** (a) A reversal sleeve switched on only from four sessions before month-end to three after. (b) A cross-sectional tilt: short high fund-ownership names over sessions T−4 to T−1 and long over T to T+3, with the window shifted after September 2017. Variants: quarter-ends only; scale by the month's market return (rebalancing adds to it, see K12).
- **Horizon / turnover / capacity.** 3-8 days a month; fine.
- **Overlap.** `rev_5d` (it times it), C2 `dom_seasonality` (which would learn the same days without the story).
- **Evidence.** Etula, Rinne, Suominen, Vaittinen (2020), "Dash for Cash: Monthly Market Impact of Institutional Liquidity Needs", RFS [v; the exact day offsets were not in the abstract] (DOI 10.1093/rfs/hhz054); Harvey, Mazzoleni, Melone (2025), NBER WP 33554: rebalancing pressure moves next-day equity returns by 17 bp [v].
- **Conviction / novelty.** 3 / medium.

#### F8 · `comp_window_selling` — employee selling when the window reopens (crossover)

- **Thesis and mechanism.** Firms bar employees from trading from late in the quarter until a day or two after earnings. Stock compensation vests through the blackout and cannot be sold. When the window opens, employees sell what has built up, with no view on price. Firms with high stock-based compensation lose about 117 bp over the four days after the blackout ends. The other side is anyone buying in the days after earnings.
- **Persistence and decay.** The schedule is set by compliance policy and the sellers are diversifying, so the flow recurs every quarter. Risk: the window's exact start is firm-specific (typically the second or third session after the release); the result is from one working paper.
- **Data and timing.** Earnings dates (`known_best`); stock-based compensation from the cash-flow statement over market cap (companion area's fundamentals); Form 4 sales and Form 144 notices (`events.parquet`, `form_144`) as confirmation.
- **Construction and variants.** Score = −(trailing-year stock-based compensation / market cap), active from the second to the sixth session after the release. Variants: scale by the stock's run-up since the last window; exclude names with a large earnings surprise to separate it from drift; add a long leg in the last blackout week (no selling).
- **Horizon / turnover / capacity.** 4-5 days after each release; event-driven; large.
- **Overlap.** `ea_return`, `sue_rev` (control for the surprise).
- **Evidence.** Hartzmark, Solomon (2022), "Predictable Price Pressure", NBER WP 30688 [v: figure taken from the paper's summary as retrieved this session] ([RePEc](https://ideas.repec.org/p/nbr/nberwo/30688.html)).
- **Conviction / novelty.** 3 / high.

#### F9 · `convert_hedge_pressure` — convertible issuance and the hedgers' short (crossover)

- **Thesis and mechanism.** Convertible buyers are mostly arbitrage funds that short the stock against the bond on the pricing day. That short is a hedge, not a view, and it is large against daily volume. The intraday round found a 51 bp fall on day 0 across about 50 events a year. If the pressure is temporary the stock should recover part of it over the following days; if issuers time overvaluation it should not. The daily question is which holds after day 0.
- **Persistence and decay.** Risk: the published work shows the shorting and the liquidity effects, not a clean reversal; firms that buy back stock alongside the issue absorb the pressure themselves. Small sample.
- **Data and timing.** `events.parquet` offering rows and the convertible prospectus heads the intraday team identified (`r2_edgar` I14); `known`.
- **Construction and variants.** Long from the close of day 0 for 5-10 sessions, sized by issue size over market cap. Variants: only issues without a concurrent buyback; only where day-0 short volume (FINRA) spiked; the opposite sign for 63 sessions as a test of the timing story.
- **Horizon / turnover / capacity.** 1-2 weeks; event-driven; small.
- **Overlap.** `rev_1d` on a specific cause.
- **Evidence.** Choi, Getmansky, Tookes (2009), "Convertible bond arbitrage, liquidity externalities, and stock prices", JFE [v]; de Jong, Dutordoir, Verwijmeren (2011), JFE, on concurrent buybacks [v]. The post-day-0 recovery is [c].
- **Conviction / novelty.** 2 / medium.

#### F10 · `secondary_supply_recovery` — after a block of new supply

- **Thesis and mechanism.** A follow-on or secondary offering is priced at a discount and placed overnight; the stock falls to absorb the supply. Part of that fall is a liquidity concession that should come back over days; the rest is the information that insiders or the firm chose to sell. Pure resale offerings by holders (no new shares, no use of proceeds) carry more of the first and less of the second.
- **Persistence and decay.** Risk: issuers underperform for years (the new-issues puzzle), so the long is only a short window; `net_issuance` is weak here.
- **Data and timing.** `events.parquet`: `offering`, `resale_offering`, `shelf_registration`, with `known`, `role`.
- **Construction and variants.** Long for 3-10 sessions after an offering prices, sized by the day-0 drop; short from session 21 for six months for primary offerings. Variants: resale against primary; a fresh shelf registration as an overhang (short until the takedown).
- **Horizon / turnover / capacity.** Days, then months; event-driven; small.
- **Overlap.** `rev_5d`, `net_issuance`.
- **Evidence.** Loughran, Ritter (1995), "The New Issues Puzzle", JF [m]; Corwin (2003) on offer-day discounts [m]. The split by offering type is [c].
- **Conviction / novelty.** 2 / medium.

#### F11 · `div_paydate_drip` — dividend reinvestment on the pay date

- **Thesis and mechanism.** Dividend reinvestment plans buy the paying stock on the pay date, whatever the price. Stocks with high yields and high plan participation rise into the pay date and give it back after. The intraday round found the overnight part (12.5 bp, t 8.2) and saw it decay from 22 bp to 3.5 bp by 2019.
- **Persistence and decay.** Mechanical but clearly being arbitraged. Risk: decayed in-sample; the daily close-to-close version adds only the reversal leg.
- **Data and timing.** `dividends.parquet` `pay_date`, `cash_amount`; known from the declaration.
- **Construction and variants.** Long at the close before the pay date, sized by yield; short from the pay-date close for 3-5 sessions. Variants: by retail ownership; quarter-end pay dates when many funds also reinvest.
- **Horizon / turnover / capacity.** 1-5 days; event-driven; small.
- **Overlap.** Intraday A1.
- **Evidence.** Berkman, Koch (2017), "DRIPs and the Dividend Pay Date Effect", JFQA [v] ([RePEc](https://ideas.repec.org/a/cup/jfinqa/v52y2017i04p1765-1795_00.html)).
- **Conviction / novelty.** 2 / low.


---

### M. Daily signals from intraday and tick data (extending ix)

The ix round screened 116 signals. To avoid repeats, these were already tested there: retail order imbalance at 1, 5 and 20 days; the tick-rule order flow in four windows; the TRF share level, its 1-day jump and its 5-day change; odd-lot and block shares; trade size; the volume profile (first and last half-hour shares, auction share, Herfindahl); pre-market and after-hours volume shocks; realised variance, skewness, kurtosis, bipower jump share, jump counts, signed jump variation and downside semivariance share; intraday autocorrelation; the range shock; the overnight and intraday one-day returns; and the close against several VWAPs. None of the ideas below is one of those. Each either uses the 5-minute bars against an ETF, conditions a tested input on a second one, or accumulates a slot over months.

#### M1 · `slot_momentum` — momentum decomposed by time of day

- **Thesis and mechanism.** In our universe the twelve-month intraday return predicts and the overnight one does not (`mom_id_12m` gross 0.77 against −0.07). That matches Barardehi, Bogousslavsky and Muravyev: momentum is under-reaction to information revealed through trading, and trading happens in the day. The day is not uniform. The first half hour digests the overnight news and carries retail opening orders; the middle of the day is when institutions work parent orders on information; the last half hour and the auction carry index, ETF and rebalancing flow, and the ix round shows late-day returns reverse. So cumulative mid-session returns should predict best, the open less, and the close and auction slots should predict with the opposite sign.
- **Persistence and decay.** Needs years of intraday bars per stock; standard momentum data cannot see it. Risk: five slots and three horizons invite overfitting; fix the slots in advance (overnight, 09:30-10:00, 10:00-15:30, 15:30-16:00 continuous, auction).
- **Data and timing.** bars5 (2011-2021), the trade summary's opening and closing auction prints and `last_1530`. All slots but the last two are known by 15:30. The first full twelve-month signal is in 2012.
- **Construction and variants.** For each slot, the sum of log returns over sessions t−252 to t−21, over that slot's volatility; then a ridge combination fixed on 2012-2015 and checked on 2016-2019, or simply mid-session minus (close slot + auction slot). Variants: 63- and 126-session windows; industry-relative slot returns; slot returns on high-volume days only.
- **Horizon / turnover / capacity.** 1-3 months; 3-4% a day; large.
- **Overlap.** High with `mom_id_12m` (it should replace it), moderate with `mom_12_1`. The gain is the sign flip on the close slots.
- **Evidence.** Barardehi, Bogousslavsky, Muravyev, "What Drives Momentum and Reversal? Evidence from Day and Night Signals", working paper (SSRN 4069509) [v]; Lou, Polk, Skouras (2019), JFE [v]; Bogousslavsky (2021), JFE: mispricing factors do poorly at the end of the day [v]. I found no paper that builds the slot-level cross-sectional signal: [c] for the finer split.
- **Conviction / novelty.** 4 / high.

#### M2 · `semibeta_spread` — realised semibetas

- **Thesis and mechanism.** Beta can be split by the signs of the market's and the stock's high-frequency returns into four semibetas. Only two are priced: covariation when both the market and the stock fall earns a premium (true downside risk), and covariation when the market falls but the stock rises earns a discount (a hedge investors pay for). The two up-market semibetas are not priced. A book neutral to ordinary beta still holds a position in these two.
- **Persistence and decay.** A risk premium for bearing losses in bad times; it should persist. Risk: premia are slow and noisy on eight years, and semibetas correlate with volatility, which the evaluator neutralises.
- **Data and timing.** bars5 for the stock and SPY, buckets 0-71 for a 15:30-safe version; 21- to 63-session sums of signed cross-products.
- **Construction and variants.** β^N = Σ r⁻_i r⁻_m / Σ r_m², β^{M−} = −Σ r⁺_i r⁻_m / Σ r_m² (and the two up-market ones for control). Signal: z(β^N) − z(β^{M−}), residualised on beta and volatility. Variants: 15- against 5-minute returns; sector-ETF semibetas; daily-return semibetas over 252 sessions as a no-intraday baseline.
- **Horizon / turnover / capacity.** 1 month; 2-4% a day; large.
- **Overlap.** `bab`, `ivol`, V2. The claim is that it survives beta and volatility neutralisation.
- **Evidence.** Bollerslev, Patton, Quaedvlieg (2022), "Realized semibetas: Disentangling 'good' and 'bad' downside risks", JFE 144(1) [v] (DOI 10.1016/j.jfineco.2021.05.056).
- **Conviction / novelty.** 3 / high.

#### M3 · `jump_overnight_beta` — betas on jumps and on the overnight return

- **Thesis and mechanism.** Investors can hedge small continuous market moves by trading; they cannot hedge jumps and overnight gaps. A stock's sensitivity to market jumps and to overnight market moves carries a premium; its sensitivity to continuous intraday moves does not. The first two can differ a lot from ordinary beta for stocks with event or global exposure.
- **Persistence and decay.** A premium for unhedgeable risk. Risk: slow; estimates are noisy because market jumps are few.
- **Data and timing.** bars5 for stock and SPY; opening auction prints and previous closes for overnight returns; a jump threshold on SPY 5-minute returns (for example above 3 local standard deviations).
- **Construction and variants.** Jump beta = regression of the stock's 5-minute return on SPY's over jump intervals in the last 252 sessions; overnight beta = regression of overnight returns over 252 sessions. Signal: each, residualised on the ordinary beta. Variants: macro-release intervals only (links to R2); downside jumps only.
- **Horizon / turnover / capacity.** 1-3 months; 1-2% a day; large.
- **Overlap.** `bab` with the opposite sign in part; M2.
- **Evidence.** Bollerslev, Li, Todorov (2016), "Roughing up beta", JFE 120(3) [v] (DOI 10.1016/j.jfineco.2016.02.001); Hendershott, Livdan, Rösch (2020), JFE: beta is priced positively overnight and negatively intraday [v].
- **Conviction / novelty.** 2 / high.

#### M4 · `basket_footprint_rev` — reversal of moves that arrived with the basket

- **Thesis and mechanism.** When an ETF or index basket is traded, every member moves in the same five-minute intervals, in proportion to its weight, whatever its own news. That part of the day's return is non-fundamental and should revert as liquidity providers unwind. A move that arrived in intervals when the sector was quiet is the stock's own news and should not. Daily data cannot tell them apart: two stocks with the same daily return and the same daily beta can differ completely in this respect. The intraday path can.
- **Persistence and decay.** ETF ownership raises volatility and comovement with partial reversal; the supply of basket flow keeps growing with passive assets. Risk: at 5 minutes a stock's sensitivity to its sector is mostly true common news; the separation relies on the excess over its normal beta.
- **Data and timing.** bars5 for each stock and for SPY and its sector SPDR (and SMH, KRE, XBI, XOP, XRT, ITB for those industries); a stock-to-ETF map from trailing return correlation among the eleven SPDRs. Buckets to 71 for a 15:30-safe signal.
- **Construction and variants.** Each day, regress the stock's 5-minute returns on the ETF's; today's ETF-explained return minus what the trailing 63-session beta would predict is the excess basket component B; the rest of the day's residual is I. Signal: −B (revert) and, as a second leg, +I on above-normal volume (continue). Variants: weight by the ETF's abnormal volume that day; the day's intraday R² against its 63-session mean as the conditioning variable for `rev_1d`; days near index rebalances.
- **Horizon / turnover / capacity.** 1-5 days; 15-25% a day unsmoothed; good in liquid names. Cost lever: use it to gate the reversal family, not as a separate book.
- **Overlap.** `rev_1d`, `rx_stat_lagbeta_ind` (which bets the other way on industry returns at one day). The split by path is new.
- **Evidence.** Ben-David, Franzoni, Moussawi (2018), "Do ETFs Increase Volatility?", JF [v]; Da, Shive (2018), "Exchange traded funds and asset return correlations", European Financial Management [v]; Baltussen, van Bekkum, Da (2019), JFE [v]. Neither measures it with intraday paths: the construction is [c]. Catalogue A17.
- **Conviction / novelty.** 3 / high.

#### M5 · `retail_herding_split` — two kinds of retail buying

- **Thesis and mechanism.** Retail order imbalance predicts positive returns on average because retail investors, in aggregate, buy dips and supply liquidity to institutions. Attention-driven retail herding is the opposite: when many small investors pile into the same name on the same day, the price overshoots and the stock loses about 4.7% over the next 20 days in the Robinhood data. The plain imbalance averages the two. They can be separated by context: buying on a down day with a normal retail share is liquidity supply; buying on an up day with a spike in the retail share of volume and in trade count is herding. The decay of `ix_retail_oib_*` after 2016 may be the second kind growing.
- **Persistence and decay.** Risk: the sub-penny classifier flags about a third of retail trades and mis-signs a quarter; the split uses the retail share (less sensitive to signing) to compensate.
- **Data and timing.** Trade summary `retail_oib_1530`, `retail_volume_share`, `n_trades`, odd-lot share; returns. The `_1530` fields are known at close t.
- **Construction and variants.** Herding score = z of retail volume share against its 63-session mean × positive part of retail imbalance × indicator of an up day; signal = −(5-session sum). Liquidity-supply score = retail imbalance on days with a below-normal retail share and a negative return; signal = +. Variants: add Wikipedia attention spikes (crossover) to the herding trigger; names with high `max5`.
- **Horizon / turnover / capacity.** 1-4 weeks; 6-8% a day; good.
- **Overlap.** `ix_retail_oib_1530_5` (the parent), `max5`, `abn_trades`.
- **Evidence.** Boehmer, Jones, Zhang, Zhang (2021), JF [v]; Barber, Huang, Odean, Schwarz (2022), "Attention-Induced Trading and Returns: Evidence from Robinhood Users", JF [v] ([RePEc](https://ideas.repec.org/a/bla/jfinan/v77y2022i6p3141-3190.html)); Barber, Huang, Jorion, Odean, Schwarz (2024), JF, on misclassification [v]. The split is [c].
- **Conviction / novelty.** 3 / medium.

#### M6 · `abs_retail_imbalance` — the size of the internalised imbalance as a liquidity-cost gauge

- **Thesis and mechanism.** Wholesalers internalise retail orders that offset institutional demand: when institutions are selling, wholesalers let retail buy from them. The internalised retail imbalance therefore moves inversely to institutional flow, and its absolute size measures how hard institutions are leaning on a stock, that is, its institutional liquidity cost. Stocks with persistently large absolute imbalances are costly for institutions to trade and earn a liquidity premium of about 3% a year.
- **Persistence and decay.** A liquidity premium; institutions that need immediacy will keep paying it. Risk: a characteristic, slow, and partly the size and illiquidity styles.
- **Data and timing.** Trade summary `retail_oib` (use ranks), known at t+1.
- **Construction and variants.** 63-session mean of |retail imbalance|, residualised on size, volatility and turnover; positive sign. Variants: 252 sessions; the change in it (a liquidity shock, negative first, see M9).
- **Horizon / turnover / capacity.** 3-12 months; very low; large.
- **Overlap.** `amihud_chg`, liquidity style.
- **Evidence.** Barardehi, Bernhardt, Da, Warachka (2025), "Institutional Liquidity Costs, Internalized Retail Trade Imbalances, and the Cross-Section of Stock Returns", JFQA 60(8) [v] (DOI 10.1017/S0022109025000043).
- **Conviction / novelty.** 2 / high.

#### M7 · `jump_drift` — under-reaction to jump returns

- **Thesis and mechanism.** A large discrete price change marks the arrival of information. Investors under-react to it: stocks with positive jump returns keep outperforming those with negative ones for one to three months, and overnight jumps drift most, because fewer investors are present to process them. The ix round tested jump counts and jump share (unsigned) and found nothing; this is the signed jump return, accumulated.
- **Persistence and decay.** It is post-earnings drift generalised to all information events, without needing to know the event. Risk: overlaps the earnings and news alphas; the test is the non-earnings remainder.
- **Data and timing.** bars5; opening auction prints for overnight gaps. Jump = a 5-minute or overnight return beyond about 4 local standard deviations (time-of-day adjusted). Jumps before 15:30 are known at close t.
- **Construction and variants.** Sum of signed jump returns over the last 21-63 sessions, scaled by volatility. Variants: overnight jumps only; exclude sessions within a day of an earnings release; jumps on high volume; jumps without a same-interval ETF move (idiosyncratic, links to M4).
- **Horizon / turnover / capacity.** 1-3 months; 3-5% a day; large.
- **Overlap.** `ea_return`, `sue_rev`, `frog` (which penalises jumpy momentum; this says the jumps themselves drift, so check the sign carefully against it).
- **Evidence.** Jiang, Zhu (2017), "Information shocks and short-term market underreaction", JFE 124(1) [v] (DOI 10.1016/j.jfineco.2016.06.006); Jiang, Li, Wang (2021), "Pervasive underreaction", JFE [v]; Savor (2012), JFE: information-accompanied shocks drift, others reverse [v].
- **Conviction / novelty.** 3 / medium.

#### M8 · `auction_dislocation_lag` — multi-day reversal of closing-auction price impact

- **Thesis and mechanism.** Closing auctions absorb index, ETF and end-of-day institutional orders, about 10% of volume by 2019. Their price impact reverses over three to five days, not overnight only. The ix round measured the same-close version (`ix_vwap_slip_last30`, gross 2.76) and noted that nobody can compute it before the auction. The lagged version, yesterday's and the day before's dislocation, is computable, and ix reports that the signal keeps about 30% of its IC at one day of delay. That remainder is a legitimate alpha.
- **Persistence and decay.** Auction volume keeps growing with passive assets, and liquidity providers in the auction are few. Risk: part of the same-close number is bounce, which does not persist to day 2; expect a small edge.
- **Data and timing.** Trade summary `close_auction_price`, `vwap_last30`, `last_regular`, `close_auction_volume`, `close_auction_share`; known at t+1, which is exactly the lag this signal wants.
- **Construction and variants.** −[log(auction price / last-30-minute VWAP)] from sessions t−1 to t−3, decayed, weighted by the auction's share of volume against its 63-session norm. Variants: auction price against the last pre-auction trade (pure auction impact); rebalance days only (third Fridays, month-ends); a 15:30-execution variant that adds day t's 15:00-15:30 move.
- **Horizon / turnover / capacity.** 2-5 days; 15-20% a day; good. Cost lever: combine with the reversal family through the optimiser.
- **Overlap.** `rev_close_vwap` (gross 1.29), `rev_1d`.
- **Evidence.** Jegadeesh, Wu (2022), "Closing auctions: Nasdaq versus NYSE", JFE 143(3) [v] (DOI 10.1016/j.jfineco.2021.12.003); Bogousslavsky, Muravyev (2023), "Who trades at the close?", Journal of Financial Markets [v for citation]; in-house `ix.md`.
- **Conviction / novelty.** 3 / medium.

#### M9 · `hf_liquidity_shock` — liquidity shocks measured intraday

- **Thesis and mechanism.** When a stock's liquidity worsens, investors under-react to what that implies for its required return and for the information that caused it; the stock keeps falling for up to six months. Our library's `amihud_chg` has the sign that agrees (gross −0.24 as defined, so +0.24 flipped) but uses the daily Amihud ratio, which is noisy. A price-impact estimate from 5-minute bars is far more precise day by day.
- **Persistence and decay.** Risk: liquidity shocks coincide with volatility shocks and bad news; the claim is about what remains after `ivol` and `rev_5d`.
- **Data and timing.** bars5: per day, the slope of |5-minute return| on the square root of dollar volume (or signed return on tick-signed volume using `ofi_tick`), buckets to 71.
- **Construction and variants.** −(mean impact over the last 21 sessions / mean over the previous 252 − 1). Variants: the Abdi-Ranaldo spread from minute bars in place of impact (already built for the cost model); spread from quotes once a daily panel exists (W9).
- **Horizon / turnover / capacity.** 1-6 months; 2-3% a day; large.
- **Overlap.** `amihud_chg`, `ivol`.
- **Evidence.** Bali, Peng, Shen, Tang (2014), "Liquidity Shocks and Stock Market Reactions", RFS: 0.70-1.20% a month, continuation up to six months [v] (DOI 10.1093/rfs/hht074).
- **Conviction / novelty.** 2 / medium.

#### M10 · `informed_intensity` — a learned measure of informed trading

- **Thesis and mechanism.** On days when an informed trader accumulates, volume, volatility and order-flow patterns differ from normal days in ways a classifier can learn. Bogousslavsky, Fos and Muravyev train one on the days activists were buying before their 13D (disclosed in the filing's transaction schedule). The fitted "informed trading intensity" then marks, for any stock-day, whether a price move is likely informed. Informed moves should continue and uninformed ones revert, so the measure is a gate for the whole reversal family.
- **Persistence and decay.** Needs labelled informed days, which few have. Risk: our 13D table does not hold the parsed 60-day transaction schedules (they are in the filing text and would need parsing); a weaker label is "the 20 sessions before a first 13D". A model, with the overfitting risk that brings.
- **Data and timing.** Labels from `stakes_filings.parquet` (and, as a second label set, sessions before Form 4 open-market purchases from the companion area). Features: abnormal volume, range, TRF share, block share, order-flow imbalance, auction share, short-volume ratio, all from tables we hold. Walk-forward training only.
- **Construction and variants.** A gradient-boosted classifier, retrained yearly on past years; output p_it. Signals: the day's return times (2p − 1) as continuation or reversal; or −p × loser indicator. Variants: train on pre-merger-announcement days (`events.parquet` tender offers) as a third label set.
- **Horizon / turnover / capacity.** 1-10 days; as the reversal family; good.
- **Overlap.** `rev_volume_5d`, `rx_news_rev1_nonews` (which use volume and news as crude versions of the same gate).
- **Evidence.** Bogousslavsky, Fos, Muravyev (2024), "Informed Trading Intensity", JF 79(2) [v] (DOI 10.1111/jofi.13320); Collin-Dufresne, Fos (2015), JF: standard illiquidity measures fall on days activists buy [v].
- **Conviction / novelty.** 3 / high.

#### M11 · `vwap_twap_accum` — volume-weighted against time-weighted price

- **Thesis and mechanism.** A buyer working a large order trades more when the price is rising against him and at the times he is active, so the day's volume concentrates at higher prices than the simple time average: VWAP sits above TWAP. A persistent positive gap over several days marks patient accumulation that the close-to-close return understates. The ix round found the tick-rule order flow weak; this measures the same thing through where volume traded, which does not depend on signing trades.
- **Persistence and decay.** Risk: momentum-ignition and volume-follows-volatility effects produce the same gap without any informed buyer; may be a restatement of `clv_5d`.
- **Data and timing.** bars5 volume and VWAP per bucket, buckets to 71.
- **Construction and variants.** (VWAP − TWAP) / (high − low) per day, averaged over 5-10 sessions. Variants: the correlation of bucket volume with bucket return over 21 sessions; mid-session buckets only (M1's informed slot).
- **Horizon / turnover / capacity.** 1-2 weeks; 8-10% a day; good.
- **Overlap.** `clv_5d`, `rev_close_vwap`, `ix_ofi_1530_1`.
- **Evidence.** [c].
- **Conviction / novelty.** 2 / medium.

#### M12 · `dark_inst_shock` — off-exchange volume that is not retail

- **Thesis and mechanism.** The TRF share mixes wholesaler-internalised retail flow with institutional dark-pool and block trading. `ix_trf_chg1_1530` shows a jump in the total predicts a positive next day. We can subtract the sub-penny retail part and ask which component carries it. A jump in the non-retail part means institutions chose to trade away from lit markets that day, which they do when they are large and patient; uninformed size trades dark, informed urgency trades lit.
- **Persistence and decay.** Risk: the sub-penny rule misses retail trades executed at round prices, so the "non-retail" remainder still holds retail flow; the ix effect was concentrated in 2019.
- **Data and timing.** Trade summary `trf_volume_share_1530`, `retail_buy_volume_1530`, `retail_sell_volume_1530`, `volume_1530`, `block_volume_share`. Known at close t.
- **Construction and variants.** Non-retail TRF share = TRF share − retail volume share; its jump against the 63-session mean, in place of the total. Second signal: the day's return times that jump, negated (dark-heavy moves revert). Variants: lit-share jump on a large move as continuation.
- **Horizon / turnover / capacity.** 1-3 days; 15% a day; good.
- **Overlap.** `ix_trf_chg1_1530` (parent).
- **Evidence.** In-house `ix.md`; Reed, Samadi, Sokobin (2020), JFQA, on venue choice and information [v]. The decomposition is [c].
- **Conviction / novelty.** 2 / medium.

#### M13 · `quiet_range_run` — runs of compressed range

- **Thesis and mechanism.** `ix_range_shock_e` buys names whose range today is small against their own norm (gross 1.67, one-day horizon, no persistence). I found no published source for it. Two readings predict different extensions. If it is an attention effect (wide-range days draw retail buyers and the stock is then overpriced), then several quiet days in a row should be worth more than one, and the signal should persist. If it is volatility-timing by liquidity providers, it should not. Testing the run length settles which, and the multi-day version would have far lower turnover.
- **Persistence and decay.** Risk: the parent is negative in 2019 and half its P&L variance is the volatility style.
- **Data and timing.** bars5 high and low to bucket 71; the parent's inputs.
- **Construction and variants.** −(mean log range over the last 3-5 sessions against the 63-session mean); count of consecutive sessions with range below the 20th percentile of its own history. Variants: conditional on normal or high volume (absorption); conditional on no news.
- **Horizon / turnover / capacity.** 2-5 days; 8-12% a day; good.
- **Overlap.** `ix_range_shock_e`, `ivol`, `max5`.
- **Evidence.** In-house only: [c].
- **Conviction / novelty.** 2 / low.

---

### P. Price paths: momentum, reversal, technicals and pairs

The library is dense here (momentum in six forms, reversal in a dozen, PCA and cointegration residuals). These are the price-path ideas it lacks.

#### P1 · `ma_distance` — distance between short and long moving averages

- **Thesis and mechanism.** The ratio of a 21-session to a 200-session moving average measures how far the recent price is from its long-run anchor. Investors anchored on the long average under-react when the short one pulls away. It predicts returns beyond momentum and the 52-week high, mostly on the long side.
- **Persistence and decay.** Anchoring is a stable bias. Risk: `hi52` is nearly dead here (gross 0.08); this may be the same.
- **Data and timing.** Total-return index; known at close t.
- **Construction and variants.** log(MA21 / MA200), over 252-session volatility. Variants: 10/100 and 50/200; VWAP-based averages; residualised on `mom_12_1`.
- **Horizon / turnover / capacity.** 1-3 months; 2-3% a day; large.
- **Overlap.** `mom_12_1`, `hi52`, `mom_resid`.
- **Evidence.** Avramov, Kaplanski, Subrahmanyam (2021), "Moving average distance as a predictor of equity returns", Review of Financial Economics 39(2): value-weighted hedge alphas around 9% a year [v] (DOI 10.1002/rfe.1118).
- **Conviction / novelty.** 2 / low.

#### P2 · `vshape_overhang` — unrealised gains and losses of the holders

- **Thesis and mechanism.** Holders are more likely to sell a position the further it is from their purchase price in either direction, not only when it is a gain. Stocks whose holders sit on large unrealised gains or large unrealised losses face selling pressure now and outperform next month as it passes. The plain capital-gains overhang captures only the gain side. Both need an estimate of the holders' cost basis, built from turnover and past prices; our daily VWAP is a better purchase price than the close.
- **Persistence and decay.** A trading habit of individuals and of funds. Risk: published Sharpe is high but strongest in small, retail-held stocks; the gain side overlaps momentum.
- **Data and timing.** Daily VWAP, volume, shares outstanding (split-adjusted) over 3-5 years.
- **Construction and variants.** Turnover-decayed weights over past sessions give the share of holders who bought at each day's VWAP. Gain overhang = Σ weights × positive part of (P − cost)/P; loss overhang likewise. Signal: gain overhang − c × loss overhang, where the loss overhang is negative (c about 0.2 in the paper; test). Variants: plain overhang; windows of 1, 3 and 5 years; around tax dates (F6).
- **Horizon / turnover / capacity.** 1 month; 2-4% a day; large.
- **Overlap.** `mom_12_1`, `hi52`, `rev_21d`.
- **Evidence.** An (2016), "Asset Pricing When Traders Sell Extreme Winners and Losers", RFS 29(3): 0.5-1% a month [v] (DOI 10.1093/rfs/hhv060); Grinblatt, Han (2005), JFE [v]. Catalogue C7 (overhang only).
- **Conviction / novelty.** 3 / medium.

#### P3 · `info_day_momentum` — momentum from the days that carried information

- **Thesis and mechanism.** Returns on days with news and heavy trading are information; investors under-react to them and they continue. Returns on quiet days are mostly liquidity noise and partly revert. A twelve-month return that adds the two with equal weight dilutes the signal. Weighting each day's return by whether information arrived should give a cleaner momentum, and the quiet-day sum should enter with a zero or negative sign.
- **Persistence and decay.** Risk: `frog` works here with the opposite emphasis (smooth paths beat jumpy ones, gross 0.59), so the two must be reconciled: `frog` counts the signs of days, this weights by volume and news. They may both hold (many informative small days) or conflict.
- **Data and timing.** Daily returns, abnormal volume, earnings and 8-K dates, Benzinga article flags (crossover).
- **Construction and variants.** Σ over t−252..t−21 of r × w, with w = 1 on days in the top third of the stock's own volume or with a news flag; a second sum over the other days. Signal: first sum minus λ × second. Variants: earnings days only (close to `ea_return` cumulated over four quarters); industry-relative returns.
- **Horizon / turnover / capacity.** 1-3 months; 3% a day; large.
- **Overlap.** `mom_12_1`, `frog`, `ea_return`, M7.
- **Evidence.** Jiang, Li, Wang (2021), JFE [v]; Savor (2012), JFE [v]; Llorente, Michaely, Saar, Wang (2002), RFS [v]; Chan (2003), JFE [v for citation]. No paper builds the weighted twelve-month signal that I could verify: [c].
- **Conviction / novelty.** 3 / medium.

#### P4 · `hi52_cross_event` — the first cross of a 52-week extreme

- **Thesis and mechanism.** When a price passes its 52-week high or low for the first time in a while, volume spikes: the level is a reference point at which limit orders and attention cluster. Returns after either cross are positive. The level-based `hi52` in the library barely works; the event of crossing, with its volume, is a different object.
- **Persistence and decay.** Risk: well known to technical traders; in large caps probably small.
- **Data and timing.** Daily high, low, close, volume.
- **Construction and variants.** Event: close above the prior 252-session high after at least 21 sessions without one, with volume above 1.5 times normal; hold 5-21 sessions. The same for lows (also long, per the paper; test). Variants: intraday touch without a close above (failed breakout, short).
- **Horizon / turnover / capacity.** 1-4 weeks; event-driven; large.
- **Overlap.** `hi52`, `mom_12_1`, `abn_volume`.
- **Evidence.** Huddart, Lang, Yetman (2009), "Volume and Price Patterns Around a Stock's 52-Week Highs and Lows: Theory and Evidence", Management Science 55(1) [v] (DOI 10.1287/mnsc.1080.0920).
- **Conviction / novelty.** 2 / low.

#### P5 · `unfilled_gap_drift` — overnight gaps that hold

- **Thesis and mechanism.** The intraday round found that gaps on earnings and news keep going through the day while gaps without news fade. An overnight gap that the day's trading does not fill, on high volume, is the market confirming the news. Without any news feed, "gap held on volume" identifies information events, and the drift after them is the daily continuation of the same finding.
- **Persistence and decay.** Risk: mostly earnings days, so mostly `ea_return`; the increment is the non-earnings events and the fill-ratio weighting.
- **Data and timing.** Opening auction price (not the daily open: the README notes they differ on 13-52% of sessions), close, VWAP, volume.
- **Construction and variants.** z of the overnight gap × (1 − fill ratio) × abnormal volume, where fill ratio = share of the gap reversed by the close; summed over 21 sessions with decay. Variants: exclude earnings sessions; require the close beyond the opening price; gaps that filled completely as a reversal signal.
- **Horizon / turnover / capacity.** 1-4 weeks; 4-6% a day; large.
- **Overlap.** `ea_return`, M7 (overnight jumps), `mom_id_12m`.
- **Evidence.** In-house intraday summary (patterns 1 and 2); Jiang, Zhu (2017) [v]. The fill-ratio form is [c].
- **Conviction / novelty.** 3 / medium.

#### P6 · `share_class_spread` — two classes of one company

- **Thesis and mechanism.** Two share classes with the same cash-flow rights should trade at a stable ratio set by the value of the vote and by liquidity. Deviations come from index events, class-specific buybacks and one-sided flow, and they close. The universe holds both classes of about 15-25 companies at a time; the panel keeps only one line of each and never pairs them, so this spread is unused.
- **Persistence and decay.** The pairs are well known and tight; deviations are small (tens of basis points) but frequent, and the risk is close to zero. Risk: capacity is tiny and the short side's class can be hard to borrow; a real change in the vote's value (a control contest) moves the ratio for good.
- **Data and timing.** `security_master.parquet` share-class FIGIs and `fsds/class_map.parquet` to find pairs; clean bars for both lines.
- **Construction and variants.** z-score of the log price ratio against its 63-session mean; trade the spread, dollar-neutral within the pair. Variants: use the 15:30 snapshot for both legs; widen bands around index rebalances; classes with different economic rights excluded by hand.
- **Horizon / turnover / capacity.** 1-10 days; small book, perhaps 1-2% of gross; low capacity.
- **Overlap.** `rx_stat_coint` excludes same-company pairs. None.
- **Evidence.** Practitioner knowledge; [c] for our universe.
- **Conviction / novelty.** 3 / medium.

#### P7 · `basket_partial_coint` — a stock against a sparse peer basket

- **Thesis and mechanism.** `rx_stat_coint` (gross 1.28) trades one-to-one cointegrated pairs. Two upgrades are standard and untested here. First, hedge each stock with a small basket chosen across all our graphs (text, named competitors, holder overlap), so the residual is cleaner than against one partner. Second, allow the spread to have a permanent part: partial cointegration splits it into a random walk and a mean-reverting component and trades only the second, so a real divergence does not sit in the book as a growing loss.
- **Persistence and decay.** The same liquidity-provision premium as the parent. Risk: the rx round found that OU scores and hedged residuals of peer spreads added nothing over plain reversal; cointegration was the exception, so this stays close to it.
- **Data and timing.** Log total-return indices; candidate partners from the rx graphs; re-fit every 21 sessions.
- **Construction and variants.** Elastic-net regression of the stock's log price on up to 5 candidates over 252 sessions; Kalman filter with a random-walk and an AR(1) state; signal = −AR(1) state over its deviation, for names where the AR(1) share of variance exceeds a floor. Variants: basket from text peers only; half-life gate at 2-20 sessions as in the parent.
- **Horizon / turnover / capacity.** 1-3 weeks; 4-8% a day; large.
- **Overlap.** `rx_stat_coint`, `rev_resid_5d`.
- **Evidence.** Clegg, Krauss (2018), "Pairs trading with partial cointegration", Quantitative Finance [m]. Catalogue A12.
- **Conviction / novelty.** 2 / low.

#### P8 · `salience_tk` — salient past returns and prospect-theory value

- **Thesis and mechanism.** Investors judge a stock by its return history as a gamble. Two versions: they overweight the days on which the stock's return stood out most from the market's (salience), and they value the whole distribution with loss aversion and probability weighting (prospect theory). Stocks whose salient days were up-days, or whose history looks attractive under prospect theory, are overbought and earn low returns.
- **Persistence and decay.** Stronger where arbitrage is limited and sentiment high. Risk: in large caps both are weak and close to `max5` and reversal.
- **Data and timing.** Daily returns and market returns over a month (salience) and monthly returns over five years (prospect theory).
- **Construction and variants.** Salience: covariance between salience weights and the stock's daily returns over 21 sessions, negated. Prospect value: Tversky-Kahneman value of the 60 monthly market-adjusted returns, negated. Variants: within the retail-heavy tercile only.
- **Horizon / turnover / capacity.** 1 month; 5-8% a day (salience), very low (prospect); large.
- **Overlap.** `max5`, `rev_21d`, `ix_rskew_e_21`.
- **Evidence.** Cosemans, Frehen (2021), "Salience theory and stock prices", JFE 140(2) [v]; Barberis, Mukherjee, Wang (2016), "Prospect Theory and Stock Returns", RFS 29(11) [v].
- **Conviction / novelty.** 2 / low.

---

### V. Volatility, tails and higher moments

`ivol` (gross 0.94), `max5`, `bab` and the realised kurtosis and skewness alphas cover the standard set. These add tail persistence, co-moments and vol-of-vol.

#### V1 · `left_tail_mom` — persistence of left-tail losses

- **Thesis and mechanism.** A stock that has had large losses recently keeps underperforming. Investors under-react to bad news that arrives as tail events, and the stocks concerned are costly to short, so the adjustment is slow. Left-tail risk measured by the value-at-risk or expected shortfall of the last year's daily returns predicts lower returns, more so for retail-held and low-attention names.
- **Persistence and decay.** Limits to arbitrage on the short side. Risk: correlated with `ivol` and with being a momentum loser.
- **Data and timing.** 252 sessions of daily returns.
- **Construction and variants.** Minus the absolute mean of the worst 5% of daily returns in the last 252 sessions, residualised on total volatility and 12-1 momentum. Variants: 1% tail; 126 sessions; industry-relative returns; the right tail as a control (should be `max5`).
- **Horizon / turnover / capacity.** 1 month; 1-2% a day; large.
- **Overlap.** `ivol`, `mom_12_1`, `max5`.
- **Evidence.** Atilgan, Bali, Demirtas, Gunaydin (2020), "Left-tail momentum", JFE 135(3) [v] (DOI 10.1016/j.jfineco.2019.07.006).
- **Conviction / novelty.** 3 / medium.

#### V2 · `downside_tail_beta` — downside beta, tail beta and coskewness

- **Thesis and mechanism.** Investors care about losses that come when the market falls. Stocks that fall more in down markets (downside beta), that load on the market-wide tail-risk factor, or that add negative skewness to a portfolio (coskewness) should earn a premium over stocks with the same ordinary beta. Published premia are 4-6% a year each.
- **Persistence and decay.** Risk premia; they should persist but pay slowly and reverse in crashes. Risk: all three are noisy at the stock level and weak in large caps; the evaluator's beta and volatility neutralisation leaves only the asymmetric part, which is the point but is small.
- **Data and timing.** Daily returns, 252-504 sessions; market return; for tail beta, the monthly cross-sectional Hill estimator of daily returns below the 5th percentile.
- **Construction and variants.** (a) Downside beta minus beta; (b) loading on innovations in the cross-sectional tail index over 60 months; (c) minus coskewness with the market over 252 sessions. Use the average rank. Variants: intraday version is M2.
- **Horizon / turnover / capacity.** 3-12 months; under 1% a day; large.
- **Overlap.** `bab`, M2.
- **Evidence.** Ang, Chen, Xing (2006), "Downside Risk", RFS: about 6% a year [v]; Kelly, Jiang (2014), "Tail Risk and Asset Prices", RFS: 5.4% a year [v]; Harvey, Siddique (2000), JF: 3.6% a year [v].
- **Conviction / novelty.** 2 / medium.

#### V3 · `vol_of_vol` — uncertainty about risk

- **Thesis and mechanism.** Stocks whose volatility is itself unstable are preferred by investors with ambiguity-seeking or lottery tastes, are overpriced, and underperform by about 8% a year in the original (option-implied) measure. A realised version from our 5-minute bars is feasible: the dispersion of daily realised volatilities.
- **Persistence and decay.** Risk: the published measure uses implied volatility; the realised version is closer to `ivol` and `ix_rkurt` (which has the opposite sign here: high kurtosis buys).
- **Data and timing.** Daily realised volatility from bars5 (buckets to 71), 63-126 sessions.
- **Construction and variants.** Minus the standard deviation of log daily realised volatility over 63 sessions (a scale-free vol-of-vol). Variants: from 5-session Parkinson blocks on daily bars (catalogue G5); residualised on `ivol`.
- **Horizon / turnover / capacity.** 1 month; 1-2% a day; large.
- **Overlap.** `ivol`, `ix_rkurt_e_21`, `ix_rv_e_21`.
- **Evidence.** Baltussen, van Bekkum, van der Grient (2018), "Unknown Unknowns: Uncertainty About Risk and Stock Returns", JFQA 53(4) [v] (DOI 10.1017/S0022109018000480).
- **Conviction / novelty.** 2 / low (G5).

#### V4 · `exp_idio_skew` — expected idiosyncratic skewness

- **Thesis and mechanism.** Investors pay for a small chance of a large gain. What matters is expected skewness, and past realised skewness predicts it badly. A cross-sectional model of future skewness on past volatility, past skewness, momentum, turnover and industry does better; stocks with high expected skewness earn about 1% a month less.
- **Persistence and decay.** A preference, not an error. Risk: mostly a small-cap and `ivol` effect.
- **Data and timing.** Daily returns for 60 months; predictors known at each month-end.
- **Construction and variants.** Each month, regress realised idiosyncratic skewness over the next 60 months on predictors from 60 months earlier (walk-forward); the fitted value for today is the signal, negated. Variants: 12-month horizon for more data; add realised skewness from 5-minute bars as a predictor.
- **Horizon / turnover / capacity.** 1-12 months; under 1% a day; large.
- **Overlap.** `ivol`, `max5`, `ix_rskew_e_21`.
- **Evidence.** Boyer, Mitton, Vorkink (2010), "Expected Idiosyncratic Skewness", RFS 23(1) [v] (DOI 10.1093/rfs/hhp041).
- **Conviction / novelty.** 2 / low.

#### V5 · `jump_prob_premium` — predicted idiosyncratic jumps

- **Thesis and mechanism.** A large part of a stock's annual return arrives on a few jump days. Holding a stock through a period when a jump is likely is risky and cannot be diversified by an arbitrageur with limited positions, so such periods carry a premium. Jump probability is predictable from the earnings calendar, recent volatility and past jump frequency; a weekly long-short on it earns about 9% a year.
- **Persistence and decay.** Compensation for event risk. Risk: it is largely the earnings-announcement premium, which is in the catalogue (E1) and belongs to the companion area; the non-earnings part is the test.
- **Data and timing.** Past jumps (daily returns beyond 3 standard deviations, or M7's intraday jumps); expected earnings dates; volatility; scheduled events from `events.parquet`.
- **Construction and variants.** A walk-forward logit for "a jump in the next 5 sessions"; signal = fitted probability. Variants: remove the earnings-window dummy and keep the rest; upside-only jump model.
- **Horizon / turnover / capacity.** 1 week; 10% a day; large.
- **Overlap.** Any earnings-premium alpha; `ivol` with the opposite sign.
- **Evidence.** Kapadia, Zekhnini (2019), "Do idiosyncratic jumps matter?", JFE 131(3): 9.4% a year, 8.1% four-factor alpha [v] (DOI 10.1016/j.jfineco.2018.08.014).
- **Conviction / novelty.** 2 / medium.

#### V6 · `bac_smax` — betting against correlation and scaled MAX

- **Thesis and mechanism.** Low-beta's premium has two candidate sources: leverage constraints (which load on the correlation part of beta) and lottery demand (which loads on the volatility part). Splitting beta into correlation and volatility separates them. Long low-correlation and short high-correlation stocks within volatility groups isolates the first; MAX scaled by volatility isolates the second.
- **Persistence and decay.** Risk: `bab` is weak here (gross 0.43) and the book is beta- and volatility-neutral already, so little may be left.
- **Data and timing.** Five years of 3-session overlapping returns for correlation; one year of daily returns for volatility.
- **Construction and variants.** Minus the correlation with the market, ranked within volatility quintiles. Variants: correlation with the first principal component; correlation with the sector ETF.
- **Horizon / turnover / capacity.** 1-3 months; under 1% a day; large.
- **Overlap.** `bab`, `max5`.
- **Evidence.** Asness, Frazzini, Gormsen, Pedersen (2020), "Betting Against Correlation", JFE [m]. Catalogue H2.
- **Conviction / novelty.** 2 / low.

#### V7 · `overnight_var_share` — where a stock's variance arrives

- **Thesis and mechanism.** Some stocks get most of their variance overnight (news, global exposure), others intraday (trading, flow). Overnight variance cannot be traded through, so it should carry a premium (M3 makes the beta version of this claim). A high overnight share also means the daily close-to-close signals for that stock are mostly news and should be treated as momentum-like, while a low share means they are mostly flow and reversal-like.
- **Persistence and decay.** Risk: as a standalone premium this is speculative; its firmer use is as the conditioning variable in K-type interactions.
- **Data and timing.** Opening auction prints and closes, 126 sessions.
- **Construction and variants.** Overnight variance / total variance over 126 sessions, residualised on volatility and size; positive sign. Variants: ex-earnings sessions; as an interaction with `rev_5d` (reverse less where the share is high).
- **Horizon / turnover / capacity.** 3-12 months; under 1% a day; large.
- **Overlap.** `tug_21d`, `mom_on_12m`.
- **Evidence.** Bollerslev, Li, Todorov (2016) for the overnight premium [v]; the variance-share form is [c].
- **Conviction / novelty.** 2 / medium.


---

### C. Seasonality and the calendar

The library has one seasonality alpha, the Heston-Sadka same-calendar-window signal (`seasonality`, gross 1.27, net −0.05 at 10% daily turnover), and `div_month` (gross −0.26). Daily-frequency seasonality has not been built. These signals turn over fast by nature. Their natural use is as a timing tilt inside the optimiser: they tell the book which day to do a trade it was going to do anyway, which costs nothing extra.

#### C1 · `weekday_seasonality` — the same weekday, year after year

- **Thesis and mechanism.** A stock that has done relatively well on Mondays tends to keep doing relatively well on Mondays. The published same-calendar-month effect has a day-of-week counterpart of similar strength. Candidate causes are investors who trade on a fixed weekly cycle (payroll-linked plans, weekly rebalancers, funds with weekly dealing), so that the same flows meet the same stocks on the same day, and mood-related demand for particular kinds of stock (C4, C5). The other side is liquidity providers who do not condition on the weekday.
- **Persistence and decay.** The flows are institutional routine. Risk: the signal for Monday and for Tuesday are different cross-sections, so unsmoothed turnover is near 100% a day; the gross edge per day must be judged on its own and harvested through trade timing.
- **Data and timing.** Daily total returns from 2004; known days ahead.
- **Construction and variants.** Score at close t = the stock's mean industry-relative return on the weekday of t+1, over the past 2-5 years, skipping the last 4 weeks; shrink toward zero by its standard error. Variants: overnight and intraday parts separately; exclude earnings sessions; holiday-shortened weeks dropped; pooled through characteristics (C7) to cut noise.
- **Horizon / turnover / capacity.** 1 day; very high as a book, zero incremental as a timing tilt; large.
- **Overlap.** `seasonality` (different frequency, low correlation expected); S13, C4, C5 are special cases.
- **Evidence.** Keloharju, Linnainmaa, Nyberg (2016), "Return Seasonalities", JF 71(4): about 13% a year for the monthly version, with daily and day-of-week versions [v for the paper; the daily result is from memory] (DOI 10.1111/jofi.12398); Bogousslavsky (2016), "Infrequent Rebalancing, Return Autocorrelation, and Seasonality", JF [v].
- **Conviction / novelty.** 4 / high.

#### C2 · `dom_seasonality` — the same trading day of the month

- **Thesis and mechanism.** Many flows run on a monthly clock: retirement-plan contributions around the 1st and 15th, pension and annuity payments at month-end, systematic savings plans on a fixed day, monthly index and model-portfolio rebalances, dividend reinvestment. Each flow goes into a specific set of funds and so into a specific set of stocks. A stock's relative return on, say, the second trading day of the month should therefore repeat.
- **Persistence and decay.** As C1. Risk: twelve observations a year per day-of-month cell, so estimates are noisy; pool neighbouring days and count from both ends of the month.
- **Data and timing.** Daily returns; the trading calendar.
- **Construction and variants.** Score at close t = mean industry-relative return on the same trading-day-of-month as t+1 (counted from the start for days 1-10, from the end for the last 10), over the past 24-60 months, skipping the last month. Variants: a ±1-day kernel; turn-of-month days only; quarter-end months separately; interact with fund ownership (F7's story predicts where it is strongest).
- **Horizon / turnover / capacity.** 1 day; as C1.
- **Overlap.** `seasonality` (it is a finer cut of the same idea and may explain why the monthly version turns over so much); F7.
- **Evidence.** Keloharju, Linnainmaa, Nyberg (2016) [v]; Etula et al. (2020) for the flow story [v]. The stock-level day-of-month form is [c].
- **Conviction / novelty.** 3 / high.

#### C3 · `seasonal_reversal` — the other months

- **Thesis and mechanism.** If a stock's expected return is high in one calendar month for non-risk reasons, it must be low in others, or its average return would be too high. Empirically seasonalities are offset by reversals that sum to about zero over the year: a stock with high historical returns in the other eleven months has a low expected return this month. That points to temporary mispricing, and gives a second signal from the same history with a much slower-moving input.
- **Persistence and decay.** Risk: the other-months average is close to the stock's long-run mean return, so it loads on long-term reversal and value.
- **Data and timing.** Ten years of daily returns.
- **Construction and variants.** Minus the mean return over the non-matching 21-session windows of years 2-10 (everything `seasonality` leaves out), combined with `seasonality` as (same − other). Variants: years 2-5 against 6-10; residualised on the long-term reversal style.
- **Horizon / turnover / capacity.** 1 month; lower than the parent, perhaps 3-5% a day; large.
- **Overlap.** `seasonality` (complement), long-term reversal style.
- **Evidence.** Keloharju, Linnainmaa, Nyberg (2021), "Are return seasonalities due to risk or mispricing?", JFE 139(1) [v] (DOI 10.1016/j.jfineco.2020.07.009). Mentioned in `docs/research_ideas.md` (its item C9), not built.
- **Conviction / novelty.** 3 / medium.

#### C4 · `mood_beta` — sensitivity to recurring mood swings

- **Thesis and mechanism.** Aggregate investor mood rises and falls on a calendar: up into Fridays and holidays and in January and March, down on Mondays and in September and October. Stocks differ in how much they respond. A stock's "mood beta", its sensitivity to the market's return in past mood periods, predicts its relative return in future mood periods of the same kind and its reversal in the opposite kind.
- **Persistence and decay.** Risk: a behavioural story with several free choices (which periods count); the weekday version is close to C1 pooled through one number.
- **Data and timing.** Daily returns, 3-5 years.
- **Construction and variants.** Regress the stock's Friday and Monday returns on the market's over the past 3 years; the slope difference is the weekday mood beta. Long high mood beta into Fridays and pre-holiday sessions, short into Mondays. Variants: month-level mood beta (January and March against September and October) as a monthly tilt.
- **Horizon / turnover / capacity.** 1 day, twice a week; fine as a tilt.
- **Overlap.** C1, C5, `bab` (mood beta correlates with beta; neutralise).
- **Evidence.** Hirshleifer, Jiang, Meng DiGiovanni (2020), "Mood beta and seasonalities in stock returns", JFE 137(1) [v] (DOI 10.1016/j.jfineco.2020.02.003).
- **Conviction / novelty.** 2 / medium.

#### C5 · `spec_weekday_tilt` — speculative stocks on Mondays and Fridays

- **Thesis and mechanism.** Speculative stocks (volatile, lottery-like, unprofitable, young) do well on Fridays and badly on Mondays. For anomalies whose short leg is speculative, Monday accounts for more than all of the long-short return; for those whose long leg is speculative, Friday does. Our `ivol` and `max5` alphas short speculative names, so they should earn on Mondays and give back on Fridays.
- **Persistence and decay.** Mood and weekend short-covering (S13) are the proposed causes; both recur. Risk: published in 2018 on data to 2013; cheap to trade, so possibly reduced.
- **Data and timing.** A speculative score known before the day: the rank mean of `ivol`, `max5` and unprofitability.
- **Construction and variants.** At Thursday's close, long the speculative score into Friday; at Friday's close, short it into Monday. Equivalent overlay: scale `ivol` and `max5` up into Mondays and down into Fridays. Variants: pre-holiday sessions treated as Fridays; the first session after a holiday as a Monday.
- **Horizon / turnover / capacity.** 1 day, twice a week; fine.
- **Overlap.** `ivol`, `max5` (it times them), C1, C4.
- **Evidence.** Birru (2018), "Day of the week and the cross-section of returns", JFE 130(1) [v] (DOI 10.1016/j.jfineco.2018.06.008).
- **Conviction / novelty.** 3 / medium.

#### C6 · `ea_seasonal_quarter` — earnings seasonality (crossover)

- **Thesis and mechanism.** Many firms earn much more in one quarter of the year than in the others (retailers in the holiday quarter, for example). That is known years ahead, yet firms earn abnormally high returns when they announce their seasonally strong quarter, and analysts' forecasts are too low for it. Investors seem to anchor on the more recent, weaker quarters.
- **Persistence and decay.** A recency bias. Risk: overlaps the earnings-announcement premium and whatever the companion area builds on earnings; the conditioning on seasonal rank is the increment.
- **Data and timing.** Quarterly earnings as first reported (fundamentals) for five years; expected announcement dates.
- **Construction and variants.** Earnings rank = average rank of this fiscal quarter's earnings (scaled by assets) among the four quarters over the past five years. Long high-rank names from 5 sessions before the expected date to 5 after. Variants: revenue seasonality; only firms with stable seasonality (same peak quarter in four of five years); hold the full announcement month.
- **Horizon / turnover / capacity.** 1-3 weeks around each announcement; low; large.
- **Overlap.** `seasonality` (which may be capturing part of this through same-month returns; test whether it survives excluding announcement windows), `sue_rev`.
- **Evidence.** Chang, Hartzmark, Solomon, Soltes (2017), "Being Surprised by the Unsurprising: Earnings Seasonality and Stock Returns", RFS 30(1) [v] (DOI 10.1093/rfs/hhw044).
- **Conviction / novelty.** 3 / medium.

#### C7 · `factor_seasonality` — seasonality at the industry and style level

- **Thesis and mechanism.** Most of the stock-level seasonality comes from seasonal patterns in the factors and industries the stock belongs to. Our `seasonality` alpha is industry-neutral, so the industry part is thrown away, and the style part is estimated one noisy stock at a time. Estimating the seasonality of industry and characteristic portfolios and mapping it back to stocks through their memberships and exposures should be both stronger and smoother.
- **Persistence and decay.** As the parent. Risk: an industry-level bet, to be evaluated market-neutral like `mom_ind_12_1`; fewer independent bets.
- **Data and timing.** Industry (SIC2) returns from 2004; the risk model's daily style factor returns.
- **Construction and variants.** (a) For each industry, the mean return of the coming 21-session window in years 2-10; each stock inherits it (`neutral="market+style"`). (b) The same for each style factor's return; stock score = Σ exposure × factor seasonal. Variants: the weekday and day-of-month versions of both (pools C1 and C2 across stocks); text-cluster industries.
- **Horizon / turnover / capacity.** 1 month for (a) and (b), 1 day for the daily versions; large.
- **Overlap.** `seasonality`, `mom_ind_12_1`.
- **Evidence.** Keloharju, Linnainmaa, Nyberg (2016) [v].
- **Conviction / novelty.** 3 / medium.

---

### L. Lead-lag and relationships: new link types

The rx round covered eight graphs and two bets on each. Its findings narrow what is worth proposing: slow propagation works along specific links once own momentum is removed; customer momentum, connected-stock reversal, news-linked momentum, geographic lead-lag and large-to-small lead-lag are absent; shock filters and OU scores add nothing. So the ideas here are new edge types for the same toolkit (`relations.from_edges`, `peer_mean`, the `_xown` orthogonalisation), plus one use of an existing graph's structure.

#### L1 · `analyst_coaction_graph` — shared analysts recovered from the timing of broker actions (crossover)

- **Thesis and mechanism.** Shared analyst coverage is the strongest known link for momentum spillover: it earns 1.68% a month and subsumes industry, customer, supplier, geographic and technology momentum. An analyst who covers two firms transmits news about one into estimates for the other, slowly. We have no analyst database, but an analyst's coverage list leaves a trace: a broker's rating and target changes for the names one analyst covers tend to be published on the same day (a sector note, a post-earnings round of updates). Counting, per broker, how often two stocks receive actions on the same day recovers the coverage clusters.
- **Persistence and decay.** The published factor needs I/B/E/S; building it from action timing is a private route to the same graph. Risk: broker-wide target resets on a market move link everything to everything; drop days when a broker acts on too many names. `rx_event_pt_sic_21` already parses these actions, so the plumbing exists.
- **Data and timing.** Analyst-action items in the Benzinga archive (`data/clean/benzinga/news.parquet`, `known` date): broker name, ticker, date (metadata only, no text reproduced). The broker name is not extracted today: `rx/_event_build.py` only classifies the action type, so a parser for the leading broker name is needed, with a hand-kept alias table for broker spellings. A count through 2019 finds roughly 15,000 to 40,000 items a year from 2011 whose title opens with a name followed by an action verb (thin before 2011), so the graph is usable from about 2012. Graph from trailing 24 months, rebuilt monthly, known at each month-end.
- **Construction and variants.** Edge weight between i and j = Σ over brokers of same-day co-action counts / √(n_i n_j), keeping days when the broker acted on at most about 15 names; top 10 neighbours. Signal: peer mean of 21- to 126-session residual returns, orthogonalised to own momentum. Variants: peers outside own SIC2; propagate peers' net target changes instead of returns; weight brokers by how few names they act on per day.
- **Horizon / turnover / capacity.** 1 month; 3% a day; large.
- **Overlap.** `rx_sim_txt_mom_combo_xown`, `rx_comp_sym_mom_12_1_xown`. The published claim is that this link subsumes the others, so it should rank at or above them.
- **Evidence.** Ali, Hirshleifer (2020), "Shared analyst coverage: Unifying momentum spillover effects", JFE 136(3) [v] (DOI 10.1016/j.jfineco.2019.10.007). The recovery of coverage from action timing is [c].
- **Conviction / novelty.** 4 / high.

#### L2 · `foreign_ops_leadlag` — multinationals and the markets they sell into

- **Thesis and mechanism.** A US company with a quarter of its sales in Japan is exposed to Japanese demand, but its US investors watch US news. Returns of the relevant foreign markets, weighted by the firm's geographic sales, predict its return; the published effect is 0.8% a month. Investors under-use information that sits outside their usual frame. We hold geographic segment revenue from XBRL and daily bars for country and region ETFs, which also trade in US hours, so the foreign return is known at our close.
- **Persistence and decay.** Segment geography is reported in inconsistent labels ("EMEA", "Asia Pacific", country names), which deters systematic use. Risk: the label mapping is laborious; country ETFs embed US-hours market beta, so use the ETF's return net of SPY.
- **Data and timing.** `data/clean/sec/fsds/segments.parquet` (geography members, revenue, `known`); country and region ETF daily bars from the clean bars (checked in the security master: EWJ, EWG, EWU, EWC, EWW, EWY, EWT, EWZ, FEZ, EEM and EFA from 2004, FXI from late 2004, VGK from 2005, MCHI from 2011, INDA from 2012; UUP from 2007 for the dollar); the 2-digit SIC of the firm for an industry-matched variant.
- **Construction and variants.** Foreign signal = Σ_regions sales share × the region ETF's SPY-hedged return over the last 5-21 sessions; residualise on the stock's own return and on its industry. Variants: currency ETFs for a pure FX leg; foreign-industry returns where a sector-specific foreign ETF exists; foreign share above 20% only.
- **Horizon / turnover / capacity.** 1-4 weeks; 5-8% a day; large.
- **Overlap.** `rx_fund_pmom12_1_fm` (macro-beta peers) partly. Otherwise none.
- **Evidence.** Huang (2015), "Thinking Outside the Borders: Investors' Underreaction to Foreign Operations Information", RFS 28(11) [v] (DOI 10.1093/rfs/hhv039); Finke, Weigert (2017), Review of Finance: over 10% a year in 22 countries [v].
- **Conviction / novelty.** 4 / high.

#### L3 · `stake_nav_leadlag` — companies that own listed stakes

- **Thesis and mechanism.** Some universe companies hold large positions in other listed companies: parents with listed subsidiaries, holding companies, insurers with concentrated equity books, firms left with a stake after a spin-off or a deal. The holder's value moves with the stake's price one for one, yet its stock is priced by investors who follow its operating business. This is the "complicated firm" effect with an exact, daily, observable input. The holder should lag the value of what it holds.
- **Persistence and decay.** Stub mispricings have persisted for months in famous cases because the arbitrage needs the short and patience. Risk: a few dozen holders at a time; I found no published predictability test.
- **Data and timing.** `stakes_filings.parquet` where the filer maps to a universe security (13D or 13G filed by an operating company); `holdings_13f.parquet` for filers that are themselves universe companies (insurers, holding companies); percent and shares as of `known`.
- **Construction and variants.** Stake return contribution = Σ_stakes (stake value / holder market cap) × the stake's residual return over 1-21 sessions; signal = that minus the holder's own same-window residual return, for holders whose stakes exceed 5% of their market cap. Variants: propagation only (do not subtract own return); the whole disclosed 13F book for insurers; stub z-score for stakes above 30% of market cap.
- **Horizon / turnover / capacity.** 1-20 days; small book; low capacity.
- **Overlap.** `rx_sim_pc_other126`.
- **Evidence.** Cohen, Lou (2012), "Complicated firms", JFE: 118 bp a month [v]; Mitchell, Pulvino, Stafford (2002), "Limited Arbitrage in Equity Markets", JF [v]; Lamont, Thaler (2003), JPE [v]. The lead-lag from disclosed stakes is [c].
- **Conviction / novelty.** 3 / high.

#### L4 · `board_interlock` — firms that share directors

- **Thesis and mechanism.** A director on two boards carries information, practices and contacts between them. Firms with well-connected boards earn higher returns (4.68% a year between the most and least central), and informed traders do better in firms with connected boards. For propagation, a shared director means two firms make correlated decisions (the same advisers, similar capital policies, sometimes the same deals) that outsiders do not link, so one firm's news should say something about the other's.
- **Persistence and decay.** The graph is tedious to assemble and absent from standard factor libraries. Risk: the propagation claim is my own; the centrality premium is the documented part.
- **Data and timing.** `data/clean/sec/insider_owners.parquet`: reporting-owner identifiers with the director flag, per issuer, from Form 3/4/5 filings since 2006; a person is a director of an issuer from the first filing with the flag until two years after the last. Known at each filing's acceptance.
- **Construction and variants.** Edges between issuers sharing a current director; (a) centrality (degree, eigenvector) as a slow characteristic, positive; (b) peer mean of 21- to 126-session residual returns and of earnings-day returns, orthogonalised to own. Variants: edges outside own SIC2; officer-director links (an executive of A on B's board) weighted higher.
- **Horizon / turnover / capacity.** 1-12 months; low; large.
- **Overlap.** `rx_own_*` slightly (investor-nominated directors).
- **Evidence.** Larcker, So, Wang (2013), "Boardroom centrality and firm performance", JAE 55(2-3) [v]; Akbas, Meschke, Wintoki (2016), "Director networks and informed traders", JAE [v]. Propagation is [c].
- **Conviction / novelty.** 2 / high.

#### L5 · `common_blockholder` — firms that share a 5% holder

- **Thesis and mechanism.** The 13F holder graph produced the best alpha of the rx round. 13D and 13G filings define a sharper version of the same link: the two firms share a holder with more than 5% of each. Such holders are concentrated and often active; their gains, losses and decisions bear on all their large positions at once, and the filings include holders outside 13F (individuals, families, foreign and private entities).
- **Persistence and decay.** Risk: index managers hold 5% of nearly everything, so they must be removed or the graph is the market; after that the graph is sparse.
- **Data and timing.** `stakes_filings.parquet`, `stakes.holders_asof(date)`; drop filers holding 5% stakes in more than about 50 universe names.
- **Construction and variants.** Edge weight = Σ over shared non-index holders of the product of their percentages; signal as `rx_own_press_peer21_orth` on this graph. Variants: 13D filers only (active holders); propagate activism events (a holder's win at one firm).
- **Horizon / turnover / capacity.** 1-4 weeks; 5% a day; moderate (sparse).
- **Overlap.** `rx_own_press_peer21_orth` (test the increment), O2.
- **Evidence.** In-house `own.md`; Gao, Moulton, Ng (2017), "Institutional ownership and return predictability across economically unrelated stocks", J. Financial Intermediation: over 19 bp a week [v] ([RePEc](https://ideas.repec.org/a/eee/jfinin/v31y2017icp45-63.html)).
- **Conviction / novelty.** 3 / medium.

#### L6 · `two_hop_peers` — peers of peers

- **Thesis and mechanism.** If information takes weeks to travel one link, it should take longer to travel two, and fewer investors will connect the endpoints. A stock's second-order neighbours (peers of its text peers that are not themselves its peers; customers of its customers) are less obviously related and less likely to be covered by the same analyst. Their returns should predict with a longer lag and a weaker but less arbitraged effect.
- **Persistence and decay.** Risk: second-order neighbourhoods are large and close to the industry; without a tight cut the signal is industry momentum.
- **Data and timing.** The rx graphs (text, named competitors, partners), squared with first-order neighbours and the stock itself removed; `relations.topk_graph` to re-cut.
- **Construction and variants.** A² minus A minus I, top 10 by path weight; peer mean of 63- to 252-session residual returns, orthogonalised to own momentum and to first-order peer momentum. Variants: mixed paths (text then holder); paths that leave the SIC2.
- **Horizon / turnover / capacity.** 1-3 months; 2-3% a day; large.
- **Overlap.** `rx_sim_txt_mom_combo_xown` (must add beyond it).
- **Evidence.** [c].
- **Conviction / novelty.** 2 / medium.

#### L7 · `competition_centrality` — being named as a competitor

- **Thesis and mechanism.** A firm that many other firms name as a competitor in their 10-Ks is exposed to competitive shocks from many directions; such firms earn up to 9% a year more. The rx round built exactly this graph and used it for return propagation. The count of inbound mentions, a property of the graph and not of returns, has not been used.
- **Persistence and decay.** A risk story (competition risk) or neglect of a hard-to-see exposure. Risk: in-degree is strongly related to size and industry; the test is within size and industry.
- **Data and timing.** The named-competitor edges from `rx/_comp_build.py` (per-filing, point in time).
- **Construction and variants.** Number of distinct firms naming i as a competitor in their latest 10-K, residualised on size and industry. Variants: in-degree minus out-degree (named by others but naming few); change in in-degree over a year; mentions from outside the SIC2.
- **Horizon / turnover / capacity.** 3-12 months; very low; large.
- **Overlap.** Size; `rx_comp_*` use the same graph for a different bet.
- **Evidence.** Eisdorfer, Froot, Ozik, Sadka (2022), "Competition Links and Stock Returns", RFS 35(9) [v] (DOI 10.1093/rfs/hhab133).
- **Conviction / novelty.** 3 / medium.

#### L8 · `segment_conglomerate` — complicated firms from reported segments

- **Thesis and mechanism.** A firm in several industries is harder to value than a single-industry firm, and its price lags the returns of the pure plays in its industries. `rx_sim_pc_other126` estimates the industry mix by regression on returns (gross 0.79). XBRL segment revenue gives the mix directly and point in time, which is the published construction.
- **Persistence and decay.** Limited attention to segment footnotes. Risk: segment names are free text and need mapping to industries; the rx version may already capture most of it.
- **Data and timing.** `fsds/segments.parquet` business-segment revenue with `known`; a mapping from segment names to SIC2 via text match against pure-play firms' descriptions.
- **Construction and variants.** Pseudo-conglomerate return = Σ segment share × the return of single-segment firms in that industry over 21-126 sessions, minus the firm's own. Variants: firms with at least two segments above 20%; operating-income weights.
- **Horizon / turnover / capacity.** 1-3 months; 3% a day; large.
- **Overlap.** `rx_sim_pc_other126` (upgrade).
- **Evidence.** Cohen, Lou (2012), "Complicated firms", JFE 104(2) [v] (DOI 10.1016/j.jfineco.2011.08.006). Catalogue B10.
- **Conviction / novelty.** 2 / low.

#### L9 · `credit_to_equity` — credit moves and levered firms

- **Thesis and mechanism.** For highly levered firms, equity is a thin claim behind the debt, and credit investors (banks, bond funds) sometimes learn of trouble first. If so, a move in high-yield credit should show up with a lag in the stocks of levered firms. We lack bond and CDS prices but hold minute bars for HYG and LQD, so the credit factor is known at 15:30. The evidence is split: CDS returns predict stock returns around rating events, while at daily and weekly frequency equity generally leads credit.
- **Persistence and decay.** Risk: the counter-evidence is the base case; the idea is that it holds only in the distressed tail and in stress.
- **Data and timing.** bars5 for HYG, LQD, TLT (credit return = HYG minus a duration-matched TLT position); leverage and interest coverage from fundamentals.
- **Construction and variants.** Credit beta = the stock's rolling sensitivity to the credit return beyond its market beta; signal = credit beta × the credit return over the last 1-5 sessions, within industry. Variants: only the top leverage quintile; only when HYG's move exceeds 1.5 standard deviations; KRE for banks.
- **Horizon / turnover / capacity.** 1-5 days; 15% a day; large.
- **Overlap.** R1 (it is one leg of it).
- **Evidence.** Lee, Naranjo, Velioglu (2018), JFE [v]; against: Hilscher, Pollet, Wilson (2015), "Are Credit Default Swaps a Sideshow?", JFQA [v].
- **Conviction / novelty.** 2 / medium.

#### L10 · `rival_deal_spillover` — rivals of acquisition targets

- **Thesis and mechanism.** When a firm receives a bid, its close rivals rise on the day because the market raises their own chance of being bought. If that reassessment is incomplete, or if deals come in waves within an industry, rivals should keep outperforming for some weeks.
- **Persistence and decay.** Risk: the announcement-day effect is documented; drift afterwards is not, and the rx round found shock-propagation filters weak.
- **Data and timing.** `events.parquet` tender offers and merger filings with `role` = subject, `known`; text-peer or named-competitor graphs.
- **Construction and variants.** For each stock, the count of its top-10 text peers that became targets in the last 63 sessions, scaled by deal premium; positive. Variants: weight by the stock's similarity to the target on size and valuation (takeover likelihood); exclude the first day.
- **Horizon / turnover / capacity.** 1-3 months; low; large.
- **Overlap.** `rx_comp_*` momentum (targets jump, so peer momentum already contains some of this).
- **Evidence.** Song, Walkling (2000), "Abnormal returns to rivals of acquisition targets", JFE [v for citation]. Drift is [c].
- **Conviction / novelty.** 2 / medium.

---

### X. Cross-sectional structure and factor dynamics

Most of what I have on dispersion, correlation regimes and crowding is conditioning and sits in section 4. Two ideas are alphas in their own right.

#### X1 · `latent_factor_mom` — momentum in the factors the book is not neutral to

- **Thesis and mechanism.** Factor returns are positively autocorrelated: the average factor earns 51 bp a month after a winning year and 6 bp after a losing one, and factor momentum explains industry momentum and much of stock momentum. Our evaluation removes industry, beta, volatility and size, so only factors beyond those matter: the remaining style factors of the risk model (value, profitability proxies, liquidity, leverage, growth, dividend yield, long-term reversal) and the statistical factors left in the residuals. A stock's expected return then includes Σ exposure × recent factor performance.
- **Persistence and decay.** Slow capital and style-chasing flows. Risk: factor momentum crashed with value in 2018-2020 in many implementations; few independent factors means a low-breadth bet.
- **Data and timing.** The risk model's daily factor returns and exposures (`veyra.research.risk`, derived cache); PCA of the residual returns after industry and core styles.
- **Construction and variants.** Score = Σ_k z(factor k's return over the last 21-252 sessions) × exposure_ik, over non-neutralised styles and the top 5-10 residual principal components. Variants: sign instead of z; 1-month against 12-month formation; alpha-level momentum (the library alphas' own recent P&L, which is what the combiner's coefficient EWMA already does in part).
- **Horizon / turnover / capacity.** 1 month; 2-4% a day; large.
- **Overlap.** `mom_12_1`, `mom_ind_12_1`, `rx_stat_peer_mom`. Published work says it should subsume part of each.
- **Evidence.** Ehsani, Linnainmaa (2022), "Factor Momentum and the Momentum Factor", JF 77(3) [v]; Arnott, Kalesnik, Linnainmaa (2023), "Factor Momentum", RFS 36(8) [v]; Gupta, Kelly (2019), JPM [v for citation]. Listed in `docs/research_ideas.md` (its item C11).
- **Conviction / novelty.** 3 / medium.

#### X2 · `factor_daily_continuation` — yesterday's factor move, today

- **Thesis and mechanism.** When a style factor has a large day, the flow behind it (a de-risking, a rotation, a large rebalance) is rarely finished by the close, because the trades are too big for one session. So factor returns should continue for a day or more, while each stock's idiosyncratic return reverses. Plain reversal bets against both parts. Predicting the factor part to continue and only the rest to revert should improve the reversal family; this is the daily form of the catalogue's A2.
- **Persistence and decay.** Risk: I could not verify published evidence of daily factor-return autocorrelation; non-synchronous prices can fake it. Test on the risk model's factor returns directly first: one number per factor.
- **Data and timing.** Daily style factor returns and exposures; known at close t.
- **Construction and variants.** Score = Σ_k exposure_ik × factor k's return over the last 1-3 sessions (non-neutralised factors and residual PCs), minus the stock's specific return over the same window. Variants: only on days when the factor's move exceeds 1.5 standard deviations; only the continuation leg.
- **Horizon / turnover / capacity.** 1-3 days; 20% a day; large. Cost lever: as a correction term inside the reversal alphas.
- **Overlap.** `rev_ind_hedged_21d` (same logic at a month), `rev_1d`, `rx_stat_lagbeta_ind`.
- **Evidence.** [c].
- **Conviction / novelty.** 2 / medium.

---

### R. Macro exposures, announcements and regimes

Nothing in the library uses the macro tables. In a market-, industry- and style-neutral book a macro variable can enter in three ways: as a characteristic (a stock's sensitivity to it), as a lead-lag (sensitivity times a recent shock, if stocks react late), or as a regime that scales other signals (section 4). One data point matters for timing: FRED daily closes are known the next session, but our ETF bars (TLT, HYG, LQD, GLD, USO and the sector funds) give the same factors at 15:30 on the day.

#### R1 · `macro_shock_diffusion` — late reaction to macro moves, within industry

- **Thesis and mechanism.** When rates, oil or credit move, investors reprice the obvious sectors at once. Within an industry, firms differ in sensitivity (duration of cash flows, fuel intensity, leverage, refinancing needs), and analysts who cover companies, not macro, adjust those differences slowly. So a stock's sensitivity times the recent macro move should predict its industry-relative return for some days. Evidence at the stock level exists for monetary shocks (a 3-4 day lag for constrained firms) and at the market level for oil.
- **Persistence and decay.** It needs within-industry sensitivities, which are noisy and which sector-rotation traders do not use. Risk: rolling betas are unstable; an apparent lag can be stale-beta error. Use fundamentals-based sensitivities (the companion area) where possible.
- **Data and timing.** bars5 and daily bars for TLT (rates), USO (oil), HYG minus TLT (credit), GLD, a dollar ETF from the clean bars; rolling 252-session betas beyond market and industry. Known at close t.
- **Construction and variants.** For each factor f: signal_f = β_if × f's return over the last 1-5 sessions, industry-demeaned; sum across factors with weights fixed in advance. Variants: only shocks above 1.5 standard deviations; betas from characteristics (duration, leverage, fuel cost share); 21-session window.
- **Horizon / turnover / capacity.** 2-10 days; 10-15% a day; large.
- **Overlap.** `rx_fund_pmom12_1_fm` (macro-beta peers, slow); L9; `rx_stat_lagbeta_ind`.
- **Evidence.** Chava, Hsu (2020), "Financial Constraints, Monetary Policy Shocks, and the Cross-Section of Equity Returns", RFS 33(9) [v]; Driesprong, Jacobsen, Maat (2008), "Striking oil", JFE [v]. The general within-industry form is [c].
- **Conviction / novelty.** 3 / high.

#### R2 · `release_window_catchup` — who has not yet reacted by 15:30

- **Thesis and mechanism.** A scheduled release (payrolls, CPI, the FOMC statement) moves bonds and index futures within minutes. Each stock's appropriate response depends on its exposure. By 15:30 some stocks have moved by about that amount and some have not, because their investors were not watching or their liquidity was thin. The gap between the exposure-implied response and the realised one should close over the next session or two.
- **Persistence and decay.** Risk: the gap may be noise in the exposure estimate; this is the idea most at risk of measuring nothing. The intraday round's ETF-shock catch-up (J4) earned 8.8 bp gross with 42% of P&L on 61 shock days, which is encouraging for release days in particular.
- **Data and timing.** `releases.parquet` (`time_et`), `fomc.parquet`; pre-market and regular minute bars for TLT, SPY and sector ETFs; stock bars to 15:30. Exposures estimated only from past release windows.
- **Construction and variants.** On release days: implied move = Σ β_i,f × ETF f's return from five minutes before the release to 15:30; signal = implied minus actual stock return over the same window. Variants: FOMC days only (14:00-15:30); top-tier releases only; exclude names with their own news that day.
- **Horizon / turnover / capacity.** 1-2 days, about 40-60 days a year; large.
- **Overlap.** R1, `rx_stat_lagbeta_mkt`, intraday J4.
- **Evidence.** In-house `leadlag.md`; [c].
- **Conviction / novelty.** 2 / high.

#### R3 · `fomc_constrained_lag` — constrained firms after a policy surprise (crossover)

- **Thesis and mechanism.** A surprise tightening hurts financially constrained firms more, since their funding cost and access move most. Their extra response does not appear on the day: it builds over the following three to four days. The lag fits slow processing of how a rate surprise passes through to a specific firm's financing.
- **Persistence and decay.** Eight meetings a year, and the surprise must be measured; both deter. Risk: 64 in-sample events, many with almost no surprise in 2012-2015 (rates at zero); the 2015-2019 meetings carry the test.
- **Data and timing.** `fomc.parquet` statement dates and times; surprise = the 2-year yield change on the day (`asof`, known next session) or the 14:00-15:30 return of a short-Treasury ETF; constraint score from fundamentals (small, levered, no payout, low cash flow).
- **Construction and variants.** Signal for the five sessions after a statement = −(surprise in standard deviations) × constraint rank, within industry. Variants: path surprise from longer yields on SEP days; minutes releases; other rate shocks (payrolls days).
- **Horizon / turnover / capacity.** 1-5 days after each meeting; low; large.
- **Overlap.** R1; `rx_fund_*` macro-beta peers.
- **Evidence.** Chava, Hsu (2020), RFS [v] (DOI 10.1093/rfs/hhz140).
- **Conviction / novelty.** 3 / high.

#### R4 · `mp_exposure_premium` — the monetary policy risk premium

- **Thesis and mechanism.** Stocks that gain when policy eases unexpectedly are hedges against the states in which the central bank has to ease, which are bad states. Investors accept lower returns on them. A long-short portfolio on monetary policy exposure, built from firm characteristics that explain FOMC-day reactions, has a Sharpe ratio of 0.77.
- **Persistence and decay.** A risk premium. Risk: it is built from characteristics (cash, cash-flow duration, cash-flow volatility, profitability) that overlap the companion area's signals; high-duration stocks also earn less for sentiment reasons.
- **Data and timing.** FOMC-day returns and surprises from 1994 (the stocks' own history from 2004); characteristics from fundamentals.
- **Construction and variants.** Walk-forward regression of FOMC-day returns on surprise × characteristics; the fitted exposure index, negated. Variants: a purely return-based exposure (beta to TLT on FOMC days); cash-flow duration alone.
- **Horizon / turnover / capacity.** 6-12 months; very low; large.
- **Overlap.** `cash_prof`, `gross_prof`, value.
- **Evidence.** Ozdagli, Velikov (2020), "Show me the money: The monetary policy risk premium", JFE 135(2) [v]; Weber (2018), "Cash flow duration and the term structure of equity returns", JFE: high-duration stocks earn 1.10% a month less [v].
- **Conviction / novelty.** 2 / medium.

#### R5 · `aday_beta_gate` — beta is paid on announcement days

- **Thesis and mechanism.** On days with scheduled macro announcements (FOMC, employment, inflation) the market earns most of its premium and high-beta stocks earn more than low-beta ones, as theory says they should; on other days the relation is flat or inverted. Much of the pre-announcement return arrives overnight before the release. Low-risk alphas (`bab`, `ivol`, `max5`) are short high-beta, speculative names, so they should make their money on ordinary days and lose on announcement days.
- **Persistence and decay.** Compensation for bearing announcement risk; it recurs by construction. Risk: the default evaluation neutralises beta, so as a stand-alone alpha it needs `neutral="industry"`; its cleaner use is gating the low-risk alphas (K9).
- **Data and timing.** `releases.parquet`, `fomc.parquet`: dates known weeks ahead; betas known at t−1.
- **Construction and variants.** Score at the close before an announcement day = +beta rank (industry-neutral only); zero on other days. Overlay form: multiply `bab` and `ivol` by −1 or 0 on those days. Variants: FOMC only; the session before (pre-FOMC drift); heightened-uncertainty days (VIX9D above VIX).
- **Horizon / turnover / capacity.** 1 day, about 30-40 days a year; high turnover on those days; large.
- **Overlap.** `bab`, `ivol` (it times them).
- **Evidence.** Savor, Wilson (2014), "Asset pricing: A tale of two days", JFE 113(2) [v]; Lucca, Moench (2015), JF [v]; Hu, Pan, Wang, Zhu (2022), "Premium for heightened uncertainty", JFE [v].
- **Conviction / novelty.** 3 / medium (E21).

#### R6 · `fomc_cycle_xs` — the cross-section over the FOMC cycle

- **Thesis and mechanism.** Since 1994 the equity premium has been earned in the even weeks of the FOMC cycle (weeks 0, 2, 4 and 6 from a meeting), plausibly because that is when information from the Fed reaches markets. If risk appetite follows that cycle, so should the cross-section: high-beta and speculative stocks should do relatively well in even weeks, and liquidity-provision strategies may differ between the two.
- **Persistence and decay.** Risk: the cross-sectional claim is my extension, and the market-level pattern has been questioned out of sample.
- **Data and timing.** `fomc.parquet` meeting dates; the cycle week of every session, known ahead.
- **Construction and variants.** A two-state gate on the speculative score (C5's): long in even weeks, short in odd. First test: the library alphas' P&L split by cycle week, registered as one trial each. Variants: weeks 0 and 2 only.
- **Horizon / turnover / capacity.** 1 week; moderate; large.
- **Overlap.** R5, C5.
- **Evidence.** Cieslak, Morse, Vissing-Jorgensen (2019), "Stock Returns over the FOMC Cycle", JF 74(5) [v]. Cross-section is [c].
- **Conviction / novelty.** 2 / medium.

#### R7 · `uncertainty_beta` — exposure to economic uncertainty

- **Thesis and mechanism.** Investors dislike states of high economic uncertainty and pay for stocks that hold up in them. Stocks with a negative uncertainty beta (they fall when uncertainty rises) must offer higher returns; the spread is about 6% a year, and a similar result holds for policy-uncertainty beta.
- **Persistence and decay.** A risk premium. Risk: betas on a monthly index need five years of data and move slowly; overlaps defensiveness.
- **Data and timing.** The daily policy-uncertainty index (`USEPUINDXD`), NFCI, and a macro-uncertainty proxy from forecast dispersion in the SPF (`surveys.parquet`); vintages via `asof`.
- **Construction and variants.** Minus the 60-month beta of the stock's excess return on innovations in the uncertainty series, controlling for the market. Variants: daily EPU over 252 sessions; funding-liquidity betas (NFCI, TED-type spreads) as siblings.
- **Horizon / turnover / capacity.** 6-12 months; very low; large.
- **Overlap.** `bab`, quality.
- **Evidence.** Bali, Brown, Tang (2017), "Is economic uncertainty priced in the cross-section of stock returns?", JFE 126(3) [v]; Brogaard, Detzel (2015), Management Science: 5.53% a year [v].
- **Conviction / novelty.** 2 / medium.

#### R8 · `vix_vov_beta` — exposure to volatility and to volatility of volatility

- **Thesis and mechanism.** Stocks that rise when market volatility rises are insurance and earn less. The same logic applies one level up: exposure to the volatility of volatility (VVIX) and to the price of tail protection (SKEW) should be priced. We hold all three indexes and the VIX term structure.
- **Persistence and decay.** A premium for insurance. Risk: published on older samples; loadings are noisy and correlate with beta; in a neutral large-cap book the remainder is small.
- **Data and timing.** `cboe.parquet` (VIX, VVIX, SKEW, VIX3M); values known the next session, which is fine for slow betas.
- **Construction and variants.** Minus the 63- to 252-session beta of the stock's return on daily changes in VIX, controlling for the market return; the same for VVIX and SKEW. Variants: betas on the slope VIX3M − VIX; estimated only on days when the market fell.
- **Horizon / turnover / capacity.** 1-3 months; 1-2% a day; large.
- **Overlap.** `bab`, V2, M2.
- **Evidence.** Ang, Hodrick, Xing, Zhang (2006), "The Cross-Section of Volatility and Expected Returns", JF [v]; Hollstein, Prokopczuk (2018), "How Aggregate Volatility-of-Volatility Affects Stock Returns", RAPS [v for citation].
- **Conviction / novelty.** 2 / low.

#### R9 · `inflation_beta_signed` — inflation exposure with a regime-dependent sign

- **Thesis and mechanism.** Whether inflation is good or bad news for the economy has changed over time, and the price of inflation risk changes sign with it. When higher inflation signals stronger growth (as since about 2000), stocks that rise with inflation are pro-cyclical and should earn more; when it signals stagflation, they are hedges and earn less. The sign can be read from the rolling relation between stock and bond returns.
- **Persistence and decay.** Risk: one regime in-sample (inflation as good news throughout 2012-2019), so the sign switch cannot be tested until the holdout; in-sample it is a plain inflation-beta tilt.
- **Data and timing.** Breakeven changes (`T5YIE`-type series, ALFRED vintages from 2014, backfilled earlier) or a TIPS-minus-Treasury ETF pair from the clean bars for same-day values; USO; the 63-session stock-bond correlation (SPY and TLT).
- **Construction and variants.** Inflation beta over 252 sessions beyond market and industry, times the sign of minus the stock-bond correlation. Variants: betas to CPI surprises on release days only, with the surprise read from the breakeven move.
- **Horizon / turnover / capacity.** 3-12 months; very low; large.
- **Overlap.** R1's oil leg; energy and materials exposure within industries.
- **Evidence.** Boons, Duarte, de Roon, Szymanowska (2020), "Time-varying inflation risk and stock returns", JFE 136(2) [v].
- **Conviction / novelty.** 2 / medium.

#### R10 · `nowcast_cyclical` — growth news and cyclical exposure

- **Thesis and mechanism.** Growth expectations move in trends because data arrive piecemeal and forecasters update slowly. Asset prices under-react to the trend. Within an industry, firms with more operating leverage and more cyclical sales should respond more, and later, to a run of upward or downward nowcast revisions.
- **Persistence and decay.** Risk: speculative at the stock level; the documented effect is across asset classes. A sector-rotation version is easier to believe but is an industry bet.
- **Data and timing.** GDPNow updates (`surveys.parquet`, from 2011, with release dates), the regional Fed survey composites in the vintages table; cyclical beta = the stock's sensitivity to an industrials-minus-staples ETF spread, or operating leverage from fundamentals.
- **Construction and variants.** Signal = z of the change in GDPNow over the last 21 sessions × cyclical beta, within industry. Variants: industry-level, market-neutral; survey surprises against their own trend.
- **Horizon / turnover / capacity.** 1-3 months; 2% a day; large.
- **Overlap.** `mom_ind_12_1`, R1.
- **Evidence.** [c] at the stock level; macro momentum across asset classes is practitioner work that I did not re-check [m].
- **Conviction / novelty.** 2 / medium.


---

## 4. Interactions and conditioning

These are not new cross-sections. Each says when, or in which names, a signal above or in the library should be stronger. Two rules apply to all of them, following the catalogue's own protocol: feed the conditioning variable to the combiner as an interaction feature and do not fit separate models per regime (that halves the sample); and register each interaction as a trial, with its direction stated before the test.

| id | Conditioner | Applies to | Stated direction and reason | Evidence |
|---|---|---|---|---|
| K1 | **VIX level and term structure** (VIX, VIX9D/VIX, VIX/VIX3M from `cboe.parquet`; SPY realised volatility from bars for a same-day value) | reversal family (`rev_*`, `rx_*_rev1`, `pca_s`, M8) | Reversal is the return to providing liquidity; it pays more when volatility is high and the curve is inverted, because liquidity providers are capital-constrained. Scale up in backwardation, down in calm contango. Never inverse-volatility-scale this family | Nagel (2012), "Evaporating Liquidity", RFS [v]; catalogue A18/H3, not yet built |
| K2 | **Cross-sectional dispersion and average correlation** (residual dispersion over 5-21 sessions; mean pairwise correlation; absorption ratio of the first principal components) | all idiosyncratic alphas; momentum | High dispersion with low correlation is when stock-specific signals have room to pay; a correlation spike with collapsing dispersion is a macro-driven tape in which they do not. Momentum weakens after high-dispersion states | Pollet, Wilson (2010), JFE [v]; Kritzman, Li, Page, Rigobon (2011), JPM [v for citation] |
| K3 | **Short flow on the way down** (S3) | reversal longs | Do not buy a loser that was shorted aggressively during the fall: that move is information. Buy losers with normal or low short flow | Diether, Lee, Werner (2009) [v]; [c] for the filter |
| K4 | **Basket footprint** (M4: the day's intraday R² with the sector ETF against its norm) | `rev_1d`, `rev_5d`, lead-lag alphas | High footprint: the move is flow, revert it, and do not treat it as a peer's news to propagate. Low footprint with volume: the move is the stock's own news, do not fade it | Ben-David, Franzoni, Moussawi (2018) [v]; [c] |
| K5 | **Informed-trading gate** (M10's probability; V7's overnight variance share as a cheap proxy) | reversal and continuation families | Revert uninformed moves, ride informed ones. Stocks whose variance arrives mostly overnight are news-driven, so reverse them less | Bogousslavsky, Fos, Muravyev (2024) [v] |
| K6 | **Expected information days** (earnings within 5 sessions; scheduled investor days) | every slow alpha (momentum, quality, peer momentum, short flow) | Anomaly returns are about 50% higher on news days and six times higher on earnings days, because that is when mispricing is corrected. Tilt slow signals toward names about to report | Engelberg, McLean, Pontiff (2018), "Anomalies and News", JF [v] |
| K7 | **Short-sale constraints** (S7 fails, S9 utilisation, low quasi-index ownership from O17, concentrated holders) | the short leg of `ivol`, `max5`, `accruals`, `net_issuance`, V1, V4 | Overpricing persists only where shorting is hard: the short legs earn their gross return in constrained names. Size the short side by constraint (and expect borrow costs there) | Stambaugh, Yu, Yuan (2015), JF [v]; Beneish, Lee, Nichols (2015) [v]; Drechsler, Drechsler (2014) [v] |
| K8 | **Sentiment** (market-wide retail buy share and retail volume share from our tick data; equity put/call ratio to 2019-10) | short legs of speculative signals (`ivol`, `max5`, M5 herding, V4) | Speculative stocks are most overpriced after high sentiment, and anomalies' short legs earn more then; long legs do not depend on it. The aggregate retail series is our own and is not in any vendor feed | Stambaugh, Yu, Yuan (2012), JFE [v]; Baker, Wurgler (2006), JF [v] |
| K9 | **Scheduled macro announcement days** (`releases.parquet`, `fomc.parquet`) | `bab`, `ivol`, `max5`, V6 | Beta is rewarded on announcement days, so low-risk alphas lose then. Reduce or flip them for that session (R5) | Savor, Wilson (2014) [v] |
| K10 | **Market liquidity state** (aggregate Amihud or the cost model's mean spread; market drawdown) | momentum family, `rx_*_mom_*`, M1, X1 | Momentum profits are large after liquid, rising markets and vanish or reverse after illiquid ones. Scale momentum by the lagged market liquidity state | Avramov, Cheng, Hameed (2016), "Time-Varying Liquidity and Momentum Profits", JFQA [v]; Daniel, Moskowitz (2016) [m] |
| K11 | **Nearness to the 52-week high** (the follower's `hi52`) | all slow propagation alphas (`rx_*_xown`, L1-L6) | Good news from linked firms is under-reacted to most when the follower is near its 52-week high (investors think it cannot go higher), and bad news when it is far below. Interact peer signals with the follower's distance from the high | Huang, Lin, Xiang (2021), "Psychological barrier and cross-firm return predictability", JFE [v] |
| K12 | **Turn of month and quarter** (sessions T−4 to T+3; the month's equity-minus-bond return, SPY against TLT) | reversal family; F5, F7; any signal loading on index members | Cash needs and rebalancing create selling before the turn and buying after; when equities have beaten bonds in the month, rebalancers sell equities into month-end. Expect stronger reversal returns and weaker idiosyncratic signals across these days | Etula et al. (2020) [v]; Harvey, Mazzoleni, Melone (2025) [v] |
| K13 | **Earnings-season intensity** (share of the universe reporting in the last or next 5 sessions) | reversal (weaker), peer-earnings propagation (stronger), dispersion-scaled sizing | In peak weeks most large moves are news, so no-news reversal has fewer candidates and read-through signals have more | In-house `event.md`: peers' earnings-day returns carry the propagation; [c] for the timing rule |
| K14 | **Holder stress** (the trailing return of each stock's fast-active holders, O2; drawdown of the aggregate hedge-fund-like 13F book) | O2, O6, O12, `rx_own_press_*`, momentum | When the holders are losing, crowded longs are sold and holder-pressure signals strengthen on the downside; best-idea and momentum signals weaken | Ben-David, Franzoni and Moussawi (2012), "Hedge Fund Stock Trading in the Financial Crisis of 2007-2009", RFS [m]; in-house `own.md` |
| K15 | **Hygiene: pending deals and scheduled corporate actions** (`events.parquet` tender offers, merger proxies, spin-off registrations, delisting notices) | every price-based alpha | A cash-deal target is pinned to the offer price: its "low volatility", "no reversal" and "52-week high" readings are artefacts. Drop targets from signal ranks from the announcement; treat stock-deal acquirers' merger-arbitrage pressure as non-informational | Mitchell, Pulvino, Stafford (2004), JF [v for citation] |
| K16 | **Passive share and index membership** (quasi-index ownership, S&P 500 membership, closing-auction share of volume) | reversal horizons; M8 | Names with heavy index ownership take more non-fundamental flow, concentrated at the close, and revert on a longer clock (days, per the auction evidence) than names moved by discretionary flow. Choose the reversal half-life by passive share | Jegadeesh, Wu (2022) [v]; Baltussen, van Bekkum, Da (2019) [v] |
| K17 | **Crowding of each alpha** (average pairwise residual correlation within an alpha's long leg and short leg over 6-12 months; short interest and hedge-fund ownership tilts of the legs, S10) | every alpha, in the combiner | High comovement within a strategy's legs means much capital is already in it; its returns then tend to reverse. Down-weight crowded alphas | Lou, Polk (2022), "Comomentum", RFS [v]; Chen, Da, Huang (2019) [v]; catalogue H7 |
| K18 | **Slow followers** (low news and Wikipedia attention, low analyst-action counts, high intraday delay to SPY and the sector ETF measured on 5-minute bars) | all propagation alphas | Propagation should be strongest into the names that adjust slowly. The rx round has one version (`rx_stat_attn_rev1`); the intraday delay measure is new and specific to our bars | Hou, Moskowitz (2005) [m]; [c] for the 5-minute delay measure |
| K19 | **The stock's own recent autocorrelation regime** (first-order autocorrelation of its residual returns over 63 sessions; half-life as in `pca_s_fast`) | `rev_1d`, `rev_5d`, short-term momentum | Reverse names whose residuals have been reverting (flow-dominated) and not those whose residuals have been trending (information-dominated). The half-life gate already helps the PCA score; apply the same gate to the simple reversals | In-house `pca_s_fast`; Medhat, Schmeling (2022) [v] for the turnover version |

## 5. Data wish list

Ideas here need data we do not hold. Costs are rough orders of magnitude from memory and were not checked this session; "free" items were checked only where noted.

| id | Data | Source and rough cost | What it unlocks |
|---|---|---|---|
| W1 | **Options**: implied volatility surfaces, volume and open interest per stock, daily | Historical end-of-day files from a specialist vendor (hundreds to low thousands of dollars one-off, or about $100-300 a month); the academic standard is far more expensive. Whether the current data plan has an options add-on was not checked | The largest gap in this area. Implied-volatility skew and the call-put implied-volatility spread as informed-trading signals; the option-to-stock volume ratio; the single-stock variance risk premium; implied minus realised correlation as a regime; dealer gamma and strike pinning for expiration weeks (Stivers and Sun; Ni, Pearson and Poteshman, both [v]); a true implied vol-of-vol for V3 |
| W2 | **Securities lending**: borrow fee, utilisation, lendable supply, daily | Institutional vendors (tens of thousands of dollars a year). A broker's public stock-loan availability file can be recorded going forward at no cost (availability not confirmed this session) | Direct tests of S7, S9 and K7; fee-based short signals (Drechsler and Drechsler: 1.43% a month gross); net-of-borrow returns for every short leg |
| W3 | **Reg SHO threshold lists**, daily | Free. Nasdaq's dated text files returned rows for 2005 and 2010 this session (`nasdaqtrader.com/dynamic/symdir/regsho/nasdaqthYYYYMMDD.txt`); NYSE's download endpoint returned rows for 2010 | A real-time version of S7 (the SEC fails file is weeks late); close-out pressure on names that stay on the list |
| W4 | **Index constituents and weights**: S&P 400 and 600, Russell 1000 and 2000, month by month | Index providers charge; ETF issuers' holdings files are free but I could not confirm that historical as-of downloads still work | Exact versions of F1 (names outside every S&P index), F3 and F4; benchmark-weight changes for O17 |
| W5 | **ETF holdings, shares outstanding and creations/redemptions**, daily | Vendors (thousands of dollars a year); issuer sites for current baskets, recordable going forward; N-PORT gives quarterly ETF holdings from late 2019 | ETF flow pressure (Brown, Davies and Ringgenberg: 1.1-2.0% a month, [v]); exact basket weights for M4; factor-ETF rebalance trades, which are predictable from published index rules |
| W6 | **Adviser classification from Form ADV** | Free bulk files from the SEC, 2000-2024 (page confirmed this session; field detail from memory) | A point-in-time hedge-fund flag for 13F filers, replacing the behavioural heuristic in O1, O2, O4-O8, O12 and S10 |
| W7 | **Fund flows and holdings before 2019** | Free on EDGAR but heavy: N-SAR (to 2018) carries monthly sales and redemptions per fund; N-Q and N-CSR carry quarterly holdings in unstructured form. The commercial fund database is the paid route | Flow-induced trading back to 2004 (our N-PORT version starts in late 2019, so it has no in-sample history); fire-sale and flow-pressure signals; a direct test of O11. Note Wardlaw (2020, [v]): build the pressure measure without the stock's own return |
| W8 | **Short interest before 2018** | Not free (confirmed: FINRA's free files give a rolling five years for listed stocks); exchange or vendor history | Full in-sample tests of S8-S11 and of K7 |
| W9 | **A daily spread and depth panel from our own quote files** | Already on our plan; the cost is compute (about 5.6 TB to stream for 2012-2021) | Quote-midpoint signing of retail trades, which cuts the sub-penny classifier's signing error from 28% to 5% (Barber et al. 2024, [v]) and would repair M5, S2 and the ix retail alphas; effective-spread liquidity shocks for M9; Lee-Ready order flow |
| W10 | **Closing-auction imbalance messages** | Exchange history is paid; the live feed can be recorded from now | The pre-close version of M8 and the intraday auction books |
| W11 | **EDGAR log files** (who downloaded which filings) | Free from the SEC for 2003-2017, large | A co-search peer graph (Lee, Ma and Wang 2015, [m]) as another link type for family L; filing-download attention as a K18 input |
| W12 | **Analyst coverage and estimates** | Institutional subscription; cheaper estimate vendors exist | The exact shared-analyst graph for L1, to validate the co-action recovery |
| W13 | **Transaction schedules inside 13D filings** | Free: the filings are local as text; needs a parser | Day-level labels of activist accumulation for M10 |
| W14 | **Weekly fund-flow estimates, sentiment surveys, margin debt** | Free from the industry association, the retail-investor association and FINRA | Regime inputs for K8 and K14 |

## 6. Suggested first screens

If the list has to be worked in order of expected information per hour, I would start with these, because each is a one-table join on data already clean:

1. S1, S2, S3: three screens on the FINRA file, the second and third joined to the trade summary. They settle whether short flow works here at all and whether the retail purge matters.
2. C1 and C2: two screens on daily returns alone, read as gross edge per day.
3. M1: slot sums from bars5; one screen per slot before any combination.
4. S6: an event study with the near-miss control group.
5. O2: the four pre-registered cuts of the existing holder-pressure signal.
6. L2 and L1: two new graphs through the existing rx toolkit.
7. K1 and K3: the two reversal conditioners with the clearest prior.

