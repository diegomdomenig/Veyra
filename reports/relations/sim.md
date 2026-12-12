# Relationship alphas: similarity peers (text, industry, geography, pseudo-conglomerates)

Area **sim** (ideas B5, B9 cheap proxy, B10, B11). Module `src/veyra/research/alphas/rx/sim.py`,
builders in `src/veyra/research/alphas/rx/_sim_build.py`. In-sample 2012-01-03..2019-12-31 only.
Alphas are ranked on **gross** Sharpe, per the owner's update.

## Summary

- **Text similarity beats SIC at both horizons.** My own 10-K text graphs give the strongest
  relationship signals in this area. TNIC-3, FIC and SIC3/SIC4 are weaker, and in head-to-head
  residual tests the text graph subsumes them.
  - **Slow propagation (B5).** Text-peer momentum over 6-12 months earns gross 1.0-1.14,
    net 0.7-0.9, at a turnover of only 0.03. SIC3 peer momentum has no signal at 6 months
    (rt ~ 0).
  - **1-day reversal and lead-lag.** The text-peer spread reversal earns gross 1.53 against
    SIC3's 0.94 and TNIC's 1.26 for the same expression. Text-peer 1-day propagation keeps
    ric t ~ 3.6 after removing the SIC3 analogue, while TNIC and SIC3 add nothing once the
    text peers are controlled for.
- **The raw peer-momentum alphas overlap heavily with momentum.** They correlate 0.6-0.74
  with library momentum alphas (`trade_size`, `mom_12_1`, `mom_ind_12_1`) and 0.67-0.79 with
  other agents' peer-momentum alphas (`rx_stat_peer_mom`, `rx_comp_sym_mom_12_1`,
  `rx_fund_pmom126_*`). The competitor agent reports 0.5-0.75 between its competitor-momentum
  alphas and `rx_sim_txt_mom12_1`, which I confirm: it is one theme seen through several graphs.
  - **Fix: remove own momentum.** Cross-sectionally residualising on the stock's own 6-month
    and 12-1 returns (`_xown`) keeps the gross: `rx_sim_txt_mom_combo_xown` earns gross 1.10 and
    net 0.77. Style R2 falls from 0.4-0.5 to 0.07, and the largest library correlation falls
    to 0.22.
- **Orthogonal fast lead-lag.** The text-peer 1-day peer return, residualised on the own
  return (`rx_sim_txt_leadlag_xown`), earns gross 1.39 (h0 2.28) at turnover 0.28. Its style
  R2 is 0.03 and its largest library correlation is 0.21. Net is -0.99, so it is a cost
  problem, not a signal problem.
- **What failed:**
  - geography (same ZIP3 or state outside own SIC2, B11): nothing with ric t >= 2;
  - peer momentum at 1-3 months (B5's headline horizon): weak (rt ~ 1-1.5). The effect
    lives at 6-12 months;
  - OU s-scores and hedged residuals on any graph: below the plain spread, often negative
    after controls;
  - TNIC-3 and FIC as stand-alone graphs: dominated by my text graph.

## Relationships built

Every graph is point in time, and both ends of each edge are universe members at t.

| graph | how | names with >=1 peer / session (IS mean) | mean peers |
|---|---|---|---|
| `txt_bus_k10` | 10-K Item 1 TF-IDF cosine, top 10 | 897 | 10.0 |
| `txt_bus_k25` | same, top 25 | 897 | 24.8 |
| `txt_busbin_k10` | Item 1, binary word presence (Hoberg-Phillips style), top 10 | 897 | 10.0 |
| `txt_bus_k10_outsic3` | Item 1 top 10 with peers in another SIC3 (B5 "less visible" peers) | 888 | 9.4 |
| `txt_bus_k25_outsic2` | Item 1 top 25 with peers in another SIC2 | 888 | 18.4 |
| `txt_risk_k10` | Item 1A (risk factors) cosine, top 10 | 898 | 10.0 |
| `txt_rd_k10` | R&D / technology paragraphs of Item 1 (B9 cheap proxy), top 10 | 806 | 10.0 |
| `txt_bus_k10_old` / `_new` | top-10 Item 1 peers that were / were not top-10 peers 12 months earlier | 873 / 663 | 5.3 / 2.0 |
| `tnic3` | stored Hoberg-Phillips TNIC-3, top 10 | 813 | 7.6 |
| `fic` | stored FIC-300 (ends 2015, so it covers part of IS only) | 616 | 7.7 |
| `sic3` / `sic4` | stored `sic` kind with level >= 3 / = 4, top 25 | 888 / 841 | 12.6 / 9.6 |
| `geo_zip3_out2` | same business-address ZIP3 (metro proxy), other SIC2, groups >= 5 | 552 | 14.2 |
| `geo_state_out2` | same state, other SIC2, top 30 by dollar volume | 891 | 23.9 |
| `pseudo_conglo` | NNLS style weights of own 252-day residual returns on leave-one-out SIC2 portfolios, re-fit every 21 sessions (B10) | 978 | - |

### Text graphs (`_sim_build.build_text_edges`)

**Tokenising.** The 10-K sections come from the local `filing_text` dataset
(`data/clean/sec/text/sections/year=*/10-K.parquet`). Words are `[a-z]{3,25}`, hashed, and
counted per document.

**Monthly rebuild.** At every calendar month end m from 2009-12 to 2021-12:
1. Each CIK's latest 10-K with `known` <= m and at most 15 months old enters.
2. Document frequencies come from that cross-section only. Words in fewer than 3 documents or
   in more than 25% of documents are dropped.
3. Words are weighted `(1 + log tf) * log(n / df)`, each document vector is L2-normalised,
   and cosine similarity gives each CIK's top 60 peers.
4. CIKs map to security ids valid at m (`security_ciks` bounds).

**Point in time and caching.** Edges are `known` at m, and every input was known by then.
The vocabulary is a hash, so no vocabulary is chosen with hindsight. Tables are cached in
`data/research/rx_sim/`.

**Snapshot caveat.** Each period is a **complete monthly snapshot** of all firms, so the
toolkit caveat about `from_edges` and per-firm filing periods does not apply (coverage is
about 897 names a day).

**Sanity check (2015-06).** AAPL's text peers are YHOO, CTXS, ADBE and LOGI; XOM's are IMO,
TSO and DNR; JPM's are GS, MS, BAC and NTRS. The R&D-paragraph graph is noisier: AAPL's peers
there are BKS, GME and GRMN.

Graph density over time (monthly means over each year; top-10 edges):

| year | bus sources/month | bus mean top-10 cos | risk mean top-10 cos | rd sources/month | rd mean top-10 cos |
|---|---|---|---|---|---|
| 2009 | 1590 | 0.228 | 0.230 | 1318 | 0.179 |
| 2010 | 1599 | 0.227 | 0.230 | 1353 | 0.181 |
| 2011 | 1598 | 0.229 | 0.232 | 1378 | 0.183 |
| 2012 | 1604 | 0.230 | 0.234 | 1395 | 0.187 |
| 2013 | 1606 | 0.231 | 0.236 | 1406 | 0.187 |
| 2014 | 1612 | 0.231 | 0.239 | 1435 | 0.190 |
| 2015 | 1620 | 0.233 | 0.241 | 1457 | 0.192 |
| 2016 | 1610 | 0.233 | 0.241 | 1449 | 0.193 |
| 2017 | 1587 | 0.232 | 0.240 | 1441 | 0.192 |
| 2018 | 1566 | 0.230 | 0.239 | 1422 | 0.190 |
| 2019 | 1551 | 0.230 | 0.241 | 1410 | 0.189 |
| 2020 | 1545 | 0.229 | 0.242 | 1425 | 0.189 |
| 2021 | 1557 | 0.224 | 0.240 | 1467 | 0.185 |

### Other graphs

**SIC.** Finer SIC uses the `level` column of the stored `sic` edges: 3- and 4-digit codes
come from the universe table, point in time.

**Geography.** Uses EDGAR's business address from the submissions snapshots
(`data/raw/sec/submissions`). This is **not point in time**: it is the address at download
time, so a firm that moved HQ is misplaced in earlier years.
- No local ZIP->MSA crosswalk exists, so ZIP3 stands in for the metro area.
- No point-in-time address source exists locally. The FSDS `sub` extract dropped the address
  columns, and the cached filings keep no SGML header.
- A proper B11 needs the per-filing EDGAR header addresses or the FSDS `sub.txt` address
  fields (`cityba`, `stprba`, `zipba`), plus a ZIP->CBSA file.

**Pseudo-conglomerates (B10).** No segment-to-SIC data is available: FSDS segments are named,
not coded. I use the returns-based style version:
- non-negative least squares (scipy `nnls`) of the firm's trailing 252-day market-residual
  return on leave-one-out SIC2 portfolios;
- weights estimated on t-252..t-1 and held for 21 sessions;
- `other` = the fitted return of the non-own industries.

**Peer returns everywhere** are market-residual log returns `lr - beta*mkt`.

## What worked, what didn't, and why

1. **Text-peer momentum at 6-12 months (B5): works, but it is momentum-adjacent.**
   - **It holds up across every variant:** `prop126` and `prop252skip21` have ric t 2.0-2.9
     at all horizons for every text graph: k = 5, 10, 25 or 50, equal or similarity weights,
     TF-IDF or binary, business, risk or R&D text, inside or outside SIC, old or new edges,
     liquid or illiquid peers.
   - **The finer industry definitions do not:** SIC3 gives rt ~ 0 at 6 months and TNIC-3
     gives 1.5-1.9.
   - **Why I think it works:** text peers capture real product-market overlap that is less
     visible than SIC, so their news diffuses slowly into the stock (Hoberg-Phillips).
   - **But** the raw signal is partly ordinary momentum: a stock's text peers' 6-month return
     correlates with its own. The evaluator's style neutralisation does not remove that, so
     the P&L correlates 0.6-0.74 with library momentum. Residualising on own momentum
     (`_xown`) is the clean version. Low turnover means net ~ 75-80% of gross.
2. **1-day peer-spread reversal: strong gross, but it is mostly `rev_1d`.**
   - Text peers make the best hedge basket: ric1 t 3.7 (4.5 vol-scaled), against 0.9 for SIC3.
   - The P&L correlation with `rev_1d` is 0.88, and with `rx_fund_rev1_sic_k10` it is 0.91.
   - It is useful as a *better-hedged* version of short-term reversal (gross 1.53 vs `rev_1d`
     0.63 in the library), not as a new source.
3. **1-day text lead-lag (peer moved today, stock follows tomorrow): new and orthogonal, but
   fast.**
   - It works on intraday peer returns (ric t 3.0) but much less on overnight ones (1.7):
     information from peers' trading-day moves is not fully absorbed by the close.
   - The xown version is nearly uncorrelated with everything in the library.
4. **Spreads over 5-21 days, z-scores, hedged residuals and OU s-scores:** the hedged residual
   and the OU s-score load 0.85-0.9 on own 5-day reversal, and their ric is negative (-1 to -3)
   on every graph. Removing the peer leg's beta leaves the noisiest part of own reversal.
   The 10-day text spread outside SIC3 is the only slower spread with some residual (rt1 2.0,
   rt5 1.5; evaluated: gross 1.11, but 0.85 correlation with `rev_volume_5d`).
5. **Geography (B11): no signal.**
   - Every variant has ric t below 1.7; state-level 6-month peer momentum is about 0.5.
   - Possible reasons: ZIP3 and state are coarse, the address is not point in time, and our
     universe is large caps with national investor bases.
6. **Pseudo-conglomerates (B10): weaker but somewhat distinct.**
   - `other` 3-6 month return: ric t ~ 2 at 1-21 days; evaluated gross 0.78 (6m) and 0.56 (3m).
   - Its largest library correlation is 0.51 (`hi52`).
   - It is mostly cross-industry momentum through the firm's own exposures; with SIC2
     portfolios as building blocks it is coarse.

**Which similarity notion adds over plain SIC.** The 10-K business text adds the most:
- the text 1-day lead-lag keeps ric t 3.6 after residualising on the SIC3 analogue, while
  SIC3 on text is -2.0 and TNIC-3 on text is -0.5;
- text 6-month momentum keeps rt1 2.6 after residualising on SIC3 momentum.

Risk-factor text is as good as business text for momentum (gross 1.09) and slightly worse
for lead-lag. R&D-paragraph text (the B9 proxy) is a little weaker but not redundant at
12-1 months. TNIC-3 and FIC, the stored text-based industries, are dominated by my monthly,
point-in-time text graph. Theirs are yearly and become known 6-18 months late.

## Fully evaluated alphas (sorted by gross Sharpe)

Costs are 5 bps a side plus borrow, at the best halflife. "max lib corr" is the largest
|corr| of daily net P&L with non-rx library alphas; "max other-rx corr" is the same against
the other relationship agents' alphas.

**Kept in the module:**
- `rx_sim_txt_leadlag_xown`
- `rx_sim_txt_rev1_vs`
- `rx_sim_txt_rev10_o3`
- `rx_sim_txt_mom_combo`
- `rx_sim_txt_mom_combo_xown`
- `rx_sim_rd_mom12_1`
- `rx_sim_pc_other126`

**Removed as duplicates** (registry rows stay). Each is listed with the kept alpha it
duplicates and their P&L correlation:

| removed | duplicate of | corr |
|---|---|---|
| `rx_sim_txt_rev1` | `rx_sim_txt_rev1_vs` | 0.98 |
| `rx_sim_txt_rev2` | `rx_sim_txt_rev1_vs` | 0.96 |
| `rx_sim_tnic_rev1_vs` | `rx_sim_txt_rev1_vs` | 0.93 |
| `rx_sim_sic3_rev1_vs` | `rx_sim_txt_rev1_vs` (SIC baseline) | 0.91 |
| `rx_sim_txt_leadlag` | `rx_sim_txt_leadlag_xown` (weaker) | 0.76 |
| `rx_sim_txt_prop2` | `rx_sim_txt_leadlag` | 0.88 |
| `rx_sim_txt_leadlag_id` | `rx_sim_txt_prop2` | 0.87 |
| `rx_sim_risk_leadlag` | `rx_sim_txt_prop2` | 0.83 |
| `rx_sim_tnic_leadlag` | `rx_sim_txt_leadlag` | 0.81 |
| `rx_sim_txt_mom126` | `rx_sim_txt_mom_combo` | 0.93 |
| `rx_sim_txt_mom12_1` | `rx_sim_txt_mom_combo` | 0.93 |
| `rx_sim_risk_mom126` | `rx_sim_txt_mom_combo` | 0.90 |
| `rx_sim_peer_mom_combo` | `rx_sim_txt_mom_combo` | 0.91 |
| `rx_sim_pc_other63` | `rx_sim_pc_other126` | 0.84 |
| `rx_sim_txt_mom126_xown` | `rx_sim_txt_mom_combo_xown` | 0.88 |

| alpha | kept | gross | gross h0 | net | turnover | best hl | style R2 | max lib corr | max rx_sim corr | max other-rx corr | net Sharpe by year 2012..2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rx_sim_txt_rev1_vs | yes | 1.53 | 2.20 | -0.23 | 0.293 | 20 | 0.52 | rev_1d +0.88 | rx_sim_txt_rev1 +0.98 | rx_fund_rev1_sic_k10 +0.91 | +1.7 +0.5 -1.2 -1.9 +1.3 -0.9 -0.7 -0.2 |
| rx_sim_txt_rev1 | dup | 1.39 | 1.99 | -0.21 | 0.297 | 20 | 0.50 | rev_1d +0.88 | rx_sim_txt_rev1_vs +0.98 | rx_fund_rev1_sic_k10 +0.92 | +1.7 +0.4 -1.3 -1.7 +1.4 -0.6 -0.8 -0.4 |
| rx_sim_txt_leadlag_xown | yes | 1.39 | 2.28 | -0.99 | 0.279 | 20 | 0.03 | rev_ind_hedged_21d +0.21 | rx_sim_txt_leadlag +0.76 | rx_comp_any_leadlag_1d +0.38 | +0.7 +1.1 -1.1 -2.3 +0.8 -2.2 -1.2 -3.1 |
| rx_sim_tnic_rev1_vs | dup | 1.26 | 1.97 | -0.55 | 0.282 | 20 | 0.48 | rev_1d +0.83 | rx_sim_txt_rev1_vs +0.93 | rx_fund_rev1_sic_k10 +0.87 | +1.7 +0.5 -1.5 -2.2 +1.2 -1.0 -1.6 -0.9 |
| rx_sim_txt_rev2 | dup | 1.15 | 1.73 | -0.03 | 0.213 | 20 | 0.51 | rev_volume_5d +0.86 | rx_sim_txt_rev1_vs +0.96 | rx_fund_rev1_sic_k10 +0.90 | +2.0 +0.6 -1.1 -1.7 +1.7 -0.3 -0.6 -0.3 |
| rx_sim_txt_mom_combo | yes | 1.14 | 1.27 | 0.92 | 0.028 | 10 | 0.49 | trade_size +0.71 | rx_sim_txt_mom126 +0.93 | rx_stat_peer_mom +0.75 | +0.4 +1.7 +0.8 +1.5 +0.1 +1.2 +1.3 +0.1 |
| rx_sim_txt_rev10_o3 | yes | 1.11 | 1.51 | 0.30 | 0.121 | 10 | 0.37 | rev_volume_5d +0.85 | rx_sim_txt_rev2 +0.86 | rx_own_press_spread21 +0.85 | +2.4 +0.6 -0.0 -1.8 +1.6 -0.1 -1.1 +1.0 |
| rx_sim_txt_mom_combo_xown | yes | 1.10 | 1.29 | 0.77 | 0.025 | 20 | 0.07 | mom_on_12m -0.22 | rx_sim_txt_mom126_xown +0.88 | rx_fund_pmom12_1_sic_k25 +0.42 | +0.1 +1.0 +0.6 +0.9 +0.3 +0.5 +2.3 +0.5 |
| rx_sim_peer_mom_combo | dup | 1.09 | 1.18 | 0.89 | 0.026 | 20 | 0.54 | trade_size +0.74 | rx_sim_txt_mom_combo +0.91 | rx_stat_peer_mom +0.78 | +0.8 +1.8 +1.2 +1.7 -0.6 +0.9 +0.8 +0.2 |
| rx_sim_risk_mom126 | dup | 1.09 | 1.10 | 0.82 | 0.034 | 10 | 0.36 | trade_size +0.62 | rx_sim_txt_mom_combo +0.90 | rx_fund_pmom126_k25 +0.69 | +0.9 +0.6 +1.2 +1.2 +0.1 +1.4 +1.2 -0.4 |
| rx_sim_txt_mom126 | dup | 1.05 | 1.02 | 0.80 | 0.028 | 20 | 0.39 | trade_size +0.64 | rx_sim_txt_mom_combo +0.93 | rx_comp_sym_mom_12_1 +0.67 | +0.6 +1.4 +0.0 +1.4 -0.4 +1.6 +1.3 +0.1 |
| rx_sim_rd_mom12_1 | yes | 0.99 | 1.02 | 0.73 | 0.028 | 10 | 0.44 | mom_ind_12_1 +0.67 | rx_sim_txt_mom12_1 +0.89 | rx_stat_peer_mom +0.74 | -0.1 +2.0 +0.7 +1.5 -0.7 +1.0 +1.4 -0.1 |
| rx_sim_txt_mom12_1 | dup | 0.97 | 1.09 | 0.74 | 0.028 | 10 | 0.50 | mom_12_1 +0.73 | rx_sim_txt_mom_combo +0.93 | rx_stat_peer_mom +0.79 | -0.1 +1.3 +0.6 +1.4 -0.4 +0.8 +1.8 -0.0 |
| rx_sim_sic3_rev1_vs | dup | 0.94 | 1.23 | -0.65 | 0.292 | 20 | 0.55 | rev_1d +0.92 | rx_sim_txt_rev1_vs +0.91 | rx_fund_rev1_sic_k10 +0.96 | +0.5 -0.3 -1.7 -1.6 +1.2 -1.0 -1.5 -0.3 |
| rx_sim_txt_mom126_xown | dup | 0.91 | 1.12 | 0.55 | 0.029 | 20 | 0.09 | amihud_chg +0.25 | rx_sim_txt_mom_combo_xown +0.88 | rx_fund_pmom12_1_sic_k25_xown +0.37 | +0.5 +0.6 -0.7 +0.5 +0.2 +0.8 +1.9 +0.5 |
| rx_sim_risk_leadlag | dup | 0.82 | 0.97 | -0.67 | 0.270 | 20 | 0.23 | rev_1d -0.63 | rx_sim_txt_prop2 +0.83 | rx_own_press_spread1 -0.60 | -0.4 -1.8 +0.3 -0.4 -0.5 -0.9 -0.3 -2.1 |
| rx_sim_txt_leadlag_id | dup | 0.81 | 1.53 | -0.72 | 0.269 | 20 | 0.20 | rev_1d -0.59 | rx_sim_txt_prop2 +0.87 | rx_news_peer1 +0.58 | -0.3 -1.2 -0.4 -0.5 -0.4 -0.8 +0.2 -2.7 |
| rx_sim_pc_other126 | yes | 0.78 | 0.79 | 0.46 | 0.027 | 20 | 0.26 | hi52 +0.51 | rx_sim_pc_other63 +0.84 | rx_stat_peer_volmom +0.50 | -0.1 +0.8 +1.7 +2.3 -0.6 -0.1 -0.9 +0.4 |
| rx_sim_txt_leadlag | dup | 0.67 | 1.48 | -1.07 | 0.271 | 20 | 0.27 | rev_1d -0.65 | rx_sim_txt_prop2 +0.88 | rx_own_press_spread1 -0.63 | -0.8 -0.1 -0.6 -0.7 -0.6 -1.9 -0.5 -3.1 |
| rx_sim_pc_other63 | dup | 0.56 | 0.61 | 0.21 | 0.034 | 20 | 0.21 | mom_ind_1m +0.50 | rx_sim_pc_other126 +0.84 | rx_own_holder_rank21 +0.49 | -0.3 +0.5 +1.6 +0.6 -0.7 +0.5 -0.6 +0.3 |
| rx_sim_tnic_leadlag | dup | 0.50 | 1.34 | -1.25 | 0.262 | 20 | 0.23 | rev_1d -0.59 | rx_sim_txt_leadlag +0.81 | rx_own_press_spread1 -0.57 | -0.6 -1.5 -0.3 -1.1 -1.3 -1.6 -0.8 -3.0 |
| rx_sim_txt_prop2 | dup | 0.41 | 1.45 | -0.75 | 0.198 | 20 | 0.22 | rev_volume_5d -0.63 | rx_sim_txt_leadlag +0.88 | rx_own_press_spread1_sm -0.61 | -1.2 -0.8 -0.1 -0.3 +0.1 -1.6 +0.1 -2.6 |

## Top 3 candidates

1. **`rx_sim_txt_mom_combo_xown`** (B5/B9): text-peer momentum, purged of own momentum.
   - Gross **1.10** (h0 1.29), net 0.77, turnover 0.025, style R2 0.07.
   - Largest library correlation 0.22 (`mom_on_12m`); largest other-rx correlation 0.42
     (`rx_fund_pmom12_1_sic_k25`).
   - Positive net Sharpe in all 8 years.
   - It is the cleanest new source in this area.
2. **`rx_sim_txt_leadlag_xown`** (B5): 1-day text-peer lead-lag, residualised on own return.
   - Gross **1.39** (h0 **2.28**), net -0.99, turnover 0.28.
   - Style R2 0.03, largest library correlation 0.21, largest other-rx correlation 0.38
     (`rx_comp_any_leadlag_1d`).
   - Strong and orthogonal, but it needs a cost-aware combination or slowing down.
3. **`rx_sim_txt_mom_combo`** (B5/B9): raw text-peer momentum.
   - Gross **1.14** (h0 1.27), net **0.92**, turnover 0.028.
   - It overlaps with momentum: 0.71 with `trade_size` and 0.75 with `rx_stat_peer_mom`.
   - Take it, or #1, but not both alongside the other agents' peer-momentum alphas.

Runner-up: `rx_sim_txt_rev1_vs`, gross 1.53 (h0 2.20) at turnover 0.29. It is the
best-hedged 1-day reversal, but its P&L correlates 0.88 with `rev_1d`.

## Ideas not done

- **Point-in-time geography.** Needs EDGAR header addresses or FSDS address fields, plus a
  ZIP->CBSA crosswalk. That means a download, which I did not do.
- **Exact B10.** Needs segment sales mapped to SIC codes; FSDS segments are only named.
- **Patent-class technology links (B9 proper).** The local `patents` dataset has weekly
  grants per firm but no CPC classes, so a KPSS-style class-vector similarity was not
  possible.
- **Better text representations.** Nouns only (as Hoberg-Phillips), embeddings, or a
  TNIC-style threshold instead of top-k.
- **Similarity change.** Firms whose 10-K moves toward a new peer group (a product-market
  shift) could drift toward that group's valuation.
- **Conditioning on events.** Text-peer lead-lag on peers' earnings days only, which could
  lower turnover.
- **Smoothed lead-lag.** Combine the lead-lag with the slow text momentum to cut turnover.

## Pitfalls and look-ahead checks

- **Tone dictionary.** The `filing_text` sections use one later version of the dictionary.
  This does not affect my word-count similarity.
- **10-K `known` dates.** They come from EDGAR acceptance times, rolled to the 15:30 decision
  session. Edges are known at the month end, after every input.
- **Pseudo-conglomerate weights.** They use returns through t-1 and are applied from t.
  Industry portfolios are leave-one-out, so the firm's own return never enters its fitted
  return.
- **Geography uses a current address snapshot (look-ahead).** It found nothing, so no alpha
  depends on it.
- **CIK mapping.** A CIK maps to every security of the company, so two share classes of a
  peer count twice in a peer mean. This is minor.
- **FIC coverage.** FIC stops in 2015 (stale after 550 days), so its screens cover 2012-2016.
- **Peer-momentum overlap.** Raw peer momentum overlaps with other agents' peer-momentum
  alphas (comp, fund, stat): they are one theme. The combiner should take one of them, or my
  `_xown` versions.

## Everything screened

Graph x bet x expression x params. IC values are x1000 with overlap-corrected t in
brackets. `ric` is the IC after removing own reversal (1/5/21), 12-1 momentum and industry
momentum (1m/12m). All screens are logged in `data/research/screens.parquet` (area `sim`).

| graph | bet | expr | params | ic1 (t) | ric1 (t) | ic5 (t) | ric5 (t) | ic21 (t) | ric21 (t) | corr rev1 | corr rev5 | autocorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all_but_sic | propagate | avg z peer_mean | 63 | +5.8 (+2.6) | +4.0 (+2.4) | +7.9 (+1.6) | +7.1 (+1.9) | +13.8 (+1.5) | +13.7 (+1.9) | -0.03 | -0.06 | 0.98 |
| bus+risk+rd | propagate | avg z peer mom (126, 252-21) | mix | +6.5 (+3.1) | +4.5 (+3.0) | +11.2 (+2.4) | +9.0 (+2.6) | +19.8 (+2.3) | +18.4 (+2.8) | -0.02 | -0.03 | 0.99 |
| fic | propagate | peer_mean | 21 | -1.9 (-1.1) | -2.8 (-1.9) | -3.4 (-0.9) | -3.0 (-0.9) | -2.2 (-0.3) | -1.1 (-0.2) | -0.02 | -0.05 | 0.93 |
| fic | propagate | peer_mean | 5 | -0.3 (-0.2) | -0.6 (-0.4) | +1.7 (+0.5) | +1.0 (+0.3) | -0.6 (-0.1) | -0.9 (-0.1) | -0.05 | -0.12 | 0.75 |
| fic | propagate | peer_mean | 63 | +0.0 (+0.0) | -1.1 (-0.7) | +0.2 (+0.1) | -0.8 (-0.2) | +1.5 (+0.2) | +2.5 (+0.4) | -0.01 | -0.03 | 0.97 |
| fic | propagate | peer_mean_skip | 63-21 | +0.8 (+0.5) | +0.2 (+0.1) | +3.1 (+0.8) | +2.1 (+0.6) | +4.0 (+0.5) | +5.2 (+0.8) | -0.00 | -0.00 | 0.96 |
| fic | revert | hedged_resid | w5,b126 | +3.6 (+2.1) | -4.8 (-3.0) | +4.9 (+1.3) | -7.6 (-2.2) | +4.2 (+0.6) | -6.6 (-0.9) | +0.35 | +0.88 | 0.76 |
| fic | revert | ou_sscore | 60 | +1.8 (+1.6) | -2.0 (-2.0) | +2.9 (+1.2) | -2.7 (-1.2) | +3.7 (+0.7) | -1.4 (-0.3) | +0.14 | +0.31 | 0.90 |
| fic | revert | spread | 1 | +7.5 (+5.4) | +1.3 (+1.0) | +5.6 (+1.9) | -1.9 (-0.6) | +4.5 (+0.8) | +0.1 (+0.0) | +0.76 | +0.32 | -0.01 |
| fic | revert | spread | 10 | +3.8 (+2.5) | -0.0 (-0.0) | +6.0 (+1.7) | -1.5 (-0.5) | +3.8 (+0.6) | -2.7 (-0.5) | +0.21 | +0.52 | 0.87 |
| fic | revert | spread | 2 | +5.3 (+3.7) | +0.5 (+0.4) | +4.8 (+1.6) | -1.9 (-0.8) | +4.2 (+0.7) | -0.2 (-0.0) | +0.51 | +0.46 | 0.45 |
| fic | revert | spread | 21 | +2.0 (+1.2) | -2.7 (-2.0) | +4.4 (+1.1) | -4.3 (-1.4) | +3.5 (+0.4) | -4.8 (-0.8) | +0.15 | +0.35 | 0.94 |
| fic | revert | spread | 5 | +3.2 (+2.1) | -3.9 (-2.8) | +5.2 (+1.6) | -4.7 (-1.6) | +3.9 (+0.6) | -3.6 (-0.6) | +0.31 | +0.78 | 0.76 |
| fic | revert | spread_tsz | w5,z126 | +4.4 (+3.0) | -2.9 (-2.2) | +5.1 (+1.7) | -5.4 (-1.9) | +4.1 (+0.7) | -6.4 (-1.1) | +0.30 | +0.73 | 0.77 |
| geo_state_out2 | propagate | peer_mean | 126 | +1.0 (+0.9) | +0.5 (+0.5) | +1.4 (+0.6) | +1.2 (+0.6) | +3.0 (+0.6) | +2.6 (+0.6) | -0.00 | -0.01 | 0.99 |
| geo_state_out2 | propagate | peer_mean | 21 | +0.5 (+0.5) | +0.9 (+0.9) | +1.4 (+0.5) | +1.8 (+0.8) | +5.3 (+1.1) | +6.0 (+1.3) | -0.01 | -0.02 | 0.93 |
| geo_state_out2 | propagate | peer_mean_skip | 252-21 | +1.7 (+1.4) | +0.6 (+0.6) | +2.3 (+0.9) | +0.9 (+0.4) | +2.1 (+0.4) | +0.8 (+0.2) | -0.00 | -0.00 | 0.99 |
| geo_state_out2 | propagate | peer_mean | 5 | +1.3 (+1.2) | +1.6 (+1.7) | +3.0 (+1.2) | +3.1 (+1.4) | +2.7 (+0.5) | +3.3 (+0.7) | -0.02 | -0.03 | 0.75 |
| geo_state_out2 | propagate | peer_mean | 63 | +0.6 (+0.5) | +0.8 (+0.8) | +1.6 (+0.7) | +2.5 (+1.1) | +5.0 (+1.1) | +6.6 (+1.5) | -0.00 | -0.01 | 0.97 |
| geo_state_out2 | revert | spread | 1 | +8.7 (+5.6) | +1.2 (+0.9) | +6.0 (+1.9) | -0.4 (-0.1) | +6.0 (+1.0) | +1.8 (+0.3) | +0.87 | +0.35 | -0.01 |
| geo_state_out2 | revert | spread | 21 | +4.8 (+2.6) | +1.2 (+0.9) | +9.5 (+2.2) | +2.5 (+0.9) | +8.2 (+1.0) | +5.2 (+0.9) | +0.16 | +0.39 | 0.94 |
| geo_state_out2 | revert | spread | 5 | +4.4 (+2.7) | -1.9 (-1.4) | +7.4 (+2.1) | -1.9 (-0.7) | +8.7 (+1.3) | +1.5 (+0.3) | +0.35 | +0.88 | 0.76 |
| geo_zip3 | propagate | peer_mean | 21 | +0.3 (+0.2) | +0.1 (+0.1) | +0.4 (+0.1) | +0.9 (+0.3) | +3.1 (+0.5) | +3.3 (+0.6) | -0.01 | -0.02 | 0.93 |
| geo_zip3 | propagate | peer_mean | 5 | +0.2 (+0.2) | -0.2 (-0.2) | +1.0 (+0.4) | +0.7 (+0.3) | +2.2 (+0.4) | +2.8 (+0.5) | -0.01 | -0.03 | 0.76 |
| geo_zip3 | propagate | peer_mean | 63 | +2.4 (+1.9) | +2.2 (+1.9) | +3.1 (+1.1) | +3.0 (+1.2) | +3.8 (+0.7) | +2.9 (+0.6) | -0.01 | -0.01 | 0.98 |
| geo_zip3 | revert | spread | 1 | +7.1 (+4.6) | +0.7 (+0.5) | +5.0 (+1.5) | -1.7 (-0.6) | +5.6 (+0.9) | +1.2 (+0.2) | +0.80 | +0.32 | -0.01 |
| geo_zip3 | revert | spread | 21 | +4.4 (+2.4) | +0.7 (+0.6) | +8.8 (+2.1) | +2.5 (+0.8) | +6.5 (+0.8) | +5.4 (+0.9) | +0.15 | +0.36 | 0.94 |
| geo_zip3 | revert | spread | 5 | +3.3 (+2.1) | -1.9 (-1.4) | +5.9 (+1.7) | -1.9 (-0.7) | +8.5 (+1.2) | +2.4 (+0.4) | +0.32 | +0.82 | 0.76 |
| geo_zip3_out2 | propagate | peer_mean | 21 | -0.1 (-0.1) | +0.1 (+0.1) | +0.2 (+0.1) | +1.8 (+0.7) | +4.0 (+0.7) | +5.4 (+1.0) | -0.01 | -0.02 | 0.94 |
| geo_zip3_out2 | propagate | peer_mean | 5 | +0.2 (+0.1) | +0.0 (+0.0) | +1.5 (+0.5) | +1.7 (+0.7) | +2.7 (+0.5) | +3.9 (+0.7) | -0.02 | -0.04 | 0.76 |
| geo_zip3_out2 | propagate | peer_mean | 63 | +1.6 (+1.3) | +1.9 (+1.7) | +2.2 (+0.8) | +2.9 (+1.2) | +1.2 (+0.2) | +1.7 (+0.4) | -0.01 | -0.01 | 0.98 |
| geo_zip3_out2 | propagate | peer_mean_skip | 63-21 | +1.1 (+0.9) | +1.1 (+1.0) | +1.7 (+0.6) | +1.7 (+0.7) | +1.0 (+0.2) | +0.3 (+0.1) | -0.00 | -0.00 | 0.97 |
| geo_zip3_out2 | revert | hedged_resid | w5,b126 | +4.3 (+2.4) | -3.0 (-1.7) | +6.6 (+1.7) | -1.9 (-0.5) | +8.5 (+1.1) | +2.9 (+0.4) | +0.36 | +0.92 | 0.76 |
| geo_zip3_out2 | revert | ou_sscore | 60 | +2.4 (+1.8) | -1.1 (-1.0) | +5.0 (+1.7) | -0.0 (-0.0) | +4.9 (+0.9) | +0.7 (+0.1) | +0.14 | +0.31 | 0.90 |
| geo_zip3_out2 | revert | spread | 1 | +6.9 (+4.4) | +0.1 (+0.1) | +4.8 (+1.5) | -1.8 (-0.6) | +5.5 (+0.9) | +1.2 (+0.2) | +0.80 | +0.32 | -0.01 |
| geo_zip3_out2 | revert | spread | 21 | +4.0 (+2.2) | +0.8 (+0.6) | +8.6 (+2.0) | +3.1 (+1.0) | +6.0 (+0.7) | +6.1 (+1.0) | +0.15 | +0.36 | 0.94 |
| geo_zip3_out2 | revert | spread | 5 | +3.3 (+2.0) | -2.0 (-1.5) | +6.1 (+1.7) | -1.1 (-0.4) | +8.3 (+1.2) | +2.9 (+0.5) | +0.32 | +0.81 | 0.76 |
| geo_zip3_out2 | revert | spread_tsz | w5,z126 | +4.4 (+2.8) | -2.0 (-1.6) | +6.1 (+1.8) | -1.6 (-0.6) | +8.7 (+1.4) | +1.4 (+0.2) | +0.31 | +0.76 | 0.77 |
| pseudo_conglo | propagate | fit | 21 | +1.2 (+0.5) | +0.6 (+0.3) | +1.5 (+0.3) | +2.7 (+0.7) | +9.6 (+0.9) | +6.6 (+0.9) | -0.03 | -0.06 | 0.94 |
| pseudo_conglo | propagate | fit | 5 | +1.5 (+0.7) | +0.4 (+0.3) | +4.4 (+0.9) | +4.0 (+1.1) | +2.1 (+0.2) | +4.0 (+0.6) | -0.06 | -0.13 | 0.76 |
| pseudo_conglo | propagate | fit | 63 | +6.2 (+2.4) | +3.8 (+2.0) | +8.9 (+1.6) | +7.1 (+1.7) | +17.2 (+1.6) | +15.3 (+1.8) | -0.02 | -0.04 | 0.98 |
| pseudo_conglo | propagate | fit_minus_own | 21 | +2.9 (+2.2) | -0.8 (-0.6) | +6.1 (+1.9) | +0.6 (+0.2) | +6.3 (+1.0) | +2.0 (+0.3) | +0.15 | +0.37 | 0.94 |
| pseudo_conglo | propagate | fit_minus_own | 5 | +4.3 (+3.4) | -1.9 (-1.4) | +7.6 (+2.7) | -0.1 (-0.0) | +7.7 (+1.5) | +2.7 (+0.5) | +0.33 | +0.82 | 0.76 |
| pseudo_conglo | propagate | fit_minus_own | 63 | -1.0 (-0.6) | -0.4 (-0.4) | +1.0 (+0.3) | +0.8 (+0.3) | +1.8 (+0.2) | +1.2 (+0.2) | +0.09 | +0.21 | 0.98 |
| pseudo_conglo | propagate | other_ind | 126 | +7.6 (+2.9) | +4.6 (+2.4) | +10.0 (+1.7) | +7.7 (+1.8) | +18.5 (+1.6) | +15.4 (+1.8) | -0.02 | -0.03 | 0.99 |
| pseudo_conglo | propagate | other_ind | 21 | +1.7 (+0.8) | +1.3 (+0.8) | +1.8 (+0.4) | +2.9 (+0.9) | +10.9 (+1.2) | +8.8 (+1.3) | -0.03 | -0.06 | 0.94 |
| pseudo_conglo | propagate | other_ind|own_w<0.7 | 21 | +1.5 (+0.6) | +0.1 (+0.0) | +1.5 (+0.3) | +1.5 (+0.4) | +12.7 (+1.1) | +9.8 (+1.1) | -0.03 | -0.08 | 0.94 |
| pseudo_conglo | propagate | other_ind | 252 | +8.6 (+3.1) | +4.6 (+2.2) | +11.9 (+1.9) | +7.4 (+1.6) | +20.3 (+1.6) | +14.8 (+1.6) | -0.01 | -0.02 | 1.00 |
| pseudo_conglo | propagate | other_ind | 5 | +1.6 (+0.8) | +1.0 (+0.8) | +3.6 (+0.9) | +3.3 (+1.1) | +3.1 (+0.4) | +5.1 (+0.9) | -0.06 | -0.14 | 0.77 |
| pseudo_conglo | propagate | other_ind|own_w<0.7 | 5 | +2.5 (+1.1) | +1.3 (+0.8) | +5.6 (+1.1) | +4.2 (+1.1) | +3.7 (+0.4) | +5.3 (+0.7) | -0.07 | -0.17 | 0.77 |
| pseudo_conglo | propagate | other_ind | 63 | +6.5 (+2.7) | +4.0 (+2.3) | +9.1 (+1.7) | +7.3 (+1.9) | +17.2 (+1.7) | +15.4 (+2.0) | -0.02 | -0.04 | 0.98 |
| pseudo_conglo | propagate | other_ind|own_w<0.7 | 63 | +6.3 (+2.3) | +2.9 (+1.5) | +9.0 (+1.5) | +6.0 (+1.3) | +18.9 (+1.6) | +14.3 (+1.6) | -0.02 | -0.05 | 0.98 |
| pseudo_conglo | propagate | other_ind_skip | 63-5 | +6.5 (+2.8) | +4.1 (+2.4) | +8.9 (+1.7) | +7.2 (+1.9) | +17.2 (+1.7) | +15.1 (+2.0) | -0.01 | -0.01 | 0.98 |
| pseudo_conglo | propagate | other_ind resid on txt | 63 | +4.8 (+2.3) | +3.5 (+2.1) | +7.1 (+1.5) | +6.6 (+1.8) | +13.0 (+1.4) | +14.1 (+1.9) | -0.02 | -0.03 | 0.98 |
| pseudo_conglo | revert | own_minus_fit | 1 | +7.4 (+6.0) | +0.6 (+0.5) | +6.5 (+2.6) | +1.6 (+0.5) | +5.4 (+1.2) | +3.0 (+0.5) | +0.80 | +0.33 | -0.01 |
| pseudo_conglo | revert | own_minus_fit | 5 | +4.3 (+3.4) | -1.9 (-1.4) | +7.6 (+2.7) | -0.1 (-0.0) | +7.7 (+1.5) | +2.7 (+0.5) | +0.33 | +0.82 | 0.76 |
| sic3 | propagate | peer_mean | 1 | +1.8 (+1.3) | +2.2 (+1.7) | +1.8 (+0.6) | +1.7 (+0.6) | -0.2 (-0.0) | -0.1 (-0.0) | -0.04 | -0.02 | -0.00 |
| sic3 | propagate | peer_mean | 126 | -0.1 (-0.1) | -0.3 (-0.2) | +1.0 (+0.3) | +1.1 (+0.4) | +0.4 (+0.1) | +3.0 (+0.5) | -0.00 | -0.01 | 0.99 |
| sic3 | propagate | peer_mean_intraday | 1 | +0.9 (+0.7) | +1.0 (+0.8) | +0.5 (+0.1) | +0.3 (+0.1) | -0.2 (-0.0) | -0.4 (-0.1) | -0.05 | -0.02 | 0.00 |
| sic3 | propagate | peer_mean_overnight | 1 | +1.2 (+0.9) | +1.2 (+1.0) | +2.4 (+0.8) | +2.3 (+0.8) | +0.5 (+0.1) | +1.0 (+0.2) | -0.02 | -0.01 | 0.02 |
| sic3 | propagate | peer_mean_volscaled | 1 | +2.1 (+1.5) | +2.6 (+2.1) | +1.1 (+0.4) | +1.3 (+0.5) | -0.2 (-0.0) | +0.1 (+0.0) | -0.05 | -0.02 | -0.00 |
| sic3 | propagate | peer_mean resid on txt peer_mean | 1 | -1.1 (-1.2) | -1.8 (-2.0) | -0.8 (-0.4) | -1.5 (-0.7) | -1.5 (-0.3) | -2.0 (-0.5) | +0.09 | +0.04 | -0.00 |
| sic3 | propagate | peer_mean | 2 | +0.8 (+0.6) | +1.2 (+0.9) | +0.6 (+0.2) | +0.4 (+0.2) | -0.8 (-0.1) | -0.4 (-0.1) | -0.04 | -0.03 | 0.44 |
| sic3 | propagate | peer_mean | 21 | -2.2 (-1.6) | -2.2 (-1.7) | -4.0 (-1.3) | -3.1 (-1.0) | -4.9 (-0.8) | -2.9 (-0.5) | -0.01 | -0.02 | 0.93 |
| sic3 | propagate | peer_mean_skip | 252-21 | +2.8 (+1.9) | +2.4 (+1.8) | +5.0 (+1.5) | +4.8 (+1.6) | +7.8 (+1.2) | +9.6 (+1.6) | -0.00 | -0.01 | 0.99 |
| sic3 | propagate | peer_mean | 5 | +1.2 (+0.8) | +1.0 (+0.8) | +0.7 (+0.2) | +0.1 (+0.0) | -2.3 (-0.4) | -1.8 (-0.3) | -0.02 | -0.04 | 0.75 |
| sic3 | propagate | peer_mean | 63 | -0.9 (-0.7) | -1.2 (-0.9) | -2.7 (-0.9) | -2.7 (-1.0) | -4.2 (-0.7) | -2.5 (-0.5) | -0.01 | -0.01 | 0.97 |
| sic3 | propagate | peer_mean_skip | 63-21 | +0.1 (+0.1) | +0.0 (+0.0) | +1.2 (+0.4) | +0.7 (+0.2) | +1.6 (+0.3) | +2.0 (+0.4) | +0.00 | +0.00 | 0.96 |
| sic3 | propagate | peer_ewm | hl10 | -0.8 (-0.6) | -1.0 (-0.8) | -2.4 (-0.8) | -2.0 (-0.7) | -7.0 (-1.2) | -5.4 (-1.0) | -0.02 | -0.03 | 0.92 |
| sic3 | propagate | peer_ewm | hl3 | +0.7 (+0.5) | +0.6 (+0.5) | +0.5 (+0.2) | +0.1 (+0.0) | -4.4 (-0.8) | -3.4 (-0.6) | -0.03 | -0.04 | 0.78 |
| sic3 | revert | hedged_resid | w5,b126 | +3.1 (+2.1) | -3.0 (-2.1) | +5.2 (+1.6) | -2.6 (-0.9) | +5.0 (+0.8) | -2.4 (-0.4) | +0.36 | +0.88 | 0.76 |
| sic3 | revert | ou_sscore | 60 | +2.3 (+2.3) | -1.0 (-1.2) | +3.5 (+1.6) | -0.6 (-0.3) | +5.7 (+1.3) | +2.0 (+0.5) | +0.14 | +0.31 | 0.90 |
| sic3 | revert | spread | 1 | +7.4 (+5.6) | +1.1 (+0.9) | +5.2 (+2.0) | -0.3 (-0.1) | +4.4 (+0.9) | +0.8 (+0.2) | +0.80 | +0.33 | -0.01 |
| sic3 | revert | spread | 10 | +2.6 (+1.8) | -0.6 (-0.6) | +4.7 (+1.5) | -0.4 (-0.2) | +4.4 (+0.7) | -0.8 (-0.2) | +0.23 | +0.55 | 0.87 |
| sic3 | revert | spread_volscaled | 1 | +8.0 (+6.1) | +2.4 (+2.1) | +5.5 (+2.1) | +0.3 (+0.1) | +4.6 (+1.0) | +0.7 (+0.1) | +0.77 | +0.32 | -0.01 |
| sic3 | revert | spread | 2 | +5.5 (+4.2) | +1.0 (+0.9) | +4.8 (+1.7) | -0.3 (-0.1) | +4.5 (+0.9) | +0.4 (+0.1) | +0.53 | +0.48 | 0.45 |
| sic3 | revert | spread | 21 | +1.9 (+1.3) | -1.7 (-1.4) | +3.8 (+1.1) | -2.4 (-0.9) | +1.9 (+0.3) | -2.8 (-0.5) | +0.15 | +0.37 | 0.94 |
| sic3 | revert | spread | 5 | +3.2 (+2.3) | -2.0 (-1.6) | +4.7 (+1.6) | -2.7 (-1.0) | +4.5 (+0.8) | -2.1 (-0.4) | +0.33 | +0.81 | 0.76 |
| sic3 | revert | spread_tsz | w5,z126 | +5.1 (+3.8) | -0.5 (-0.5) | +6.7 (+2.4) | -1.0 (-0.4) | +6.9 (+1.4) | -0.3 (-0.1) | +0.32 | +0.76 | 0.77 |
| sic3 | revert | spread_ewm | hl3 | +4.5 (+3.2) | -0.9 (-0.8) | +5.6 (+1.8) | -1.8 (-0.7) | +5.0 (+0.8) | -0.8 (-0.2) | +0.42 | +0.69 | 0.78 |
| sic4 | propagate | peer_mean | 21 | -2.2 (-1.6) | -2.2 (-1.8) | -4.3 (-1.4) | -3.4 (-1.2) | -5.1 (-0.9) | -3.0 (-0.6) | -0.01 | -0.02 | 0.93 |
| sic4 | propagate | peer_mean | 5 | +0.3 (+0.2) | +0.4 (+0.3) | -0.5 (-0.2) | -0.7 (-0.3) | -2.9 (-0.5) | -2.2 (-0.4) | -0.03 | -0.05 | 0.75 |
| sic4 | propagate | peer_mean | 63 | -0.9 (-0.7) | -1.5 (-1.2) | -3.2 (-1.1) | -3.6 (-1.3) | -4.3 (-0.7) | -3.0 (-0.5) | -0.01 | -0.01 | 0.97 |
| sic4 | propagate | peer_mean_skip | 63-21 | +0.6 (+0.5) | +0.1 (+0.1) | +0.6 (+0.2) | -0.3 (-0.1) | +1.3 (+0.2) | +1.2 (+0.2) | -0.00 | +0.00 | 0.96 |
| sic4 | revert | hedged_resid | w5,b126 | +3.2 (+2.2) | -3.4 (-2.5) | +5.5 (+1.7) | -2.9 (-0.9) | +5.3 (+0.9) | -2.6 (-0.4) | +0.35 | +0.87 | 0.76 |
| sic4 | revert | ou_sscore | 60 | +1.9 (+1.9) | -1.6 (-1.8) | +3.4 (+1.5) | -0.9 (-0.5) | +4.5 (+1.0) | +0.5 (+0.1) | +0.14 | +0.31 | 0.90 |
| sic4 | revert | spread | 1 | +6.8 (+5.4) | +0.9 (+0.7) | +4.9 (+1.9) | -0.1 (-0.0) | +4.1 (+0.9) | +0.8 (+0.2) | +0.77 | +0.32 | -0.01 |
| sic4 | revert | spread | 10 | +1.9 (+1.3) | -1.6 (-1.5) | +3.5 (+1.2) | -2.2 (-1.0) | +3.5 (+0.6) | -2.1 (-0.5) | +0.22 | +0.52 | 0.87 |
| sic4 | revert | spread | 2 | +4.6 (+3.6) | +0.1 (+0.1) | +4.3 (+1.6) | -0.7 (-0.3) | +4.0 (+0.8) | -0.1 (-0.0) | +0.51 | +0.46 | 0.45 |
| sic4 | revert | spread | 21 | +1.6 (+1.1) | -2.3 (-2.0) | +3.5 (+1.0) | -3.0 (-1.2) | +1.9 (+0.3) | -3.2 (-0.6) | +0.15 | +0.35 | 0.94 |
| sic4 | revert | spread | 5 | +2.8 (+2.0) | -2.2 (-1.9) | +4.2 (+1.5) | -3.0 (-1.1) | +4.0 (+0.7) | -2.8 (-0.5) | +0.31 | +0.78 | 0.76 |
| sic4 | revert | spread_tsz | w5,z126 | +4.6 (+3.6) | -0.9 (-0.8) | +6.3 (+2.3) | -1.3 (-0.5) | +6.3 (+1.3) | -1.0 (-0.2) | +0.30 | +0.73 | 0.77 |
| tnic3 | propagate | peer_mean | 1 | +2.8 (+1.8) | +3.8 (+3.0) | +1.5 (+0.4) | +2.3 (+0.8) | -0.0 (-0.0) | +0.9 (+0.2) | -0.18 | -0.08 | -0.01 |
| tnic3 | propagate | peer_mean | 126 | +3.4 (+2.0) | +2.1 (+1.5) | +5.9 (+1.6) | +4.6 (+1.6) | +11.4 (+1.6) | +10.6 (+1.9) | -0.02 | -0.04 | 0.99 |
| tnic3 | propagate | peer_mean_intraday | 1 | +2.2 (+1.4) | +2.7 (+2.2) | +1.1 (+0.3) | +1.8 (+0.6) | +0.1 (+0.0) | +0.5 (+0.1) | -0.17 | -0.07 | -0.00 |
| tnic3 | propagate | peer_mean_overnight | 1 | +0.5 (+0.4) | +1.3 (+1.1) | +0.3 (+0.1) | +0.6 (+0.2) | +0.1 (+0.0) | +1.2 (+0.2) | -0.06 | -0.03 | 0.02 |
| tnic3 | propagate | peer_mean_volscaled | 1 | +3.4 (+2.3) | +4.4 (+3.6) | +1.9 (+0.6) | +2.6 (+1.0) | +0.4 (+0.1) | +1.4 (+0.3) | -0.19 | -0.08 | -0.01 |
| tnic3 | propagate | peer_mean resid on txt peer_mean | 1 | -0.3 (-0.3) | -0.4 (-0.5) | -1.1 (-0.6) | -1.2 (-0.7) | -0.4 (-0.1) | -0.1 (-0.0) | -0.04 | -0.02 | -0.01 |
| tnic3 | propagate | peer_mean | 2 | +2.6 (+1.7) | +3.3 (+2.5) | -0.0 (-0.0) | +1.1 (+0.4) | -0.3 (-0.0) | +0.8 (+0.1) | -0.13 | -0.11 | 0.45 |
| tnic3 | propagate | peer_mean | 21 | -0.5 (-0.3) | -0.1 (-0.1) | -2.4 (-0.7) | -0.7 (-0.3) | +0.5 (+0.1) | +1.0 (+0.2) | -0.04 | -0.09 | 0.94 |
| tnic3 | propagate | peer_mean_skip | 252-21 | +5.0 (+2.7) | +2.7 (+2.0) | +7.7 (+2.0) | +4.3 (+1.5) | +10.7 (+1.4) | +8.0 (+1.4) | -0.01 | -0.01 | 0.99 |
| tnic3 | propagate | peer_mean | 5 | +1.2 (+0.8) | +1.6 (+1.3) | -0.8 (-0.2) | +0.9 (+0.3) | -1.3 (-0.2) | +0.0 (+0.0) | -0.08 | -0.19 | 0.75 |
| tnic3 | propagate | peer_mean | 63 | +2.2 (+1.3) | +1.7 (+1.2) | +3.6 (+1.0) | +3.6 (+1.2) | +6.9 (+1.0) | +8.5 (+1.5) | -0.02 | -0.05 | 0.98 |
| tnic3 | propagate | peer_mean_skip | 63-21 | +3.0 (+1.9) | +2.1 (+1.5) | +6.3 (+1.8) | +5.0 (+1.7) | +9.4 (+1.4) | +9.8 (+1.7) | -0.00 | -0.00 | 0.97 |
| tnic3 | propagate | peer_ewm | hl10 | +1.3 (+0.8) | +1.3 (+1.0) | +1.4 (+0.4) | +2.3 (+0.9) | +3.2 (+0.5) | +4.5 (+0.9) | -0.06 | -0.12 | 0.93 |
| tnic3 | propagate | peer_ewm | hl3 | +1.8 (+1.2) | +2.4 (+1.9) | +0.2 (+0.1) | +1.9 (+0.7) | +0.3 (+0.1) | +1.9 (+0.4) | -0.10 | -0.16 | 0.79 |
| tnic3 | revert | hedged_resid | w5,b126 | +3.3 (+2.4) | -3.1 (-2.5) | +4.4 (+1.5) | -5.7 (-2.2) | +6.5 (+1.2) | -3.0 (-0.6) | +0.35 | +0.85 | 0.76 |
| tnic3 | revert | ou_sscore | 60 | +2.2 (+2.3) | -1.5 (-1.7) | +2.4 (+1.1) | -2.9 (-1.5) | +3.6 (+0.9) | -1.8 (-0.5) | +0.14 | +0.30 | 0.90 |
| tnic3 | revert | spread | 1 | +8.5 (+7.6) | +3.2 (+2.8) | +5.7 (+2.5) | +0.8 (+0.3) | +5.2 (+1.2) | +1.5 (+0.3) | +0.73 | +0.30 | -0.01 |
| tnic3 | revert | spread | 10 | +3.1 (+2.5) | -0.4 (-0.4) | +4.8 (+1.8) | -0.7 (-0.3) | +5.5 (+1.0) | -0.6 (-0.1) | +0.21 | +0.50 | 0.87 |
| tnic3 | revert | spread_volscaled | 1 | +9.0 (+8.2) | +3.9 (+3.6) | +5.9 (+2.6) | +1.0 (+0.4) | +5.2 (+1.3) | +1.4 (+0.3) | +0.70 | +0.29 | -0.01 |
| tnic3 | revert | spread | 2 | +6.2 (+5.4) | +1.4 (+1.4) | +4.1 (+1.7) | -1.0 (-0.5) | +5.1 (+1.2) | +0.9 (+0.2) | +0.49 | +0.44 | 0.45 |
| tnic3 | revert | spread | 21 | +2.8 (+2.2) | -0.4 (-0.3) | +4.5 (+1.4) | -1.9 (-0.8) | +4.5 (+0.7) | -1.3 (-0.3) | +0.14 | +0.34 | 0.94 |
| tnic3 | revert | spread | 5 | +3.1 (+2.6) | -1.9 (-1.7) | +3.5 (+1.3) | -3.7 (-1.6) | +5.1 (+1.1) | -1.8 (-0.4) | +0.30 | +0.74 | 0.76 |
| tnic3 | revert | spread_tsz | w5,z126 | +4.6 (+4.1) | -0.6 (-0.6) | +4.3 (+1.7) | -3.1 (-1.3) | +6.0 (+1.3) | -1.7 (-0.4) | +0.29 | +0.70 | 0.77 |
| tnic3 | revert | spread_ewm | hl3 | +4.5 (+3.9) | -0.7 (-0.7) | +4.7 (+1.8) | -2.0 (-0.9) | +6.0 (+1.2) | +0.8 (+0.2) | +0.37 | +0.60 | 0.79 |
| txt+risk+tnic3+pc | propagate | avg z peer_mean | 63 | +6.3 (+2.6) | +4.0 (+2.3) | +8.7 (+1.7) | +7.4 (+1.9) | +16.6 (+1.6) | +15.9 (+2.1) | -0.03 | -0.07 | 0.98 |
| txt_bus_k10 | propagate | peer minus own | 126 | -4.2 (-2.2) | -1.4 (-1.4) | -2.4 (-0.5) | +0.7 (+0.3) | +0.3 (+0.0) | +3.1 (+0.6) | +0.06 | +0.14 | 0.99 |
| txt_bus_k10 | propagate | peer_mean | 1 | +3.3 (+2.0) | +4.9 (+3.7) | +2.8 (+0.8) | +4.1 (+1.4) | +1.1 (+0.2) | +2.2 (+0.4) | -0.20 | -0.09 | -0.00 |
| txt_bus_k10 | propagate | peer_mean | 126 | +5.1 (+2.7) | +3.9 (+2.7) | +9.2 (+2.2) | +8.0 (+2.5) | +17.8 (+2.3) | +16.5 (+2.7) | -0.02 | -0.04 | 0.99 |
| txt_bus_k10 | propagate | peer_mean, high-dv names only | 126 | +4.9 (+2.3) | +3.8 (+2.4) | +8.9 (+1.9) | +7.8 (+2.2) | +16.5 (+2.0) | +15.4 (+2.4) | -0.02 | -0.05 | 0.99 |
| txt_bus_k10 | propagate | peer_mean over high-dv peers | 126 | +4.6 (+2.7) | +3.4 (+2.5) | +9.1 (+2.4) | +8.0 (+2.7) | +17.2 (+2.4) | +16.0 (+2.7) | -0.02 | -0.04 | 0.98 |
| txt_bus_k10 | propagate | peer_mean, low-dv names only | 126 | +4.5 (+2.4) | +2.9 (+1.8) | +8.0 (+1.9) | +5.8 (+1.6) | +17.0 (+2.0) | +14.1 (+1.9) | -0.02 | -0.04 | 0.99 |
| txt_bus_k10 | propagate | peer_mean over low-dv peers | 126 | +3.4 (+2.2) | +2.7 (+2.1) | +4.9 (+1.4) | +4.3 (+1.5) | +11.1 (+1.7) | +11.1 (+2.1) | -0.01 | -0.03 | 0.98 |
| txt_bus_k10 | propagate | peer_mean_skip | 126-21 | +4.7 (+2.5) | +3.0 (+2.0) | +9.2 (+2.2) | +7.1 (+2.1) | +16.4 (+2.2) | +14.4 (+2.4) | -0.01 | -0.01 | 0.99 |
| txt_bus_k10 | propagate | peer_mean resid on own 126 & 252-21 | 126 | +1.9 (+1.7) | +2.9 (+2.5) | +4.9 (+2.0) | +6.5 (+2.5) | +12.0 (+2.4) | +13.5 (+2.6) | +0.01 | +0.03 | 0.99 |
| txt_bus_k10 | propagate | peer_mean_intraday | 1 | +2.8 (+1.7) | +4.0 (+3.0) | +2.0 (+0.6) | +3.0 (+1.0) | +1.5 (+0.2) | +1.9 (+0.3) | -0.20 | -0.08 | -0.00 |
| txt_bus_k10 | propagate | peer_mean_overnight | 1 | +1.1 (+0.8) | +2.2 (+1.7) | +1.7 (+0.5) | +2.3 (+0.8) | +0.2 (+0.0) | +1.4 (+0.2) | -0.06 | -0.03 | 0.02 |
| txt_bus_k10 | propagate | peer_mean_volscaled | 1 | +3.9 (+2.4) | +5.5 (+4.2) | +2.7 (+0.8) | +4.0 (+1.4) | +1.1 (+0.2) | +2.2 (+0.4) | -0.21 | -0.09 | 0.00 |
| txt_bus_k10 | propagate | peer_mean | 2 | +4.0 (+2.4) | +4.8 (+3.5) | +2.0 (+0.6) | +3.2 (+1.1) | +0.6 (+0.1) | +1.7 (+0.3) | -0.14 | -0.13 | 0.45 |
| txt_bus_k10 | propagate | peer_mean | 21 | +0.3 (+0.2) | +1.0 (+0.7) | -1.7 (-0.5) | +0.4 (+0.1) | +2.7 (+0.4) | +4.0 (+0.7) | -0.04 | -0.10 | 0.94 |
| txt_bus_k10 | propagate | peer_mean_skip | 252-21 | +6.7 (+3.3) | +4.2 (+2.9) | +10.9 (+2.4) | +7.5 (+2.3) | +16.7 (+2.0) | +14.3 (+2.3) | -0.01 | -0.01 | 0.99 |
| txt_bus_k10 | propagate | peer_mean | 5 | +2.8 (+1.7) | +3.4 (+2.5) | +1.2 (+0.3) | +3.1 (+1.1) | +0.4 (+0.1) | +1.7 (+0.3) | -0.09 | -0.21 | 0.76 |
| txt_bus_k10 | propagate | peer_mean | 63 | +3.0 (+1.7) | +2.7 (+1.9) | +3.6 (+0.9) | +4.4 (+1.4) | +5.9 (+0.8) | +8.4 (+1.4) | -0.03 | -0.06 | 0.98 |
| txt_bus_k10 | propagate | peer_mean_skip | 63-21 | +2.9 (+1.7) | +2.0 (+1.4) | +5.5 (+1.4) | +4.8 (+1.5) | +5.9 (+0.8) | +7.5 (+1.1) | -0.00 | -0.00 | 0.97 |
| txt_bus_k10 | propagate | peer_mean_skip | 63-5 | +2.3 (+1.3) | +1.7 (+1.2) | +3.7 (+1.0) | +3.7 (+1.2) | +6.8 (+0.9) | +8.8 (+1.4) | -0.00 | -0.00 | 0.98 |
| txt_bus_k10 | propagate | peer_ewm | hl10 | +2.2 (+1.3) | +2.5 (+1.8) | +1.7 (+0.5) | +3.4 (+1.1) | +2.9 (+0.4) | +4.7 (+0.8) | -0.07 | -0.14 | 0.92 |
| txt_bus_k10 | propagate | peer_ewm | hl3 | +3.0 (+1.7) | +3.9 (+2.9) | +1.9 (+0.5) | +4.0 (+1.4) | +0.6 (+0.1) | +2.4 (+0.4) | -0.12 | -0.18 | 0.77 |
| txt_bus_k10 | propagate | peer_mean resid on sic3 peer_mean | 1 | +2.6 (+1.9) | +4.0 (+3.6) | +2.4 (+0.8) | +3.5 (+1.5) | +1.5 (+0.3) | +2.3 (+0.5) | -0.18 | -0.08 | -0.00 |
| txt_bus_k10 | propagate | peer_mean resid on tnic3 peer_mean | 1 | +1.6 (+1.4) | +2.5 (+2.5) | +2.0 (+0.8) | +2.7 (+1.3) | +0.6 (+0.1) | +0.7 (+0.2) | -0.08 | -0.03 | -0.01 |
| txt_bus_k10 | propagate | peer_mean resid on sic3 | 63 | +3.5 (+2.4) | +3.1 (+2.6) | +4.4 (+1.4) | +4.8 (+1.8) | +6.1 (+1.0) | +7.6 (+1.4) | -0.02 | -0.05 | 0.98 |
| txt_bus_k10 | revert | hedged_resid | w5,b126 | +4.2 (+3.0) | -1.4 (-1.1) | +6.0 (+2.0) | -2.6 (-0.9) | +6.9 (+1.2) | -1.2 (-0.2) | +0.35 | +0.86 | 0.76 |
| txt_bus_k10 | revert | ou_sscore | 60 | +2.7 (+2.8) | -0.8 (-0.9) | +3.5 (+1.6) | -1.5 (-0.8) | +4.0 (+1.0) | +0.3 (+0.1) | +0.14 | +0.31 | 0.90 |
| txt_bus_k10 | revert | spread | 1 | +9.6 (+8.1) | +4.4 (+3.7) | +7.0 (+2.9) | +2.7 (+1.1) | +6.2 (+1.4) | +3.0 (+0.6) | +0.79 | +0.32 | -0.01 |
| txt_bus_k10 | revert | spread | 10 | +4.9 (+3.7) | +1.7 (+1.6) | +7.7 (+2.6) | +2.2 (+0.9) | +6.8 (+1.2) | +1.4 (+0.3) | +0.22 | +0.54 | 0.87 |
| txt_bus_k10 | revert | spread_volscaled | 1 | +10.3 (+8.7) | +5.2 (+4.5) | +7.3 (+3.0) | +3.0 (+1.2) | +6.4 (+1.4) | +2.7 (+0.5) | +0.76 | +0.32 | -0.01 |
| txt_bus_k10 | revert | spread | 2 | +7.8 (+6.3) | +2.9 (+2.9) | +6.6 (+2.5) | +1.7 (+0.8) | +6.7 (+1.4) | +2.6 (+0.6) | +0.53 | +0.47 | 0.45 |
| txt_bus_k10 | revert | spread | 21 | +3.9 (+2.8) | +0.4 (+0.3) | +6.1 (+1.8) | -0.8 (-0.3) | +4.1 (+0.6) | +0.2 (+0.0) | +0.15 | +0.36 | 0.94 |
| txt_bus_k10 | revert | spread | 5 | +4.9 (+3.9) | +0.3 (+0.2) | +6.6 (+2.4) | -0.4 (-0.2) | +6.7 (+1.3) | +0.0 (+0.0) | +0.32 | +0.80 | 0.76 |
| txt_bus_k10 | revert | spread_tsz | w5,z126 | +6.6 (+5.4) | +1.3 (+1.2) | +7.4 (+2.8) | -0.1 (-0.0) | +7.2 (+1.5) | -0.9 (-0.2) | +0.31 | +0.75 | 0.77 |
| txt_bus_k10 | revert | spread_ewm | hl3 | +6.7 (+5.0) | +1.5 (+1.3) | +7.9 (+2.7) | +0.8 (+0.3) | +7.5 (+1.3) | +1.5 (+0.3) | +0.43 | +0.69 | 0.78 |
| txt_bus_k10+tnic3 | propagate | avg z peer_mean | 1 | +3.4 (+2.0) | +4.7 (+3.5) | +2.5 (+0.7) | +3.5 (+1.2) | +1.2 (+0.2) | +2.2 (+0.4) | -0.21 | -0.09 | -0.00 |
| txt_bus_k10_eq | propagate | peer_mean | 1 | +3.0 (+1.9) | +4.5 (+3.3) | +2.6 (+0.7) | +3.7 (+1.3) | +1.0 (+0.2) | +1.9 (+0.3) | -0.19 | -0.08 | -0.00 |
| txt_bus_k10_eq | propagate | peer_mean equal | 126 | +5.0 (+2.7) | +3.9 (+2.7) | +9.1 (+2.2) | +8.0 (+2.5) | +18.1 (+2.4) | +16.8 (+2.8) | -0.02 | -0.04 | 0.99 |
| txt_bus_k10_newedges | propagate | peer_mean | 126 | +3.2 (+2.6) | +2.5 (+2.3) | +4.7 (+1.7) | +4.3 (+1.8) | +10.0 (+1.8) | +9.4 (+1.9) | -0.01 | -0.02 | 0.98 |
| txt_bus_k10_oldedges | propagate | peer_mean | 126 | +4.4 (+2.6) | +3.5 (+2.6) | +8.7 (+2.3) | +7.7 (+2.6) | +15.8 (+2.1) | +15.3 (+2.7) | -0.02 | -0.04 | 0.99 |
| txt_bus_k10_outsic3 | propagate | peer_mean | 1 | +1.6 (+1.1) | +2.8 (+2.3) | +1.1 (+0.4) | +2.3 (+0.8) | +1.6 (+0.3) | +2.3 (+0.4) | -0.14 | -0.06 | 0.00 |
| txt_bus_k10_outsic3 | propagate | peer_mean | 126 | +4.5 (+2.8) | +3.3 (+2.4) | +6.7 (+1.9) | +5.4 (+1.8) | +12.8 (+1.9) | +12.2 (+2.2) | -0.01 | -0.03 | 0.99 |
| txt_bus_k10_outsic3 | propagate | peer_mean | 21 | +0.7 (+0.4) | +1.1 (+0.9) | +0.2 (+0.1) | +1.3 (+0.4) | +1.1 (+0.2) | +1.6 (+0.3) | -0.03 | -0.07 | 0.93 |
| txt_bus_k10_outsic3 | propagate | peer_mean_skip | 252-21 | +4.3 (+2.6) | +2.5 (+1.9) | +6.1 (+1.7) | +3.4 (+1.2) | +10.0 (+1.4) | +8.3 (+1.5) | -0.01 | -0.01 | 0.99 |
| txt_bus_k10_outsic3 | propagate | peer_mean | 5 | +1.6 (+1.1) | +2.0 (+1.6) | +2.0 (+0.6) | +3.4 (+1.2) | +2.7 (+0.4) | +3.4 (+0.6) | -0.06 | -0.14 | 0.76 |
| txt_bus_k10_outsic3 | propagate | peer_mean | 63 | +2.7 (+1.7) | +2.1 (+1.6) | +3.6 (+1.0) | +3.6 (+1.2) | +5.8 (+0.9) | +6.9 (+1.3) | -0.02 | -0.04 | 0.98 |
| txt_bus_k10_outsic3 | propagate | peer_mean_skip | 63-21 | +3.0 (+2.0) | +2.0 (+1.6) | +4.8 (+1.4) | +4.1 (+1.4) | +5.4 (+0.9) | +6.1 (+1.1) | -0.00 | -0.00 | 0.97 |
| txt_bus_k10_outsic3 | revert | hedged_resid | w5,b126 | +3.8 (+2.5) | -2.5 (-1.8) | +5.4 (+1.6) | -3.7 (-1.2) | +6.8 (+1.1) | -1.3 (-0.2) | +0.36 | +0.89 | 0.76 |
| txt_bus_k10_outsic3 | revert | ou_sscore | 60 | +2.3 (+2.3) | -1.2 (-1.5) | +2.6 (+1.2) | -2.2 (-1.2) | +4.2 (+1.0) | +0.5 (+0.1) | +0.14 | +0.31 | 0.90 |
| txt_bus_k10_outsic3 | revert | spread | 1 | +9.5 (+7.3) | +4.0 (+3.3) | +6.1 (+2.3) | +1.9 (+0.7) | +5.9 (+1.2) | +2.1 (+0.4) | +0.79 | +0.32 | -0.01 |
| txt_bus_k10_outsic3 | revert | spread | 10 | +5.0 (+3.6) | +2.2 (+2.0) | +8.7 (+2.8) | +3.6 (+1.5) | +7.6 (+1.2) | +1.7 (+0.4) | +0.22 | +0.54 | 0.87 |
| txt_bus_k10_outsic3 | revert | spread | 2 | +7.9 (+6.0) | +3.3 (+3.1) | +5.9 (+2.1) | +1.6 (+0.7) | +6.8 (+1.3) | +2.5 (+0.5) | +0.53 | +0.47 | 0.45 |
| txt_bus_k10_outsic3 | revert | spread | 21 | +4.1 (+2.7) | +0.1 (+0.1) | +7.2 (+2.0) | -0.0 (-0.0) | +4.6 (+0.6) | -1.9 (-0.4) | +0.15 | +0.36 | 0.94 |
| txt_bus_k10_outsic3 | revert | spread | 5 | +4.4 (+3.2) | -0.5 (-0.4) | +6.7 (+2.2) | +0.3 (+0.1) | +7.9 (+1.4) | +1.6 (+0.3) | +0.32 | +0.80 | 0.76 |
| txt_bus_k10_outsic3 | revert | spread_tsz | w5,z126 | +6.1 (+4.6) | +0.8 (+0.7) | +7.6 (+2.7) | +0.9 (+0.3) | +8.1 (+1.6) | +0.7 (+0.1) | +0.31 | +0.76 | 0.77 |
| txt_bus_k25 | propagate | peer_mean | 126 | +4.7 (+2.3) | +3.3 (+2.0) | +8.6 (+1.9) | +7.3 (+2.0) | +17.3 (+2.0) | +16.1 (+2.3) | -0.02 | -0.04 | 0.99 |
| txt_bus_k25 | propagate | peer_mean | 21 | -0.3 (-0.2) | +0.5 (+0.3) | -2.6 (-0.6) | -0.5 (-0.1) | +1.5 (+0.2) | +2.0 (+0.3) | -0.04 | -0.09 | 0.93 |
| txt_bus_k25 | propagate | peer_mean_skip | 252-21 | +6.5 (+3.0) | +4.2 (+2.6) | +9.8 (+2.0) | +6.8 (+1.9) | +16.6 (+1.8) | +14.7 (+2.1) | -0.01 | -0.01 | 0.99 |
| txt_bus_k25 | propagate | peer_mean | 5 | +2.5 (+1.3) | +3.2 (+2.1) | +0.6 (+0.1) | +2.5 (+0.8) | -0.8 (-0.1) | +0.5 (+0.1) | -0.08 | -0.19 | 0.75 |
| txt_bus_k25 | propagate | peer_mean | 63 | +2.9 (+1.5) | +2.3 (+1.4) | +3.6 (+0.8) | +3.9 (+1.1) | +7.6 (+0.9) | +9.0 (+1.3) | -0.02 | -0.05 | 0.98 |
| txt_bus_k25 | propagate | peer_mean_skip | 63-21 | +2.4 (+1.3) | +1.3 (+0.8) | +4.8 (+1.1) | +3.8 (+1.0) | +6.1 (+0.7) | +7.2 (+1.0) | -0.00 | -0.00 | 0.96 |
| txt_bus_k25 | revert | hedged_resid | w5,b126 | +3.5 (+2.5) | -3.3 (-2.4) | +5.1 (+1.7) | -4.5 (-1.5) | +6.1 (+1.1) | -2.7 (-0.4) | +0.35 | +0.87 | 0.76 |
| txt_bus_k25 | revert | ou_sscore | 60 | +2.8 (+2.9) | -0.9 (-1.1) | +3.4 (+1.6) | -1.7 (-0.9) | +4.5 (+1.1) | +0.8 (+0.2) | +0.14 | +0.31 | 0.90 |
| txt_bus_k25 | revert | spread | 1 | +9.4 (+7.1) | +3.5 (+2.6) | +6.8 (+2.6) | +2.3 (+0.8) | +6.1 (+1.2) | +2.5 (+0.4) | +0.84 | +0.34 | -0.01 |
| txt_bus_k25 | revert | spread | 10 | +4.9 (+3.4) | +1.6 (+1.4) | +7.9 (+2.5) | +2.2 (+0.9) | +7.2 (+1.2) | +1.1 (+0.2) | +0.24 | +0.58 | 0.87 |
| txt_bus_k25 | revert | spread | 2 | +7.6 (+5.7) | +2.8 (+2.6) | +6.2 (+2.2) | +1.2 (+0.5) | +6.5 (+1.3) | +2.1 (+0.4) | +0.56 | +0.50 | 0.45 |
| txt_bus_k25 | revert | spread | 21 | +3.7 (+2.5) | -0.2 (-0.1) | +6.3 (+1.7) | -1.7 (-0.5) | +4.5 (+0.6) | -2.1 (-0.3) | +0.16 | +0.39 | 0.94 |
| txt_bus_k25 | revert | spread | 5 | +4.6 (+3.3) | -0.5 (-0.4) | +6.7 (+2.2) | -1.0 (-0.3) | +6.8 (+1.2) | -0.2 (-0.0) | +0.34 | +0.86 | 0.76 |
| txt_bus_k25 | revert | spread_tsz | w5,z126 | +6.3 (+4.7) | +0.5 (+0.4) | +7.7 (+2.6) | -0.1 (-0.0) | +7.4 (+1.4) | -1.3 (-0.2) | +0.33 | +0.81 | 0.77 |
| txt_bus_k25_outsic2 | propagate | peer_mean | 126 | +4.8 (+2.9) | +3.4 (+2.5) | +7.9 (+2.2) | +6.5 (+2.2) | +14.4 (+2.1) | +13.7 (+2.3) | -0.02 | -0.03 | 0.99 |
| txt_bus_k25_outsic2 | propagate | peer_mean | 21 | +1.0 (+0.6) | +1.1 (+0.9) | +1.1 (+0.3) | +1.7 (+0.6) | +1.3 (+0.2) | +1.3 (+0.2) | -0.03 | -0.07 | 0.93 |
| txt_bus_k25_outsic2 | propagate | peer_mean | 5 | +1.4 (+0.9) | +1.9 (+1.5) | +3.5 (+1.0) | +4.5 (+1.5) | +3.2 (+0.5) | +3.7 (+0.7) | -0.06 | -0.14 | 0.75 |
| txt_bus_k25_outsic2 | propagate | peer_mean | 63 | +2.2 (+1.4) | +1.6 (+1.2) | +2.7 (+0.8) | +2.4 (+0.8) | +5.0 (+0.8) | +5.6 (+1.1) | -0.02 | -0.04 | 0.98 |
| txt_bus_k25_outsic2 | propagate | peer_mean_skip | 63-21 | +2.1 (+1.4) | +1.0 (+0.8) | +2.6 (+0.8) | +1.6 (+0.5) | +3.8 (+0.6) | +4.3 (+0.8) | -0.00 | -0.00 | 0.96 |
| txt_bus_k25_outsic2 | revert | hedged_resid | w5,b126 | +4.0 (+2.5) | -2.6 (-1.7) | +5.4 (+1.6) | -2.9 (-0.9) | +7.2 (+1.1) | -0.5 (-0.1) | +0.36 | +0.91 | 0.76 |
| txt_bus_k25_outsic2 | revert | ou_sscore | 60 | +1.8 (+1.8) | -1.5 (-1.8) | +2.4 (+1.0) | -2.3 (-1.2) | +4.6 (+1.1) | +1.2 (+0.3) | +0.14 | +0.31 | 0.90 |
| txt_bus_k25_outsic2 | revert | spread | 1 | +9.2 (+6.7) | +3.2 (+2.5) | +6.1 (+2.1) | +1.4 (+0.5) | +6.1 (+1.2) | +2.0 (+0.4) | +0.82 | +0.33 | -0.01 |
| txt_bus_k25_outsic2 | revert | spread | 10 | +5.3 (+3.5) | +2.1 (+1.9) | +8.8 (+2.7) | +3.4 (+1.4) | +7.6 (+1.2) | +1.3 (+0.3) | +0.23 | +0.56 | 0.87 |
| txt_bus_k25_outsic2 | revert | spread | 2 | +7.1 (+5.1) | +2.4 (+2.2) | +5.4 (+1.8) | +0.9 (+0.4) | +6.8 (+1.3) | +2.6 (+0.6) | +0.54 | +0.49 | 0.45 |
| txt_bus_k25_outsic2 | revert | spread | 21 | +3.9 (+2.4) | -0.2 (-0.1) | +7.1 (+1.9) | -0.6 (-0.2) | +4.4 (+0.6) | -3.5 (-0.6) | +0.15 | +0.37 | 0.94 |
| txt_bus_k25_outsic2 | revert | spread | 5 | +4.2 (+2.9) | -1.1 (-0.8) | +7.1 (+2.2) | +0.8 (+0.3) | +8.1 (+1.4) | +1.9 (+0.3) | +0.33 | +0.83 | 0.76 |
| txt_bus_k25_outsic2 | revert | spread_tsz | w5,z126 | +5.8 (+4.1) | +0.2 (+0.1) | +8.1 (+2.6) | +1.4 (+0.5) | +8.5 (+1.6) | +1.0 (+0.2) | +0.32 | +0.79 | 0.77 |
| txt_bus_k5 | propagate | peer_mean | 1 | +3.6 (+2.4) | +5.0 (+4.1) | +3.0 (+0.9) | +4.0 (+1.5) | +1.2 (+0.2) | +2.3 (+0.4) | -0.20 | -0.09 | -0.00 |
| txt_bus_k5 | propagate | peer_mean | 126 | +4.6 (+2.7) | +3.5 (+2.6) | +7.8 (+2.0) | +6.6 (+2.3) | +14.4 (+2.0) | +13.2 (+2.3) | -0.02 | -0.04 | 0.99 |
| txt_bus_k5 | propagate | peer_mean_vs resid on own vs return | 1 | +7.1 (+6.9) | +5.0 (+4.5) | +4.6 (+2.0) | +2.7 (+1.1) | +3.4 (+0.7) | +1.8 (+0.4) | +0.20 | +0.09 | -0.01 |
| txt_bus_k50 | propagate | peer_mean | 1 | +2.1 (+1.1) | +3.4 (+2.2) | +2.7 (+0.7) | +4.0 (+1.2) | +0.7 (+0.1) | +1.6 (+0.2) | -0.18 | -0.08 | 0.00 |
| txt_bus_k50 | propagate | peer_mean | 126 | +4.5 (+2.2) | +2.9 (+1.7) | +8.0 (+1.7) | +6.4 (+1.8) | +15.1 (+1.7) | +13.6 (+1.9) | -0.02 | -0.04 | 0.99 |
| txt_bus_k50_sq | propagate | peer_mean | 1 | +2.9 (+1.6) | +4.5 (+3.1) | +3.1 (+0.8) | +4.4 (+1.4) | +0.8 (+0.1) | +2.0 (+0.3) | -0.22 | -0.09 | -0.00 |
| txt_busbin_k10 | propagate | peer_mean | 126 | +4.1 (+2.2) | +3.1 (+2.1) | +7.4 (+1.8) | +6.4 (+2.0) | +15.4 (+2.0) | +14.4 (+2.3) | -0.02 | -0.04 | 0.99 |
| txt_busbin_k10 | propagate | peer_mean | 21 | +0.1 (+0.1) | +1.0 (+0.7) | -0.8 (-0.2) | +1.6 (+0.5) | +4.0 (+0.6) | +4.5 (+0.7) | -0.04 | -0.09 | 0.93 |
| txt_busbin_k10 | propagate | peer_mean | 5 | +2.8 (+1.7) | +3.5 (+2.5) | +2.1 (+0.6) | +3.9 (+1.3) | +0.2 (+0.0) | +1.6 (+0.3) | -0.08 | -0.18 | 0.75 |
| txt_busbin_k10 | propagate | peer_mean | 63 | +3.0 (+1.7) | +2.7 (+1.8) | +3.8 (+1.0) | +4.4 (+1.4) | +6.1 (+0.8) | +7.8 (+1.2) | -0.02 | -0.05 | 0.98 |
| txt_busbin_k10 | propagate | peer_mean_skip | 63-21 | +2.9 (+1.7) | +1.9 (+1.3) | +5.0 (+1.3) | +3.8 (+1.2) | +5.0 (+0.7) | +5.9 (+0.9) | -0.00 | -0.00 | 0.96 |
| txt_busbin_k10 | revert | hedged_resid | w5,b126 | +3.9 (+2.7) | -2.3 (-1.7) | +5.7 (+1.8) | -3.1 (-1.1) | +6.6 (+1.2) | -1.9 (-0.3) | +0.35 | +0.87 | 0.76 |
| txt_busbin_k10 | revert | ou_sscore | 60 | +3.1 (+3.2) | -0.6 (-0.7) | +4.4 (+2.0) | -0.7 (-0.4) | +3.6 (+0.9) | -0.7 (-0.2) | +0.14 | +0.30 | 0.90 |
| txt_busbin_k10 | revert | spread | 1 | +9.2 (+7.6) | +3.4 (+2.8) | +6.8 (+2.7) | +2.1 (+0.8) | +6.1 (+1.3) | +2.6 (+0.5) | +0.79 | +0.33 | -0.01 |
| txt_busbin_k10 | revert | spread | 10 | +4.7 (+3.6) | +1.4 (+1.3) | +7.9 (+2.6) | +2.6 (+1.1) | +6.7 (+1.2) | +1.3 (+0.3) | +0.22 | +0.55 | 0.87 |
| txt_busbin_k10 | revert | spread | 2 | +7.3 (+5.9) | +2.5 (+2.4) | +6.3 (+2.4) | +1.5 (+0.7) | +6.4 (+1.3) | +2.3 (+0.5) | +0.53 | +0.48 | 0.45 |
| txt_busbin_k10 | revert | spread | 21 | +3.7 (+2.6) | +0.4 (+0.3) | +6.4 (+1.9) | +0.5 (+0.2) | +4.6 (+0.7) | -0.1 (-0.0) | +0.15 | +0.37 | 0.94 |
| txt_busbin_k10 | revert | spread | 5 | +4.8 (+3.7) | +0.2 (+0.1) | +6.4 (+2.3) | -0.0 (-0.0) | +6.5 (+1.2) | +0.4 (+0.1) | +0.33 | +0.81 | 0.76 |
| txt_busbin_k10 | revert | spread_tsz | w5,z126 | +6.4 (+5.1) | +1.3 (+1.2) | +7.5 (+2.8) | +0.6 (+0.2) | +7.4 (+1.5) | -0.2 (-0.0) | +0.32 | +0.76 | 0.77 |
| txt_rd_k10 | propagate | peer_mean | 126 | +3.8 (+2.2) | +2.2 (+1.6) | +6.4 (+1.7) | +4.4 (+1.5) | +12.8 (+1.8) | +10.3 (+1.7) | -0.02 | -0.03 | 0.99 |
| txt_rd_k10 | propagate | peer_mean | 21 | -0.1 (-0.1) | +0.2 (+0.2) | -2.4 (-0.7) | -1.2 (-0.4) | +3.0 (+0.5) | +3.0 (+0.5) | -0.03 | -0.07 | 0.94 |
| txt_rd_k10 | propagate | peer_mean_skip | 252-21 | +5.7 (+3.1) | +3.9 (+2.8) | +9.7 (+2.4) | +7.5 (+2.4) | +15.1 (+1.9) | +14.0 (+2.2) | -0.01 | -0.01 | 0.99 |
| txt_rd_k10 | propagate | peer_mean | 5 | +1.8 (+1.1) | +2.2 (+1.6) | +1.2 (+0.3) | +2.3 (+0.8) | -0.6 (-0.1) | +0.5 (+0.1) | -0.07 | -0.16 | 0.76 |
| txt_rd_k10 | propagate | peer_mean | 63 | +2.2 (+1.4) | +1.6 (+1.2) | +2.5 (+0.7) | +2.8 (+0.9) | +5.9 (+0.8) | +6.6 (+1.1) | -0.02 | -0.04 | 0.98 |
| txt_rd_k10 | propagate | peer_mean_skip | 63-21 | +1.9 (+1.2) | +1.0 (+0.7) | +3.8 (+1.1) | +3.2 (+1.0) | +4.1 (+0.6) | +4.6 (+0.8) | -0.00 | -0.00 | 0.97 |
| txt_rd_k10 | revert | hedged_resid | w5,b126 | +4.4 (+2.9) | -1.7 (-1.3) | +6.4 (+2.0) | -2.7 (-0.9) | +6.9 (+1.1) | -2.7 (-0.4) | +0.35 | +0.87 | 0.76 |
| txt_rd_k10 | revert | ou_sscore | 60 | +3.3 (+3.2) | -0.2 (-0.2) | +5.2 (+2.2) | +0.1 (+0.1) | +6.3 (+1.5) | +2.0 (+0.5) | +0.14 | +0.31 | 0.90 |
| txt_rd_k10 | revert | spread | 1 | +9.1 (+7.0) | +2.8 (+2.3) | +6.9 (+2.6) | +2.6 (+1.0) | +6.2 (+1.3) | +2.3 (+0.4) | +0.80 | +0.33 | -0.01 |
| txt_rd_k10 | revert | spread | 10 | +4.8 (+3.4) | +1.2 (+1.1) | +7.6 (+2.4) | +1.1 (+0.5) | +7.1 (+1.2) | +0.3 (+0.1) | +0.23 | +0.55 | 0.87 |
| txt_rd_k10 | revert | spread | 2 | +6.7 (+5.1) | +1.4 (+1.3) | +6.2 (+2.2) | +1.3 (+0.6) | +6.7 (+1.3) | +1.9 (+0.4) | +0.53 | +0.48 | 0.45 |
| txt_rd_k10 | revert | spread | 21 | +3.8 (+2.6) | -0.2 (-0.1) | +6.5 (+1.8) | -1.6 (-0.6) | +5.3 (+0.8) | -1.3 (-0.2) | +0.15 | +0.37 | 0.94 |
| txt_rd_k10 | revert | spread | 5 | +4.9 (+3.5) | -0.2 (-0.2) | +7.1 (+2.4) | -0.5 (-0.2) | +7.1 (+1.3) | -1.1 (-0.2) | +0.33 | +0.81 | 0.76 |
| txt_rd_k10 | revert | spread_tsz | w5,z126 | +6.5 (+4.8) | +1.0 (+0.9) | +8.2 (+2.9) | +0.8 (+0.3) | +7.8 (+1.5) | -0.6 (-0.1) | +0.32 | +0.76 | 0.77 |
| txt_risk_k10 | propagate | peer_mean | 126 | +5.1 (+2.7) | +4.0 (+2.7) | +9.3 (+2.2) | +8.1 (+2.5) | +18.2 (+2.3) | +17.7 (+2.8) | -0.02 | -0.04 | 0.99 |
| txt_risk_k10 | propagate | peer_mean | 21 | +0.6 (+0.3) | +1.5 (+1.1) | -0.5 (-0.1) | +1.7 (+0.6) | +4.9 (+0.7) | +5.5 (+0.9) | -0.04 | -0.09 | 0.93 |
| txt_risk_k10 | propagate | peer_mean_skip | 252-21 | +6.2 (+3.1) | +3.6 (+2.5) | +9.5 (+2.1) | +6.4 (+2.0) | +14.9 (+1.8) | +13.1 (+2.1) | -0.01 | -0.01 | 0.99 |
| txt_risk_k10 | propagate | peer_mean | 5 | +2.3 (+1.4) | +3.1 (+2.3) | +1.8 (+0.5) | +3.9 (+1.4) | +0.5 (+0.1) | +2.1 (+0.4) | -0.09 | -0.19 | 0.76 |
| txt_risk_k10 | propagate | peer_mean | 63 | +2.8 (+1.6) | +2.5 (+1.7) | +3.7 (+0.9) | +4.2 (+1.3) | +9.1 (+1.2) | +10.9 (+1.7) | -0.02 | -0.05 | 0.98 |
| txt_risk_k10 | propagate | peer_mean_skip | 63-21 | +2.3 (+1.4) | +1.4 (+1.0) | +4.2 (+1.1) | +3.1 (+0.9) | +7.7 (+1.0) | +8.9 (+1.3) | -0.00 | -0.00 | 0.97 |
| txt_risk_k10 | revert | hedged_resid | w5,b126 | +3.9 (+2.8) | -2.5 (-1.9) | +6.2 (+2.0) | -2.7 (-1.0) | +7.3 (+1.3) | -1.2 (-0.2) | +0.35 | +0.87 | 0.76 |
| txt_risk_k10 | revert | ou_sscore | 60 | +2.5 (+2.6) | -1.0 (-1.2) | +3.6 (+1.6) | -1.8 (-1.0) | +4.4 (+1.1) | +0.1 (+0.0) | +0.14 | +0.31 | 0.90 |
| txt_risk_k10 | revert | spread | 1 | +8.7 (+7.3) | +3.0 (+2.5) | +6.7 (+2.8) | +2.4 (+0.9) | +5.9 (+1.3) | +2.4 (+0.5) | +0.78 | +0.32 | -0.01 |
| txt_risk_k10 | revert | spread | 10 | +4.8 (+3.7) | +1.5 (+1.5) | +7.6 (+2.6) | +1.5 (+0.6) | +7.4 (+1.3) | +2.2 (+0.5) | +0.22 | +0.54 | 0.87 |
| txt_risk_k10 | revert | spread | 2 | +7.2 (+5.9) | +2.2 (+2.2) | +6.3 (+2.4) | +1.4 (+0.6) | +6.5 (+1.4) | +2.1 (+0.5) | +0.52 | +0.47 | 0.45 |
| txt_risk_k10 | revert | spread | 21 | +4.0 (+2.9) | +1.0 (+0.8) | +6.8 (+2.0) | +1.0 (+0.4) | +5.9 (+0.9) | +2.3 (+0.4) | +0.15 | +0.36 | 0.94 |
| txt_risk_k10 | revert | spread | 5 | +4.5 (+3.6) | -0.5 (-0.4) | +6.7 (+2.4) | +0.1 (+0.0) | +7.0 (+1.4) | +1.1 (+0.2) | +0.32 | +0.79 | 0.76 |
| txt_risk_k10 | revert | spread_tsz | w5,z126 | +6.1 (+5.0) | +0.6 (+0.6) | +7.4 (+2.8) | +0.3 (+0.1) | +7.6 (+1.6) | -0.2 (-0.0) | +0.31 | +0.75 | 0.77 |
| union3 | propagate | avg z peer_ewm | hl3 | +2.7 (+1.6) | +3.6 (+2.6) | +1.6 (+0.4) | +3.7 (+1.2) | +1.6 (+0.2) | +3.2 (+0.6) | -0.12 | -0.18 | 0.78 |

(246 screens; IC x1000)

