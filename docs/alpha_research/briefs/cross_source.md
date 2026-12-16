# Cluster brief: cross-source combinations

*For the ideation agent that runs **after** the single-source agents. It works across all data sources. Read the shared instructions first. This agent has no data card of its own: it reads every card in `docs/alpha_research/cards/`. Your output goes to `docs/alpha_research/ideas/cross_source.md` with ID prefix `XS`.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| XS | Combinations of two or more data sources, after the single-source agents | `docs/alpha_research/ideas/cross_source.md` | `XS` |

## How this agent differs

The shared instructions say "use only the data on your card". For this agent that becomes **"use any data on any card"**, with one condition: every thesis must need at least two sources, and must say why the combination tells you more than either source alone.

Your inputs:

1. **The single-source catalogues** in `docs/alpha_research/ideas/`. Read every one, especially each agent's **"Cross-source ideas"** section and its **conditioners**. These are your raw material. Develop them, merge duplicates, and add your own.
2. **The data cards**, for exact fields and timing. When sources are combined, a thesis is only as timely as its slowest input. State the `known` date of each input and the date the combined signal is usable.

**No test results from this round reach you**, because ideation comes before testing. You see the old library's results only, below.

## Kinds of combination to consider

These are starting points, not a checklist.

**Gating: one source decides when another source's signal applies**
- Price reversal **only when there was no news, filing or event**: an uninformed move reverts; an informed one doesn't.
- Momentum or drift **only after a real information event**.
- Signals switched on near earnings, or switched off near them.

**Agreement: two independent sources point the same way**
- Insider buying and analyst upgrades. Institutional buying and positive earnings revisions. Short covering and good news.
- Does agreement predict more than either alone, or is one source simply the other with a lag?

**Disagreement: the sources point opposite ways**
- Good news with falling prices; insider buying into short-seller pressure; strong fundamentals with heavy fund selling.
- Which side tends to be right, and when?

**Information travelling between sources**
- News or events at one firm moving its linked firms: customers, competitors, firms with the same holders.
- Filing text announcing something before the numbers show it.

**Who is trading, crossed with what happened**
- Price moves explained by forced flows (fund flows, index changes) against moves explained by information. The first should revert.

**Conditioning by environment**
- Firm-level signals scaled by attention, uncertainty, liquidity or crowding measured from another source. Each single-source agent listed conditioners; combine them here.

## Data facts settled after ideation

[`decisions.md`](../decisions.md) overrides the cards where they differ. For combinations, these matter most:

- **Timing ([decision 1](../decisions.md)).** Scores are computed at 15:30 of *t* and filled at the close. Day *t*'s own prices, volume and VWAP come from the 15:30 snapshot (see the [intraday card](../cards/intraday.md)); the open of *t* is usable. Other instruments' closes (ETFs, yields) on *t* are usable only from *t*+1. Old one-day results below were measured with same-close timing, so they overstate what is possible at 15:30.
- **Consensus is not point in time ([decision 2](../decisions.md)).** Benzinga consensus records were edited after the release. Every consensus-based combination must also hold on records edited within 30 days of the release and on 2019-2023 alone, and needs a consensus-free twin (SEC seasonal change, announcement-day reaction). Ideas that need the consensus *before* the release are not feasible.
- **Analyst actions stop at 2019-12-31** until the rebuild through 2023 ([decision 6](../decisions.md)), which will also keep the rating level. Analyst crosses assume the rebuild.
- **Massive news `sentiment` is empty in 2012-2023.** It starts in 2024-07 and was never back-filled. Don't use it. LLM reads of Benzinga articles are not available this round.
- **Clinical trials ([decision 4](../decisions.md)).** Trial stop and completion dates and collaborator lists are not point in time. Combinations built on trial stops, completions or partnerships are dropped; registration-time fields stay.
- **Filing text** covers ranks 1,001-2,000 only selectively until the SEC extension is done ([decision 3](../decisions.md)). No text combination is tested before then.
- **Index membership.** S&P 500 change events (from 2005) with a point-in-time membership estimate, and Russell reconstitution dates, are on the [filings and events card](../cards/filings_events.md) (section "Index membership (S&P 500 and Russell)"). Russell 1000/2000 membership is estimated from our own end-of-May market-cap ranking ([decision 6](../decisions.md)).
- **Alternative data has no time of day** (except the DoD's 17:00 release and patent grants at 00:01). Alt events are known the session after their date, so they can't be placed before or after a same-day price move.
- **Government contracts end 2021-12** until the 2022-2023 re-pull. Contract combinations are tested on 2012-2021.
- **Literature cited from memory** is fine; mark it so.

## Pitfalls specific to combining sources

- **The slowest input sets the date.** A daily price signal gated by a quarterly 13F input is usable only from the 13F's `known` date.
- **Double counting.** Many sources share underlying events: an earnings release shows up in earnings, news, filings and prices. Say which source carries the information and which only times it.
- **Coverage overlap.** Combining a thin source with a thick one leaves only the overlap. Say how many stocks and years the combination will realistically cover.
- **Interaction effects are easy to overfit.** Keep variants few, and state the predicted direction of the interaction before data is seen.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe.

- **Strongest: short-horizon reversal gated by information.**
  - "Reversal × materiality" (1.8-2.4) reverts one-day moves only where news, filings or events didn't explain them.
  - "Reversal × pending event" reached 1.6.
- **Also strong: one-day lead-lag along company links.** Text-based peers, named competitors and news co-mentions reached about 1.7-2.3.
- **Slower combinations were mostly weaker,** with a few exceptions. One was geographic-segment momentum: foreign-market returns weighted by where the firm sells, at 2.0.

Many of these needed LLM news scores, which aren't available for the new names this round. Propose non-LLM ways to tell informed from uninformed moves.

### The 179 old ideas that combined two or more data sources

| Old idea | What it tested | Data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_rev_material_mask` | Reversal x materiality | Peer & link graphs, News, LLM scores, SEC filings & text | 1d | 2.41 | 2.38 | 6 |
| `rx_sim_txt_leadlag_xown` | Text-based (TNIC) peer momentum | Peer & link graphs, SEC filings & text | 1d | 2.29 | 2.29 | 1 |
| `rx_sim_txt_rev1_vs` | Text-based (TNIC) peer momentum | Peer & link graphs, SEC filings & text | 1d | 2.21 | 2.21 | 1 |
| `rx_supply_comptext_sprev1` | Competitors named in the same filing sentences: 1-day spread reversion (not TNIC) | Peer & link graphs, SEC filings & text | 1d | 2.18 | 2.18 | 1 |
| `dx_geo_segment_mom` | foreign markets weighted by where the firm sells | Financial statements, Macro, rates & ETFs | 1-3m | 2.01 | 1.28 | 6 |
| `rx_comp_spread_1d` | Lead-lag and information propagation | Peer & link graphs, SEC filings & text | 1d | 1.97 | 1.97 | 1 |
| `rx_news_rev1_nonews` | News co-mention momentum | Peer & link graphs, News | 1d | 1.91 | 1.91 | 1 |
| `rx_news_rev1_attn` | News co-mention momentum | Peer & link graphs, News | 1d-1w | 1.89 | 1.89 | 1 |
| `dx_rev_material_mask_newsgraph` | Reversal x materiality | Peer & link graphs, News, LLM scores, SEC filings & text | 1d | 1.87 | 1.69 | 6 |
| `rx_news_rev1` | News co-mention momentum | Peer & link graphs, News | 1d | 1.82 | 1.82 | 1 |
| `rx_news_rev1_pmi` | News co-mention momentum | Peer & link graphs, News | 1d | 1.82 | 1.82 | 1 |
| `dx_rev_material_mask_fund` | Reversal x materiality | Peer & link graphs, Financial statements, News, LLM scores, SEC filings & text | 1d | 1.77 | 1.56 | 6 |
| `rx_comp_any_leadlag_1d` | Lead-lag and information propagation | Peer & link graphs, SEC filings & text | 1d | 1.73 | 1.73 | 1 |
| `rx_fund_revmom_k25_xown` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1-4w | 1.73 | 1.73 | 1 |
| `rx_own_press_peer21_orth` | Common-ownership "connected stocks" (reversal) | Institutional ownership, Peer & link graphs | 1-4w | 1.70 | 1.70 | 1 |
| `rx_fund_rev1_style` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1-5d | 1.66 | 1.66 | 1 |
| `rx_news_rev1_xsic` | News co-mention momentum | Peer & link graphs, News | 1d | 1.65 | 1.65 | 1 |
| `dx_rev_pending_mask` | Reversal x pending event | Peer & link graphs, SEC filings & text, Earnings calendar & estimates, Insider trades | 1d | 1.64 | 1.48 | 6 |
| `rx_news_rev1_peerrev` | News co-mention momentum | Peer & link graphs, News | 1d-1w | 1.62 | 1.62 | 1 |
| `rx_news_rev1_tnic` | News co-mention momentum | Peer & link graphs, News | 1d | 1.62 | 1.62 | 1 |
| `rx_fund_rev1_ops` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1-5d | 1.60 | 1.60 | 1 |
| `rx_fund_revmom_fm_xown` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1-4w | 1.60 | 1.60 | 1 |
| `rx_fund_revmom_k25` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1-4w | 1.59 | 1.59 | 1 |
| `rx_fund_revmom_fm` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1-4w | 1.58 | 1.58 | 1 |
| `rx_news_rev1_ewm2` | News co-mention momentum | Peer & link graphs, News | 1-3d | 1.55 | 1.55 | 1 |
| `rx_sim_txt_rev10_o3` | Text-based (TNIC) peer momentum | Peer & link graphs, SEC filings & text | 1w | 1.52 | 1.52 | 1 |
| `dx_rumor_fade` | takeover rumours that go nowhere | News, Daily prices & volume, SEC filings & text | 2w | 1.49 | 1.42 | 6 |
| `rx_own_press_rel_peer1` | Common-ownership "connected stocks" (reversal) | Institutional ownership, Peer & link graphs | 1-5d | 1.45 | 1.45 | 1 |
| `rx_stat_lagbeta_ind` | Attention-gap catch-up | Peer & link graphs, Daily prices & volume | 1d | 1.45 | 1.45 | 1 |
| `rx_comp_leadlag_1d` | Lead-lag and information propagation | Peer & link graphs, SEC filings & text | 1d | 1.44 | 1.44 | 1 |
| `rx_supply_cust_sprev1` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1d | 1.42 | 1.42 | 1 |
| `dx_own_press_stress` | holder-portfolio pressure, by sign, holder type and regime | Institutional ownership, Macro, rates & ETFs | 1-4w | 1.40 | 1.24 | 6 |
| `dx_svr_ex_retail` | short volume net of retail-buy facilitation | Short selling, Intraday bars & trades | 1-4w | 1.40 | 1.25 | 6 |
| `rx_comp_bad_leadlag_1d` | Event-conditioned propagation | Peer & link graphs, SEC filings & text | 1d | 1.40 | 1.40 | 1 |
| `rx_supply_cocust_sprev1` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1d | 1.40 | 1.40 | 1 |
| `rx_supply_sib_sprev1` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1d | 1.40 | 1.40 | 1 |
| `rx_supply_prop1d_combo` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1d | 1.39 | 1.39 | 1 |
| `dx_jev_news_drift` | daily direction times materiality | News, LLM scores | 1w | 1.30 | 0.57 | 6 |
| `rx_sim_txt_mom_combo_xown` | Text-based (TNIC) peer momentum | Peer & link graphs, SEC filings & text | 1-3m | 1.29 | 1.29 | 1 |
| `rx_fund_rev2_k50` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1-5d | 1.28 | 1.28 | 1 |
| `rx_own_press_peer1_orth` | Common-ownership "connected stocks" (reversal) | Institutional ownership, Peer & link graphs | 1-5d | 1.28 | 1.28 | 1 |
| `rx_stat_coint` | Lead-lag and information propagation | Peer & link graphs, Daily prices & volume | 2w | 1.28 | 1.28 | 1 |
| `rx_stat_pcpeer_rev1` | Lead-lag and information propagation | Peer & link graphs, Daily prices & volume | 1d | 1.27 | 1.27 | 1 |
| `rx_sim_txt_mom_combo` | Text-based (TNIC) peer momentum | Peer & link graphs, SEC filings & text | 1-3m | 1.26 | 1.26 | 1 |
| `dx_jev_news_drift_short` | daily direction times materiality + Short side first for news and analyst signals | News, LLM scores | 1w | 1.24 | 0.53 | 6 |
| `rx_fund_rev2_k25_xown` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1-5d | 1.23 | 1.23 | 1 |
| `dx_attention_no_materiality` | many articles, nothing new | Alternative & government, News, LLM scores | 3-10d | 1.22 | 0.94 | 6 |
| `dx_hf_crowding_unwind` | crowded hedge-fund longs under funding stress | Institutional ownership, Macro, rates & ETFs | 1-4w | 1.22 | 0.97 | 6 |
| `rx_supply_tp_1d` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1d | 1.22 | 1.22 | 1 |
| `rx_comp_xsic_leadlag_1d` | Lead-lag and information propagation | Peer & link graphs, SEC filings & text | 1d | 1.21 | 1.21 | 1 |
| `rx_fund_rev1_ops_xown` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1-5d | 1.21 | 1.21 | 1 |
| `rx_event_comp_news_noeps` | Earnings-announcement spillovers | Peer & link graphs, News, Analyst actions | 1-3m | 1.20 | 1.20 | 1 |
| `rx_event_comp_news` | Earnings-announcement spillovers | Peer & link graphs, News, Earnings calendar & estimates, Analyst actions | 1-3m | 1.17 | 1.17 | 1 |
| `rx_own_press_hiturn_spread21` | Common-ownership "connected stocks" (reversal) | Institutional ownership, Peer & link graphs | 1-4w | 1.14 | 1.14 | 1 |
| `dx_news_price_divergence` | news the price ignored | News, LLM scores, Daily prices & volume | 2w | 1.13 | 1.01 | 6 |
| `rx_comp_any_mom_12_1` | Text-based (TNIC) peer momentum | Peer & link graphs, SEC filings & text | 1m | 1.13 | 1.13 | 1 |
| `rx_comp_sym_mom_12_1` | Text-based (TNIC) peer momentum | Peer & link graphs, SEC filings & text | 1m | 1.12 | 1.12 | 1 |
| `dx_patent_grant_low_attn` | valuable grants that nobody noticed | Alternative & government, News | 1-3m | 1.10 | 1.05 | 6 |
| `rx_news_peer1_big` | News co-mention momentum | Peer & link graphs, News | 1d | 1.08 | 1.08 | 1 |
| `rx_comp_sym_mom_12_1_xown` | Text-based (TNIC) peer momentum | Peer & link graphs, SEC filings & text | 1m | 1.03 | 1.03 | 1 |
| `rx_own_press_peer21` | Common-ownership "connected stocks" (reversal) | Institutional ownership, Peer & link graphs | 1-4w | 1.02 | 1.02 | 1 |
| `rx_stat_ll_sic` | Price-learned lead-lag graph | Peer & link graphs, Daily prices & volume | 1w | 1.02 | 1.02 | 1 |
| `rx_news_peer1` | News co-mention momentum | Peer & link graphs, News | 1d | 1.01 | 1.01 | 1 |
| `rx_sim_rd_mom12_1` | Technology-link momentum | Peer & link graphs, SEC filings & text | 1-3m | 1.01 | 1.01 | 1 |
| `rx_supply_custx_1d` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1d | 1.01 | 1.01 | 1 |
| `rx_stat_lagbeta_peer` | Attention-gap catch-up | Peer & link graphs, Daily prices & volume | 1d | 0.99 | 0.99 | 1 |
| `dx_ea_resid_reaction` | the reaction the numbers do not explain | Earnings calendar & estimates, Daily prices & volume | 1m | 0.95 | 0.66 | 6 |
| `dx_gov_distress_score` | a running count of warning filings | SEC filings & text, LLM scores | 3m | 0.95 | 0.59 | 6 |
| `rx_stat_attn_rev1` | Attention-gap catch-up | Peer & link graphs, Daily prices & volume | 1d | 0.95 | 0.95 | 1 |
| `dx_insider_sell_cluster` | discretionary selling by several officers | Insider trades, Daily prices & volume | 2m | 0.94 | 0.65 | 6 |
| `rx_event_guide_combo3_63` | Lead-lag and information propagation | Peer & link graphs, News, Institutional ownership | 1-3m | 0.94 | 0.94 | 1 |
| `rx_stat_pcpeer_ou` | Lead-lag and information propagation | Peer & link graphs, Daily prices & volume | 1w | 0.94 | 0.94 | 1 |
| `rx_supply_cust_1d` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1d | 0.94 | 0.94 | 1 |
| `rx_supply_sib_1d` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1d | 0.93 | 0.93 | 1 |
| `dx_cfo_surprise_late10q` | the cash-flow statement arrives later + Drift x concurrent 10-Q | Financial statements, Earnings calendar & estimates | 2m | 0.92 | 0.45 | 6 |
| `rx_supply_part_1d` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1d | 0.91 | 0.91 | 1 |
| `dx_insider_sell_cluster_redact` | discretionary selling by several officers + Redaction x short interest or insider selling | Insider trades, SEC filings & text | 2m | 0.90 | 0.64 | 6 |
| `rx_event_eanewsz_newsbz_63` | Earnings-announcement spillovers | Peer & link graphs, News, Daily prices & volume | 1-3m | 0.90 | 0.90 | 1 |
| `rx_own_press_peer1` | Common-ownership "connected stocks" (reversal) | Institutional ownership, Peer & link graphs | 1-5d | 0.89 | 0.89 | 1 |
| `rx_comp_mut_mom_6m` | Text-based (TNIC) peer momentum | Peer & link graphs, SEC filings & text | 1m | 0.88 | 0.88 | 1 |
| `dx_analyst_down_drift` | unprompted downgrades | Analyst actions, Earnings calendar & estimates, Daily prices & volume | 2w | 0.87 | 0.78 | 6 |
| `dx_insider_sell_cluster_offer` | discretionary selling by several officers + Insider buys x buyback | Insider trades, SEC filings & text | 2m | 0.87 | 0.52 | 6 |
| `rx_fund_pmom12_1_fm_xown` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1m | 0.87 | 0.87 | 1 |
| `rx_event_eanews_newsbz25_252` | Earnings-announcement spillovers | Peer & link graphs, News, Daily prices & volume | 1-3m | 0.85 | 0.85 | 1 |
| `rx_fund_pmom12_1_fm` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1m | 0.85 | 0.85 | 1 |
| `dx_footprint_rev` | Basket footprint | Intraday bars & trades, Macro, rates & ETFs | 1-5d | 0.84 | 0.73 | 6 |
| `dx_jev_mat_reversal` | fade moves without material news, follow moves with it | News, LLM scores, Daily prices & volume, SEC filings & text | 1w | 0.84 | 0.25 | 6 |
| `dx_stealth_restatement` | prior-period numbers that change quietly | Financial statements, SEC filings & text | 6m | 0.83 | 0.38 | 6 |
| `dx_insider_silence_thru_ea` | the routine seller who stops + Insider silence x earnings | Insider trades, Earnings calendar & estimates | 2m | 0.82 | 0.75 | 6 |
| `rx_fund_pmom12_1_fm_bar` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1m | 0.82 | 0.82 | 1 |
| `dx_auction_horizon_rev` | Passive share and index membership | Intraday bars & trades, Daily prices & volume | 1-5d | 0.81 | 0.67 | 6 |
| `dx_pt_rev_mom` | price-target revision momentum | Analyst actions, Daily prices & volume | 1m | 0.81 | 0.60 | 6 |
| `rx_sim_pc_other126` | Pseudo-conglomerates (complicated firms) | Peer & link graphs, Daily prices & volume | 1-3m | 0.81 | 0.81 | 1 |
| `dx_aday_beta_gate` | beta is paid on announcement days | Macro, rates & ETFs, Daily prices & volume | 1d | 0.79 | 0.76 | 6 |
| `rx_stat_peer_mom` | Correlation-peer momentum leg | Peer & link graphs, Daily prices & volume | 1m | 0.79 | 0.79 | 1 |
| `dx_recall_cluster` | repeated recalls | Alternative & government, Financial statements | 3-6m | 0.78 | 0.57 | 6 |
| `rx_supply_part_mom63` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1m | 0.76 | 0.76 | 1 |
| `rx_supply_part39_mom63` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 1m | 0.75 | 0.75 | 1 |
| `dx_news_sent_mom` | slow cumulative sentiment | News, LLM scores | 2m | 0.74 | 0.09 | 6 |
| `rx_event_shock_own13f_5` | Event-conditioned propagation | Peer & link graphs, Institutional ownership, Daily prices & volume | 1-5d | 0.74 | 0.74 | 1 |
| `dx_ea_reaction_split` | which part of the reaction carries the drift | Intraday bars & trades, Earnings calendar & estimates | 2w | 0.73 | 0.40 | 6 |
| `rx_news_peerrev21_skip1` | News co-mention momentum | Peer & link graphs, News | 1-4w | 0.73 | 0.73 | 1 |
| `dx_ea_return_busy` | consensus surprise from the announcement + Drift x attention | SEC filings & text, Daily prices & volume, Earnings calendar & estimates | 1-3m | 0.72 | 0.69 | 6 |
| `ea_return` | SUE + revenue surprise + announcement return | SEC filings & text, Daily prices & volume | 1-3m | 0.70 | 0.70 | 1 |
| `dx_qend_window_dressing` | reported holdings and the turn of the quarter | Institutional ownership, Daily prices & volume | 1-2w | 0.69 | 0.45 | 6 |
| `rx_event_ea_own13f_pre` | Earnings-announcement spillovers | Peer & link graphs, Institutional ownership, Earnings calendar & estimates | 1-10d | 0.67 | 0.67 | 1 |
| `rx_fund_pmom126_k25` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1m | 0.67 | 0.67 | 1 |
| `dx_basket_footprint_rev` | reversal of moves that arrived with the basket | Intraday bars & trades, Macro, rates & ETFs | 1-5d | 0.66 | 0.34 | 6 |
| `dx_credit_to_equity` | credit moves and levered firms | Macro, rates & ETFs, Financial statements | 1-5d | 0.65 | 0.37 | 6 |
| `dx_ea_surprise_high` | consensus surprise from the announcement + Surprise x 52-week high | Earnings calendar & estimates, Daily prices & volume | 1m | 0.63 | 0.40 | 6 |
| `rx_stat_peer_mom_xown` | Correlation-peer momentum leg | Peer & link graphs, Daily prices & volume | 1m | 0.63 | 0.63 | 1 |
| `dx_ea_surprise_opacity` | consensus surprise from the announcement + Surprise x reporting opacity | Earnings calendar & estimates, Financial statements | 1m | 0.62 | 0.35 | 6 |
| `dx_guide_own_drift` | the firm's own guidance changes | News, LLM scores | 1m | 0.62 | 0.58 | 6 |
| `dx_intraday_delay_d_etf` | Slow followers | Intraday bars & trades, Macro, rates & ETFs | 1-3m | 0.62 | 0.62 | 1 |
| `rx_event_eanews_tnic3_42` | Earnings-announcement spillovers | Peer & link graphs, Earnings calendar & estimates, Daily prices & volume | 1-4w | 0.62 | 0.62 | 1 |
| `dx_competition_centrality` | being named as a competitor | Peer & link graphs, SEC filings & text | 3-12m | 0.61 | 0.58 | 6 |
| `dx_ea_concurrent_filing` | drift when the 10-K or 10-Q lands with the release | Earnings calendar & estimates, SEC filings & text | 1m | 0.61 | 0.31 | 6 |
| `rx_stat_lagbeta_mkt` | Attention-gap catch-up | Peer & link graphs, Daily prices & volume | 1d | 0.61 | 0.61 | 1 |
| `dx_delay_gated_catchup` | Slow followers | Intraday bars & trades, Macro, rates & ETFs | 1-5d | 0.58 | 0.42 | 6 |
| `dx_analyst_coaction_graph` | shared analysts recovered from the timing of broker actions (crossover) | Peer & link graphs, Analyst actions | 1m | 0.57 | 0.28 | 6 |
| `rx_fund_pmom12_1_k50` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1m | 0.57 | 0.57 | 1 |
| `dx_ea_nowcast_links` | predicting the surprise from linked firms that already reported | Earnings calendar & estimates, Peer & link graphs | 1m | 0.55 | 0.24 | 6 |
| `dx_innov_efficiency` | patents per dollar of R&D | Alternative & government, Financial statements | 6-12m | 0.55 | 0.23 | 6 |
| `rx_event_pt_sic_21` | Lead-lag and information propagation | Peer & link graphs, Analyst actions | 1-4w | 0.55 | 0.55 | 1 |
| `rx_event_shock_newsbz_1` | Event-conditioned propagation | Peer & link graphs, News, Daily prices & volume | 1d | 0.54 | 0.54 | 1 |
| `rx_news_peerrev21` | News co-mention momentum | Peer & link graphs, News | 1-4w | 0.53 | 0.53 | 1 |
| `rx_supply_supp_ewm10` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 2w | 0.53 | 0.53 | 1 |
| `dx_delay_gated_catchup_d_plain` | Slow followers | Daily prices & volume, Macro, rates & ETFs | 1-5d | 0.52 | 0.52 | 1 |
| `rx_supply_part_ewm10` | Customer/supplier momentum | Peer & link graphs, SEC filings & text | 2w | 0.51 | 0.51 | 1 |
| `rx_fund_pmom12_1_k50_xown` | Lead-lag and information propagation | Peer & link graphs, Financial statements | 1m | 0.49 | 0.49 | 1 |
| `dx_wiki_pre_earnings` | attention before the announcement | Alternative & government, Earnings calendar & estimates | 1-3m | 0.47 | 0.24 | 6 |
| `dx_gov_dependency` | exposure to government demand | Alternative & government, Financial statements | 6-12m | 0.46 | 0.10 | 6 |
| `dx_index_share_rebal` | quarterly share-count rebalances | Dividends & index events, Institutional ownership, Financial statements | 1-3w | 0.46 | 0.32 | 6 |
| `dx_short_report_drift` | public short theses | News, Daily prices & volume | 1m | 0.46 | −0.11 | 6 |
| `dx_jev_stale_fade` | reaction to old news | News, LLM scores, Daily prices & volume | 1w | 0.45 | 0.18 | 6 |
| `dx_runway_offering_risk` | who has to raise equity next | Financial statements, SEC filings & text | 1-3m | 0.45 | 0.30 | 6 |
| `dx_legal_shock_drift` | investigations and litigation | News, LLM scores, Daily prices & volume | 1m | 0.43 | 0.30 | 6 |
| `dx_trial_quiet_termination` | a late-stage trial stopped without a press release | Alternative & government, News, LLM scores | 5-40d | 0.43 | 0.23 | 6 |
| `dx_cfo_exit_abrupt` | the CFO leaves without a story | SEC filings & text, LLM scores | 2m | 0.42 | 0.41 | 6 |
| `dx_insider_trait` | insiders with a record of trading before earnings | Insider trades, Earnings calendar & estimates | 1m | 0.41 | 0.21 | 6 |
| `dx_nongaap_gap` | recurring exclusions | Earnings calendar & estimates, Financial statements | 3m | 0.40 | 0.18 | 6 |
| `dx_moat_persistence` | profitability that competitors cannot reach | Financial statements, Peer & link graphs | 12m | 0.36 | 0.28 | 6 |
| `dx_short_news_day` | shorting on news days (crossover) | Short selling, News | 1-4w | 0.36 | 0.10 | 6 |
| `dx_common_blockholder` | firms that share a 5% holder | Peer & link graphs, Institutional ownership | 1-4w | 0.32 | 0.13 | 6 |
| `dx_fomc_cycle_xs` | the cross-section over the FOMC cycle | Macro, rates & ETFs, Daily prices & volume | 1w | 0.32 | 0.24 | 6 |
| `dx_activism_threat` | peers of targets and vulnerable firms | Institutional ownership, Peer & link graphs, Financial statements | 3-12m | 0.28 | 0.04 | 6 |
| `dx_buyback_announce_cond` | announcements, conditioned | News, Daily prices & volume | 1-12m | 0.28 | −0.15 | 6 |
| `dx_pt_implied_ret` | target-implied return within industry, and target dispersion | Analyst actions, Daily prices & volume | 2m | 0.28 | −0.06 | 6 |
| `rx_event_shock_tnic3_gap1` | Event-conditioned propagation | Peer & link graphs, Daily prices & volume | 1d | 0.28 | 0.28 | 1 |
| `dx_llm_buyback_plan` | announcements, conditioned | SEC filings & text, LLM scores | 3-12m | 0.24 | 0.17 | 6 |
| `dx_tax_loss_owner_calendar` | tax-loss selling by owner type | Institutional ownership, Daily prices & volume | 1-4w | 0.23 | −0.01 | 6 |
| `rx_event_eps_tnic3k25_42` | Earnings-announcement spillovers | Peer & link graphs, Earnings calendar & estimates | 1-4w | 0.23 | 0.23 | 1 |
| `dx_short_pre_ea` | abnormal shorting before earnings (crossover) | Short selling, Earnings calendar & estimates, Intraday bars & trades | 1-4w | 0.19 | 0.00 | 6 |
| `rx_event_rating_own13f_63` | Lead-lag and information propagation | Peer & link graphs, Institutional ownership, Analyst actions | 1-3m | 0.19 | 0.19 | 1 |
| `dx_ea_seasonality` | surprised by the unsurprising | Financial statements, Earnings calendar & estimates | 2w | 0.17 | 0.03 | 6 |
| `dx_fx_sales_shock` | currency moves weighted by foreign sales | Financial statements, Macro, rates & ETFs | 1-6m | 0.14 | −0.04 | 6 |
| `dx_llm_capex_plan` | stated investment plans | SEC filings & text, LLM scores | 3-12m | 0.14 | −0.03 | 6 |
| `dx_rival_deal_spillover` | rivals of acquisition targets | SEC filings & text, Peer & link graphs | 1-6m | 0.14 | 0.09 | 6 |
| `dx_ea_winner_runup` | past winners around earnings | Earnings calendar & estimates, Daily prices & volume | 1w | 0.09 | 0.09 | 6 |
| `dx_news_sent_mom_ev` | slow cumulative sentiment | News, LLM scores | 2m | 0.08 | −0.07 | 6 |
| `dx_short_utilisation` | short interest against lendable supply (thin sample) | Short selling, Institutional ownership | 1-3m | 0.08 | −0.06 | 6 |
| `dx_fomc_constrained_lag` | constrained firms after a policy surprise (crossover) | Macro, rates & ETFs, Financial statements | 1w | 0.01 | −0.19 | 6 |
| `dx_tenk_filing_drift` | the reaction to the 10-K itself | SEC filings & text, Daily prices & volume | 2m | 0.01 | −0.13 | 6 |
| `dx_buyback_with_insider_selling` | the firm buys while insiders sell | Insider trades, Financial statements | 3m | −0.00 | −0.05 | 6 |
| `dx_penny_beat_quality` | small beats made with low-quality earnings | Earnings calendar & estimates, Financial statements | 6m | −0.02 | −0.09 | 6 |
| `dx_secondary_supply_recovery` | after a block of new supply | SEC filings & text, Daily prices & volume | 3-10d | −0.06 | −0.22 | 6 |
| `value_composite` | Composite value, industry-neutral | Financial statements, Daily prices & volume | 6-12m | −0.10 | −0.10 | 1 |
| `dx_gov_obligation_growth` | federal obligations as a revenue nowcast | Alternative & government, Financial statements | 1-6m | −0.11 | −0.21 | 6 |
| `dx_peer_short_flow` | shorting in a stock's peers | Short selling, Peer & link graphs, Intraday bars & trades | 1-3m | −0.11 | −0.32 | 6 |
| `dx_arb_net_position` | hedge-fund holdings minus short interest (thin sample) | Short selling, Institutional ownership | 1-3m | −0.12 | −0.20 | 6 |
| `ebit_ev` | Composite value, industry-neutral | Financial statements, Daily prices & volume | 6-12m | −0.12 | −0.12 | 1 |
| `dx_short_exdiv_cover` | covering ahead of ex-dividend dates | Dividends & index events, Short selling | 1-2w | −0.18 | −0.61 | 6 |
| `dx_sp500_queue` | the eligibility queue for S&P 500 addition | Dividends & index events, Financial statements | 1-3m | −0.22 | −0.25 | 6 |
| `dx_llm_rf_specific` | what the new risk factor is about | SEC filings & text, LLM scores | 1-6m | −0.24 | −0.44 | 6 |
| `dx_llm_moving_targets` | metrics that disappear from the release | SEC filings & text, LLM scores | 1-3m | −0.26 | −0.45 | 6 |
| `dx_abtone_pr` | abnormally upbeat earnings releases | SEC filings & text, Earnings calendar & estimates | 1-3m | −0.28 | −0.36 | 6 |
| `dx_comp_window_selling` | employee selling when the window reopens (crossover) | Financial statements, Earnings calendar & estimates | 1w | −0.53 | −0.82 | 6 |
| `dx_split_announce_drift` | forward splits | News, Dividends & index events | 1m | −0.65 | −0.81 | 6 |
| `dx_wiki_abn_attention` | abnormal page views | Alternative & government, News | 1-4w | −1.03 | −1.11 | 6 |
