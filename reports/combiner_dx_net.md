# Cost-aware alpha combiner

Window **is** (2012-01-03 to 2019-12-31), 70 alphas (run `dx_net`, alphas named explicitly): accruals, bab, cash_prof, dx_acquirer_stock_deal, dx_cfo_surprise_10q, dx_competition_centrality, dx_eightk_intensity, dx_factor_seasonality, dx_filing_day_copycat, dx_geo_segment_mom, dx_gov_distress_score, dx_hf_crowding_unwind, dx_insider_silence, dx_patent_grant_low_attn, dx_pt_rev_mom, dx_recall_cluster, dx_rf_change, dx_rumor_fade, dx_slot_momentum, dx_stake_switch_exit, dx_svr_ex_retail, dx_tax_surprise, dx_weekday_seasonality, gross_prof, ivol, ix_oddlot_lvl, ix_rkurt_e_21, ix_rkurt_f_21, mom_id_12m, mom_ind_12_1, rev_21d, rev_id_21d, rev_resid_5d, rev_volume_5d, rx_comp_any_mom_12_1, rx_comp_mut_mom_6m, rx_comp_sym_mom_12_1, rx_comp_sym_mom_12_1_xown, rx_event_comp_news, rx_event_comp_news_noeps, rx_event_eanews_newsbz25_252, rx_event_eanewsz_newsbz_63, rx_event_guide_combo3_63, rx_event_pt_sic_21, rx_event_rating_own13f_63, rx_fund_pmom126_k25, rx_fund_pmom12_1_fm, rx_fund_pmom12_1_fm_bar, rx_fund_pmom12_1_fm_xown, rx_fund_pmom12_1_k50, rx_fund_pmom12_1_k50_xown, rx_fund_rev2_k50, rx_fund_revmom_fm, rx_fund_revmom_fm_xown, rx_fund_revmom_k25, rx_fund_revmom_k25_xown, rx_own_press_hiturn_spread21, rx_own_press_peer21, rx_own_press_peer21_orth, rx_sim_pc_other126, rx_sim_rd_mom12_1, rx_sim_txt_mom_combo, rx_sim_txt_mom_combo_xown, rx_sim_txt_rev10_o3, rx_stat_coint, rx_stat_peer_mom, rx_stat_peer_mom_xown, rx_supply_part39_mom63, rx_supply_part_mom63, sue_rev. Method in `veyra/research/combine.py`.

Forecast: daily cross-sectional ridge regressions of the next `horizon` sessions' industry-relative return on all alpha z-scores, EWMA of the coefficients (half-life 252 sessions), walk-forward. Book: each close maximises forecast minus risk minus kappa x the cost model (half-spread + square-root impact at $100M) of trading from the drifted book, industry and beta/vol/size neutral by penalty, mean gross 1. Net Sharpe is under the cost model (the 5 bps column re-prices the same trades at 5 bps per side), both with 50 bps a year borrow.

Trials in this window, all counted: **10950**.

## Optimiser, every configuration

| horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover | holding days | gross | names | cost/yr | DSR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5 | 1.97 | **1.55** | 1.40 | 1.30 | 7.1% | 28 | 0.99 | 973 | 0.6% | 0.00 |
| 1 | 1 | 1.70 | **1.50** | 1.43 | 1.38 | 2.4% | 83 | 1.00 | 912 | 0.2% | 0.00 |
| 5 | 0.5 | 1.65 | **1.39** | 1.32 | 1.27 | 3.5% | 56 | 0.99 | 967 | 0.3% | 0.00 |
| 5 | 0.2 | 1.94 | **1.39** | 1.27 | 1.14 | 9.1% | 22 | 1.00 | 985 | 0.9% | 0.00 |
| 1 | 0.2 | 2.49 | **1.32** | 1.12 | 0.82 | 19.3% | 10 | 1.00 | 986 | 2.0% | 0.00 |
| 5 | 1 | 1.44 | **1.28** | 1.24 | 1.20 | 1.3% | 152 | 1.00 | 877 | 0.1% | 0.00 |
| 5 | 0.1 | 2.16 | **1.25** | 1.11 | 0.91 | 15.0% | 13 | 1.00 | 987 | 1.6% | 0.00 |
| 20 | 0.2 | 1.57 | **1.22** | 1.14 | 1.08 | 5.6% | 36 | 1.00 | 984 | 0.5% | 0.00 |
| 20 | 0.1 | 1.74 | **1.19** | 1.08 | 0.99 | 9.2% | 22 | 1.00 | 986 | 0.9% | 0.00 |
| 20 | 0.5 | 1.38 | **1.19** | 1.14 | 1.10 | 2.2% | 90 | 0.99 | 958 | 0.2% | 0.00 |
| 20 | 0.05 | 1.85 | **1.05** | 0.94 | 0.81 | 13.4% | 15 | 1.00 | 987 | 1.5% | 0.00 |
| 20 | 1 | 1.18 | **1.03** | 1.01 | 0.98 | 0.9% | 227 | 0.99 | 834 | 0.1% | 0.00 |
| 5 | 0.05 | 2.30 | **0.97** | 0.87 | 0.57 | 20.9% | 10 | 1.00 | 988 | 2.4% | 0.00 |
| 1 | 0.1 | 2.74 | **0.71** | 0.61 | 0.06 | 30.2% | 7 | 1.00 | 987 | 3.6% | 0.00 |
| 1 | 0.05 | 2.89 | **0.09** | 0.16 | -0.67 | 38.9% | 5 | 1.00 | 987 | 5.0% | 0.00 |

## Baselines (no cost awareness)

`combiner_ridge_h*`: the same forecast through the library pipeline (ranked, neutralised, best EWMA smoothing, gross 1). `combo_*_ew_all`: equal-weight average of the same alphas' scores.

| baseline | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |
|---|---|---|---|---|---|---|
| combiner_dx_net_ridge_h1 | 10 | 6.3% | 1.58 | 1.17 | 1.11 | 1.07 |
| combiner_dx_net_ridge_h5 | 5 | 7.1% | 1.46 | 1.01 | 0.93 | 0.91 |
| combiner_dx_net_ridge_h20 | 5 | 5.7% | 1.30 | 0.94 | 0.89 | 0.87 |
| combo_70_ew_all_dx_net | 5 | 7.5% | 2.53 | 2.00 | 1.90 | 1.90 |

## Best configuration: combiner_dx_net_opt_h1_k0.5

Annual gross return 4.0%, cost 0.6%, borrow 0.2%, volatility 2.0%, max drawdown -1.9%. Mean absolute net exposure: industries summed 0.004, beta 0.002, size 0.001 (z-score x capital).

| year | SR gross | SR net (model) |
|---|---|---|
| 2012 | 2.04 | 1.33 |
| 2013 | 2.49 | 1.92 |
| 2014 | 3.18 | 2.63 |
| 2015 | 2.44 | 2.16 |
| 2016 | 1.23 | 0.76 |
| 2017 | 1.85 | 1.42 |
| 2018 | 2.32 | 1.92 |
| 2019 | 0.39 | 0.04 |

## Learned alpha weights (horizon 1)

Mean over the window of the coefficient used each day: forecast daily return in bps per unit of z-score, and the share of days it was positive.

| alpha | bps per z | positive days |
|---|---|---|
| dx_rumor_fade | 0.85 | 100% |
| rx_stat_peer_mom | 0.62 | 95% |
| dx_weekday_seasonality | 0.60 | 100% |
| rx_sim_txt_rev10_o3 | 0.54 | 100% |
| dx_geo_segment_mom | 0.53 | 100% |
| rx_own_press_peer21_orth | 0.51 | 100% |
| rx_fund_revmom_k25_xown | 0.46 | 88% |
| dx_svr_ex_retail | 0.44 | 86% |
| cash_prof | 0.44 | 92% |
| ivol | 0.42 | 99% |
| rev_id_21d | 0.36 | 80% |
| rx_fund_pmom12_1_fm_bar | -0.32 | 9% |
| rx_stat_peer_mom_xown | -0.32 | 12% |
| rx_stat_coint | 0.32 | 98% |
| dx_stake_switch_exit | 0.31 | 96% |
| rx_fund_rev2_k50 | 0.31 | 90% |
| mom_id_12m | 0.28 | 82% |
| rx_sim_pc_other126 | 0.27 | 94% |
| rx_fund_pmom12_1_fm_xown | 0.25 | 81% |
| dx_recall_cluster | 0.24 | 82% |
| rx_sim_txt_mom_combo_xown | 0.22 | 84% |
| accruals | 0.21 | 94% |
| rx_event_guide_combo3_63 | 0.20 | 93% |
| rx_supply_part_mom63 | 0.18 | 83% |
| sue_rev | 0.18 | 82% |
| rx_event_eanews_newsbz25_252 | 0.18 | 64% |
| dx_rf_change | 0.18 | 85% |
| rx_event_pt_sic_21 | 0.17 | 96% |
| dx_competition_centrality | 0.17 | 86% |
| rx_fund_revmom_fm_xown | 0.17 | 91% |
| rx_fund_pmom126_k25 | -0.17 | 20% |
| rx_own_press_peer21 | 0.17 | 75% |
| rx_fund_pmom12_1_k50 | -0.17 | 30% |
| dx_insider_silence | 0.16 | 87% |
| rx_comp_sym_mom_12_1_xown | 0.16 | 85% |
| rx_sim_txt_mom_combo | 0.15 | 74% |
| ix_rkurt_f_21 | 0.15 | 83% |
| rev_21d | -0.15 | 41% |
| rx_event_eanewsz_newsbz_63 | 0.15 | 91% |
| dx_cfo_surprise_10q | 0.14 | 78% |
| rx_comp_any_mom_12_1 | 0.13 | 91% |
| dx_patent_grant_low_attn | 0.13 | 82% |
| rx_fund_revmom_k25 | 0.12 | 71% |
| rx_comp_mut_mom_6m | 0.11 | 75% |
| rev_volume_5d | 0.10 | 55% |
| gross_prof | -0.09 | 43% |
| rx_own_press_hiturn_spread21 | 0.09 | 72% |
| rx_event_rating_own13f_63 | 0.09 | 67% |
| dx_hf_crowding_unwind | 0.09 | 87% |
| dx_slot_momentum | 0.08 | 68% |
| rx_comp_sym_mom_12_1 | 0.08 | 74% |
| dx_filing_day_copycat | 0.07 | 86% |
| rev_resid_5d | -0.07 | 43% |
| dx_acquirer_stock_deal | 0.07 | 72% |
| rx_fund_pmom12_1_k50_xown | 0.07 | 61% |
| rx_fund_revmom_fm | 0.06 | 63% |
| dx_factor_seasonality | 0.05 | 65% |
| bab | -0.05 | 38% |
| ix_rkurt_e_21 | 0.05 | 70% |
| rx_fund_pmom12_1_fm | -0.05 | 40% |
| dx_pt_rev_mom | 0.04 | 59% |
| dx_tax_surprise | 0.04 | 70% |
| dx_gov_distress_score | 0.04 | 55% |
| mom_ind_12_1 | 0.04 | 65% |
| rx_supply_part39_mom63 | -0.03 | 38% |
| rx_event_comp_news_noeps | 0.03 | 63% |
| rx_event_comp_news | -0.02 | 43% |
| ix_oddlot_lvl | 0.01 | 61% |
| rx_sim_rd_mom12_1 | -0.01 | 58% |
| dx_eightk_intensity | -0.01 | 45% |
