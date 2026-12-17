# Pilot re-run on the fixed data (2026-12-17)

All 37 pilot expressions re-evaluated on `ex` (2012-2021) after the overnight fixes:
clean-layer corrections and delisting returns (panel v7), delayed style exposures, EWMA expiry
through gaps, half-lives 40 and 60, and the new gross headline at the best-gross half-life.
The five confirmed expressions were re-run once on `cf` (2022-2023).
`old h0` is the pilot's number before the fixes (blank where the pilot never evaluated it).
Gross Sharpe throughout; net is at the best-gross half-life, 5 bps a side.

## `ex`

| alpha | old h0 (styled) | h0 styled / plain | best gross styled / plain (h) | resid. Sharpe vs mom+rev (styled) | net at best gross |
|---|---|---|---|---|---|
| `r2_lc59_flow_twin_catchup__w3` |  | 0.17 / -0.00 | 0.67 / 0.32 (60) | 0.63 | 0.04 |
| `r2_lc59_flow_twin_rev__d1530` |  | 1.19 / 1.00 | 1.34 / 1.13 (2) | 1.14 | -1.96 |
| `r2_lc59_flow_twin_rev__w1` |  | 0.72 / 0.52 | 1.06 / 0.90 (5) | 0.84 | -1.27 |
| `r2_lc59_flow_twin_rev__w3` | 1.07 | 1.05 / 0.84 | 1.10 / 0.95 (5) | 0.93 | -0.37 |
| `r2_lc59_flow_twin_rev__w3_1530` |  | 1.32 / 1.07 | 1.32 / 1.07 (0) | 1.13 | -1.75 |
| `r2_lc59_flow_twin_rev__w3_exj` |  | 1.22 / 1.00 | 1.22 / 1.01 (0) | 1.01 | -3.05 |
| `r2_lc59_flow_twin_rev__w5` |  | 0.88 / 0.81 | 0.99 / 0.87 (5) | 0.78 | -0.20 |
| `r2_lc59_linked_corr_rev__w3` | 1.28 | 1.26 / 1.02 | 1.26 / 1.02 (0) | 1.07 | -3.04 |
| `r2_lc59_own_rev_ctrl__w3` | 0.99 | 0.99 / 0.71 | 0.99 / 0.75 (0) | 0.70 | -2.00 |
| `r2_pm10_jump_mom` | -0.11 | -0.14 / -0.24 | 0.26 / 0.16 (60) | 0.04 | 0.00 |
| `r2_pm10_jump_mom__decay` | -0.31 | -0.32 / -0.31 | 0.19 / 0.09 (60) | -0.07 | -0.07 |
| `r2_pm10_jump_mom__events` | -0.14 | -0.16 / -0.24 | 0.23 / 0.09 (60) | -0.03 | -0.04 |
| `r2_pm10_jump_mom__firm` | 0.03 | 0.03 / 0.02 | 0.35 / 0.35 (60) | 0.15 | 0.08 |
| `r2_pm10_jump_mom__id` | -0.09 | -0.11 / -0.20 | 0.15 / -0.12 (60) | 0.01 | -0.19 |
| `r2_pm10_jump_mom__on` | -0.02 | -0.05 / 0.12 | 0.19 / 0.50 (60) | -0.06 | -0.14 |
| `r2_pm10_jump_mom__on_minus_id_rank` | 0.21 | 0.20 / 0.32 | 0.20 / 0.61 (40) | 0.02 | -0.26 |
| `r2_pm10_jump_mom__on_rank` | 0.02 | -0.01 / 0.16 | 0.23 / 0.55 (60) | -0.02 | -0.12 |
| `r2_pm10_jump_mom__on_volconf_rank` | -0.13 | -0.15 / -0.03 | 0.11 / 0.32 (60) | -0.20 | -0.22 |
| `r2_pm10_jump_mom__on_w126_rank` | 0.15 | 0.14 / 0.42 | 0.21 / 0.62 (60) | -0.08 | -0.10 |
| `r2_pm10_jump_mom__sign` | -0.18 | -0.21 / -0.31 | 0.22 / 0.07 (60) | -0.00 | -0.06 |
| `r2_pm10_jump_mom__thr2p5` | -0.28 | -0.30 / -0.34 | 0.16 / 0.07 (60) | -0.12 | -0.09 |
| `r2_pm10_jump_mom__thr4` | 0.09 | 0.07 / -0.08 | 0.35 / 0.26 (60) | 0.17 | 0.07 |
| `r2_pm10_jump_mom__w126` | -0.04 | -0.03 / -0.11 | 0.22 / 0.10 (60) | -0.11 | -0.02 |
| `r2_pm10_jump_mom__w21` | -0.60 | -0.62 / -0.49 | -0.01 / -0.04 (60) | -0.23 | -0.33 |
| `r2_pm10_jump_mom__withsplit` | -0.11 | -0.14 / -0.24 | 0.26 / 0.16 (60) | 0.05 | 0.00 |
| `r2_pr3_ivol_term_structure` | -0.03 | 0.00 / 0.02 | 0.17 / 0.16 (10) | 0.05 | -0.44 |
| `r2_pr3_ivol_term_structure__fall` | -0.39 | -0.38 / -0.41 | 0.15 / 0.07 (40) | -0.05 | -0.15 |
| `r2_pr3_ivol_term_structure__har` | -0.10 | -0.08 / -0.16 | 0.42 / 0.11 (40) | 0.36 | -0.10 |
| `r2_pr3_ivol_term_structure__mad` | -0.11 | -0.09 / -0.10 | 0.05 / 0.03 (10) | -0.08 | -0.52 |
| `r2_pr3_ivol_term_structure__rel` | -0.21 | -0.18 / -0.12 | 0.03 / 0.06 (10) | -0.10 | -0.60 |
| `r2_pr3_ivol_term_structure__rise` | 0.36 | 0.39 / 0.59 | 0.48 / 0.59 (5) | 0.34 | -0.56 |
| `r2_pr3_ivol_term_structure__rise_xrev` | 0.15 | 0.18 / 0.35 | 0.18 / 0.35 (0) | 0.06 | -2.70 |
| `r2_pr3_ivol_term_structure__s10_l126` | 0.17 | 0.11 / 0.04 | 0.16 / 0.08 (40) | 0.05 | -0.36 |
| `r2_pr3_ivol_term_structure__s5_l63` | 0.12 | 0.09 / -0.00 | 0.23 / -0.00 (60) | 0.22 | -0.47 |
| `r2_pr3_ivol_term_structure__s63_l252` | -0.11 | -0.07 / -0.00 | -0.04 / -0.00 (20) | -0.24 | -0.35 |
| `r2_pr3_ivol_term_structure__up` | 0.03 | 0.06 / 0.05 | 0.23 / 0.32 (20) | 0.10 | -0.27 |
| `r2_pr3_ivol_term_structure__xrev` | -0.00 | 0.05 / 0.13 | 0.18 / 0.28 (10) | 0.01 | -0.45 |

## `cf`

| alpha | old h0 (styled) | h0 styled / plain | best gross styled / plain (h) | resid. Sharpe vs mom+rev (styled) | net at best gross |
|---|---|---|---|---|---|
| `r2_pm10_jump_mom__on_minus_id_rank` | 0.34 | 0.29 / 0.43 | 0.29 / 0.43 (0) | 0.21 | -0.47 |
| `r2_pm10_jump_mom__on_w126_rank` | -0.45 | -0.47 / -0.36 | -0.47 / -0.36 (0) | -1.04 | -0.87 |
| `r2_pr3_ivol_term_structure` | -0.46 | -0.57 / -0.98 | -0.12 / -0.07 (20) | -0.14 | -0.60 |
| `r2_pr3_ivol_term_structure__har` | 0.02 | -0.06 / -0.32 | 1.02 / 0.57 (60) | 1.04 | 0.56 |
| `r2_pr3_ivol_term_structure__rise` | -0.85 | -0.96 / -1.19 | 0.01 / -0.04 (20) | 0.02 | -0.48 |
