# Daily ideas, group PX: prices, volatility, calendar, intraday-derived (in-sample 2012-2019)

Built 2026-12-13/14 from `docs/daily_ideas/market_relations.md` (sections M, P, V, C, X).
Code: `src/veyra/research/alphas/dx/px_calendar.py`, `px_intraday.py`, `px_price.py`,
`px_vol.py`, `px_factor.py`, `px_followup.py` (round two), `px_round3.py` (round three); helpers
`_px_util.py` (grid registration, own cache, calendar), `_px_bars.py` and `_px_delay.py` (passes
over the 5-minute bars 2011-2019); tests `tests/test_dx_px.py`.

**Protocol.** Each idea has one main parameter at three values (short / base / long) crossed
with the evaluator's transform {rank, z}: 6 cells, fixed in code before any evaluation
(`*_GRID` dicts). `dx_<idea>` is the base value with rank; other cells are
`dx_<idea>__<value>_<transform>`. All cells use the default neutralisation (industry + beta,
volatility, size) except C7 (industry bet: market + styles). Evaluated with
`veyra alpha eval` on the in-sample window only (2012-2019); no combiner, no pseudo-holdout.
Some ideas also register diagnostics (`dx_<idea>_d_*`), outside the grid and the verdict.

**Verdict rule (fixed before results).** Over the 6 cells' gross Sharpe (headline half-life):
promising = median >= 0.5, min > 0 and base IC t >= 2; spiky = max >= 0.5 but median < 0.5 or
min <= 0; weak = median in (0, 0.5); dead = median <= 0. "R² vs library" is the adjusted R² of
the base cell's daily gross P&L (best half-life) regressed on the gross P&L of every non-dx
library alpha (about 250 regressors on ~2,000 days, so about 0.1 is noise), with the most
correlated alpha; >= 0.5 = redundant. Style R² is the evaluator's attribution to the market
and Barra-style factors.

**Point in time.** Intraday inputs use only buckets to 15:30 (5-minute bars) or the trade
summary's `_1530` / opening-auction columns when used at the same close; whole-session and
auction columns are lagged a session. Every intraday-derived input is NaN after 2019 (bars are
read for 2011-2019 only). Seasonality uses the panel's daily returns from 2004, the weekday /
trading-day-of-month of the coming session from the published calendar.

"h0" columns repeat the base cell with no EWMA smoothing (half-life 0), since the headline
half-life (best net Sharpe) can turn a short-lived signal into a slower one that overlaps the library.
Rows below the first 32 are rounds two and three: eight pre-registered follow-ups (round two:
P8b, K4, K19, M3b, K5; round three: K18 measure, K18 gate, K16; grids fixed before
evaluation) and two post-hoc variants (marked post-hoc; built after seeing
M1's and M11's results, so their Sharpes are optimistic).


| id | idea | data | grid | SR gross median | min | max | base SR gross | base IC x100 | base IC t | base SR net | base turnover/day | base style R² | base R² vs library (most correlated alpha, corr) | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | `weekday_seasonality` | daily returns (2004+) | years 2/4/8 | 0.42 | 0.34 | 0.56 | 0.56 | 0.80 | 6.4 | 0.08 | 9.3% | 0.78 | 0.83 (mom_resid 0.81) | 0.35 | 1.40 | **spiky** |
| M1 | `slot_momentum` | trade summary + bar stats (2011-19) | L 126/252/504 | 0.73 | 0.59 | 0.87 | 0.87 | 0.34 | 3.0 | 0.53 | 2.2% | 0.22 | 0.46 (tug_12m -0.36) | 0.40 | 0.70 | **promising** |
| C2 | `dom_seasonality` | daily returns (2004+) | months 24/48/96 | 0.38 | 0.17 | 0.51 | 0.39 | 0.31 | 3.2 | -0.43 | 18.1% | 0.71 | 0.77 (mom_resid 0.77) | 0.14 | 0.68 | **spiky** |
| M4 | `basket_footprint_rev` | 5-min bars stock + sector ETF | beta window 21/63/126 | 0.51 | 0.22 | 0.77 | 0.57 | 0.31 | 3.4 | -1.85 | 28.5% | 0.07 | 0.12 (frog 0.22) | 0.09 | 0.64 | **promising** |
| M2 | `semibeta_spread` | 5-min bars stock + SPY | W 32/63/126 | 0.12 | -0.02 | 0.30 | -0.02 | 0.21 | 1.1 | -0.25 | 2.7% | 0.27 | 0.50 (ix_range_shock_f -0.34) | 0.42 | 0.05 | **weak** |
| M7 | `jump_drift` | 5-min bars + overnight | W 21/63/126 | -0.19 | -0.43 | 0.08 | -0.21 | 0.02 | 0.2 | -0.67 | 3.4% | 0.33 | 0.56 (hi52 0.59) | 0.46 | -0.11 | **dead** |
| V1 | `left_tail_mom` | daily returns | W 126/252/504 | 0.49 | 0.40 | 0.63 | 0.40 | 0.24 | 1.8 | 0.04 | 3.3% | 0.37 | 0.73 (abn_trades -0.44) | 0.66 | 0.42 | **spiky** |
| C3 | `seasonal_reversal` | daily returns (2004+) | last year K 5/10/20 | 0.04 | -0.46 | 0.27 | -0.02 | -0.19 | -1.4 | -0.39 | 3.6% | 0.53 | 0.64 (asset_growth 0.62) | 0.61 | 0.17 | **weak** |
| M8 | `auction_dislocation_lag` | trade summary auction prints | lags L 1/3/6 | 0.71 | 0.66 | 0.79 | 0.67 | 0.41 | 4.8 | -0.59 | 14.2% | 0.18 | 0.79 (ix_vwap_slip_last30 0.86) | 0.35 | 1.42 | **promising** |
| P2 | `vshape_overhang` | VWAP, dollar volume, PIT market cap | window 252/630/1260 | 0.16 | -0.09 | 0.27 | 0.16 | 0.44 | 1.9 | 0.03 | 4.0% | 0.18 | 0.24 (hi52 0.41) | 0.17 | -0.20 | **weak** |
| P3 | `info_day_momentum` | daily returns, dollar volume | L 126/252/504 | 0.33 | 0.14 | 0.38 | 0.36 | -0.02 | -0.2 | 0.05 | 2.2% | 0.52 | 0.66 (frog 0.72) | 0.61 | 0.36 | **weak** |
| P5 | `unfilled_gap_drift` | opening auction prints, daily | H 10/21/42 | -0.39 | -0.46 | -0.28 | -0.46 | -0.08 | -0.6 | -0.92 | 6.3% | 0.54 | 0.88 (hi52 0.79) | 0.75 | -0.38 | **dead** |
| C5 | `spec_weekday_tilt` | daily returns, fundamentals | W 10/21/63 | 0.27 | 0.08 | 0.48 | 0.48 | 0.36 | 2.2 | -3.04 | 42.7% | 0.03 | 0.13 (hi52 0.17) | 0.02 | 0.70 | **weak** |
| C7 | `factor_seasonality` | industry returns (2004+) | last year K 5/10/20 | 0.72 | 0.64 | 0.80 | 0.64 | 0.51 | 2.8 | 0.09 | 9.7% | 0.04 | 0.19 (seasonality 0.34) | 0.15 | 0.96 | **promising** |
| X1 | `latent_factor_mom` | risk-model style returns | L 126/252/504 | 0.06 | -0.02 | 0.27 | 0.23 | 0.55 | 3.5 | -0.09 | 4.2% | 0.28 | 0.56 (rx_fund_pmom12_1_k50 0.59) | 0.45 | 0.53 | **weak** |
| M5 | `retail_herding_split` | trade summary retail flow (1530) | W 3/5/10 | 0.66 | 0.46 | 0.73 | 0.69 | 0.18 | 2.6 | -0.65 | 11.2% | 0.03 | 0.19 (ix_trf_chg1 -0.24) | 0.07 | 0.22 | **promising** |
| M3 | `jump_overnight_beta` | 5-min bars stock + SPY | W 126/252/504 | -0.37 | -0.55 | -0.14 | -0.39 | -0.12 | -1.2 | -0.71 | 2.4% | 0.15 | 0.31 (div_month -0.29) | 0.27 | -0.53 | **dead** |
| M6 | `abs_retail_imbalance` | trade summary retail flow | W 32/63/126 | 0.34 | 0.28 | 0.49 | 0.33 | 0.14 | 1.6 | -0.01 | 2.5% | 0.44 | 0.48 (ix_retail_oib_1530_1 -0.28) | 0.44 | 0.17 | **weak** |
| M9 | `hf_liquidity_shock` | 5-min bars | S 10/21/42 | 0.34 | 0.31 | 0.35 | 0.35 | 0.51 | 2.9 | 0.10 | 3.4% | 0.78 | 0.90 (amihud_chg -0.92) | 0.88 | 0.22 | **weak** |
| M11 | `vwap_twap_accum` | 5-min bars | W 5/10/20 | -0.52 | -0.58 | -0.49 | -0.49 | -0.36 | -4.4 | -1.42 | 8.2% | 0.09 | 0.23 (ix_vwap_slip_1530 0.28) | 0.08 | -0.50 | **dead** |
| M12 | `dark_inst_shock` | trade summary TRF + retail (1530) | S 1/2/4 | 0.78 | 0.63 | 0.93 | 0.65 | 0.21 | 2.8 | -0.85 | 13.8% | 0.09 | 0.77 (ix_trf_chg1_1530 0.83) | 0.63 | 0.96 | **promising** |
| M13 | `quiet_range_run` | 5-min bar range (ix) | K 2/4/8 | -0.14 | -0.25 | -0.05 | -0.13 | 0.41 | 3.6 | -0.93 | 11.9% | 0.38 | 0.93 (ix_range_shock_e 0.95) | 0.65 | 0.61 | **dead** |
| P1 | `ma_distance` | daily returns | long MA 100/200/400 | 0.33 | 0.13 | 0.41 | 0.33 | 0.75 | 2.9 | 0.17 | 2.7% | 0.87 | 0.98 (hi52 0.97) | 0.96 | 0.17 | **weak** |
| P4 | `hi52_cross_event` | daily returns, dollar volume | H 5/10/21 | 0.69 | 0.65 | 0.75 | 0.70 | 0.04 | 0.2 | 0.08 | 6.1% | 0.13 | 0.22 (rx_fund_rev1_ops -0.22) | 0.16 | 0.28 | **unclassified (gross ok, base IC t < 2)** |
| V2 | `downside_tail_beta` | daily returns | W 126/252/504 | 0.49 | 0.39 | 0.65 | 0.39 | 0.37 | 2.7 | 0.11 | 2.4% | 0.15 | 0.36 (mom_resid 0.29) | 0.31 | 0.35 | **spiky** |
| V3 | `vol_of_vol` | 5-min realised variance (ix) | W 32/63/126 | 0.06 | -0.29 | 0.30 | -0.29 | 0.02 | 0.2 | -0.72 | 3.4% | 0.12 | 0.36 (ix_rkurt_f_21 -0.36) | 0.29 | -0.06 | **weak** |
| V6 | `bac_smax` | daily returns | W 630/1260/2520 | 0.23 | 0.10 | 0.33 | 0.13 | 0.15 | 0.7 | -0.06 | 2.1% | 0.64 | 0.75 (value_composite -0.73) | 0.70 | 0.09 | **weak** |
| V7 | `overnight_var_share` | daily returns | W 63/126/252 | -0.01 | -0.19 | 0.27 | -0.10 | -0.24 | -2.7 | -0.52 | 3.1% | 0.17 | 0.42 (ix_rv_e_21 0.38) | 0.34 | 0.02 | **dead** |
| C4 | `mood_beta` | daily returns | W 378/756/1512 | 0.12 | -0.11 | 0.39 | -0.11 | 0.13 | 0.8 | -2.28 | 40.9% | 0.03 | 0.10 (ix_range_shock_f 0.12) | 0.04 | -0.21 | **weak** |
| X2 | `factor_daily_continuation` | risk-model style returns | L 1/2/4 | 0.62 | 0.44 | 0.92 | 0.64 | 0.80 | 5.2 | -0.45 | 20.8% | 0.41 | 0.76 (rx_fund_rev1_style 0.79) | 0.55 | 1.70 | **promising** |
| P8 | `salience_tk` | daily returns | W 10/21/42 | 0.32 | 0.30 | 0.52 | 0.35 | 0.27 | 1.9 | -0.11 | 6.4% | 0.37 | 0.85 (rev_21d 0.80) | 0.77 | 0.38 | **spiky** |
| V4 | `exp_idio_skew` | daily returns, size/liquidity styles | H 126/252/504 | 0.24 | 0.15 | 0.37 | 0.23 | 0.18 | 1.6 | -0.08 | 2.3% | 0.24 | 0.36 (rx_stat_peer_mom 0.37) | 0.34 | 0.21 | **weak** |
| P8b | `prospect_value` | daily returns | K months 30/60/120 | -0.60 | -0.74 | -0.34 | -0.59 | -0.72 | -4.8 | -0.85 | 2.0% | 0.55 | 0.69 (mom_12_1 -0.65) | 0.67 | -0.61 | **dead** |
| K4 | `footprint_rev` | 5-min bars + sector ETF, daily returns | norm window 21/63/126 | 0.85 | 0.76 | 0.95 | 0.95 | 0.79 | 4.4 | -0.39 | 29.2% | 0.55 | 0.92 (rev_1d 0.92) | 0.90 | 0.84 | **promising** |
| K19 | `ac_gated_rev` | daily returns | W 32/63/126 | 0.95 | 0.90 | 1.12 | 0.98 | 0.61 | 4.5 | -0.73 | 29.5% | 0.43 | 0.75 (rev_1d 0.83) | 0.71 | 0.98 | **promising** |
| M3b | `overnight_beta` | daily overnight returns | W 126/252/504 | -0.46 | -0.56 | -0.30 | -0.52 | -0.12 | -0.9 | -0.80 | 2.7% | 0.14 | 0.43 (bab -0.53) | 0.37 | -0.47 | **dead** |
| K5 | `onvar_gated_rev` | daily returns | W 63/126/252 | 0.70 | 0.49 | 0.88 | 0.84 | 0.76 | 4.2 | -0.45 | 29.8% | 0.57 | 0.95 (rev_1d 0.95) | 0.92 | 0.73 | **promising** |
| K18 | `intraday_delay` | 5-min bars stock + SPY | W 63/126/252 | 0.36 | 0.16 | 0.52 | 0.52 | 0.32 | 3.0 | 0.19 | 2.8% | 0.36 | 0.49 (ix_oddlot_lvl 0.49) | 0.44 | 0.48 | **spiky** |
| K18g | `delay_gated_catchup` | 5-min bars stock + sector ETF + SPY | W 63/126/252 | 0.41 | 0.24 | 0.48 | 0.45 | 0.21 | 1.5 | -1.22 | 28.0% | 0.39 | 0.76 (rev_id_5d 0.78) | 0.70 | 0.44 | **weak** |
| K16 | `auction_horizon_rev` | closing-auction share (trade summary), daily returns | W 21/63/126 | 0.85 | 0.74 | 0.94 | 0.93 | 0.66 | 3.6 | 0.11 | 16.7% | 0.56 | 0.96 (rev_resid_5d 0.97) | 0.93 | 0.79 | **promising** |
| M1+ post-hoc | `slot_momentum_open` | as M1 | L 126/252/504 | 1.13 | 0.97 | 1.22 | 1.22 | 0.60 | 5.4 | 0.90 | 2.1% | 0.34 | 0.62 (tug_12m -0.60) | 0.59 | 1.14 | **promising** |
| M11+ post-hoc | `vwap_twap_rev` | as M11 | W 5/10/20 | 0.52 | 0.49 | 0.58 | 0.49 | 0.36 | 4.4 | -0.44 | 8.2% | 0.09 | 0.23 (ix_vwap_slip_1530 -0.28) | 0.08 | 0.50 | **promising** |

## Summary

42 ideas evaluated (32 in round one, 7 in round two, 3 in round three), 252 grid cells plus 12 diagnostics.

**Promising and not redundant (base R² vs library < 0.5):**

- `slot_momentum` (M1): 0.73 gross median, min 0.59, net 0.53, R² 0.46. Momentum in each
  stock's own intraday slot returns; the opening 30 minutes carry it (diagnostic 1.00), the last
  30 minutes and the auction run the other way. The post-hoc open-slot-only version
  `slot_momentum_open` reaches 1.13 median (net 0.63-0.90) but R² rises to 0.62, and it was
  chosen after seeing the slot diagnostics.
- `basket_footprint_rev` (M4): 0.51 median, R² 0.12; reverse the excess sector-basket
  component of today's move (today's intraday beta to the sector ETF minus its trailing beta,
  times the ETF's return). Weak in 2017-2019 and 28%/day turnover (net -1.85).
- `factor_seasonality` (C7): 0.72 median, min 0.64, net 0.09-0.31, R² 0.19; industry-return
  seasonality (each stock inherits its industry's mean return over the coming 21 sessions in
  years 2..K). Lumpy by year (negative 2012-13).
- `retail_herding_split` (M5): 0.66 median, R² 0.19, style R² 0.03; short stocks where an
  abnormal retail share of volume bought into an up day (herding leg only).
- `vwap_twap_rev` (post-hoc sign flip of the dead M11): 0.52 median, R² 0.23; volume
  concentrated at the day's high prices predicts lower returns. Chosen after the fact.

Their daily P&Ls are close to uncorrelated with each other (|corr| <= 0.2 except the two slot
variants), see the correlation table below.

**Promising but redundant:** `auction_dislocation_lag` (M8; R² 0.79, `ix_vwap_slip_last30`),
`dark_inst_shock` (M12; 0.77, `ix_trf_chg1_1530`), `factor_daily_continuation` (X2; 0.76,
`rx_fund_rev1_style`), and the three reversal gates `footprint_rev` (K4; 0.92),
`ac_gated_rev` (K19; 0.75), `onvar_gated_rev` (K5; 0.95) and `auction_horizon_rev` (K16;
0.96), which are all `rev_1d` / `rev_5d` (0.65 / 0.81 gross) shaped by a conditioner and lift
them to 0.7-1.1. Every gate tested worked in its stated direction (about +0.2 Sharpe over its
ungated version), so the conditioners are worth feeding to the combiner as interaction features
of the reversal family rather than as new alphas.

**Calendar:** the weekday effect (C1) is real at half-life 0 (1.40 gross, IC t 6.4; demeaned
version 1.30, style R² 0.02) but smoothing turns it into momentum (R² 0.83 at the headline
half-life), so it needs a no-smoothing book. Day-of-month (C2) looks like the same effect in
another coordinate (P&L corr 0.92 with C1); its demeaned version is weak.

**Spiky / unclassified:** `intraday_delay` (K18 measure: 0.52 base, IC t 3.0, R² 0.49 vs
`ix_oddlot_lvl`), `left_tail_mom` (V1), `downside_tail_beta` (V2), `salience_tk` (P8,
R² 0.85 vs `rev_21d`), `hi52_cross_event` (P4: 0.69 median but base IC t 0.2).

**Dead:** `jump_drift` (M7; intraday jumps reverse, IC t -3.1), `unfilled_gap_drift` (P5),
`jump_overnight_beta` (M3), `overnight_beta` (M3b), `vwap_twap_accum` (M11, wrong sign),
`quiet_range_run` (M13), `overnight_var_share` (V7), `prospect_value` (P8b; it is momentum with
the opposite sign). The rest are weak (median 0-0.5).


## Ideas

### C1 `weekday_seasonality`

Built: mean industry-relative log return on the coming session's weekday over the past Y years (skip 20 sessions), from the panel's daily returns (2004 on). PIT: weekday of t+1 from the calendar; returns to t-20.
The rule's verdict (spiky: median 0.42, all six cells 0.34-0.56 gross at the headline half-life) understates the daily effect: unsmoothed (h0) gross Sharpe is 0.99-1.40 in every cell, IC t 5.6-6.5, and the IC decay peaks every 5 lags (lag 1: 0.0080, lags 5-6, 10-11, 15-16, 20 back to 0.005-0.007 against ~0.001 in between), the weekly signature. **Surprise:** at the 20-session half-life the evaluator picks, the smoothed score averages over weekdays and becomes the stock's trailing mean return, a momentum bet (style R² 0.78, R² vs library 0.83, mom_resid 0.81). On h0 P&L the R² vs library falls to 0.35. A post-hoc diagnostic that subtracts the stock's own mean (`dx_weekday_seasonality_d_demean`, outside the verdict) is reported below. Gross by year (base): 0.34, 0.04, 1.01, 2.19, -1.03, 1.24, 0.49, 0.40. Use as a timing tilt, not a book: h0 turnover is ~100%/day.
Post-hoc diagnostic `dx_weekday_seasonality_d_demean` (4 years, minus the stock's own mean over the same window): h0 gross 1.30, IC t 4.2, style R² 0.02, but 0.02 at the headline half-life (turnover 33%/day). The weekday-specific part is real and orthogonal to momentum, and it lives only at a one-day horizon: an execution-timing input, not a smoothed book.

### M1 `slot_momentum`

Built: five slots per session (overnight, 09:30-10:00, 10:00-15:30, 15:30-16:00 continuous, closing auction) from the trade summary (last trade at 15:30, last regular trade) and the ix bar statistic `r_first30`; per slot the t-stat of its daily returns over L-21 sessions skipping 21; score = mid-session minus the two late slots. PIT: formation ends 21 sessions back; the late slots are known after the close but only enter 21+ sessions later.
Promising and robust: every cell 0.59-0.87 gross, net 0.22-0.53, turnover 2-3%/day, style R² 0.22, R² vs library 0.46 (most correlated `tug_12m`, -0.36). Single-slot diagnostics (L=252, rank): **09:30-10:00 alone 1.00 gross (IC t 5.2)**, 10:00-15:30 0.35, overnight 0.02, 15:30-16:00 -0.43, auction -0.52. So the late slots do predict with the opposite sign, as the thesis says, but the strongest piece is the first half hour, which the base score leaves out; a combination with the open slot is the natural next screen.

### C2 `dom_seasonality`

Built: as C1 on the trading day of the month of t+1 (days 1-10 from the start, last 10 from the end, the middle pooled), over M months, skip 21 sessions.
Spiky (median 0.38, max 0.51 at 96 months). The same smoothing artefact as C1: style R² 0.50-0.76 and R² vs library 0.77 (mom_resid) at the headline half-life; at h0 gross is 0.56-0.80 and R² vs library 0.14. IC t 2.0-3.4, weaker than the weekday version, as expected with ~12 observations a year per cell. Gross by year swings (-1.18 in 2016, +1.67 in 2015). Post-hoc demeaned diagnostic below.
Post-hoc diagnostic `dx_dom_seasonality_d_demean` (48 months, demeaned): h0 gross 0.39, IC t 1.2, -0.47 at the headline half-life. Once the stock's mean is removed little day-of-month effect is left.

### M4 `basket_footprint_rev`

Built: per session, regress the stock's 5-minute returns (buckets 1-71, to 15:30) on its sector ETF's (best trailing-252-day correlation among the 9 SPDRs + SMH, KRE, XBI, XOP, XRT, ITB, re-mapped every 21 sessions from past data); excess basket component = (today's beta - trailing W-session beta) x the ETF's return to 15:30; score = minus it. PIT: all to 15:30, trailing beta from sessions before t, map from rebuilds before t.
Promising (median 0.51, range 0.22-0.77, IC t 2.6-3.4) and new: R² vs library 0.12 (most correlated `frog` 0.22; `rev_1d` not among the top), style R² 0.07. Longer beta windows work better (126: 0.60-0.77). Cost: turnover 25-28%/day, net -1.1 to -2.1: a conditioner/gate for the reversal family (catalogue K4) or a combiner input, not a book.

### M2 `semibeta_spread`

Built: realised semibetas of 5-minute stock returns on SPY (buckets 1-71) summed over W sessions; score = z(beta_N) - z(beta_M-) across the universe.
Weak (median 0.12, -0.02 to 0.30; base IC t 1.1). After the evaluator removes beta and volatility little premium is left, as the catalogue feared; shorter windows (32) do best. R² vs library 0.50.

### M7 `jump_drift`

Built: daily signed jump returns = 5-minute buckets to 15:30 beyond 4 x sqrt(bipower/n) x the session's time-of-day shape (Lee-Mykland style), plus overnight returns beyond 4 SD of the previous 63; summed over W sessions over 63-session volatility.
Dead (median -0.19). **Surprise:** the intraday jump leg reverses (diagnostic `dx_jump_drift_d_id`: IC t -3.1, gross -0.12); the overnight leg alone is flat (IC t 1.3, h0 gross 0.01). In this large-cap universe the under-reaction story does not hold for intraday jumps; overnight jumps overlap `ea_return` (corr 0.53 at h0).

### V1 `left_tail_mom`

Built: expected shortfall (mean of the worst 5% daily log returns) over W sessions; higher (thinner left tail) = buy. Volatility neutralised by the evaluator.
Spiky by the rule (median 0.49, all six cells 0.40-0.63, so it misses "promising" by a hair; base IC t 1.8 but z cells 2.8-3.3). Positive in every cell, but R² vs library 0.73 (spread over many alphas: `abn_trades`, `ix_rv_e_21`, volatility-type signals) and style R² 0.33-0.56: largely a volatility/low-risk restatement.

### C3 `seasonal_reversal`

Built: minus the mean "other-months" return (the 252-session year starting at the coming session k years ago minus its first 21 sessions) over years 2..K.
Weak (median 0.04, -0.46 to 0.27); the 5-year cell is significantly negative (IC t -3.4), i.e. recent years' other-months returns continue rather than reverse. Loads on long-term reversal / value (R² vs library 0.64, `asset_growth` 0.62).

### M8 `auction_dislocation_lag`

Built: minus log(closing auction / 15:30-16:00 VWAP) x the auction's share of volume over its previous 63-session mean, from sessions t-1..t-L (linear decay); the auction is known only after the close, so day t is never used.
Promising (median 0.71, 0.66-0.79; h0 gross 0.81-1.42; IC t 3.0-4.9) and it survives the one-session lag. But **redundant at the headline half-life**: R² vs library 0.79, correlation 0.86 with `ix_vwap_slip_last30` (the same-close version, which no one can trade before the auction). On h0 P&L R² falls to 0.35. The longer decays (L = 6) have the least turnover (10%/day) and the best net (-0.10). Its honest value is as the tradable substitute for `ix_vwap_slip_last30`.

### P2 `vshape_overhang`

Built: An (2016) gain and loss overhangs from turnover-decayed holding weights (daily dollar volume over PIT market cap) with past VWAPs as cost basis; score = gain - 0.2 x loss; recomputed every 5 sessions.
Weak (median 0.16, -0.09 to 0.27; base IC t 1.9, h0 gross negative). Correlated with `hi52` (0.41). The V-shape adds nothing visible over the plain overhang in large caps.

### P3 `info_day_momentum`

Built: 12-1-style momentum split by day type: sum of log returns on high-volume days (log dollar volume > own previous-252-session mean + 0.43 SD, about the top third) minus the sum on the other days, sessions t-L+1..t-21, over volatility. No news flags (volume only).
Weak (median 0.33, 0.14-0.38) with an IC that is not significant (base IC t -0.2): the P&L is mostly the momentum style (style R² 0.36-0.52; R² vs library 0.66, `frog` 0.72). Volume-day weighting does not sharpen momentum here.

### P5 `unfilled_gap_drift`

Built: per session z(overnight gap to the opening auction print) x unfilled share of the gap at the close x abnormal dollar volume, linearly decayed over H sessions.
Dead (all cells -0.28 to -0.46 at the headline half-life; IC t -2.0 to +0.4). Gaps that hold on volume do not drift in this universe over 1-4 weeks; the P&L is a momentum-style loading (style R² 0.48-0.58, R² vs library 0.88).

### C5 `spec_weekday_tilt`

Built: speculative score = mean rank of idiosyncratic volatility (W sessions), MAX (mean of the 5 largest daily returns over max(W, 21)) and unprofitability (minus TTM net income / assets); long it at the close before a Friday, short it before a Monday, flat otherwise.
Weak by the rule (median 0.27, 0.08-0.48) but the Birru pattern is there at the daily horizon: unsmoothed gross 0.65-0.80 for W = 10-21 (IC t 2.2-2.8), fading at W = 63. New (R² vs library 0.13; h0 0.02). It trades twice a week, so turnover is 32-43%/day and net is -1.4 to -3.4 as a book; its use is as a weekday overlay on `ivol` / `max5` positions the book already holds.

### C7 `factor_seasonality`

Built: version (a) only: each stock inherits its SIC2 industry's mean (equal-weighted members) return over the coming 21-session window in years 2..K; evaluated market + style neutral (an industry bet, stated in advance).
Promising and the most robust result of the group: every cell 0.64-0.80 gross (h0 0.68-1.11), positive net (0.09-0.31), IC t 1.5-3.6 (base 2.8), turnover ~10%/day, style R² 0.04-0.07, R² vs library 0.19 (most correlated `seasonality` 0.34). More history helps (K = 20 best). It is the industry part the stock-level `seasonality` throws away by neutralising industries.

### X1 `latent_factor_mom`

Built: sum over 12 non-neutralised Barra-style factors (resvol, nlsize, liquidity, mom, rev, ltrev, liqtrend, divyld, btop, eyield, leverage, growth) of exposure x t-stat of the factor's daily return over L sessions; factor returns re-estimated here from 2009 with the risk model's own regression.
Weak (median 0.06, -0.02 to 0.27) although the IC is significant (IC t 1.7-3.8): the forecast ranks names but the long-short P&L is small and overlaps the fundamental-peer momentum alphas (R² vs library 0.56, `rx_fund_pmom12_1_k50` 0.59). Residual principal components not included.

### M5 `retail_herding_split`

Built: herding score per session = z(retail share of volume to 15:30 vs its previous 63-session mean and SD) x positive part of the retail order imbalance to 15:30 x 1(up day to 15:30); score = minus its W-session sum. Only the herding leg is built (the liquidity-supply leg is the existing `ix_retail_oib_*`).
Promising (median 0.66, 0.46-0.73; IC t 2.6-3.7) and **new**: style R² 0.03, R² vs library 0.19 (nothing correlated above 0.24). Turnover 7-14%/day, net -0.4 to -0.8. The retail share changes in December 2013 (odd lots enter the tape), and the z-score against the stock's own norm absorbs that.

### M3 `jump_overnight_beta`

Built: beta of the stock's 5-minute returns on SPY's over SPY jump buckets (|r_m| > 2.5 x SPY's session bipower SD x time-of-day shape, to 15:30) in the last W sessions, at least 3 SPY-jump sessions in the window. (The jump threshold was lowered from 3 to 2.5 SD before any evaluation, because at 3 SD 2012-2013 had too few SPY jumps for an estimate.) Overnight beta not built.
Dead and consistently negative (-0.14 to -0.55; IC t about -1): high jump beta earns less, not more, after beta and volatility are neutralised; it behaves like a residual low-risk effect, not a jump premium.

### M6 `abs_retail_imbalance`

Built: mean |retail order imbalance| (sub-penny rule, full session, so lagged a session) over W sessions.
Weak (median 0.34, 0.28-0.49, all positive; longest window best, IC t 2.3 at 126). Style R² 0.44 (liquidity/size). The sign agrees with the liquidity-cost premium; small and slow.

### M9 `hf_liquidity_shock`

Built: minus the rise of an intraday price-impact estimate (slope of |5-minute return| on sqrt(dollar volume), buckets 1-71): mean over S sessions over the mean of the 252 before, minus 1.
Weak (median 0.34, tight 0.31-0.35, IC t 2.3-3.8) and **redundant**: R² vs library 0.90, correlation -0.92 with `amihud_chg` (the library's daily version with the opposite sign) and style R² 0.79. The intraday estimate is not a better measure in practice.

### M11 `vwap_twap_accum`

Built: mean of (VWAP - TWAP) / (high - low) to 15:30 over W sessions (bucket VWAPs and volumes; TWAP = mean bucket close).
Dead as specified (all six cells -0.49 to -0.58, IC t -3.9 to -5.0): **the sign is reliably the other way**. Volume concentrated at the day's high prices predicts lower returns: a reversal/overreaction signal, not accumulation. R² vs library only 0.23 (`ix_vwap_slip_1530` 0.28). Not flipped here (the grid and sign were fixed in advance); a pre-registered reversed version is a candidate for the next round.

### M12 `dark_inst_shock`

Built: non-retail TRF share of volume to 15:30 (TRF share minus the sub-penny retail share): mean of the last S sessions minus the mean of the 63 before.
Promising by the rule (median 0.78, 0.63-0.93; h0 0.96-1.59; IC t 1.2-4.6, base 2.8) but **redundant**: R² vs library 0.77, correlation 0.83 with its parent `ix_trf_chg1_1530`. Subtracting the retail part does not change much. Turnover 11-17%/day, net -0.3 to -1.2.

### M13 `quiet_range_run`

Built: minus log of the mean 09:30-15:30 range over the last K sessions over the 63-session mean before (ix bar statistic `range_cut`).
Dead at the headline half-life (all cells -0.05 to -0.25 gross at hl 20, chosen by net Sharpe), although unsmoothed it is positive (h0 0.08-1.01, IC t 2.1-5.0) and decays with K (K=2 best, K=8 weakest). That answers the catalogue's question: longer quiet runs are worth *less*, so the parent `ix_range_shock_e` is a one-day effect, not an attention effect that persists. Redundant with the parent (R² 0.93, corr 0.95).

### P1 `ma_distance`

Built: log(MA_{L/10} / MA_L) of the total-return index over 252-session volatility.
Weak (median 0.33, 0.13-0.41; IC t 1.3-3.6) and **redundant**: R² vs library 0.98 (`hi52` 0.97), style R² 0.75-0.91. It is the 52-week-high / momentum family again.

### P4 `hi52_cross_event`

Built: event = first close above the prior 252-session high (or below the low) after at least 21 sessions without one, on dollar volume above 1.5x its 63-session mean; score = number of such events in the last H sessions (both sides long, per the paper), zero elsewhere.
The rule leaves it unclassified: gross passes but the base IC is not significant (IC t 0.2; the rank IC is diluted by the mostly-zero score): the gross Sharpe is 0.65-0.75 in all six cells, net 0.02-0.20, turnover 5-7%/day, style R² 0.11-0.13, R² vs library 0.22. A sparse event long book; worth an event-study read (long-only excess return after the cross, by side) before any further judgement.

### V2 `downside_tail_beta`

Built: mean rank of (downside beta - beta) and minus coskewness with the equal-weighted market, daily returns over W sessions (Kelly-Jiang tail beta not built).
Spiky by the rule (median 0.49, 0.39-0.65; IC t 2.4-3.0, every cell positive); longer windows better (504: 0.65, net 0.35). Low overlap: style R² 0.15, R² vs library 0.36. Near the "promising" line.

### V3 `vol_of_vol`

Built: minus the standard deviation of log daily realised variance (5-minute returns to 15:30, ix bar statistic) over W sessions.
Weak (median 0.06, -0.29 to 0.30): only the 32-session window has an IC (t 2.9-3.2); the base cell is flat.

### V6 `bac_smax`

Built: minus the correlation of 3-session overlapping log returns with the market's over W sessions (volatility neutralised by the evaluator; the within-volatility-quintile ranking is approximated by that neutralisation).
Weak (median 0.23, all positive, IC t 0.0-0.9) and mostly a value tilt: style R² 0.60-0.66, R² vs library 0.75 (`value_composite` -0.73).

### V7 `overnight_var_share`

Built: sum of squared overnight log returns over the sum of squared overnight and intraday ones, W sessions; positive sign (premium for overnight risk).
Dead by the rule (median -0.01) and the IC is significantly negative in the longer windows (IC t -2.3 to -2.7): names whose variance arrives overnight earn *less*, not more, after beta and volatility.

### C4 `mood_beta`

Built: Friday beta minus Monday beta on the equal-weighted market over W sessions; long it at the close before a Friday, short it before a Monday, flat otherwise.
Weak (median 0.12, -0.11 to 0.39; IC t 0.7-1.6); only the 6-year window is positive throughout. Turnover 30-41%/day by construction. New (R² vs library 0.10) but no evidence of an edge.

### X2 `factor_daily_continuation`

Built: over the last L sessions, sum over the 12 non-neutralised styles of yesterday's exposure x the style's daily return (the factor part, bet to continue) minus the stock-specific part (return minus industry mean minus that factor part, bet to revert).
Promising by the rule (median 0.62, 0.44-0.92; h0 0.96-2.04; IC t 4.1-6.6) but **redundant**: R² vs library 0.76, correlation 0.79 with `rx_fund_rev1_style` (a residual-reversal alpha). The gain is the reversal of the specific part, which the library already has; whether the factor-continuation term adds anything needs a split screen (factor part alone), not run.

### P8 `salience_tk`

Built: Cosemans-Frehen salience-theory value over W sessions (salience |r - m| / (|r| + |m| + 0.1) against the equal-weighted market, weights 0.7^rank normalised to mean 1, covariance with the stock's returns), negated.
Spiky by the rule (median 0.32, 0.30-0.52; IC t 0.8-2.0) and **redundant**: R² vs library 0.85 (`rev_21d` 0.80). In large caps it is one-month reversal.

### V4 `exp_idio_skew`

Built: walk-forward: every 21 sessions, cross-sectional OLS of realised skewness of industry-relative daily returns over the last H sessions on predictors measured H sessions earlier (that skewness, volatility, 12-month return, size and liquidity styles, all cross-sectional z-scores); the expanding mean of the coefficients known at t applied to today's predictors; score = minus the forecast.
Weak (median 0.24, 0.15-0.37, all positive; IC t 1.6-2.7). The H = 126 and 504 cells load heavily on styles (style R² 0.69-0.86, size), the base less (0.24).

### P8b `prospect_value`

Built (pre-registered in round two, the second half of P8): minus the Tversky-Kahneman prospect value of the last K monthly (21-session) market-adjusted log returns (alpha 0.88, lambda 2.25, gamma 0.61, delta 0.69), every 21 sessions.
Dead and strongly the other way (all cells -0.34 to -0.74, IC t -3.9 to -5.7): a high prospect value is a long run of good months, i.e. momentum (`mom_12_1` corr -0.65 with the negated score). In this universe momentum wins over the prospect-theory overpricing story.

### K4 `footprint_rev`

Conditioner K4 (pre-registered in round two): `rev_1d` on industry-relative returns, each name's reversal weighted by today's intraday R² with its sector ETF (to 15:30) over its trailing norm.
All cells 0.76-0.95 gross (IC t 4.0-4.4) against 0.65 for the library's `rev_1d` (IC t 4.5), but R² vs library 0.92 (`rev_1d` 0.92): it is a better-gated `rev_1d`, not a new signal. The gate's value is the ~0.1-0.3 Sharpe uplift over the parent, to be confirmed by putting the gate inside the reversal family in the combiner.

### K19 `ac_gated_rev`

Conditioner K19 (pre-registered in round two): reverse today's industry-relative return only in proportion to the negative part of the stock's own first-order autocorrelation over W sessions.
All cells 0.90-1.12 gross (h0 0.83-1.47, IC t 4.1-5.8) against 0.65 for `rev_1d`; R² vs library 0.75 (`rev_1d` 0.83). Like K4, an improved reversal, best read as a gate for the reversal family; turnover 24-30%/day, net -0.3 to -0.7.

### M3b `overnight_beta`

M3 overnight leg (pre-registered in round two): long low overnight beta, short high (beta of the stock's close-to-open return on the market's close-to-open return over W sessions).
Dead: all cells -0.30 to -0.56 gross, IC t -0.9 at base. R² vs library 0.43 (`bab` -0.53): a high overnight beta is mostly a high beta, and low-beta tilts lost money in 2012-19 after style neutralisation. The catalogue's sign (overnight beta is overpriced) does not hold here.

### K5 `onvar_gated_rev`

Conditioner K5 (pre-registered in round two): reverse today's industry-relative return, scaled up for stocks whose overnight share of variance over W sessions is low (moves made in the session, where liquidity-driven reversal is strongest).
Base 0.84 gross (cells 0.49-0.88; rank cells 0.79-0.88, z cells 0.32-0.52), IC t 4.2. R² vs library 0.95 (`rev_1d` 0.95): almost all of it is `rev_1d`; the gate adds about 0.2 Sharpe. Turnover 30%/day, net -0.45.

### K18 `intraday_delay`

Built (round three, pre-registered): Hou & Moskowitz (2005) price delay on 5-minute bars. Per session, over buckets 3-71 (to 15:30), sums of r_k m_k, r_k m_(k-1), r_k m_(k-2) and m_k^2 with m = SPY (one new bar pass, `_px_delay.py`, 61 s); over W sessions B0 and BL = lag-1 + lag-2 betas, delay = BL / (|B0| + |BL|). Long delayed stocks.
Spiky: median 0.36 (0.16-0.52); base (W 126) 0.52 gross, h0 0.48, IC t 3.0, net 0.19, turnover 3%/day. Short window (63) is too noisy (0.16-0.19). R² vs library 0.49 (`ix_oddlot_lvl` 0.49), style R² 0.36: partly a small/illiquid-name tilt that survives neutralisation. Diagnostic against the sector ETF (`dx_intraday_delay_d_etf`, W 126): 0.59 gross, IC t 3.2. A slow characteristic that could be worth a combiner slot; borderline redundant.

### K18g `delay_gated_catchup`

Built (round three, pre-registered, K18 as a gate): today's catch-up gap to the sector ETF (trailing 63-session 5-minute beta x the ETF's return to 15:30 minus the stock's return to 15:30) x (0.5 + rank of the SPY delay over the previous W sessions).
Weak: median 0.41 (0.24-0.48), base IC t 1.5, turnover 28%/day, net -1.2. The ungated gap (`dx_delay_gated_catchup_d_plain`) is 0.24 gross, so the delay gate does add about 0.2, in the stated direction. R² vs library 0.76 (`rev_id_5d` 0.78): the gap is an intraday residual reversal.

### K16 `auction_horizon_rev`

Built (round three, pre-registered, K16): -((1 - a) z(r1) + a z(r5)), r1 / r5 the industry-relative log return today / over 5 sessions, a = 0.5 + rank of the mean closing-auction share of volume over the W sessions before today.
Promising on the rule (median 0.85, 0.74-0.94, base 0.93, IC t 3.6, net 0.11) but **redundant**: R² vs library 0.96 (`rev_resid_5d` 0.97). The equal mix without the gate (`dx_auction_horizon_rev_d_plain`) makes 0.71, so routing high-auction-share names to the 5-day clock adds about 0.2 Sharpe in the stated direction. Like K4/K5/K19, a refinement of the reversal family, not a new alpha.

### M1+ post-hoc `slot_momentum_open`

**Post-hoc** (designed after the M1 diagnostics showed the 09:30-10:00 slot strongest): score = t(09:30-10:00) + t(10:00-15:30) - t(15:30 -> close), same t-statistics and grid as M1.
Every cell 0.97-1.22 gross, net 0.63-0.90 (turnover ~2%/day), IC t 3.9-5.4: the best slow signal of the group, and better than the library's `mom_id_12m` (gross 0.68, net 0.47). R² vs library 0.62 (`tug_12m` -0.60): it is a sharper intraday-momentum, so it would replace `mom_id_12m` rather than add to it. Because it was designed after looking, it must go through the pseudo-holdout before it counts.

### M11+ post-hoc `vwap_twap_rev`

**Post-hoc** sign flip of M11 (the six cells mirror M11 exactly): median 0.52, 0.49-0.58, IC t 3.9-5.0, low overlap (R² vs library 0.23, style R² 0.09-0.10), turnover 6-11%/day. Volume concentrated at the day's high prices predicts lower returns over 1-2 weeks. Needs the pseudo-holdout, being a flip chosen after the fact.

## Base cells by year (gross Sharpe) and their mutual correlation

| idea (base cell) | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| `slot_momentum` | 0.37 | 1.94 | 0.70 | -0.04 | 1.52 | 1.76 | -0.18 | 1.63 |
| `slot_momentum_open` | 0.80 | 2.12 | 1.86 | 0.88 | 1.73 | 2.14 | 0.18 | 0.76 |
| `basket_footprint_rev` | 1.15 | 1.29 | 0.63 | 1.27 | 0.67 | -0.42 | 0.41 | -0.46 |
| `auction_dislocation_lag` | 2.18 | 0.89 | 1.37 | -1.00 | 0.55 | 0.22 | 0.42 | 1.09 |
| `factor_seasonality` | -0.62 | -0.73 | 2.16 | 0.96 | 0.12 | -0.12 | 1.89 | 1.06 |
| `retail_herding_split` | 1.48 | -0.87 | 1.87 | 1.04 | 1.41 | -0.04 | 0.69 | -0.10 |
| `dark_inst_shock` | -0.68 | 2.24 | 1.29 | 1.08 | 0.42 | 0.03 | 0.41 | 0.55 |
| `factor_daily_continuation` | 2.88 | 1.59 | -0.48 | -0.34 | 2.11 | -0.07 | -0.80 | 0.74 |
| `vwap_twap_rev` | 0.71 | -2.00 | 1.25 | -0.47 | 0.94 | 1.51 | 1.67 | -0.00 |
| `weekday_seasonality` | 0.34 | 0.04 | 1.01 | 2.19 | -1.03 | 1.24 | 0.49 | 0.40 |
| `dom_seasonality` | -0.14 | -0.44 | 1.12 | 1.67 | -1.18 | 1.58 | 0.43 | 0.33 |
| `hi52_cross_event` | 0.09 | 0.91 | 1.67 | 1.43 | -0.90 | 0.12 | -0.30 | 2.33 |
| `downside_tail_beta` | -1.49 | 1.74 | 0.84 | 0.42 | -0.28 | 1.80 | -0.06 | 0.12 |
| `left_tail_mom` | -0.22 | -0.42 | 0.02 | 2.11 | 0.45 | 0.73 | 0.36 | -0.04 |
| `footprint_rev` | 2.30 | 2.16 | -0.51 | -0.06 | 2.09 | 0.83 | -0.20 | 1.83 |
| `ac_gated_rev` | 2.77 | 1.41 | -0.24 | 0.24 | 1.26 | 1.09 | 0.20 | 1.58 |
| `spec_weekday_tilt` | -0.37 | 1.12 | -0.73 | -0.60 | 0.13 | 1.89 | 1.09 | 0.88 |

Correlation of daily gross P&L (base cells, headline half-life):

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 `slot_momentum` | 1.00 | 0.80 | -0.01 | 0.19 | -0.08 | 0.00 | -0.05 | -0.11 | 0.11 | -0.01 | -0.02 | 0.07 | 0.04 | 0.33 | -0.12 | -0.13 | -0.04 |
| 2 `slot_momentum_open` | 0.80 | 1.00 | 0.08 | 0.10 | -0.04 | 0.00 | -0.05 | -0.24 | 0.18 | 0.28 | 0.25 | 0.09 | 0.12 | 0.34 | -0.28 | -0.26 | -0.01 |
| 3 `basket_footprint_rev` | -0.01 | 0.08 | 1.00 | -0.14 | 0.01 | -0.02 | -0.03 | -0.03 | -0.05 | 0.15 | 0.14 | 0.01 | 0.08 | 0.04 | -0.02 | -0.05 | 0.05 |
| 4 `auction_dislocation_lag` | 0.19 | 0.10 | -0.14 | 1.00 | -0.05 | 0.04 | -0.02 | 0.17 | -0.03 | -0.26 | -0.27 | -0.05 | -0.06 | -0.01 | 0.21 | 0.20 | -0.10 |
| 5 `factor_seasonality` | -0.08 | -0.04 | 0.01 | -0.05 | 1.00 | -0.01 | 0.02 | -0.05 | 0.05 | 0.13 | 0.15 | 0.04 | 0.04 | -0.02 | -0.13 | -0.11 | 0.03 |
| 6 `retail_herding_split` | 0.00 | 0.00 | -0.02 | 0.04 | -0.01 | 1.00 | 0.07 | -0.06 | 0.03 | 0.09 | 0.07 | -0.03 | 0.01 | -0.06 | -0.09 | -0.06 | -0.02 |
| 7 `dark_inst_shock` | -0.05 | -0.05 | -0.03 | -0.02 | 0.02 | 0.07 | 1.00 | 0.03 | -0.05 | -0.00 | 0.01 | 0.09 | -0.03 | -0.08 | 0.03 | 0.04 | 0.03 |
| 8 `factor_daily_continuation` | -0.11 | -0.24 | -0.03 | 0.17 | -0.05 | -0.06 | 0.03 | 1.00 | -0.09 | -0.31 | -0.28 | -0.18 | -0.03 | -0.09 | 0.72 | 0.64 | -0.13 |
| 9 `vwap_twap_rev` | 0.11 | 0.18 | -0.05 | -0.03 | 0.05 | 0.03 | -0.05 | -0.09 | 1.00 | 0.21 | 0.20 | 0.03 | 0.10 | 0.12 | -0.15 | -0.11 | -0.02 |
| 10 `weekday_seasonality` | -0.01 | 0.28 | 0.15 | -0.26 | 0.13 | 0.09 | -0.00 | -0.31 | 0.21 | 1.00 | 0.92 | 0.12 | 0.32 | 0.08 | -0.40 | -0.34 | 0.13 |
| 11 `dom_seasonality` | -0.02 | 0.25 | 0.14 | -0.27 | 0.15 | 0.07 | 0.01 | -0.28 | 0.20 | 0.92 | 1.00 | 0.09 | 0.31 | 0.05 | -0.39 | -0.31 | 0.13 |
| 12 `hi52_cross_event` | 0.07 | 0.09 | 0.01 | -0.05 | 0.04 | -0.03 | 0.09 | -0.18 | 0.03 | 0.12 | 0.09 | 1.00 | 0.08 | 0.10 | -0.20 | -0.21 | 0.02 |
| 13 `downside_tail_beta` | 0.04 | 0.12 | 0.08 | -0.06 | 0.04 | 0.01 | -0.03 | -0.03 | 0.10 | 0.32 | 0.31 | 0.08 | 1.00 | 0.02 | -0.08 | -0.08 | 0.05 |
| 14 `left_tail_mom` | 0.33 | 0.34 | 0.04 | -0.01 | -0.02 | -0.06 | -0.08 | -0.09 | 0.12 | 0.08 | 0.05 | 0.10 | 0.02 | 1.00 | -0.11 | -0.13 | -0.07 |
| 15 `footprint_rev` | -0.12 | -0.28 | -0.02 | 0.21 | -0.13 | -0.09 | 0.03 | 0.72 | -0.15 | -0.40 | -0.39 | -0.20 | -0.08 | -0.11 | 1.00 | 0.86 | -0.10 |
| 16 `ac_gated_rev` | -0.13 | -0.26 | -0.05 | 0.20 | -0.11 | -0.06 | 0.04 | 0.64 | -0.11 | -0.34 | -0.31 | -0.21 | -0.08 | -0.13 | 0.86 | 1.00 | -0.08 |
| 17 `spec_weekday_tilt` | -0.04 | -0.01 | 0.05 | -0.10 | 0.03 | -0.02 | 0.03 | -0.13 | -0.02 | 0.13 | 0.13 | 0.02 | 0.05 | -0.07 | -0.10 | -0.08 | 1.00 |

## Not built / deferred

| id | idea | reason |
|---|---|---|
| P6 | `share_class_spread` | The evaluator trades only the primary line of each company (`Panel.primary`); the second class is never in the tradable universe, so a within-company pair cannot be evaluated by the harness. Needs a small pairs backtest of its own. |
| P7 | `basket_partial_coint` | Elastic-net baskets + Kalman partial cointegration per stock, re-fit monthly: heavy, and the rx round found peer-spread OU/hedged residuals added nothing over plain reversal; left for a dedicated pairs session. |
| M10 | `informed_intensity` | Needs labelled informed-trading days (parsed 13D transaction schedules, catalogue W13) and a walk-forward classifier; not a one-night build. |
| V5 | `jump_prob_premium` | Mostly the earnings-announcement premium (companion area, earnings group); the non-earnings remainder needs a walk-forward jump logit with the expected-earnings calendar. |
| C6 | `ea_seasonal_quarter` | Merged with EA4 `ea_seasonality` in the shortlist; belongs to the earnings group. |
| C7 (b) | style-factor seasonality | The risk model's factor returns are only built from 2009 here; years 2-10 of style seasonality need them from 2004 (exposures that use fundamentals are thin before 2009). Only the industry version (a) is built. |
| X1 | residual principal components | Only the 12 non-neutralised Barra-style factors enter; the "top 5-10 residual PCs" leg is not built. |

M3's overnight-beta leg and P8's prospect-theory value half were built in round two (`overnight_beta`, `prospect_value`; both dead). Conditioners K1, K2 and K10 (time-series scaling of a whole book) cannot be tested here because the evaluator scales gross exposure to 1 every day.
