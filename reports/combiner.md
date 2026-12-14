# Cost-aware alpha combiner

Window **is** (2012-01-03 to 2019-12-31), 156 alphas (every registered alpha except the momentum near-copies): abn_trades, accruals, asset_growth, bab, cash_prof, clv_5d, div_month, droa, ea_return, ebit_ev, gross_prof, ivol, ix_oddlot_lvl, ix_ofi_1, ix_ofi_1530_1, ix_ofi_last30_5, ix_pre_vol_shock5, ix_range_shock_e, ix_range_shock_f, ix_retail_oib_1, ix_retail_oib_1530_1, ix_retail_oib_1530_20, ix_retail_oib_1530_5, ix_retail_oib_20, ix_retail_oib_5, ix_rev_last30, ix_rev_last30_5, ix_rev_on_1, ix_rev_pre_cut, ix_rkurt_e_21, ix_rkurt_f_21, ix_rskew_e_21, ix_rskew_f_21, ix_rv_e_21, ix_trf_chg1, ix_trf_chg1_1530, ix_tsize_chg, ix_vs_pre_cut_shock, ix_vwap_slip_1530, ix_vwap_slip_last30, ix_vwap_slip_reg, ix_vwap_slip_tr, max5, mom_id_12m, mom_ind_12_1, mom_ind_1m, net_issuance, pca_s, pca_s_fast, pca_s_id, pca_s_vwap, rev_1d, rev_21d, rev_5d, rev_close_vwap, rev_id_21d, rev_id_5d, rev_ind_hedged_21d, rev_on_5d, rev_resid_5d, rev_volume_5d, rev_vwap_5d, roe, rx_comp_any_leadlag_1d, rx_comp_any_mom_12_1, rx_comp_bad_leadlag_1d, rx_comp_leadlag_1d, rx_comp_mut_mom_6m, rx_comp_spread_1d, rx_comp_sym_mom_12_1, rx_comp_sym_mom_12_1_xown, rx_comp_xsic_leadlag_1d, rx_event_comp_news, rx_event_comp_news_noeps, rx_event_ea_own13f_pre, rx_event_eanews_newsbz25_252, rx_event_eanews_tnic3_42, rx_event_eanewsz_newsbz_63, rx_event_eps_tnic3k25_42, rx_event_guide_combo3_63, rx_event_pt_sic_21, rx_event_rating_own13f_63, rx_event_shock_newsbz_1, rx_event_shock_own13f_5, rx_event_shock_tnic3_gap1, rx_fund_pmom126_k25, rx_fund_pmom12_1_fm, rx_fund_pmom12_1_fm_bar, rx_fund_pmom12_1_fm_xown, rx_fund_pmom12_1_k50, rx_fund_pmom12_1_k50_xown, rx_fund_rev1_ops, rx_fund_rev1_ops_xown, rx_fund_rev1_style, rx_fund_rev2_k25_xown, rx_fund_rev2_k50, rx_fund_revmom_fm, rx_fund_revmom_fm_xown, rx_fund_revmom_k25, rx_fund_revmom_k25_xown, rx_news_peer1, rx_news_peer1_big, rx_news_peerrev21, rx_news_peerrev21_skip1, rx_news_rev1, rx_news_rev1_attn, rx_news_rev1_ewm2, rx_news_rev1_nonews, rx_news_rev1_peerrev, rx_news_rev1_pmi, rx_news_rev1_tnic, rx_news_rev1_xsic, rx_own_press_hiturn_spread21, rx_own_press_peer1, rx_own_press_peer1_orth, rx_own_press_peer21, rx_own_press_peer21_orth, rx_own_press_rel_peer1, rx_sim_pc_other126, rx_sim_rd_mom12_1, rx_sim_txt_leadlag_xown, rx_sim_txt_mom_combo, rx_sim_txt_mom_combo_xown, rx_sim_txt_rev10_o3, rx_sim_txt_rev1_vs, rx_stat_attn_rev1, rx_stat_coint, rx_stat_lagbeta_ind, rx_stat_lagbeta_mkt, rx_stat_lagbeta_peer, rx_stat_ll_sic, rx_stat_pcpeer_ou, rx_stat_pcpeer_rev1, rx_stat_peer_mom, rx_stat_peer_mom_xown, rx_supply_cocust_sprev1, rx_supply_comptext_sprev1, rx_supply_cust_1d, rx_supply_cust_sprev1, rx_supply_custx_1d, rx_supply_part39_mom63, rx_supply_part_1d, rx_supply_part_ewm10, rx_supply_part_mom63, rx_supply_prop1d_combo, rx_supply_sib_1d, rx_supply_sib_sprev1, rx_supply_supp_ewm10, rx_supply_tp_1d, seasonality, strev_turnover, sue, sue_rev, tug_12m, tug_21d, value_composite. Method in `veyra/research/combine.py`.

Forecast: daily cross-sectional ridge regressions of the next `horizon` sessions' industry-relative return on all alpha z-scores, EWMA of the coefficients (half-life 252 sessions), walk-forward. Book: each close maximises forecast minus risk minus kappa x the cost model (half-spread + square-root impact at $100M) of trading from the drifted book, industry and beta/vol/size neutral by penalty, mean gross 1. Net Sharpe is under the cost model (the 5 bps column re-prices the same trades at 5 bps per side), both with 50 bps a year borrow.

Trials in this window, all counted: **2375**.

## Optimiser, every configuration

| horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover | holding days | gross | names | cost/yr | DSR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.78 | **1.77** | 1.41 | 0.75 | 15.8% | 13 | 1.00 | 976 | 1.4% | 0.00 |
| 5 | 0.2 | 2.99 | **1.55** | 1.32 | 0.66 | 22.0% | 9 | 1.00 | 987 | 2.4% | 0.00 |
| 5 | 0.5 | 1.99 | **1.50** | 1.33 | 1.08 | 7.9% | 25 | 0.99 | 979 | 0.7% | 0.00 |
| 1 | 0.5 | 4.22 | **1.29** | 1.00 | -0.79 | 37.2% | 5 | 0.98 | 986 | 4.2% | 0.00 |
| 20 | 0.2 | 1.83 | **1.26** | 1.12 | 0.96 | 9.3% | 21 | 1.00 | 986 | 0.9% | 0.00 |
| 5 | 1 | 1.46 | **1.24** | 1.16 | 1.05 | 2.6% | 76 | 0.99 | 930 | 0.2% | 0.00 |
| 20 | 0.1 | 2.14 | **1.13** | 0.97 | 0.71 | 16.3% | 12 | 1.00 | 987 | 1.7% | 0.00 |
| 20 | 0.5 | 1.33 | **1.08** | 1.00 | 0.93 | 3.3% | 61 | 0.99 | 968 | 0.3% | 0.00 |
| 20 | 1 | 1.15 | **0.97** | 0.94 | 0.89 | 1.2% | 170 | 0.99 | 873 | 0.1% | 0.00 |
| 5 | 0.1 | 3.50 | **0.94** | 0.87 | -0.24 | 35.0% | 6 | 1.00 | 987 | 4.3% | 0.00 |
| 20 | 0.05 | 2.34 | **0.80** | 0.68 | 0.29 | 23.6% | 8 | 1.00 | 987 | 2.8% | 0.00 |
| 5 | 0.05 | 3.78 | **0.16** | 0.34 | -1.20 | 45.7% | 4 | 1.00 | 987 | 6.1% | 0.00 |
| 1 | 0.2 | 5.57 | **-1.20** | -0.47 | -4.44 | 68.7% | 3 | 0.99 | 987 | 9.7% | 0.00 |
| 1 | 0.1 | 6.00 | **-3.14** | -1.52 | -6.76 | 84.9% | 2 | 1.00 | 987 | 13.1% | 0.00 |
| 1 | 0.05 | 6.16 | **-4.45** | -2.23 | -8.22 | 94.2% | 2 | 1.00 | 987 | 15.1% | 0.00 |

## Baselines (no cost awareness)

`combiner_ridge_h*`: the same forecast through the library pipeline (ranked, neutralised, best EWMA smoothing, gross 1). `combo_*_ew_all`: equal-weight average of the same alphas' scores.

| baseline | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |
|---|---|---|---|---|---|---|
| combiner_ridge_h1 | 5 | 18.5% | 2.13 | 0.99 | 0.66 | 0.31 |
| combiner_ridge_h5 | 5 | 10.0% | 1.63 | 1.02 | 0.89 | 0.75 |
| combiner_ridge_h20 | 5 | 6.9% | 1.32 | 0.89 | 0.82 | 0.76 |
| combo_156_ew_all | 10 | 12.1% | 3.03 | 2.02 | 1.77 | 1.67 |

## Best configuration: combiner_opt_h1_k1

Annual gross return 4.5%, cost 1.4%, borrow 0.2%, volatility 1.6%, max drawdown -1.5%. Mean absolute net exposure: industries summed 0.006, beta 0.003, size 0.002 (z-score x capital).

| year | SR gross | SR net (model) |
|---|---|---|
| 2012 | 4.54 | 2.43 |
| 2013 | 5.21 | 3.14 |
| 2014 | 3.57 | 2.01 |
| 2015 | 3.02 | 2.38 |
| 2016 | 1.48 | 0.72 |
| 2017 | 2.34 | 1.64 |
| 2018 | 2.23 | 1.83 |
| 2019 | 0.29 | -0.14 |

## Learned alpha weights (horizon 1)

Mean over the window of the coefficient used each day: forecast daily return in bps per unit of z-score, and the share of days it was positive.

| alpha | bps per z | positive days |
|---|---|---|
| ix_vwap_slip_last30 | 1.40 | 100% |
| rx_stat_peer_mom | 0.69 | 96% |
| seasonality | 0.65 | 100% |
| rx_stat_attn_rev1 | 0.63 | 100% |
| ix_range_shock_f | 0.61 | 100% |
| rx_supply_comptext_sprev1 | 0.58 | 100% |
| rx_own_press_rel_peer1 | 0.51 | 100% |
| rx_sim_txt_rev10_o3 | 0.51 | 100% |
| rx_own_press_peer21_orth | 0.51 | 100% |
| ea_return | 0.48 | 100% |
| rx_sim_txt_leadlag_xown | 0.46 | 96% |
| cash_prof | 0.46 | 97% |
| ix_retail_oib_1 | 0.44 | 100% |
| rx_news_rev1_nonews | 0.43 | 96% |
| clv_5d | 0.43 | 85% |
| value_composite | 0.43 | 86% |
| rx_event_shock_tnic3_gap1 | 0.42 | 100% |
| rx_news_rev1_pmi | 0.42 | 99% |
| sue_rev | 0.39 | 98% |
| ix_vwap_slip_1530 | -0.38 | 10% |
| rx_stat_peer_mom_xown | -0.38 | 12% |
| ix_range_shock_e | 0.38 | 79% |
| rx_comp_any_leadlag_1d | 0.38 | 98% |
| ix_rev_last30_5 | 0.36 | 100% |
| ix_rev_pre_cut | 0.36 | 95% |
| rx_fund_revmom_k25_xown | 0.36 | 93% |
| rx_stat_coint | 0.34 | 100% |
| rx_fund_pmom12_1_fm_bar | -0.34 | 4% |
| rx_stat_lagbeta_ind | 0.33 | 100% |
| rx_stat_lagbeta_mkt | 0.31 | 74% |
| rx_fund_rev1_ops | 0.30 | 88% |
| asset_growth | 0.29 | 84% |
| rx_supply_prop1d_combo | 0.29 | 95% |
| rx_news_rev1_attn | 0.29 | 98% |
| rx_supply_cust_sprev1 | -0.28 | 16% |
| rx_event_ea_own13f_pre | 0.27 | 93% |
| rx_fund_pmom12_1_fm_xown | 0.27 | 81% |
| ix_retail_oib_1530_20 | 0.26 | 96% |
| accruals | 0.26 | 98% |
| ivol | 0.26 | 94% |
| rev_ind_hedged_21d | 0.25 | 87% |
| rx_event_shock_own13f_5 | 0.25 | 98% |
| rev_resid_5d | -0.25 | 22% |
| rx_comp_spread_1d | 0.25 | 88% |
| ix_retail_oib_1530_5 | 0.24 | 96% |
| tug_12m | -0.24 | 16% |
| rx_stat_pcpeer_rev1 | -0.23 | 32% |
| rev_1d | -0.23 | 44% |
| rx_news_rev1 | -0.22 | 10% |
| rx_event_guide_combo3_63 | 0.22 | 98% |
| ix_rv_e_21 | 0.22 | 90% |
| ix_trf_chg1 | 0.21 | 84% |
| rx_news_rev1_peerrev | -0.21 | 14% |
| rx_sim_pc_other126 | 0.21 | 92% |
| ix_trf_chg1_1530 | 0.21 | 98% |
| mom_id_12m | 0.20 | 78% |
| ix_ofi_last30_5 | -0.20 | 23% |
| rx_news_rev1_tnic | -0.20 | 26% |
| rx_event_pt_sic_21 | 0.19 | 92% |
| rev_id_21d | 0.19 | 52% |
| rx_stat_ll_sic | 0.19 | 84% |
| ix_pre_vol_shock5 | 0.18 | 97% |
| ix_rev_on_1 | 0.18 | 73% |
| rx_fund_rev1_style | 0.18 | 70% |
| ix_rskew_e_21 | -0.18 | 10% |
| ix_tsize_chg | 0.18 | 76% |
| rx_event_eanews_newsbz25_252 | 0.17 | 65% |
| rev_5d | -0.17 | 39% |
| rx_supply_supp_ewm10 | 0.17 | 80% |
| rx_supply_tp_1d | 0.16 | 85% |
| ix_rkurt_f_21 | 0.16 | 87% |
| rx_own_press_hiturn_spread21 | 0.15 | 63% |
| ix_rev_last30 | -0.15 | 31% |
| rx_sim_txt_mom_combo | 0.15 | 70% |
| rx_sim_txt_mom_combo_xown | 0.15 | 83% |
| strev_turnover | 0.14 | 72% |
| ix_vs_pre_cut_shock | 0.14 | 77% |
| rx_supply_part_ewm10 | 0.14 | 59% |
| rx_news_rev1_xsic | 0.13 | 73% |
| rx_comp_sym_mom_12_1_xown | 0.13 | 85% |
| rx_news_rev1_ewm2 | 0.13 | 73% |
| abn_trades | -0.13 | 33% |
| rx_comp_sym_mom_12_1 | 0.13 | 91% |
| rx_event_eanewsz_newsbz_63 | 0.13 | 74% |
| rx_fund_pmom12_1_fm | 0.13 | 65% |
| rx_supply_sib_sprev1 | 0.13 | 76% |
| rx_supply_part_mom63 | 0.12 | 81% |
| ix_ofi_1 | 0.12 | 59% |
| rx_sim_txt_rev1_vs | 0.12 | 64% |
| ebit_ev | 0.11 | 63% |
| rx_news_peerrev21 | 0.11 | 71% |
| rx_comp_xsic_leadlag_1d | 0.11 | 69% |
| rx_news_peerrev21_skip1 | 0.10 | 73% |
| bab | -0.10 | 44% |
| rx_stat_pcpeer_ou | -0.10 | 24% |
| rx_supply_sib_1d | 0.10 | 68% |
| rev_on_5d | 0.10 | 42% |
| rx_comp_leadlag_1d | 0.10 | 65% |
| rx_comp_mut_mom_6m | 0.09 | 67% |
| sue | 0.09 | 74% |
| mom_ind_1m | -0.09 | 40% |
| tug_21d | 0.09 | 75% |
| ix_rskew_f_21 | 0.09 | 74% |
| rev_id_5d | 0.09 | 63% |
| rx_supply_part39_mom63 | -0.09 | 33% |
| pca_s | 0.09 | 68% |
| ix_ofi_1530_1 | 0.08 | 69% |
| rx_comp_any_mom_12_1 | 0.08 | 69% |
| rev_vwap_5d | 0.08 | 54% |
| rev_21d | -0.08 | 50% |
| rx_supply_cocust_sprev1 | 0.07 | 62% |
| ix_vwap_slip_reg | 0.07 | 75% |
| rev_close_vwap | 0.07 | 75% |
| pca_s_fast | -0.07 | 33% |
| ix_oddlot_lvl | 0.07 | 71% |
| ix_retail_oib_5 | 0.07 | 69% |
| rx_event_shock_newsbz_1 | 0.06 | 40% |
| gross_prof | -0.06 | 44% |
| pca_s_id | -0.06 | 30% |
| max5 | -0.06 | 39% |
| rx_fund_rev1_ops_xown | 0.06 | 70% |
| rx_fund_pmom12_1_k50_xown | 0.05 | 63% |
| ix_rkurt_e_21 | 0.05 | 70% |
| rx_event_comp_news_noeps | 0.05 | 73% |
| div_month | -0.05 | 36% |
| rx_comp_bad_leadlag_1d | -0.05 | 43% |
| ix_vwap_slip_tr | -0.04 | 39% |
| rx_event_eanews_tnic3_42 | 0.04 | 66% |
| rx_stat_lagbeta_peer | -0.04 | 35% |
| rx_supply_cust_1d | 0.04 | 66% |
| rx_own_press_peer1 | -0.03 | 44% |
| ix_retail_oib_20 | 0.03 | 55% |
| rx_sim_rd_mom12_1 | -0.03 | 44% |
| rx_fund_revmom_fm | -0.03 | 44% |
| rx_own_press_peer1_orth | 0.02 | 59% |
| rx_event_rating_own13f_63 | 0.02 | 58% |
| rx_event_eps_tnic3k25_42 | -0.02 | 44% |
| rx_fund_rev2_k50 | -0.02 | 46% |
| rx_supply_part_1d | 0.02 | 48% |
| rx_fund_revmom_k25 | -0.01 | 42% |
| rx_fund_rev2_k25_xown | 0.01 | 55% |
| rx_fund_revmom_fm_xown | 0.01 | 65% |
| net_issuance | 0.01 | 56% |
| rx_supply_custx_1d | 0.01 | 55% |
| rev_volume_5d | -0.01 | 43% |
| rx_fund_pmom126_k25 | 0.01 | 47% |
| droa | 0.01 | 53% |
| rx_event_comp_news | -0.01 | 56% |
| pca_s_vwap | 0.01 | 38% |
| ix_retail_oib_1530_1 | 0.01 | 51% |
| rx_news_peer1_big | -0.01 | 55% |
| rx_own_press_peer21 | 0.00 | 54% |
| mom_ind_12_1 | -0.00 | 51% |
| roe | -0.00 | 51% |
| rx_fund_pmom12_1_k50 | -0.00 | 55% |
| rx_news_peer1 | -0.00 | 41% |
