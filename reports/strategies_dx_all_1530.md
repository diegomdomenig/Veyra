# Strategies `dx_all`, execution 1530

In-sample 2012-2019, 191 alphas: abn_trades, accruals, asset_growth, bab, cash_prof, clv_5d, div_month, droa, dx_acquirer_stock_deal, dx_aday_beta_gate, dx_analyst_down_drift, dx_auction_dislocation_lag, dx_basket_footprint_rev, dx_cfo_surprise_10q, dx_competition_centrality, dx_div_paydate_drip, dx_ea_resid_reaction, dx_eightk_intensity, dx_factor_seasonality, dx_filing_day_copycat, dx_geo_segment_mom, dx_gov_distress_score, dx_guide_own_drift, dx_hf_crowding_unwind, dx_insider_horizon, dx_insider_sell_cluster_ev, dx_insider_silence, dx_inst_persistence_flip, dx_jev_news_drift, dx_patent_grant_low_attn, dx_pt_rev_mom, dx_recall_cluster, dx_retail_herding_split, dx_retail_liqsupply, dx_rf_change, dx_rumor_fade, dx_short_into_weakness, dx_slot_momentum, dx_spec_weekday_tilt, dx_stake_switch_exit, dx_svr_ex_retail, dx_tax_surprise, dx_weekday_seasonality, ea_return, ebit_ev, gross_prof, ivol, ix_oddlot_lvl, ix_ofi_1, ix_ofi_1530_1, ix_ofi_last30_5, ix_pre_vol_shock5, ix_range_shock_e, ix_range_shock_f, ix_retail_oib_1, ix_retail_oib_1530_1, ix_retail_oib_1530_20, ix_retail_oib_1530_5, ix_retail_oib_20, ix_retail_oib_5, ix_rev_last30, ix_rev_last30_5, ix_rev_on_1, ix_rev_pre_cut, ix_rkurt_e_21, ix_rkurt_f_21, ix_rskew_e_21, ix_rskew_f_21, ix_rv_e_21, ix_trf_chg1, ix_trf_chg1_1530, ix_tsize_chg, ix_vs_pre_cut_shock, ix_vwap_slip_1530, ix_vwap_slip_last30, ix_vwap_slip_reg, ix_vwap_slip_tr, max5, mom_id_12m, mom_ind_12_1, mom_ind_1m, net_issuance, pca_s, pca_s_fast, pca_s_id, pca_s_vwap, rev_1d, rev_21d, rev_5d, rev_close_vwap, rev_id_21d, rev_id_5d, rev_ind_hedged_21d, rev_on_5d, rev_resid_5d, rev_volume_5d, rev_vwap_5d, roe, rx_comp_any_leadlag_1d, rx_comp_any_mom_12_1, rx_comp_bad_leadlag_1d, rx_comp_leadlag_1d, rx_comp_mut_mom_6m, rx_comp_spread_1d, rx_comp_sym_mom_12_1, rx_comp_sym_mom_12_1_xown, rx_comp_xsic_leadlag_1d, rx_event_comp_news, rx_event_comp_news_noeps, rx_event_ea_own13f_pre, rx_event_eanews_newsbz25_252, rx_event_eanews_tnic3_42, rx_event_eanewsz_newsbz_63, rx_event_eps_tnic3k25_42, rx_event_guide_combo3_63, rx_event_pt_sic_21, rx_event_rating_own13f_63, rx_event_shock_newsbz_1, rx_event_shock_own13f_5, rx_event_shock_tnic3_gap1, rx_fund_pmom126_k25, rx_fund_pmom12_1_fm, rx_fund_pmom12_1_fm_bar, rx_fund_pmom12_1_fm_xown, rx_fund_pmom12_1_k50, rx_fund_pmom12_1_k50_xown, rx_fund_rev1_ops, rx_fund_rev1_ops_xown, rx_fund_rev1_style, rx_fund_rev2_k25_xown, rx_fund_rev2_k50, rx_fund_revmom_fm, rx_fund_revmom_fm_xown, rx_fund_revmom_k25, rx_fund_revmom_k25_xown, rx_news_peer1, rx_news_peer1_big, rx_news_peerrev21, rx_news_peerrev21_skip1, rx_news_rev1, rx_news_rev1_attn, rx_news_rev1_ewm2, rx_news_rev1_nonews, rx_news_rev1_peerrev, rx_news_rev1_pmi, rx_news_rev1_tnic, rx_news_rev1_xsic, rx_own_press_hiturn_spread21, rx_own_press_peer1, rx_own_press_peer1_orth, rx_own_press_peer21, rx_own_press_peer21_orth, rx_own_press_rel_peer1, rx_sim_pc_other126, rx_sim_rd_mom12_1, rx_sim_txt_leadlag_xown, rx_sim_txt_mom_combo, rx_sim_txt_mom_combo_xown, rx_sim_txt_rev10_o3, rx_sim_txt_rev1_vs, rx_stat_attn_rev1, rx_stat_coint, rx_stat_lagbeta_ind, rx_stat_lagbeta_mkt, rx_stat_lagbeta_peer, rx_stat_ll_sic, rx_stat_pcpeer_ou, rx_stat_pcpeer_rev1, rx_stat_peer_mom, rx_stat_peer_mom_xown, rx_supply_cocust_sprev1, rx_supply_comptext_sprev1, rx_supply_cust_1d, rx_supply_cust_sprev1, rx_supply_custx_1d, rx_supply_part39_mom63, rx_supply_part_1d, rx_supply_part_ewm10, rx_supply_part_mom63, rx_supply_prop1d_combo, rx_supply_sib_1d, rx_supply_sib_sprev1, rx_supply_supp_ewm10, rx_supply_tp_1d, seasonality, strev_turnover, sue, sue_rev, tug_12m, tug_21d, value_composite. Method in `veyra/research/strategies.py`: the same alphas combined by ridge, equal weight or LightGBM, each traded through the cost-aware optimiser. Net Sharpe is under the cost model with 50 bps a year borrow; lag1 trades every book one session later.

## Optimiser, every configuration

| method | fill | horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover | holding days | cost/yr |
|---|---|---|---|---|---|---|---|---|---|---|
| ew | vwap | 1 | 0.2 | 2.58 | **2.07** | 1.80 | 1.73 | 6.7% | 30 | 0.5% |
| ew | moc | 1 | 0.2 | 2.41 | **1.96** | 1.73 | 1.71 | 5.7% | 35 | 0.4% |
| gbm | vwap | 5 | 1 | 2.52 | **1.74** | 1.46 | 1.38 | 10.1% | 20 | 0.9% |
| ridge | vwap | 1 | 1 | 2.51 | **1.70** | 1.37 | 1.07 | 13.1% | 15 | 1.1% |
| ridge | moc | 1 | 1 | 2.35 | **1.64** | 1.34 | 1.12 | 11.7% | 17 | 1.0% |
| ridge | vwap | 5 | 0.5 | 2.12 | **1.62** | 1.45 | 1.28 | 7.9% | 25 | 0.7% |
| ridge | moc | 5 | 0.5 | 2.09 | **1.60** | 1.43 | 1.30 | 7.7% | 26 | 0.7% |
| ridge | vwap | 5 | 0.2 | 2.97 | **1.58** | 1.34 | 0.92 | 20.6% | 10 | 2.2% |
| ridge | moc | 5 | 0.2 | 2.91 | **1.55** | 1.32 | 0.96 | 20.0% | 10 | 2.1% |
| ew | vwap | 5 | 0.2 | 1.75 | **1.51** | 1.42 | 1.39 | 2.1% | 92 | 0.1% |
| gbm | moc | 5 | 1 | 2.26 | **1.49** | 1.21 | 1.16 | 10.0% | 20 | 0.9% |
| ew | moc | 5 | 0.2 | 1.69 | **1.46** | 1.37 | 1.36 | 1.9% | 97 | 0.1% |
| ridge | vwap | 1 | 0.5 | 3.78 | **1.44** | 1.05 | 0.07 | 31.8% | 6 | 3.4% |
| ridge | moc | 1 | 0.5 | 3.53 | **1.43** | 1.05 | 0.26 | 29.3% | 7 | 3.1% |
| ridge | vwap | 5 | 1 | 1.56 | **1.32** | 1.23 | 1.16 | 2.8% | 72 | 0.2% |
| ridge | moc | 5 | 1 | 1.54 | **1.30** | 1.22 | 1.16 | 2.7% | 74 | 0.2% |
| gbm | vwap | 5 | 0.5 | 3.23 | **1.18** | 0.83 | 0.52 | 23.6% | 8 | 2.5% |
| ew | vwap | 1 | 0.5 | 1.20 | **1.06** | 1.03 | 1.01 | 0.8% | 224 | 0.0% |
| ew | moc | 1 | 0.5 | 1.16 | **1.03** | 1.00 | 0.99 | 0.6% | 279 | 0.0% |
| gbm | moc | 5 | 0.5 | 3.03 | **1.01** | 0.68 | 0.44 | 23.5% | 8 | 2.5% |
| ew | vwap | 5 | 0.5 | 0.82 | **0.74** | 0.74 | 0.72 | 0.1% | 857 | 0.0% |
| ew | moc | 5 | 0.5 | 0.75 | **0.67** | 0.66 | 0.64 | 0.1% | 916 | 0.0% |
| ew | vwap | 1 | 1 | 0.30 | **0.23** | 0.23 | 0.22 | 0.0% | 1114 | 0.0% |
| gbm | moc | 1 | 1 | 3.11 | **-0.20** | -0.60 | -1.46 | 34.0% | 6 | 3.8% |
| gbm | vwap | 1 | 1 | 3.15 | **-0.22** | -0.64 | -1.49 | 34.2% | 6 | 3.8% |
| ew | moc | 1 | 1 | -0.19 | **-0.24** | -0.24 | -0.25 | 0.0% | 1269 | 0.0% |
| ridge | moc | 1 | 0.2 | 4.51 | **-0.69** | -0.45 | -2.74 | 58.0% | 3 | 7.7% |
| ridge | vwap | 1 | 0.2 | 4.78 | **-0.80** | -0.50 | -3.12 | 61.2% | 3 | 8.2% |
| ew | vwap | 5 | 1 | -0.83 | **-0.86** | -0.86 | -0.87 | 0.0% | 2816 | 0.0% |
| ew | moc | 5 | 1 | -0.87 | **-0.90** | -0.90 | -0.90 | 0.0% | 3095 | 0.0% |
| gbm | vwap | 5 | 0.2 | 3.80 | **-1.01** | -0.89 | -2.01 | 46.5% | 4 | 6.0% |
| gbm | moc | 5 | 0.2 | 3.54 | **-1.20** | -1.07 | -2.02 | 46.4% | 4 | 6.0% |
| gbm | moc | 1 | 0.5 | 3.68 | **-3.34** | -2.89 | -5.28 | 60.2% | 3 | 8.1% |
| gbm | vwap | 1 | 0.5 | 3.66 | **-3.45** | -3.02 | -5.33 | 60.3% | 3 | 8.1% |
| gbm | moc | 1 | 0.2 | 3.97 | **-7.50** | -5.48 | -9.83 | 86.1% | 2 | 13.3% |
| gbm | vwap | 1 | 0.2 | 4.06 | **-7.51** | -5.51 | -9.76 | 86.1% | 2 | 13.3% |

## Cost-unaware baselines (library pipeline, best smoothing)

| forecast | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |
|---|---|---|---|---|---|---|
| strategy_dx_all_ew_x1530vwap_pipeline_h1 | 10 | 11.4% | 3.30 | 2.34 | 2.13 | 2.01 |
| strategy_dx_all_ew_x1530vwap_pipeline_h5 | 10 | 11.4% | 3.30 | 2.34 | 2.13 | 2.01 |
| strategy_dx_all_ew_x1530moc_pipeline_h1 | 10 | 11.4% | 3.25 | 2.29 | 2.08 | 2.01 |
| strategy_dx_all_ew_x1530moc_pipeline_h5 | 10 | 11.4% | 3.25 | 2.29 | 2.08 | 2.01 |
| strategy_dx_all_gbm_x1530vwap_pipeline_h5 | 10 | 9.1% | 2.02 | 1.30 | 1.15 | 1.13 |
| strategy_dx_all_gbm_x1530moc_pipeline_h5 | 10 | 9.1% | 1.94 | 1.23 | 1.07 | 1.06 |
| strategy_dx_all_ridge_x1530moc_pipeline_h1 | 10 | 9.7% | 1.78 | 1.17 | 1.05 | 0.90 |
| strategy_dx_all_ridge_x1530vwap_pipeline_h5 | 5 | 9.6% | 1.77 | 1.16 | 1.04 | 0.94 |
| strategy_dx_all_ridge_x1530moc_pipeline_h5 | 5 | 9.5% | 1.74 | 1.14 | 1.02 | 0.94 |
| strategy_dx_all_ridge_x1530vwap_pipeline_h1 | 5 | 16.5% | 2.26 | 1.23 | 0.95 | 0.70 |
| strategy_dx_all_gbm_x1530vwap_pipeline_h1 | 20 | 8.8% | 1.66 | 0.97 | 0.80 | 0.81 |
| strategy_dx_all_gbm_x1530moc_pipeline_h1 | 20 | 8.6% | 1.35 | 0.69 | 0.52 | 0.55 |

## Best configuration of each method, by year (SR net, model)

| year | ew vwap | ew moc | gbm vwap | ridge vwap | ridge moc | gbm moc |
|---|---|---|---|---|---|---|
| 2012 | 1.52 | 1.39 | 2.23 | 1.36 | 1.36 | 1.72 |
| 2013 | 2.32 | 2.11 | 1.77 | 2.18 | 2.13 | 1.68 |
| 2014 | 2.56 | 2.52 | 2.40 | 2.41 | 2.32 | 2.22 |
| 2015 | 2.28 | 2.20 | 1.49 | 2.64 | 2.61 | 1.40 |
| 2016 | 2.96 | 2.64 | 2.54 | 1.22 | 0.98 | 2.00 |
| 2017 | 2.07 | 1.88 | 1.82 | 1.51 | 1.42 | 1.36 |
| 2018 | 2.31 | 2.26 | 1.04 | 1.73 | 1.71 | 0.99 |
| 2019 | 0.44 | 0.46 | 0.58 | 0.09 | 0.07 | 0.42 |

## Correlation of the best configurations' daily net P&L

| | ew vwap | ew moc | gbm vwap | ridge vwap | ridge moc | gbm moc |
|---|---|---|---|---|---|---|
| ew vwap | 1.00 | 0.99 | 0.58 | 0.69 | 0.69 | 0.58 |
| ew moc | 0.99 | 1.00 | 0.56 | 0.68 | 0.68 | 0.57 |
| gbm vwap | 0.58 | 0.56 | 1.00 | 0.68 | 0.68 | 0.95 |
| ridge vwap | 0.69 | 0.68 | 0.68 | 1.00 | 1.00 | 0.69 |
| ridge moc | 0.69 | 0.68 | 0.68 | 1.00 | 1.00 | 0.69 |
| gbm moc | 0.58 | 0.57 | 0.95 | 0.69 | 0.69 | 1.00 |
