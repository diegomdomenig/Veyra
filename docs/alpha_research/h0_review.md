# h0 review of the first 54 round-2 theses (2026-12-18)

Decision 14 makes the unsmoothed gross Sharpe (h0) the headline. Until then each thesis chose its main at the best-gross half-life. This review re-reads the stored runs at h0. It ran no evaluations; the `cf` numbers in the table are the runs already logged, plus one approved extra view of the h0 picks (marked `*`, see below).

- Gross Sharpe, styled version unless marked "plain"; `ex` = 2012-2021, `cf` = 2022-2023.
- "Best ex expression at h0" is the highest `ex` h0 among the thesis's non-control expressions. It is picked after the fact from 25-69 expressions per thesis, so it carries selection bias; read it as a pointer, not a new main.
- The mains and their `cf` runs stay as recorded in each report.
- Some h0 picks build a hold or decay into the score (for example `__ctr1_z_h20`, `__ctr0p5_z_fmv_h20`, `__q_up_t10`): they reach h0 by smoothing inside the score, which decision 14 discourages unless the hold is part of the signal.

## What changes

- **26 of 54 mains already peaked at h0**, 10 at h2-h5 and 18 at h10 or slower.
- **Mains whose `ex` result leans on smoothing** (best-gross minus h0 at least 0.15): FL31 (0.45 h0 against 0.98), FS42 (0.39 / 0.65), XS11 (0.86 / 1.12), EA2 (1.00 / 1.25), IN2 (0.55 / 0.77), AL32 (0.62 / 0.83), MA15 (0.55 / 0.75), EA1 (0.36 / 0.55), IN5 (0.68 / 0.86), XS18 (0.66 / 0.82), OW38 (1.12 / 1.28), LC11 and FQ4.
- **On `cf` the gap is larger.** Seven mains are flat or negative at h0 on `cf` but 0.7 or more when smoothed: PS14, PS18, PS31, MA15, MA16, PR46 and PR58. In 2022-23 their fast part did not pay; only a slow part did. Judged at h0, they did not confirm.
- **20 mains held at h0 on `cf`** (0.4 or more): SH3, FC3, SH1, FC1, FQ29, FL18, PM7, AL1, SH12, AL23, PS42, PM33 (chosen after `cf`), MA4, PA5, FS29, FQ2, FC6, NW3, PA7 and PA15.

## Extra `cf` view of the 22 h0 picks (2026-12-18)

The user approved one more `cf` view for the 22 "best ex expression at h0" picks that had no `cf` run. It is logged in `registry/cf_views.jsonl` like every other view. These results are marked `*` in the table below. The picks were chosen after the fact (see above), so a pick that beats its main on `cf` is a pointer for the strategy stage, not a new main. No main was changed.

- **10 of 22 held at h0 (0.4 or more):** FC1 `__acc2_vs` 1.63, SH1 `__small` 1.50, OW23 `__mf_h21_early` 1.27, PA5 `__1530_c4_exj` 0.81, FS77 `__q_up_t10` 0.75, IN5 `__seas_hist_w60` 0.70, FC6 `__frac12_vs` 0.65, PA20 `__spec` 0.64, PA7 `__blend` 0.58 and FS29 `__cont_rank` 0.47.
- **Flat or negative at h0:** PS14 -0.13, PR20 -0.16, EA1 -0.02, IN1 0.22, AL1 -1.03, XS11 -0.20, PR37 -0.13, PS31 -0.60, PM33 -0.68, FL31 0.05, MA16 -0.03 and NW3 0.11.
- **Where the pick beat its main on `cf` at h0:** FC1 (1.63 against 1.19), SH1, OW23, FC6 (0.65 against 0.44) and PA7. **Where it did worse:** AL1 (-1.03 against 0.85 for the main), XS11 and PM33.
- As with the mains, several fast picks pay on `cf` only when smoothed: PS14 (1.10 at h60), MA16 (1.18 at h10), PA5 (1.54 at h20), AL1 (0.60 at h10) and PS31 (0.51 at h2).

| Pick | ex h0 | cf h0 | cf h0 plain | cf best (h) |
|---|---|---|---|---|
| ps14 `__slow21_z3` | 1.31 | -0.13 | 0.48 | 1.10 (60) |
| pr20 `__mc5_corr_mm` | 0.53 | -0.16 | -0.31 | -0.01 (10) |
| fc1 `__acc2_vs` | 0.90 | 1.63 | 1.21 | 1.63 (0) |
| fs29 `__cont_rank` | 0.84 | 0.47 | 0.54 | 0.99 (60) |
| ea1 `__sue_same` | 0.55 | -0.02 | 0.20 | -0.02 (0) |
| in1 `__ctr1_z_h20` | 0.86 | 0.22 | -0.03 | 0.22 (0) |
| sh1 `__small` | 1.17 | 1.50 | 1.12 | 1.76 (20) |
| al1 `__ap_avol_d10` | 0.65 | -1.03 | -0.69 | 0.60 (10) |
| xs11 `__pre2_rank` | 0.92 | -0.20 | 0.66 | 0.04 (5) |
| pr37 `__onraw_xcum` | 0.99 | -0.13 | -0.04 | -0.13 (0) |
| ow23 `__mf_h21_early` | 1.02 | 1.27 | 0.55 | 1.32 (2) |
| ps31 `__1530_perp_k1_smallats` | 1.70 | -0.60 | -0.56 | 0.51 (2) |
| pm33 `__xnear_w504_px` | 0.89 | -0.68 | -0.71 | -0.68 (0) |
| fc6 `__frac12_vs` | 1.03 | 0.65 | 0.43 | 0.71 (60) |
| fs77 `__q_up_t10` | 1.07 | 0.75 | 0.60 | 0.77 (2) |
| fl31 `__sil_v701` | 0.71 | 0.05 | 0.09 | 0.05 (0) |
| in5 `__seas_hist_w60` | 0.86 | 0.70 | 0.42 | 0.70 (0) |
| ma16 `__c2` | 1.11 | -0.03 | -0.66 | 1.18 (10) |
| nw3 `__1530_vsall_z05` | 0.78 | 0.11 | -0.14 | 0.50 (40) |
| pa5 `__1530_c4_exj` | 1.67 | 0.81 | 0.54 | 1.54 (20) |
| pa7 `__blend` | 1.39 | 0.58 | 0.79 | 0.58 (0) |
| pa20 `__spec` | 0.79 | 0.64 | 0.55 | 0.66 (2) |

These runs used the code from before the `lag_join` fix (e1bc5ea), the same code as the recorded `ex` numbers.

## Table

| Thesis | Main | ex h0 | ex best (h) | cf h0 | cf best (h) | Best ex expression at h0 | its ex h0 | plain h0 | its cf h0 |
|---|---|---|---|---|---|---|---|---|---|
| AL1 | `__ap_avol` | 0.33 | 0.41 (60) | 0.85 | 1.06 (10) | `__ap_avol_d10` | 0.65 | 0.57 | -1.03* |
| AL23 | `__flag1` | 1.03 | 1.03 (0) | 0.77 | 0.77 (0) | same |  |  |  |
| AL32 | `__ls_h126` | 0.62 | 0.83 (40) | 0.34 | 0.34 (40) | `__ls_d21` | 0.74 | 0.46 | -0.16 |
| EA1 | `__own63_vs` | 0.36 | 0.55 (60) | -0.17 | -0.17 (0) | `__sue_same` | 0.55 | 0.35 | -0.02* |
| EA2 | `__ez12_own63_vs` | 1.00 | 1.25 (60) | -0.50 | -0.06 (60) | same |  |  |  |
| EA4 | `__own63_vs` | 0.83 | 0.83 (0) | -0.21 | -0.21 (0) | `__large_o63vs` | 0.93 | 0.79 | -0.73 |
| FC1 | `__acc2` | 0.82 | 0.82 (0) | 1.19 | 1.19 (0) | `__acc2_vs` | 0.90 | 0.61 | 1.63* |
| FC3 | `__tenq_mag_vs` | 0.89 | 0.89 (0) | 1.38† | 1.38 (0) | `__blend5_vs` | 0.96 | 0.77 | 1.00 |
| FC6 | `__frac12_state_vs` | 0.99 | 1.00 (60) | 0.44 | 0.69 (60) | `__frac12_vs` | 1.03 | 0.51 | 0.65* |
| FL18 | `__b_first_hl42` | 0.90 | 0.90 (0) | 1.04 | 1.32 (60) | same |  |  |  |
| FL28 | `__level` | 1.09 | 1.09 (0) | -0.60 | 0.03 (5) | same |  |  |  |
| FL31 | `__sil_quiet` | 0.45 | 0.98 (60) | 0.12 | 0.12 (0) | `__sil_v701` | 0.71 | 0.50 | 0.05* |
| FQ16 | `__blend` | 1.10 | 1.14 (40) | 0.11 | 0.17 (60) | same |  |  |  |
| FQ2 | `__cfo_vs` | 1.50 | 1.50 (0) | 0.47 | 0.47 (0) | same |  |  |  |
| FQ29 | `__resid_ni_vs` | 1.30 | 1.30 (0) | 1.19 | 1.22 (60) | same |  |  |  |
| FQ4 | `__style` | -0.88 | -0.72 (40) | -0.17 | -0.16 (2) | `__ewin_style` | 0.29 | 0.36 | 0.40 |
| FS29 | `__dec_cont` | 0.84 | 0.84 (0) | 0.48 | 0.99 (60) | `__cont_rank` | 0.84 | 0.71 | 0.47* |
| FS42 | `__band10` | 0.39 | 0.65 (5) | 0.07 | 0.07 (0) | `__int_near` | 0.59 | 0.40 | 0.79 |
| FS77 | `__q_up` | 0.95 | 1.02 (5) | 0.25 | 0.43 (20) | `__q_up_t10` | 1.07 | 1.10 | 0.75* |
| IN1 | `__ctr1_z` | 0.73 | 0.87 (40) | 0.28 | 0.28 (0) | `__ctr1_z_h20` | 0.86 | 0.81 | 0.22* |
| IN2 | `__ctr0p5_z_fmv` | 0.55 | 0.77 (60) | 0.21 | 0.21 (0) | `__ctr0p5_z_fmv_h20` | 0.77 | 0.64 | 0.34 |
| IN5 | `__seas` | 0.68 | 0.86 (60) | 0.08 | 0.32 (60) | `__seas_hist_w60` | 0.86 | 0.68 | 0.70* |
| LC11 | `__both_thr0` | 0.04 | 0.32 (2) | 0.13 | 0.66 (5) | `__n3` | 0.15 | 0.13 | -0.48 |
| MA15 | `__rel_f1530` | 0.55 | 0.75 (60) | -0.42 | 0.90 (20) | same |  |  |  |
| MA16 | `__k3` | 1.07 | 1.07 (0) | 0.05 | 0.81 (5) | `__c2` | 1.11 | 0.47 | -0.03* |
| MA4 | `__mkt_k1` | 0.62 | 0.63 (40) | 0.48 | 0.89 (2) | same |  |  |  |
| NW1 | `__1530_d4` | 1.31 | 1.31 (0) | 0.10 | 0.37 (60) | same |  |  |  |
| NW2 | `__1530_news_z2_h5` | 0.81 | 0.81 (0) | -0.52 | 0.18 (40) | same |  |  |  |
| NW3 | `__1530_neg` | 0.70 | 0.75 (2) | 0.41 | 0.93 (40) | `__1530_vsall_z05` | 0.78 | 0.70 | 0.11* |
| OW1 | `__tb_h42` | 0.74 | 0.75 (5) | -0.78 | -0.72 (5) | `__tb_h42_liq` | 0.80 | 0.59 | 0.35 |
| OW23 | `__mf_h21` | 0.77 | 0.77 (0) | 0.32 | 0.70 (5) | `__mf_h21_early` | 1.02 | 1.12 | 1.27* |
| OW38 | `__xlt` | 1.12 | 1.28 (20) | 0.17 | 0.41 (60) | `__xlt_io` | 1.27 | 1.23 | 0.80 |
| PA15 | `__exj` | 1.51 | 1.51 (0) | 0.40 | 0.73 (60) | same |  |  |  |
| PA20 | `__k2_15_1530` | 0.62 | 0.62 (0) | 0.09 | 0.09 (0) | `__spec` | 0.79 | 0.66 | 0.64* |
| PA5 | `__1530_c4` | 1.65 | 1.65 (0) | 0.48 | 1.04 (20) | `__1530_c4_exj` | 1.67 | 1.44 | 0.81* |
| PA7 | `__tri_1530` | 1.33 | 1.41 (5) | 0.41 | 0.41 (0) | `__blend` | 1.39 | 1.09 | 0.58* |
| PM33 | `__small_s21` | 0.54 | 0.56 (2) | 0.59 | 0.68 (20) | `__xnear_w504_px` | 0.89 | 0.64 | -0.68* |
| PM42 | `__raw_dv_large` | 0.49 | 0.49 (0) | -0.67 | -0.25 (40) | same |  |  |  |
| PM6 | (catalogue form) | 0.44 | 0.55 (60) | 0.39 | 0.50 (10) | `__sign_xmom` | 0.58 | 0.18 | -0.02 |
| PM7 | `__losers_third` | 0.98 | 1.02 (60) | 0.92 | 0.92 (0) | same |  |  |  |
| PR20 | `__mc_corr_mm` | 0.49 | 0.49 (0) | -0.00 | 0.01 (2) | `__mc5_corr_mm` | 0.53 | 0.30 | -0.16* |
| PR37 | `__onx_mkt` | 0.95 | 1.04 (5) | -1.30 | 0.09 (60) | `__onraw_xcum` | 0.99 | 0.48 | -0.13* |
| PR46 | `__hi_loss` | 0.90 | 0.95 (2) | 0.09 | 1.23 (60) | same |  |  |  |
| PR58 | `__dv63_xpx` | 1.00 | 1.10 (60) | 0.15 | 0.97 (60) | same |  |  |  |
| PS14 | `__slow_z3` | 1.29 | 1.29 (0) | -0.21 | 1.15 (60) | `__slow21_z3` | 1.31 | 1.10 | -0.13* |
| PS18 | `__slow_mirror_steep_perp` | 1.59 | 1.59 (0) | -0.09 | 0.96 (60) | same |  |  |  |
| PS31 | `__1530_perp_k1` | 1.61 | 1.61 (0) | -0.19 | 0.73 (2) | `__1530_perp_k1_smallats` | 1.70 | 1.64 | -0.60* |
| PS42 | `__1530_ts_z` | 1.15 | 1.15 (0) | 0.64 | 1.23 (10) | same |  |  |  |
| SH1 | `__ew10` | 1.17 | 1.17 (0) | 1.36 | 1.88 (20) | `__small` | 1.17 | 1.21 | 1.50* |
| SH12 | `__1530` | 1.62 | 1.62 (0) | 0.77 | 0.77 (0) | same |  |  |  |
| SH3 | `__slow_large` | 1.29 | 1.29 (0) | 2.14 | 2.22 (10) | `__fast_vw_large` | 1.55 | 1.47 | -0.49 |
| XS11 | `__pre2` | 0.86 | 1.12 (2) | -0.10 | 0.42 (5) | `__pre2_rank` | 0.92 | 0.67 | -0.20* |
| XS18 | `__rev_large_hold63` | 0.66 | 0.82 (20) | -0.26 | -0.26 (0) | `__large_a0` | 0.74 | 0.59 | 0.17 |
| XS19 | `__disagree_rev` | 0.96 | 0.96 (0) | -0.23 | -0.23 (0) | same |  |  |  |

† FC3's `cf` run was replaced after the point-in-time fix of decision 15 (1.40 before, 1.38 after).
