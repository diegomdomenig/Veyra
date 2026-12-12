# Relationship alphas: summary of the first research round

**Round dates:** 2026-12-12. **Window:** in-sample 2012-01-03 to 2019-12-31 only; the pseudo-holdout and the holdout were not read.

**Scope:** family B, daily close-to-close relationship alphas. Eight research areas each built their own relationship graphs and tested two bets:
- **reversion:** a stock moved away from its peers and comes back;
- **propagation:** peers moved and the stock catches up.

**Detail:** each area's full report is in `reports/relations/<area>.md`: `news`, `supply`, `comp`, `sim`, `own`, `fund`, `stat`, `event`.

**How to read the numbers:**
- **Gross over net.** Alphas are judged on **gross** Sharpe; costs are handled later, when alphas are combined. "Gross h0" is the unsmoothed signal; "net" is the evaluator's headline after 5 bps a side and borrow.
- **Selection bias.** About 1,560 quick tests and 158 fully evaluated alphas were run, so the best numbers are biased upward. The registry counts every trial for the deflated Sharpe.
- **Same-close execution.** All Sharpes assume the alpha trades at the same close the signal is computed from (see caveat 1).

## Headline

| | Alphas | Equal-weight gross Sharpe (h0) | Corr with library EW |
|---|---|---|---|
| Existing library (non-redundant) | 40 | 2.02 | 1 |
| Relationship alphas, slow (survive a 1-day delay) | 39 | **2.51** | **0.06** |
| Relationship alphas, fast (1-day signals) | 47 | 3.72 | 0.50 |
| Library + slow relationship alphas | 79 | **3.13** | |

- **The slow alphas are the robust contribution.** They are as strong as the whole existing library, almost uncorrelated with it, and keep about 93% of their IC with an extra day of delay. They turn over 3–10% a day, so costs barely touch them.
- **The fast alphas are strong but fragile.** Their gross Sharpe is very high, but they keep only about 12% of their IC with one more day of delay (see caveat 1). They are about half one known factor, 1-day reversal.
- **They are spread out.** The 86 kept alphas form **48 clusters** (an average pairwise correlation of 0.6 or more puts two alphas in one cluster). 39 of the 86 are slow.

## What works: themes

### 1. Slow propagation through meaningful links

Linked firms' news reaches a stock over weeks to months. It works when the link is specific (named in a filing, similar text, common active holders, news co-mention), and works better once the stock's own momentum is removed (`_xown` / `_orth`).

| Representative | Link | Gross h0 | Net | Turnover | Max library corr |
|---|---|---|---|---|---|
| `rx_own_press_peer21_orth` | stocks held by the same active 13F managers, 21-day return, own and industry returns removed | **1.67** | **0.85** | 0.06 | 0.40 `mom_ind_1m` |
| `rx_sim_txt_mom_combo_xown` | 10-K text-similar peers, 6–12 month momentum, own momentum removed | 1.29 | 0.77 | 0.03 | −0.26 |
| `rx_event_comp_news` | news peers' earnings-day returns, peer EPS surprises and guidance | 1.09 | 0.65 | 0.04 | 0.40 `mom_resid` |
| `rx_comp_sym_mom_12_1_xown` | competitors named in 10-Ks, 12-1 momentum, own momentum removed | 1.03 | 0.58 | 0.03 | 0.26 |
| `rx_fund_pmom12_1_fm_xown` | fundamentally and macro-similar peers (73% in other industries), 12-1 momentum | 0.86 | 0.23 | 0.05 | 0.14 |
| `rx_supply_part39_mom63` | alliance partners named in filings, 63-day momentum | 0.76 | 0.66 | 0.03 | 0.32 |

- **Earnings days carry the effect.** Peers' returns *on their earnings days* propagate; their returns on other days do not (`event` report). This suggests the propagated part is real information about the shared business. `rx_event_comp_news_noeps` drops the EPS-surprise leg (Benzinga's actual and estimate come from a latest snapshot) and keeps gross h0 1.12 and IC t 4.1. So the result does not rest on possibly revised data.
- **Raw versions are mostly momentum.** Raw, un-orthogonalised peer momentum is one theme seen through many graphs. The raw versions correlate 0.67–0.79 with each other and 0.6–0.9 with library momentum (`rx_stat_peer_mom` 0.90 with `mom_12_1`). Use the `_xown` versions as the new information.

### 2. Reversal and momentum on fundamental peers

`rx_fund_revmom_k25_xown` (gross h0 **1.72**, net 0.24, turnover 0.09) and its siblings combine a 2-day peer-spread reversal on fundamental-similarity peers with the own-orthogonal peer-momentum leg. They are the highest-gross *slow* alphas of the round. They are partly reversal (0.53–0.56 with `rev_resid_5d` / `rev_1d`).

### 3. Fast: 1-day propagation (lead-lag)

A stock follows the return its linked firms made today. These signals are nearly orthogonal to style (R² 0.02–0.12) and *negatively* correlated with own reversal.

| Representative | Gross h0 | Max library corr | Style R² |
|---|---|---|---|
| `rx_sim_txt_leadlag_xown` (top-5 text peers) | **2.28** | −0.11 | 0.03 |
| `rx_comp_any_leadlag_1d` (any firm named in the 10-K) | 1.73 | −0.44 | 0.16 |
| `rx_own_press_rel_peer1` (holder-portfolio peers) | 1.45 | −0.47 | 0.12 |
| `rx_stat_lagbeta_ind` (industry lag-beta catch-up) | 1.43 | −0.10 | — |
| `rx_supply_prop1d_combo` (supply-chain links) | 1.39 | −0.35 | 0.08 |
| `rx_fund_rev1_ops_xown` (operating-profile peers) | 1.21 | −0.15 | 0.02 |

These are combiner inputs only: unsmoothed turnover is about 1 or more a day, and they are the most execution-sensitive alphas of the round (caveat 1).

### 4. Fast: 1-day peer-spread reversal

A stock that moved away from its peers today snaps back tomorrow. It works on every graph, best on specific links:

| Alpha | Gross h0 |
|---|---|
| `rx_sim_txt_rev1_vs` | 2.20 |
| `rx_supply_comptext_sprev1` | 2.18 |
| `rx_comp_spread_1d` | 1.97 |
| `rx_news_rev1_nonews` | 1.92 |

The plain `rev_1d` makes 1.04 unsmoothed. These alphas are one cluster, correlated 0.64–0.88 with `rev_1d`: a **better-hedged 1-day reversal**, not a new source. For the combiner, take one or two of them, or let it shrink them together.

### 5. Statistical

- **`rx_stat_coint`** (cointegrated within-industry pairs as a continuous score): gross h0 1.28, correlation −0.40 with `hi52`. It clearly beats the Phase 4 pairs strategy, which had a Sharpe of −0.12.
- **`rx_stat_ll_sic`** (a lead-lag graph learned from returns): 1.11, correlation −0.11.
- **Peers from return correlation** (clusters, PCA, correlation peers) only repeat own reversal, because a large cap's correlation peers *are* its industry.

## Which relationships carry information

| Graph | 1-day reversal | 1-day propagation | Slow propagation | Notes |
|---|---|---|---|---|
| News co-mention (Benzinga, ≤3 tickers per article) | strong | weak to moderate | none (B8 momentum fails) | earnings-day returns propagate (event) |
| Competitors named in 10-Ks (new) | strong | strong | yes (`_xown`) | contagion, not competition: same-sign moves, bad news spreads more |
| Supply chain from 10-K/10-Q text (new) | strong | yes | partners only | classic customer momentum (Cohen-Frazzini) is absent |
| 10-K text similarity (new) | strong | **strongest** | yes, 6–12 months | beats SIC3/4, TNIC-3 and FIC |
| 13F active-holder portfolios (new) | = own reversal | yes | **strongest** | connected-stock reversal (Antón-Polk) is absent |
| Fundamental and macro similarity (new) | strong | yes (`_xown`) | yes | 73% of edges cross SIC2; beats SIC on both bets |
| SIC / TNIC / FIC | weak | weak | weak | dominated by the graphs above |
| Return correlation / PCA | = own reversal | lag-beta only | none | cointegration is the exception |
| Geography | | | none | look-ahead address data; not used in any alpha |

## What did not work

These failed across areas:
- **OU s-scores, hedged residuals and z-scores** of peer spreads: they add nothing beyond plain reversal.
- **Big-move-only and shock-propagation filters**, and fading the over-reaction to early-announcing peers (B13A).
- **Several classic relationship effects are absent** in the 2012–2019 top-1000 universe:
  - customer momentum (B6);
  - connected-stock reversal (B12);
  - news-linked momentum at 5–21 days (B8);
  - geographic lead-lag (B11);
  - large-to-small (B1), whole-universe lead-lag clustering (B3) and industry propagation (B16).
- **Peer insider selling** and **valuation gaps against peers** are the value factor in disguise (0.74 and 0.91 correlation with `value_composite`).

## Caveats to check before trusting the numbers

1. **Execution timing (most important for the fast alphas).** The median fast alpha keeps only 12% of its IC with one extra day of delay; the 1-day lead-lag alphas fall to about 0 or flip sign. Slow alphas keep 93% (column "IC kept at +1d" in the appendix). The fast alphas are only tradable if a signal computed shortly before the close (for example at 15:30) is close enough to the close-based one. That is exactly the shelved **15:30 execution test**, and it should run before any fast relationship alpha is relied on.
2. **Selection.** These are the survivors of about 1,560 screens and 158 evaluated alphas. Robustness to graph parameters (k, windows, rebuild frequency) and the pseudo-holdout are the next checks.
3. **Name-matching hindsight.** The text-built graphs (competitors, supply chain) match names using our full name history. The edges are dated point in time, but the alias table knows later names. The effect is probably small.
4. **Missing early 13F graph (fixed 2026-12-12).** The stored `own13f` graph started in 2013-08, so alphas on it missed 2012 and part of 2013. It has been rebuilt from 2004 (see *Follow-ups*), and the four alphas on it were re-evaluated; the appendix rows for them show the old numbers.

## Follow-ups

**Done (2026-12-12):**
- **`from_edges(per_source=True)`.** Per-filing edge tables (each firm files on its own day) now work directly: each source keeps the edges of its own latest filing until `max_age_days` old. `per_source_snapshots` is the shared implementation; `rx/_comp_build.snapshots` now calls it.
- **Helpers moved into `relations.py`:** `knn_edges` and `rank_features` (feature-space kNN), `union`, `intersect`, `filter_graph`, `same_group` and `topk_graph` (graph algebra), and `event_window`. The `rx/` builders keep their old names as thin wrappers. The scores of the alphas that use them are unchanged.
- **Industry-constant signals.** `screen()` now reports `ind_share`, the share of the signal's variance that lies between SIC2 industries. It logs a warning above 0.9 under industry neutralisation; use `neutral="market"` for those signals.
- **Stale EWM values.** `ops.ewm(..., max_gap=n)` makes the output NaN after more than n rows without data and restarts the mean when data returns. The default is unchanged, so no existing alpha changed.
- **Graph sums are now deterministic.** Polars joins return edges in a run-dependent order. Peer sums therefore differed by about 1e-17 from run to run, which flipped rank ties, by up to 0.002 in a prepared score. Segments now sort edges by (source, destination).
- **Ownership-module fixes** in `links.ownership`:
  - `holdings_sources` now takes each period from the table with the most rows, so the text era (to 2013-Q1) is kept.
  - `with_mcap` falls back to 13F value / 0.7 when no quarter ratio exists.
  - `own13f` was rebuilt and now covers 2004–2026. The 2013+ edges are unchanged.
  - The four alphas on it were re-evaluated with 2012–13 now covered:

  | alpha | gross h0 | net | IC t |
  |---|---|---|---|
  | `rx_event_ea_own13f_pre` | 0.78 → 0.56 | 0.13 → -0.29 | 2.57 → 2.72 |
  | `rx_event_shock_own13f_5` | 0.69 → 0.73 | -0.33 → -0.33 | 2.66 → 2.89 |
  | `rx_event_rating_own13f_63` | 0.42 → 0.21 | 0.33 → 0.09 | 0.77 → 0.37 |
  | `rx_event_guide_combo3_63` | 0.78 → 0.92 | 0.09 → 0.25 | 3.46 → 3.64 |

  All four are still "liked" (gross h0 ≥ 0.2).

**Data (needs a decision on new sources):**
- **BEA input-output tables:** the most useful missing piece for supply-chain research.
- **8-K material contracts** (Item 1.01, EX-10): not stored.
- **Point-in-time HQ addresses:** the FSDS `sub` address columns were dropped.
- **Patent CPC classes:** for technology links (B9).
- **Interest-expense and short-term-debt items in `fund.ITEMS`:** for proper debt-structure peers.
- **Massive news is too sparse:** it is empty before 2021, so all news research used Benzinga.

**Side leads outside family B:**
- **A stock's own news count:** fewer recent articles means a higher next-day return, with residual t 5.6 at 1 day. It belongs to an attention family (F).

## Appendix: every kept relationship alpha

Sorted by cluster (an average pairwise gross-P&L correlation of 0.6 or more puts two alphas in one cluster), then by gross h0. The columns are:
- **h:** the halflife the evaluator picked (on net);
- **IC kept at +1d:** the IC with one extra day of delay as a share of the same-close IC;
- **+yrs /8:** years with positive gross h0;
- **max lib corr:** the largest gross-P&L correlation with a library alpha.

| alpha | cluster | gross h0 | gross best h | h | net | tvr | style R² | IC t | IC kept at +1d | +yrs /8 | max lib corr |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `rx_fund_revmom_k25_xown` | 1 | 1.72 | 1.06 | 10 | 0.24 | 0.09 | 0.19 | 5.46 | 0.35 | 8 | 0.56 rev_resid_5d |
| `rx_fund_revmom_fm_xown` | 1 | 1.59 | 1.26 | 10 | 0.33 | 0.09 | 0.16 | 5.15 | 0.33 | 8 | 0.56 rev_resid_5d |
| `rx_fund_revmom_k25` | 1 | 1.58 | 1.19 | 10 | 0.40 | 0.10 | 0.29 | 6.12 | 0.45 | 7 | 0.53 rev_1d |
| `rx_fund_revmom_fm` | 1 | 1.58 | 1.22 | 10 | 0.49 | 0.10 | 0.43 | 6.56 | 0.49 | 8 | 0.54 rev_1d |
| `rx_fund_rev2_k50` | 1 | 1.26 | 1.08 | 20 | 0.06 | 0.21 | 0.56 | 4.22 | 0.24 | 7 | 0.7 rev_1d |
| `rx_sim_txt_rev1_vs` | 2 | 2.20 | 1.53 | 20 | -0.23 | 0.29 | 0.52 | 7.33 | 0.12 | 8 | 0.81 rev_1d |
| `rx_supply_comptext_sprev1` | 2 | 2.18 | 1.02 | 20 | -0.73 | 0.27 | 0.37 | 8.25 | 0.14 | 7 | 0.7 rev_1d |
| `rx_comp_spread_1d` | 2 | 1.97 | 0.89 | 20 | -0.51 | 0.27 | 0.32 | 7.16 | 0.03 | 8 | 0.68 rev_1d |
| `rx_news_rev1_nonews` | 2 | 1.92 | 1.06 | 20 | -0.43 | 0.23 | 0.40 | 6.18 | 0.18 | 8 | 0.75 rev_1d |
| `rx_news_rev1_attn` | 2 | 1.90 | 0.75 | 20 | -0.09 | 0.06 | 0.16 | 7.69 | 0.34 | 8 | 0.7 rev_1d |
| `rx_news_rev1` | 2 | 1.82 | 1.16 | 20 | -0.49 | 0.27 | 0.51 | 6.45 | 0.18 | 8 | 0.84 rev_1d |
| `rx_news_rev1_pmi` | 2 | 1.82 | 0.83 | 20 | -0.67 | 0.22 | 0.42 | 7.25 | 0.14 | 7 | 0.73 rev_1d |
| `rx_fund_rev1_style` | 2 | 1.68 | 1.31 | 20 | -0.23 | 0.30 | 0.55 | 5.89 | 0.08 | 8 | 0.87 rev_1d |
| `rx_news_rev1_xsic` | 2 | 1.67 | 0.96 | 20 | -0.60 | 0.25 | 0.49 | 6.48 | 0.16 | 7 | 0.84 rev_1d |
| `rx_news_rev1_tnic` | 2 | 1.63 | 0.90 | 20 | -0.65 | 0.23 | 0.34 | 6.24 | 0.26 | 7 | 0.64 rev_1d |
| `rx_fund_rev1_ops` | 2 | 1.60 | 1.33 | 20 | -0.21 | 0.29 | 0.49 | 5.45 | 0.15 | 8 | 0.86 rev_1d |
| `rx_news_rev1_peerrev` | 2 | 1.60 | 1.00 | 10 | -0.12 | 0.12 | 0.23 | 6.38 | 0.44 | 8 | 0.71 rev_1d |
| `rx_supply_cust_sprev1` | 2 | 1.43 | 0.84 | 20 | -0.59 | 0.23 | 0.27 | 6.34 | 0.04 | 8 | 0.66 rev_1d |
| `rx_supply_cocust_sprev1` | 2 | 1.41 | 0.66 | 20 | -0.64 | 0.22 | 0.36 | 6.42 | 0.22 | 7 | 0.73 rev_1d |
| `rx_supply_sib_sprev1` | 2 | 1.40 | 0.84 | 20 | -0.52 | 0.23 | 0.34 | 6.42 | 0.07 | 7 | 0.68 rev_1d |
| `rx_stat_pcpeer_rev1` | 2 | 1.28 | 1.02 | 20 | -0.56 | 0.29 | 0.54 | 5.71 | 0.08 | 8 | 0.88 rev_1d |
| `rx_sim_txt_rev10_o3` | 3 | 1.51 | 1.11 | 10 | 0.30 | 0.12 | 0.37 | 3.49 | 0.49 | 8 | 0.68 rev_resid_5d |
| `rx_own_press_hiturn_spread21` | 3 | 1.12 | 1.10 | 2 | 0.34 | 0.14 | 0.39 | 2.30 | 0.60 | 7 | 0.99 rev_21d |
| `rx_news_rev1_ewm2` | 4 | 1.55 | 0.68 | 20 | -0.07 | 0.10 | 0.41 | 4.64 | 0.26 | 7 | 0.79 rev_5d |
| `rx_stat_pcpeer_ou` | 5 | 0.99 | 0.47 | 20 | -0.06 | 0.05 | 0.40 | 1.96 | 0.57 | 8 | 0.48 rev_21d |
| `rx_event_shock_tnic3_gap1` | 6 | 0.24 | 0.31 | 2 | -0.50 | 0.08 | 0.09 | 4.21 | 0.45 | 5 | 0.18 rev_1d |
| `rx_news_peerrev21_skip1` | 7 | 0.71 | 0.74 | 5 | -0.18 | 0.10 | 0.10 | 1.76 | 1.15 | 7 | 0.59 rev_21d |
| `rx_news_peerrev21` | 7 | 0.50 | 0.77 | 5 | -0.23 | 0.09 | 0.06 | 2.06 | 1.50 | 5 | 0.48 rev_21d |
| `rx_stat_coint` | 8 | 1.28 | 0.62 | 5 | 0.02 | 0.04 | 0.29 | 3.47 | 0.59 | 6 | -0.4 hi52 |
| `rx_stat_ll_sic` | 9 | 1.11 | 0.57 | 20 | -0.75 | 0.12 | 0.03 | 4.25 | 0.69 | 7 | -0.11 hi52 |
| `rx_event_rating_own13f_63` | 10 | 0.42 | 0.83 | 20 | 0.33 | 0.03 | 0.02 | 0.77 | 0.92 | 7 | -0.1 mom_ind_1m |
| `rx_stat_lagbeta_ind` | 11 | 1.43 | -0.23 | 20 | -2.39 | 0.26 | 0.03 | 3.92 | -0.01 | 7 | -0.1 rev_1d |
| `rx_stat_lagbeta_peer` | 12 | 0.99 | -0.15 | 20 | -2.69 | 0.27 | 0.05 | 3.85 | -0.12 | 7 | -0.15 rev_1d |
| `rx_stat_lagbeta_mkt` | 13 | 0.60 | -0.44 | 20 | -1.96 | 0.24 | 0.02 | 3.19 | -0.27 | 6 | -0.12 rev_1d |
| `rx_event_ea_own13f_pre` | 14 | 0.78 | 0.67 | 2 | 0.13 | 0.05 | 0.01 | 2.57 | 0.97 | 7 | -0.08 div_month |
| `rx_event_shock_own13f_5` | 15 | 0.69 | 0.34 | 20 | -0.33 | 0.06 | 0.03 | 2.66 | 1.02 | 8 | -0.13 rev_5d |
| `rx_fund_rev1_ops_xown` | 16 | 1.21 | 0.94 | 20 | -1.54 | 0.28 | 0.02 | 2.65 | 0.49 | 8 | -0.15 rev_1d |
| `rx_fund_rev2_k25_xown` | 17 | 1.23 | 0.68 | 20 | -0.84 | 0.20 | 0.02 | 4.28 | 0.39 | 6 | -0.13 rev_1d |
| `rx_own_press_rel_peer1` | 18 | 1.45 | 1.14 | 20 | -0.68 | 0.28 | 0.12 | 3.81 | 0.40 | 6 | -0.47 rev_1d |
| `rx_own_press_peer1_orth` | 18 | 1.25 | 1.55 | 20 | -0.22 | 0.27 | 0.08 | 3.97 | 0.31 | 6 | -0.28 rev_1d |
| `rx_own_press_peer1` | 18 | 0.87 | 1.09 | 20 | -0.36 | 0.26 | 0.23 | 2.25 | 0.47 | 7 | -0.56 rev_1d |
| `rx_news_peer1` | 19 | 1.01 | 0.22 | 20 | -1.75 | 0.26 | 0.22 | 1.60 | 0.29 | 6 | -0.59 rev_1d |
| `rx_news_peer1_big` | 20 | 1.08 | 0.48 | 20 | -1.52 | 0.21 | 0.12 | 2.16 | -0.80 | 7 | -0.37 rev_1d |
| `rx_supply_prop1d_combo` | 21 | 1.39 | 0.84 | 20 | -1.32 | 0.25 | 0.08 | 4.27 | 0.05 | 8 | -0.35 rev_1d |
| `rx_supply_part_1d` | 21 | 0.89 | 0.55 | 20 | -0.91 | 0.21 | 0.06 | 2.46 | 0.21 | 6 | -0.29 rev_1d |
| `rx_supply_tp_1d` | 22 | 1.19 | 0.05 | 20 | -2.22 | 0.25 | 0.04 | 3.38 | -0.22 | 8 | -0.23 rev_1d |
| `rx_supply_cust_1d` | 22 | 0.92 | 0.16 | 20 | -1.74 | 0.23 | 0.06 | 3.70 | -0.37 | 8 | -0.15 rev_1d |
| `rx_supply_custx_1d` | 23 | 1.01 | 0.53 | 20 | -1.10 | 0.21 | 0.07 | 4.14 | -0.18 | 8 | -0.22 rev_1d |
| `rx_comp_any_leadlag_1d` | 24 | 1.73 | 0.51 | 20 | -1.68 | 0.27 | 0.16 | 3.61 | 0.02 | 8 | -0.44 rev_1d |
| `rx_comp_leadlag_1d` | 24 | 1.42 | 0.29 | 20 | -1.26 | 0.25 | 0.12 | 3.41 | -0.33 | 7 | -0.4 rev_1d |
| `rx_comp_bad_leadlag_1d` | 24 | 1.40 | 0.50 | 20 | -0.37 | 0.11 | 0.11 | 3.47 | -0.11 | 7 | -0.35 rev_1d |
| `rx_comp_xsic_leadlag_1d` | 25 | 1.18 | 0.50 | 20 | -0.92 | 0.24 | 0.07 | 3.67 | -0.08 | 8 | -0.25 rev_1d |
| `rx_sim_txt_leadlag_xown` | 26 | 2.28 | 1.39 | 20 | -0.99 | 0.28 | 0.03 | 6.72 | 0.11 | 8 | -0.11 rev_1d |
| `rx_supply_sib_1d` | 27 | 0.92 | 0.55 | 20 | -1.09 | 0.21 | 0.03 | 3.11 | 0.06 | 7 | -0.19 rev_1d |
| `rx_event_shock_newsbz_1` | 28 | 0.54 | -0.10 | 20 | -0.52 | 0.04 | 0.04 | 1.13 | -0.49 | 7 | -0.22 rev_1d |
| `rx_own_press_peer21_orth` | 29 | 1.67 | 1.40 | 20 | 0.85 | 0.06 | 0.04 | 3.96 | 0.84 | 8 | 0.4 mom_ind_1m |
| `rx_own_press_peer21` | 29 | 1.01 | 1.08 | 20 | 0.62 | 0.06 | 0.15 | 2.22 | 0.87 | 7 | -0.56 rev_id_21d |
| `rx_event_eanews_tnic3_42` | 30 | 0.61 | 0.13 | 20 | -0.44 | 0.04 | 0.05 | 2.41 | 0.93 | 7 | 0.2 asset_growth |
| `rx_event_eps_tnic3k25_42` | 31 | 0.24 | 0.40 | 20 | -0.04 | 0.04 | 0.04 | 3.49 | 0.97 | 6 | 0.13 cash_prof |
| `rx_event_pt_sic_21` | 32 | 0.55 | 0.71 | 20 | 0.36 | 0.05 | 0.01 | 1.80 | 1.07 | 5 | -0.06 ivol |
| `rx_supply_part39_mom63` | 33 | 0.76 | 1.02 | 20 | 0.66 | 0.03 | 0.18 | 2.97 | 0.86 | 7 | 0.32 trade_size |
| `rx_supply_part_mom63` | 33 | 0.73 | 0.72 | 20 | 0.33 | 0.03 | 0.09 | 2.71 | 0.91 | 7 | 0.27 trade_size |
| `rx_supply_part_ewm10` | 34 | 0.51 | 0.28 | 20 | -0.18 | 0.05 | 0.05 | 2.59 | 0.51 | 6 | -0.19 rev_21d |
| `rx_supply_supp_ewm10` | 35 | 0.55 | 0.46 | 20 | -0.08 | 0.04 | 0.08 | 1.57 | 0.58 | 6 | -0.18 rev_21d |
| `rx_event_comp_news_noeps` | 36 | 1.12 | 1.07 | 10 | 0.56 | 0.03 | 0.25 | 4.14 | 0.98 | 8 | 0.45 mom_resid |
| `rx_event_comp_news` | 36 | 1.09 | 1.19 | 10 | 0.65 | 0.04 | 0.20 | 5.12 | 1.00 | 8 | 0.4 mom_resid |
| `rx_event_eanews_newsbz25_252` | 36 | 0.88 | 0.97 | 20 | 0.53 | 0.03 | 0.16 | 3.32 | 1.04 | 7 | 0.35 mom_resid |
| `rx_event_guide_combo3_63` | 37 | 0.78 | 0.64 | 10 | 0.09 | 0.04 | 0.15 | 3.46 | 0.95 | 7 | 0.33 mom_12_1 |
| `rx_event_eanewsz_newsbz_63` | 38 | 0.92 | 0.89 | 20 | 0.31 | 0.04 | 0.04 | 2.53 | 0.84 | 8 | 0.21 ea_return |
| `rx_fund_pmom12_1_fm_xown` | 39 | 0.86 | 0.83 | 5 | 0.23 | 0.05 | 0.08 | 2.35 | 1.01 | 6 | 0.14 gross_prof |
| `rx_fund_pmom12_1_fm` | 39 | 0.84 | 0.77 | 5 | 0.37 | 0.05 | 0.53 | 4.09 | 0.97 | 7 | 0.73 mom_12_1 |
| `rx_fund_pmom12_1_fm_bar` | 39 | 0.80 | 0.77 | 5 | 0.03 | 0.07 | 0.11 | 3.29 | 0.95 | 6 | 0.36 frog |
| `rx_fund_pmom12_1_k50_xown` | 40 | 0.47 | 0.40 | 5 | 0.01 | 0.04 | 0.17 | 1.80 | 0.88 | 5 | 0.22 gross_prof |
| `rx_stat_peer_mom_xown` | 41 | 0.62 | 0.68 | 5 | 0.27 | 0.04 | 0.14 | 2.19 | 1.01 | 5 | 0.43 mom_ind_12_1 |
| `rx_comp_sym_mom_12_1` | 42 | 1.11 | 1.04 | 5 | 0.71 | 0.03 | 0.40 | 4.23 | 1.00 | 7 | 0.62 mom_12_1 |
| `rx_comp_sym_mom_12_1_xown` | 42 | 1.03 | 0.98 | 10 | 0.58 | 0.03 | 0.07 | 2.91 | 1.02 | 7 | 0.26 mom_ind_12_1 |
| `rx_sim_txt_mom_combo` | 43 | 1.27 | 1.14 | 10 | 0.92 | 0.03 | 0.49 | 3.79 | 0.95 | 8 | 0.66 trade_size |
| `rx_comp_any_mom_12_1` | 43 | 1.10 | 1.02 | 20 | 0.71 | 0.02 | 0.37 | 4.45 | 0.97 | 7 | 0.58 mom_resid |
| `rx_sim_rd_mom12_1` | 43 | 1.02 | 0.99 | 10 | 0.73 | 0.03 | 0.44 | 3.71 | 0.95 | 7 | 0.67 mom_ind_12_1 |
| `rx_stat_peer_mom` | 43 | 0.79 | 0.73 | 5 | 0.54 | 0.04 | 0.76 | 4.25 | 0.97 | 7 | 0.9 mom_12_1 |
| `rx_fund_pmom12_1_k50` | 43 | 0.56 | 0.51 | 5 | 0.25 | 0.04 | 0.54 | 3.62 | 0.96 | 6 | 0.71 mom_12_1 |
| `rx_fund_pmom126_k25` | 44 | 0.66 | 0.54 | 10 | 0.22 | 0.04 | 0.39 | 3.36 | 0.96 | 7 | 0.55 hi52 |
| `rx_comp_mut_mom_6m` | 45 | 0.87 | 0.86 | 5 | 0.58 | 0.04 | 0.16 | 3.43 | 0.99 | 7 | 0.35 trade_size |
| `rx_sim_pc_other126` | 46 | 0.79 | 0.78 | 20 | 0.46 | 0.03 | 0.26 | 3.59 | 1.00 | 6 | 0.49 hi52 |
| `rx_sim_txt_mom_combo_xown` | 47 | 1.29 | 1.10 | 20 | 0.77 | 0.03 | 0.07 | 1.89 | 0.71 | 8 | -0.26 mom_on_12m |
| `rx_stat_attn_rev1` | 48 | 0.96 | -0.50 | 20 | -3.22 | 0.31 | 0.01 | 4.04 | 0.39 | 6 | -0.07 pca_s_id |
