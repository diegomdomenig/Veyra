# Diagnosis of 2021: the equal-weight finalist by theme

**Informed by the pseudo-holdout.** Nothing here is a new PH run or a finalist; it explains the logged runs of `strategy_dx_net_ew_x1530vwap_pipeline_h1`. Any strategy built on these findings must be judged on data after 2021, not on 2020-21 again. Code: `reports/pseudo_holdout/code/diagnosis_2021.py`.

Setup as the finalist: 15:30 signal, VWAP fill, cost model. Themes group the 70 alphas of `strategies.DX_NET` by economic idea (`theme()` in the code).

## Finding

- Peer momentum (22 of the 70 alphas: momentum of competitors, customers, suppliers, fund-ownership peers and text peers) gets about a third of the equal-weight book. It was strong in 2020 and lost in 2021 (the momentum-to-value rotation from November 2020). Without it the strategy is better in-sample (2.36 net against 1.90) and over 2020-21 (1.26 against 1.14): worse in 2020 alone (1.77 against 2.01), much better in 2021 (0.63 against -0.02).
- Reversal (own and peer) and fundamentals held up in 2021.
- Leaving out any other theme moves the result by less than 0.15.
- Lesson for strategy design: equal weight over alphas gives a large theme many votes. Weighting by theme, or capping a theme's share, is the in-sample-justified alternative (the in-sample number alone favours it), but it can no longer be tested cleanly on 2020-21.

## The strategy with each theme alone and left out (net Sharpe, cost model)

| subset | alphas | in-sample net | 2020-21 net | 2020 | 2021 | 2021 gross |
|---|---|---|---|---|---|---|
| all | 70 | 1.90 | 1.14 | 2.01 | -0.02 | 0.36 |
| only: dx events / text | 13 | 0.86 | 0.36 | 1.13 | -0.45 | 0.00 |
| only: dx flows | 4 | 0.88 | -0.54 | -0.55 | -0.55 | 0.19 |
| only: dx seasonal | 3 | -0.33 | -1.05 | -1.55 | -0.53 | 0.73 |
| only: event propagation | 7 | 0.67 | -0.15 | 0.32 | -0.69 | -0.05 |
| only: fundamental / risk | 6 | 0.69 | 0.57 | 0.55 | 0.61 | 0.87 |
| only: intraday-derived | 3 | -0.44 | -0.73 | -0.40 | -1.04 | -0.43 |
| only: own momentum | 2 | 0.59 | -0.10 | -0.16 | -0.03 | 0.21 |
| only: own reversal | 4 | -0.16 | -0.20 | -0.58 | 0.37 | 0.91 |
| only: peer momentum | 22 | 0.94 | 0.68 | 1.72 | -0.73 | -0.39 |
| only: peer reversal / pressure | 6 | 0.94 | 1.54 | 2.15 | 0.69 | 1.54 |
| without: dx events / text | 57 | 1.76 | 1.08 | 1.91 | -0.03 | 0.36 |
| without: dx flows | 66 | 1.79 | 1.13 | 2.00 | -0.00 | 0.37 |
| without: dx seasonal | 67 | 1.89 | 1.16 | 2.08 | -0.06 | 0.32 |
| without: event propagation | 63 | 1.82 | 1.11 | 2.00 | -0.04 | 0.33 |
| without: fundamental / risk | 64 | 1.84 | 1.08 | 2.13 | -0.27 | 0.13 |
| without: intraday-derived | 67 | 1.88 | 1.20 | 2.07 | 0.05 | 0.44 |
| without: own momentum | 68 | 1.95 | 1.20 | 2.13 | -0.02 | 0.37 |
| without: own reversal | 66 | 1.80 | 1.03 | 1.87 | -0.15 | 0.19 |
| without: peer momentum | 48 | 2.36 | 1.26 | 1.77 | 0.63 | 1.11 |
| without: peer reversal / pressure | 64 | 1.68 | 0.93 | 1.75 | -0.15 | 0.18 |

## Each alpha alone, by theme (mean gross Sharpe at its in-sample half-life)

| theme | alphas | in-sample | 2020 | 2021 | share > 0 in 2021 |
|---|---|---|---|---|---|
| peer momentum | 22 | 0.93 | 1.42 | -0.43 | 36% |
| intraday-derived | 3 | 0.66 | 0.32 | -0.07 | 67% |
| dx events / text | 13 | 0.75 | 0.95 | -0.02 | 46% |
| event propagation | 7 | 0.92 | 0.72 | 0.01 | 29% |
| dx flows | 4 | 0.98 | 0.12 | 0.07 | 50% |
| own momentum | 2 | 0.63 | 0.92 | 0.16 | 100% |
| dx seasonal | 3 | 0.69 | -0.34 | 0.34 | 67% |
| peer reversal / pressure | 6 | 1.08 | 1.41 | 0.71 | 83% |
| fundamental / risk | 6 | 0.73 | 0.36 | 0.72 | 83% |
| own reversal | 4 | 0.78 | 0.70 | 0.87 | 100% |

## Every alpha

| alpha | theme | half-life | in-sample gross | in-sample net | 2020 gross | 2021 gross | 2021 gross h0 |
|---|---|---|---|---|---|---|---|
| dx_geo_segment_mom | dx events / text | 20 | 0.66 | -0.06 | 0.65 | -1.91 | -0.74 |
| dx_gov_distress_score | dx events / text | 20 | 0.74 | 0.47 | 0.65 | -1.16 | -1.16 |
| dx_eightk_intensity | dx events / text | 5 | 0.44 | -0.05 | 1.26 | -0.68 | -0.68 |
| dx_rf_change | dx events / text | 2 | 0.54 | 0.03 | 1.50 | -0.68 | -0.83 |
| dx_patent_grant_low_attn | dx events / text | 20 | 1.11 | 0.67 | 2.19 | -0.65 | -0.93 |
| dx_rumor_fade | dx events / text | 10 | 1.08 | 0.52 | -0.47 | -0.49 | -0.58 |
| dx_acquirer_stock_deal | dx events / text | 20 | 0.80 | 0.44 | 1.49 | -0.04 | 0.18 |
| dx_recall_cluster | dx events / text | 2 | 0.83 | 0.63 | 2.19 | 0.02 | -0.63 |
| dx_filing_day_copycat | dx events / text | 20 | 0.69 | 0.08 | 0.87 | 0.27 | 0.21 |
| dx_tax_surprise | dx events / text | 5 | 0.54 | -0.03 | -0.33 | 0.75 | 0.66 |
| dx_pt_rev_mom | dx events / text | 20 | 0.87 | 0.45 | 2.95 | 1.04 | nan |
| dx_competition_centrality | dx events / text | 0 | 0.60 | 0.16 | 0.10 | 1.18 | 1.18 |
| dx_cfo_surprise_10q | dx events / text | 20 | 0.91 | 0.26 | -0.71 | 2.04 | 1.25 |
| dx_insider_silence | dx flows | 5 | 0.90 | 0.43 | 0.50 | -0.77 | -0.77 |
| dx_stake_switch_exit | dx flows | 10 | 1.02 | 0.67 | -0.88 | -0.35 | -0.21 |
| dx_hf_crowding_unwind | dx flows | 20 | 0.77 | -0.05 | 1.75 | 0.50 | 0.45 |
| dx_svr_ex_retail | dx flows | 20 | 1.22 | 0.64 | -0.91 | 0.89 | 0.90 |
| dx_weekday_seasonality | dx seasonal | 20 | 0.56 | -0.03 | 1.24 | -0.22 | 1.09 |
| dx_factor_seasonality | dx seasonal | 5 | 0.64 | 0.02 | -1.08 | 0.33 | 0.32 |
| dx_slot_momentum | dx seasonal | 20 | 0.86 | 0.49 | -1.17 | 0.91 | nan |
| rx_event_guide_combo3_63 | event propagation | 10 | 0.81 | 0.18 | 1.86 | -1.12 | -0.71 |
| rx_event_eanewsz_newsbz_63 | event propagation | 20 | 0.86 | 0.20 | -0.35 | -0.77 | 0.26 |
| rx_event_comp_news | event propagation | 10 | 1.28 | 0.66 | 1.49 | -0.66 | 0.05 |
| rx_event_comp_news_noeps | event propagation | 10 | 1.17 | 0.58 | 1.38 | -0.56 | -0.39 |
| rx_event_eanews_newsbz25_252 | event propagation | 20 | 0.96 | 0.45 | -0.21 | -0.04 | 0.06 |
| rx_event_pt_sic_21 | event propagation | 20 | 0.69 | 0.25 | 2.25 | 1.25 | 1.24 |
| rx_event_rating_own13f_63 | event propagation | 20 | 0.67 | 0.03 | -1.37 | 1.97 | 0.95 |
| bab | fundamental / risk | 20 | 0.26 | -0.05 | -0.16 | -1.17 | -1.12 |
| gross_prof | fundamental / risk | 10 | 0.59 | 0.33 | 2.04 | 0.20 | 0.41 |
| sue_rev | fundamental / risk | 10 | 0.83 | 0.56 | 0.33 | 0.35 | 0.48 |
| accruals | fundamental / risk | 0 | 0.92 | 0.43 | 0.08 | 1.21 | 1.21 |
| cash_prof | fundamental / risk | 0 | 1.06 | 0.69 | 1.34 | 1.60 | 1.60 |
| ivol | fundamental / risk | 20 | 0.72 | 0.07 | -1.49 | 2.09 | 0.30 |
| ix_oddlot_lvl | intraday-derived | 0 | 0.31 | -0.10 | 0.78 | -0.51 | -0.51 |
| ix_rkurt_f_21 | intraday-derived | 20 | 0.83 | 0.20 | 0.20 | 0.09 | -0.21 |
| ix_rkurt_e_21 | intraday-derived | 20 | 0.83 | 0.20 | -0.01 | 0.22 | -0.31 |
| mom_id_12m | own momentum | 10 | 0.80 | 0.55 | 0.16 | 0.15 | 0.23 |
| mom_ind_12_1 | own momentum | 2 | 0.47 | 0.23 | 1.68 | 0.17 | 0.12 |
| rev_21d | own reversal | 2 | 0.95 | -0.07 | 0.90 | 0.63 | 0.32 |
| rev_resid_5d | own reversal | 20 | 0.77 | -0.04 | 0.61 | 0.86 | 0.02 |
| rev_volume_5d | own reversal | 20 | 0.68 | -0.17 | 0.71 | 0.99 | 0.09 |
| rev_id_21d | own reversal | 2 | 0.71 | -0.39 | 0.58 | 1.01 | 0.48 |
| rx_stat_peer_mom_xown | peer momentum | 5 | 0.76 | 0.25 | 2.53 | -2.05 | -2.05 |
| rx_comp_mut_mom_6m | peer momentum | 5 | 0.87 | 0.52 | 1.14 | -2.03 | -1.75 |
| rx_fund_pmom12_1_k50_xown | peer momentum | 5 | 0.40 | -0.07 | 1.33 | -1.49 | -1.61 |
| rx_fund_pmom12_1_fm_xown | peer momentum | 10 | 0.91 | 0.27 | 1.54 | -1.32 | -1.41 |
| rx_supply_part39_mom63 | peer momentum | 20 | 1.00 | 0.56 | 1.28 | -1.05 | -0.15 |
| rx_fund_revmom_k25_xown | peer momentum | 10 | 1.09 | 0.08 | 2.20 | -0.66 | -0.61 |
| rx_fund_pmom12_1_k50 | peer momentum | 5 | 0.50 | 0.20 | 1.21 | -0.60 | -0.70 |
| rx_sim_txt_mom_combo_xown | peer momentum | 20 | 1.08 | 0.67 | 1.46 | -0.48 | -0.89 |
| rx_fund_pmom126_k25 | peer momentum | 10 | 0.54 | 0.18 | 0.86 | -0.47 | -1.16 |
| rx_fund_revmom_fm_xown | peer momentum | 10 | 1.47 | 0.30 | 2.19 | -0.39 | -0.07 |
| rx_fund_pmom12_1_fm | peer momentum | 5 | 0.88 | 0.40 | 1.34 | -0.32 | -0.24 |
| rx_fund_pmom12_1_fm_bar | peer momentum | 10 | 0.91 | 0.09 | 0.92 | -0.21 | 0.05 |
| rx_supply_part_mom63 | peer momentum | 20 | 0.72 | 0.29 | 1.20 | -0.12 | -0.08 |
| rx_stat_peer_mom | peer momentum | 5 | 0.75 | 0.51 | 1.28 | -0.08 | -0.28 |
| rx_fund_revmom_k25 | peer momentum | 10 | 1.21 | 0.24 | 1.82 | 0.01 | -0.49 |
| rx_comp_any_mom_12_1 | peer momentum | 20 | 1.06 | 0.70 | 0.96 | 0.06 | 0.65 |
| rx_comp_sym_mom_12_1_xown | peer momentum | 10 | 0.98 | 0.53 | 2.62 | 0.06 | -0.09 |
| rx_fund_revmom_fm | peer momentum | 10 | 1.37 | 0.46 | 2.38 | 0.23 | 0.20 |
| rx_comp_sym_mom_12_1 | peer momentum | 5 | 1.04 | 0.67 | 1.76 | 0.25 | 0.07 |
| rx_sim_rd_mom12_1 | peer momentum | 10 | 0.98 | 0.69 | 1.04 | 0.37 | 0.48 |
| rx_sim_pc_other126 | peer momentum | 20 | 0.73 | 0.36 | -0.97 | 0.38 | 0.28 |
| rx_sim_txt_mom_combo | peer momentum | 10 | 1.14 | 0.88 | 1.15 | 0.44 | 0.26 |
| rx_own_press_peer21 | peer reversal / pressure | 20 | 1.08 | 0.51 | 1.55 | -0.03 | 1.68 |
| rx_own_press_peer21_orth | peer reversal / pressure | 20 | 1.42 | 0.73 | 2.01 | 0.37 | 3.05 |
| rx_stat_coint | peer reversal / pressure | 10 | 0.62 | 0.07 | 0.65 | 0.50 | 0.61 |
| rx_own_press_hiturn_spread21 | peer reversal / pressure | 2 | 1.13 | 0.06 | 1.13 | 1.04 | 0.82 |
| rx_fund_rev2_k50 | peer reversal / pressure | 20 | 1.11 | -0.45 | 1.29 | 1.08 | 0.36 |
| rx_sim_txt_rev10_o3 | peer reversal / pressure | 10 | 1.13 | 0.07 | 1.81 | 1.31 | 0.61 |
