# Cluster brief: company links

*For the ideation agents covering **company links**: the stored firm graph (SIC, Hoberg-Phillips TNIC and FIC, news co-mentions, common 13F ownership, 10%-customer disclosures) and the graphs the research code builds (competitors and supply chain named in filings, 10-K text similarity, holder-portfolio pressure, shared blockholders, price-learned and fundamental-similarity peers). Read the shared instructions and the data card first.*

## Proposed split: two agents

This cluster had 99 old ideas, many of them one template repeated over graphs: a stock's one-day return against its peers' one-day return. One agent would likely run that template again on every graph. So we propose **two ideation agents**, split by *why* a link should carry information. They share the data card and this brief; each takes one focus below and writes its own file.

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| LK-E | **Economic links:** customers, suppliers, partners, competitors, text and industry similarity, fundamental similarity. Information about a firm's business spreads slowly to its trading partners and rivals. | `docs/alpha_research/ideas/links_economic.md` | `LE` |
| LK-C | **Co-attention and co-movement links:** news co-mentions, common ownership and shared blockholders, price-learned graphs, and combining graphs. Attention, flows and trading tie stocks together whatever their business. | `docs/alpha_research/ideas/links_comovement.md` | `LC` |

If the cluster is run as **one agent**, write to `docs/alpha_research/ideas/company_links.md` with prefix `LK` and cover both focuses.

Stay in your focus. If an idea clearly belongs to the other focus, list it briefly at the end under **"For the other links agent"**. Ideas that combine an economic graph with a co-movement graph can go in either file; place them by the mechanism you rely on.

## What this data is good for

A link says which other stocks matter for this one. The signal is what happens to the linked stocks:
- their returns;
- their volume;
- their shocks.

The edge rarely comes from one stock's own data. It comes from:

- **slow diffusion:** news about a customer, rival or similar firm reaches the linked stock days to months late, especially when the link is hard to see (cross-industry, text-based, in a small firm);
- **shared flows and attention:** common holders, news co-coverage and index or style trading move linked stocks together for non-fundamental reasons, which later revert;
- **relative value within a linked group:** a stock that drifts from the peers it usually tracks.

The graphs differ a lot in density, coverage and timing. Their overlap is low (on the top 1,000, top-10 peer sets of two kinds overlap by 2-24%), so the same idea on two graphs is often two different ideas.

## Questions to start from, per focus

These are starting points, not a checklist.

**LK-E: economic links**

*Customers, suppliers and partners*
- Customer momentum (Cohen-Frazzini): do suppliers lag their customers' returns? Is the lag longer upstream or downstream? Does it scale with dependence: % of revenue, number of filings naming the link, customer concentration?
- Second-degree links: co-suppliers of one customer, co-customers of one supplier. Does a shock to a shared customer reach all its suppliers at the same speed?
- Partners and alliances: do joint-venture and collaboration partners behave like customers, like competitors, or like neither?
- Network position as a characteristic: number of customers, being a hub, distance from final consumers (upstreamness). Do these predict returns (a risk premium, a complexity discount) or only how fast information arrives (a conditioner)?

*Competitors*
- Does good news for a rival help (a shared industry shock) or hurt (lost market share)? What decides which: mutual naming against one-way naming, cross-industry rivals, size gap, industry concentration?
- Being named by many filers (centrality): attention, market power, or a target on one's back?
- Graph changes as events: a new rival named in this year's 10-K, a rival dropped, a firm newly naming *us*. These are dated at the 10-K's acceptance.

*Text and industry similarity*
- Text peers outside the SIC industry: are less visible peers slower to price shared news (Hoberg-Phillips)?
- Business similarity against risk-factor similarity against technology (R&D paragraph) similarity: which spreads which kind of news, and how fast?
- Product-market moves: a firm whose peer set changes is moving into new markets. Does this predict anything? Does it matter how fluid its market is (competitors' text moving towards it)?
- Pseudo-conglomerates: firms that behave like a mix of industries lag their component industries' moves (Cohen-Lou).
- Fundamental-similarity peers (balance sheet, margins, growth): characteristic-peer momentum against short reversal.

*Relative value within economic groups*
- Own residual return against the economic peers' over days to weeks. When does the gap close by the stock moving, and when by the peers? Does it depend on link type, size or attention?

**LK-C: co-attention and co-movement links**

*News co-mentions*
- One-day catch-up and reversal along co-mention links. Which part is attention spilling over, and which is shared news?
- Pair weights: PMI against raw counts; new pairs against long-standing ones; pairs co-mentioned outside their industry.
- Attention spillovers: when a co-mentioned peer has an extreme move or volume shock (price-derived), does the stock get attention and then revert?

*Ownership*
- Holder-portfolio pressure: when the stock's holders' other positions move sharply, does the stock follow, and then revert? Which holders matter (high turnover, concentrated)? This was the strongest old ownership idea; look for new constructions.
- Fire-sale propagation: a crash in a holder's other big positions as a predictor of selling here.
- Changes in connectedness: does a stock that gains common holders start to co-move more, and does that predict anything?
- Shared 5% blockholders: do blocks link firms more tightly than diffuse 13F ownership?

*Price-learned graphs as benchmark and filter*
- An economic link without return correlation (slow diffusion) against a return correlation without an economic link (flow co-movement). Do the first drift and the second revert?
- Lead-lag within linked groups: large leads small, liquid leads illiquid, more-covered leads less-covered. Does a link make the lead-lag stronger than the same pair formed on returns alone?

*Combining graphs*
- Agreement: is a pair linked in two kinds (e.g. news and text similarity) stronger than one linked in one?
- Disagreement as information: peers by industry say up, peers by holders say down.
- Degree and centrality as conditioners: well-connected stocks get information first; isolated ones lag.

**Both focuses**
- Horizon: one-day propagation, one-to-four-week catch-up, one-to-twelve-month peer momentum. Say which.
- The smaller half of the universe (ranks 1,001-2,000) should follow more slowly; say where you expect the effect.
- Price-derived events travelling along links are in scope: return shocks, volume shocks, gaps, 52-week highs. Events from other sources (earnings, news events defined by channel or content, analyst actions, insider trades) go under "Cross-source ideas"; several of the old library's spillover ideas were of that kind. Plain article counts are in scope as attention (card 2e).

## Pitfalls specific to this data

- **Peer signals rediscover known factors.**
  - A one-day peer spread is mostly the stock's own short-term reversal.
  - Peer momentum on SIC or TNIC peers is mostly industry momentum.

  Use market-residual returns, state which control the idea must beat (own reversal, industry momentum), and say what the link adds over SIC peers.
- **Timing of graphs:**
  - always use `known`, never `period`;
  - TNIC year *t* is usable only from July of *t*+1;
  - FIC stops being usable in early 2018;
  - `news_massive` is usable only from 2022; Massive's per-ticker `sentiment` is empty before 2024-07 and can't be used;
  - our own text-similarity graphs (card 2c) start at the 2009-12 month end;
  - 10-K-based graphs change once a year per firm, at the filing's acceptance.
- **Text links in the smaller half.** Filing text covers only companies ever in the old top 1,000 until the SEC extension finishes, so text-built graphs barely reach ranks 1,001-2,000 and their coverage there is a biased sample ([decision 3](../decisions.md)).
- **Graph changes as events** must be dated at the `known` of the filing or month end that changed the graph, not at the fiscal period.
- **Coverage differs widely.** Per day, about 60-90 member suppliers have a 10%-customer edge, and about 1,800-1,900 members have SIC peers. A sparse graph leaves most stocks without a signal. Say how a missing value is filled: zero, or a fallback graph.
- **Hubs and density.**
  - Mega-caps are named by many filers and co-mentioned with everyone.
  - SIC and 13F graphs are nearly complete.

  Normalise by degree, cap hubs, or use top-*k* cuts, and say which.
- **Hindsight in identities.** Name and gvkey matching use the full history; backfilled SIC codes (`pit` false) use hindsight. Hoberg-Phillips data is the current vintage. The alias blacklists and common-word filters of the text graphs were also set on the full history (card, General rules).
- **Related entities.** Parent and subsidiary or tracking stocks can look like peers (`shared_text` in TNIC). Two share classes of one company are never linked.
- **Mergers.** A link to a firm being acquired carries deal news, not business news. Say whether to drop pending targets (needs another source) or accept the noise.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map of what has been tried, not as a target. Most used other data too, shown in the "Other data" column.

**Old results used same-close timing.** The old library computed each score from session *t*'s close and filled at that same close. Round 2 decides at 15:30 and fills at the close ([decision 1](../decisions.md)), so the one-day results below (`_1d`, `rev1`, `peer1`, lag betas) overstate what is reachable. A one-day link idea now uses the peers' move up to 15:30 on *t* from the 15:30 snapshot, or the full bars to *t*−1, and should say which.

**The "What it tested" column is the old theme label**, not always a description. The `rx_sim_txt_*` ideas use our own monthly 10-K text graph (card 2c), not Hoberg-Phillips TNIC, and several of them are one-day lead-lag or spread-reversal ideas, not momentum.

**Most old link ideas (the `rx_` ones) were tested as a single variant.** Their best and median are the same number, so they were not checked across lookbacks. The `dx_` ideas had six variants each.

- **Strongest: one-day propagation and peer-spread reversal.** A stock's one-day return against its linked peers', or its catch-up to peers' last-day move.
  - **10-K text similarity:** `rx_sim_txt_leadlag_xown` 2.29, `rx_sim_txt_rev1_vs` 2.21.
  - **Competitors named in filings:** `rx_supply_comptext_sprev1` 2.18, `rx_comp_spread_1d` 1.97, `rx_comp_any_leadlag_1d` 1.73.
  - **News co-mentions:** `rx_news_rev1*`, 1.55-1.91.
  - **Fundamental-similarity peers:** `rx_fund_*` one-day and reversal-momentum variants, 1.21-1.73.
  - **Customers and suppliers:** `rx_supply_*` one-day variants, 0.91-1.42.
  - **Industry lag betas** (price-learned): `rx_stat_lagbeta_ind` 1.45.
- **Reversal masked by materiality or a pending event** was the strongest group touching this data: `dx_rev_material_mask` (2.41 best, 2.38 median), its graph and fundamentals variants (1.87, 1.77) and `dx_rev_pending_mask` (1.64). These are mainly news, filings and event ideas, with the graph as one input.
- **Holder-portfolio pressure** along 13F links: `rx_own_press_*`, 0.89-1.70.
- **Slower peer momentum (one to three months): about 0.5-1.3.**
  - Text and competitor peers: 0.88-1.29.
  - Technology-paragraph peers: 1.01.
  - Correlation peers: 0.63-0.79.
  - Supply-chain partners: 0.51-0.76.
  - Fundamental peers: 0.49-0.87.
- **Event spillovers along links: mostly 0.2-0.9.** The best was competitors' news around earnings (`rx_event_comp_news`, 1.17-1.20). Earnings-surprise spillovers on TNIC were weak (0.23).
- **Weak: the other six-variant `dx_` link ideas**, at about 0.6 or below:
  - competition centrality 0.61;
  - shared analysts 0.57;
  - nowcasting surprises from linked firms 0.55;
  - moats 0.36;
  - shared blockholders 0.32;
  - activism threat 0.28;
  - rivals of acquisition targets 0.14;
  - peers' short flow −0.11;
  - peers of peers −0.13.

The larger universe should help propagation ideas, since small, less-followed firms are the slow followers. Text-based graphs will also gain coverage once the filing text covers the top 2,000.

### The 99 old ideas that used peer & link graphs data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_rev_material_mask` | Reversal x materiality | News, LLM scores, SEC filings & text | 1d | 2.41 | 2.38 | 6 |
| `rx_sim_txt_leadlag_xown` | Text-based (TNIC) peer momentum | SEC filings & text | 1d | 2.29 | 2.29 | 1 |
| `rx_sim_txt_rev1_vs` | Text-based (TNIC) peer momentum | SEC filings & text | 1d | 2.21 | 2.21 | 1 |
| `rx_supply_comptext_sprev1` | One-day reversal of the own-minus-competitors spread; competitors named in the supply-chain text scan (card 2b) | SEC filings & text | 1d | 2.18 | 2.18 | 1 |
| `rx_comp_spread_1d` | Lead-lag and information propagation | SEC filings & text | 1d | 1.97 | 1.97 | 1 |
| `rx_news_rev1_nonews` | News co-mention momentum | News | 1d | 1.91 | 1.91 | 1 |
| `rx_news_rev1_attn` | News co-mention momentum | News | 1d-1w | 1.89 | 1.89 | 1 |
| `dx_rev_material_mask_newsgraph` | Reversal x materiality | News, LLM scores, SEC filings & text | 1d | 1.87 | 1.69 | 6 |
| `rx_news_rev1` | News co-mention momentum | News | 1d | 1.82 | 1.82 | 1 |
| `rx_news_rev1_pmi` | News co-mention momentum | News | 1d | 1.82 | 1.82 | 1 |
| `dx_rev_material_mask_fund` | Reversal x materiality | Financial statements, News, LLM scores, SEC filings & text | 1d | 1.77 | 1.56 | 6 |
| `rx_comp_any_leadlag_1d` | Lead-lag and information propagation | SEC filings & text | 1d | 1.73 | 1.73 | 1 |
| `rx_fund_revmom_k25_xown` | Lead-lag and information propagation | Financial statements | 1-4w | 1.73 | 1.73 | 1 |
| `rx_own_press_peer21_orth` | Common-ownership "connected stocks" (reversal) | Institutional ownership | 1-4w | 1.70 | 1.70 | 1 |
| `rx_fund_rev1_style` | Lead-lag and information propagation | Financial statements | 1-5d | 1.66 | 1.66 | 1 |
| `rx_news_rev1_xsic` | News co-mention momentum | News | 1d | 1.65 | 1.65 | 1 |
| `dx_rev_pending_mask` | Reversal x pending event | SEC filings & text, Earnings calendar & estimates, Insider trades | 1d | 1.64 | 1.48 | 6 |
| `rx_news_rev1_peerrev` | News co-mention momentum | News | 1d-1w | 1.62 | 1.62 | 1 |
| `rx_news_rev1_tnic` | News co-mention momentum | News | 1d | 1.62 | 1.62 | 1 |
| `rx_fund_rev1_ops` | Lead-lag and information propagation | Financial statements | 1-5d | 1.60 | 1.60 | 1 |
| `rx_fund_revmom_fm_xown` | Lead-lag and information propagation | Financial statements | 1-4w | 1.60 | 1.60 | 1 |
| `rx_fund_revmom_k25` | Lead-lag and information propagation | Financial statements | 1-4w | 1.59 | 1.59 | 1 |
| `rx_fund_revmom_fm` | Lead-lag and information propagation | Financial statements | 1-4w | 1.58 | 1.58 | 1 |
| `rx_news_rev1_ewm2` | News co-mention momentum | News | 1-3d | 1.55 | 1.55 | 1 |
| `rx_sim_txt_rev10_o3` | Text-based (TNIC) peer momentum | SEC filings & text | 1w | 1.52 | 1.52 | 1 |
| `rx_own_press_rel_peer1` | Common-ownership "connected stocks" (reversal) | Institutional ownership | 1-5d | 1.45 | 1.45 | 1 |
| `rx_stat_lagbeta_ind` | Attention-gap catch-up | Daily prices & volume | 1d | 1.45 | 1.45 | 1 |
| `rx_comp_leadlag_1d` | Lead-lag and information propagation | SEC filings & text | 1d | 1.44 | 1.44 | 1 |
| `rx_supply_cust_sprev1` | Customer/supplier momentum | SEC filings & text | 1d | 1.42 | 1.42 | 1 |
| `rx_comp_bad_leadlag_1d` | Event-conditioned propagation | SEC filings & text | 1d | 1.40 | 1.40 | 1 |
| `rx_supply_cocust_sprev1` | Customer/supplier momentum | SEC filings & text | 1d | 1.40 | 1.40 | 1 |
| `rx_supply_sib_sprev1` | Customer/supplier momentum | SEC filings & text | 1d | 1.40 | 1.40 | 1 |
| `rx_supply_prop1d_combo` | Customer/supplier momentum | SEC filings & text | 1d | 1.39 | 1.39 | 1 |
| `rx_sim_txt_mom_combo_xown` | Text-based (TNIC) peer momentum | SEC filings & text | 1-3m | 1.29 | 1.29 | 1 |
| `rx_fund_rev2_k50` | Lead-lag and information propagation | Financial statements | 1-5d | 1.28 | 1.28 | 1 |
| `rx_own_press_peer1_orth` | Common-ownership "connected stocks" (reversal) | Institutional ownership | 1-5d | 1.28 | 1.28 | 1 |
| `rx_stat_coint` | Lead-lag and information propagation | Daily prices & volume | 2w | 1.28 | 1.28 | 1 |
| `rx_stat_pcpeer_rev1` | Lead-lag and information propagation | Daily prices & volume | 1d | 1.27 | 1.27 | 1 |
| `rx_sim_txt_mom_combo` | Text-based (TNIC) peer momentum | SEC filings & text | 1-3m | 1.26 | 1.26 | 1 |
| `rx_fund_rev2_k25_xown` | Lead-lag and information propagation | Financial statements | 1-5d | 1.23 | 1.23 | 1 |
| `rx_supply_tp_1d` | Customer/supplier momentum | SEC filings & text | 1d | 1.22 | 1.22 | 1 |
| `rx_comp_xsic_leadlag_1d` | Lead-lag and information propagation | SEC filings & text | 1d | 1.21 | 1.21 | 1 |
| `rx_fund_rev1_ops_xown` | Lead-lag and information propagation | Financial statements | 1-5d | 1.21 | 1.21 | 1 |
| `rx_event_comp_news_noeps` | Earnings-announcement spillovers | News, Analyst actions | 1-3m | 1.20 | 1.20 | 1 |
| `rx_event_comp_news` | Earnings-announcement spillovers | News, Earnings calendar & estimates, Analyst actions | 1-3m | 1.17 | 1.17 | 1 |
| `rx_own_press_hiturn_spread21` | Common-ownership "connected stocks" (reversal) | Institutional ownership | 1-4w | 1.14 | 1.14 | 1 |
| `rx_comp_any_mom_12_1` | Text-based (TNIC) peer momentum | SEC filings & text | 1m | 1.13 | 1.13 | 1 |
| `rx_comp_sym_mom_12_1` | Text-based (TNIC) peer momentum | SEC filings & text | 1m | 1.12 | 1.12 | 1 |
| `rx_news_peer1_big` | News co-mention momentum | News | 1d | 1.08 | 1.08 | 1 |
| `rx_comp_sym_mom_12_1_xown` | Text-based (TNIC) peer momentum | SEC filings & text | 1m | 1.03 | 1.03 | 1 |
| `rx_own_press_peer21` | Common-ownership "connected stocks" (reversal) | Institutional ownership | 1-4w | 1.02 | 1.02 | 1 |
| `rx_stat_ll_sic` | Price-learned lead-lag graph | Daily prices & volume | 1w | 1.02 | 1.02 | 1 |
| `rx_news_peer1` | News co-mention momentum | News | 1d | 1.01 | 1.01 | 1 |
| `rx_sim_rd_mom12_1` | Technology-link momentum | SEC filings & text | 1-3m | 1.01 | 1.01 | 1 |
| `rx_supply_custx_1d` | Customer/supplier momentum | SEC filings & text | 1d | 1.01 | 1.01 | 1 |
| `rx_stat_lagbeta_peer` | Attention-gap catch-up | Daily prices & volume | 1d | 0.99 | 0.99 | 1 |
| `rx_stat_attn_rev1` | Attention-gap catch-up | Daily prices & volume | 1d | 0.95 | 0.95 | 1 |
| `rx_event_guide_combo3_63` | Lead-lag and information propagation | News, Institutional ownership | 1-3m | 0.94 | 0.94 | 1 |
| `rx_stat_pcpeer_ou` | Lead-lag and information propagation | Daily prices & volume | 1w | 0.94 | 0.94 | 1 |
| `rx_supply_cust_1d` | Customer/supplier momentum | SEC filings & text | 1d | 0.94 | 0.94 | 1 |
| `rx_supply_sib_1d` | Customer/supplier momentum | SEC filings & text | 1d | 0.93 | 0.93 | 1 |
| `rx_supply_part_1d` | Customer/supplier momentum | SEC filings & text | 1d | 0.91 | 0.91 | 1 |
| `rx_event_eanewsz_newsbz_63` | Earnings-announcement spillovers | News, Daily prices & volume | 1-3m | 0.90 | 0.90 | 1 |
| `rx_own_press_peer1` | Common-ownership "connected stocks" (reversal) | Institutional ownership | 1-5d | 0.89 | 0.89 | 1 |
| `rx_comp_mut_mom_6m` | Text-based (TNIC) peer momentum | SEC filings & text | 1m | 0.88 | 0.88 | 1 |
| `rx_fund_pmom12_1_fm_xown` | Lead-lag and information propagation | Financial statements | 1m | 0.87 | 0.87 | 1 |
| `rx_event_eanews_newsbz25_252` | Earnings-announcement spillovers | News, Daily prices & volume | 1-3m | 0.85 | 0.85 | 1 |
| `rx_fund_pmom12_1_fm` | Lead-lag and information propagation | Financial statements | 1m | 0.85 | 0.85 | 1 |
| `rx_fund_pmom12_1_fm_bar` | Lead-lag and information propagation | Financial statements | 1m | 0.82 | 0.82 | 1 |
| `rx_sim_pc_other126` | Pseudo-conglomerates (complicated firms) | Daily prices & volume | 1-3m | 0.81 | 0.81 | 1 |
| `rx_stat_peer_mom` | Correlation-peer momentum leg | Daily prices & volume | 1m | 0.79 | 0.79 | 1 |
| `rx_supply_part_mom63` | Customer/supplier momentum | SEC filings & text | 1m | 0.76 | 0.76 | 1 |
| `rx_supply_part39_mom63` | Customer/supplier momentum | SEC filings & text | 1m | 0.75 | 0.75 | 1 |
| `rx_event_shock_own13f_5` | Event-conditioned propagation | Institutional ownership, Daily prices & volume | 1-5d | 0.74 | 0.74 | 1 |
| `rx_news_peerrev21_skip1` | News co-mention momentum | News | 1-4w | 0.73 | 0.73 | 1 |
| `rx_event_ea_own13f_pre` | Earnings-announcement spillovers | Institutional ownership, Earnings calendar & estimates | 1-10d | 0.67 | 0.67 | 1 |
| `rx_fund_pmom126_k25` | Lead-lag and information propagation | Financial statements | 1m | 0.67 | 0.67 | 1 |
| `rx_stat_peer_mom_xown` | Correlation-peer momentum leg | Daily prices & volume | 1m | 0.63 | 0.63 | 1 |
| `rx_event_eanews_tnic3_42` | Earnings-announcement spillovers | Earnings calendar & estimates, Daily prices & volume | 1-4w | 0.62 | 0.62 | 1 |
| `dx_competition_centrality` | being named as a competitor | SEC filings & text | 3-12m | 0.61 | 0.58 | 6 |
| `rx_stat_lagbeta_mkt` | Attention-gap catch-up | Daily prices & volume | 1d | 0.61 | 0.61 | 1 |
| `dx_analyst_coaction_graph` | shared analysts recovered from the timing of broker actions (crossover) | Analyst actions | 1m | 0.57 | 0.28 | 6 |
| `rx_fund_pmom12_1_k50` | Lead-lag and information propagation | Financial statements | 1m | 0.57 | 0.57 | 1 |
| `dx_ea_nowcast_links` | predicting the surprise from linked firms that already reported | Earnings calendar & estimates | 1m | 0.55 | 0.24 | 6 |
| `rx_event_pt_sic_21` | Lead-lag and information propagation | Analyst actions | 1-4w | 0.55 | 0.55 | 1 |
| `rx_event_shock_newsbz_1` | Event-conditioned propagation | News, Daily prices & volume | 1d | 0.54 | 0.54 | 1 |
| `rx_news_peerrev21` | News co-mention momentum | News | 1-4w | 0.53 | 0.53 | 1 |
| `rx_supply_supp_ewm10` | Customer/supplier momentum | SEC filings & text | 2w | 0.53 | 0.53 | 1 |
| `rx_supply_part_ewm10` | Customer/supplier momentum | SEC filings & text | 2w | 0.51 | 0.51 | 1 |
| `rx_fund_pmom12_1_k50_xown` | Lead-lag and information propagation | Financial statements | 1m | 0.49 | 0.49 | 1 |
| `dx_moat_persistence` | profitability that competitors cannot reach | Financial statements | 12m | 0.36 | 0.28 | 6 |
| `dx_common_blockholder` | firms that share a 5% holder | Institutional ownership | 1-4w | 0.32 | 0.13 | 6 |
| `dx_activism_threat` | peers of targets and vulnerable firms | Institutional ownership, Financial statements | 3-12m | 0.28 | 0.04 | 6 |
| `rx_event_shock_tnic3_gap1` | Event-conditioned propagation | Daily prices & volume | 1d | 0.28 | 0.28 | 1 |
| `rx_event_eps_tnic3k25_42` | Earnings-announcement spillovers | Earnings calendar & estimates | 1-4w | 0.23 | 0.23 | 1 |
| `rx_event_rating_own13f_63` | Lead-lag and information propagation | Institutional ownership, Analyst actions | 1-3m | 0.19 | 0.19 | 1 |
| `dx_rival_deal_spillover` | rivals of acquisition targets | SEC filings & text | 1-6m | 0.14 | 0.09 | 6 |
| `dx_peer_short_flow` | shorting in a stock's peers | Short selling, Intraday bars & trades | 1-3m | −0.11 | −0.32 | 6 |
| `dx_two_hop_peers` | peers of peers, on the top-10 business-text graph (card 2c) | SEC filings & text | 1-3m | −0.13 | −0.24 | 6 |
