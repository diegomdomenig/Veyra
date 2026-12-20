# Strategy 1: feature set (owner's picks, 2026-12-19)

Picked by the owner from the round-2 first wave (dashboard), 35 alphas. Purpose: a **test of the
strategy pipeline** (alphas as features, a tree model such as XGBoost/LightGBM on a winsorised
cross-sectional z-score of forward returns, then a mapping to positions with liquidity and
short-borrow limits). It is not meant to be traded. If a good strategy comes out of it, that is a
bonus.

Fund size for strategy 1: **$10M** (owner, 2026-12-19). It sets the ADV caps and the impact
costs. The cost model's library default (`research.costs.AUM`, $100M) stays unchanged.

Gross Sharpe below is the headline (market+style neutral) h0 book on the pre-rebuild panel
(`panel_v10`): `ex` = 2012-2021, `cf` = 2022-2023 (one logged look). PR2 had no cf view. All 35
are re-scored on the rebuilt panel after the 2026-12-19 data-fix batch, so these numbers will
move. FQ46, FQ86 and FQ89 sit on the fundamentals frames being made point in time in that batch.

| # | Thesis | Alpha | ex gross | cf gross |
|---|---|---|---|---|
| 1 | FL34 | `r2_fl34_nt_late_filing_drift` | 0.78 | 1.23 |
| 2 | FL73 | `r2_fl73_surprisal_warning_score__z_hard_hl63` | 1.17 | 1.38 |
| 3 | FQ46 | `r2_fq46_intangible_adj_bp__xbp` | 1.05 | 1.34 |
| 4 | FQ89 | `r2_fq89_believable_earnings_composite__xst_vs` | 1.15 | 0.66 |
| 5 | FQ86 | `r2_fq86_fscore__cont_lvl_vs` | 0.95 | 1.01 |
| 6 | FQ29 | `r2_fq29_cash_backing_3y__resid_ni_vs` | 1.30 | 1.19 |
| 7 | SH60 | `r2_sh60_ftd_persistence__n126_small_z` | 1.14 | 2.25 |
| 8 | SH3 | `r2_sh3_svr_band_decomposition__slow_large` | 1.29 | 2.14 |
| 9 | SH1 | `r2_sh1_svr_level_structural__ew10` | 1.17 | 1.36 |
| 10 | SH14 | `r2_sh14_rally_shorted_divergence__s42` | 1.07 | 0.43 |
| 11 | AL23 | `r2_al23_rec_event_surge__flag1` | 1.03 | 0.77 |
| 12 | AL32 | `r2_al32_trial_ph3_start__ls_h126` | 0.62 | 0.34 |
| 13 | FC10 | `r2_fc10_cash_vs_accrual_growth__fcf_h2_n50` | 1.90 | 1.03 |
| 14 | FC1 | `r2_fc1_growth_accel_sur__acc2` | 0.81 | 1.19 |
| 15 | FC12 | `r2_fc12_expected_sue_next__lag4_w1` | 0.91 | 0.87 |
| 16 | FC6 | `r2_fc6_sue_streak__frac12_state_vs` | 0.99 | 0.44 |
| 17 | FC8 | `r2_fc8_profit_trend__lvl_ols` | 0.88 | 0.44 |
| 18 | FC82 | `r2_fc82_early_reporter_nowcast__z_mkt` | 0.86 | 0.87 |
| 19 | MA26 | `r2_ma26_aday_beta_spread__h2` | 0.68 | 0.62 |
| 20 | MA31 | `r2_ma31_homebuilt_surprise_index_cyclical__mkt_d15` | 0.68 | 0.69 |
| 21 | FS29 | `r2_fs29_cover_vs_bs_gap__dec_cont` | 0.84 | 0.48 |
| 22 | FS90 | `r2_fs90_fourteen_week_quarter__ant_e5` | 0.76 | 1.40 |
| 23 | PA7 | `r2_pa7_resid_on_id_split__tri_1530` | 1.33 | 0.41 |
| 24 | OW23 | `r2_ow23_forced_vs_chosen_selling__mf_h21` | 0.77 | 0.32 |
| 25 | OW38 | `r2_ow38_cost_basis_overhang__xlt` | 1.12 | 0.17 |
| 26 | XS23 | `r2_xs23_ea_surprise_x_cgo__xlt_o50vs` | 1.02 | 0.30 |
| 27 | XS110 | `r2_xs110_hf_pressure_in_funding_stress__main_vix` | 1.51 | 0.56 |
| 28 | PR2 | `r2_pr2_lowrisk_short_leg_kink__xsty` | 0.94 |  |
| 29 | NW4 | `r2_nw4_overnight_news_gap_drift__neg_pre_h21` | 0.69 | 0.21 |
| 30 | NW3 | `r2_nw3_bad_news_drift_asymmetry__1530_neg` | 0.70 | 0.41 |
| 31 | PM33 | `r2_pm33_hi52_recency__small_s21` | 0.54 | 0.59 |
| 32 | IN1 | `r2_in1_buy_scaled__ctr1_z` | 0.73 | 0.28 |
| 33 | IN61 | `r2_in61_gift_family_transfer__wide` | 0.93 | 0.30 |
| 34 | EA2 | `r2_ea2_surp_in_surprise__ez12_own63_vs` | 1.00 | -0.50 |
| 35 | AN34 | `r2_an34_pt_against_price__ug` | 0.76 | 0.79 |
