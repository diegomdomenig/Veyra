# Cost-aware alpha combiner

Window **is** (2012-01-03 to 2019-12-31), 191 alphas (run `dx_all`, alphas named explicitly): abn_trades, accruals, asset_growth, bab, cash_prof, clv_5d, div_month, droa, dx_acquirer_stock_deal, dx_aday_beta_gate, dx_analyst_down_drift, dx_auction_dislocation_lag, dx_basket_footprint_rev, dx_cfo_surprise_10q, dx_competition_centrality, dx_div_paydate_drip, dx_ea_resid_reaction, dx_eightk_intensity, dx_factor_seasonality, dx_filing_day_copycat, dx_geo_segment_mom, dx_gov_distress_score, dx_guide_own_drift, dx_hf_crowding_unwind, dx_insider_horizon, dx_insider_sell_cluster_ev, dx_insider_silence, dx_inst_persistence_flip, dx_jev_news_drift, dx_patent_grant_low_attn, dx_pt_rev_mom, dx_recall_cluster, dx_retail_herding_split, dx_retail_liqsupply, dx_rf_change, dx_rumor_fade, dx_short_into_weakness, dx_slot_momentum, dx_spec_weekday_tilt, dx_stake_switch_exit, dx_svr_ex_retail, dx_tax_surprise, dx_weekday_seasonality, ea_return, ebit_ev, gross_prof, ivol, ix_oddlot_lvl, ix_ofi_1, ix_ofi_1530_1, ix_ofi_last30_5, ix_pre_vol_shock5, ix_range_shock_e, ix_range_shock_f, ix_retail_oib_1, ix_retail_oib_1530_1, ix_retail_oib_1530_20, ix_retail_oib_1530_5, ix_retail_oib_20, ix_retail_oib_5, ix_rev_last30, ix_rev_last30_5, ix_rev_on_1, ix_rev_pre_cut, ix_rkurt_e_21, ix_rkurt_f_21, ix_rskew_e_21, ix_rskew_f_21, ix_rv_e_21, ix_trf_chg1, ix_trf_chg1_1530, ix_tsize_chg, ix_vs_pre_cut_shock, ix_vwap_slip_1530, ix_vwap_slip_last30, ix_vwap_slip_reg, ix_vwap_slip_tr, max5, mom_id_12m, mom_ind_12_1, mom_ind_1m, net_issuance, pca_s, pca_s_fast, pca_s_id, pca_s_vwap, rev_1d, rev_21d, rev_5d, rev_close_vwap, rev_id_21d, rev_id_5d, rev_ind_hedged_21d, rev_on_5d, rev_resid_5d, rev_volume_5d, rev_vwap_5d, roe, rx_comp_any_leadlag_1d, rx_comp_any_mom_12_1, rx_comp_bad_leadlag_1d, rx_comp_leadlag_1d, rx_comp_mut_mom_6m, rx_comp_spread_1d, rx_comp_sym_mom_12_1, rx_comp_sym_mom_12_1_xown, rx_comp_xsic_leadlag_1d, rx_event_comp_news, rx_event_comp_news_noeps, rx_event_ea_own13f_pre, rx_event_eanews_newsbz25_252, rx_event_eanews_tnic3_42, rx_event_eanewsz_newsbz_63, rx_event_eps_tnic3k25_42, rx_event_guide_combo3_63, rx_event_pt_sic_21, rx_event_rating_own13f_63, rx_event_shock_newsbz_1, rx_event_shock_own13f_5, rx_event_shock_tnic3_gap1, rx_fund_pmom126_k25, rx_fund_pmom12_1_fm, rx_fund_pmom12_1_fm_bar, rx_fund_pmom12_1_fm_xown, rx_fund_pmom12_1_k50, rx_fund_pmom12_1_k50_xown, rx_fund_rev1_ops, rx_fund_rev1_ops_xown, rx_fund_rev1_style, rx_fund_rev2_k25_xown, rx_fund_rev2_k50, rx_fund_revmom_fm, rx_fund_revmom_fm_xown, rx_fund_revmom_k25, rx_fund_revmom_k25_xown, rx_news_peer1, rx_news_peer1_big, rx_news_peerrev21, rx_news_peerrev21_skip1, rx_news_rev1, rx_news_rev1_attn, rx_news_rev1_ewm2, rx_news_rev1_nonews, rx_news_rev1_peerrev, rx_news_rev1_pmi, rx_news_rev1_tnic, rx_news_rev1_xsic, rx_own_press_hiturn_spread21, rx_own_press_peer1, rx_own_press_peer1_orth, rx_own_press_peer21, rx_own_press_peer21_orth, rx_own_press_rel_peer1, rx_sim_pc_other126, rx_sim_rd_mom12_1, rx_sim_txt_leadlag_xown, rx_sim_txt_mom_combo, rx_sim_txt_mom_combo_xown, rx_sim_txt_rev10_o3, rx_sim_txt_rev1_vs, rx_stat_attn_rev1, rx_stat_coint, rx_stat_lagbeta_ind, rx_stat_lagbeta_mkt, rx_stat_lagbeta_peer, rx_stat_ll_sic, rx_stat_pcpeer_ou, rx_stat_pcpeer_rev1, rx_stat_peer_mom, rx_stat_peer_mom_xown, rx_supply_cocust_sprev1, rx_supply_comptext_sprev1, rx_supply_cust_1d, rx_supply_cust_sprev1, rx_supply_custx_1d, rx_supply_part39_mom63, rx_supply_part_1d, rx_supply_part_ewm10, rx_supply_part_mom63, rx_supply_prop1d_combo, rx_supply_sib_1d, rx_supply_sib_sprev1, rx_supply_supp_ewm10, rx_supply_tp_1d, seasonality, strev_turnover, sue, sue_rev, tug_12m, tug_21d, value_composite. Method in `veyra/research/combine.py`.

Forecast: daily cross-sectional ridge regressions of the next `horizon` sessions' industry-relative return on all alpha z-scores, EWMA of the coefficients (half-life 252 sessions), walk-forward. Book: each close maximises forecast minus risk minus kappa x the cost model (half-spread + square-root impact at $100M) of trading from the drifted book, industry and beta/vol/size neutral by penalty, mean gross 1. Net Sharpe is under the cost model (the 5 bps column re-prices the same trades at 5 bps per side), both with 50 bps a year borrow.

Trials in this window, all counted: **10915**.

## Optimiser, every configuration

| horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover | holding days | gross | names | cost/yr | DSR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.03 | **2.02** | 1.67 | 0.98 | 16.0% | 12 | 1.00 | 976 | 1.4% | 0.00 |
| 5 | 0.2 | 3.23 | **1.74** | 1.52 | 0.85 | 21.9% | 9 | 1.00 | 987 | 2.4% | 0.00 |
| 5 | 0.5 | 2.27 | **1.73** | 1.56 | 1.29 | 8.4% | 23 | 0.99 | 980 | 0.7% | 0.00 |
| 1 | 0.5 | 4.50 | **1.62** | 1.33 | -0.48 | 36.8% | 5 | 0.98 | 986 | 4.2% | 0.00 |
| 20 | 0.2 | 2.11 | **1.46** | 1.31 | 1.14 | 10.2% | 20 | 1.00 | 986 | 1.0% | 0.00 |
| 5 | 1 | 1.71 | **1.46** | 1.37 | 1.26 | 2.9% | 68 | 1.00 | 937 | 0.2% | 0.00 |
| 20 | 0.5 | 1.63 | **1.34** | 1.26 | 1.17 | 3.8% | 52 | 0.99 | 970 | 0.3% | 0.00 |
| 20 | 0.1 | 2.41 | **1.31** | 1.15 | 0.84 | 17.1% | 12 | 1.00 | 987 | 1.8% | 0.00 |
| 5 | 0.1 | 3.73 | **1.19** | 1.11 | -0.01 | 33.9% | 6 | 1.00 | 987 | 4.1% | 0.00 |
| 20 | 1 | 1.36 | **1.18** | 1.14 | 1.09 | 1.4% | 141 | 1.00 | 897 | 0.1% | 0.00 |
| 20 | 0.05 | 2.62 | **0.99** | 0.88 | 0.41 | 24.0% | 8 | 1.00 | 987 | 2.8% | 0.00 |
| 5 | 0.05 | 4.01 | **0.50** | 0.64 | -0.89 | 43.5% | 5 | 1.00 | 987 | 5.7% | 0.00 |
| 1 | 0.2 | 5.82 | **-0.68** | -0.01 | -3.96 | 67.1% | 3 | 1.00 | 987 | 9.4% | 0.00 |
| 1 | 0.1 | 6.26 | **-2.48** | -0.99 | -6.18 | 82.6% | 2 | 1.00 | 987 | 12.6% | 0.00 |
| 1 | 0.05 | 6.43 | **-3.70** | -1.65 | -7.57 | 91.5% | 2 | 1.00 | 987 | 14.5% | 0.00 |

## Baselines (no cost awareness)

`combiner_ridge_h*`: the same forecast through the library pipeline (ranked, neutralised, best EWMA smoothing, gross 1). `combo_*_ew_all`: equal-weight average of the same alphas' scores.

| baseline | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |
|---|---|---|---|---|---|---|
| combiner_dx_all_ridge_h1 | 5 | 17.8% | 2.38 | 1.27 | 0.95 | 0.58 |
| combiner_dx_all_ridge_h5 | 5 | 9.8% | 1.83 | 1.21 | 1.08 | 0.94 |
| combiner_dx_all_ridge_h20 | 5 | 7.1% | 1.52 | 1.07 | 1.00 | 0.94 |
| combo_191_ew_all_dx_all | 10 | 11.6% | 3.35 | 2.38 | 2.15 | 2.03 |

## Best configuration: combiner_dx_all_opt_h1_k1

Annual gross return 5.0%, cost 1.4%, borrow 0.2%, volatility 1.6%, max drawdown -1.4%. Mean absolute net exposure: industries summed 0.006, beta 0.003, size 0.001 (z-score x capital).

| year | SR gross | SR net (model) |
|---|---|---|
| 2012 | 4.82 | 2.66 |
| 2013 | 5.84 | 3.72 |
| 2014 | 4.08 | 2.57 |
| 2015 | 3.37 | 2.70 |
| 2016 | 1.71 | 0.93 |
| 2017 | 2.21 | 1.54 |
| 2018 | 2.36 | 1.93 |
| 2019 | 0.65 | 0.19 |

## Learned alpha weights (horizon 1)

Mean over the window of the coefficient used each day: forecast daily return in bps per unit of z-score, and the share of days it was positive.

| alpha | bps per z | positive days |
|---|---|---|
| ix_vwap_slip_last30 | 1.38 | 100% |
| dx_rumor_fade | 0.76 | 100% |
| rx_stat_attn_rev1 | 0.65 | 100% |
| rx_stat_peer_mom | 0.62 | 96% |
| seasonality | 0.62 | 100% |
| rx_supply_comptext_sprev1 | 0.59 | 100% |
| dx_weekday_seasonality | 0.57 | 100% |
| ix_range_shock_f | 0.57 | 100% |
| dx_geo_segment_mom | 0.49 | 100% |
| dx_aday_beta_gate | 0.49 | 97% |
| rx_own_press_rel_peer1 | 0.48 | 98% |
| rx_own_press_peer21_orth | 0.46 | 100% |
| rx_sim_txt_rev10_o3 | 0.45 | 99% |
| rx_news_rev1_pmi | 0.42 | 100% |
| rx_news_rev1_nonews | 0.42 | 96% |
| ix_retail_oib_1 | 0.42 | 100% |
| value_composite | 0.42 | 85% |
| rx_sim_txt_leadlag_xown | 0.42 | 87% |
| rx_comp_any_leadlag_1d | 0.41 | 100% |
| rx_event_shock_tnic3_gap1 | 0.40 | 100% |
| cash_prof | 0.40 | 95% |
| clv_5d | 0.37 | 81% |
| ix_range_shock_e | 0.36 | 77% |
| rx_fund_revmom_k25_xown | 0.36 | 90% |
| sue_rev | 0.35 | 98% |
| ix_vwap_slip_1530 | -0.35 | 17% |
| rev_ind_hedged_21d | 0.35 | 90% |
| ix_rev_pre_cut | 0.34 | 93% |
| dx_stake_switch_exit | 0.33 | 96% |
| rx_supply_prop1d_combo | 0.33 | 97% |
| dx_svr_ex_retail | 0.32 | 84% |
| rx_stat_lagbeta_mkt | 0.32 | 74% |
| rx_fund_pmom12_1_fm_bar | -0.31 | 8% |
| rx_stat_lagbeta_ind | 0.31 | 100% |
| asset_growth | 0.31 | 86% |
| dx_basket_footprint_rev | 0.31 | 95% |
| rx_stat_coint | 0.30 | 99% |
| ea_return | 0.30 | 97% |
| dx_auction_dislocation_lag | 0.30 | 99% |
| rx_stat_peer_mom_xown | -0.29 | 13% |
| rx_fund_rev1_ops | 0.29 | 87% |
| rx_fund_pmom12_1_fm_xown | 0.29 | 82% |
| accruals | 0.25 | 91% |
| ix_trf_chg1 | 0.25 | 90% |
| rx_event_ea_own13f_pre | 0.25 | 92% |
| rx_event_shock_own13f_5 | 0.25 | 98% |
| rx_sim_pc_other126 | 0.25 | 93% |
| rx_news_rev1_attn | 0.25 | 89% |
| ix_retail_oib_1530_20 | 0.25 | 94% |
| ivol | 0.24 | 91% |
| rx_comp_spread_1d | 0.23 | 85% |
| dx_retail_liqsupply | 0.23 | 88% |
| ix_ofi_last30_5 | -0.23 | 22% |
| ix_rev_last30_5 | 0.23 | 94% |
| dx_analyst_down_drift | 0.22 | 92% |
| rev_resid_5d | -0.22 | 27% |
| tug_12m | -0.22 | 17% |
| rev_1d | -0.22 | 45% |
| ix_trf_chg1_1530 | 0.22 | 100% |
| rx_news_rev1_peerrev | -0.22 | 13% |
| ix_tsize_chg | 0.21 | 81% |
| dx_ea_resid_reaction | 0.21 | 88% |
| rx_supply_cust_sprev1 | -0.20 | 27% |
| rx_event_pt_sic_21 | 0.20 | 92% |
| rx_news_rev1 | -0.20 | 11% |
| dx_recall_cluster | 0.19 | 81% |
| rx_event_guide_combo3_63 | 0.19 | 97% |
| rx_stat_ll_sic | 0.19 | 89% |
| rx_news_rev1_tnic | -0.19 | 24% |
| mom_id_12m | 0.19 | 74% |
| rx_stat_pcpeer_rev1 | -0.19 | 37% |
| dx_rf_change | 0.19 | 86% |
| dx_insider_sell_cluster_ev | 0.18 | 94% |
| rx_event_eanews_newsbz25_252 | 0.18 | 63% |
| rx_fund_rev1_style | 0.17 | 71% |
| ix_rev_on_1 | 0.17 | 73% |
| dx_competition_centrality | 0.17 | 84% |
| strev_turnover | 0.17 | 80% |
| rx_sim_txt_mom_combo_xown | 0.16 | 81% |
| dx_insider_silence | 0.16 | 95% |
| ix_retail_oib_1530_5 | 0.16 | 88% |
| rx_supply_supp_ewm10 | 0.15 | 80% |
| rx_supply_tp_1d | 0.15 | 78% |
| ix_rv_e_21 | 0.15 | 72% |
| rx_supply_sib_sprev1 | 0.15 | 75% |
| ix_pre_vol_shock5 | 0.15 | 89% |
| ix_rskew_e_21 | -0.14 | 14% |
| dx_jev_news_drift | 0.14 | 78% |
| ix_rkurt_f_21 | 0.14 | 86% |
| dx_insider_horizon | 0.14 | 91% |
| abn_trades | -0.14 | 32% |
| ebit_ev | 0.14 | 63% |
| dx_guide_own_drift | 0.14 | 82% |
| rx_sim_txt_rev1_vs | 0.14 | 68% |
| rx_sim_txt_mom_combo | 0.14 | 71% |
| rx_news_rev1_ewm2 | 0.14 | 75% |
| dx_retail_herding_split | 0.13 | 83% |
| rx_comp_sym_mom_12_1_xown | 0.13 | 83% |
| rx_own_press_hiturn_spread21 | 0.13 | 62% |
| rev_5d | -0.13 | 44% |
| rx_supply_part_mom63 | 0.12 | 82% |
| ix_vs_pre_cut_shock | 0.12 | 72% |
| rx_supply_part_ewm10 | 0.12 | 54% |
| dx_short_into_weakness | 0.12 | 87% |
| rev_on_5d | 0.12 | 46% |
| rx_comp_sym_mom_12_1 | 0.11 | 89% |
| rx_comp_any_mom_12_1 | 0.11 | 75% |
| tug_21d | 0.11 | 78% |
| dx_patent_grant_low_attn | 0.11 | 81% |
| sue | 0.11 | 76% |
| rev_vwap_5d | 0.11 | 58% |
| rx_supply_part39_mom63 | -0.11 | 26% |
| rev_id_21d | 0.11 | 48% |
| rx_fund_pmom12_1_fm | 0.11 | 67% |
| rx_news_rev1_xsic | 0.11 | 69% |
| ix_ofi_1530_1 | 0.10 | 69% |
| dx_div_paydate_drip | 0.10 | 78% |
| rx_news_peerrev21 | 0.10 | 65% |
| rx_news_peerrev21_skip1 | 0.10 | 72% |
| ix_rev_last30 | -0.10 | 39% |
| rx_event_eanewsz_newsbz_63 | 0.10 | 73% |
| rx_supply_cocust_sprev1 | 0.10 | 65% |
| rx_comp_xsic_leadlag_1d | 0.10 | 68% |
| rev_id_5d | 0.09 | 64% |
| rx_comp_mut_mom_6m | 0.09 | 68% |
| max5 | -0.09 | 32% |
| bab | 0.09 | 67% |
| pca_s | 0.09 | 71% |
| mom_ind_1m | -0.09 | 38% |
| pca_s_fast | -0.09 | 33% |
| mom_ind_12_1 | -0.08 | 26% |
| ix_ofi_1 | 0.08 | 51% |
| rx_event_shock_newsbz_1 | 0.08 | 43% |
| pca_s_id | -0.07 | 29% |
| rx_comp_leadlag_1d | 0.07 | 62% |
| ix_rskew_f_21 | 0.07 | 69% |
| rx_supply_sib_1d | 0.07 | 68% |
| rx_stat_pcpeer_ou | -0.07 | 28% |
| gross_prof | -0.07 | 43% |
| dx_filing_day_copycat | 0.07 | 80% |
| rev_volume_5d | -0.07 | 37% |
| rev_close_vwap | 0.07 | 73% |
| ix_vwap_slip_reg | 0.07 | 73% |
| rx_event_comp_news_noeps | 0.06 | 75% |
| dx_cfo_surprise_10q | 0.06 | 58% |
| rx_fund_pmom12_1_k50_xown | 0.06 | 66% |
| rx_fund_rev1_ops_xown | 0.06 | 69% |
| dx_tax_surprise | 0.05 | 76% |
| rx_event_rating_own13f_63 | 0.05 | 61% |
| div_month | -0.05 | 35% |
| rx_own_press_peer1 | -0.05 | 42% |
| ix_vwap_slip_tr | -0.05 | 35% |
| rx_stat_lagbeta_peer | -0.05 | 36% |
| ix_retail_oib_5 | 0.05 | 66% |
| dx_slot_momentum | -0.05 | 34% |
| dx_pt_rev_mom | -0.04 | 46% |
| dx_hf_crowding_unwind | 0.04 | 54% |
| rx_supply_custx_1d | -0.04 | 45% |
| rx_event_eanews_tnic3_42 | 0.04 | 66% |
| ix_oddlot_lvl | 0.04 | 70% |
| rx_fund_revmom_fm | -0.04 | 42% |
| rx_news_peer1_big | -0.04 | 44% |
| ix_rkurt_e_21 | 0.03 | 66% |
| ix_retail_oib_20 | 0.03 | 52% |
| rx_sim_rd_mom12_1 | -0.03 | 48% |
| rx_own_press_peer1_orth | 0.03 | 60% |
| dx_inst_persistence_flip | 0.03 | 40% |
| dx_spec_weekday_tilt | 0.03 | 71% |
| rev_21d | -0.03 | 53% |
| rx_fund_rev2_k50 | -0.03 | 41% |
| dx_acquirer_stock_deal | 0.03 | 56% |
| rx_fund_revmom_fm_xown | 0.03 | 68% |
| rx_supply_part_1d | 0.03 | 49% |
| rx_fund_pmom12_1_k50 | -0.03 | 49% |
| rx_event_comp_news | -0.02 | 53% |
| roe | -0.02 | 46% |
| net_issuance | 0.02 | 57% |
| rx_supply_cust_1d | 0.02 | 60% |
| rx_news_peer1 | 0.02 | 42% |
| droa | -0.02 | 41% |
| dx_gov_distress_score | 0.02 | 48% |
| dx_eightk_intensity | 0.01 | 50% |
| rx_comp_bad_leadlag_1d | -0.01 | 50% |
| dx_factor_seasonality | -0.01 | 50% |
| rx_event_eps_tnic3k25_42 | -0.01 | 44% |
| rx_own_press_peer21 | 0.01 | 60% |
| ix_retail_oib_1530_1 | 0.01 | 47% |
| pca_s_vwap | -0.01 | 36% |
| rx_fund_rev2_k25_xown | -0.01 | 52% |
| rx_fund_pmom126_k25 | 0.00 | 46% |
| rx_fund_revmom_k25 | -0.00 | 49% |
