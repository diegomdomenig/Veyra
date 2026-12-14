# Strategies `dx_net`, execution 1530

In-sample 2012-2019, 70 alphas: accruals, bab, cash_prof, dx_acquirer_stock_deal, dx_cfo_surprise_10q, dx_competition_centrality, dx_eightk_intensity, dx_factor_seasonality, dx_filing_day_copycat, dx_geo_segment_mom, dx_gov_distress_score, dx_hf_crowding_unwind, dx_insider_silence, dx_patent_grant_low_attn, dx_pt_rev_mom, dx_recall_cluster, dx_rf_change, dx_rumor_fade, dx_slot_momentum, dx_stake_switch_exit, dx_svr_ex_retail, dx_tax_surprise, dx_weekday_seasonality, gross_prof, ivol, ix_oddlot_lvl, ix_rkurt_e_21, ix_rkurt_f_21, mom_id_12m, mom_ind_12_1, rev_21d, rev_id_21d, rev_resid_5d, rev_volume_5d, rx_comp_any_mom_12_1, rx_comp_mut_mom_6m, rx_comp_sym_mom_12_1, rx_comp_sym_mom_12_1_xown, rx_event_comp_news, rx_event_comp_news_noeps, rx_event_eanews_newsbz25_252, rx_event_eanewsz_newsbz_63, rx_event_guide_combo3_63, rx_event_pt_sic_21, rx_event_rating_own13f_63, rx_fund_pmom126_k25, rx_fund_pmom12_1_fm, rx_fund_pmom12_1_fm_bar, rx_fund_pmom12_1_fm_xown, rx_fund_pmom12_1_k50, rx_fund_pmom12_1_k50_xown, rx_fund_rev2_k50, rx_fund_revmom_fm, rx_fund_revmom_fm_xown, rx_fund_revmom_k25, rx_fund_revmom_k25_xown, rx_own_press_hiturn_spread21, rx_own_press_peer21, rx_own_press_peer21_orth, rx_sim_pc_other126, rx_sim_rd_mom12_1, rx_sim_txt_mom_combo, rx_sim_txt_mom_combo_xown, rx_sim_txt_rev10_o3, rx_stat_coint, rx_stat_peer_mom, rx_stat_peer_mom_xown, rx_supply_part39_mom63, rx_supply_part_mom63, sue_rev. Method in `veyra/research/strategies.py`: the same alphas combined by ridge, equal weight or LightGBM, each traded through the cost-aware optimiser. Net Sharpe is under the cost model with 50 bps a year borrow; lag1 trades every book one session later.

## Optimiser, every configuration

| method | fill | horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover | holding days | cost/yr |
|---|---|---|---|---|---|---|---|---|---|---|
| ew | vwap | 1 | 0.1 | 2.22 | **1.88** | 1.76 | 1.75 | 5.2% | 38 | 0.4% |
| ew | vwap | 5 | 0.1 | 2.15 | **1.87** | 1.77 | 1.75 | 4.2% | 47 | 0.3% |
| ew | moc | 5 | 0.1 | 2.13 | **1.85** | 1.75 | 1.75 | 4.1% | 48 | 0.3% |
| ew | moc | 1 | 0.1 | 2.17 | **1.85** | 1.74 | 1.75 | 4.9% | 40 | 0.4% |
| ew | vwap | 1 | 0.2 | 1.84 | **1.66** | 1.61 | 1.59 | 1.9% | 103 | 0.1% |
| ew | moc | 1 | 0.2 | 1.80 | **1.63** | 1.58 | 1.57 | 1.8% | 112 | 0.1% |
| ew | vwap | 5 | 0.2 | 1.75 | **1.59** | 1.56 | 1.53 | 1.5% | 133 | 0.1% |
| ew | moc | 5 | 0.2 | 1.74 | **1.58** | 1.54 | 1.52 | 1.5% | 136 | 0.1% |
| ridge | vwap | 1 | 0.5 | 1.92 | **1.50** | 1.35 | 1.28 | 7.2% | 27 | 0.6% |
| ridge | vwap | 1 | 1 | 1.68 | **1.48** | 1.42 | 1.38 | 2.4% | 84 | 0.2% |
| ridge | moc | 1 | 0.5 | 1.84 | **1.48** | 1.35 | 1.30 | 5.9% | 33 | 0.5% |
| gbm | moc | 5 | 1 | 2.01 | **1.47** | 1.26 | 1.27 | 6.2% | 31 | 0.5% |
| ridge | moc | 1 | 1 | 1.62 | **1.44** | 1.39 | 1.36 | 2.0% | 100 | 0.1% |
| ridge | vwap | 5 | 0.5 | 1.64 | **1.39** | 1.32 | 1.27 | 3.5% | 57 | 0.3% |
| ridge | moc | 5 | 0.5 | 1.62 | **1.38** | 1.31 | 1.27 | 3.3% | 59 | 0.3% |
| ridge | vwap | 5 | 0.2 | 1.92 | **1.37** | 1.24 | 1.15 | 9.1% | 22 | 0.9% |
| gbm | vwap | 5 | 1 | 1.87 | **1.35** | 1.15 | 1.12 | 6.2% | 31 | 0.5% |
| ridge | moc | 5 | 0.2 | 1.87 | **1.34** | 1.22 | 1.15 | 8.7% | 23 | 0.9% |
| ridge | vwap | 5 | 1 | 1.43 | **1.27** | 1.24 | 1.20 | 1.3% | 155 | 0.1% |
| ridge | moc | 1 | 0.2 | 2.27 | **1.27** | 1.08 | 0.93 | 16.9% | 12 | 1.7% |
| ridge | moc | 5 | 1 | 1.41 | **1.26** | 1.22 | 1.19 | 1.3% | 159 | 0.1% |
| ridge | vwap | 5 | 0.1 | 2.13 | **1.20** | 1.07 | 0.91 | 15.1% | 13 | 1.6% |
| ridge | vwap | 1 | 0.2 | 2.42 | **1.20** | 0.99 | 0.77 | 20.1% | 10 | 2.1% |
| ridge | moc | 5 | 0.1 | 2.06 | **1.18** | 1.05 | 0.93 | 14.4% | 14 | 1.5% |
| gbm | moc | 5 | 0.5 | 2.33 | **1.10** | 0.80 | 0.80 | 14.1% | 14 | 1.4% |
| gbm | vwap | 5 | 0.5 | 2.24 | **1.05** | 0.76 | 0.68 | 14.2% | 14 | 1.4% |
| ew | vwap | 1 | 0.5 | 1.10 | **1.01** | 1.00 | 0.99 | 0.4% | 436 | 0.0% |
| ew | moc | 1 | 0.5 | 1.09 | **1.00** | 0.99 | 0.98 | 0.4% | 473 | 0.0% |
| ew | moc | 5 | 0.5 | 1.07 | **0.99** | 0.99 | 0.98 | 0.3% | 597 | 0.0% |
| ew | vwap | 5 | 0.5 | 1.07 | **0.99** | 0.98 | 0.98 | 0.3% | 581 | 0.0% |
| ew | moc | 5 | 1 | 0.95 | **0.92** | 0.92 | 0.92 | 0.0% | 1537 | 0.0% |
| ew | vwap | 5 | 1 | 0.94 | **0.92** | 0.92 | 0.91 | 0.0% | 1495 | 0.0% |
| ew | moc | 1 | 1 | 0.89 | **0.85** | 0.85 | 0.85 | 0.0% | 1164 | 0.0% |
| ew | vwap | 1 | 1 | 0.88 | **0.84** | 0.84 | 0.84 | 0.1% | 1083 | 0.0% |
| gbm | vwap | 1 | 1 | 2.16 | **0.76** | 0.37 | 0.30 | 14.9% | 13 | 1.4% |
| gbm | moc | 1 | 1 | 2.12 | **0.76** | 0.38 | 0.47 | 14.7% | 13 | 1.4% |
| ridge | moc | 1 | 0.1 | 2.46 | **0.69** | 0.56 | 0.24 | 27.5% | 7 | 3.2% |
| ridge | vwap | 1 | 0.1 | 2.64 | **0.51** | 0.43 | -0.04 | 31.7% | 6 | 3.8% |
| gbm | vwap | 5 | 0.2 | 2.57 | **-0.10** | -0.30 | -0.67 | 28.7% | 7 | 3.3% |
| gbm | moc | 5 | 0.2 | 2.57 | **-0.15** | -0.36 | -0.67 | 28.6% | 7 | 3.3% |
| gbm | vwap | 1 | 0.5 | 2.65 | **-0.30** | -0.61 | -0.99 | 28.4% | 7 | 3.2% |
| gbm | moc | 1 | 0.5 | 2.42 | **-0.47** | -0.79 | -0.82 | 28.1% | 7 | 3.2% |
| gbm | vwap | 5 | 0.1 | 2.70 | **-1.21** | -1.18 | -1.86 | 38.9% | 5 | 5.0% |
| gbm | moc | 5 | 0.1 | 2.67 | **-1.31** | -1.27 | -1.90 | 38.8% | 5 | 4.9% |
| gbm | vwap | 1 | 0.2 | 2.87 | **-2.57** | -2.37 | -3.44 | 46.3% | 4 | 6.1% |
| gbm | moc | 1 | 0.2 | 2.54 | **-2.79** | -2.61 | -3.24 | 46.0% | 4 | 6.0% |
| gbm | vwap | 1 | 0.1 | 2.93 | **-3.97** | -3.33 | -4.91 | 55.7% | 4 | 7.8% |
| gbm | moc | 1 | 0.1 | 2.55 | **-4.23** | -3.62 | -4.73 | 55.5% | 4 | 7.7% |

## Cost-unaware baselines (library pipeline, best smoothing)

| forecast | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |
|---|---|---|---|---|---|---|
| strategy_dx_net_ew_x1530vwap_pipeline_h5 | 5 | 7.5% | 2.54 | 2.00 | 1.90 | 1.90 |
| strategy_dx_net_ew_x1530vwap_pipeline_h1 | 5 | 7.5% | 2.54 | 2.00 | 1.90 | 1.90 |
| strategy_dx_net_ew_x1530moc_pipeline_h5 | 5 | 7.5% | 2.52 | 1.97 | 1.88 | 1.89 |
| strategy_dx_net_ew_x1530moc_pipeline_h1 | 5 | 7.5% | 2.52 | 1.97 | 1.88 | 1.89 |
| strategy_dx_net_ridge_x1530vwap_pipeline_h1 | 10 | 6.4% | 1.58 | 1.18 | 1.11 | 1.09 |
| strategy_dx_net_ridge_x1530moc_pipeline_h1 | 10 | 6.0% | 1.52 | 1.14 | 1.08 | 1.07 |
| strategy_dx_net_gbm_x1530moc_pipeline_h5 | 10 | 7.3% | 1.82 | 1.18 | 1.06 | 1.11 |
| strategy_dx_net_gbm_x1530vwap_pipeline_h5 | 10 | 7.3% | 1.71 | 1.09 | 0.97 | 1.02 |
| strategy_dx_net_ridge_x1530vwap_pipeline_h5 | 10 | 5.0% | 1.33 | 1.00 | 0.95 | 0.94 |
| strategy_dx_net_ridge_x1530moc_pipeline_h5 | 10 | 5.0% | 1.31 | 0.99 | 0.93 | 0.93 |
| strategy_dx_net_gbm_x1530vwap_pipeline_h1 | 10 | 8.7% | 1.57 | 0.79 | 0.63 | 0.67 |
| strategy_dx_net_gbm_x1530moc_pipeline_h1 | 20 | 5.9% | 1.25 | 0.71 | 0.61 | 0.66 |

## Best configuration of each method, by year (SR net, model)

| year | ew vwap | ew moc | ridge vwap | ridge moc | gbm moc | gbm vwap |
|---|---|---|---|---|---|---|
| 2012 | 2.65 | 2.45 | 1.37 | 1.41 | 1.39 | 1.24 |
| 2013 | 2.35 | 2.16 | 1.81 | 1.73 | 0.86 | 0.65 |
| 2014 | 2.59 | 2.51 | 2.45 | 2.40 | 2.23 | 2.58 |
| 2015 | 2.43 | 2.34 | 2.02 | 2.02 | 1.54 | 1.35 |
| 2016 | 1.62 | 1.59 | 0.81 | 0.77 | 2.25 | 1.68 |
| 2017 | 1.80 | 1.81 | 1.43 | 1.40 | 1.09 | 1.07 |
| 2018 | 2.29 | 2.36 | 1.96 | 1.90 | 1.82 | 1.53 |
| 2019 | 0.62 | 0.60 | -0.18 | -0.17 | 0.73 | 0.70 |

## Correlation of the best configurations' daily net P&L

| | ew vwap | ew moc | ridge vwap | ridge moc | gbm moc | gbm vwap |
|---|---|---|---|---|---|---|
| ew vwap | 1.00 | 0.99 | 0.88 | 0.87 | 0.65 | 0.67 |
| ew moc | 0.99 | 1.00 | 0.88 | 0.88 | 0.65 | 0.67 |
| ridge vwap | 0.88 | 0.88 | 1.00 | 1.00 | 0.68 | 0.71 |
| ridge moc | 0.87 | 0.88 | 1.00 | 1.00 | 0.68 | 0.71 |
| gbm moc | 0.65 | 0.65 | 0.68 | 0.68 | 1.00 | 0.95 |
| gbm vwap | 0.67 | 0.67 | 0.71 | 0.71 | 0.95 | 1.00 |
