# Daily ideas: verdicts on unsmoothed gross Sharpe

Rule and definitions: `veyra.research.grid` (module docstring). Sharpe is gross, unsmoothed (half-life 0), in-sample 2012-2019, over the idea's grid cells. sig t is the base alpha's IC t, or its P&L t when it is sparse. net (h) is the base alpha's net Sharpe at its best smoothing, a standalone tradability check only.

promising: 52 · robust: 17 · spiky: 40 · weak: 68 · dead: 65 · ideas: 242

| idea | verdict | SR med / min / max | sparse | sig t | IC t | P&L t | net (h) | R² lib | closest library alpha | flags | earlier |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [dx_rev_material_mask](../alphas/dx_rev_material_mask.md) | promising | 2.38 / 2.13 / 2.41 | no | 7.6 | 7.6 | 5.4 | -0.16 (20) | 0.93 | rx_sim_txt_rev1_vs (0.95) | redundant, net ≤ 0 | promising |
| [dx_rev_material_mask_newsgraph](../alphas/dx_rev_material_mask_newsgraph.md) | promising | 1.69 / 1.52 / 1.87 | no | 6.1 | 6.1 | 4.3 | -0.44 (20) | 0.99 | rx_news_rev1_nonews (0.99) | redundant, net ≤ 0 | promising |
| [dx_rev_material_mask_fund](../alphas/dx_rev_material_mask_fund.md) | promising | 1.56 / 1.26 / 1.77 | no | 6.0 | 6.0 | 3.9 | -0.19 (20) | 0.95 | rx_fund_rev1_style (0.96) | redundant, net ≤ 0 | promising |
| [dx_own_press_fastconc](../alphas/dx_own_press_fastconc.md) | promising | 1.50 / 1.24 / 1.72 | no | 3.7 | 3.7 | 4.5 | 0.61 (10) | 0.91 | rx_own_press_peer21_orth (0.93) | redundant | promising |
| [dx_factor_daily_continuation](../alphas/dx_factor_daily_continuation.md) | promising | 1.50 / 0.96 / 2.04 | no | 5.2 | 5.2 | 4.0 | -0.45 (20) | 0.63 | rx_fund_rev2_k25 (0.63) | redundant, net ≤ 0 | promising |
| [dx_rev_pending_mask](../alphas/dx_rev_pending_mask.md) | promising | 1.48 / 1.19 / 1.64 | no | 6.0 | 6.0 | 3.5 | -0.66 (20) | 0.85 | rx_sim_txt_rev1_vs (0.90) | redundant, net ≤ 0 | promising |
| [dx_rumor_fade](../alphas/dx_rumor_fade.md) | promising | 1.42 / 0.86 / 1.49 | yes | 4.1 | -1.7 | 4.1 | 1.02 (5) | 0.19 | abn_volume (-0.10) |  | robust |
| [dx_retail_liqsupply](../alphas/dx_retail_liqsupply.md) | promising | 1.35 / 0.95 / 1.54 | no | 4.9 | 4.9 | 4.7 | -0.59 (20) | 0.46 | ix_retail_oib_1530_5 (0.58) | net ≤ 0 | promising |
| [dx_own_press_liqbook](../alphas/dx_own_press_liqbook.md) | promising | 1.32 / 1.12 / 1.60 | no | 3.6 | 3.6 | 3.9 | 0.50 (20) | 0.78 | rx_own_press_peer21_orth (0.85) | redundant | promising |
| [dx_weekday_seasonality_d_demean](../alphas/dx_weekday_seasonality_d_demean.md) | promising | 1.30 / 1.30 / 1.30 | no | 4.2 | 4.2 | 3.4 | -2.35 (20) | 0.14 | rx_fund_pmom12_1_k50_xown (-0.07) | net ≤ 0, 1 cell(s), not a full grid | weak |
| [dx_geo_segment_mom](../alphas/dx_geo_segment_mom.md) | promising | 1.28 / 0.77 / 2.01 | no | 4.6 | 4.6 | 3.6 | 0.17 (20) | 0.19 | rev_21d (-0.19) |  | promising |
| [dx_weekday_seasonality](../alphas/dx_weekday_seasonality.md) | promising | 1.25 / 0.99 / 1.40 | no | 6.4 | 6.4 | 3.6 | 0.08 (20) | 0.43 | mom_resid (0.54) |  | spiky |
| [dx_own_press_stress](../alphas/dx_own_press_stress.md) | promising | 1.24 / 1.10 / 1.40 | yes | 3.2 | 3.0 | 3.2 | 0.76 (20) | 0.60 | rx_own_press_peer21_orth (0.71) | redundant | promising |
| [dx_auction_dislocation_lag](../alphas/dx_auction_dislocation_lag.md) | promising | 1.19 / 0.81 / 1.42 | no | 4.8 | 4.8 | 4.3 | -0.59 (20) | 0.42 | ix_rev_last30_5 (0.53) | net ≤ 0 | promising |
| [dx_dark_inst_shock](../alphas/dx_dark_inst_shock.md) | promising | 1.12 / 0.96 / 1.59 | no | 2.8 | 2.8 | 2.4 | -0.85 (20) | 0.68 | ix_trf_chg1_1530 (0.76) | redundant, net ≤ 0 | promising |
| [dx_slot_momentum_d_open](../alphas/dx_slot_momentum_d_open.md) | promising | 1.07 / 1.07 / 1.07 | no | 5.2 | 5.2 | 3.1 | 0.67 (10) | 0.63 | mom_id_12m (0.70) | redundant, 1 cell(s), not a full grid | promising |
| [dx_sbc_adjusted_quality](../alphas/dx_sbc_adjusted_quality.md) | promising | 1.06 / 0.89 / 1.10 | no | 6.1 | 6.1 | 2.8 | 0.76 (0) | 0.96 | cash_prof (0.95) | redundant | promising |
| [dx_patent_grant_low_attn](../alphas/dx_patent_grant_low_attn.md) | promising | 1.05 / 0.86 / 1.10 | yes | 3.3 | 0.8 | 3.3 | 0.74 (20) | 0.31 | cash_prof (0.26) |  | robust |
| [dx_slot_momentum_open](../alphas/dx_slot_momentum_open.md) | promising | 1.05 / 0.89 / 1.16 | no | 5.4 | 5.4 | 3.4 | 0.90 (20) | 0.66 | tug_12m (-0.61) | redundant | promising |
| [dx_news_price_divergence](../alphas/dx_news_price_divergence.md) | promising | 1.01 / 0.93 / 1.13 | no | 3.2 | 3.2 | 2.8 | -0.01 (10) | 0.79 | rev_vwap_5d (0.75) | redundant, net ≤ 0 | promising |
| [dx_ac_gated_rev](../alphas/dx_ac_gated_rev.md) | promising | 1.00 / 0.83 / 1.47 | no | 4.5 | 4.5 | 2.3 | -0.73 (20) | 0.76 | rx_fund_rev1_sic_k10 (0.82) | redundant, net ≤ 0 | promising |
| [dx_own_press_neg](../alphas/dx_own_press_neg.md) | promising | 0.98 / 0.77 / 1.11 | no | 3.3 | 3.3 | 3.0 | 0.01 (20) | 0.67 | rx_own_press_peer21_orth (0.72) | redundant | promising |
| [dx_hf_crowding_unwind](../alphas/dx_hf_crowding_unwind.md) | promising | 0.97 / 0.92 / 1.22 | yes | 3.0 | 2.4 | 3.0 | 0.23 (2) | 0.50 | rx_own_press_peer21 (0.49) |  | promising |
| [dx_factor_seasonality](../alphas/dx_factor_seasonality.md) | promising | 0.95 / 0.68 / 1.11 | no | 2.8 | 2.8 | 2.9 | 0.09 (5) | 0.25 | seasonality (0.31) |  | promising |
| [dx_short_into_weakness](../alphas/dx_short_into_weakness.md) | promising | 0.95 / 0.86 / 1.19 | no | 2.2 | 2.2 | 2.4 | -0.39 (20) | 0.27 | trade_size (0.24) | net ≤ 0 | spiky |
| [dx_stake_switch_exit](../alphas/dx_stake_switch_exit.md) | promising | 0.86 / 0.37 / 0.88 | yes | 2.3 | 1.6 | 2.3 | 0.80 (10) | 0.20 | abn_volume (-0.12) |  | robust |
| [dx_insider_sell_cluster_plain](../alphas/dx_insider_sell_cluster_plain.md) | promising | 0.80 / 0.57 / 0.96 | yes | 2.5 | 2.8 | 2.5 | -0.07 (20) | 0.34 | hi52 (-0.42) | net ≤ 0 | promising |
| [dx_auction_horizon_rev_d_plain](../alphas/dx_auction_horizon_rev_d_plain.md) | promising | 0.79 / 0.79 / 0.79 | no | 3.5 | 3.5 | 1.9 | 0.02 (20) | 0.97 | rx_own_press_spread1_sm (0.90) | redundant, 1 cell(s), not a full grid | promising |
| [dx_skill_weighted_own](../alphas/dx_skill_weighted_own.md) | promising | 0.79 / 0.67 / 0.81 | no | 3.4 | 3.4 | 1.8 | 0.52 (20) | 0.61 | rx_stat_peer_mom_out (0.64) | redundant | promising |
| [dx_analyst_down_drift](../alphas/dx_analyst_down_drift.md) | promising | 0.78 / 0.51 / 0.87 | yes | 2.4 | -1.8 | 2.4 | -0.59 (2) | 0.24 | rx_news_attn_gap21 (0.22) | net ≤ 0 | spiky |
| [dx_aday_beta_gate](../alphas/dx_aday_beta_gate.md) | promising | 0.76 / 0.72 / 0.79 | yes | 2.2 | 1.8 | 2.2 | -0.08 (2) | 0.21 | ix_rv_e_21 (-0.17) | net ≤ 0 | weak |
| [dx_cfo_surprise_10q](../alphas/dx_cfo_surprise_10q.md) | promising | 0.75 / 0.50 / 0.97 | no | 3.7 | 3.7 | 1.4 | 0.33 (20) | 0.31 | sue_rev (0.34) |  | promising |
| [dx_footprint_rev](../alphas/dx_footprint_rev.md) | promising | 0.73 / 0.59 / 0.84 | no | 4.4 | 4.4 | 2.0 | -0.39 (20) | 0.93 | rx_fund_rev1_sic_k10 (0.93) | redundant, net ≤ 0 | promising |
| [dx_ea_return_busy](../alphas/dx_ea_return_busy.md) | promising | 0.69 / 0.64 / 0.72 | no | 3.7 | 3.7 | 1.7 | -0.12 (0) | 1.00 | ea_return (1.00) | redundant, net ≤ 0 | promising |
| [dx_flow_explained_return](../alphas/dx_flow_explained_return.md) | promising | 0.68 / 0.64 / 0.72 | no | 4.3 | 4.3 | 2.0 | 0.42 (2) | 0.71 | mom_12_1 (0.74) | redundant | promising |
| [dx_spec_weekday_tilt](../alphas/dx_spec_weekday_tilt.md) | promising | 0.67 / 0.09 / 0.80 | yes | 2.0 | 2.2 | 2.0 | -3.04 (20) | 0.15 | rx_fund_pmom126_k50 (-0.06) | net ≤ 0 | weak |
| [dx_auction_horizon_rev](../alphas/dx_auction_horizon_rev.md) | promising | 0.67 / 0.57 / 0.81 | no | 3.6 | 3.6 | 1.9 | 0.11 (20) | 0.95 | rx_fund_rev1_sic_k10 (0.86) | redundant | promising |
| [dx_ea_resid_reaction](../alphas/dx_ea_resid_reaction.md) | promising | 0.66 / 0.05 / 0.95 | no | 4.2 | 4.2 | 2.3 | -0.31 (20) | 0.48 | ea_return (0.59) | net ≤ 0 | spiky |
| [dx_insider_sell_cluster](../alphas/dx_insider_sell_cluster.md) | promising | 0.65 / 0.30 / 0.94 | no | 2.2 | 2.2 | 1.1 | 0.26 (20) | 0.83 | trade_size (0.85) | redundant | promising |
| [dx_insider_sell_cluster_redact](../alphas/dx_insider_sell_cluster_redact.md) | promising | 0.64 / 0.28 / 0.90 | no | 2.2 | 2.2 | 1.2 | 0.24 (20) | 0.81 | trade_size (0.84) | redundant | promising |
| [dx_slot_momentum](../alphas/dx_slot_momentum.md) | promising | 0.63 / 0.57 / 0.70 | no | 3.0 | 3.0 | 1.8 | 0.53 (20) | 0.51 | tug_12m (-0.39) | redundant | promising |
| [dx_onvar_gated_rev](../alphas/dx_onvar_gated_rev.md) | promising | 0.62 / 0.32 / 0.83 | no | 4.2 | 4.2 | 1.7 | -0.45 (20) | 0.94 | rx_fund_rev1_sic_k10 (0.94) | redundant, net ≤ 0 | promising |
| [dx_dom_seasonality](../alphas/dx_dom_seasonality.md) | promising | 0.62 / 0.56 / 0.80 | no | 3.2 | 3.2 | 1.9 | -0.43 (20) | 0.26 | rx_fund_valgap_np_in (-0.32) | net ≤ 0 | spiky |
| [dx_intraday_delay_d_etf](../alphas/dx_intraday_delay_d_etf.md) | promising | 0.62 / 0.62 / 0.62 | no | 3.2 | 3.2 | 1.7 | 0.21 (5) | 0.49 | ix_oddlot_lvl (0.46) | 1 cell(s), not a full grid | promising |
| [dx_inst_persistence_flip](../alphas/dx_inst_persistence_flip.md) | promising | 0.60 / 0.42 / 0.69 | no | 3.0 | 3.0 | 1.6 | -0.05 (5) | 0.45 | mom_resid (0.39) | net ≤ 0 | promising |
| [dx_insider_silence](../alphas/dx_insider_silence.md) | promising | 0.58 / 0.49 / 0.84 | yes | 2.5 | -4.0 | 2.5 | 0.49 (5) | 0.25 | cash_prof (0.30) |  | robust |
| [dx_insider_silence_sw](../alphas/dx_insider_silence_sw.md) | promising | 0.57 / 0.40 / 0.75 | yes | 2.2 | -2.7 | 2.2 | 0.46 (5) | 0.28 | cash_prof (0.33) |  | robust |
| [dx_jev_news_drift](../alphas/dx_jev_news_drift.md) | promising | 0.57 / 0.19 / 1.30 | no | 2.7 | 2.7 | 0.9 | -0.50 (20) | 0.44 | mom_12_1 (0.52) | net ≤ 0 | weak |
| [dx_quiet_range_run](../alphas/dx_quiet_range_run.md) | promising | 0.54 / 0.08 / 1.01 | no | 3.6 | 3.6 | 1.7 | -0.93 (20) | 0.70 | ix_range_shock_e (0.68) | redundant, net ≤ 0 | dead |
| [dx_insider_sell_cluster_offer](../alphas/dx_insider_sell_cluster_offer.md) | promising | 0.52 / 0.32 / 0.87 | no | 2.2 | 2.2 | 1.1 | 0.25 (20) | 0.83 | trade_size (0.85) | redundant | promising |
| [dx_delay_gated_catchup_d_plain](../alphas/dx_delay_gated_catchup_d_plain.md) | promising | 0.52 / 0.52 / 0.52 | no | 2.0 | 2.0 | 1.3 | -1.31 (20) | 0.79 | rx_own_press_spread1 (0.79) | redundant, net ≤ 0, 1 cell(s), not a full grid | weak |
| [dx_vwap_twap_rev](../alphas/dx_vwap_twap_rev.md) | promising | 0.50 / 0.29 / 0.63 | no | 4.4 | 4.4 | 1.4 | -0.44 (20) | 0.21 | ix_retail_oib_1530_20 (-0.14) | net ≤ 0 | promising |
| [dx_svr_ex_retail](../alphas/dx_svr_ex_retail.md) | robust | 1.25 / 1.17 / 1.40 | no | 2.0 | 2.0 | 3.2 | 0.71 (20) | 0.32 | mom_on_12m (0.22) |  | robust |
| [dx_svr_slow](../alphas/dx_svr_slow.md) | robust | 1.24 / 1.10 / 1.37 | no | 1.8 | 1.8 | 3.2 | 0.77 (20) | 0.33 | mom_on_12m (0.26) |  | robust |
| [dx_attention_no_materiality](../alphas/dx_attention_no_materiality.md) | robust | 0.94 / 0.68 / 1.22 | no | 1.7 | 1.7 | 2.3 | -0.70 (20) | 0.67 | rx_own_press_spread1_sm (0.75) | redundant, net ≤ 0 | weak |
| [dx_acquirer_stock_deal](../alphas/dx_acquirer_stock_deal.md) | robust | 0.79 / 0.70 / 1.08 | yes | 1.9 | -1.6 | 1.9 | 0.51 (20) | 0.27 | rx_fund_pmom126_k50 (0.19) |  | robust |
| [dx_eightk_intensity](../alphas/dx_eightk_intensity.md) | robust | 0.77 / 0.44 / 1.06 | no | 0.8 | 0.8 | 1.2 | 0.02 (5) | 0.37 | cash_prof (0.40) |  | robust |
| [dx_insider_silence_thru_ea](../alphas/dx_insider_silence_thru_ea.md) | robust | 0.75 / 0.66 / 0.82 | yes | 1.9 | -3.5 | 1.9 | 0.34 (20) | 0.22 | cash_prof (0.27) |  | robust |
| [dx_insider_horizon](../alphas/dx_insider_horizon.md) | robust | 0.69 / 0.49 / 0.80 | yes | 1.9 | 2.4 | 1.9 | -0.10 (20) | 0.31 | mom_resid (-0.40) | net ≤ 0 | spiky |
| [dx_insider_sell_cluster_ev](../alphas/dx_insider_sell_cluster_ev.md) | robust | 0.62 / 0.56 / 0.95 | yes | 1.9 | 3.8 | 1.9 | -0.22 (20) | 0.19 | gross_prof (-0.10) | net ≤ 0 | promising |
| [dx_filing_day_copycat](../alphas/dx_filing_day_copycat.md) | robust | 0.61 / 0.49 / 0.77 | yes | 1.5 | 3.2 | 1.5 | 0.23 (20) | 0.14 | rx_event_guide_combo3_63 (0.10) |  | promising |
| [dx_pt_rev_mom](../alphas/dx_pt_rev_mom.md) | robust | 0.60 / 0.07 / 0.81 | yes | 1.7 | -1.5 | 1.7 | 0.56 (20) | 0.19 | abn_volume (0.16) |  | robust |
| [dx_gov_distress_score](../alphas/dx_gov_distress_score.md) | robust | 0.59 / 0.05 / 0.95 | yes | 1.7 | 0.1 | 1.7 | 0.55 (20) | 0.21 | rx_fund_pmom63_ops (0.13) |  | robust |
| [dx_competition_centrality](../alphas/dx_competition_centrality.md) | robust | 0.58 / 0.39 / 0.61 | no | 1.2 | 1.2 | 1.7 | 0.22 (0) | 0.40 | rx_fund_valgap_np_in (0.39) |  | robust |
| [dx_guide_own_drift](../alphas/dx_guide_own_drift.md) | robust | 0.58 / 0.44 / 0.62 | yes | 1.2 | 1.5 | 1.2 | -0.30 (20) | 0.25 | frog (0.32) | net ≤ 0 | spiky |
| [dx_recall_cluster](../alphas/dx_recall_cluster.md) | robust | 0.57 / 0.42 / 0.78 | no | -0.0 | -0.0 | 2.0 | 0.66 (2) | 0.20 | rx_event_eanews_newsbz25_252 (0.09) |  | robust |
| [dx_div_paydate_drip](../alphas/dx_div_paydate_drip.md) | robust | 0.56 / 0.40 / 0.59 | yes | 1.6 | 0.4 | 1.6 | -0.97 (20) | 0.19 | value_composite (-0.16) | net ≤ 0 | weak |
| [dx_jev_news_drift_short](../alphas/dx_jev_news_drift_short.md) | robust | 0.53 / 0.29 / 1.24 | yes | 1.0 | 3.0 | 1.0 | -0.47 (20) | 0.48 | mom_12_1 (0.55) | net ≤ 0 | weak |
| [dx_left_tail_mom](../alphas/dx_left_tail_mom.md) | robust | 0.52 / 0.42 / 0.61 | no | 1.8 | 1.8 | 1.2 | 0.04 (5) | 0.72 | ix_rv_e_21 (0.47) | redundant | spiky |
| [dx_ea_streak](../alphas/dx_ea_streak.md) | spiky | 0.49 / 0.30 / 0.60 | no | -1.2 | -1.2 | 1.8 | -0.14 (2) | 0.18 | sue (0.16) | net ≤ 0 | weak |
| [dx_dso_shock](../alphas/dx_dso_shock.md) | spiky | 0.49 / 0.13 / 0.58 | no | 2.7 | 2.7 | 1.6 | -0.04 (2) | 0.20 | ea_return (0.12) | net ≤ 0 | weak |
| [dx_fund_accel](../alphas/dx_fund_accel.md) | spiky | 0.49 / 0.07 / 0.74 | no | 2.6 | 2.6 | 2.0 | -0.63 (20) | 0.28 | sue (0.30) | net ≤ 0 | weak |
| [dx_insider_exercise_hold](../alphas/dx_insider_exercise_hold.md) | spiky | 0.48 / 0.32 / 0.63 | yes | 0.9 | -2.7 | 0.9 | -0.11 (2) | 0.33 | mom_12_1 (0.40) | net ≤ 0 | spiky |
| [dx_breadth_change](../alphas/dx_breadth_change.md) | spiky | 0.48 / 0.11 / 0.64 | no | 3.9 | 3.9 | 1.5 | 0.02 (20) | 0.43 | rx_event_inssell_own13f_63 (0.26) |  | spiky |
| [dx_buyback_intensity_infreq](../alphas/dx_buyback_intensity_infreq.md) | spiky | 0.48 / 0.32 / 0.71 | yes | 1.3 | -1.5 | 1.3 | 0.07 (20) | 0.49 | net_issuance (0.57) |  | spiky |
| [dx_goodwill_impairment_risk](../alphas/dx_goodwill_impairment_risk.md) | spiky | 0.47 / 0.33 / 0.56 | yes | 1.3 | 1.7 | 1.3 | 0.38 (10) | 0.77 | rx_fund_valgap_np_in (-0.80) | redundant | robust |
| [dx_qend_window_dressing](../alphas/dx_qend_window_dressing.md) | spiky | 0.45 / 0.18 / 0.69 | yes | 1.5 | 1.2 | 1.5 | -0.24 (0) | 0.15 | rx_fund_pmom12_1_k50 (-0.10) | net ≤ 0 | spiky |
| [dx_cfo_surprise_late10q](../alphas/dx_cfo_surprise_late10q.md) | spiky | 0.45 / 0.31 / 0.92 | yes | 1.3 | -0.2 | 1.3 | -0.38 (20) | 0.24 | rx_fund_valgap_np_in (-0.29) | net ≤ 0 | weak |
| [dx_acq_vs_organic_growth](../alphas/dx_acq_vs_organic_growth.md) | spiky | 0.42 / -0.16 / 0.72 | no | -0.6 | -0.6 | 0.6 | -0.24 (0) | 0.46 | asset_growth (0.55) | net ≤ 0 | spiky |
| [dx_delay_gated_catchup](../alphas/dx_delay_gated_catchup.md) | spiky | 0.42 / 0.27 / 0.58 | no | 1.5 | 1.5 | 1.1 | -1.22 (20) | 0.74 | rx_own_press_spread1 (0.76) | redundant, net ≤ 0 | weak |
| [dx_restatement_shadow](../alphas/dx_restatement_shadow.md) | spiky | 0.41 / 0.28 / 0.63 | yes | 0.7 | -2.1 | 0.7 | 0.14 (0) | 0.17 | hi52 (0.10) |  | spiky |
| [dx_tax_surprise](../alphas/dx_tax_surprise.md) | spiky | 0.41 / -0.03 / 0.88 | no | 3.7 | 3.7 | 1.2 | 0.03 (5) | 0.22 | sue_rev (0.28) |  | promising |
| [dx_customer_conc_change](../alphas/dx_customer_conc_change.md) | spiky | 0.41 / 0.07 / 0.71 | no | 1.8 | 1.8 | 2.0 | 0.50 (0) | 0.16 | rx_news_rev1_ewm2 (-0.08) |  | spiky |
| [dx_ea_surprise_high](../alphas/dx_ea_surprise_high.md) | spiky | 0.40 / 0.23 / 0.63 | no | -1.1 | -1.1 | 1.9 | -0.12 (2) | 0.18 | trade_size (0.16) | net ≤ 0 | spiky |
| [dx_ea_reaction_split](../alphas/dx_ea_reaction_split.md) | spiky | 0.40 / 0.28 / 0.73 | yes | 0.9 | 0.2 | 0.9 | -0.76 (20) | 0.21 | rx_sim_txt_rev10_o3 (-0.19) | net ≤ 0 | spiky |
| [dx_ftd_constraint](../alphas/dx_ftd_constraint.md) | spiky | 0.39 / 0.15 / 0.60 | no | 0.9 | 0.9 | 1.0 | 0.01 (20) | 0.32 | roe (0.23) |  | robust |
| [dx_stealth_restatement](../alphas/dx_stealth_restatement.md) | spiky | 0.38 / 0.10 / 0.83 | yes | 0.8 | 1.9 | 0.8 | 0.04 (20) | 0.21 | rx_fund_pmom12_1_macro (-0.10) |  | spiky |
| [dx_downside_tail_beta](../alphas/dx_downside_tail_beta.md) | spiky | 0.38 / 0.35 / 0.62 | no | 2.7 | 2.7 | 1.0 | 0.11 (20) | 0.42 | rx_stat_peer_mom_out (0.30) |  | spiky |
| [dx_credit_to_equity](../alphas/dx_credit_to_equity.md) | spiky | 0.37 / -0.20 / 0.65 | no | 0.9 | 0.9 | 1.0 | -1.01 (20) | 0.19 | rev_on_5d (-0.15) | net ≤ 0 | spiky |
| [dx_rf_change](../alphas/dx_rf_change.md) | spiky | 0.36 / -0.02 / 0.87 | no | 2.2 | 2.2 | 0.8 | 0.09 (2) | 0.19 | ix_oddlot_lvl (0.14) |  | promising |
| [dx_ea_surprise_opacity](../alphas/dx_ea_surprise_opacity.md) | spiky | 0.35 / 0.24 / 0.62 | no | -1.3 | -1.3 | 1.9 | -0.14 (2) | 0.18 | sue (0.15) | net ≤ 0 | weak |
| [dx_basket_footprint_rev](../alphas/dx_basket_footprint_rev.md) | spiky | 0.34 / 0.10 / 0.66 | no | 3.4 | 3.4 | 1.8 | -1.85 (20) | 0.20 | rx_stat_pcpeer_rev1 (0.17) | net ≤ 0 | promising |
| [dx_unexplained_text_change](../alphas/dx_unexplained_text_change.md) | spiky | 0.34 / 0.08 / 0.62 | no | 1.1 | 1.1 | 0.2 | -0.44 (20) | 0.18 | rx_event_comp_news_noeps (-0.11) | net ≤ 0 | weak |
| [dx_fin_event_score](../alphas/dx_fin_event_score.md) | spiky | 0.33 / 0.22 / 0.85 | yes | 1.1 | 1.0 | 1.1 | -0.09 (5) | 0.36 | mom_12_1 (-0.28) | net ≤ 0 | spiky |
| [dx_ea_cons_surprise](../alphas/dx_ea_cons_surprise.md) | spiky | 0.32 / 0.23 / 0.61 | no | -1.3 | -1.3 | 1.9 | -0.14 (2) | 0.18 | sue (0.15) | net ≤ 0 | weak |
| [dx_ea_concurrent_filing](../alphas/dx_ea_concurrent_filing.md) | spiky | 0.31 / 0.23 / 0.61 | no | -1.3 | -1.3 | 1.9 | -0.14 (2) | 0.18 | sue (0.15) | net ≤ 0 | weak |
| [dx_retail_herding_split](../alphas/dx_retail_herding_split.md) | spiky | 0.31 / 0.14 / 0.56 | no | 2.6 | 2.6 | 0.7 | -0.65 (20) | 0.19 | ix_pre_vol_shock5 (0.12) | net ≤ 0 | promising |
| [dx_latent_factor_mom](../alphas/dx_latent_factor_mom.md) | spiky | 0.29 / 0.07 / 0.53 | no | 3.5 | 3.5 | 1.5 | -0.09 (10) | 0.54 | rx_fund_pmom12_1_k50 (0.54) | redundant, net ≤ 0 | weak |
| [dx_hi52_cross_event](../alphas/dx_hi52_cross_event.md) | spiky | 0.28 / -0.02 / 0.66 | yes | 0.8 | 0.2 | 0.8 | 0.08 (20) | 0.27 | abn_volume (0.22) |  | robust |
| [dx_analyst_coaction_graph](../alphas/dx_analyst_coaction_graph.md) | spiky | 0.28 / 0.18 / 0.57 | no | -0.7 | -0.7 | 0.6 | -0.65 (20) | 0.44 | rx_news_peerrev21_skip1 (-0.46) | net ≤ 0 | dead |
| [dx_insider_opportunistic](../alphas/dx_insider_opportunistic.md) | spiky | 0.28 / 0.07 / 0.51 | yes | 1.0 | 2.3 | 1.0 | -0.59 (20) | 0.43 | mom_resid (-0.51) | net ≤ 0 | dead |
| [dx_uncertainty_beta](../alphas/dx_uncertainty_beta.md) | spiky | 0.25 / -0.26 / 0.56 | no | 1.6 | 1.6 | 0.8 | 0.17 (20) | 0.23 | bab (0.09) |  | spiky |
| [dx_jev_mat_reversal](../alphas/dx_jev_mat_reversal.md) | spiky | 0.25 / -0.01 / 0.84 | yes | 0.9 | -0.7 | 0.9 | -0.59 (20) | 0.48 | rev_1d (0.57) | net ≤ 0 | robust |
| [dx_ea_nowcast_links](../alphas/dx_ea_nowcast_links.md) | spiky | 0.24 / -0.11 / 0.55 | yes | 1.6 | -1.0 | 1.6 | -0.61 (2) | 0.19 | ebit_ev (-0.17) | net ≤ 0 | dead |
| [dx_innov_efficiency](../alphas/dx_innov_efficiency.md) | spiky | 0.23 / -0.19 / 0.55 | no | 0.8 | 0.8 | 1.3 | 0.15 (0) | 0.22 | cash_prof (0.16) |  | spiky |
| [dx_inventory_composition](../alphas/dx_inventory_composition.md) | spiky | 0.18 / 0.06 / 0.63 | no | 1.8 | 1.8 | 0.5 | -0.15 (20) | 0.22 | rx_fund_valgap_np_in (-0.14) | net ≤ 0 | spiky |
| [dx_nowcast_cyclical](../alphas/dx_nowcast_cyclical.md) | spiky | 0.17 / 0.04 / 0.82 | no | -0.0 | -0.0 | 0.4 | -0.46 (5) | 0.20 | rx_stat_peer_mom_out (0.14) | net ≤ 0 | spiky |
| [dx_news_sent_mom](../alphas/dx_news_sent_mom.md) | spiky | 0.09 / -0.08 / 0.74 | no | 3.3 | 3.3 | 0.3 | -0.73 (20) | 0.49 | sue_rev (0.49) | net ≤ 0 | dead |
| [dx_mda_tone_chg](../alphas/dx_mda_tone_chg.md) | spiky | 0.04 / -0.10 / 0.68 | no | 1.6 | 1.6 | 0.2 | -0.74 (5) | 0.25 | mom_resid (0.27) | net ≤ 0 | dead |
| [dx_slot_momentum_d_mid](../alphas/dx_slot_momentum_d_mid.md) | weak | 0.42 / 0.42 / 0.42 | no | 3.0 | 3.0 | 1.1 | 0.09 (20) | 0.78 | mom_id_12m (0.80) | redundant, 1 cell(s), not a full grid | weak |
| [dx_cfo_exit_abrupt](../alphas/dx_cfo_exit_abrupt.md) | weak | 0.41 / 0.34 / 0.42 | yes | 1.1 | 1.2 | 1.1 | 0.24 (5) | 0.18 | mom_12_1 (0.15) |  | spiky |
| [dx_dom_seasonality_d_demean](../alphas/dx_dom_seasonality_d_demean.md) | weak | 0.39 / 0.39 / 0.39 | no | 1.2 | 1.2 | 1.1 | -3.74 (20) | 0.16 | rx_fund_pmom12_1_in_k25 (-0.07) | net ≤ 0, 1 cell(s), not a full grid | dead |
| [dx_div_change_drift](../alphas/dx_div_change_drift.md) | weak | 0.33 / 0.32 / 0.35 | yes | 1.0 | -1.6 | 1.0 | -0.03 (10) | 0.24 | mom_on_12m (0.19) | net ≤ 0 | weak |
| [dx_index_share_rebal](../alphas/dx_index_share_rebal.md) | weak | 0.32 / 0.28 / 0.46 | yes | 0.8 | 1.6 | 0.8 | -0.34 (10) | 0.21 | rev_on_5d (0.09) | net ≤ 0 | spiky |
| [dx_runway_offering_risk](../alphas/dx_runway_offering_risk.md) | weak | 0.30 / 0.16 / 0.45 | yes | 1.3 | -3.3 | 1.3 | 0.35 (20) | 0.27 | cash_prof (0.20) |  | robust |
| [dx_legal_shock_drift](../alphas/dx_legal_shock_drift.md) | weak | 0.30 / 0.10 / 0.43 | yes | 0.8 | -1.8 | 0.8 | 0.03 (5) | 0.21 | trade_size (0.15) |  | spiky |
| [dx_nef_xbrl](../alphas/dx_nef_xbrl.md) | weak | 0.29 / 0.21 / 0.32 | no | 2.1 | 2.1 | 0.8 | 0.05 (20) | 0.63 | net_issuance (0.68) | redundant | weak |
| [dx_moat_persistence](../alphas/dx_moat_persistence.md) | weak | 0.28 / 0.14 / 0.36 | no | 3.1 | 3.1 | 0.9 | 0.03 (2) | 0.47 | roe (0.42) |  | weak |
| [dx_abs_retail_imbalance](../alphas/dx_abs_retail_imbalance.md) | weak | 0.27 / 0.14 / 0.41 | no | 1.6 | 1.6 | 0.5 | -0.01 (20) | 0.52 | ix_rv_e_21 (0.35) | redundant, net ≤ 0 | weak |
| [dx_intraday_delay](../alphas/dx_intraday_delay.md) | weak | 0.26 / 0.05 / 0.48 | no | 3.0 | 3.0 | 1.4 | 0.19 (10) | 0.53 | ix_oddlot_lvl (0.48) | redundant | spiky |
| [dx_fda_approval_drift](../alphas/dx_fda_approval_drift.md) | weak | 0.24 / -0.18 / 0.25 | yes | 0.7 | -0.7 | 0.7 | -0.05 (5) | 0.16 | rx_fund_pmom12_1_sic_k25_xown (0.14) | net ≤ 0 | spiky |
| [dx_wiki_pre_earnings](../alphas/dx_wiki_pre_earnings.md) | weak | 0.24 / 0.21 / 0.47 | no | 5.4 | 5.4 | 0.7 | -0.29 (20) | 0.86 | sue (0.91) | redundant, net ≤ 0 | weak |
| [dx_fomc_cycle_xs](../alphas/dx_fomc_cycle_xs.md) | weak | 0.24 / 0.20 / 0.32 | no | 0.3 | 0.3 | 0.6 | -0.81 (0) | 0.17 | ix_ofi_last30_5 (0.07) | net ≤ 0 | weak |
| [dx_macro_shock_diffusion](../alphas/dx_macro_shock_diffusion.md) | weak | 0.23 / -0.56 / 0.38 | no | 0.2 | 0.2 | 0.6 | -1.07 (20) | 0.28 | rx_own_press_spread1_sm (-0.30) | net ≤ 0 | dead |
| [dx_insider_buy_drift_sw](../alphas/dx_insider_buy_drift_sw.md) | weak | 0.23 / 0.02 / 0.42 | yes | 1.0 | 3.5 | 1.0 | -0.06 (20) | 0.20 | mom_resid (-0.22) | net ≤ 0 | weak |
| [dx_trial_quiet_termination](../alphas/dx_trial_quiet_termination.md) | weak | 0.23 / 0.19 / 0.43 | yes | 1.1 | 2.6 | 1.1 | 0.27 (0) | 0.12 | clv_5d (-0.08) |  | weak |
| [dx_exp_idio_skew](../alphas/dx_exp_idio_skew.md) | weak | 0.23 / 0.13 / 0.38 | no | 1.6 | 1.6 | 0.6 | -0.08 (20) | 0.44 | rx_stat_peer_mom (0.41) | net ≤ 0 | weak |
| [dx_benchmark_intensity](../alphas/dx_benchmark_intensity.md) | weak | 0.23 / 0.14 / 0.48 | no | -0.6 | -0.6 | 0.7 | -0.13 (5) | 0.31 | mom_12_1 (-0.33) | net ≤ 0 | spiky |
| [dx_device_clearance_flow](../alphas/dx_device_clearance_flow.md) | weak | 0.22 / -0.08 / 0.38 | no | -0.4 | -0.4 | -0.2 | -0.23 (20) | 0.17 | gross_prof (-0.07) | net ≤ 0 | weak |
| [dx_info_day_momentum](../alphas/dx_info_day_momentum.md) | weak | 0.22 / 0.17 / 0.39 | no | -0.2 | -0.2 | 1.0 | 0.05 (20) | 0.68 | frog (0.69) | redundant | weak |
| [dx_salience_tk](../alphas/dx_salience_tk.md) | weak | 0.21 / -0.02 / 0.41 | no | 1.9 | 1.9 | 1.0 | -0.11 (20) | 0.81 | rev_21d (0.84) | redundant, net ≤ 0 | spiky |
| [dx_hf_liquidity_shock](../alphas/dx_hf_liquidity_shock.md) | weak | 0.21 / 0.10 / 0.31 | no | 2.9 | 2.9 | 0.6 | 0.10 (20) | 0.90 | amihud_chg (-0.90) | redundant | weak |
| [dx_insider_trait](../alphas/dx_insider_trait.md) | weak | 0.21 / -0.36 / 0.41 | yes | 1.1 | -1.4 | 1.1 | -0.62 (2) | 0.18 | sue_rev (0.11) | net ≤ 0 | dead |
| [dx_insider_buy_drift](../alphas/dx_insider_buy_drift.md) | weak | 0.20 / -0.17 / 0.30 | yes | 0.7 | 2.9 | 0.7 | -0.15 (10) | 0.22 | mom_resid (-0.25) | net ≤ 0 | weak |
| [dx_insider_hedge](../alphas/dx_insider_hedge.md) | weak | 0.19 / 0.10 / 0.24 | yes | 0.3 | -0.6 | 0.3 | 0.04 (10) | 0.19 | gross_prof (-0.13) |  | weak |
| [dx_si_dtc](../alphas/dx_si_dtc.md) | weak | 0.19 / -0.16 / 0.30 | no | -1.0 | -1.0 | 0.5 | -0.21 (0) | 0.27 | roe (0.15) | net ≤ 0 | weak |
| [dx_best_ideas_conviction](../alphas/dx_best_ideas_conviction.md) | weak | 0.18 / 0.03 / 0.28 | no | 0.4 | 0.4 | 0.4 | -0.15 (5) | 0.58 | value_composite (-0.60) | redundant, net ≤ 0 | weak |
| [dx_nongaap_gap](../alphas/dx_nongaap_gap.md) | weak | 0.18 / 0.08 / 0.40 | no | 1.1 | 1.1 | 1.1 | -0.01 (0) | 0.45 | rx_fund_valgap_np_in (-0.31) | net ≤ 0 | weak |
| [dx_seasonal_reversal](../alphas/dx_seasonal_reversal.md) | weak | 0.18 / -0.34 / 0.37 | no | -1.4 | -1.4 | 0.4 | -0.39 (5) | 0.67 | rx_fund_valgap_np_in (0.61) | redundant, net ≤ 0 | weak |
| [dx_jev_stale_fade](../alphas/dx_jev_stale_fade.md) | weak | 0.18 / 0.06 / 0.45 | yes | 0.2 | -0.3 | 0.2 | -0.65 (20) | 0.17 | rx_fund_rev1_sic_k10 (0.14) | net ≤ 0 | spiky |
| [dx_btd_quality](../alphas/dx_btd_quality.md) | weak | 0.18 / 0.11 / 0.34 | no | -0.1 | -0.1 | 0.7 | 0.08 (2) | 0.39 | ebit_ev (-0.46) |  | spiky |
| [dx_reporting_opacity](../alphas/dx_reporting_opacity.md) | weak | 0.18 / 0.08 / 0.28 | no | 2.1 | 2.1 | 0.8 | -0.10 (2) | 0.48 | value_composite (-0.54) | net ≤ 0 | weak |
| [dx_semibeta_spread](../alphas/dx_semibeta_spread.md) | weak | 0.16 / 0.05 / 0.40 | no | 1.1 | 1.1 | 0.1 | -0.25 (20) | 0.52 | rev_id_21d (0.25) | redundant, net ≤ 0 | weak |
| [dx_ma_distance](../alphas/dx_ma_distance.md) | weak | 0.16 / -0.18 / 0.37 | no | 2.9 | 2.9 | 0.4 | 0.17 (20) | 0.97 | trade_size (0.93) | redundant | weak |
| [dx_bac_smax](../alphas/dx_bac_smax.md) | weak | 0.16 / 0.06 / 0.22 | no | 0.7 | 0.7 | 0.2 | -0.06 (20) | 0.76 | value_composite (-0.73) | redundant, net ≤ 0 | weak |
| [dx_release_window_catchup](../alphas/dx_release_window_catchup.md) | weak | 0.16 / -0.11 / 0.41 | yes | 1.3 | 2.2 | 1.3 | -0.49 (20) | 0.35 | rev_1d (0.39) | net ≤ 0 | weak |
| [dx_coverage_change](../alphas/dx_coverage_change.md) | weak | 0.16 / -0.28 / 0.29 | no | -1.1 | -1.1 | 0.8 | -0.56 (2) | 0.24 | frog (0.23) | net ≤ 0 | dead |
| [dx_dod_award_surprise](../alphas/dx_dod_award_surprise.md) | weak | 0.16 / 0.04 / 0.28 | no | 0.5 | 0.5 | 0.3 | -0.30 (20) | 0.16 | accruals (0.11) | net ≤ 0 | dead |
| [dx_div_raise_miss](../alphas/dx_div_raise_miss.md) | weak | 0.15 / 0.02 / 0.18 | yes | 0.5 | 0.1 | 0.5 | -0.36 (10) | 0.25 | rx_event_inssell_own13f_63 (0.28) | net ≤ 0 | weak |
| [dx_hidden_liabilities](../alphas/dx_hidden_liabilities.md) | weak | 0.14 / 0.09 / 0.36 | no | 2.4 | 2.4 | 0.3 | -0.00 (20) | 0.80 | value_composite (-0.80) | redundant, net ≤ 0 | weak |
| [dx_common_blockholder](../alphas/dx_common_blockholder.md) | weak | 0.13 / -0.05 / 0.32 | no | 0.9 | 0.9 | 0.4 | -0.34 (20) | 0.22 | rx_own_press_peer21_orth (0.28) | net ≤ 0 | weak |
| [dx_vol_of_vol](../alphas/dx_vol_of_vol.md) | weak | 0.13 / -0.08 / 0.45 | no | 0.2 | 0.2 | -0.2 | -0.72 (20) | 0.40 | abn_trades (0.26) | net ≤ 0 | weak |
| [dx_filing_lag_chg](../alphas/dx_filing_lag_chg.md) | weak | 0.12 / -0.01 / 0.33 | no | 2.3 | 2.3 | -0.0 | -0.28 (20) | 0.21 | sue_rev (0.24) | net ≤ 0 | weak |
| [dx_congress_cluster](../alphas/dx_congress_cluster.md) | weak | 0.12 / -0.18 / 0.23 | yes | 0.7 | -0.4 | 0.7 | -0.13 (10) | 0.20 | ix_oddlot_lvl (-0.12) | net ≤ 0 | weak |
| [dx_gov_dependency](../alphas/dx_gov_dependency.md) | weak | 0.10 / -0.20 / 0.46 | yes | -0.6 | -3.0 | -0.6 | -0.56 (0) | 0.45 | rx_fund_valgap_np_in (0.48) | net ≤ 0 | weak |
| [dx_ea_premium_pred](../alphas/dx_ea_premium_pred.md) | weak | 0.10 / 0.03 / 0.17 | yes | 0.1 | -0.8 | 0.1 | -1.05 (2) | 0.17 | ix_trf_chg1 (0.11) | net ≤ 0 | weak |
| [dx_short_news_day](../alphas/dx_short_news_day.md) | weak | 0.10 / -0.07 / 0.36 | no | 0.8 | 0.8 | 0.3 | -0.61 (20) | 0.22 | rx_event_guide_tnic3_63 (0.13) | net ≤ 0 | weak |
| [dx_own_13f_options](../alphas/dx_own_13f_options.md) | weak | 0.09 / -0.08 / 0.20 | no | -4.1 | -4.1 | 0.6 | 0.00 (20) | 0.35 | mom_id_12m (-0.34) |  | weak |
| [dx_short_term_inst_flow](../alphas/dx_short_term_inst_flow.md) | weak | 0.09 / -0.23 / 0.26 | no | -0.2 | -0.2 | 0.3 | -0.13 (20) | 0.27 | amihud_chg (-0.22) | net ≤ 0 | weak |
| [dx_rival_deal_spillover](../alphas/dx_rival_deal_spillover.md) | weak | 0.09 / -0.06 / 0.14 | yes | -0.2 | 0.3 | -0.2 | -0.50 (20) | 0.20 | rx_stat_peer_mom (0.10) | net ≤ 0 | weak |
| [dx_ea_winner_runup](../alphas/dx_ea_winner_runup.md) | weak | 0.09 / -0.17 / 0.09 | yes | -0.4 | -0.7 | -0.4 | -0.58 (5) | 0.18 | rx_event_ea_own13f_pre (0.20) | net ≤ 0 | dead |
| [dx_org_capital](../alphas/dx_org_capital.md) | weak | 0.06 / -0.18 / 0.27 | no | 0.1 | 0.1 | 0.7 | 0.05 (20) | 0.48 | gross_prof (0.35) |  | weak |
| [dx_mp_exposure_premium](../alphas/dx_mp_exposure_premium.md) | weak | 0.05 / -0.20 / 0.15 | no | -0.4 | -0.4 | 0.3 | -0.14 (20) | 0.27 | value_composite (0.21) | net ≤ 0 | weak |
| [dx_vix_vov_beta](../alphas/dx_vix_vov_beta.md) | weak | 0.04 / -0.10 / 0.17 | no | 1.2 | 1.2 | 0.1 | -0.09 (20) | 0.47 | ivol (0.26) | net ≤ 0 | weak |
| [dx_overnight_var_share](../alphas/dx_overnight_var_share.md) | weak | 0.04 / -0.16 / 0.18 | no | -2.7 | -2.7 | 0.1 | -0.52 (5) | 0.42 | ix_rv_e_21 (0.37) | net ≤ 0 | dead |
| [dx_sp500_event_path](../alphas/dx_sp500_event_path.md) | weak | 0.04 / -0.20 / 0.06 | yes | -0.5 | 1.1 | -0.5 | 0.25 (10) | 0.24 | rx_event_ea_sicall_fade5 (0.13) |  | weak |
| [dx_activism_threat](../alphas/dx_activism_threat.md) | weak | 0.04 / -0.20 / 0.28 | yes | 0.7 | 0.6 | 0.7 | 0.13 (20) | 0.18 | rx_sim_rd_mom12_1 (-0.15) |  | weak |
| [dx_hf_qend_mark](../alphas/dx_hf_qend_mark.md) | weak | 0.04 / -0.24 / 0.25 | yes | 0.6 | -0.2 | 0.6 | -0.65 (2) | 0.21 | rx_sim_rd_mom12_1 (-0.10) | net ≤ 0 | dead |
| [dx_insider_plan_redflag](../alphas/dx_insider_plan_redflag.md) | weak | 0.04 / -0.27 / 0.33 | yes | 0.1 | 1.1 | 0.1 | -0.30 (2) | 0.23 | mom_id_12m (-0.20) | net ≤ 0 | dead |
| [dx_slot_momentum_d_on](../alphas/dx_slot_momentum_d_on.md) | weak | 0.03 / 0.03 / 0.03 | no | 2.8 | 2.8 | 0.1 | -0.32 (2) | 0.93 | mom_on_12m (0.94) | redundant, net ≤ 0, 1 cell(s), not a full grid | weak |
| [dx_ea_seasonality](../alphas/dx_ea_seasonality.md) | weak | 0.03 / -0.20 / 0.17 | yes | -0.1 | -0.2 | -0.1 | -0.64 (20) | 0.13 | rx_supply_comptext_sprev1 (-0.11) | net ≤ 0 | weak |
| [dx_opex_stickiness](../alphas/dx_opex_stickiness.md) | weak | 0.02 / -0.02 / 0.32 | no | -0.9 | -0.9 | 0.0 | -0.36 (2) | 0.21 | value_composite (-0.21) | net ≤ 0 | weak |
| [dx_implied_covering](../alphas/dx_implied_covering.md) | weak | 0.01 / -0.32 / 0.12 | no | 0.9 | 0.9 | 0.3 | -0.13 (20) | 0.26 | ix_rv_e_21 (-0.21) | net ≤ 0 | weak |
| [dx_jump_drift_d_on](../alphas/dx_jump_drift_d_on.md) | weak | 0.01 / 0.01 / 0.01 | no | 1.3 | 1.3 | 0.0 | -0.63 (20) | 0.59 | ea_return (0.58) | redundant, net ≤ 0, 1 cell(s), not a full grid | dead |
| [dx_ccc_spread](../alphas/dx_ccc_spread.md) | weak | 0.01 / -0.18 / 0.25 | no | 0.3 | 0.3 | 0.2 | -0.14 (2) | 0.24 | ix_oddlot_lvl (-0.11) | net ≤ 0 | weak |
| [dx_gm_surprise](../alphas/dx_gm_surprise.md) | weak | 0.01 / -0.19 / 0.25 | yes | -0.5 | 0.6 | -0.5 | -0.51 (20) | 0.32 | mom_12_1 (0.42) | net ≤ 0 | weak |
| [dx_short_pre_ea](../alphas/dx_short_pre_ea.md) | weak | 0.00 / -0.17 / 0.19 | yes | 0.0 | -1.2 | 0.0 | -0.91 (20) | 0.18 | rx_event_ea_sicall_fade5 (0.08) | net ≤ 0 | dead |
| [dx_ea_overdue](../alphas/dx_ea_overdue.md) | dead | -0.01 / -0.02 / 0.28 | yes | -0.0 | 0.9 | -0.0 | -0.15 (20) | 0.20 | rx_event_ea_tnic3_pre (0.08) | net ≤ 0 | spiky |
| [dx_tax_loss_owner_calendar](../alphas/dx_tax_loss_owner_calendar.md) | dead | -0.01 / -0.22 / 0.23 | yes | -0.3 | -1.0 | -0.3 | -0.33 (10) | 0.16 | droa (-0.07) | net ≤ 0 | dead |
| [dx_new_exec_first_buy](../alphas/dx_new_exec_first_buy.md) | dead | -0.02 / -0.46 / -0.00 | yes | -0.0 | 0.6 | -0.0 | -0.14 (0) | 0.17 | gross_prof (-0.12) | net ≤ 0 | dead |
| [dx_tom_cash_reversal](../alphas/dx_tom_cash_reversal.md) | dead | -0.02 / -0.14 / 0.25 | yes | -0.2 | 1.0 | -0.2 | -0.72 (20) | 0.17 | rx_sim_txt_leadlag (-0.09) | net ≤ 0 | robust |
| [dx_def_rev_growth](../alphas/dx_def_rev_growth.md) | dead | -0.02 / -0.32 / 0.44 | no | -1.1 | -1.1 | -0.2 | -0.03 (20) | 0.44 | sue_rev (-0.54) | net ≤ 0 | weak |
| [dx_fx_sales_shock](../alphas/dx_fx_sales_shock.md) | dead | -0.04 / -0.21 / 0.14 | no | 1.2 | 1.2 | 0.4 | -0.37 (5) | 0.22 | rx_fund_pmom12_1_k50 (0.20) | net ≤ 0 | weak |
| [dx_buyback_with_insider_selling](../alphas/dx_buyback_with_insider_selling.md) | dead | -0.05 / -0.69 / -0.00 | no | -3.6 | -3.6 | -0.0 | -0.58 (0) | 0.33 | mom_resid (-0.34) | net ≤ 0 | dead |
| [dx_short_utilisation](../alphas/dx_short_utilisation.md) | dead | -0.06 / -0.19 / 0.08 | no | -1.1 | -1.1 | 0.1 | -0.17 (0) | 0.40 | value_composite (0.36) | net ≤ 0 | dead |
| [dx_ea_rev_eps_concord](../alphas/dx_ea_rev_eps_concord.md) | dead | -0.06 / -0.20 / 0.13 | yes | -0.5 | 2.4 | -0.5 | -0.21 (20) | 0.23 | sue_rev (0.28) | net ≤ 0 | spiky |
| [dx_pt_implied_ret](../alphas/dx_pt_implied_ret.md) | dead | -0.06 / -0.15 / 0.28 | no | -1.6 | -1.6 | -0.1 | -0.41 (2) | 0.89 | hi52 (-0.89) | redundant, net ≤ 0 | dead |
| [dx_news_sent_mom_ev](../alphas/dx_news_sent_mom_ev.md) | dead | -0.07 / -0.36 / 0.08 | no | 2.7 | 2.7 | 0.2 | -0.81 (20) | 0.50 | mom_12_1 (0.52) | redundant, net ≤ 0 | dead |
| [dx_mood_beta](../alphas/dx_mood_beta.md) | dead | -0.07 / -0.21 / 0.24 | yes | -0.6 | 0.8 | -0.6 | -2.28 (20) | 0.15 | rx_event_inssell_own13f_63 (0.08) | net ≤ 0 | weak |
| [dx_payout_funding_gap](../alphas/dx_payout_funding_gap.md) | dead | -0.08 / -0.30 / 0.03 | yes | -0.5 | 0.4 | -0.5 | -0.39 (20) | 0.32 | cash_prof (0.30) | net ≤ 0 | dead |
| [dx_wiki_demand_trend](../alphas/dx_wiki_demand_trend.md) | dead | -0.08 / -0.15 / 0.15 | no | 1.5 | 1.5 | -0.0 | -0.20 (20) | 0.20 | asset_growth (-0.21) | net ≤ 0 | dead |
| [dx_feb_13g_dump](../alphas/dx_feb_13g_dump.md) | dead | -0.09 / -0.14 / 0.05 | yes | -0.1 | 1.5 | -0.1 | -0.46 (20) | 0.21 | rx_stat_peer_mom_out (-0.15) | net ≤ 0 | dead |
| [dx_penny_beat_quality](../alphas/dx_penny_beat_quality.md) | dead | -0.09 / -0.19 / -0.02 | yes | -0.3 | 3.6 | -0.3 | -0.31 (20) | 0.28 | accruals (0.31) | net ≤ 0 | weak |
| [dx_val_allowance_release](../alphas/dx_val_allowance_release.md) | dead | -0.10 / -0.92 / -0.06 | no | -2.6 | -2.6 | -2.7 | -0.80 (20) | 0.22 | ebit_ev (0.18) | net ≤ 0 | dead |
| [dx_short_report_drift](../alphas/dx_short_report_drift.md) | dead | -0.11 / -0.30 / 0.46 | yes | -0.3 | -2.2 | -0.3 | 0.46 (20) | 0.16 | rx_fund_pmom12_1_in_k25_xown (0.10) |  | spiky |
| [dx_conf_reveal](../alphas/dx_conf_reveal.md) | dead | -0.12 / -0.20 / 0.06 | no | 1.8 | 1.8 | 0.2 | -0.21 (10) | 0.43 | value_composite (0.47) | net ≤ 0 | dead |
| [dx_debt_maturity_wall](../alphas/dx_debt_maturity_wall.md) | dead | -0.13 / -0.31 / -0.02 | yes | -0.5 | -1.7 | -0.5 | -0.25 (20) | 0.20 | ix_oddlot_lvl (0.11) | net ≤ 0 | dead |
| [dx_tenk_filing_drift](../alphas/dx_tenk_filing_drift.md) | dead | -0.13 / -0.24 / 0.01 | yes | -0.3 | -0.1 | -0.3 | -0.42 (5) | 0.18 | bab (-0.10) | net ≤ 0 | dead |
| [dx_buyback_announce_cond](../alphas/dx_buyback_announce_cond.md) | dead | -0.15 / -0.29 / 0.28 | yes | -0.7 | -1.2 | -0.7 | -0.52 (20) | 0.24 | mom_ind_12_1 (-0.25) | net ≤ 0 | dead |
| [dx_employee_exercise](../alphas/dx_employee_exercise.md) | dead | -0.16 / -0.23 / -0.11 | no | -1.2 | -1.2 | -0.4 | -0.23 (20) | 0.49 | value_composite (0.50) | net ≤ 0 | weak |
| [dx_reserve_release](../alphas/dx_reserve_release.md) | dead | -0.17 / -0.57 / 0.25 | no | -1.2 | -1.2 | 0.7 | 0.02 (20) | 0.19 | droa (-0.16) |  | dead |
| [dx_segment_mix_shift](../alphas/dx_segment_mix_shift.md) | dead | -0.18 / -0.65 / 0.10 | no | -0.5 | -0.5 | -0.4 | -0.07 (2) | 0.17 | rx_news_rev2 (0.09) | net ≤ 0 | weak |
| [dx_fomc_constrained_lag](../alphas/dx_fomc_constrained_lag.md) | dead | -0.19 / -0.29 / 0.01 | yes | -0.7 | -1.4 | -0.7 | -0.55 (2) | 0.15 | rx_event_shock_newsbz_1 (0.07) | net ≤ 0 | dead |
| [dx_vshape_overhang](../alphas/dx_vshape_overhang.md) | dead | -0.19 / -0.24 / 0.02 | no | 1.9 | 1.9 | -0.6 | 0.03 (20) | 0.28 | hi52 (0.34) |  | weak |
| [dx_arb_net_position](../alphas/dx_arb_net_position.md) | dead | -0.20 / -0.29 / -0.12 | no | -0.5 | -0.5 | -0.7 | -0.45 (20) | 0.23 | frog (0.20) | net ≤ 0 | dead |
| [dx_jump_drift](../alphas/dx_jump_drift.md) | dead | -0.20 / -0.35 / 0.02 | no | 0.2 | 0.2 | -0.3 | -0.67 (20) | 0.52 | ea_return (0.53) | redundant, net ≤ 0 | dead |
| [dx_gov_obligation_growth](../alphas/dx_gov_obligation_growth.md) | dead | -0.21 / -0.48 / -0.11 | no | n/a | n/a | -1.0 | -0.49 (2) | 0.16 | rx_event_eanews_tnic3_42 (-0.06) | net ≤ 0 | dead |
| [dx_generic_entry_anda](../alphas/dx_generic_entry_anda.md) | dead | -0.22 / -0.42 / 0.04 | yes | -1.1 | 1.4 | -1.1 | -0.37 (10) | 0.16 | rx_fund_valgap_np_in (-0.19) | net ≤ 0 | dead |
| [dx_secondary_supply_recovery](../alphas/dx_secondary_supply_recovery.md) | dead | -0.22 / -0.33 / -0.06 | yes | -0.9 | -0.3 | -0.9 | -0.91 (20) | 0.13 | bab (0.08) | net ≤ 0 | dead |
| [dx_unfilled_gap_drift](../alphas/dx_unfilled_gap_drift.md) | dead | -0.24 / -0.38 / 0.14 | no | -0.6 | -0.6 | -1.0 | -0.92 (20) | 0.79 | rx_own_press_hiturn_spread21 (-0.75) | redundant, net ≤ 0 | dead |
| [dx_two_hop_peers](../alphas/dx_two_hop_peers.md) | dead | -0.24 / -0.33 / -0.13 | no | -0.8 | -0.8 | -0.8 | -0.73 (10) | 0.31 | rx_sim_risk_mom126 (0.29) | net ≤ 0 | dead |
| [dx_pr_template_break](../alphas/dx_pr_template_break.md) | dead | -0.25 / -0.33 / 0.50 | no | 0.9 | 0.9 | -0.6 | -0.96 (20) | 0.21 | rx_fund_valgap_np_in (-0.14) | net ≤ 0 | dead |
| [dx_sp500_queue](../alphas/dx_sp500_queue.md) | dead | -0.25 / -0.56 / -0.22 | yes | -0.7 | -2.4 | -0.7 | -0.23 (20) | 0.16 | rx_news_peerrev21_skip1 (0.11) | net ≤ 0 | dead |
| [dx_roic_reinvestment](../alphas/dx_roic_reinvestment.md) | dead | -0.26 / -0.46 / 0.19 | no | 1.1 | 1.1 | -1.3 | -0.77 (0) | 0.37 | asset_growth (-0.30) | net ≤ 0 | dead |
| [dx_jump_drift_d_id](../alphas/dx_jump_drift_d_id.md) | dead | -0.28 / -0.28 / -0.28 | no | -3.1 | -3.1 | -0.8 | -0.70 (20) | 0.20 | ix_rskew_f_21 (-0.15) | net ≤ 0, 1 cell(s), not a full grid | dead |
| [dx_secondary_holder_sale](../alphas/dx_secondary_holder_sale.md) | dead | -0.30 / -0.40 / -0.14 | yes | -1.2 | 1.0 | -1.2 | -0.33 (20) | 0.19 | mom_12_1 (-0.17) | net ≤ 0 | dead |
| [dx_peer_short_flow](../alphas/dx_peer_short_flow.md) | dead | -0.32 / -0.63 / -0.11 | no | -2.1 | -2.1 | -1.0 | -0.59 (20) | 0.18 | mom_ind_1m (0.09) | net ≤ 0 | weak |
| [dx_emp_growth_text](../alphas/dx_emp_growth_text.md) | dead | -0.32 / -0.69 / -0.13 | no | -1.1 | -1.1 | -0.3 | -0.49 (0) | 0.34 | sue_rev (-0.43) | net ≤ 0 | dead |
| [dx_activist_13d_drift](../alphas/dx_activist_13d_drift.md) | dead | -0.35 / -0.55 / -0.16 | yes | -1.1 | 0.7 | -1.1 | -0.58 (2) | 0.17 | cash_prof (-0.12) | net ≤ 0 | dead |
| [dx_abtone_pr](../alphas/dx_abtone_pr.md) | dead | -0.36 / -0.64 / -0.28 | no | -1.3 | -1.3 | -1.0 | -0.55 (20) | 0.35 | value_composite (0.39) | net ≤ 0 | dead |
| [dx_rule201_trigger](../alphas/dx_rule201_trigger.md) | dead | -0.37 / -0.43 / 0.53 | yes | -1.2 | 0.7 | -1.2 | -0.86 (20) | 0.18 | rx_news_attn_gap21 (-0.08) | net ≤ 0 | dead |
| [dx_guidance_stop](../alphas/dx_guidance_stop.md) | dead | -0.37 / -0.73 / -0.36 | yes | -1.0 | 0.1 | -1.0 | -0.23 (20) | 0.19 | value_composite (-0.13) | net ≤ 0 | dead |
| [dx_issuer_tender_asr](../alphas/dx_issuer_tender_asr.md) | dead | -0.37 / -0.74 / -0.23 | yes | -0.7 | 0.6 | -0.7 | -0.35 (20) | 0.19 | sue_rev (-0.15) | net ≤ 0 | dead |
| [dx_slot_momentum_d_late30](../alphas/dx_slot_momentum_d_late30.md) | dead | -0.38 / -0.38 / -0.38 | no | -0.8 | -0.8 | -1.0 | -0.81 (2) | 0.58 | net_issuance (-0.64) | redundant, net ≤ 0, 1 cell(s), not a full grid | dead |
| [dx_insider_indirect](../alphas/dx_insider_indirect.md) | dead | -0.39 / -0.55 / -0.19 | yes | -1.4 | 1.4 | -1.4 | -0.77 (20) | 0.44 | mom_resid (-0.54) | net ≤ 0 | dead |
| [dx_insider_gift_timing](../alphas/dx_insider_gift_timing.md) | dead | -0.40 / -0.56 / -0.24 | yes | -0.6 | 2.9 | -0.6 | -0.69 (10) | 0.34 | rx_fund_valgap_np_in (0.40) | net ≤ 0 | dead |
| [dx_jump_overnight_beta](../alphas/dx_jump_overnight_beta.md) | dead | -0.45 / -0.57 / -0.26 | no | -1.2 | -1.2 | -1.6 | -0.71 (20) | 0.38 | ix_rv_e_21 (-0.27) | net ≤ 0 | dead |
| [dx_overnight_beta](../alphas/dx_overnight_beta.md) | dead | -0.46 / -0.53 / -0.32 | no | -0.9 | -0.9 | -1.2 | -0.80 (5) | 0.48 | bab (-0.52) | net ≤ 0 | dead |
| [dx_biz_desc_shift](../alphas/dx_biz_desc_shift.md) | dead | -0.48 / -0.75 / 0.50 | no | -0.1 | -0.1 | -2.1 | -0.49 (20) | 0.20 | cash_prof (0.10) | net ≤ 0 | weak |
| [dx_constraining_lang](../alphas/dx_constraining_lang.md) | dead | -0.50 / -0.84 / -0.43 | no | -1.8 | -1.8 | -1.1 | -0.80 (0) | 0.13 | rx_news_peerrev21_skip1 (0.06) | net ≤ 0 | dead |
| [dx_vwap_twap_accum](../alphas/dx_vwap_twap_accum.md) | dead | -0.50 / -0.63 / -0.29 | no | -4.4 | -4.4 | -1.4 | -1.42 (20) | 0.21 | ix_retail_oib_1530_20 (0.14) | net ≤ 0 | dead |
| [dx_legal_item3_growth](../alphas/dx_legal_item3_growth.md) | dead | -0.54 / -0.66 / -0.24 | no | -1.5 | -1.5 | -1.8 | -0.69 (20) | 0.19 | rx_comp_any_mom_12_1 (-0.09) | net ≤ 0 | dead |
| [dx_prospect_value](../alphas/dx_prospect_value.md) | dead | -0.60 / -0.71 / -0.34 | no | -4.8 | -4.8 | -1.6 | -0.85 (20) | 0.73 | mom_12_1 (-0.65) | redundant, net ≤ 0 | dead |
| [dx_short_exdiv_cover](../alphas/dx_short_exdiv_cover.md) | dead | -0.61 / -1.07 / -0.18 | yes | -2.3 | 0.1 | -2.3 | -2.26 (20) | 0.23 | div_month (0.28) | net ≤ 0 | weak |
| [dx_slot_momentum_d_auct](../alphas/dx_slot_momentum_d_auct.md) | dead | -0.63 / -0.63 / -0.63 | no | -0.9 | -0.9 | -1.8 | -0.97 (20) | 0.22 | mom_on_12m (0.15) | net ≤ 0, 1 cell(s), not a full grid | dead |
| [dx_inflation_beta_signed](../alphas/dx_inflation_beta_signed.md) | dead | -0.66 / -0.85 / -0.60 | no | -2.5 | -2.5 | -2.3 | -1.06 (20) | 0.50 | value_composite (0.55) | redundant, net ≤ 0 | dead |
| [dx_split_announce_drift](../alphas/dx_split_announce_drift.md) | dead | -0.81 / -1.02 / -0.65 | yes | -2.3 | -0.7 | -2.3 | -0.90 (2) | 0.17 | rx_event_k8neg_own13f_5 (0.07) | net ≤ 0 | dead |
| [dx_comp_window_selling](../alphas/dx_comp_window_selling.md) | dead | -0.82 / -0.95 / -0.53 | yes | -2.5 | -0.4 | -2.5 | -1.20 (20) | 0.14 | frog (0.10) | net ≤ 0 | dead |
| [dx_redaction_ct_order](../alphas/dx_redaction_ct_order.md) | dead | -0.82 / -0.94 / -0.65 | yes | -2.7 | -0.9 | -2.7 | -1.12 (5) | 0.60 | value_composite (0.63) | redundant, net ≤ 0 | dead |
| [dx_convert_hedge_pressure](../alphas/dx_convert_hedge_pressure.md) | dead | -1.07 / -1.08 / -0.98 | yes | -3.1 | 0.5 | -3.1 | -0.49 (20) | 0.14 | rx_comp_earn_21d (0.06) | net ≤ 0 | dead |
| [dx_wiki_abn_attention](../alphas/dx_wiki_abn_attention.md) | dead | -1.11 / -1.23 / -1.03 | no | -2.4 | -2.4 | -3.1 | -1.94 (20) | 0.23 | abn_volume (-0.16) | net ≤ 0 | dead |
| [dx_short_weekend](../alphas/dx_short_weekend.md) | dead | -1.47 / -1.60 / -1.45 | yes | -4.3 | -5.3 | -4.3 | -4.91 (20) | 0.17 | rx_news_rev1_nonews (0.08) | net ≤ 0 | spiky |
