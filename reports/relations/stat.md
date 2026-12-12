# Relationship alphas: price-learned ("stat") relationships

Area: graphs estimated from returns alone (B1, B2, B3, B4, B15, B16, plus cointegrated and distance pairs, clusters and the correlation-peer basket). Module: `src/veyra/research/alphas/rx/stat.py`; builders: `src/veyra/research/alphas/rx/_stat_build.py`. Every result below is in sample (2012-01-03 to 2019-12-31). Selection follows the owner's gross-first rule: alphas are ranked on gross Sharpe, with turnover shown next to it.

## Relationships built

All graphs are point in time. They are rebuilt every 21 sessions from the trailing window, using rows up to the rebuild session, and applied unchanged until the next rebuild. Both ends of every edge must be universe members.

| graph | how | names per day (IS) | density |
|---|---|---|---|
| `corr252_raw_k10` | top 10 peers by 252-day correlation of log returns (`relations.corr_graph`) | 984-986 | 10 edges per name, constant |
| `corr252_indrel_k10` | same on industry-relative returns (`ctx.rel_lr`) | 850 | 10 per name |
| `corr252_pcares_k10` | same on PCA residuals (below) | 905 | 10 per name |
| `corr252_raw_k{5,25,50}`, `_ew`, `_min0.6` | other k, equal weights, only edges with corr >= 0.6 | 986 | k per name |
| `corr252_raw_k10_{in,out}_sic2` | top 10 correlation peers inside / outside the own SIC2 | 982 / 986 | 10 per name |
| `corr504_raw_k10` | 504-day correlation window | 976 | 10 per name |
| PCA residuals (`pca_resid`) | every 21 sessions: top 15 PCs of the trailing 252-day correlation matrix; each day's cross-section of returns is regressed on the loadings (with an intercept), and the residual is kept | 905 | n/a |
| `leadlag252_{pcares,indrel}_{lag,asym}_k10` (B3) | follower i -> leaders j with the largest corr(r_i,t, r_j,t-1) (`lag`) or largest asymmetry corr(r_i,t, r_j,t-1) - corr(r_j,t, r_i,t-1) (`asym`), over all members | 852-906 | 10 per name |
| `leadlag{252,504}_pcares_lag_sic2_k{3,5,10}` (B3) | same, leaders restricted to the own SIC2 | 756-819 | k per name (fewer in small industries) |
| `sic2_leaders_dv30` / `_trades30` (B1/B2) | every name -> the top 30% of its SIC2 by 63-day dollar volume / trade count (SIC2 with >= 5 names) | 860 (followers: about 600) | about 0.3 x industry size |
| `hclust_avg_raw_{100,250}` | average-linkage hierarchical clusters on 1 - corr (252 days), 100 or 250 clusters; clusters of 3-150 names | 313 / 455 | 29 per clustered name |
| `coint_sic2_*` | Engle-Granger pairs within SIC2 on the 252-day log total-return index (pairs with return corr >= 0.5, both directions tried; `pairs.engle_granger`); each name keeps its best 3-10 pairs by ADF t | 292 (strict: ADF t <= -3.34, half-life 2-20) to 648 (loose) | 1-10 pairs per name |
| `distance252_{all,sic2}_k5` | Gatev distance pairs: 5 partners with the smallest SSD of the normalised 252-day cumulative return path | 982-986 | 5 per name |
| `lagbeta_{mkt,ind,corrpeer}` (B2/B15) | not a graph: a rolling 252-day regression of r_i,t on an aggregate at t-1, with the contemporaneous aggregate partialled out | 843-991 | n/a |
| `sic2_var21` (B16) | ridge VAR of non-overlapping 21-day SIC2 residual returns over 756 sessions | 895 | about 60 industries |

The PCA-residual and lead-lag graphs start from the earliest session with a full window. Coverage is flat over 2012-2019, because k-nearest graphs give every eligible name k peers. The coint graph varies with how many pairs pass the ADF filter (about 300-650 names per day on average).

## What worked, what did not, and why

**Worked (gross):**
- **Cointegrated pairs as a continuous score (`rx_stat_coint`).** Gross 1.28 unsmoothed at only 0.28 daily turnover. This beats the Phase 4 pairs strategy (backtest Sharpe -0.12, and its target weights screen at IC t <= 0.9). Using every cointegrated pair's z-score as a score, instead of a 2-sigma open/close rule on 100 pairs, gives much more breadth. The `ric` is small (the IC is mostly own 5/21-day reversal), but the P&L correlation with `pca_s` / `rev_resid_5d` is only 0.28 / 0.27 (gross h0). The P&L is anti-momentum (-0.53 with `hi52`), as is usual for slow reversion.
- **Within-industry lead-lag on PCA residuals (`rx_stat_ll_sic`, B3).** Each name's 5 same-SIC2 leaders are the names whose yesterday's residual best predicts its own today. Signal: the leaders' EWMA(2) return. Gross 1.11 (h0, turnover 0.76; flagged) or 0.76 at h2 (turnover 0.34). IC t 4.3, `ric1` t 2.3-3.0, and its P&L is uncorrelated with the library (max |corr| 0.16). The same lag graph over *all* names, or the asymmetric (`asym`) version, has no signal at all. The effect is local to industries.
- **Lag betas (`rx_stat_lagbeta_ind` / `_peer` / `_mkt`, B2/B15).** Slow-adjusting names catch up with yesterday's industry, peer-basket or market move. Industry: gross 1.43, peer: 0.99, market: 0.60, all at h0. These are pure 1-day signals with turnover 1.0-1.2 (**flagged**), and smoothing kills them (h5 gross 0.55). They are uncorrelated with everything in the library (|corr| <= 0.16).
- **Attention-gap reversal (`rx_stat_attn_rev1`, B2).** Own-minus-peer 1-day return times the gap in trade count: names traded more than their correlation peers revert toward them, less-traded names continue. `ric1` t 4.4, gross 0.96 h0, turnover 1.27 (**flagged**), library |corr| <= 0.10.
- **Peer spread on residual-correlation peers (`rx_stat_pcpeer_rev1`).** Gross 1.60 at h5 (turnover 0.54), against 0.63 for `rev_1d`, but its P&L is 0.88-0.89 correlated with `rev_1d` and 0.85 (net) with `rev_resid_5d`. It is a better-built 1-day reversal, not a new alpha. Keep it as a candidate replacement for `rev_1d` in the combiner, not as an addition.
- **Correlation-peer momentum (`rx_stat_peer_mom`, B4).** Net 0.54 and gross 0.79 at 4% turnover, but 0.90 correlated with `mom_12_1` (style R² 0.76): it is momentum. The version residualised on own 12-1 momentum (`rx_stat_peer_mom_xown`) keeps gross 0.69 (h2) with a library max of only 0.43 (`mom_ind_12_1`). That is the part that is new. Other areas' peer-momentum alphas (`rx_sim_txt_mom12_1`, `rx_fund_pmom12_1_*`) are 0.77-0.79 correlated with `rx_stat_peer_mom`. They are the same bet with a different graph.

**Did not work:**
- **Peer-spread reversion on correlation peers, clusters or industry-relative peers** (w = 1-21), hedged residuals (`hedged_residual`), z-scores, and OU s-scores on the peer-hedged residual: the IC is real (t 3-8) but `ric` ≈ 0 or negative. In a top-1000 universe, a name's correlation peers are its industry, so "own minus peers" is own residual reversal again. Conditioning on abnormal volume, strong edges (corr >= 0.6) or out-of-industry peers did not change this. The one exception is `pcpeer_ou` (OU on PCA-residual peers, half-life <= 10): it has `ric5` t 1.7 and gross 0.99 at h0, but is 0.65 correlated with `rev_resid_5d` (net).
- **Propagation through correlation peers at 1 day to 1 month** (peer 5d/21d returns, peer residual momentum over 63 days, shocks with |z| > 2 on 1.5x volume, "peers moved, own quiet"): every `ric` |t| < 1.3. The 12-month horizon (B4) is the only one where peers carry information.
- **B1, large-to-small within industry:** no signal among followers. Market-neutral follower-only screens have IC t <= 1.6 and `ric` <= 1.1. The beta-weighted version has t <= 1.3. (The first B1 screens, run with leaders included, were contaminated: under industry neutralisation, a leader's "leader mean excluding itself" is minus its own return.) Large caps do not lag large caps.
- **B3 on the full universe** (`lag`, `asym`, k = 10/30, windows 252/504): nothing (|ric| t <= 1.3).
- **B16 industry VAR:** `ric1` t 1.5 and nothing at 21 days. This is in line with the literature that disputes it.
- **Distance-method pairs:** IC ≈ 0 at 1-5 days and negative at 21 days (they are long-horizon spreads, which load on momentum: corr -0.18 to -0.39 with 12-1).
- **Loose cointegration** (ADF t <= -2.5, half-life <= 60, 10 pairs) is clearly worse than strict. More pairs add noise, not breadth.

## Pitfalls and caveats
- The fast alphas (lag betas, attention, lead-lag at h0) live on 1-day ICs of about 0.3-0.4%. Their gross Sharpe needs same-close execution. The library's "traded one session later" Sharpe would be the first robustness check.
- PCA residuals use 15 factors re-estimated monthly with loadings applied out of sample for up to 20 days. Results may depend on k.
- `relations.screen` with `neutral="industry"` silently turns any signal that is constant within an industry (B1 leader means, B16) into "own vs industry" noise. Such signals must be screened market-neutral, which the B1/B16 screens here do.
- The coint z-score uses `p.logp`, the total-return index, at rows <= t, and the formation uses rows <= f. Membership is `p.primary[f]` (formation-date members), as in Phase 4. No look-ahead was found.
- In the "evaluated alphas" table, the by-year gross Sharpe is at the halflife the evaluator picked on *net* (h = 20 for the fast signals), so it understates their h0 gross.

## Ideas not done
- Hermitian clustering of the full lead-lag graph (B3 as published). The flat graph had no signal, so the within-industry version looks more promising: try it with other industry definitions (TNIC, news) as the restriction.
- A lag-beta with intraday (open-to-close) returns and leader-specific lag betas (gamma_ij inside SIC2), rather than one industry mean.
- Smoothing or combining the 1-day alphas with slower ones (`ll_sic` + `coint`) to bring turnover below 0.6.
- B15 with real sector-ETF bars (the industry mean was used as a proxy).

## Top 3
1. **`rx_stat_coint`**: gross 1.28 (h0) at 0.28 turnover, net 0.02 (h5), max |library corr| 0.53 (`hi52`, anti); 0.27-0.28 with `rev_resid_5d` / `pca_s` (gross h0).
2. **`rx_stat_ll_sic`**: gross 1.11 (h0, turnover 0.76, flagged) or 0.76 (h2, turnover 0.34), net -0.75 (h20), max |library corr| 0.16.
3. **`rx_stat_lagbeta_ind`**: gross 1.43 (h0, turnover 1.22, flagged: pure 1-day), net -2.39, max |library corr| 0.10. Runner-up: `rx_stat_attn_rev1` (gross 0.96, uncorrelated, also 1-day).

## Fully evaluated alphas (sorted by best gross)

"best gross (h)" is the best gross Sharpe over the halflives 0/2/5/10/20, with its turnover. "net (h)" is the evaluator's headline (halflife chosen on net). The correlations are daily P&L correlations over the in-sample window, on net P&L at the chosen halflife and on unsmoothed gross P&L. Removed from the module as duplicates (registry rows kept): `rx_stat_peer_volmom` and `rx_stat_peer_mom_out` (0.97-0.98 with `rx_stat_peer_mom`), and `rx_stat_lagbeta_combo` (a blend that is weaker than `rx_stat_lagbeta_ind` alone).

| alpha | best gross (h) | turnover at that h | gross h0 | turnover h0 | net (h) | turnover at net h | style R2 | IC t (NW) | max lib corr, net P&L | max lib corr, gross h0 P&L | corr pca_s / rev_resid_5d / rev_ind_hedged_21d (net) | same (gross h0) | max corr, my alphas | max corr, other rx areas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `rx_stat_pcpeer_rev1` | 1.60 (5) | 0.54 | 1.28 | 1.34 | -0.56 (20) | 0.29 | 0.54 | 5.7 | +0.89 `rev_1d` | +0.88 `rev_1d` | +0.40 / +0.85 / -0.04 | +0.23 / +0.49 / -0.02 | +0.61 `rx_stat_pcpeer_ou` | +0.89 `rx_own_press_spread1` |
| `rx_stat_lagbeta_ind` | 1.43 (0) | 1.22 | 1.43 | 1.22 | -2.39 (20) | 0.26 | 0.03 | 3.9 | +0.10 `net_issuance` | -0.10 `rev_1d` | -0.01 / -0.01 / +0.07 | +0.04 / -0.02 / +0.02 | +0.63 `rx_stat_lagbeta_combo` | -0.09 `rx_fund_pmom12_1_macro` |
| `rx_stat_coint` | 1.28 (0) | 0.28 | 1.28 | 0.28 | 0.02 (5) | 0.04 | 0.29 | 3.5 | -0.53 `hi52` | -0.40 `hi52` | +0.21 / +0.45 / +0.01 | +0.28 / +0.27 / +0.07 | -0.45 `rx_stat_peer_mom_out` | +0.47 `rx_fund_valgap_np_in` |
| `rx_stat_ll_sic` | 1.11 (0) | 0.76 | 1.11 | 0.76 | -0.75 (20) | 0.12 | 0.03 | 4.3 | +0.16 `rev_volume_5d` | -0.11 `hi52` | +0.02 / +0.15 / -0.08 | +0.05 / +0.10 / -0.01 | +0.16 `rx_stat_pcpeer_rev1` | +0.15 `rx_own_press_spread1` |
| `rx_stat_lagbeta_combo` | 0.99 (0) | 1.22 | 0.99 | 1.22 | -2.30 (20) | 0.25 | 0.02 | 4.0 | +0.08 `rev_ind_hedged_21d` | -0.16 `rev_1d` | -0.02 / -0.05 / +0.08 | +0.03 / -0.04 / +0.05 | +0.83 `rx_stat_lagbeta_mkt` | +0.08 `rx_event_comp_news` |
| `rx_stat_lagbeta_peer` | 0.99 (0) | 1.24 | 0.99 | 1.24 | -2.69 (20) | 0.27 | 0.05 | 3.9 | +0.16 `mom_ind_1m` | -0.15 `rev_1d` | -0.04 / -0.11 / +0.13 | +0.00 / -0.03 / +0.08 | +0.50 `rx_stat_lagbeta_combo` | -0.14 `rx_own_press_spread1` |
| `rx_stat_pcpeer_ou` | 0.99 (0) | 0.45 | 0.99 | 0.45 | -0.06 (20) | 0.05 | 0.40 | 2.0 | -0.69 `hi52` | +0.48 `rev_21d` | +0.36 / +0.65 / +0.17 | +0.43 / +0.47 / +0.09 | +0.61 `rx_stat_pcpeer_rev1` | +0.61 `rx_fund_rev2_k50` |
| `rx_stat_attn_rev1` | 0.96 (0) | 1.27 | 0.96 | 1.27 | -3.22 (20) | 0.31 | 0.01 | 4.0 | +0.08 `bab` | -0.07 `pca_s_id` | -0.00 / +0.02 / -0.00 | -0.04 / -0.05 / +0.02 | +0.05 `rx_stat_peer_mom_xown` | +0.10 `rx_event_induced_tnic3` |
| `rx_stat_peer_mom` | 0.79 (0) | 0.11 | 0.79 | 0.11 | 0.54 (5) | 0.04 | 0.76 | 4.2 | +0.90 `mom_12_1` | +0.90 `mom_12_1` | -0.09 / -0.51 / +0.02 | +0.02 / +0.02 / -0.03 | +0.98 `rx_stat_peer_volmom` | +0.79 `rx_sim_txt_mom12_1` |
| `rx_stat_peer_mom_out` | 0.77 (0) | 0.11 | 0.77 | 0.11 | 0.50 (2) | 0.06 | 0.75 | 3.9 | +0.89 `mom_12_1` | +0.89 `mom_12_1` | -0.08 / -0.49 / +0.03 | +0.01 / +0.02 / -0.04 | +0.97 `rx_stat_peer_mom` | +0.77 `rx_fund_pmom12_1_fm_k25` |
| `rx_stat_peer_volmom` | 0.76 (2) | 0.05 | 0.75 | 0.11 | 0.51 (5) | 0.04 | 0.72 | 4.1 | +0.90 `mom_12_1` | +0.90 `mom_12_1` | -0.09 / -0.49 / +0.01 | +0.02 / +0.02 / -0.05 | +0.98 `rx_stat_peer_mom` | +0.78 `rx_fund_pmom12_1_fm_k25` |
| `rx_stat_peer_mom_xown` | 0.69 (2) | 0.06 | 0.62 | 0.11 | 0.27 (5) | 0.04 | 0.14 | 2.2 | +0.43 `mom_ind_12_1` | +0.43 `mom_ind_12_1` | -0.02 / -0.14 / +0.17 | -0.00 / -0.01 / +0.04 | +0.57 `rx_stat_peer_mom` | +0.43 `rx_sim_peer_mom_combo` |
| `rx_stat_lagbeta_mkt` | 0.60 (0) | 1.04 | 0.60 | 1.04 | -1.96 (20) | 0.24 | 0.02 | 3.2 | +0.12 `value_composite` | -0.12 `rev_1d` | -0.00 / +0.04 / +0.02 | +0.02 / -0.04 / +0.03 | +0.83 `rx_stat_lagbeta_combo` | -0.11 `rx_fund_revmom_fm` |

| alpha | net Sharpe by year 2012..2019 (best-net h) | gross Sharpe by year |
|---|---|---|
| `rx_stat_pcpeer_rev1` | +0.54 -0.33 -1.52 -0.79 +0.71 -1.03 -1.45 -0.50 | +2.21 +1.60 -0.09 +0.53 +2.34 +0.89 +0.11 +0.95 |
| `rx_stat_lagbeta_ind` | -2.84 -1.17 -4.11 -1.45 -1.73 -2.92 -1.24 -4.12 | -0.51 +1.05 -1.58 +1.12 -0.11 -0.51 +1.03 -2.20 |
| `rx_stat_coint` | +1.07 -0.30 -0.73 -1.15 +0.73 +0.09 -0.89 +0.54 | +1.64 +0.35 -0.02 -0.47 +1.30 +0.69 -0.33 +1.10 |
| `rx_stat_ll_sic` | -0.28 -1.32 -2.24 +0.35 -0.89 -1.97 -0.04 +0.02 | +1.06 +0.22 -0.75 +1.48 +0.26 -0.63 +1.34 +1.35 |
| `rx_stat_lagbeta_combo` | -3.36 +0.46 -2.85 -2.18 -2.55 -1.69 -3.24 -3.04 | -0.89 +2.13 -0.66 +0.27 -0.89 +0.09 -1.68 -1.13 |
| `rx_stat_lagbeta_peer` | -3.66 -2.34 -0.95 -3.51 -1.98 -2.67 -4.26 -2.35 | -0.60 +0.46 +1.31 -0.59 +0.14 +0.23 -1.84 -0.20 |
| `rx_stat_pcpeer_ou` | +1.48 +0.37 +0.01 -0.67 +0.75 -1.48 -1.06 -0.03 | +1.94 +1.02 +0.63 -0.13 +1.27 -0.91 -0.61 +0.45 |
| `rx_stat_attn_rev1` | -2.36 -2.72 -3.76 -2.06 -4.67 -4.17 -3.04 -2.99 | +0.41 +0.29 -0.93 +0.60 -2.23 -1.04 -0.58 -0.35 |
| `rx_stat_peer_mom` | +0.76 +0.87 +0.99 +1.68 -0.98 +0.12 +0.63 +0.34 | +1.05 +1.18 +1.29 +1.82 -0.78 +0.35 +0.83 +0.48 |
| `rx_stat_peer_mom_out` | +0.60 +0.35 +0.94 +1.75 -1.08 +0.46 +0.75 +0.24 | +0.97 +0.77 +1.38 +1.93 -0.83 +0.76 +1.00 +0.41 |
| `rx_stat_peer_volmom` | +0.61 +0.98 +0.62 +1.71 -1.09 +0.71 +0.61 +0.24 | +0.90 +1.29 +0.95 +1.87 -0.90 +0.95 +0.81 +0.38 |
| `rx_stat_peer_mom_xown` | +0.21 -0.23 +0.76 +1.29 -0.97 -1.26 +0.85 +1.37 | +0.68 +0.23 +1.26 +1.64 -0.61 -0.82 +1.28 +1.72 |
| `rx_stat_lagbeta_mkt` | -3.01 +0.86 -2.30 -2.10 -2.47 -1.39 -2.41 -2.50 | -1.11 +2.03 -0.80 +0.27 -1.02 -0.13 -1.52 -0.79 |

## Everything screened

`relations.screen`, in sample, industry-neutral unless the neutral column says otherwise. IC and `ric` are in % (rank IC × 100) with the overlap-corrected t in brackets. `ric` is the IC after regressing out own 1/5/21-day reversal, 12-1 momentum and industry 1/12-month momentum. All rows are also in `data/research/screens.parquet` (area = "stat").

| screen | graph | bet | expression | params | neutral | names/day | ic1 % (t) | ric1 % (t) | ic5 % (t) | ric5 % (t) | ic21 % (t) | ric21 % (t) | corr rev1 | corr rev5 | corr mom12_1 | rank autocorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| corr_raw_k10_spread1 | corr252_raw_k10 | revert | peer_spread | {'w': 1} | industry | 984 | +0.81 (+6.3) | +0.19 (+1.6) | +0.80 (+3.1) | +0.36 (+1.4) | +0.60 (+1.3) | +0.32 (+0.6) | +0.83 | +0.34 | -0.01 | -0.01 |
| corr_raw_k10_spread5 | corr252_raw_k10 | revert | peer_spread | {'w': 5} | industry | 985 | +0.53 (+4.0) | -0.05 (-0.4) | +0.85 (+3.0) | +0.08 (+0.3) | +0.70 (+1.3) | +0.13 (+0.3) | +0.34 | +0.85 | -0.01 | 0.76 |
| corr_raw_k10_spread21 | corr252_raw_k10 | revert | peer_spread | {'w': 21} | industry | 986 | +0.24 (+1.7) | -0.12 (-1.0) | +0.49 (+1.4) | -0.18 (-0.7) | +0.23 (+0.4) | -0.27 (-0.5) | +0.16 | +0.39 | -0.01 | 0.94 |
| corr_raw_k10_peermom5 | corr252_raw_k10 | propagate | peer_mean | {'w': 5} | industry | 986 | -0.14 (-0.6) | -0.02 (-0.1) | -0.26 (-0.5) | +0.06 (+0.2) | -0.41 (-0.4) | -0.03 (-0.1) | -0.13 | -0.31 | +0.02 | 0.75 |
| corr_raw_k10_peermom21 | corr252_raw_k10 | propagate | peer_mean | {'w': 21} | industry | 986 | -0.33 (-1.3) | -0.16 (-1.0) | -0.59 (-1.1) | -0.11 (-0.3) | -0.37 (-0.4) | -0.24 (-0.4) | -0.06 | -0.14 | +0.02 | 0.92 |
| corr_indrel_k10_spread1 | corr252_indrel_k10 | revert | peer_spread | {'w': 1} | industry | 850 | +0.91 (+7.8) | +0.19 (+1.4) | +0.72 (+3.1) | +0.18 (+0.6) | +0.51 (+1.2) | +0.22 (+0.4) | +0.81 | +0.32 | -0.01 | -0.01 |
| corr_indrel_k10_spread5 | corr252_indrel_k10 | revert | peer_spread | {'w': 5} | industry | 851 | +0.54 (+4.4) | -0.05 (-0.4) | +0.76 (+2.9) | +0.11 (+0.4) | +0.59 (+1.2) | +0.18 (+0.3) | +0.33 | +0.82 | -0.01 | 0.75 |
| corr_indrel_k10_spread21 | corr252_indrel_k10 | revert | peer_spread | {'w': 21} | industry | 851 | +0.27 (+2.1) | -0.05 (-0.4) | +0.54 (+1.7) | +0.13 (+0.4) | +0.40 (+0.7) | -0.13 (-0.2) | +0.16 | +0.38 | -0.01 | 0.93 |
| corr_indrel_k10_peermom5 | corr252_indrel_k10 | propagate | peer_mean | {'w': 5} | industry | 852 | -0.15 (-0.7) | -0.05 (-0.3) | -0.20 (-0.4) | +0.05 (+0.1) | -0.40 (-0.4) | +0.03 (+0.0) | -0.10 | -0.26 | +0.01 | 0.75 |
| corr_indrel_k10_peermom21 | corr252_indrel_k10 | propagate | peer_mean | {'w': 21} | industry | 852 | -0.42 (-1.7) | -0.20 (-1.2) | -0.63 (-1.2) | -0.07 (-0.2) | -0.58 (-0.6) | -0.08 (-0.1) | -0.04 | -0.11 | +0.00 | 0.93 |
| corr_indrel_k10_resspread1 | corr252_indrel_k10 | revert | peer_spread_resid | {'w': 1} | industry | 849 | +0.90 (+7.7) | +0.14 (+1.0) | +0.72 (+3.1) | +0.17 (+0.6) | +0.56 (+1.4) | +0.28 (+0.5) | +0.80 | +0.33 | -0.01 | -0.01 |
| corr_indrel_k10_resspread5 | corr252_indrel_k10 | revert | peer_spread_resid | {'w': 5} | industry | 850 | +0.52 (+4.3) | -0.13 (-1.0) | +0.77 (+2.9) | +0.09 (+0.3) | +0.68 (+1.4) | +0.32 (+0.5) | +0.33 | +0.81 | -0.01 | 0.76 |
| corr_indrel_k10_respeermom21 | corr252_indrel_k10 | propagate | peer_mean_resid | {'w': 21} | industry | 852 | -0.37 (-1.5) | -0.15 (-0.9) | -0.50 (-0.9) | +0.06 (+0.2) | -0.30 (-0.3) | +0.20 (+0.3) | -0.05 | -0.12 | +0.00 | 0.93 |
| corr_pcares_k10_spread1 | corr252_pcares_k10 | revert | peer_spread | {'w': 1} | industry | 905 | +0.86 (+6.0) | +0.23 (+2.5) | +0.74 (+2.5) | +0.22 (+1.1) | +0.54 (+1.0) | +0.18 (+0.4) | +0.84 | +0.34 | -0.01 | -0.01 |
| corr_pcares_k10_spread5 | corr252_pcares_k10 | revert | peer_spread | {'w': 5} | industry | 905 | +0.58 (+3.8) | -0.07 (-0.7) | +0.77 (+2.3) | -0.01 (-0.0) | +0.73 (+1.2) | +0.13 (+0.3) | +0.34 | +0.85 | -0.01 | 0.75 |
| corr_pcares_k10_spread21 | corr252_pcares_k10 | revert | peer_spread | {'w': 21} | industry | 906 | +0.39 (+2.4) | +0.02 (+0.2) | +0.68 (+1.8) | +0.06 (+0.3) | +0.26 (+0.4) | -0.29 (-0.7) | +0.16 | +0.39 | -0.02 | 0.93 |
| corr_pcares_k10_peermom5 | corr252_pcares_k10 | propagate | peer_mean | {'w': 5} | industry | 906 | -0.17 (-1.0) | -0.06 (-0.5) | -0.30 (-0.8) | -0.07 (-0.3) | -0.33 (-0.5) | +0.01 (+0.0) | -0.10 | -0.25 | +0.01 | 0.76 |
| corr_pcares_k10_peermom21 | corr252_pcares_k10 | propagate | peer_mean | {'w': 21} | industry | 906 | -0.22 (-1.2) | -0.04 (-0.3) | -0.52 (-1.3) | -0.06 (-0.2) | -0.46 (-0.6) | -0.17 (-0.4) | -0.04 | -0.11 | +0.00 | 0.93 |
| corr_pcares_k10_resspread1 | corr252_pcares_k10 | revert | peer_spread_resid | {'w': 1} | industry | 905 | +0.79 (+7.8) | +0.17 (+1.4) | +0.69 (+3.3) | +0.21 (+0.8) | +0.54 (+1.5) | +0.29 (+0.6) | +0.76 | +0.31 | -0.00 | -0.01 |
| corr_pcares_k10_resspread5 | corr252_pcares_k10 | revert | peer_spread_resid | {'w': 5} | industry | 905 | +0.45 (+4.2) | -0.15 (-1.2) | +0.72 (+3.1) | +0.07 (+0.3) | +0.67 (+1.5) | +0.28 (+0.5) | +0.32 | +0.77 | -0.00 | 0.76 |
| corr_pcares_k10_respeermom21 | corr252_pcares_k10 | propagate | peer_mean_resid | {'w': 21} | industry | 906 | -0.07 (-0.7) | +0.05 (+0.5) | -0.35 (-1.5) | -0.01 (-0.0) | -0.56 (-1.2) | -0.27 (-0.7) | -0.03 | -0.07 | -0.01 | 0.93 |
| corr_raw_k10_hedged_sum5 | corr252_raw_k10 | revert | hedged_resid_sum | {'w': 5, 'beta_win': 126} | industry | 960 | +0.34 (+2.7) | -0.28 (-2.1) | +0.68 (+2.5) | -0.10 (-0.3) | +0.62 (+1.2) | -0.05 (-0.1) | +0.34 | +0.84 | -0.01 | 0.76 |
| corr_raw_k10_hedged_sum21 | corr252_raw_k10 | revert | hedged_resid_sum | {'w': 21, 'beta_win': 126} | industry | 957 | +0.18 (+1.3) | -0.30 (-2.2) | +0.43 (+1.3) | -0.40 (-1.4) | +0.10 (+0.2) | -0.79 (-1.4) | +0.16 | +0.38 | -0.01 | 0.94 |
| corr_raw_k10_hedged_z5_63 | corr252_raw_k10 | revert | ts_zscore(sum5 hedged,63) | {} | industry | 948 | +0.47 (+4.1) | -0.19 (-1.7) | +0.69 (+2.8) | -0.18 (-0.7) | +0.61 (+1.4) | -0.14 (-0.3) | +0.33 | +0.77 | +0.08 | 0.77 |
| corr_raw_k10_ou60_hlNone | corr252_raw_k10 | revert | ou_sscore(hedged) | {'window': 60, 'max_hl': None} | industry | 896 | +0.20 (+2.3) | -0.14 (-1.8) | +0.18 (+0.9) | -0.25 (-1.4) | +0.03 (+0.1) | -0.33 (-0.9) | +0.14 | +0.30 | +0.07 | 0.90 |
| corr_raw_k10_ou60_hl10 | corr252_raw_k10 | revert | ou_sscore(hedged) | {'window': 60, 'max_hl': 10} | industry | 500 | +0.18 (+1.5) | -0.14 (-1.1) | +0.26 (+0.9) | -0.02 (-0.1) | -0.01 (-0.0) | -0.29 (-0.5) | +0.20 | +0.43 | +0.01 | 0.90 |
| corr_raw_k10_ou60_hl20 | corr252_raw_k10 | revert | ou_sscore(hedged) | {'window': 60, 'max_hl': 20} | industry | 724 | +0.17 (+1.4) | -0.17 (-1.6) | +0.23 (+0.8) | -0.22 (-0.9) | -0.03 (-0.1) | -0.51 (-1.0) | +0.19 | +0.41 | +0.02 | 0.92 |
| corr_raw_k10_ou120_hl30 | corr252_raw_k10 | revert | ou_sscore(hedged) | {'window': 120, 'max_hl': 30} | industry | 635 | -0.10 (-0.8) | -0.22 (-2.0) | -0.07 (-0.2) | -0.15 (-0.6) | -0.26 (-0.4) | -0.23 (-0.5) | +0.13 | +0.31 | -0.04 | 0.96 |
| corr_pcares_k10_ou60_hlNone | corr252_pcares_k10 | revert | ou_sscore(hedged pcares) | {'window': 60, 'max_hl': None} | industry | 827 | +0.25 (+2.9) | -0.02 (-0.3) | +0.31 (+1.5) | +0.04 (+0.2) | +0.25 (+0.7) | +0.07 (+0.2) | +0.14 | +0.29 | +0.07 | 0.90 |
| corr_pcares_k10_ou60_hl10 | corr252_pcares_k10 | revert | ou_sscore(hedged pcares) | {'window': 60, 'max_hl': 10} | industry | 462 | +0.27 (+2.3) | +0.06 (+0.4) | +0.68 (+2.5) | +0.49 (+1.7) | +0.71 (+1.3) | +0.63 (+1.1) | +0.20 | +0.42 | +0.01 | 0.90 |
| pcares_ou60 | none_pcares | revert | ou_sscore(pcares) | {'window': 60} | industry | 917 | +0.30 (+3.3) | +0.01 (+0.2) | +0.36 (+1.8) | -0.03 (-0.1) | +0.34 (+0.9) | +0.08 (+0.2) | +0.14 | +0.30 | +0.07 | 0.90 |
| coint_eg_hl40_k5 | coint_sic2_eg | revert | mean pair z | {'adf': -2.86, 'hl': [1, 40], 'max_pairs': 5} | industry | 434 | +0.19 (+1.5) | -0.08 (-0.7) | +0.56 (+1.9) | +0.15 (+0.6) | +0.31 (+0.5) | +0.05 (+0.1) | +0.14 | +0.30 | -0.06 | 0.95 |
| dist_all_k5 | distance252_all_k5 | revert | mean pair z | {'k': 5} | industry | 986 | +0.01 (+0.1) | -0.06 (-0.6) | +0.10 (+0.3) | -0.12 (-0.5) | -0.55 (-0.7) | -0.73 (-1.5) | +0.15 | +0.34 | -0.18 | 0.96 |
| dist_sic2_k5 | distance252_sic2_k5 | revert | mean pair z | {'k': 5} | industry | 982 | -0.29 (-1.4) | -0.09 (-0.8) | -0.31 (-0.6) | -0.16 (-0.6) | -0.79 (-0.8) | -0.67 (-1.3) | +0.12 | +0.27 | -0.39 | 0.98 |
| ll_pcares_lag_k10_res1 | leadlag252_pcares_lag_k10 | propagate | peer_mean(resid,1d) | {} | industry | 906 | +0.07 (+1.0) | +0.06 (+0.8) | +0.01 (+0.1) | +0.01 (+0.1) | -0.02 (-0.1) | -0.01 (-0.0) | -0.00 | -0.00 | +0.00 | -0.01 |
| ll_pcares_lag_k10_ewm2 | leadlag252_pcares_lag_k10 | propagate | peer_mean(ewm2 resid) | {} | industry | 906 | +0.00 (+0.0) | +0.03 (+0.3) | -0.20 (-1.2) | -0.08 (-0.5) | -0.21 (-0.6) | -0.09 (-0.3) | -0.01 | -0.02 | +0.00 | 0.68 |
| ll_pcares_lag_k10_res5 | leadlag252_pcares_lag_k10 | propagate | peer_mean(resid,5d) | {} | industry | 906 | -0.04 (-0.5) | -0.00 (-0.0) | -0.24 (-1.4) | -0.10 (-0.6) | -0.17 (-0.5) | -0.04 (-0.1) | -0.01 | -0.03 | +0.00 | 0.76 |
| ll_pcares_lag_k10_res1_wsum | leadlag252_pcares_lag_k10 | propagate | weighted sum(resid,1d) | {} | industry | 906 | +0.08 (+1.1) | +0.06 (+0.8) | +0.02 (+0.1) | +0.01 (+0.1) | -0.02 (-0.1) | -0.01 (-0.0) | -0.00 | -0.00 | +0.00 | -0.01 |
| ll_pcares_lag_k10_raw1 | leadlag252_pcares_lag_k10 | propagate | peer_mean(raw,1d) | {} | industry | 906 | +0.14 (+1.8) | +0.10 (+1.3) | +0.02 (+0.1) | +0.03 (+0.2) | -0.00 (-0.0) | +0.02 (+0.0) | -0.02 | -0.01 | +0.00 | -0.01 |
| ll_pcares_asym_k10_res1 | leadlag252_pcares_asym_k10 | propagate | peer_mean(resid,1d) | {} | industry | 906 | -0.03 (-0.4) | -0.03 (-0.4) | +0.03 (+0.2) | +0.03 (+0.2) | -0.08 (-0.2) | -0.05 (-0.2) | +0.00 | +0.01 | +0.00 | -0.01 |
| ll_pcares_asym_k10_ewm2 | leadlag252_pcares_asym_k10 | propagate | peer_mean(ewm2 resid) | {} | industry | 906 | +0.03 (+0.5) | +0.03 (+0.4) | +0.01 (+0.0) | -0.01 (-0.0) | -0.15 (-0.5) | -0.13 (-0.4) | -0.00 | +0.00 | +0.00 | 0.68 |
| ll_pcares_asym_k10_res5 | leadlag252_pcares_asym_k10 | propagate | peer_mean(resid,5d) | {} | industry | 906 | +0.04 (+0.6) | +0.05 (+0.7) | +0.01 (+0.1) | +0.02 (+0.1) | -0.11 (-0.3) | -0.09 (-0.3) | -0.00 | +0.00 | +0.00 | 0.76 |
| ll_indrel_lag_k10_res1 | leadlag252_indrel_lag_k10 | propagate | peer_mean(resid,1d) | {} | industry | 852 | +0.13 (+1.3) | +0.08 (+0.9) | +0.21 (+0.9) | +0.19 (+1.0) | -0.00 (-0.0) | +0.03 (+0.1) | -0.03 | -0.01 | +0.00 | -0.00 |
| ll_indrel_lag_k10_ewm2 | leadlag252_indrel_lag_k10 | propagate | peer_mean(ewm2 resid) | {} | industry | 852 | +0.03 (+0.3) | +0.03 (+0.3) | +0.04 (+0.2) | +0.11 (+0.6) | -0.12 (-0.2) | +0.04 (+0.1) | -0.03 | -0.04 | +0.00 | 0.68 |
| ll_indrel_lag_k10_res5 | leadlag252_indrel_lag_k10 | propagate | peer_mean(resid,5d) | {} | industry | 852 | -0.02 (-0.2) | -0.00 (-0.0) | -0.06 (-0.3) | +0.03 (+0.2) | -0.18 (-0.4) | -0.01 (-0.0) | -0.02 | -0.05 | +0.00 | 0.76 |
| ll_indrel_asym_k10_res1 | leadlag252_indrel_asym_k10 | propagate | peer_mean(resid,1d) | {} | industry | 852 | -0.04 (-0.4) | -0.07 (-0.9) | +0.05 (+0.2) | +0.02 (+0.1) | +0.07 (+0.2) | +0.06 (+0.2) | +0.00 | +0.01 | +0.00 | -0.00 |
| ll_indrel_asym_k10_ewm2 | leadlag252_indrel_asym_k10 | propagate | peer_mean(ewm2 resid) | {} | industry | 852 | -0.05 (-0.5) | -0.06 (-0.7) | +0.06 (+0.3) | +0.03 (+0.2) | +0.15 (+0.4) | +0.16 (+0.4) | -0.00 | +0.01 | +0.00 | 0.68 |
| ll_indrel_asym_k10_res5 | leadlag252_indrel_asym_k10 | propagate | peer_mean(resid,5d) | {} | industry | 852 | -0.03 (-0.3) | -0.04 (-0.5) | +0.02 (+0.1) | -0.00 (-0.0) | +0.15 (+0.4) | +0.15 (+0.4) | -0.00 | +0.00 | +0.00 | 0.76 |
| ll_pcares_lag_sic_k5_res1 | leadlag252_pcares_lag_sic2_k5 | propagate | peer_mean(resid,1d) | {} | industry | 814 | +0.26 (+3.4) | +0.14 (+1.8) | +0.26 (+1.4) | +0.15 (+0.8) | +0.22 (+0.6) | +0.16 (+0.5) | +0.08 | +0.03 | -0.00 | -0.01 |
| ll_pcares_lag_sic_k5_ewm2 | leadlag252_pcares_lag_sic2_k5 | propagate | peer_mean(ewm2) | {} | industry | 814 | +0.27 (+3.3) | +0.18 (+2.3) | +0.37 (+2.0) | +0.26 (+1.5) | +0.31 (+0.8) | +0.25 (+0.7) | +0.05 | +0.06 | -0.00 | 0.68 |
| ll_pcares_lag_k30_res1 | leadlag252_pcares_lag_k30 | propagate | peer_mean(resid,1d) | {} | industry | 906 | +0.07 (+1.0) | +0.02 (+0.3) | +0.04 (+0.3) | +0.02 (+0.1) | -0.03 (-0.1) | -0.02 (-0.1) | -0.00 | -0.00 | +0.00 | -0.01 |
| ll_pcares_lag_k30_ewm2 | leadlag252_pcares_lag_k30 | propagate | peer_mean(ewm2) | {} | industry | 906 | +0.03 (+0.4) | +0.03 (+0.4) | -0.16 (-0.9) | -0.06 (-0.3) | -0.25 (-0.7) | -0.16 (-0.5) | -0.01 | -0.03 | -0.00 | 0.68 |
| ll_pcares_lag504_k10_res1 | leadlag504_pcares_lag_k10 | propagate | peer_mean(resid,1d) | {} | industry | 848 | +0.01 (+0.1) | -0.01 (-0.1) | +0.11 (+0.6) | +0.09 (+0.6) | +0.02 (+0.1) | +0.01 (+0.0) | -0.00 | -0.00 | +0.00 | -0.01 |
| ll_pcares_lag504_k10_ewm2 | leadlag504_pcares_lag_k10 | propagate | peer_mean(ewm2) | {} | industry | 848 | +0.08 (+1.1) | +0.07 (+1.0) | +0.18 (+1.0) | +0.21 (+1.2) | -0.11 (-0.3) | -0.03 (-0.1) | -0.01 | -0.02 | +0.00 | 0.69 |
| b1_dvlead_indrel_1 | sic2_leaders_dv30 | propagate | leader mean indrel | {'w': 1} | industry | 860 | +0.42 (+3.2) | -0.18 (-1.6) | +0.43 (+1.6) | -0.15 (-0.7) | +0.21 (+0.4) | -0.19 (-0.4) | +0.31 | +0.13 | -0.00 | -0.01 |
| b1_dvlead_indrel_5 | sic2_leaders_dv30 | propagate | leader mean indrel | {'w': 5} | industry | 860 | +0.35 (+2.6) | -0.11 (-1.0) | +0.57 (+2.0) | -0.14 (-0.6) | +0.39 (+0.7) | -0.24 (-0.5) | +0.13 | +0.31 | -0.01 | 0.68 |
| b1_dvlead_indrel_21 | sic2_leaders_dv30 | propagate | leader mean indrel | {'w': 21} | industry | 860 | +0.12 (+0.9) | -0.15 (-1.4) | +0.25 (+0.8) | -0.27 (-1.1) | +0.17 (+0.3) | -0.15 (-0.3) | +0.06 | +0.14 | -0.01 | 0.88 |
| b1_dvlead_pcares_1 | sic2_leaders_dv30 | propagate | leader mean pcares | {'w': 1} | industry | 860 | +0.24 (+2.0) | -0.26 (-2.2) | +0.21 (+0.8) | -0.21 (-0.8) | +0.17 (+0.3) | -0.10 (-0.2) | +0.28 | +0.12 | -0.00 | -0.01 |
| b1_dvlead_pcares_5 | sic2_leaders_dv30 | propagate | leader mean pcares | {'w': 5} | industry | 860 | +0.29 (+2.5) | -0.11 (-1.0) | +0.39 (+1.5) | -0.06 (-0.2) | +0.43 (+0.8) | +0.01 (+0.0) | +0.11 | +0.28 | -0.00 | 0.66 |
| b1_dvlead_pcares_21 | sic2_leaders_dv30 | propagate | leader mean pcares | {'w': 21} | industry | 860 | +0.24 (+2.0) | -0.08 (-0.7) | +0.22 (+0.8) | -0.20 (-0.7) | +0.27 (+0.5) | -0.09 (-0.2) | +0.05 | +0.13 | -0.00 | 0.86 |
| b1_dvlead_mktres_1 | sic2_leaders_dv30 | propagate | leader mean mktres | {'w': 1} | industry | 860 | +0.32 (+2.8) | -0.26 (-2.3) | +0.17 (+0.7) | -0.32 (-1.3) | +0.04 (+0.1) | -0.28 (-0.6) | +0.31 | +0.13 | -0.00 | -0.01 |
| b1_dvlead_mktres_5 | sic2_leaders_dv30 | propagate | leader mean mktres | {'w': 5} | industry | 860 | +0.25 (+2.1) | -0.20 (-1.7) | +0.39 (+1.5) | -0.19 (-0.8) | +0.22 (+0.4) | -0.22 (-0.4) | +0.12 | +0.31 | -0.00 | 0.66 |
| b1_dvlead_mktres_21 | sic2_leaders_dv30 | propagate | leader mean mktres | {'w': 21} | industry | 860 | +0.20 (+1.6) | -0.15 (-1.3) | +0.03 (+0.1) | -0.40 (-1.6) | +0.06 (+0.1) | -0.28 (-0.5) | +0.06 | +0.13 | -0.00 | 0.86 |
| b1_dvlead_mktres_5_bad | sic2_leaders_dv30 | propagate | leader mean, bad news only | {'w': 5} | industry | 860 | +0.34 (+2.2) | -0.34 (-2.5) | +0.38 (+1.1) | -0.33 (-1.1) | +0.42 (+0.6) | -0.25 (-0.4) | +0.09 | +0.24 | -0.00 | 0.51 |
| b1_dvlead_mktres_5_good | sic2_leaders_dv30 | propagate | leader mean, good news only | {'w': 5} | industry | 860 | -0.03 (-0.2) | -0.31 (-2.3) | +0.22 (+0.7) | -0.29 (-0.9) | +0.07 (+0.1) | -0.26 (-0.5) | +0.10 | +0.25 | -0.00 | 0.52 |
| b2_trlead_mktres_1 | sic2_leaders_trades30 | propagate | leader mean mktres | {'w': 1} | industry | 860 | +0.54 (+4.5) | -0.23 (-2.0) | +0.38 (+1.4) | -0.31 (-1.3) | +0.22 (+0.4) | -0.26 (-0.6) | +0.33 | +0.14 | -0.01 | -0.01 |
| b2_trlead_mktres_5 | sic2_leaders_trades30 | propagate | leader mean mktres | {'w': 5} | industry | 860 | +0.26 (+2.1) | -0.14 (-1.3) | +0.17 (+0.7) | -0.42 (-1.7) | +0.00 (+0.0) | -0.55 (-1.1) | +0.13 | +0.34 | -0.01 | 0.65 |
| b2_corrpeer_gap_1 | corr252_raw_k10 | propagate | (peer-own)*max(gap,0) | {'w': 1} | industry | 984 | +0.41 (+4.2) | -0.20 (-2.5) | +0.48 (+2.4) | +0.06 (+0.3) | +0.46 (+1.2) | +0.18 (+0.5) | +0.54 | +0.22 | -0.00 | -0.00 |
| b2_corrpeer_gaplin_1 | corr252_raw_k10 | propagate | (peer-own)*gap | {'w': 1} | industry | 984 | -0.22 (-3.0) | -0.32 (-4.4) | -0.01 (-0.0) | -0.07 (-0.4) | +0.09 (+0.3) | +0.01 (+0.0) | +0.06 | +0.03 | +0.00 | -0.01 |
| b2_corrpeer_gap_5 | corr252_raw_k10 | propagate | (peer-own)*max(gap,0) | {'w': 5} | industry | 985 | +0.23 (+2.4) | -0.21 (-2.6) | +0.49 (+2.2) | +0.00 (+0.0) | +0.48 (+1.1) | +0.11 (+0.3) | +0.22 | +0.55 | -0.01 | 0.66 |
| b2_corrpeer_gaplin_5 | corr252_raw_k10 | propagate | (peer-own)*gap | {'w': 5} | industry | 985 | -0.17 (-2.3) | -0.23 (-3.1) | +0.04 (+0.2) | -0.03 (-0.2) | +0.05 (+0.2) | +0.00 (+0.0) | +0.03 | +0.06 | +0.00 | 0.72 |
| b2_lagbeta_mkt | lagbeta_mkt | propagate | gamma*agg_t | {'window': 252} | industry | 991 | +0.44 (+2.7) | +0.42 (+3.2) | -0.02 (-0.1) | +0.15 (+0.5) | -0.05 (-0.1) | +0.09 (+0.2) | -0.03 | -0.01 | -0.01 | -0.00 |
| b2_lagbeta_ind | lagbeta_ind | propagate | gamma*agg_t | {'window': 252} | industry | 843 | +0.37 (+3.3) | +0.32 (+3.4) | +0.10 (+0.4) | +0.12 (+0.6) | +0.03 (+0.1) | +0.04 (+0.1) | -0.03 | -0.01 | -0.00 | -0.01 |
| b2_lagbeta_corrpeer | lagbeta_corrpeer | propagate | gamma*agg_t | {'window': 252} | industry | 896 | +0.35 (+3.7) | +0.27 (+3.3) | +0.05 (+0.2) | +0.05 (+0.3) | +0.06 (+0.1) | +0.04 (+0.1) | -0.03 | -0.01 | -0.00 | -0.02 |
| b4_corrpeer_mom12_1 | corr252_raw_k10 | propagate | peer mean 12-1 | {} | industry | 986 | +1.03 (+3.3) | +0.46 (+2.6) | +1.52 (+2.2) | +0.72 (+1.9) | +1.85 (+1.4) | +1.14 (+1.4) | -0.01 | -0.01 | +0.54 | 0.99 |
| b4_pcapeer_mom12_1 | corr252_pcares_k10 | propagate | peer mean 12-1 | {} | industry | 906 | +0.79 (+3.4) | +0.34 (+2.7) | +1.14 (+2.2) | +0.61 (+2.3) | +1.44 (+1.4) | +0.94 (+1.7) | -0.01 | -0.01 | +0.48 | 0.99 |
| b4_pcapeer_resmom63 | corr252_pcares_k10 | propagate | peer mean pcares 63 | {} | industry | 906 | +0.05 (+0.4) | -0.01 (-0.1) | -0.05 (-0.2) | +0.07 (+0.3) | +0.25 (+0.4) | +0.46 (+1.0) | -0.02 | -0.04 | +0.11 | 0.97 |
| b16_indvar_l10 | sic2_var21 | propagate | ridge VAR 21d | {'lam': 10.0, 'window': 756} | market | 895 | +0.08 (+0.3) | +0.33 (+1.5) | +0.17 (+0.3) | +0.39 (+0.8) | -0.44 (-0.3) | -0.37 (-0.3) | +0.00 | +0.00 | +0.01 | 0.92 |
| b16_indvar_l100 | sic2_var21 | propagate | ridge VAR 21d | {'lam': 100.0, 'window': 756} | market | 895 | +0.07 (+0.3) | +0.35 (+1.5) | -0.02 (-0.0) | +0.40 (+0.8) | -0.64 (-0.5) | -0.21 (-0.2) | -0.00 | -0.00 | +0.00 | 0.92 |
| cl_raw100_spread5 | hclust_avg_raw_100 | revert | peer_spread | {'w': 5} | industry | 313 | +0.37 (+2.1) | +0.21 (+1.1) | +0.41 (+1.0) | +0.13 (+0.3) | +0.81 (+1.1) | -0.29 (-0.4) | +0.29 | +0.73 | -0.00 | 0.75 |
| cl_raw100_resspread5 | hclust_avg_raw_100 | revert | peer_spread pcares | {'w': 5} | industry | 313 | +0.26 (+1.6) | +0.06 (+0.3) | +0.25 (+0.7) | -0.14 (-0.3) | +0.60 (+0.9) | -0.50 (-0.6) | +0.28 | +0.69 | +0.00 | 0.75 |
| cl_raw100_peermom21 | hclust_avg_raw_100 | propagate | peer_mean | {'w': 21} | industry | 313 | +0.11 (+0.4) | +0.12 (+0.6) | -0.20 (-0.3) | -0.35 (-0.7) | -0.05 (-0.0) | -0.85 (-1.0) | -0.01 | -0.02 | +0.02 | 0.90 |
| cl_raw100_ou60 | hclust_avg_raw_100 | revert | ou_sscore(hedged) | {'window': 60} | industry | 166 | +0.13 (+0.7) | -0.17 (-0.8) | +0.00 (+0.0) | -0.61 (-1.4) | -0.03 (-0.0) | -0.89 (-1.0) | +0.12 | +0.25 | +0.06 | 0.89 |
| cl_raw250_spread5 | hclust_avg_raw_250 | revert | peer_spread | {'w': 5} | industry | 455 | +0.58 (+4.0) | +0.14 (+0.9) | +0.79 (+2.5) | +0.31 (+0.9) | +0.40 (+0.7) | -0.15 (-0.2) | +0.29 | +0.72 | -0.01 | 0.75 |
| cl_raw250_resspread5 | hclust_avg_raw_250 | revert | peer_spread pcares | {'w': 5} | industry | 455 | +0.44 (+3.5) | +0.01 (+0.1) | +0.68 (+2.4) | +0.22 (+0.6) | +0.32 (+0.6) | -0.23 (-0.3) | +0.28 | +0.69 | -0.00 | 0.76 |
| cl_raw250_peermom21 | hclust_avg_raw_250 | propagate | peer_mean | {'w': 21} | industry | 456 | -0.12 (-0.5) | -0.00 (-0.0) | -0.34 (-0.6) | -0.15 (-0.4) | -0.92 (-0.9) | -1.07 (-1.4) | -0.03 | -0.08 | +0.00 | 0.91 |
| cl_raw250_ou60 | hclust_avg_raw_250 | revert | ou_sscore(hedged) | {'window': 60} | industry | 282 | +0.01 (+0.1) | -0.20 (-1.5) | -0.26 (-0.9) | -0.39 (-1.3) | -0.31 (-0.5) | -0.40 (-0.7) | +0.13 | +0.27 | +0.06 | 0.89 |
| b4_corr_k5_mom12_1 | corr252_raw_k5 | propagate | peer mean 12-1 | {'k': 5} | industry | 986 | +0.98 (+3.3) | +0.40 (+2.5) | +1.35 (+2.1) | +0.55 (+1.5) | +1.62 (+1.3) | +0.85 (+1.2) | -0.01 | -0.01 | +0.52 | 0.99 |
| b4_corr_k25_mom12_1 | corr252_raw_k25 | propagate | peer mean 12-1 | {'k': 25} | industry | 986 | +1.02 (+3.0) | +0.39 (+2.0) | +1.46 (+2.0) | +0.62 (+1.4) | +1.60 (+1.1) | +0.77 (+0.9) | -0.01 | -0.01 | +0.54 | 0.99 |
| b4_corr_k10_ew_mom12_1 | corr252_raw_k10_ew | propagate | peer mean 12-1 equal weight | {} | industry | 986 | +1.02 (+3.3) | +0.46 (+2.6) | +1.51 (+2.2) | +0.73 (+1.9) | +1.85 (+1.4) | +1.15 (+1.4) | -0.01 | -0.01 | +0.53 | 0.99 |
| b4_corrout_k10_mom12_1 | corr252_raw_k10_out_sic2 | propagate | peer mean 12-1 | {} | industry | 986 | +0.96 (+3.2) | +0.37 (+2.2) | +1.38 (+2.1) | +0.56 (+1.5) | +1.44 (+1.1) | +0.73 (+1.0) | -0.01 | -0.01 | +0.51 | 0.99 |
| b4_corrin_k10_mom12_1 | corr252_raw_k10_in_sic2 | propagate | peer mean 12-1 | {} | industry | 982 | +0.67 (+2.8) | +0.25 (+1.7) | +0.94 (+1.8) | +0.35 (+1.1) | +1.21 (+1.2) | +0.60 (+0.9) | -0.01 | -0.01 | +0.26 | 0.99 |
| b4_corr_k10_mom12_1_xown | corr252_raw_k10 | propagate | peer mean 12-1 resid on own 12-1 | {} | industry | 986 | +0.24 (+1.6) | +0.35 (+2.1) | +0.49 (+1.5) | +0.55 (+1.5) | +0.86 (+1.2) | +0.93 (+1.2) | -0.00 | -0.00 | -0.18 | 0.99 |
| b4_corr_k10_mom_gap | corr252_raw_k10 | propagate | peer 12-1 minus own 12-1 | {} | industry | 986 | -0.85 (-4.0) | +0.09 (+0.8) | -0.96 (-2.0) | +0.25 (+0.9) | -0.86 (-1.0) | +0.59 (+1.0) | +0.01 | +0.01 | -0.85 | 0.99 |
| b4_corr_k10_mom126_21 | corr252_raw_k10 | propagate | peer mean mom 126-21 | {} | industry | 986 | +0.71 (+2.5) | +0.30 (+1.6) | +0.97 (+1.5) | +0.50 (+1.2) | +0.83 (+0.7) | +0.68 (+0.8) | -0.01 | -0.01 | +0.34 | 0.98 |
| b4_corr_k10_mom252_63 | corr252_raw_k10 | propagate | peer mean mom 252-63 | {} | industry | 986 | +0.94 (+3.1) | +0.48 (+2.6) | +1.37 (+2.0) | +0.75 (+1.9) | +1.31 (+1.0) | +0.82 (+1.0) | -0.01 | -0.01 | +0.50 | 0.99 |
| b4_corr_k10_volmom | corr252_raw_k10 | propagate | peer mean 12-1 / vol | {} | industry | 986 | +1.15 (+3.7) | +0.52 (+2.8) | +1.62 (+2.3) | +0.76 (+1.9) | +2.11 (+1.5) | +1.25 (+1.5) | -0.01 | -0.02 | +0.51 | 0.99 |
| b4_corr504_k10_mom12_1 | corr504_raw_k10 | propagate | peer mean 12-1 | {} | industry | 976 | +0.92 (+3.0) | +0.34 (+1.9) | +1.24 (+1.8) | +0.46 (+1.2) | +1.44 (+1.1) | +0.64 (+0.8) | -0.01 | -0.01 | +0.48 | 0.99 |
| ll_sic_k3_w252_ewm2 | leadlag252_pcares_lag_sic2_k3 | propagate | peer_mean(ewm2) | {} | industry | 814 | +0.26 (+3.3) | +0.19 (+2.4) | +0.31 (+1.8) | +0.24 (+1.4) | +0.19 (+0.5) | +0.16 (+0.5) | +0.04 | +0.05 | -0.00 | 0.68 |
| ll_sic_k10_w252_ewm2 | leadlag252_pcares_lag_sic2_k10 | propagate | peer_mean(ewm2) | {} | industry | 814 | +0.27 (+3.3) | +0.17 (+2.1) | +0.34 (+1.8) | +0.22 (+1.2) | +0.29 (+0.8) | +0.21 (+0.6) | +0.06 | +0.08 | -0.00 | 0.67 |
| ll_sic_k5_w504_ewm2 | leadlag504_pcares_lag_sic2_k5 | propagate | peer_mean(ewm2) | {} | industry | 756 | +0.31 (+3.9) | +0.22 (+2.8) | +0.34 (+1.9) | +0.23 (+1.3) | +0.12 (+0.3) | +0.05 (+0.1) | +0.05 | +0.06 | +0.00 | 0.68 |
| ll_sic_asym_k5_ewm2 | leadlag252_pcares_asym_sic2_k5 | propagate | peer_mean(ewm2) | {} | industry | 819 | +0.10 (+1.3) | +0.03 (+0.4) | +0.25 (+1.4) | +0.16 (+0.9) | +0.16 (+0.4) | +0.07 (+0.2) | +0.05 | +0.08 | -0.00 | 0.68 |
| ll_sic_k5_ewm5 | leadlag252_pcares_lag_sic2_k5 | propagate | peer_mean(ewm5) | {} | industry | 814 | +0.20 (+2.5) | +0.16 (+2.0) | +0.37 (+2.0) | +0.30 (+1.7) | +0.29 (+0.8) | +0.25 (+0.7) | +0.03 | +0.05 | -0.01 | 0.84 |
| ll_sic_k5_ewm2_raw | leadlag252_pcares_lag_sic2_k5 | propagate | peer_mean(ewm2 raw) | {} | industry | 814 | +0.30 (+3.8) | +0.23 (+3.0) | +0.41 (+2.3) | +0.30 (+1.7) | +0.26 (+0.7) | +0.18 (+0.5) | +0.05 | +0.07 | -0.00 | 0.67 |
| b1_follow_mktres_1_mkt | sic2_leaders_dv30 | propagate | leader mean, followers only | {'w': 1} | market | 598 | -0.42 (-1.6) | -0.19 (-0.9) | -0.44 (-0.8) | -0.15 (-0.3) | -0.20 (-0.2) | -0.02 (-0.0) | -0.24 | -0.10 | +0.01 | -0.00 |
| b1_follow_mktres_5_mkt | sic2_leaders_dv30 | propagate | leader mean, followers only | {'w': 5} | market | 598 | -0.18 (-0.7) | +0.02 (+0.1) | +0.22 (+0.4) | +0.45 (+1.1) | -0.09 (-0.1) | +0.13 (+0.1) | -0.10 | -0.24 | +0.01 | 0.74 |
| b1_follow_mktres_21_mkt | sic2_leaders_dv30 | propagate | leader mean, followers only | {'w': 21} | market | 598 | -0.10 (-0.4) | +0.08 (+0.4) | -0.13 (-0.2) | +0.17 (+0.4) | -0.32 (-0.3) | -0.23 (-0.3) | -0.05 | -0.11 | +0.02 | 0.92 |
| b1_follow_beta_1 | sic2_leaders_dv30 | propagate | beta x leader mean, followers only | {'w': 1} | industry | 576 | -0.17 (-0.9) | -0.11 (-0.7) | -0.03 (-0.1) | -0.01 (-0.0) | -0.27 (-0.4) | -0.20 (-0.3) | -0.11 | -0.05 | +0.01 | 0.01 |
| b1_follow_beta_5 | sic2_leaders_dv30 | propagate | beta x leader mean, followers only | {'w': 5} | industry | 576 | -0.09 (-0.5) | -0.07 (-0.4) | -0.45 (-1.1) | -0.41 (-1.3) | -0.55 (-0.7) | -0.36 (-0.6) | -0.05 | -0.12 | +0.00 | 0.72 |
| cp_resspread5_lowvol | corr252_pcares_k10 | revert | resid spread5 | abn vol<0 | {'w': 5} | industry | 537 | +0.37 (+3.1) | -0.10 (-0.7) | +0.48 (+1.8) | +0.07 (+0.2) | +0.53 (+1.1) | +0.39 (+0.6) | +0.31 | +0.69 | -0.01 | 0.73 |
| cp_resspread5_highvol | corr252_pcares_k10 | revert | resid spread5 | abn vol>0 | {'w': 5} | industry | 368 | +0.53 (+3.5) | -0.27 (-1.7) | +0.70 (+2.0) | -0.39 (-1.1) | +0.61 (+0.9) | -0.22 (-0.3) | +0.30 | +0.80 | +0.02 | 0.79 |
| cp_peermom5_ownquiet | corr252_pcares_k10 | propagate | peer resid 5d | own quiet | {'w': 5} | industry | 409 | +0.06 (+0.5) | +0.06 (+0.5) | -0.01 (-0.0) | +0.05 (+0.2) | +0.17 (+0.3) | +0.23 (+0.4) | +0.00 | -0.02 | +0.00 | 0.72 |
| cp_shockprop1 | corr252_pcares_k10 | propagate | sum of peer shocks | {'w': 1, 'z': 2, 'rv': 1.5} | industry | 906 | +0.07 (+0.5) | +0.14 (+1.1) | +0.08 (+0.3) | +0.29 (+1.0) | -0.12 (-0.2) | +0.04 (+0.1) | -0.06 | -0.03 | -0.00 | 0.01 |
| cp_shockprop5 | corr252_pcares_k10 | propagate | sum of peer shocks | {'w': 5, 'z': 2, 'rv': 1.5} | industry | 906 | -0.10 (-1.1) | -0.07 (-0.8) | -0.17 (-0.8) | +0.00 (+0.0) | -0.08 (-0.2) | +0.06 (+0.1) | -0.03 | -0.08 | -0.01 | 0.75 |
| cp_ou60_hl5 | corr252_pcares_k10 | revert | ou_sscore(hedged pcares) | {'window': 60, 'max_hl': 5} | industry | 200 | +0.36 (+2.3) | +0.04 (+0.3) | +0.91 (+2.6) | +0.54 (+1.4) | +1.31 (+1.9) | +0.88 (+1.1) | +0.22 | +0.43 | +0.01 | 0.86 |
| coint_strict | coint_sic2_strict | revert | mean pair z | {'adf': -3.34, 'hl': [2.0, 20.0], 'min_corr': 0.5, 'max_pairs': 3} | industry | 292 | +0.44 (+3.3) | +0.04 (+0.3) | +0.87 (+2.8) | +0.22 (+0.7) | +0.86 (+1.4) | +0.17 (+0.3) | +0.13 | +0.29 | -0.04 | 0.94 |
| coint_loose | coint_sic2_loose | revert | mean pair z | {'adf': -2.5, 'hl': [1.0, 60.0], 'min_corr': 0.4, 'max_pairs': 10} | industry | 648 | +0.16 (+1.2) | -0.10 (-1.0) | +0.29 (+0.9) | -0.05 (-0.2) | -0.15 (-0.2) | -0.38 (-0.8) | +0.14 | +0.32 | -0.09 | 0.95 |
| pairs_phase4_baseline | coint_sic2_phase4 | revert | Phase 4 pairs target weights (open pairs only) | {'z_open': 2.0} | industry | 50 | +0.19 (+0.6) | +0.12 (+0.3) | +0.66 (+0.9) | +0.23 (+0.3) | +0.32 (+0.2) | -0.26 (-0.2) | +0.06 | +0.23 | -0.01 | 0.99 |
