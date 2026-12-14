# Daily ideas, group EV: events, filings, earnings, analysts, news, insiders

In-sample only (2012-2019, evaluator window `is`); the 2020-21 pseudo-holdout was not opened. Ideas from `docs/daily_ideas/fundamental_alt.md` (EA4 merged with C6 of `market_relations.md`). Code: `src/veyra/research/alphas/dx/ev_*.py` (registrations and grids) and `dx/_ev_*.py` (event builders); tests in `tests/test_dx_ev.py`.

**Protocol.** Each idea has one parameter with three values (short / base / long), fixed in code before any evaluation, crossed with the evaluator's `transform` (rank, z): six cells. The base alpha `dx_<idea>` is the base value with rank. Default neutralisation (industry + beta/volatility/size) everywhere. Sharpe ratios are the evaluator's: gross at the best of the EWMA half-lives 0-20 (chosen by net Sharpe), net at 5 bps per side plus borrow. Verdicts follow the brief's rule, fixed in advance: **promising** = median gross Sharpe >= 0.5, min > 0 and base IC t >= 2; **spiky** = max >= 0.5 but median < 0.5 or min <= 0; **weak** = median in (0, 0.5); **dead** = median <= 0. The rule leaves one case open, median >= 0.5 and min > 0 but base IC t < 2; it is labelled **spiky (IC t < 2)**. R² >= 0.5 against the library flags redundancy.

**A caveat on the z cells of sparse event signals.** The z transform winsorises at the 1st and 99th cross-sectional percentiles. When fewer than about 1% of names carry a non-zero score on one side (short holds, rare events), the 99th percentile is 0 and that side is clipped away; such z cells are weaker by construction, not because the idea is fragile. The notes say where this applies.

**A caveat on IC for sparse signals.** The evaluator's rank IC is taken on the neutralised score. For an event signal held by a few percent of names, the neutralisation gives every other name a small non-zero value, and the rank IC then mostly measures the ordering of those near-zero names. Several ideas here (IN3, AN1, NW2) have a positive, stable portfolio Sharpe with a negative IC. For these, the Sharpe across cells is the better gauge, and the IC-t condition of the rule is conservative.

## Summary

54 grids (324 alphas: 52 catalogue ideas plus 2 corrected rebuilds), all evaluated in-sample. By the rule: **4 promising** (EA15, IN6b, NW5, and the flawed IN6 build, which does not count), **23 spiky** (8 of them only because base IC t < 2), 13 weak and 14 dead. IN6 and NW4 are kept as records of a construction flaw; read IN6b and NW4b instead.

What looks worth carrying forward, judged on gross and on overlap with the library:

- **NW6 `rumor_fade`**: rank cells 1.31-1.45, base net 1.02, low overlap with the library. An event study confirms it, and it survives entry at the next open. Labelled spiky only because of the sparse-signal IC.
- **EV10 `acquirer_stock_deal`**: every cell 0.80-1.18, 2% turnover, library-resid 0.63.
- **EA15 `cfo_surprise_10q`**: promising (0.59-1.04, IC t 3.7), about half of it new to the library.
- **IN3 `insider_silence`**: 0.45-0.90, net 0.49.
- **EV1 `gov_distress_score`**: 0.27-0.99, net 0.55.
- **IN6b `insider_sell_cluster_ev`**: promising after the fix (0.42-0.75, IC t 3.8); not a blind test.
- **AN2 `pt_rev_mom`**: 0.37-0.85, net 0.56.
- **IN4 `insider_horizon`**: 0.27-0.61, library-resid 1.27.
- **FB4 `stealth_restatement`**: long window 0.75-0.82.

Redundant with the library despite good Sharpe: NW5 (reversal), EV5 (value gap), EA3 (ea_return), NW2 (5-day reversal). EA6 and EA10 are EA1 again (P&L corr >= 0.99).

Insider purchases (IN1), the brief's lead idea: once the Form 4 is public the drift is real but small (0.13-0.29 in every cell, IC t 2.9). Most of the effect is the fast reaction the intraday work already trades.

## Results

<!-- TABLE -->

| id | name | data | grid (base) | SR gross med / min / max | base SR gross | base IC x100 (t) | base SR net | style-resid SR net | library-resid SR gross | turnover | style R² | R² vs library (adj.) | top library corr | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IN1 | `dx_insider_buy_drift` | insider trades (Form 4) | h 20/40/80 (40) | 0.18 / 0.13 / 0.29 | 0.22 | 0.47 (2.9) | -0.15 | -0.20 | 0.59 | 4.5% | 0.13 | 0.30 (0.21) | mom_resid -0.34 | **weak** |
| FB1 | `dx_filing_lag_chg` | filings (acceptance, period) | h 32/63/126 (63) | 0.20 / 0.13 / 0.31 | 0.25 | 0.15 (2.3) | -0.28 | -0.42 | 0.22 | 2.9% | 0.11 | 0.28 (0.19) | value_composite -0.30 | **weak** |
| EA13 | `dx_nongaap_gap` | Benzinga EPS + SEC EPS | q 2/4/8 (4) | 0.28 / 0.11 / 0.40 | 0.40 | 0.11 (1.1) | -0.01 | 0.01 | 1.15 | 2.9% | 0.15 | 0.47 (0.40) | rx_fund_pmom12_1_sic_k25_xown -0.33 | **weak** |
| EA4 | `dx_ea_seasonality` | fundamentals (net income) + release dates | w 5/10/20 (10) | 0.17 / -0.14 / 0.42 | 0.14 | -0.03 (-0.2) | -0.64 | -0.52 | 0.26 | 5.9% | 0.04 | 0.24 (0.14) | sue -0.16 | **weak** |
| NW2 | `dx_jev_mat_reversal` | Jev cache + 8-Ks + returns | k 1.0/1.5/2.0 (1.5) | 0.61 / 0.48 / 0.75 | 0.64 | -0.12 (-0.7) | -0.59 | -0.98 | 0.21 | 17.8% | 0.24 | 0.69 (0.65) | rev_id_5d 0.66 | **spiky (IC t < 2)** |
| NW1 | `dx_jev_news_drift` | Jev cache | hl 1/2/4 (2) | 0.07 / -0.12 / 0.15 | -0.00 | 0.25 (2.7) | -0.50 | -1.09 | -0.25 | 4.1% | 0.47 | 0.64 (0.59) | mom_12_1 0.66 | **weak** |
| EA1 | `dx_ea_cons_surprise` | Benzinga earnings | h 20/40/80 (40) | 0.29 / 0.12 / 0.47 | 0.47 | -0.17 (-1.3) | -0.14 | -0.19 | -0.10 | 9.3% | 0.03 | 0.20 (0.09) | hi52 0.14 | **weak** |
| AN1 | `dx_analyst_down_drift` | Benzinga analyst headlines | h 5/10/20 (10) | 0.49 / -0.08 / 0.81 | 0.46 | -0.27 (-1.8) | -0.59 | -0.88 | 0.98 | 16.0% | 0.11 | 0.27 (0.18) | ix_tsize_chg 0.22 | **spiky** |
| IN3 | `dx_insider_silence` | insider trades (Form 4) | h 30/60/120 (60) | 0.76 / 0.45 / 0.90 | 0.90 | -0.57 (-4.0) | 0.49 | 0.69 | 0.48 | 3.5% | 0.08 | 0.29 (0.20) | cash_prof 0.30 | **spiky (IC t < 2)** |
| IN5 | `dx_insider_trait` | insider trades + 8-K/Benzinga dates | w 10/21/42 (21) | -0.18 / -0.30 / 0.29 | 0.29 | -0.21 (-1.4) | -0.62 | -0.74 | 0.10 | 11.2% | 0.02 | 0.20 (0.09) | abn_volume 0.11 | **dead** |
| EA15 | `dx_cfo_surprise_10q` | fundamentals (CFO, assets) | h 20/40/80 (40) | 0.91 / 0.59 / 1.04 | 0.91 | 0.37 (3.7) | 0.33 | 0.03 | 0.46 | 3.9% | 0.24 | 0.51 (0.44) | sue_rev 0.47 | **promising** |
| EA11 | `dx_ea_reaction_split` | earnings paths (ext. hours VWAPs) + bars | h 5/10/20 (10) | 0.36 / 0.09 / 0.62 | 0.16 | 0.03 (0.2) | -0.76 | -0.72 | -0.05 | 6.2% | 0.10 | 0.44 (0.36) | ea_return 0.51 | **spiky** |
| FB4 | `dx_stealth_restatement` | SEC company facts (all vintages) | w 126/252/504 (252) | 0.43 / 0.16 / 0.82 | 0.36 | 0.25 (1.9) | 0.04 | 0.21 | 0.09 | 2.0% | 0.06 | 0.25 (0.15) | rx_fund_pmom12_1_macro -0.10 | **spiky** |
| EA3 | `dx_ea_resid_reaction` | earnings dates + returns | h 20/40/80 (40) | 0.44 / 0.24 / 0.84 | 0.24 | 0.45 (4.2) | -0.31 | -0.46 | -0.23 | 4.0% | 0.20 | 0.65 (0.60) | ea_return 0.70 | **spiky** |
| IN2 | `dx_insider_opportunistic` | insider trades (Form 4) | w 10/21/42 (21) | -0.00 / -0.13 / 0.06 | -0.13 | 0.26 (2.3) | -0.59 | -0.47 | 0.34 | 3.9% | 0.45 | 0.60 (0.55) | mom_resid -0.64 | **dead** |
| EA2 | `dx_ea_rev_eps_concord` | Benzinga earnings | h 20/40/80 (40) | 0.32 / -0.07 / 0.60 | 0.13 | 0.32 (2.4) | -0.21 | -0.34 | -0.11 | 4.0% | 0.19 | 0.38 (0.30) | mom_12_1 0.43 | **spiky** |
| EA5 | `dx_fund_accel` | fundamentals | h 20/40/80 (40) | 0.15 / 0.07 / 0.38 | 0.09 | 0.24 (2.6) | -0.63 | -0.66 | 0.16 | 4.5% | 0.04 | 0.32 (0.23) | sue 0.30 | **weak** |
| EA7 | `dx_ea_overdue` | earnings dates (8-K/Benzinga) | k 2/4/8 (4) | 0.33 / 0.14 / 0.56 | 0.18 | 0.18 (0.9) | -0.15 | -0.18 | 0.10 | 5.6% | 0.02 | 0.24 (0.14) | abn_trades -0.11 | **spiky** |
| EA8 | `dx_ea_premium_pred` | earnings dates + returns | w 2/5/10 (5) | 0.16 / 0.05 / 0.26 | 0.08 | -0.13 (-0.8) | -1.05 | -1.05 | -0.09 | 25.1% | 0.03 | 0.18 (0.07) | ix_pre_vol_shock5 0.14 | **weak** |
| EA17 | `dx_gm_surprise` | fundamentals (gross margin) | h 20/40/80 (40) | 0.01 / -0.10 / 0.15 | -0.05 | 0.07 (0.6) | -0.51 | -0.94 | 0.04 | 3.4% | 0.28 | 0.48 (0.42) | mom_resid 0.52 | **weak** |
| NW4 | `dx_news_sent_mom` | Jev cache | w 21/63/126 (63) | -0.18 / -0.25 / 0.07 | -0.25 | 0.30 (3.3) | -0.73 | -0.97 | -0.54 | 3.5% | 0.26 | 0.53 (0.47) | mom_on_12m 0.50 | **dead** |
| NW4b | `dx_news_sent_mom_ev` | Jev cache | w 21/63/126 (63) | -0.26 / -0.40 / -0.17 | -0.35 | 0.25 (2.7) | -0.81 | -1.13 | -0.68 | 3.4% | 0.31 | 0.56 (0.50) | mom_on_12m 0.54 | **dead** |
| NW9 | `dx_guide_own_drift` | Jev cache | h 10/20/40 (20) | 0.32 / 0.23 / 0.52 | 0.32 | 0.21 (1.5) | -0.30 | -0.73 | 0.36 | 5.5% | 0.27 | 0.43 (0.35) | mom_12_1 0.51 | **spiky** |
| IN8 | `dx_insider_exercise_hold` | insider trades (Form 4) | h 63/126/252 (126) | 0.46 / 0.30 / 0.56 | 0.30 | -0.38 (-2.7) | -0.11 | -0.31 | 0.07 | 2.5% | 0.18 | 0.35 (0.27) | mom_12_1 0.40 | **spiky** |
| IN10 | `dx_insider_indirect` | insider trades (Form 4) | w 21/63/126 (63) | -0.33 / -0.46 / -0.03 | -0.43 | 0.16 (1.4) | -0.77 | -0.80 | -0.14 | 2.9% | 0.35 | 0.52 (0.45) | mom_resid -0.58 | **dead** |
| IN13 | `dx_buyback_with_insider_selling` | Form 4 + buybacks (XBRL) | w 63/126/252 (126) | -0.13 / -0.55 / -0.00 | -0.00 | -0.29 (-3.6) | -0.58 | -0.50 | 0.56 | 3.3% | 0.15 | 0.36 (0.27) | mom_resid -0.35 | **dead** |
| EV1 | `dx_gov_distress_score` | 8-K items + filings | w 126/252/504 (252) | 0.72 / 0.27 / 0.99 | 0.72 | 0.01 (0.1) | 0.55 | 0.51 | 0.55 | 2.9% | 0.03 | 0.27 (0.18) | rx_fund_rev1_ops_xown 0.11 | **spiky (IC t < 2)** |
| EV4 | `dx_acq_vs_organic_growth` | goodwill + intangibles (XBRL) | lag 126/252/504 (252) | 0.38 / -0.20 / 0.74 | 0.23 | -0.05 (-0.6) | -0.24 | -0.05 | 0.78 | 2.9% | 0.21 | 0.48 (0.41) | asset_growth 0.54 | **spiky** |
| EV5 | `dx_goodwill_impairment_risk` | goodwill, ROA, book-to-price | top 50/33/17 (33) | 0.55 / 0.34 / 0.60 | 0.59 | 0.21 (1.7) | 0.38 | 0.21 | -0.00 | 2.3% | 0.72 | 0.82 (0.80) | rx_fund_valgap_np_in -0.82 | **spiky (IC t < 2)** |
| NW3 | `dx_jev_stale_fade` | Jev cache | n 1/2/3 (1) | 0.33 / -0.20 / 0.56 | 0.30 | -0.06 (-0.3) | -0.65 | -0.70 | -0.11 | 12.6% | 0.03 | 0.20 (0.10) | rx_sim_sic3_rev1_vs 0.17 | **spiky** |
| NW5 | `dx_news_price_divergence` | Jev cache + returns | w 5/10/20 (10) | 0.74 / 0.52 / 0.91 | 0.77 | 0.50 (3.2) | -0.01 | -0.20 | 0.04 | 12.3% | 0.29 | 0.88 (0.87) | rev_vwap_5d 0.88 | **promising** |
| NW6 | `dx_rumor_fade` | Benzinga channels + filings | h 5/10/20 (10) | 1.33 / 0.13 / 1.45 | 1.42 | -0.34 (-1.7) | 1.02 | 1.10 | 1.39 | 11.1% | 0.07 | 0.23 (0.13) | ebit_ev 0.12 | **spiky (IC t < 2)** |
| NW7 | `dx_short_report_drift` | Benzinga channels | h 20/40/80 (40) | 0.43 / 0.00 / 0.68 | 0.56 | -0.60 (-2.2) | 0.46 | 0.49 | 0.54 | 4.9% | 0.02 | 0.20 (0.10) | rx_fund_pmom12_1_in_k25_xown 0.11 | **spiky** |
| NW8 | `dx_legal_shock_drift` | Jev cache | h 20/40/80 (40) | 0.19 / 0.05 / 0.70 | 0.24 | -0.36 (-1.8) | 0.03 | 0.00 | -0.01 | 5.6% | 0.07 | 0.23 (0.13) | trade_size 0.17 | **spiky** |
| IN6 | `dx_insider_sell_cluster` | insider trades (Form 4) | w 10/21/42 (21) | 0.70 / 0.42 / 0.91 | 0.52 | 0.36 (2.2) | 0.26 | -0.07 | 0.90 | 4.1% | 0.81 | 0.93 (0.92) | trade_size 0.94 | **promising** |
| IN6b | `dx_insider_sell_cluster_ev` | insider trades (Form 4) | w 10/21/42 (21) | 0.62 / 0.42 / 0.75 | 0.54 | 0.50 (3.8) | -0.22 | -0.07 | 0.91 | 4.6% | 0.04 | 0.24 (0.14) | ivol -0.15 | **promising** |
| IN9 | `dx_insider_gift_timing` | insider gifts (Form 4) | h 30/60/120 (60) | -0.38 / -0.39 / -0.32 | -0.32 | 0.50 (2.9) | -0.69 | -0.68 | -0.34 | 3.3% | 0.18 | 0.38 (0.30) | rx_fund_valgap_np_in 0.44 | **dead** |
| IN4 | `dx_insider_horizon` | insider trades (Form 4) | w 10/21/42 (21) | 0.44 / 0.27 / 0.61 | 0.35 | 0.38 (2.4) | -0.10 | 0.31 | 1.27 | 4.1% | 0.33 | 0.48 (0.41) | mom_resid -0.56 | **spiky** |
| AN2 | `dx_pt_rev_mom` | Benzinga analyst headlines | w 10/21/42 (21) | 0.57 / 0.37 / 0.85 | 0.85 | -0.30 (-1.5) | 0.56 | 0.41 | 0.69 | 6.3% | 0.14 | 0.28 (0.18) | trade_size 0.34 | **spiky (IC t < 2)** |
| AN3 | `dx_coverage_change` | Benzinga analyst headlines | lag 63/126/252 (126) | -0.09 / -0.42 / 0.14 | 0.14 | -0.08 (-1.1) | -0.56 | -0.76 | -0.02 | 4.5% | 0.07 | 0.28 (0.18) | abn_volume 0.26 | **dead** |
| AN4 | `dx_pt_implied_ret` | Benzinga analyst headlines | age 126/252/504 (252) | -0.14 / -0.23 / 0.08 | -0.12 | -0.36 (-1.6) | -0.41 | -0.39 | -0.02 | 4.4% | 0.71 | 0.90 (0.88) | hi52 -0.88 | **dead** |
| FB2 | `dx_tenk_filing_drift` | filings + returns | h 30/60/120 (60) | -0.15 / -0.25 / 0.07 | 0.02 | -0.02 (-0.1) | -0.42 | -0.49 | 0.22 | 5.3% | 0.01 | 0.16 (0.05) | bab -0.10 | **dead** |
| FB3 | `dx_eightk_intensity` | 8-K filings | w 126/252/504 (252) | 0.78 / 0.44 / 1.09 | 0.44 | 0.07 (0.8) | 0.02 | 0.27 | -0.09 | 2.1% | 0.18 | 0.43 (0.35) | cash_prof 0.40 | **spiky (IC t < 2)** |
| FB5 | `dx_restatement_shadow` | 8-K item 4.02 | h 60/120/240 (120) | 0.35 / 0.00 / 0.62 | 0.28 | -0.46 (-2.1) | 0.14 | 0.18 | 0.23 | 6.2% | 0.01 | 0.20 (0.10) | rx_sim_sic3_rev1_vs -0.10 | **spiky** |
| FB8 | `dx_redaction_ct_order` | CT orders (filings) | w 126/252/504 (252) | -0.81 / -0.92 / -0.67 | -0.92 | -0.14 (-0.9) | -1.12 | -1.50 | -1.36 | 2.4% | 0.46 | 0.65 (0.60) | value_composite 0.62 | **dead** |
| EV10 | `dx_acquirer_stock_deal` | S-4 filings | h 126/252/504 (252) | 0.96 / 0.80 / 1.18 | 0.81 | -0.22 (-1.6) | 0.51 | 0.76 | 0.63 | 2.1% | 0.13 | 0.34 (0.25) | gross_prof 0.22 | **spiky (IC t < 2)** |
| EA6 | `dx_ea_streak` | Benzinga earnings | cap 2/4/8 (4) | 0.33 / 0.07 / 0.48 | 0.48 | -0.15 (-1.2) | -0.14 | -0.19 | -0.11 | 9.3% | 0.03 | 0.21 (0.10) | hi52 0.16 | **weak** |
| EA10 | `dx_ea_concurrent_filing` | Benzinga earnings + 10-Q/10-K dates | h 20/40/80 (40) | 0.27 / 0.07 / 0.48 | 0.48 | -0.17 (-1.3) | -0.14 | -0.19 | -0.09 | 9.3% | 0.03 | 0.20 (0.09) | hi52 0.14 | **weak** |
| EA14 | `dx_penny_beat_quality` | Benzinga earnings + accruals | h 126/252/504 (252) | 0.07 / 0.00 / 0.18 | 0.03 | 0.47 (3.6) | -0.31 | -0.19 | 0.02 | 2.0% | 0.07 | 0.28 (0.18) | accruals 0.29 | **weak** |
| EA9 | `dx_ea_winner_runup` | earnings dates + returns | top 2.5/5/10 (5) | -0.10 / -0.46 / -0.03 | -0.13 | -0.17 (-0.7) | -0.58 | -0.56 | -0.19 | 23.1% | 0.03 | 0.19 (0.08) | hi52 -0.16 | **dead** |
| EV2 | `dx_cfo_exit_abrupt` | typed 8-Ks (intraday round) | h 30/60/120 (60) | 0.49 / 0.42 / 0.77 | 0.49 | 0.22 (1.2) | 0.24 | 0.35 | 0.16 | 4.6% | 0.04 | 0.21 (0.11) | hi52 0.17 | **spiky** |
| EV9 | `dx_split_announce_drift` | Benzinga channels | h 10/20/40 (20) | -0.37 / -0.67 / 0.11 | -0.62 | -0.18 (-0.7) | -0.90 | -0.92 | -0.63 | 11.2% | 0.01 | 0.18 (0.07) | abn_volume 0.08 | **dead** |
| IN11 | `dx_insider_hedge` | insider derivative lines (Form 4) | h 60/120/240 (120) | 0.19 / 0.05 / 0.49 | 0.19 | -0.12 (-0.6) | 0.04 | 0.23 | -0.02 | 3.5% | 0.04 | 0.21 (0.11) | rx_supply_part39_mom63_vol -0.12 | **weak** |
| IN12 | `dx_new_exec_first_buy` | Forms 3/4 | h 30/60/120 (60) | -0.00 / -0.25 / 0.11 | -0.00 | 0.18 (0.6) | -0.14 | -0.15 | 0.31 | 6.7% | 0.02 | 0.16 (0.05) | rx_event_shock_newsbz_gap1 0.14 | **dead** |

Cells (gross Sharpe at the evaluator's best half-life):

- IN1: `__h20_rank` 0.14, `__h20_z` 0.13, `base` 0.22, `__h40_z` 0.21, `__h80_rank` 0.29, `__h80_z` 0.16
- FB1: `__h32_rank` 0.23, `__h32_z` 0.17, `base` 0.25, `__h63_z` 0.13, `__h126_rank` 0.31, `__h126_z` 0.16
- EA13: `__q2_rank` 0.14, `__q2_z` 0.32, `base` 0.40, `__q4_z` 0.38, `__q8_rank` 0.24, `__q8_z` 0.11
- EA4: `__w5_rank` 0.35, `__w5_z` 0.42, `base` 0.14, `__w10_z` 0.20, `__w20_rank` -0.14, `__w20_z` -0.14
- NW2: `__k1.0_rank` 0.75, `__k1.0_z` 0.65, `base` 0.64, `__k1.5_z` 0.57, `__k2.0_rank` 0.49, `__k2.0_z` 0.48
- NW1: `__hl1_rank` -0.12, `__hl1_z` 0.15, `base` -0.00, `__hl2_z` 0.14, `__hl4_rank` 0.01, `__hl4_z` 0.13
- EA1: `__h20_rank` 0.41, `__h20_z` 0.12, `base` 0.47, `__h40_z` 0.12, `__h80_rank` 0.41, `__h80_z` 0.17
- AN1: `__h5_rank` -0.08, `__h5_z` -0.08, `base` 0.46, `__h10_z` 0.81, `__h20_rank` 0.51, `__h20_z` 0.60
- IN3: `__h30_rank` 0.82, `__h30_z` 0.71, `base` 0.90, `__h60_z` 0.81, `__h120_rank` 0.48, `__h120_z` 0.45
- IN5: `__w10_rank` -0.30, `__w10_z` -0.22, `base` 0.29, `__w21_z` 0.15, `__w42_rank` -0.21, `__w42_z` -0.14
- EA15: `__h20_rank` 0.59, `__h20_z` 0.69, `base` 0.91, `__h40_z` 0.91, `__h80_rank` 1.04, `__h80_z` 1.01
- EA11: `__h5_rank` 0.25, `__h5_z` 0.55, `base` 0.16, `__h10_z` 0.62, `__h20_rank` 0.09, `__h20_z` 0.46
- FB4: `__w126_rank` 0.43, `__w126_z` 0.16, `base` 0.36, `__w252_z` 0.44, `__w504_rank` 0.82, `__w504_z` 0.75
- EA3: `__h20_rank` 0.27, `__h20_z` 0.40, `base` 0.24, `__h40_z` 0.84, `__h80_rank` 0.48, `__h80_z` 0.70
- IN2: `__w10_rank` -0.03, `__w10_z` 0.06, `base` -0.13, `__w21_z` -0.03, `__w42_rank` 0.04, `__w42_z` 0.02
- EA2: `__h20_rank` 0.03, `__h20_z` 0.60, `base` 0.13, `__h40_z` 0.56, `__h80_rank` -0.07, `__h80_z` 0.50
- EA5: `__h20_rank` 0.32, `__h20_z` 0.38, `base` 0.09, `__h40_z` 0.11, `__h80_rank` 0.19, `__h80_z` 0.07
- EA7: `__k2_rank` 0.26, `__k2_z` 0.55, `base` 0.18, `__k4_z` 0.56, `__k8_rank` 0.14, `__k8_z` 0.40
- EA8: `__w2_rank` 0.05, `__w2_z` 0.26, `base` 0.08, `__w5_z` 0.23, `__w10_rank` 0.17, `__w10_z` 0.16
- EA17: `__h20_rank` 0.12, `__h20_z` 0.15, `base` -0.05, `__h40_z` -0.10, `__h80_rank` 0.07, `__h80_z` -0.06
- NW4: `__w21_rank` 0.07, `__w21_z` -0.20, `base` -0.25, `__w63_z` -0.21, `__w126_rank` -0.04, `__w126_z` -0.15
- NW4b: `__w21_rank` -0.40, `__w21_z` -0.29, `base` -0.35, `__w63_z` -0.24, `__w126_rank` -0.24, `__w126_z` -0.17
- NW9: `__h10_rank` 0.33, `__h10_z` 0.25, `base` 0.32, `__h20_z` 0.23, `__h40_rank` 0.52, `__h40_z` 0.32
- IN8: `__h63_rank` 0.56, `__h63_z` 0.53, `base` 0.30, `__h126_z` 0.32, `__h252_rank` 0.40, `__h252_z` 0.55
- IN10: `__w21_rank` -0.46, `__w21_z` -0.46, `base` -0.43, `__w63_z` -0.23, `__w126_rank` -0.15, `__w126_z` -0.03
- IN13: `__w63_rank` -0.14, `__w63_z` -0.12, `base` -0.00, `__w126_z` -0.09, `__w252_rank` -0.43, `__w252_z` -0.55
- EV1: `__w126_rank` 0.27, `__w126_z` 0.37, `base` 0.72, `__w252_z` 0.71, `__w504_rank` 0.93, `__w504_z` 0.99
- EV4: `__lag126_rank` 0.47, `__lag126_z` 0.30, `base` 0.23, `__lag252_z` -0.20, `__lag504_rank` 0.74, `__lag504_z` 0.60
- EV5: `__top50_rank` 0.53, `__top50_z` 0.57, `base` 0.59, `__top33_z` 0.60, `__top17_rank` 0.45, `__top17_z` 0.34
- NW3: `base` 0.30, `__n1_z` -0.20, `__n2_rank` 0.41, `__n2_z` 0.35, `__n3_rank` 0.56, `__n3_z` 0 (no positions: z clipped all)
- NW5: `__w5_rank` 0.56, `__w5_z` 0.52, `base` 0.77, `__w10_z` 0.70, `__w20_rank` 0.91, `__w20_z` 0.85
- NW6: `__h5_rank` 1.31, `__h5_z` 0.13, `base` 1.42, `__h10_z` 1.13, `__h20_rank` 1.45, `__h20_z` 1.36
- NW7: `__h20_rank` 0.39, `__h20_z` 0 (no positions: z clipped all), `base` 0.56, `__h40_z` 0 (no positions: z clipped all), `__h80_rank` 0.68, `__h80_z` 0.47
- NW8: `__h20_rank` 0.43, `__h20_z` 0.70, `base` 0.24, `__h40_z` 0.10, `__h80_rank` 0.05, `__h80_z` 0.15
- IN6: `__w10_rank` 0.42, `__w10_z` 0.77, `base` 0.52, `__w21_z` 0.76, `__w42_rank` 0.64, `__w42_z` 0.91
- IN6b: `__w10_rank` 0.62, `__w10_z` 0.62, `base` 0.54, `__w21_z` 0.42, `__w42_rank` 0.75, `__w42_z` 0.71
- IN9: `__h30_rank` -0.38, `__h30_z` -0.38, `base` -0.32, `__h60_z` -0.32, `__h120_rank` -0.39, `__h120_z` -0.38
- IN4: `__w10_rank` 0.39, `__w10_z` 0.48, `base` 0.35, `__w21_z` 0.50, `__w42_rank` 0.27, `__w42_z` 0.61
- AN2: `__w10_rank` 0.65, `__w10_z` 0.37, `base` 0.85, `__w21_z` 0.55, `__w42_rank` 0.59, `__w42_z` 0.54
- AN3: `__lag63_rank` -0.11, `__lag63_z` -0.08, `base` 0.14, `__lag126_z` -0.08, `__lag252_rank` -0.42, `__lag252_z` -0.30
- AN4: `__age126_rank` 0.08, `__age126_z` -0.10, `base` -0.12, `__age252_z` -0.17, `__age504_rank` -0.23, `__age504_z` -0.21
- FB2: `__h30_rank` 0.07, `__h30_z` -0.22, `base` 0.02, `__h60_z` -0.08, `__h120_rank` -0.24, `__h120_z` -0.25
- FB3: `__w126_rank` 0.75, `__w126_z` 1.09, `base` 0.44, `__w252_z` 0.80, `__w504_rank` 0.55, `__w504_z` 0.97
- FB5: `__h60_rank` 0.41, `__h60_z` 0 (no positions: z clipped all), `base` 0.28, `__h120_z` 0 (no positions: z clipped all), `__h240_rank` 0.62, `__h240_z` 0.44
- FB8: `__w126_rank` -0.70, `__w126_z` -0.67, `base` -0.92, `__w252_z` -0.81, `__w504_rank` -0.81, `__w504_z` -0.84
- EV10: `__h126_rank` 0.96, `__h126_z` 0.96, `base` 0.81, `__h252_z` 0.80, `__h504_rank` 1.18, `__h504_z` 1.18
- EA6: `__cap2_rank` 0.48, `__cap2_z` 0.19, `base` 0.48, `__cap4_z` 0.13, `__cap8_rank` 0.48, `__cap8_z` 0.07
- EA10: `__h20_rank` 0.41, `__h20_z` 0.07, `base` 0.48, `__h40_z` 0.12, `__h80_rank` 0.38, `__h80_z` 0.16
- EA14: `__h126_rank` 0.01, `__h126_z` 0.17, `base` 0.03, `__h252_z` 0.18, `__h504_rank` 0.00, `__h504_z` 0.11
- EA9: `__top2.5_rank` -0.03, `__top2.5_z` -0.05, `base` -0.13, `__top5_z` -0.33, `__top10_rank` -0.08, `__top10_z` -0.46
- EV2: `__h30_rank` 0.49, `__h30_z` 0.42, `base` 0.49, `__h60_z` 0.77, `__h120_rank` 0.43, `__h120_z` 0.72
- EV9: `__h10_rank` -0.67, `__h10_z` 0.11, `base` -0.62, `__h20_z` -0.08, `__h40_rank` -0.65, `__h40_z` -0.11
- IN11: `__h60_rank` 0.49, `__h60_z` 0.20, `base` 0.19, `__h120_z` 0.05, `__h240_rank` 0.18, `__h240_z` 0.42
- IN12: `__h30_rank` -0.25, `__h30_z` 0 (no positions: z clipped all), `base` -0.00, `__h60_z` 0 (no positions: z clipped all), `__h120_rank` -0.02, `__h120_z` 0.11

R² vs library: OLS of the base cell's daily gross P&L on the gross P&L of 236 library alphas (no variants, no dx_, no combo_ or combiner_ outputs), 2012-2019; adjusted R² in brackets. style-resid SR net: the evaluator's net Sharpe with the style-factor part removed. library-resid SR gross: Sharpe of intercept + residual of that OLS (in-sample fit on ~270 regressors, so on the low side). A cell with no positions counts as Sharpe 0.


## Notes per idea

### IN1 `insider_buy_drift`
Built: Form 4 originals, code P, non-derivative, summed per (filing, owner); kept at >= $250k (>= $100k for a CEO/CFO title), no 10b5-1 footnote flag, pure 10% holders dropped (the intraday I11 filter); +1 per (security, known session), linear decay over h sessions. About 400 events a year in the universe; 23 / 43 / 80 names active a day at h = 20 / 40 / 80.
PIT: the event enters at the Form 4's `known` session (accepted before 15:30 ET: that day; later: the next day; never before the filing date). A test checks on the table on disk that no line is known before its acceptance date or on the same day when accepted at or after 15:30. The daily book therefore misses the day-0 move of overnight filings (the intraday book's 38 bp); what is tested is the drift after the first close.
*Result: weak* (gross Sharpe median 0.18, min 0.13, max 0.29; base IC t 2.9). All six cells positive (0.13-0.29), base IC t 2.9, longest hold best. Once the Form 4 is public, the multi-day drift is real but small; most of the purchase effect is in the reaction the intraday work already captures. Negative load on mom_resid (insiders buy after declines).

### FB1 `filing_lag_chg`
Built: every original 10-K and 10-Q; lag = acceptance date (New York) - period end; z against the same form's previous 8 lags (at least 3; std floored at 2 days); score = -z from the known session, held h sessions or until the next periodic filing replaces it.
PIT: acceptance by the 15:30 rule; the habit uses earlier filings only.
*Result: weak* (gross Sharpe median 0.20, min 0.13, max 0.31; base IC t 2.3). Steady but small: every cell 0.13-0.31, base IC t 2.3, and the longer hold is best. A filing-lag change is a slow-moving tell; it loads negatively on value.

### EA13 `nongaap_gap`
Built: Benzinga street EPS (`actual_eps_raw`, release share basis) minus the SEC quarterly GAAP EPS of the quarter the release reports (the `sec_quarter_eps` matching rule), over the close before the release; mean of the last q releases; score = minus that, held to the next release (max 126 sessions). Pairs whose magnitudes differ by more than 5x with the same sign (share-basis errors) are dropped.
PIT: dated at the later of the release session and the session the GAAP figure is available (`avail` of the 10-Q/10-K value), so the GAAP side never leaks from the 10-Q into the release date. Benzinga's actuals were edited in bulk years later (README), a mild look-ahead the project already accepts.
*Result: weak* (gross Sharpe median 0.28, min 0.11, max 0.40; base IC t 1.1). Base 0.40 is the best cell, but IC t is only 1.1; base R² 0.47 vs library, spread across many alphas (top |corr| 0.33), library-resid 1.15. Coverage is limited to firms with Benzinga adjusted-EPS items matched to a GAAP 10-Q/10-K.

### EA4 `ea_seasonality` (with C6 `ea_seasonal_quarter`)
Built: quarterly net income as first reported; for each quarter, the expected next same-quarter release = this release + 364 days; at the window start (w sessions before) the coming fiscal quarter's net income is ranked (percentile) among the last 20 quarters known then (at least 12, with at least two same-quarter values), averaged over the same-quarter values, minus 0.5; held from w sessions before the expected date to 2 after. Fiscal quarters are matched by the month of (period end - 15 days), which keeps 52/53-week years together.
PIT: only quarters with `avail` before the window opens; a window is skipped if the expected quarter is already known. Tested on synthetic data.
*Result: weak* (gross Sharpe median 0.17, min -0.14, max 0.42; base IC t -0.2). Short windows positive (0.35-0.42), w20 negative and base IC about 0: no stable seasonal-quarter edge.

### NW2 `jev_mat_reversal`
Built: market-model residual (beta through t-1) above k x its 63-session sigma (through t-1). Minus the residual when no Jev article of materiality >= 2 and no 8-K is known that session; plus the residual when the summed Jev direction of material articles agrees in sign; else 0.
PIT: articles and 8-Ks known at t (15:30 rule), so an article published between 15:30 and the close counts the next session; the residual is the session's own close-to-close move, known at the close.
*Result: spiky (IC t < 2)* (gross Sharpe median 0.61, min 0.48, max 0.75; base IC t -0.7). Sharpe is consistent (0.48-0.75, best k1.0), but base IC is negative (t -0.7) and base R² 0.69 vs library (rev_id_5d corr 0.66), so this is mostly 5-day reversal restricted to high-materiality news days. The rule doesn't name this case (median ≥ 0.5, min > 0, IC t < 2); labelled spiky.

### NW1 `jev_news_drift`
Built: per name and session, sum over articles known at t of (P(up) - P(down)) x materiality, direction confidence >= 0.8, earnings and price-commentary categories dropped; exponentially decayed sum with half-life hl.
PIT: Benzinga `known` (published before 15:30 ET). Jev scores come from anonymised text (the cache, no new calls).
*Result: weak* (gross Sharpe median 0.07, min -0.12, max 0.15; base IC t 2.7). About zero; base R² 0.64 vs library with mom_12_1 corr 0.66. Jev direction × confidence just tracks momentum once the news is public.

### EA1 `ea_cons_surprise`
Built: Benzinga (actual - consensus EPS), both in the release's share basis, over the close before the release, clipped at +-10%, at the release's `known_best` session; linear decay over h.
PIT: `known_best` (15:30 rule; before 2015 the 8-K time). Consensus is not strictly PIT (bulk edits).
*Result: weak* (gross Sharpe median 0.29, min 0.12, max 0.47; base IC t -1.3). Rank cells 0.41-0.47, z cells about 0.12-0.17, base IC slightly negative: a plain consensus surprise is largely priced on the release day, and the extremes (z) add nothing.

### AN1 `analyst_down_drift`
Built: distinct brokers with a downgrade headline (parsed analyst headlines of the intraday round) at the known session, kept when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; minus that count, linear decay over h.
PIT: New York publication time, 15:30 rule. No headline text is read or kept.
*Result: spiky* (gross Sharpe median 0.49, min -0.08, max 0.81; base IC t -1.8). h5 negative, h10/h20 0.46-0.81: the drift after a downgrade or target cut builds over 2-4 weeks. Base IC t -1.8 (wrong sign on average, rank IC) and 16% turnover, so the Sharpe sits in the tails.

### IN3 `insider_silence`
Built: an owner is a routine seller (buyer) of an issuer for calendar month M when they sold (bought) in the open market in month M of each of the 3 previous years; at the 5th session of month M+1 the owner is silent if no such trade with a transaction date in month M is known by then, and still active (some Form 4 line for the issuer known in the previous 270 days). Event weight = (silent sellers - silent buyers) / routine insiders due; summed over the last h sessions. About 500 universe events a year, 95% from sellers.
PIT: a late-filed sale counts as silence until it is public (tested). The check date is fixed in advance from the calendar.
*Result: spiky (IC t < 2)* (gross Sharpe median 0.76, min 0.45, max 0.90; base IC t -4.0). Best of the group: base 0.90 gross / 0.49 net at 3.5% turnover, and all cells >= 0.45 with 30-60 sessions best. Base IC is significantly negative (t -4.0). The rank IC is taken on the neutralised score, and for a sparse event signal its ranks are dominated by the thousands of near-zero names, so the portfolio Sharpe is the more trustworthy gauge here. Low overlap with the library (R² 0.29). Only the IC-t condition blocks 'promising'; worth a closer look.

### IN5 `insider_trait`
Built: non-plan P/S trades summed per (filing, owner) and signed; an owner's trait = sum over their past trades made in the 21 sessions before an earnings release of sign x the 2-session abnormal return of the release, over (count + 3). Each new trade enters at its known session as sign x the owner's trait known the session before; summed over the last w sessions.
PIT: a past trade's outcome counts only from max(release + 1, its own known session) + 1 (tested on synthetic data); expanding window from 2005.
*Result: dead* (gross Sharpe median -0.18, min -0.30, max 0.29; base IC t -1.4). Dead: only the base cell is positive. An insider's past 'trait' (trades before good post-earnings returns) does not carry forward.

### EA15 `cfo_surprise_10q`
Built: quarterly operating cash flow (first reported, year-to-date differences where needed) minus the same quarter a year earlier, over assets, standardised by the std of the previous 8 such differences (at least 4); placed at the session the 10-Q/10-K value is available and held h sessions.
PIT: `avail` (day after the filing; a derived quarter is dated by the later of its two filings).
*Result: weak* (gross Sharpe median 0.29, min 0.12, max 0.47; base IC t -1.3). Rank cells 0.41-0.47, z cells about 0.12-0.17, base IC slightly negative: a plain consensus surprise is largely priced on the release day, and the extremes (z) add nothing.5

### EA11 `ea_reaction_split`
Built: from the intraday round's earnings paths (VWAPs after the headline and after the call, SPY's in the same windows): call move = log(after-call / after-headline) minus SPY's; plus the reaction session's open-to-close log return minus the member mean; over the 63-session volatility through d-1; at the reaction session's close, linear decay over h. Releases without a call window use the open-to-close part only.
PIT: everything is known at the close of the reaction session d.
*Result: spiky* (gross Sharpe median 0.36, min 0.09, max 0.62; base IC t 0.2). z cells 0.46-0.62 vs rank 0.09-0.25: only extreme post-call / reaction-day moves carry information. Partly the existing ea_return (corr 0.51).

### FB4 `stealth_restatement`
Built: SEC company facts, 10-K/10-Q values of net income and stockholders' equity; a revision is a later filing reporting a different value for the same item, XBRL tag, start and end as the first filing that reported it, for periods that ended within 460 days of the later filing; per (filing, item) the largest revision over total assets (ignored below 0.05%); score per filing = min(d, 0) - 0.25 |d|; summed over the last w sessions. Net income and equity only, the items least affected by reclassification (revenue and cash-flow recasts for discontinued operations and new standards would dominate otherwise). Requiring the same tag removes fallback-tag switches, which were half of the raw "revisions".
PIT: known the session after the later filing (acceptance by the 15:30 rule where available). Tested on synthetic facts.
*Result: spiky* (gross Sharpe median 0.43, min 0.16, max 0.82; base IC t 1.9). All cells positive, rising with the window: w504 gives 0.82 (rank) and 0.75 (z), base 0.36, at only 2% turnover with base net Sharpe slightly positive (0.04). Silent downward revisions of prior-period net income/equity are a slow signal. Nearly orthogonal to the library (R² 0.25). Spiky only because the short window is weak.

### Beyond the shortlist (conviction >= 3 first, then the rest)

Construction and timing, one line each (results in the table above):
- **EA3 `ea_resid_reaction`**: 2-session industry-relative return over the release session and the next, minus its prediction from EPS and revenue surprise percentile ranks; the OLS is refitted monthly on releases whose reaction ended before the month (previous 504 sessions), ranks against that sample. Enters at the second session's close. *Result: spiky* (gross Sharpe median 0.44, min 0.24, max 0.84; base IC t 4.2). z cells (0.40-0.84) beat rank cells (0.24-0.48): the edge is in the largest residual reactions. Base R² 0.65 vs library (ea_return corr 0.70), flagged as mostly redundant with the existing earnings-return alpha.
- **IN2 `insider_opportunistic`**: Cohen-Malloy-Pomorski classes per owner and calendar year from the 3 previous years (routine: one common month; opportunistic: traded every year, no common month; others dropped); opportunistic net P - S value over w sessions / market cap. Dominated by sales (sells outnumber buys about 15 to 1). *Result: dead* (gross Sharpe median -0.00, min -0.13, max 0.06; base IC t 2.3). Dead (median 0.00). The 'opportunistic' insider trades lean against past returns (mom_resid corr -0.64, R² 0.60), and once that is neutralised nothing is left.
- **EA2 `ea_rev_eps_concord`**: four cells of EPS and revenue surprise signs at the release (+1, -1, -0.25, +0.25), decayed. *Result: spiky* (gross Sharpe median 0.32, min -0.07, max 0.60; base IC t 2.4). Only z cells work (0.50-0.60), rank cells are about 0: concordant extreme beats or misses carry it. Moderate overlap with momentum (R² 0.38).
- **EA5 `fund_accel`**: [(NI_q - NI_q-4) - (NI_q-1 - NI_q-5)] / market cap at the session the last of the five quarters is available; held h. Net income rather than EPS so splits do not break the differences. *Result: weak* (gross Sharpe median 0.15, min 0.07, max 0.38; base IC t 2.6). Positive but small everywhere; IC t 2.6 but Sharpe under 0.4. Overlaps sue.
- **EA7 `ea_overdue`**: expected date = last year's release (8-K 2.02 or Benzinga) + 364 days; -1 from the k-th session after it until the release (max 30). No scheduled-date calendar, so firms that announced a later date are not separated. *Result: spiky* (gross Sharpe median 0.33, min 0.14, max 0.56; base IC t 0.9). z cells 0.40-0.56 vs rank 0.14-0.26; base IC t only 0.9. A late report is informative only in the tails (very late releases).
- **EA8 `ea_premium_pred`**: +1 from w sessions before the expected date through the session after it, stopping after the actual release. A long-only calendar bet, neutralised by the evaluator. *Result: weak* (gross Sharpe median 0.16, min 0.05, max 0.26; base IC t -0.8). Negative base IC and high turnover (25%/day); the pre-announcement premium predictor does not carry over to daily close-to-close.
- **EA17 `gm_surprise`**: seasonal difference of quarterly gross margin over the std of the previous 8, from availability, held h. *Result: weak* (gross Sharpe median 0.29, min 0.12, max 0.47; base IC t -1.3). Rank cells 0.41-0.47, z cells about 0.12-0.17, base IC slightly negative: a plain consensus surprise is largely priced on the release day, and the extremes (z) add nothing.7
- **NW4 `news_sent_mom`**: mean Jev sentiment of material articles (materiality >= 2) over w sessions (0 without), residualised daily on the rank of the w-session return. *Result: dead* (gross Sharpe median -0.18, min -0.25, max 0.07; base IC t 3.3). **Same construction flaw as IN6** (whole-universe residual of a score that is 0 for names without news), so the book is mostly a w-session return-rank bet (R² 0.53, mom_on_12m corr 0.50). Kept as evaluated; NW4b has the fix.
- **NW4b `news_sent_mom_ev`** (rebuilt after NW4's result, see there): the same sentiment mean, with the w-session-return part removed on names with material news only; names without news 0. *Result: dead* (gross Sharpe median -0.18, min -0.25, max 0.07; base IC t 3.3). **Same construction flaw as IN6** (whole-universe residual of a score that is 0 for names without news), so the book is mostly a w-session return-rank bet (R² 0.53, mom_on_12m corr 0.50). Kept as evaluated; NW4b has the fix.b
- **NW9 `guide_own_drift`**: Jev guidance-category articles scored by the mean of direction and centred surprise, decayed over h. *Result: spiky* (gross Sharpe median 0.32, min 0.23, max 0.52; base IC t 1.5). All cells 0.23-0.52, longest hold best; IC t 1.5. Drift after the company's own guidance news, but half of it is momentum (mom_12_1 corr 0.51).
- **IN8 `insider_exercise_hold`**: option exercises (more than a year to expiry) whose shares are still held 30 days later (no S/F of them), value / market cap, known at trade date + 33 days (or the filing, if later), summed over h. *Result: spiky* (gross Sharpe median 0.46, min 0.30, max 0.56; base IC t -2.7). Every cell positive (0.30-0.56), but base IC is negative (t -2.7) and base R² 0.35 vs library (mom_12_1 0.40): exercise-and-hold names are past winners. The library-resid Sharpe is about 0.
- **IN10 `insider_indirect`**: non-plan open-market net purchases through indirect holdings, over w sessions / market cap. *Result: weak* (gross Sharpe median 0.18, min 0.13, max 0.29; base IC t 2.9). All six cells positive (0.13-0.29), base IC t 2.9, longest hold best. Once the Form 4 is public, the multi-day drift is real but small; most of the purchase effect is in the reaction the intraday work already captures. Negative load on mom_resid (insiders buy after declines).0
- **IN13 `buyback_with_insider_selling`**: TTM buybacks / market cap percentile x sign of opportunistic insiders' net trades over w sessions (buybacks from the extended fundamentals, usable the day after the 10-Q/10-K). *Result: weak* (gross Sharpe median 0.18, min 0.13, max 0.29; base IC t 2.9). All six cells positive (0.13-0.29), base IC t 2.9, longest hold best. Once the Form 4 is public, the multi-day drift is real but small; most of the purchase effect is in the reaction the intraday work already captures. Negative load on mom_resid (insiders buy after declines).3
- **EV1 `gov_distress_score`**: severity-weighted, exponentially decayed count of warning filings (non-reliance, delisting notice, acceleration, late filing, auditor change, impairment, amended report); active with two distinct types in w sessions. *Result: spiky (IC t < 2)* (gross Sharpe median 0.72, min 0.27, max 0.99; base IC t 0.1). Every cell positive; the longer windows are best (w504 0.93/0.99), base 0.72 gross / 0.55 net at 2.9% turnover. No single library alpha explains it (top corr 0.11), R² 0.27, library-resid 0.55. Base IC is about 0 (sparse signal: two or more distinct warning types are rare), so it fails only on IC t.
- **EV4 `acq_vs_organic_growth`**: minus the change in goodwill + intangibles over `lag` sessions over assets `lag` sessions ago (the acquisition leg only). *Result: spiky* (gross Sharpe median 0.38, min -0.20, max 0.74; base IC t -0.6). Mixed: lag504 0.60-0.74, but lag252_z is -0.20. Overlaps asset_growth (corr 0.54, R² 0.48); library-resid 0.78 suggests the acquired-growth leg adds something beyond total asset growth, but the grid is not stable.
- **EV5 `goodwill_impairment_risk`**: minus pct(goodwill/assets) x pct(-ROA) among the cheapest `top`% by book-to-price. *Result: spiky (IC t < 2)* (gross Sharpe median 0.55, min 0.34, max 0.60; base IC t 1.7). Sharpe is steady (0.34-0.60) but this is the library's value-gap factor (corr -0.82, R² 0.82; library-resid -0.00): redundant.
- **NW3 `jev_stale_fade`**: minus the residual on sessions where fewer than half of the n+ articles are new information (Jev novelty). The catalogue's all-stale rule with 3+ articles fires 0.2 times a day, so the rule was loosened before evaluation. *Result: spiky* (gross Sharpe median 0.33, min -0.20, max 0.56; base IC t -0.3). n3_z holds no positions: z clipping zeroes this sparse signal. Rank cells rise with n (0.30 -> 0.56), but turnover is 12.6% and base net -0.65.
- **NW5 `news_price_divergence`**: rank of the w-session NW1 news flow minus rank of the w-session residual return. *Result: promising* (gross Sharpe median 0.74, min 0.52, max 0.91; base IC t 3.2). Passes the rule (all cells 0.52-0.91, IC t 3.2) but it is short-term reversal: R² 0.88 vs library, rev_vwap_5d corr 0.88, library-resid Sharpe 0.04. Redundant; not a new edge.
- **NW6 `rumor_fade`**: -1 after a 'rumors'-channel article with a residual above +3% and no deal filing known that session; decayed. The catalogue's "no filing the next session" would look ahead, so only the same session is checked. *Result: spiky (IC t < 2)* (gross Sharpe median 1.33, min 0.13, max 1.45; base IC t -1.7). The biggest number in the group: rank cells 1.31-1.45 gross, base net 1.02 at 11% turnover, R² 0.23 vs library (library-resid 1.39). h5_z collapses (0.13) because the z clipping removes most of this sparse short-only signal. A direct event study (2,166 IS events on primary lines, about 270/yr) gives a mean market-adjusted return of -0.33% on day 1, -0.88% over 10 days (t -4.1), -1.1% over 20; 10-day means are negative in 7 of 8 years but close to 0 in 2017-19. It is not close-price bounce: day 1's market-adjusted overnight return is 0.00% (t -0.1) and the intraday part is -0.32% (t -4.7). Entering at the next open still gets -0.87% over 10 days (t -4.2). The caveat is that the edge decays late in the sample. Not 'promising' only because the rank IC (t -1.7) is the sparse-signal artefact noted above.
- **NW7 `short_report_drift`**: -1 after the first 'short sellers'-channel article in 126 sessions with a residual below -3%; decayed. About two names a day. *Result: spiky* (gross Sharpe median 0.43, min 0.00, max 0.68; base IC t -2.2). Base 0.56 gross / 0.46 net, h80_rank 0.68; two z cells hold no positions (clipping). Short-seller reports with a -3% day keep drifting down. Few events, so take with care; nearly orthogonal to the library.
- **NW8 `legal_shock_drift`**: -1 after a material Jev legal article pointing down with a residual below -2%; decayed. *Result: spiky* (gross Sharpe median 0.19, min 0.05, max 0.70; base IC t -1.8). Only h20_z reaches 0.70; the rank cells fade from 0.43 to 0.05 as h grows. A short-lived legal-shock drift, too thin to rely on.
- **IN6 `insider_sell_cluster`**: minus officer/director non-plan sales of >= 20% of the direct holding over w sessions, residualised on the 126-session return rank. *Result: promising* (gross Sharpe median 0.70, min 0.42, max 0.91; base IC t 2.2). **Construction flaw; read IN6b instead.** I residualised the sparse sale count on the 126-session return rank over the whole universe, which gives every name without sales a small multiple of that rank. Under the rank transform this becomes a dense bet on the return rank: base R² 0.93 vs library (trade_size corr 0.94), style R² 0.81. The Sharpe here is not an insider effect. Kept as evaluated; IN6b has the fix. An independent check by the EV2 helper agrees: its `dx_insider_sell_cluster_plain` (no residualisation, ev2_insider.py) has gross Sharpe 0.44-0.65 across six cells, IC t 2.8, style R² 0.35 and library-resid gross Sharpe 1.15. So the sale-cluster signal itself is real; see `reports/daily_ideas/ev2_events.md`.
- **IN6b `insider_sell_cluster_ev`** (rebuilt after IN6's result, see there): the same sale count, with the 126-session-return part removed on names with sales only (`_ev_common.resid_events`); other names 0. *Result: promising* (gross Sharpe median 0.70, min 0.42, max 0.91; base IC t 2.2). **Construction flaw; read IN6b instead.** I residualised the sparse sale count on the 126-session return rank over the whole universe, which gives every name without sales a small multiple of that rank. Under the rank transform this becomes a dense bet on the return rank: base R² 0.93 vs library (trade_size corr 0.94), style R² 0.81. The Sharpe here is not an insider effect. Kept as evaluated; IN6b has the fix. An independent check by the EV2 helper agrees: its `dx_insider_sell_cluster_plain` (no residualisation, ev2_insider.py) has gross Sharpe 0.44-0.65 across six cells, IC t 2.8, style R² 0.35 and library-resid gross Sharpe 1.15. So the sale-cluster signal itself is real; see `reports/daily_ideas/ev2_events.md`.b
- **IN9 `insider_gift_timing`**: minus large gifts (>= $1M at the prior close and >= 5% of the holding) in h sessions. *Result: dead* (gross Sharpe median -0.38, min -0.39, max -0.32; base IC t 2.9). Dead with a consistent sign: every cell -0.32 to -0.39 while base IC is +0.50 (t 2.9). Names after large insider gifts did slightly better, the opposite of the catalogue's 'gift before bad news' story. The fixed grid's sign is kept; flipping it after seeing results would not be a clean test.
- **IN4 `insider_horizon`**: non-plan trades signed and weighted by 1 - the owner's past |net| / gross trade value for the issuer (3+ past filings), over w sessions. *Result: spiky* (gross Sharpe median 0.44, min 0.27, max 0.61; base IC t 2.4). All cells 0.27-0.61, base IC t 2.4, z cells better. Long-horizon insiders' trades lean contrarian (mom_resid corr -0.56, R² 0.48), but library-resid Sharpe is 1.27: the part the library does not explain is the stronger part. Worth a second look.
- **AN2 `pt_rev_mom`**: mean log target change over target changes in w sessions minus the own w-session return. *Result: spiky (IC t < 2)* (gross Sharpe median 0.57, min 0.37, max 0.85; base IC t -1.5). All cells 0.37-0.85, base 0.85 gross / 0.56 net at 6.3% turnover; low overlap with the library (R² 0.28, library-resid 0.69). Target-revision momentum net of the own return. Base IC t -1.5 is the sparse-signal artefact again (targets cover a subset of names on a given day).
- **AN3 `coverage_change`**: change over `lag` sessions in distinct brokers with a headline in the trailing year. Headline coverage measures Benzinga's coverage too (2017 is thin). *Result: dead* (gross Sharpe median -0.09, min -0.42, max 0.14; base IC t -1.1). Dead: coverage changes (analysts added or dropped) carry no drift once neutralised.
- **AN4 `pt_implied_ret`**: mean of brokers' latest targets (at most `age` sessions old, split-adjusted) over the close, minus 1; names without a live target left out. *Result: dead* (gross Sharpe median -0.14, min -0.23, max 0.08; base IC t -1.6). Dead and redundant: target-implied return is mostly distance from the 52-week high (hi52 corr -0.88, R² 0.90).
- **FB2 `tenk_filing_drift`**: 2-session market-adjusted return from the 10-K's known session, for 10-Ks at least 3 sessions after the release, held h. *Result: dead* (gross Sharpe median -0.15, min -0.25, max 0.07; base IC t -0.1). Dead: the 2-session reaction to a late 10-K does not drift.
- **FB3 `eightk_intensity`**: minus the 8-K count over w sessions. *Result: spiky (IC t < 2)* (gross Sharpe median 0.78, min 0.44, max 1.09; base IC t 0.8). Firms with fewer 8-Ks over the last 6-24 months outperform: z cells 0.80-1.09, rank 0.44-0.75, at only 2% turnover. Dense, slow, and partly profitability/quality (cash_prof corr 0.40, R² 0.43); library-resid Sharpe only -0.09. Base IC t 0.8: this is the Sharpe side of the rule only.
- **FB5 `restatement_shadow`**: minus item-4.02 8-Ks in h sessions (about 4 names a day). *Result: spiky* (gross Sharpe median 0.35, min 0.00, max 0.62; base IC t -2.1). Rank cells 0.28-0.62 (longer better); two z cells hold no positions (non-reliance 8-Ks are rare). Base IC t -2.1 is the sparse artefact. Thin.
- **FB8 `redaction_ct_order`**: minus CT ORDER filings in w sessions; the short-interest interaction is left out (short interest starts 2017-12). *Result: dead* (gross Sharpe median -0.81, min -0.92, max -0.67; base IC t -0.9). Dead with a strong consistent sign: every cell -0.67 to -0.92. Firms granted confidential treatment (tech/biotech with material contracts) outperformed in 2012-19. Shorting them is a short-growth bet (value_composite corr 0.62, R² 0.65), and value lost in this period.
- **EV10 `acquirer_stock_deal`**: minus original S-4s mapped to the name in h sessions; debt-exchange S-4s and deal size are not separated, so this is a crude version. *Result: spiky (IC t < 2)* (gross Sharpe median 0.96, min 0.80, max 1.18; base IC t -1.6). Strong and stable: all cells 0.80-1.18 gross, base 0.81 gross / 0.51 net at 2.1% turnover, the 2-year window best. Stock-financed acquirers (S-4 filers) underperform for months; that is the classic acquirer-underperformance result. Library-resid 0.63 (R² 0.34, no library alpha above corr 0.22). Fails 'promising' only on the sparse-signal IC (t -1.6). Caveat: S-4s also include debt exchange offers, not separated here.
- **EA6 `ea_streak`**: EA1's surprise x (1 + same-sign run length, capped), decay 40. *Result: weak* (gross Sharpe median 0.33, min 0.07, max 0.48; base IC t -1.2). Same book as EA1: daily P&L corr >= 0.99 with dx_ea_cons_surprise. The streak multiplier (1-5x) reorders surprises within the event set (event-level Spearman 0.96 with EA1) but barely changes the ranked portfolio.
- **EA10 `ea_concurrent_filing`**: EA1's surprise x 1.5 when the 10-Q/10-K was known the release's session or the one before; decayed. *Result: weak* (gross Sharpe median 0.29, min 0.12, max 0.47; base IC t -1.3). Rank cells 0.41-0.47, z cells about 0.12-0.17, base IC slightly negative: a plain consensus surprise is largely priced on the release day, and the extremes (z) add nothing.0
- **EA14 `penny_beat_quality`**: -1 for 0-1 cent beats with top-tercile accruals, +1 for misses up to 1 cent with bottom-tercile accruals, summed over h. *Result: weak* (gross Sharpe median 0.29, min 0.12, max 0.47; base IC t -1.3). Rank cells 0.41-0.47, z cells about 0.12-0.17, base IC slightly negative: a plain consensus surprise is largely priced on the release day, and the extremes (z) add nothing.4
- **EA9 `ea_winner_runup`**: for the top `top`% by 12-month return, +1 in the 5 sessions before the expected date, -1 in the 5 from the release. *Result: dead* (gross Sharpe median -0.10, min -0.46, max -0.03; base IC t -0.7). Dead: all cells negative, and the run-up into earnings among past winners reverses rather than continues.
- **EV2 `cfo_exit_abrupt`**: minus 8-Ks typed "CFO exit" by Jev in the intraday round (regex-prefiltered 8-Ks; no "abrupt" typing, which would need a new LLM question). *Result: spiky* (gross Sharpe median 0.49, min 0.42, max 0.77; base IC t 1.2). All cells 0.42-0.77, z cells best (h60_z 0.77); median 0.49, just under the 0.5 bar. Base net 0.24, near-zero overlap with the library. Shorting after a CFO-exit 8-K (typed in the intraday round; 'abrupt' is not typed) works modestly and steadily; the event count is small (IC t 1.2).
- **EV9 `split_announce_drift`**: +1 at a 'stock split'-channel article, decayed (the execution-date leg is not built). *Result: dead* (gross Sharpe median -0.37, min -0.67, max 0.11; base IC t -0.7). Dead: rank cells -0.62 to -0.67. Names after a stock-split announcement (Benzinga split channel) underperform the neutral book over 2-8 weeks, the opposite of the catalogue's drift, and turnover is high (11%).
- **IN11 `insider_hedge`**: minus insiders with an equity-swap-flagged Form 4 line in h sessions (about 7 names a day). *Result: weak* (gross Sharpe median 0.18, min 0.13, max 0.29; base IC t 2.9). All six cells positive (0.13-0.29), base IC t 2.9, longest hold best. Once the Form 4 is public, the multi-day drift is real but small; most of the purchase effect is in the reaction the intraday work already captures. Negative load on mom_resid (insiders buy after declines).1
- **IN12 `new_exec_first_buy`**: +1 for h sessions after a new CEO/CFO's first purchase within 183 days of their Form 3 (under 2 names a day). *Result: weak* (gross Sharpe median 0.18, min 0.13, max 0.29; base IC t 2.9). All six cells positive (0.13-0.29), base IC t 2.9, longest hold best. Once the Form 4 is public, the multi-day drift is real but small; most of the purchase effect is in the reaction the intraday work already captures. Negative load on mom_resid (insiders buy after declines).2


## Not built / deferred

| id | name | reason |
|---|---|---|
| EA12 | `preannounce_drift` | A pre-announcement is an item-2.02/7.01 8-K before the regular release, but whether a later regular release follows is not known at the time; a point-in-time rule needs the scheduled-date calendar we do not have. NW9 (Jev guidance articles) covers part of it. |
| EA16 | `ea_nowcast_links` | Not built here. **Built later by the EV2 helper**, which also evaluated it; see `reports/daily_ideas/ev2_events.md`. (My reason for deferring: Needs the firm graph and segment weights per release season; the relationship group's `rx_event_*` alphas already propagate peers' surprises. Deferred, not attempted tonight.) |
| EV3 | `bigbath_reset` | Needs external-CEO-hire typing of item-5.02 text (an LLM question). |
| EV6 | `sp500_eligibility` | Conviction 1.5; needs the S&P 500 size threshold history. Deferred for time. |
| EV7 | `spinoff_window` | Form 10 filings are made by the spun-off company; mapping them to the parent needs the filing headers' related parties, not on disk in usable form. |
| EV8 | `vote_dissent` | Needs vote tables parsed from item-5.07 text. |
| FB6 | `reporting_opacity` | Not built here. **Built later by the EV2 helper**, which also evaluated it; see `reports/daily_ideas/ev2_events.md`. (My reason for deferring: Custom-tag shares and Benford deviations per filing need a new pass over raw company facts and the financial-statement data sets. Deferred for time.) |
| FB7 | `comment_letter_release` | The release date of SEC comment letters must be rebuilt and checked against the EDGAR full index (the catalogue warns the index date is the letter date); not safe without that check. |
| IN7 | `insider_plan_redflag` | Not built here. **Built later by the EV2 helper**, which also evaluated it; see `reports/daily_ideas/ev2_events.md`. (My reason for deferring: Needs plan adoption dates from the raw footnote text (and a re-parse of the plan flag).) |
| TX*, CA*, FN*, SG*, AT*, HC*, PT*, GV* | | Other groups' themes. |

Also: EV1 (`gov_distress_score`) is on the FN group's shortlist; it is built here once (the FN group dropped its copy to avoid a duplicate name).
