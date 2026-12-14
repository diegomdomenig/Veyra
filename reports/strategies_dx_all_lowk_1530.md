# Strategies `dx_all_lowk`, execution 1530

In-sample 2012-2019, 191 alphas: abn_trades, accruals, asset_growth, bab, cash_prof, clv_5d, div_month, droa, dx_acquirer_stock_deal, dx_aday_beta_gate, dx_analyst_down_drift, dx_auction_dislocation_lag, dx_basket_footprint_rev, dx_cfo_surprise_10q, dx_competition_centrality, dx_div_paydate_drip, dx_ea_resid_reaction, dx_eightk_intensity, dx_factor_seasonality, dx_filing_day_copycat, dx_geo_segment_mom, dx_gov_distress_score, dx_guide_own_drift, dx_hf_crowding_unwind, dx_insider_horizon, dx_insider_sell_cluster_ev, dx_insider_silence, dx_inst_persistence_flip, dx_jev_news_drift, dx_patent_grant_low_attn, dx_pt_rev_mom, dx_recall_cluster, dx_retail_herding_split, dx_retail_liqsupply, dx_rf_change, dx_rumor_fade, dx_short_into_weakness, dx_slot_momentum, dx_spec_weekday_tilt, dx_stake_switch_exit, dx_svr_ex_retail, dx_tax_surprise, dx_weekday_seasonality, ea_return, ebit_ev, gross_prof, ivol, ix_oddlot_lvl, ix_ofi_1, ix_ofi_1530_1, ix_ofi_last30_5, ix_pre_vol_shock5, ix_range_shock_e, ix_range_shock_f, ix_retail_oib_1, ix_retail_oib_1530_1, ix_retail_oib_1530_20, ix_retail_oib_1530_5, ix_retail_oib_20, ix_retail_oib_5, ix_rev_last30, ix_rev_last30_5, ix_rev_on_1, ix_rev_pre_cut, ix_rkurt_e_21, ix_rkurt_f_21, ix_rskew_e_21, ix_rskew_f_21, ix_rv_e_21, ix_trf_chg1, ix_trf_chg1_1530, ix_tsize_chg, ix_vs_pre_cut_shock, ix_vwap_slip_1530, ix_vwap_slip_last30, ix_vwap_slip_reg, ix_vwap_slip_tr, max5, mom_id_12m, mom_ind_12_1, mom_ind_1m, net_issuance, pca_s, pca_s_fast, pca_s_id, pca_s_vwap, rev_1d, rev_21d, rev_5d, rev_close_vwap, rev_id_21d, rev_id_5d, rev_ind_hedged_21d, rev_on_5d, rev_resid_5d, rev_volume_5d, rev_vwap_5d, roe, rx_comp_any_leadlag_1d, rx_comp_any_mom_12_1, rx_comp_bad_leadlag_1d, rx_comp_leadlag_1d, rx_comp_mut_mom_6m, rx_comp_spread_1d, rx_comp_sym_mom_12_1, rx_comp_sym_mom_12_1_xown, rx_comp_xsic_leadlag_1d, rx_event_comp_news, rx_event_comp_news_noeps, rx_event_ea_own13f_pre, rx_event_eanews_newsbz25_252, rx_event_eanews_tnic3_42, rx_event_eanewsz_newsbz_63, rx_event_eps_tnic3k25_42, rx_event_guide_combo3_63, rx_event_pt_sic_21, rx_event_rating_own13f_63, rx_event_shock_newsbz_1, rx_event_shock_own13f_5, rx_event_shock_tnic3_gap1, rx_fund_pmom126_k25, rx_fund_pmom12_1_fm, rx_fund_pmom12_1_fm_bar, rx_fund_pmom12_1_fm_xown, rx_fund_pmom12_1_k50, rx_fund_pmom12_1_k50_xown, rx_fund_rev1_ops, rx_fund_rev1_ops_xown, rx_fund_rev1_style, rx_fund_rev2_k25_xown, rx_fund_rev2_k50, rx_fund_revmom_fm, rx_fund_revmom_fm_xown, rx_fund_revmom_k25, rx_fund_revmom_k25_xown, rx_news_peer1, rx_news_peer1_big, rx_news_peerrev21, rx_news_peerrev21_skip1, rx_news_rev1, rx_news_rev1_attn, rx_news_rev1_ewm2, rx_news_rev1_nonews, rx_news_rev1_peerrev, rx_news_rev1_pmi, rx_news_rev1_tnic, rx_news_rev1_xsic, rx_own_press_hiturn_spread21, rx_own_press_peer1, rx_own_press_peer1_orth, rx_own_press_peer21, rx_own_press_peer21_orth, rx_own_press_rel_peer1, rx_sim_pc_other126, rx_sim_rd_mom12_1, rx_sim_txt_leadlag_xown, rx_sim_txt_mom_combo, rx_sim_txt_mom_combo_xown, rx_sim_txt_rev10_o3, rx_sim_txt_rev1_vs, rx_stat_attn_rev1, rx_stat_coint, rx_stat_lagbeta_ind, rx_stat_lagbeta_mkt, rx_stat_lagbeta_peer, rx_stat_ll_sic, rx_stat_pcpeer_ou, rx_stat_pcpeer_rev1, rx_stat_peer_mom, rx_stat_peer_mom_xown, rx_supply_cocust_sprev1, rx_supply_comptext_sprev1, rx_supply_cust_1d, rx_supply_cust_sprev1, rx_supply_custx_1d, rx_supply_part39_mom63, rx_supply_part_1d, rx_supply_part_ewm10, rx_supply_part_mom63, rx_supply_prop1d_combo, rx_supply_sib_1d, rx_supply_sib_sprev1, rx_supply_supp_ewm10, rx_supply_tp_1d, seasonality, strev_turnover, sue, sue_rev, tug_12m, tug_21d, value_composite. Method in `veyra/research/strategies.py`: the same alphas combined by ridge, equal weight or LightGBM, each traded through the cost-aware optimiser. Net Sharpe is under the cost model with 50 bps a year borrow; lag1 trades every book one session later.

## Optimiser, every configuration

| method | fill | horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover | holding days | cost/yr |
|---|---|---|---|---|---|---|---|---|---|---|
| ew | vwap | 1 | 0.1 | 3.65 | **2.17** | 1.70 | 1.39 | 19.9% | 10 | 1.8% |
| ew | moc | 1 | 0.1 | 3.40 | **2.08** | 1.62 | 1.48 | 17.8% | 11 | 1.6% |
| ew | vwap | 1 | 0.05 | 4.29 | **0.98** | 0.64 | -0.32 | 39.1% | 5 | 4.4% |
| ew | moc | 1 | 0.05 | 4.03 | **0.98** | 0.60 | -0.06 | 36.5% | 5 | 4.1% |

## Cost-unaware baselines (library pipeline, best smoothing)

| forecast | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |
|---|---|---|---|---|---|---|
| strategy_dx_all_lowk_ew_x1530vwap_pipeline_h1 | 10 | 11.4% | 3.30 | 2.34 | 2.13 | 2.01 |
| strategy_dx_all_lowk_ew_x1530moc_pipeline_h1 | 10 | 11.4% | 3.25 | 2.29 | 2.08 | 2.01 |

## Best configuration of each method, by year (SR net, model)

| year | ew vwap | ew moc |
|---|---|---|
| 2012 | 2.16 | 2.16 |
| 2013 | 2.74 | 2.55 |
| 2014 | 2.68 | 2.65 |
| 2015 | 2.25 | 2.10 |
| 2016 | 2.42 | 2.41 |
| 2017 | 1.98 | 1.84 |
| 2018 | 2.28 | 2.24 |
| 2019 | 0.96 | 0.73 |

## Correlation of the best configurations' daily net P&L

| | ew vwap | ew moc |
|---|---|---|
| ew vwap | 1.00 | 1.00 |
| ew moc | 1.00 | 1.00 |
