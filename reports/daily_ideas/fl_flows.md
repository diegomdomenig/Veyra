# Daily ideas, group FL: short selling, ownership, flows, relations, macro (in-sample 2012-2019)

Ideas from `docs/daily_ideas/market_relations.md` (themes S, O, F, L, R and M5). Code:
`src/veyra/research/alphas/dx/fl_short.py`, `fl_own.py`, `fl_flow.py`, `fl_calendar.py`,
`fl_events.py`, `fl_links.py`, `fl_div.py`,
helpers `_fl_data.py`, `_fl_own.py`, `_fl_l1.py`; tests `tests/test_dx_fl.py`. Cached panels in
`data/research/dx_fl/`.

**Protocol.** Each idea has one main parameter at short / base / long values crossed with the
transform {rank, z} (six cells), fixed in the module before evaluation. Base alpha `dx_<idea>`
= base value, rank. Evaluator defaults (industry + beta/vol/size neutral, EWMA half-life with
the best net Sharpe as headline, 5 bps/side). Gross Sharpe below is at the headline half-life;
"h0" is the unsmoothed gross Sharpe (relevant for 1-2 day event ideas, where the headline
half-life is often 20 and smooths the event away). Verdict rule (fixed in the brief):
promising = median gross >= 0.5, min > 0 and base IC t >= 2; spiky = max >= 0.5 but median
< 0.5 or min <= 0; weak = median in (0, 0.5); dead = median <= 0. "Borderline" marks ideas
whose six cells are all robustly positive (median >= 0.5, min > 0) but whose base IC t is just
under 2. "R² lib" = adjusted R² of the base cell's daily gross P&L on every existing
(non-dx) library alpha's gross P&L; "top corr" = the most correlated single library alpha.

Pre-registered rule for sparse event signals: when fewer than 1% of names are non-zero on
most days, the evaluator's z transform (winsorised at the 1st/99th percentiles) clips the
events to zero, so those z cells are degenerate; the verdict then uses the three rank cells.
Applied to S6, F2, F9, F10, O13, O14 (listed before evaluation) and F1 (its point-in-time
rebuild left about 0.3% of names non-zero, and its z cells came out empty).

## Summary

59 ideas built and evaluated (six cells each; 354 trials).

| verdict | count | ideas |
|---|---|---|
| promising | 2 | O5 `filing_day_copycat`, O12 `hf_crowding_unwind` |
| promising but redundant (R² vs library >= 0.5) | 8 | O2 cuts neg / fastconc / liqbook / stress, M5 `retail_liqsupply`, O10 `inst_persistence_flip`, O7 `skill_weighted_own` (0.58), O11 `flow_explained_return` |
| borderline (all cells robust, base IC t < 2) | 4 | S2 `svr_ex_retail`, S1 `svr_slow` (same signal as S2, P&L correlation 0.93), O14 `stake_switch_exit`, S7 `ftd_constraint` |
| spiky | 8 | S3, F3, F5, O17, O9, R7, R10, L9 |
| weak | 18 | S4, O4, R5, S12, L5, O8, O6, S8, F2, R8, R4, R6, O16, L10, S14, F11, R2, S11 |
| dead | 17 | S6, O1, R1, L1, R3, S5, O13, S10, O3, S9, O15, R9, F6, F10, L6, F9, F1 |
| headline passes, mechanism fails (h0 about 0 or reversed) | 2 | F7 `tom_cash_reversal` (labelled borderline), S13 `short_weekend` (labelled spiky, h0 -1.49) |

**Candidates worth carrying forward**, all with low library overlap and nearly uncorrelated
with each other (pairwise daily gross P&L correlations between -0.09 and 0.31):

- **S2 / S1:** short-volume level. Gross 1.1-1.3, net about 0.7-0.8, turnover 2-4%. Weak in 2018 (-0.8 / -0.6).
- **O14 `stake_switch_exit`:** gross 0.65-1.08, net 0.80. Positive in every year 2012-2019.
- **O12 `hf_crowding_unwind`:** gross 0.83-0.96 in five of six cells. Positive every year.
- **O5 `filing_day_copycat`:** rank cells 0.69-0.71, net only 0.23. Two negative years.
- **O7 `skill_weighted_own`:** 0.72-0.87, net 0.52. It is the redundant one of this set (R² 0.58).

**Sign surprises (not flipped; candidates for a fresh pre-registered test):**
- S13: heavily shorted names do worse Thursday to Friday, IC t -5.
- S6: rule-201 triggers underperform near misses.
- R9 (inflation beta) and S14 (ex-dividend covering) are reversed.
- F9 and F10: post-issuance names keep falling.

**Look-ahead found and fixed:** `r2_flows.sp500_members` (used by F1 at first) knows which
names will be added to the S&P 500. With a point-in-time membership, F1 goes from 1.23 to
-0.07 gross (see the F1 note).

Year-by-year gross Sharpe (headline half-life) of the stronger cells:

| alpha | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| svr_ex_retail | 2.32 | 1.45 | 2.24 | 1.93 | 0.58 | 2.37 | -0.84 | 0.45 |
| svr_slow | 1.68 | 0.61 | 2.30 | 1.72 | 0.60 | 2.78 | -0.60 | 0.65 |
| stake_switch_exit | 1.79 | 0.33 | 0.61 | 0.50 | 0.32 | 1.19 | 2.95 | 0.99 |
| hf_crowding_unwind | 0.09 | 0.36 | 1.40 | 1.49 | 1.17 | 0.39 | 1.01 | 1.74 |
| filing_day_copycat | 1.13 | 2.17 | 1.72 | -0.11 | -0.52 | 0.48 | 1.42 | 0.08 |
| skill_weighted_own | 0.16 | -0.10 | 1.51 | 1.37 | 0.12 | 1.40 | 1.68 | 0.37 |
| own_press_stress | 0.44 | 1.59 | 1.75 | 0.50 | 1.61 | 1.62 | 1.56 | 0.87 |
| own_press_fastconc | 2.81 | 1.80 | 2.42 | -0.38 | 1.57 | 1.00 | 1.91 | 0.08 |
| ftd_constraint | 0.84 | -0.86 | 0.91 | 1.91 | 1.35 | 1.14 | -1.01 | 0.18 |
| inst_persistence_flip | 0.21 | 0.95 | 0.31 | 1.65 | 1.52 | -1.06 | -0.88 | 0.49 |
| flow_explained_return | 1.06 | 0.78 | 1.26 | 2.27 | 0.49 | 0.09 | -0.07 | -0.15 |
| retail_liqsupply | 2.57 | 1.32 | -0.29 | -0.84 | 0.79 | -0.17 | 0.99 | 0.22 |

## Results

| id | idea | data | grid (param: values) | med / min / max gross SR | base gross (h0) | base IC x100 (t) | base net SR | turnover | R² lib (top corr) | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 | `svr_ex_retail` | FINRA short volume + tick retail volume | w: 5/10/21 | 1.16 / 1.07 / 1.23 | 1.23 (1.17) | 0.20 (1.99) | 0.71 | 3.7% | 0.33 (0.28 mom_on_12m) | borderline: robust in all 6 cells, base IC t 1.99 |
| S3 | `short_into_weakness` | FINRA short volume + returns | w: 5/10/21 | 0.48 / 0.42 / 0.58 | 0.50 (0.86) | 0.17 (2.2) | -0.39 | 7.7% | 0.29 (0.36 hi52) | spiky (all cells 0.42-0.58; h0 gross 0.86) |
| S4 | `short_news_day` | FINRA short volume + Benzinga news counts | w: 10/21/42 | 0.25 / 0.12 / 0.28 | 0.27 (0.11) | 0.05 (0.8) | -0.61 | 6.5% | 0.17 (0.17 hi52) | weak |
| S6 | `rule201_trigger` | tick summary 15:30 low, closes | hold h: 1/2/4 | rank cells -0.37 / -0.43 / -0.21 | -0.43 (-0.43) | 0.17 (0.7) | -0.86 | 10.9% | 0.23 | dead (z cells degenerate) |
| O2 | `own_press_fastconc` | 13F holdings (rx_own) + returns | w: 10/21/42 (base 21) | 1.15 / 1.01 / 1.41 | 1.32 (1.61) | 0.44 (3.7) | 0.61 | 8.1% | 0.87 (0.88 rx_own_press_peer21_orth) | promising (redundant: R2 vs library >= 0.5) |
| O2 | `own_press_stress` | 13F holdings (rx_own) + returns | w: 10/21/42 (base 21) | 1.08 / 1.00 / 1.32 | 1.23 (1.24) | 0.65 (3.0) | 0.76 | 5.5% | 0.64 (0.75 rx_own_press_peer21_orth) | promising (redundant: R2 vs library >= 0.5) |
| O1 | `hf_qend_mark` | 13F + Form ADV class + dollar volume | k: 1/2/4 (base 1) | -0.26 / -0.63 / 0.33 | -0.39 (0.18) | -0.06 (-0.2) | -0.65 | 12.3% | 0.03 (0.08 rx_fund_rev1_ops_xown) | dead |
| O4 | `own_13f_options` | 13F put/call rows | age: 32/63/126 (base 63) | 0.36 / 0.32 / 0.39 | 0.39 (0.20) | -0.35 (-4.1) | 0.00 | 2.6% | 0.37 (-0.36 mom_id_12m) | weak |
| O2 | `own_press_liqbook` | 13F holdings (rx_own) + returns | w: 10/21/42 (base 21) | 0.99 / 0.84 / 1.27 | 1.12 (1.40) | 0.39 (3.6) | 0.50 | 6.5% | 0.78 (0.87 rx_own_press_peer21_orth) | promising (redundant: R2 vs library >= 0.5) |
| F3 | `index_share_rebal` | SEC shares + 13F passive share | k: 5/10/20 (base 10) | 0.32 / 0.08 / 0.60 | 0.44 (0.31) | 0.35 (1.6) | -0.34 | 8.7% | 0.34 (0.46 net_issuance) | spiky |
| O2 | `own_press_neg` | 13F holdings (rx_own) + returns | w: 10/21/42 (base 21) | 0.62 / 0.28 / 0.81 | 0.60 (1.11) | 0.43 (3.3) | 0.01 | 6.8% | 0.77 (0.77 rx_own_press_peer21_orth) | promising (redundant: R2 vs library >= 0.5) |
| M5 | `retail_liqsupply` | tick retail volume to 15:30 | w: 3/5/10 (base 5) | 0.70 / 0.56 / 0.79 | 0.56 (1.54) | 0.33 (4.9) | -0.59 | 9.9% | 0.62 (0.67 ix_retail_oib_1530_5) | promising (redundant: R2 vs library >= 0.5) |
| R1 | `macro_shock_diffusion` | ETF daily returns | w: 1/3/6 (base 3) | -0.03 / -0.36 / 0.30 | 0.00 (0.21) | 0.03 (0.2) | -1.07 | 20.0% | 0.36 (0.34 mom_ind_1m) | dead |
| L1 | `analyst_coaction_graph` | Benzinga analyst-rating titles (broker names) | w: 10/21/42 (base 21) | -0.05 / -0.19 / 0.16 | 0.01 (0.22) | -0.07 (-0.7) | -0.65 | 6.3% | 0.42 (0.44 rx_sim_txt_prop2) | dead |
| R5 | `aday_beta_gate` | macro release calendar | w: 126/252/504 (base 252) | 0.02 / -0.02 / 0.04 | 0.01 (0.76) | 1.81 (1.8) | -0.08 | 2.5% | 0.59 (-0.48 ix_range_shock_f) | weak (redundant: R2 vs library >= 0.5) |
| S12 | `peer_short_flow` | FINRA + text peers | w: 10/21/42 (base 21) | 0.03 / -0.16 / 0.08 | 0.08 (-0.32) | -0.17 (-2.1) | -0.59 | 6.0% | 0.15 (0.15 mom_ind_1m) | weak |
| R3 | `fomc_constrained_lag` | FOMC dates + DGS2 + fundamentals | h: 3/5/10 (base 5) | -0.03 / -0.29 / 0.27 | -0.29 (-0.28) | -0.37 (-1.4) | -0.55 | 8.1% | 0.08 (0.07 mom_on_12m) | dead |
| S5 | `short_pre_ea` | FINRA short volume + Benzinga EA dates | h: 5/10/20 (base 10) | -0.29 / -0.44 / 0.39 | -0.29 (0.01) | -0.20 (-1.2) | -0.91 | 6.1% | 0.06 (-0.11 value_composite) | dead |
| S1 | `svr_slow` | FINRA short volume | w: 32/63/126 (base 63) | 1.18 / 1.07 / 1.28 | 1.16 (1.19) | 0.19 (1.8) | 0.77 | 2.2% | 0.32 (0.28 mom_on_12m) | borderline (gross robust, base IC t < 2) |
| F7 | `tom_cash_reversal` | 13F + Form ADV class | k: 2/4/8 (base 4) | 0.53 / 0.30 / 0.72 | 0.39 (-0.07) | 0.16 (1.0) | -0.72 | 25.1% | 0.19 (0.10 ix_ofi_1530_1) | borderline (gross robust, base IC t < 2) - but h0 -0.07: dead in substance (see note) |
| O13 | `activist_13d_drift` | 13D/13G filings | h: 63/126/252 (base 126) | -0.40 / -0.50 / -0.07 (rank cells) | -0.40 (-0.37) | 0.17 (0.7) | -0.58 | 4.5% | 0.06 (-0.12 cash_prof) | dead |
| L5 | `common_blockholder` | 13D/13G stakes | w: 10/21/42 (base 21) | 0.26 / 0.02 / 0.43 | 0.26 (0.13) | 0.09 (0.9) | -0.34 | 4.9% | 0.11 (0.21 rx_own_press_peer21_orth) | weak |
| O5 | `filing_day_copycat` | 13F filing dates + Form ADV | h: 3/6/12 (base 6) | 0.51 / 0.16 / 0.71 | 0.69 (0.61) | 0.90 (3.2) | 0.23 | 3.2% | 0.36 (-0.38 amihud_chg) | promising |
| S10 | `arb_net_position` | short interest + 13F/ADV (THIN) | n: 3/6/12 (base 6) | -0.18 / -0.22 / -0.10 | -0.21 (-0.29) | -0.09 (-0.5) | -0.45 | 0.9% | 0.22 (0.23 frog) | dead |
| O3 | `conf_reveal` | 13F amendments | h: 63/126/252 (base 126) | -0.02 / -0.15 / 0.08 | 0.08 (0.06) | 0.19 (1.8) | -0.21 | 2.1% | 0.39 (0.49 value_composite) | dead |
| S7 | `ftd_constraint` | SEC fails-to-deliver | n: 5/10/21 (base 10) | 0.63 / 0.56 / 0.71 | 0.58 (0.39) | 0.08 (0.9) | 0.01 | 4.6% | 0.32 (0.27 ebit_ev) | borderline (gross robust, base IC t < 2) |
| F5 | `qend_window_dressing` | 13F + returns | k: 3/5/10 (base 5) | 0.45 / -0.12 / 0.69 | 0.64 (0.64) | 0.69 (1.2) | -0.24 | 7.1% | 0.04 (-0.09 rx_fund_pmom12_1_k50) | spiky |
| O8 | `short_term_inst_flow` | 13F | n: 1/2/4 (base 2) | 0.17 / -0.01 / 0.30 | 0.30 (0.10) | -0.02 (-0.2) | -0.13 | 2.7% | 0.24 (-0.28 amihud_chg) | weak |
| O6 | `best_ideas_conviction` | 13F | k: 1/3/6 (base 3) | 0.19 / 0.09 / 0.30 | 0.18 (0.17) | 0.06 (0.4) | -0.15 | 2.9% | 0.62 (-0.61 value_composite) | weak (redundant: R2 vs library >= 0.5) |
| S8 | `si_dtc` | FINRA short interest (THIN) | w: 10/21/42 (base 21) | 0.13 / -0.16 / 0.30 | 0.17 (0.17) | -0.24 (-1.0) | -0.21 | 1.8% | 0.22 (-0.17 abn_trades) | weak |
| F2 | `sp500_event_path` | S&P 500 changes | h: 21/42/84 (base 42) | 0.39 / 0.33 / 0.41 (rank cells) | 0.41 (-0.19) | 0.31 (1.1) | 0.25 | 7.6% | 0.10 (-0.21 mom_12_1) | weak |
| S9 | `short_utilisation` | FINRA short interest + 13F (THIN) | n: 5/10/21 (base 10) | -0.06 / -0.21 / 0.08 | 0.04 (0.04) | -0.30 (-1.1) | -0.17 | 1.0% | 0.37 (0.36 value_composite) | dead |
| O14 | `stake_switch_exit` | 13D/13G | h: 63/126/252 (base 126) | 0.89 / 0.65 / 1.01 (rank cells) | 1.01 (0.88) | 0.32 (1.6) | 0.80 | 5.3% | 0.10 (-0.11 mom_id_12m) | borderline (gross robust, base IC t < 2) |
| O17 | `benchmark_intensity` | 13F | n: 2/4/8 (base 4) | 0.28 / 0.15 / 0.53 | 0.32 (0.27) | -0.05 (-0.6) | -0.13 | 2.6% | 0.23 (-0.33 mom_12_1) | spiky |
| R8 | `vix_vov_beta` | VIX, VVIX | w: 63/126/252 (base 126) | 0.11 / -0.16 / 0.19 | 0.16 (0.03) | 0.18 (1.2) | -0.09 | 2.8% | 0.44 (0.31 ivol) | weak |
| O15 | `feb_13g_dump` | 13G filings | h: 21/42/84 (base 42) | -0.17 / -0.33 / 0.03 | -0.18 (-0.03) | 0.31 (1.5) | -0.46 | 4.4% | 0.17 (-0.21 rx_stat_peer_mom_out) | dead |
| O9 | `breadth_change` | 13F | n: 1/2/4 (base 2) | 0.43 / 0.14 / 0.78 | 0.45 (0.51) | 0.36 (3.9) | 0.02 | 2.8% | 0.43 (0.30 sue_rev) | spiky |
| R9 | `inflation_beta_signed` | ETF daily returns | w: 126/252/504 (base 252) | -0.59 / -0.77 / -0.51 | -0.77 (-0.85) | -0.37 (-2.5) | -1.06 | 3.4% | 0.50 (0.56 value_composite) | dead (redundant: R2 vs library >= 0.5) |
| O10 | `inst_persistence_flip` | 13F | n: 2/4/8 (base 4) | 0.53 / 0.43 / 0.59 | 0.43 (0.57) | 0.36 (3.0) | -0.05 | 5.3% | 0.54 (0.37 mom_resid) | promising (redundant: R2 vs library >= 0.5) |
| S13 | `short_weekend` | FINRA short volume | w: 32/63/126 (base 63) | 0.40 / 0.29 / 0.82 | 0.35 (-1.49) | -0.78 (-5.3) | -4.91 | 72.3% | 0.14 (0.14 mom_on_12m) | spiky - but h0 -1.49, IC t -5.3: reversed, dead in substance (see note) |
| O12 | `hf_crowding_unwind` | 13F + VIX | w: 10/21/42 (base 10) | 0.87 / 0.37 / 0.96 | 0.89 (1.07) | 0.47 (2.4) | 0.23 | 18.3% | 0.14 (0.25 rx_own_press_peer1) | promising |
| F6 | `tax_loss_owner_calendar` | 13F + ADV + returns | k: 5/10/20 (base 10) | -0.01 / -0.15 / 0.44 | -0.14 (-0.08) | -0.36 (-1.0) | -0.33 | 8.0% | 0.06 (-0.08 gross_prof) | dead |
| R7 | `uncertainty_beta` | EPU index | w: 126/252/504 (base 252) | 0.43 / 0.11 / 0.76 | 0.47 (0.30) | 0.18 (1.6) | 0.17 | 1.7% | 0.15 (-0.10 ix_range_shock_e) | spiky |
| R4 | `mp_exposure_premium` | FOMC dates + TLT | n: 16/32/64 (base 32) | 0.11 / -0.18 / 0.18 | 0.18 (0.10) | -0.04 (-0.4) | -0.14 | 1.9% | 0.22 (0.22 value_composite) | weak |
| R6 | `fomc_cycle_xs` | FOMC calendar | w: 21/63/126 (base 63) | 0.24 / 0.20 / 0.32 | 0.23 (0.23) | 0.12 (0.3) | -0.81 | 43.3% | 0.05 (0.07 ix_ofi_last30_5) | weak |
| O16 | `activism_threat` | 13D + text peers + fundamentals | h: 126/252/504 (base 252) | 0.22 / -0.24 / 0.45 | 0.45 (0.28) | 0.08 (0.6) | 0.13 | 2.3% | 0.10 (-0.14 rx_sim_txt_mom12_1) | weak |
| F10 | `secondary_supply_recovery` | EDGAR offering events | h: 3/5/10 (base 5) | -0.30 / -0.32 / -0.25 (rank cells) | -0.25 (-0.33) | -0.07 (-0.3) | -0.91 | 6.6% | 0.16 (-0.21 cash_prof) | dead |
| L10 | `rival_deal_spillover` | EDGAR deal events + text peers | h: 32/63/126 (base 63) | 0.01 / -0.14 / 0.13 | -0.14 (-0.06) | 0.04 (0.3) | -0.50 | 3.5% | 0.17 (0.15 rx_sim_txt_mom12_1) | weak |
| L6 | `two_hop_peers` | text peers | w: 63/126/252 (base 126) | -0.24 / -0.33 / -0.06 | -0.22 (-0.27) | -0.08 (-0.8) | -0.73 | 3.7% | 0.23 (0.27 rx_sim_risk_mom126) | dead |
| S14 | `short_exdiv_cover` | dividends + FINRA | k: 3/5/10 (base 5) | 0.14 / -0.11 / 0.49 | 0.09 (-0.80) | 0.02 (0.1) | -2.26 | 22.4% | 0.15 (-0.22 div_month) | weak |
| F11 | `div_paydate_drip` | dividends | k: 3/5/10 (base 5) | 0.18 / 0.15 / 0.27 | 0.18 (0.58) | 0.08 (0.4) | -0.97 | 11.7% | 0.61 (-0.72 div_month) | weak (redundant: R2 vs library >= 0.5) |
| R10 | `nowcast_cyclical` | GDPNow + ETFs | w: 10/21/42 (base 21) | 0.15 / -0.08 / 0.82 | 0.07 (0.17) | -0.00 (-0.0) | -0.46 | 7.8% | 0.13 (0.13 rx_stat_peer_mom_out) | spiky |
| O7 | `skill_weighted_own` | 13F | L: 6/12/20 (base 12) | 0.81 / 0.72 / 0.87 | 0.78 (0.71) | 0.46 (3.4) | 0.52 | 2.0% | 0.58 (0.63 rx_event_inssell_own13f_63) | promising (redundant: R2 vs library >= 0.5) |
| L9 | `credit_to_equity` | ETF returns + fundamentals | w: 1/3/5 (base 3) | 0.20 / -0.05 / 0.53 | 0.17 (0.31) | 0.13 (0.9) | -1.01 | 19.0% | 0.25 (0.33 rx_fund_pmom12_1_k50) | spiky |
| F9 | `convert_hedge_pressure` | 424B prospectus covers (2012+) | h: 3/5/10 (base 5) | -0.36 / -0.45 / -0.23 (rank cells) | -0.36 (-1.08) | 0.32 (0.5) | -0.49 | 6.4% | 0.11 (-0.10 ivol) | dead |
| O11 | `flow_explained_return` | 13F + returns | n: 1/2/4 (base 2) | 0.70 / 0.67 / 0.75 | 0.72 (0.69) | 0.59 (4.3) | 0.42 | 3.0% | 0.72 (0.74 mom_12_1) | promising (redundant: R2 vs library >= 0.5) |
| F1 | `sp500_queue` | S&P 500 changes + fundamentals | k: 63/126/252 (base 126) | -0.07 / -0.07 / -0.07 (rank cells) | -0.07 (-0.22) | -0.62 (-2.4) | -0.23 | 2.3% | 0.08 (0.12 rev_volume_5d) | dead |
| R2 | `release_window_catchup` | release calendar + ETFs | h: 1/2/3 (base 2) | 0.31 / 0.23 / 0.38 | 0.26 (0.41) | 0.50 (2.2) | -0.49 | 12.0% | 0.46 (0.57 rev_1d) | weak |
| S11 | `implied_covering` | FINRA short volume + short interest (THIN) | h: 5/10/20 (base 10) | 0.08 / 0.08 / 0.16 | 0.08 (0.09) | 0.19 (0.9) | -0.13 | 0.9% | 0.24 (-0.26 ix_rv_e_21) | weak |

## Per idea

**S2 `svr_ex_retail`.** Each session, cross-sectional OLS (members) of FINRA SVR on retail buy
and retail sell volume over FINRA total volume (sub-penny TRF prints), the TRF share and log
dollar volume; the residual is "directional" shorting; signal = minus its w-session mean,
delayed one session (the FINRA file is posted after the close). The facilitation regression
explains only ~5% of the daily cross-sectional SVR variance (R² 0.03 in 2010, 0.05-0.06 in
2012-2019), so the residual is close to raw SVR; a raw-SVR comparison is S1. All six cells
are 1.07-1.23 gross with net 0.6-0.7 at h=20; IC t 2.0-2.6 except the base (1.99). Low
overlap with the library (top single correlation 0.28).

**S3 `short_into_weakness`.** Abnormal SVR (z against the stock's previous 63 sessions) on
days the stock fell against its SIC2 industry, summed over w sessions, negated, lagged one
session. Every cell is positive (0.42-0.58) with IC t 2.2-3.3, so the effect is consistent,
just below the 0.5 median; unsmoothed it is stronger (h0 gross 0.86-0.95) but costly
(turnover). As the catalogue expected it is partly short-term continuation (top correlation
hi52).

**S4 `short_news_day`.** Abnormal SVR on sessions with firm-specific Benzinga news (articles
tagging at most 3 tickers, by `known` session), linearly decayed over w sessions, negated,
lagged. Weak and IC near zero: on our off-exchange file the news-day conditioning does not
sharpen the shorting signal (cf. S2/S3).

**S6 `rule201_trigger`.** +1 where the 15:30 low is at least 10% under the previous close
(split- and dividend-adjusted reference), -1 for near misses (8-10%), 0 for other names, held
h sessions. ~550-1,500 triggers a year in the universe. The sign is the reverse of the
hypothesis: triggered names do worse than near misses (h0 gross -0.43 at h=2). Not flipped
(that would be choosing the sign in-sample). The z cells are degenerate (sparse events).

**O2 `own_press_asym` (four pre-registered cuts of `rx_own_press`).** All cuts use the parent's
holder-pressure formula (leave-one-out w-session return of the books of a stock's active 13F
holders, orthogonalised to own w/5-session and SIC2 returns); the parent
`rx_own_press_peer21_orth` has gross 1.42 / net 0.87 in-sample. *neg* (only holders whose
book fell): 0.62 median, weaker than the parent, so the effect is not concentrated in
losing holders. *fastconc* (holders weighted by Herfindahl x turnover percentile): 1.15
median, the strongest cut but 0.88 correlated with the parent. *liqbook* (weight = the
stock's book weight x its liquidity rank in the book, i.e. what a liquidating holder sells
first): 0.99 median. *stress* (parent traded only when the known VIX is above its trailing
252-session median, 41% of in-sample days): 1.08 median and net 0.76 on fewer than half the
days, so per active day the pressure effect is stronger in stress, as the fire-sale story
predicts. All four count as promising by the rule, but every one is redundant with the
library (adjusted R² 0.64-0.87): they confirm the parent rather than adding to it. If one is
used, *stress* is the candidate as a conditioning overlay on the parent.

**O1 `hf_qend_mark`.** Hedge-fund share of market cap (13F filers classed `hedge_fund` by
Form ADV, plus `private_fund` before the 2011-11 form change) x illiquidity percentile: long
over the last k sessions of the quarter, short over the first k of the next. Dead (median
-0.26). Unsmoothed h0 is only 0.04-0.18, so no quarter-end marking effect shows up in our
large-cap universe.

**O4 `own_13f_options`.** (Call notional minus naked-put notional of active filers) over
market cap, used from the snapshot for `age` sessions. Weak (0.32-0.39 gross) with a
contradiction: the base IC is significantly *negative* (t -4.1) while the gross Sharpe is
positive. The P&L comes from the tails, and on average more disclosed calls mean lower
returns (top correlation -0.36 with intraday momentum). Not usable as specified.

**F3 `index_share_rebal`.** Expected passive trade at the quarterly share-count update
(change in SEC share count since the last rebalance x passive 13F share x market cap over
21-session dollar volume): long the 10 sessions before the third Friday of Mar/Jun/Sep/Dec,
short the 10 after. Spiky (0.08-0.60, base IC t 1.6) and mostly net issuance (top correlation
0.46 with `net_issuance`).

**M5 `retail_liqsupply`.** The w-session sum of retail order imbalance (sub-penny prints to
15:30) on days with a below-normal retail share and a down move by 15:30, i.e. retail
buying that supplies liquidity. Promising by the rule (0.56-0.79, IC t 4.9) and strong
unsmoothed (h0 1.35-1.54), but it costs a lot at this turnover (net -0.59) and is redundant
with the ix retail-imbalance alphas (R² 0.62, top correlation 0.67 with
`ix_retail_oib_1530_5`). It is a conditional cut of an alpha we already have.

**R1 `macro_shock_diffusion`.** The SIC2-relative 252-session betas on rates (TLT), oil (USO),
credit (HYG-IEF), dollar (UUP) and gold (GLD), times each factor's w-session return,
z-scored and averaged. Dead (median -0.03): in daily data the within-industry reaction to
macro moves is not delayed.

**L1 `analyst_coaction_graph`.** Broker names parsed from Benzinga analyst-rating titles
(regex over items tagging at most 2 tickers; 263k actions, about 4,900 brokers after
alias cleaning). Edge = co-action by the same broker in the same session, trailing 24
months, cosine-normalised, top 10 peers. Signal = the peers' w-session return,
orthogonalised to own and SIC2 returns. Dead (median -0.05). The graph overlaps the text
peers (top correlation 0.44 with `rx_sim_txt_prop2`) and adds no lead-lag.

**R5 `aday_beta_gate`.** Industry-neutral only, as stated before evaluation: the 252-session
market beta at the close before an FOMC statement, employment, CPI or PPI session, zero on
other days. By the rule it is weak (headline 0.01-0.04), because the headline half-life
smooths a one-day bet away. Unsmoothed it is 0.76 gross with IC t 1.8: beta does pay on
announcement days. It is beta itself (style R² 0.95) and is best read as a timing gate for
a beta exposure rather than as an alpha.

**S12 `peer_short_flow`.** Minus the top-10 business-text peers' mean abnormal directional
shorting (S2 residual z, w-session mean), residual on the stock's own. Weak (median 0.03),
and the base IC is negative (t -2.1): peers' shorting carries no information beyond the
stock's own.

**R3 `fomc_constrained_lag`.** After an FOMC statement: minus the statement-day change in the
2-year yield (standardised on pre-2012 statements, used from the next session) x a
financial-constraint rank (small, levered, no dividend, low cash flow), held h sessions.
Dead (median -0.03).

**S5 `short_pre_ea`.** Abnormal directional shorting over the 5 sessions before the expected
earnings date (last year's date + 364 days), frozen and held h sessions after. Dead
(median -0.29). The pre-announcement shorting in the off-exchange file does not predict the
announcement drift.

**S1 `svr_slow`.** Minus the w-session mean of FINRA SVR, residual on the TRF share of volume.
All six cells are 1.07-1.28 gross, base net 0.77, turnover 2.2%; base IC t 1.8 (borderline by
the rule). It is the same signal as S2 (daily gross P&L correlation 0.93), which confirms
that the retail-facilitation adjustment in S2 removes little. One of S1/S2 is worth keeping,
not both. Low overlap with the library (adjusted R² 0.32).

**F7 `tom_cash_reversal`.** Mutual-fund-adviser 13F share: short over the 4 sessions before
the month's first session, long over the 4 from it (one session later from the T+2 switch).
The headline cells are 0.30-0.72 gross (labelled borderline), but the unsmoothed signal earns
nothing (h0 -0.07, IC t 1.0). The smoothed headline (h=20) is a slow average of an
alternating bet, so the turn-of-month mechanism itself is not supported. I treat it as
**dead in substance** even though the median passes 0.5.

**O13 `activist_13d_drift`.** First-time 13D of a filer in a security with an activist
purpose (board, strategy, sale, buyback, management or engagement intent; no deal),
linearly decaying over h sessions from `known`. The events are sparse (1.2% of names), so
it is judged on the rank cells only. Dead: the rank cells run -0.50 to -0.07 although the IC
is slightly positive. The documented post-13D drift is not visible in our large-cap
universe after the filing becomes public.

**L5 `common_blockholder`.** Graph of firms sharing a 5% (13D/13G) holder, restricted to holders
with at most 50 live blocks, top 10: the peers' w-session return, orthogonalised. Weak
(median 0.26, IC t 0.9).

**O5 `filing_day_copycat`.** On the session a 13F filing becomes public (the filer's earliest
filing for the quarter): value of its new positions over market cap x the filer's AUM
percentile among active filers, summed over filers and over the last h sessions.
Promising: the rank cells are 0.69-0.71 gross with base IC t 3.2 and modest library
overlap (adjusted R² 0.36). The z cells are 0.16-0.33, because the evaluator's z transform
winsorizes away much of this concentrated event signal. Base net is only 0.23 and the
style-residual net is -0.14, so it needs a cheaper implementation (slower half-life,
or larger events only) before it pays.

**S10 `arb_net_position`** (thin, 2018-2019 only). z of the quarterly change in hedge-fund 13F
ownership minus z of the log change in short interest. Dead (median -0.18).

**O3 `conf_reveal`.** Positions revealed by late (> 90 days) 13F NEW HOLDINGS amendments, i.e.
confidential treatment ending, from the XML era. Dead (median -0.02). The late amendments
are common (70% of names have one in a window), so the "reveal" is not a rare
informative event in our universe.

**S7 `ftd_constraint`.** Minus fails-to-deliver over shares outstanding (latest SEC
publication, used from its `known` date), n-session mean. Every cell is positive
(0.56-0.71, labelled borderline), but the base IC t is only 0.9 and net is about 0 at 4.6%
turnover. It leans to value (top correlation 0.27 with `ebit_ev`, style R² 0.27).

**F5 `qend_window_dressing`.** Over the last k sessions of a quarter: quarter-to-date rank x
active 13F ownership share, long winners and short losers; the reverse (frozen at the
quarter-end ranks) over the first k of the next quarter. Spiky (median 0.45, range -0.12
to 0.69), with no library overlap.

**O8 `short_term_inst_flow`.** Net buying by high-turnover 13F filers over the last n quarter
changes, over market cap. Weak (median 0.17, IC about 0).

**O6 `best_ideas_conviction`.** For each stock, the share of its active 13F holders that count
it among their top-k volatility-scaled tilts (portfolio weight minus market-cap weight).
Weak (median 0.19). Redundant with value (adjusted R² 0.62, top correlation -0.61 with
`value_composite`): best ideas are growth names.

**S8 `si_dtc`** (thin, 2018-2019). Minus days to cover. Weak (median 0.13, IC t -1.0).

**F2 `sp500_event_path`.** Non-merger S&P 500 deletions: short from `known` to the trade-day
close, long for h sessions after; additions: short for 14 sessions after the trade day.
Sparse, so judged on the rank cells: weak (0.33-0.41). The headline comes from the
smoothed long-after-deletion leg. Unsmoothed the base is -0.19.

**S9 `short_utilisation`** (thin). Short interest in dollars over 13F dollar holdings
(lendable-supply proxy). Dead (median -0.06).

**O14 `stake_switch_exit`.** +1 for h sessions after a holder switches from 13G to 13D
(passive to active), -1 for h/3 sessions after a 13D holder drops below 5%. Pre-registered
as sparse, so judged on the rank cells: 0.65 / 0.89 / 1.01 gross, base net 0.80, turnover
5.3%, base IC t 1.6 (2.3 at h=252); borderline by the rule. The z cells turned out not
degenerate (1.5-2.8% of names are non-zero) and are also positive (0.80-1.08). Low
library overlap (adjusted R² 0.10). This is one of the better new candidates. The event
count is modest, so it needs an event-level check (per-year, switch vs exit legs).

**O17 `benchmark_intensity`.** Minus the change in quasi-indexer (filers with more than 1,000
positions) ownership over n quarters. Spiky (0.15-0.53, IC about 0), partly reversed
momentum.

**R8 `vix_vov_beta`.** Minus the betas of the market-residual return on VIX and VVIX log
changes. Weak (median 0.11). It is mostly idiosyncratic volatility (top correlation 0.31
with `ivol`).

**O15 `feb_13g_dump`.** Sum of the changes in percent held reported in 13G amendments filed in
the last h sessions, counting only filers with at most 50 distinct 13G subjects so far
(a running, point-in-time count). Dead (median -0.17).

**O9 `breadth_change`.** Change in the number of 13F holders (among filers present in both
quarters) over n quarters, residual on 12-1 momentum. Spiky (0.14-0.78, base IC t 3.9 but
gross 0.45, net about 0); moderately related to earnings-revision signals (top correlation
0.30 with `sue_rev`).

**R9 `inflation_beta_signed`.** Beta on a breakeven proxy (TIP minus IEF) x the sign of minus
the 63-session SPY-TLT correlation. Consistently negative (-0.51 to -0.77, IC t -2.5): the
reverse of the hypothesis, and largely value (R² 0.50, top correlation 0.56 with
`value_composite`). Not flipped.

**O10 `inst_persistence_flip`.** z of the last quarter's change in 13F ownership minus z of the
change over the n quarters before it. Promising by the rule (0.43-0.59, IC t 3.0) but
redundant with the library (adjusted R² 0.54; residual momentum, earnings revisions).

**S13 `short_weekend`.** S1 short pressure, long from the Thursday close into Friday and short
from the week's last close into Monday. The headline cells are positive (0.29-0.82) only
because smoothing at h=20 turns the alternating bet into a slow S1 exposure. The bet as
specified loses strongly: h0 -1.49, IC t -5.1 to -5.4 in every cell. Heavily shorted names
do relatively *worse* Thursday to Friday and better over the weekend, the opposite of the
covering story. **Dead in substance.** Because the effect is strong, the reversed version
is a candidate for a fresh, pre-registered test on other data (it was not flipped here).

**O12 `hf_crowding_unwind`.** On sessions with the known VIX above its trailing median: minus
(fast-active 13F holdings over 21-session dollar volume) x the holders' negative w-session
book-return z (crowded names whose holders are losing). Promising: 0.37-0.96 (five of six
cells 0.83-0.96), base IC t 2.4, little library overlap (adjusted R² 0.14). Base net 0.23 at
18% turnover; the style-residual net is 0.35. A distinct new candidate, related in spirit
to the O2 *stress* cut but with low overlap with the parent pressure alphas.

**F6 `tax_loss_owner_calendar`.** From October 15, short year-to-date losers x
mutual-fund-adviser 13F share (calendar year-to-date: a proxy, since fund fiscal years end
in October); from December 10, short losers x (1 - 13F share). Long the frozen scores for the
first k sessions of November and January. Dead (median -0.01, h0 about 0): no tax-loss
calendar effect in our large-cap universe.

**R7 `uncertainty_beta`.** Minus the beta of the market-residual return on daily changes of
the economic policy uncertainty index (as published; covers 66% of in-sample rows).
Spiky (0.11-0.76, IC t 1.6), with no library overlap.

**R4 `mp_exposure_premium`.** Minus the beta of the SIC2-relative return on TLT over the last n
FOMC statement days (the return-based variant). Weak (median 0.11, IC about 0).

**R6 `fomc_cycle_xs`.** Industry-neutral only, as stated before evaluation: 63-session
volatility, long in even FOMC-cycle weeks (Cieslak-Morse-Vissing-Jorgensen weeks
measured on the return day), short in odd weeks. Weak (0.20-0.32 gross, IC t 0.3) with 43%
turnover: the market-level cycle does not carry over to the volatility cross-section here.

**O16 `activism_threat`.** Share of the top-10 business-text peers with a first-time
activist 13D in the last h sessions x own vulnerability (book-to-price and low payout
ranks). Weak (median 0.22, range -0.24 to 0.45).

**F10 `secondary_supply_recovery`.** Long for h sessions after a share offering becomes public
(EDGAR offering or resale prospectus, no note programmes), sized by the day-0 fall against
the industry. Sparse, so judged on the rank cells: dead (-0.32 to -0.25). Post-offering
names keep underperforming rather than recovering.

**L10 `rival_deal_spillover`.** Weighted count of top-10 text peers that became takeover
targets (third-party tender offer, merger proxy, going-private) in the last h sessions; own
targets excluded. Weak (median 0.01).

**L6 `two_hop_peers`.** Peers of peers in the business-text graph (A^2 without first-order
peers and self, top 10): the mean w-session SIC2-relative return, orthogonalised to own and
first-order peer returns. Dead (median -0.24). Second-order neighbours carry no extra
lagged information.

**S14 `short_exdiv_cover`.** Declared dividends: yield x rank of persistent short volume
(S1), long over the k sessions before the ex-date and short over the k after (used from the
session after the declaration). Weak by the headline (median 0.14). Unsmoothed it is the
reverse of the hypothesis (h0 -0.74 to -0.80). Not flipped.

**F11 `div_paydate_drip`.** Yield: long at the close before the pay date, short for k sessions
after. The headline is weak (0.15-0.27; 12% turnover), but unsmoothed it is 0.58-0.59 gross.
That is the documented pay-date effect, and the library already holds it through the
dividend-month alpha (adjusted R² 0.61, correlation -0.72 with `div_month`). Redundant.

**R10 `nowcast_cyclical`** (from 2014-05 only). GDPNow revisions summed over w sessions
(scaled by their expanding RMS) x the 252-session beta of the SIC2-relative return on XLI
minus XLP. Spiky (-0.08 to 0.82, IC about 0): one cell carries the result.

**O7 `skill_weighted_own`.** Holdings-weighted mean skill of a stock's active 13F holders
(npos 10-500). Skill = the sum of the filer's last <= L realised quarterly SIC2-relative
book returns over (n + 4), measured from snapshot to snapshot and used only once realised.
Promising: all six cells 0.72-0.87, IC t 3.4-4.0, base net 0.52 at 2% turnover. But it
overlaps the library (adjusted R² 0.58; top correlation 0.63 with
`rx_event_inssell_own13f_63`) and style (R² 0.45). The style-residual net is 0.27. It
counts as redundant by the R² flag, but it is the cleanest of the 13F "who holds it"
signals.

**L9 `credit_to_equity`** (daily-close version). Beta of the SIC2-relative return on the
credit return beyond the market (HYG minus IEF, residual on SPY) x the credit return over
the last w sessions x leverage rank. Spiky (-0.05 to 0.53, IC t 0.9) at 19% turnover.

**F9 `convert_hedge_pressure`.** Long from the close of day 0 for h sessions after a
convertible offering (overnight 424B covers typed convertible by the intraday team's
parser; about 400 events in 2012-2019). Sparse, so judged on the rank cells: dead (-0.45 to
-0.23; h0 -1.07). Prices keep falling after day 0, the reverse of the recovery hypothesis
and consistent with issuers timing overvaluation.

**O11 `flow_explained_return`.** Each quarter, an OLS of the stock's quarter return on 13F net
buying over market cap. Signal: z of the unexplained part over the last n quarters minus z
of the flow-explained part 2-6 quarters back. Promising by the rule (0.67-0.75, IC t 4.3),
but it is momentum (adjusted R² 0.72, top correlation 0.74 with `mom_12_1`, style R² 0.58).
13F net buying explains only 1-2% of the cross-section of quarterly returns, so the split
leaves "unexplained" approximately equal to the whole return. Redundant.

**F1 `sp500_queue`: first run discarded for look-ahead.** Universe non-members of the S&P 500
passing size (>= the 10th percentile of members' market cap) and GAAP-profit (TTM and
latest quarter > 0) proxies: size rank among them x exp(-sessions since becoming eligible /
k). The first evaluation used `intraday/alphas/r2_flows.sp500_members` for membership. That
function marks a security as a non-member before its first change if that change is an
addition, so it **knows which names will be added**. About 49 names a day were "eligible",
mostly future additions, and the result (1.23-1.35 gross, IC t -3.4) is look-ahead.
I replaced it with a point-in-time reconstruction (`fl_events.sp500_members_pit`): the
status comes from the latest change public by t, and names with no public change are
filled by market cap at t. I re-ran the same six cells (the grid is unchanged). Now about 4
names a day are eligible, and they are 6.5x more likely than other non-members to be added
within a year. That is below 1% of names, so judged on the rank cells: **dead** (-0.07,
IC t -2.4; z cells empty). The same look-ahead sits in `r2_flows.sp500_members` wherever it
is used for non-members.

**R2 `release_window_catchup`** (daily-close version: under same-close execution the session
close is the information set). On FOMC statement, employment, CPI and PPI sessions: the
implied move from SPY/TLT exposures estimated on the previous 40 release days, minus the
actual return, held h sessions. Weak (0.23-0.38). Base IC t 2.2, but it is mostly one-day
reversal (top correlation 0.57 with `rev_1d`).

**S11 `implied_covering`** (thin, 2018-2019). Short volume since the last short-interest
report (FINRA off-exchange short volume scaled to consolidated volume, from the trade
date T-2 of each settlement) minus the change in short interest, over shares, held h
sessions after the report becomes public. Weak (0.08-0.16).

## Run status

All 59 built ideas are evaluated. From 22:50 to 00:02 every evaluation on the machine was
blocked by a slot deadlock between other groups' 3-worker pools (diagnosed by this group;
the coordinator cleared it and fixed `library.run`). After that, each idea's six cells ran
as one in-process `alpha eval --workers 1` call from a queue.

## Not built / deferred

| id | idea | reason |
|---|---|---|
| M5 (herding half) | `retail_herding_split` | built by the px group as `dx_retail_herding_split`; only the liquidity-supply half is here (`dx_retail_liqsupply`) |
| L2 | `foreign_ops_leadlag` | built by the fn group (`dx_geo_segment_mom`) |
| L7 | `competition_centrality` | built by the fn group (`dx_competition_centrality`) |
| F8 | `comp_window_selling` | built by the fn group (`dx_comp_window_selling`) |
| L3 | `stake_nav_leadlag` | built (`fl_flow._l3`: 13D/13G stakes filed by companies that are themselves panel securities), but almost no holder's live 5% stakes in other panel members reach 5% of its own market cap (the filers matching panel CIKs are mostly banks and brokers filing 13Gs): the signal is zero everywhere, so it is left unregistered |
| L4 | `board_interlock` | no director-level data locally (no DEF 14A director parse) |
| L8 | `segment_conglomerate` | needs free-text XBRL segment names mapped to SIC2 industries. The segment axis has about 9,600 distinct member names across 1,700 filers, and the most common are geographic or generic (AllOther, Corporate, International, NorthAmerica, Retail, Services...). A keyword map would cover a minority, and `rx_sim_pc_other126` already covers the returns-based version |
| F4 | `russell_band_migration` | ranking needs total market caps of all US stocks incl. REITs and names outside our panel (and last year's membership for the 2.5% band); only the panel's market caps are point in time here. One event a year (8 in-sample) |
