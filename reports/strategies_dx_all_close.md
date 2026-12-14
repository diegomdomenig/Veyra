# Strategies `dx_all`, execution close

In-sample 2012-2019, 191 alphas: abn_trades, accruals, asset_growth, bab, cash_prof, clv_5d, div_month, droa, dx_acquirer_stock_deal, dx_aday_beta_gate, dx_analyst_down_drift, dx_auction_dislocation_lag, dx_basket_footprint_rev, dx_cfo_surprise_10q, dx_competition_centrality, dx_div_paydate_drip, dx_ea_resid_reaction, dx_eightk_intensity, dx_factor_seasonality, dx_filing_day_copycat, dx_geo_segment_mom, dx_gov_distress_score, dx_guide_own_drift, dx_hf_crowding_unwind, dx_insider_horizon, dx_insider_sell_cluster_ev, dx_insider_silence, dx_inst_persistence_flip, dx_jev_news_drift, dx_patent_grant_low_attn, dx_pt_rev_mom, dx_recall_cluster, dx_retail_herding_split, dx_retail_liqsupply, dx_rf_change, dx_rumor_fade, dx_short_into_weakness, dx_slot_momentum, dx_spec_weekday_tilt, dx_stake_switch_exit, dx_svr_ex_retail, dx_tax_surprise, dx_weekday_seasonality, ea_return, ebit_ev, gross_prof, ivol, ix_oddlot_lvl, ix_ofi_1, ix_ofi_1530_1, ix_ofi_last30_5, ix_pre_vol_shock5, ix_range_shock_e, ix_range_shock_f, ix_retail_oib_1, ix_retail_oib_1530_1, ix_retail_oib_1530_20, ix_retail_oib_1530_5, ix_retail_oib_20, ix_retail_oib_5, ix_rev_last30, ix_rev_last30_5, ix_rev_on_1, ix_rev_pre_cut, ix_rkurt_e_21, ix_rkurt_f_21, ix_rskew_e_21, ix_rskew_f_21, ix_rv_e_21, ix_trf_chg1, ix_trf_chg1_1530, ix_tsize_chg, ix_vs_pre_cut_shock, ix_vwap_slip_1530, ix_vwap_slip_last30, ix_vwap_slip_reg, ix_vwap_slip_tr, max5, mom_id_12m, mom_ind_12_1, mom_ind_1m, net_issuance, pca_s, pca_s_fast, pca_s_id, pca_s_vwap, rev_1d, rev_21d, rev_5d, rev_close_vwap, rev_id_21d, rev_id_5d, rev_ind_hedged_21d, rev_on_5d, rev_resid_5d, rev_volume_5d, rev_vwap_5d, roe, rx_comp_any_leadlag_1d, rx_comp_any_mom_12_1, rx_comp_bad_leadlag_1d, rx_comp_leadlag_1d, rx_comp_mut_mom_6m, rx_comp_spread_1d, rx_comp_sym_mom_12_1, rx_comp_sym_mom_12_1_xown, rx_comp_xsic_leadlag_1d, rx_event_comp_news, rx_event_comp_news_noeps, rx_event_ea_own13f_pre, rx_event_eanews_newsbz25_252, rx_event_eanews_tnic3_42, rx_event_eanewsz_newsbz_63, rx_event_eps_tnic3k25_42, rx_event_guide_combo3_63, rx_event_pt_sic_21, rx_event_rating_own13f_63, rx_event_shock_newsbz_1, rx_event_shock_own13f_5, rx_event_shock_tnic3_gap1, rx_fund_pmom126_k25, rx_fund_pmom12_1_fm, rx_fund_pmom12_1_fm_bar, rx_fund_pmom12_1_fm_xown, rx_fund_pmom12_1_k50, rx_fund_pmom12_1_k50_xown, rx_fund_rev1_ops, rx_fund_rev1_ops_xown, rx_fund_rev1_style, rx_fund_rev2_k25_xown, rx_fund_rev2_k50, rx_fund_revmom_fm, rx_fund_revmom_fm_xown, rx_fund_revmom_k25, rx_fund_revmom_k25_xown, rx_news_peer1, rx_news_peer1_big, rx_news_peerrev21, rx_news_peerrev21_skip1, rx_news_rev1, rx_news_rev1_attn, rx_news_rev1_ewm2, rx_news_rev1_nonews, rx_news_rev1_peerrev, rx_news_rev1_pmi, rx_news_rev1_tnic, rx_news_rev1_xsic, rx_own_press_hiturn_spread21, rx_own_press_peer1, rx_own_press_peer1_orth, rx_own_press_peer21, rx_own_press_peer21_orth, rx_own_press_rel_peer1, rx_sim_pc_other126, rx_sim_rd_mom12_1, rx_sim_txt_leadlag_xown, rx_sim_txt_mom_combo, rx_sim_txt_mom_combo_xown, rx_sim_txt_rev10_o3, rx_sim_txt_rev1_vs, rx_stat_attn_rev1, rx_stat_coint, rx_stat_lagbeta_ind, rx_stat_lagbeta_mkt, rx_stat_lagbeta_peer, rx_stat_ll_sic, rx_stat_pcpeer_ou, rx_stat_pcpeer_rev1, rx_stat_peer_mom, rx_stat_peer_mom_xown, rx_supply_cocust_sprev1, rx_supply_comptext_sprev1, rx_supply_cust_1d, rx_supply_cust_sprev1, rx_supply_custx_1d, rx_supply_part39_mom63, rx_supply_part_1d, rx_supply_part_ewm10, rx_supply_part_mom63, rx_supply_prop1d_combo, rx_supply_sib_1d, rx_supply_sib_sprev1, rx_supply_supp_ewm10, rx_supply_tp_1d, seasonality, strev_turnover, sue, sue_rev, tug_12m, tug_21d, value_composite. Method in `veyra/research/strategies.py`: the same alphas combined by ridge, equal weight or LightGBM, each traded through the cost-aware optimiser. Net Sharpe is under the cost model with 50 bps a year borrow; lag1 trades every book one session later.

## Optimiser, every configuration

| method | fill | horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover | holding days | cost/yr |
|---|---|---|---|---|---|---|---|---|---|---|
| ew | close | 1 | 0.2 | 2.85 | **2.26** | 1.96 | 1.78 | 7.7% | 26 | 0.6% |
| ridge | close | 1 | 1 | 3.03 | **2.02** | 1.67 | 0.98 | 16.0% | 12 | 1.4% |
| ridge | close | 5 | 0.2 | 3.23 | **1.74** | 1.52 | 0.85 | 21.9% | 9 | 2.4% |
| ew | close | 5 | 0.2 | 1.99 | **1.73** | 1.62 | 1.57 | 2.4% | 79 | 0.1% |
| ridge | close | 5 | 0.5 | 2.27 | **1.73** | 1.56 | 1.29 | 8.4% | 23 | 0.7% |
| gbm | close | 5 | 1 | 2.57 | **1.73** | 1.44 | 1.13 | 10.5% | 19 | 0.9% |
| ridge | close | 1 | 0.5 | 4.50 | **1.62** | 1.33 | -0.48 | 36.8% | 5 | 4.2% |
| ridge | close | 5 | 1 | 1.71 | **1.46** | 1.37 | 1.26 | 2.9% | 68 | 0.2% |
| gbm | close | 5 | 0.5 | 3.43 | **1.23** | 0.89 | 0.16 | 24.7% | 8 | 2.7% |
| ew | close | 1 | 0.5 | 1.27 | **1.10** | 1.06 | 1.03 | 0.9% | 193 | 0.0% |
| ew | close | 5 | 0.5 | 0.86 | **0.78** | 0.77 | 0.75 | 0.1% | 728 | 0.0% |
| ew | close | 1 | 1 | 0.40 | **0.32** | 0.31 | 0.29 | 0.1% | 1045 | 0.0% |
| gbm | close | 1 | 1 | 4.40 | **0.29** | 0.00 | -1.84 | 40.5% | 5 | 4.8% |
| ridge | close | 1 | 0.2 | 5.82 | **-0.68** | -0.01 | -3.96 | 67.1% | 3 | 9.4% |
| gbm | close | 5 | 0.2 | 4.20 | **-0.89** | -0.69 | -2.49 | 48.2% | 4 | 6.3% |
| ew | close | 5 | 1 | -0.96 | **-0.99** | -0.99 | -1.00 | 0.0% | 2445 | 0.0% |
| gbm | close | 1 | 0.5 | 5.29 | **-2.87** | -2.08 | -5.83 | 67.0% | 3 | 9.4% |
| gbm | close | 1 | 0.2 | 5.63 | **-6.87** | -4.42 | -10.16 | 92.2% | 2 | 14.6% |

## Cost-unaware baselines (library pipeline, best smoothing)

| forecast | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |
|---|---|---|---|---|---|---|
| strategy_dx_all_ew_pipeline_h1 | 10 | 11.6% | 3.39 | 2.41 | 2.19 | 2.05 |
| strategy_dx_all_ew_pipeline_h5 | 10 | 11.6% | 3.39 | 2.41 | 2.19 | 2.05 |
| strategy_dx_all_ridge_pipeline_h5 | 5 | 9.8% | 1.83 | 1.21 | 1.08 | 0.94 |
| strategy_dx_all_gbm_pipeline_h5 | 5 | 14.4% | 2.46 | 1.31 | 1.02 | 0.95 |
| strategy_dx_all_ridge_pipeline_h1 | 5 | 17.8% | 2.38 | 1.27 | 0.95 | 0.58 |
| strategy_dx_all_gbm_pipeline_h1 | 10 | 14.7% | 2.00 | 0.88 | 0.57 | 0.48 |

## Best configuration of each method, by year (SR net, model)

| year | ew close | ridge close | gbm close |
|---|---|---|---|
| 2012 | 2.16 | 2.66 | 1.62 |
| 2013 | 2.49 | 3.72 | 2.67 |
| 2014 | 2.83 | 2.57 | 2.32 |
| 2015 | 2.17 | 2.70 | 1.46 |
| 2016 | 3.13 | 0.93 | 2.17 |
| 2017 | 2.22 | 1.54 | 1.79 |
| 2018 | 2.56 | 1.93 | 1.65 |
| 2019 | 0.47 | 0.19 | 0.14 |

## Correlation of the best configurations' daily net P&L

| | ew close | ridge close | gbm close |
|---|---|---|---|
| ew close | 1.00 | 0.67 | 0.59 |
| ridge close | 0.67 | 1.00 | 0.66 |
| gbm close | 0.59 | 0.66 | 1.00 |
