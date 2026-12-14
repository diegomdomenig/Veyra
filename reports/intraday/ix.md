# ix: daily alphas from intraday and tick data (J13, J16)

**Round date:** 2026-12-12. **Window:** in-sample 2012-01-03 to 2019-12-31 only. The pseudo-holdout and the holdout were not evaluated.

**What this family is:** daily cross-sectional alphas, evaluated with the daily harness (`veyra alpha eval`), whose inputs come from the tick-trade summary, the minute-bar daily features and the 5-minute bars. No event backtests were run.

**How to read the numbers:**
- **Columns:** the same as `reports/relations.md`.
  - **Gross h0:** the unsmoothed gross Sharpe, which is the selection criterion.
  - **Net:** the evaluator's headline after 5 bp a side and borrow, at the half-life `h` it picked.
  - **Tvr:** daily turnover at that half-life.
  - **IC t:** Newey-West.
  - **IC kept +1d:** the IC with one more day of delay, as a share of the same-close IC.
  - **+yrs/8:** years with positive gross h0 P&L.
  - **Max lib / rx corr:** the largest gross-P&L correlation with an existing library alpha or a relationship (rx) alpha.
- **Trials:** 116 quick screens (`relations.screen`, industry+style neutral, logged in `data/research/screens.parquet` with `area="ix"`) and 30 full evaluations in the registry.
- **"15:30"** means the signal uses only data public by 15:30 (12:30 on early closes):
  - the trade summary's `*_1530` columns and the opening-auction print;
  - 5-minute bars up to bucket 71.

  Everything else uses the whole session through 16:00, and some signals use the official close.

## Headline

| Set | Alphas | EW gross h0 Sharpe | Corr with library EW | Library (40) + set |
|---|---|---|---|---|
| Existing library (non-redundant) | 40 | 2.02 | 1 | |
| ix, all kept (gross h0 ≥ 0.2) | 28 | 4.18 | 0.33 | 3.46 |
| **ix, 15:30-safe** | 15 | **3.40** | **0.29** | 2.76 |
| ix, 15:30-safe and slow (IC kept +1d ≥ 0.5) | 7 | 2.15 | 0.20 | 2.34 |
| ix, close-dependent (16:00 only) | 5 | 2.39 | 0.26 | 2.44 |

(These are equal-risk P&L averages of gross h0 streams, as in the relations headline. Several ix pairs are near-copies; see the clusters below.)

1. **Retail order-flow imbalance (J13) is the best new source.**
   - The BJZZ sub-penny retail imbalance has gross h0 1.6-1.8 for 1-5 day means and 1.0 for 20-day means, with IC t 5.5-6.3. It is almost uncorrelated with everything we have (max library corr 0.15-0.25, `tug_21d`; style R² 0.10-0.14).
   - **The 15:30 version is as good as the full-session one:** `ix_retail_oib_1530_5` 1.72 against 1.63, `ix_retail_oib_1530_1` 1.64 against 1.82. The 5- and 20-day versions keep 79-88% of their IC with an extra day of delay, so they are robust to execution timing.
   - **Caveat: it fades.** By-year gross Sharpe of `ix_retail_oib_1530_5`: +3.5 +3.7 +2.0 +1.9 +1.8 +0.9 −0.1 +0.3 (2012→2019). See risks.
2. **Range shock (new, simple, 15:30-safe).** Buying names whose 09:30-15:30 high/low range is small against their own 63-session mean (`ix_range_shock_e`) gives gross h0 1.67, IC t 5.7 and 7/8 years positive. It is a pure 1-day signal (IC kept +1d ≈ 0). The daily-bar version `ix_range_shock_f` is the same thing (P&L corr 0.98). Max library corr 0.32 (`abn_trades`); style R² 0.41 (volatility).
3. **Realised kurtosis and skewness are slow and robust, but modest.**
   - `ix_rkurt_e_21` (high 21-day realised kurtosis → buy): gross h0 0.89, **net +0.30**, turnover 0.05, 8/8 years, keeps 100% of its IC at +1d. Max library corr −0.20.
   - `ix_rskew_*_21` (Amaya et al.: high realised skewness → sell): gross h0 0.87-1.00, but it is 0.69 correlated with `rev_id_21d`, so mostly known.
4. **Off-exchange (TRF) share jumps.** A rise in today's TRF share against its 63-day mean predicts a positive next day. `ix_trf_chg1_1530` has gross h0 1.19 and IC t 4.3, and is orthogonal to everything (max corr 0.21). It is a 1-day signal, and 2019 carries a large part of it (by-year Sharpe +5.0 in 2019, −0.2/−0.3 in 2017-18).
5. **The close is noisy against the last half hour.**
   - `ix_vwap_slip_last30`, minus log(close / 15:30-16:00 VWAP): gross h0 **2.76**, IC t 8.1, 8/8 years.
   - `ix_rev_last30`, minus log(close / 15:30 price): 1.88.
   - Both need the official close, so **they cannot be computed before the trade they assume**: see risks. They are useful as an execution diagnostic, not as alphas.
6. **Library bug found: `rev_close_vwap` uses after-hours information.** The daily-bar VWAP in the panel includes after-hours trades (README, clean layer). Replacing it with the regular-session VWAP from tick data (`ix_vwap_slip_reg`) drops gross h0 from **4.71 to 1.29**, with P&L correlation 0.93. See "Changes to shared modules".

## Candidates (every fully evaluated ix alpha)

Sorted by gross h0. "When" is 15:30 (safe for a 15:30 decision) or 16:00 (needs the whole session or the official close).

| alpha | when | gross h0 | gross at h | h | net | tvr | style R² | IC t | IC kept +1d | +yrs /8 | max lib corr | max rx corr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ix_vwap_slip_last30` | 16:00 (close) | 2.76 | 1.38 | 20 | -0.27 | 0.21 | 0.18 | 8.05 | 0.30 | 8 | 0.28 rev_close_vwap | 0.14 rx_stat_pcpeer_rev1 |
| `ix_rev_last30` | 16:00 (close) | 1.88 | 0.75 | 20 | -0.85 | 0.22 | 0.21 | 6.68 | 0.24 | 8 | 0.38 rev_close_vwap | 0.20 rx_stat_pcpeer_rev1 |
| `ix_retail_oib_1` | 16:00 | 1.82 | 0.97 | 20 | -0.79 | 0.16 | 0.12 | 6.28 | 0.46 | 7 | 0.15 tug_21d | 0.13 rx_sim_txt_rev10_o3 |
| `ix_range_shock_f` | 16:00 | 1.76 | -0.14 | 20 | -1.24 | 0.19 | 0.44 | 5.82 | 0.00 | 7 | 0.32 abn_trades | -0.23 rx_own_press_spread21 |
| **`ix_retail_oib_1530_5`** | 15:30 | **1.72** | 0.70 | 20 | -0.31 | 0.08 | 0.13 | 5.52 | 0.79 | 7 | 0.22 tug_21d | 0.15 rx_sim_txt_rev10_o3 |
| **`ix_range_shock_e`** | 15:30 | **1.67** | -0.07 | 20 | -1.21 | 0.19 | 0.41 | 5.74 | 0.00 | 7 | 0.31 abn_trades | -0.23 rx_own_press_spread21 |
| **`ix_retail_oib_1530_1`** | 15:30 | **1.64** | 0.94 | 20 | -0.81 | 0.16 | 0.14 | 6.00 | 0.59 | 6 | 0.16 tug_21d | 0.13 rx_sim_txt_rev10_o3 |
| `ix_retail_oib_5` | 16:00 | 1.63 | 0.58 | 20 | -0.43 | 0.08 | 0.11 | 5.49 | 0.79 | 7 | 0.20 tug_21d | 0.12 rx_sim_txt_rev10_o3 |
| `ix_rev_last30_5` | 16:00 (close) | 1.59 | 0.39 | 20 | -0.47 | 0.11 | 0.22 | 6.24 | 0.49 | 8 | 0.21 clv_5d | 0.15 rx_fund_valgap_np_in |
| `ix_vwap_slip_reg` | 16:00 (close) | 1.29 | 0.49 | 20 | -0.91 | 0.25 | 0.43 | 4.62 | 0.20 | 8 | 0.93 rev_close_vwap | 0.67 rx_own_press_spread1 |
| `ix_vwap_slip_tr` | 16:00 (auction) | 1.26 | 0.48 | 20 | -0.92 | 0.25 | 0.43 | 4.56 | 0.21 | 8 | 0.93 rev_close_vwap | 0.67 rx_own_press_spread1 |
| `ix_trf_chg1` | 16:00 | 1.20 | 0.62 | 20 | -1.01 | 0.16 | 0.10 | 4.05 | -0.05 | 6 | -0.21 abn_trades | 0.10 rx_fund_rev2_k10 |
| **`ix_trf_chg1_1530`** | 15:30 | **1.19** | 0.67 | 20 | -1.02 | 0.16 | 0.09 | 4.26 | -0.05 | 6 | -0.20 abn_trades | 0.11 rx_fund_rev2_k10 |
| `ix_rev_pre_cut` | 15:30 | 1.16 | 0.41 | 20 | -1.72 | 0.27 | 0.05 | 3.38 | 0.23 | 6 | 0.36 rev_close_vwap | 0.19 rx_own_press_spread1 |
| **`ix_retail_oib_1530_20`** | 15:30 | **1.05** | 0.44 | 10 | -0.40 | 0.06 | 0.12 | 5.82 | 0.88 | 7 | 0.25 tug_21d | 0.15 rx_own_press_xs_spread21 |
| `ix_rskew_f_21` | 16:00 | 1.00 | 0.94 | 5 | -0.06 | 0.09 | 0.16 | 2.42 | 0.91 | 8 | 0.69 rev_id_21d | 0.64 rx_own_press_spread21 |
| `ix_retail_oib_20` | 16:00 | 0.98 | 0.44 | 10 | -0.41 | 0.06 | 0.10 | 5.92 | 0.87 | 6 | 0.24 tug_21d | 0.14 rx_own_press_xs_spread21 |
| `ix_ofi_1530_1` | 15:30 | 0.95 | 0.39 | 20 | -1.77 | 0.20 | 0.10 | 2.24 | 1.03 | 6 | -0.36 rev_1d | -0.35 rx_own_press_spread1 |
| `ix_rkurt_f_21` | 16:00 | 0.93 | 0.87 | 20 | 0.31 | 0.05 | 0.08 | 3.13 | 0.99 | 8 | -0.19 rev_id_21d | 0.19 rx_own_press_hiturn_peer21 |
| **`ix_rkurt_e_21`** | 15:30 | **0.89** | 0.85 | 20 | **0.30** | 0.05 | 0.08 | 3.08 | 1.00 | 8 | -0.20 rev_id_21d | 0.19 rx_own_press_hiturn_peer21 |
| `ix_rskew_e_21` | 15:30 | 0.87 | 0.88 | 5 | -0.11 | 0.09 | 0.16 | 1.96 | 0.99 | 6 | 0.69 rev_id_21d | 0.64 rx_own_press_spread21 |
| `ix_ofi_last30_5` | 16:00 | 0.67 | -0.27 | 20 | -1.58 | 0.11 | 0.05 | 2.34 | 0.77 | 5 | 0.22 clv_5d | 0.09 rx_own_press_spread1_sm |
| `ix_rev_on_1` | 15:30 | 0.47 | -0.12 | 20 | -1.47 | 0.23 | 0.42 | 3.46 | -0.16 | 5 | 0.46 rev_on_5d | 0.42 rx_own_press_spread1 |
| `ix_pre_vol_shock5` | 15:30 | 0.41 | 0.43 | 20 | -0.24 | 0.06 | 0.20 | 3.50 | 0.85 | 6 | 0.33 abn_trades | 0.20 rx_event_inssell_own13f_63 |
| `ix_rv_e_21` | 15:30 | 0.39 | 0.19 | 10 | -0.26 | 0.05 | 0.41 | 2.97 | 0.95 | 5 | 0.41 net_issuance | 0.33 rx_fund_valgap_np_in |
| `ix_vs_pre_cut_shock` | 15:30 | 0.37 | 0.54 | 20 | -0.81 | 0.13 | 0.09 | 2.81 | 0.38 | 5 | 0.13 abn_trades | 0.10 rx_news_attn_gap21 |
| `ix_oddlot_lvl` | 16:00 | 0.36 | 0.36 | 0 | 0.02 | 0.03 | 0.50 | 4.77 | 0.98 | 6 | 0.59 mom_12_1 | 0.63 rx_event_inssell_own13f_63 |
| `ix_vwap_slip_1530` | 15:30 | 0.34 | 0.11 | 20 | -1.36 | 0.27 | 0.41 | 1.80 | 0.09 | 5 | 0.84 rev_close_vwap | 0.67 rx_own_press_spread1 |
| `ix_ofi_1` | 16:00 | 0.27 | 0.22 | 20 | -1.89 | 0.19 | 0.10 | 0.38 | 3.50 | 4 | -0.39 rev_close_vwap | -0.38 rx_own_press_spread1 |
| `ix_tsize_chg` | 16:00 | -0.14 | 0.28 | 20 | -0.39 | 0.08 | 0.46 | 2.39 | 1.48 | 4 | 0.39 abn_trades | -0.34 rx_own_press_hiturn_spread21 |

### Kept, by the owner's rule (gross h0 ≥ 0.2, turnover < 0.6)

All but `ix_tsize_chg` pass the rule. **For the combiner, I recommend these 13**: the 15:30 versions, one alpha per cluster, and nothing that needs the official close.

| Recommended | Why |
|---|---|
| `ix_retail_oib_1530_1`, `ix_retail_oib_1530_5`, `ix_retail_oib_1530_20` | the J13 source at three speeds; mutual P&L corr 0.5-0.6 |
| `ix_range_shock_e` | 1-day, orthogonal |
| `ix_trf_chg1_1530` | 1-day, orthogonal |
| `ix_rkurt_e_21` | slow, net positive |
| `ix_rskew_e_21` | slow; overlaps `rev_id_21d` |
| `ix_ofi_1530_1` | 1-day; negative corr with `rev_1d` (−0.36) |
| `ix_rev_pre_cut` | the 15:30 analogue of the last-half-hour reversal |
| `ix_pre_vol_shock5`, `ix_vs_pre_cut_shock`, `ix_rv_e_21` | weak; keep only if the combiner can shrink them |
| `ix_oddlot_lvl` | weak; only from 2014 (no odd lots on the tape before 2013-12-09), and 0.59 correlated with `mom_12_1` |

Leave out:
- **The 16:00 duplicates:** `ix_retail_oib_{1,5,20}`, `ix_trf_chg1`, `ix_range_shock_f`, `ix_rkurt_f_21` and `ix_rskew_f_21`. Each has P&L corr 0.93-0.99 with its 15:30 version.
- **The close-dependent ones:** `ix_vwap_slip_last30`, `ix_rev_last30`, `ix_rev_last30_5`, `ix_vwap_slip_tr`, `ix_vwap_slip_reg` and `ix_ofi_last30_5`.
- **`ix_vwap_slip_1530`** and **`ix_ofi_1`:** dominated.

### 16:00 against 15:30

| Signal | Through 16:00 (gross h0) | Through 15:30 (gross h0) | P&L corr |
|---|---|---|---|
| Retail OIB, 1 day | 1.82 | 1.64 | 0.93 |
| Retail OIB, 5 days | 1.63 | 1.72 | 0.95 |
| Retail OIB, 20 days | 0.98 | 1.05 | 0.96 |
| Tick-rule OFI, 1 day | 0.27 | **0.95** | 0.90 |
| TRF share jump | 1.20 | 1.19 | 0.97 |
| Range shock | 1.76 | 1.67 | 0.98 |
| Realised kurtosis, 21 days | 0.93 | 0.89 | 0.99 |
| Realised skewness, 21 days | 1.00 | 0.87 | 0.99 |
| Close vs VWAP | 1.26 (auction vs session VWAP) | 0.34 (last vs VWAP at 15:30) | 0.90 |
| Late-day reversal | 1.88 (15:30→close) | 1.16 (15:00→15:30) | — |

- **Nothing that matters is lost by stopping at 15:30**, except the close-vs-VWAP family, whose edge sits in the last half hour and the auction.
- **The tick-rule OFI is better at 15:30** because the last 30 minutes' order flow predicts the other way. `ix_ofi_last30_5` is the mirror image: high late buying predicts low returns.

### Clusters among ix alphas (gross-P&L corr ≥ 0.6)

- `retail_oib_1` ~ `retail_oib_1530_1` (0.93);
- `retail_oib_5` ~ `retail_oib_1530_5` (0.95);
- `retail_oib_20` ~ `retail_oib_1530_20` (0.96);
- 5-day ~ 20-day retail (0.61-0.62);
- `range_shock_e` ~ `range_shock_f` (0.98);
- `rkurt_e` ~ `rkurt_f` (0.99);
- `rskew_e` ~ `rskew_f` (0.99);
- `trf_chg1` ~ `trf_chg1_1530` (0.97);
- `ofi_1` ~ `ofi_1530_1` (0.90);
- `vwap_slip_1530` ~ `vwap_slip_tr` (0.90);
- `rev_last30` ~ `vwap_slip_last30` (0.74).

Every other pair is below 0.6.

### Robustness of the main candidates (gross h0 Sharpe by year, 2012→2019; IC×1000 by liquidity tercile)

| alpha | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | IC low / mid / high liquidity |
|---|---|---|---|---|---|---|---|---|---|
| `ix_retail_oib_1530_1` | +3.7 | +4.3 | +1.6 | +2.3 | +2.4 | +0.3 | −1.0 | −0.3 | 3.3 / 5.2 / 4.9 |
| `ix_retail_oib_1530_5` | +3.5 | +3.7 | +2.0 | +1.9 | +1.8 | +0.9 | −0.1 | +0.3 | 5.4 / 4.6 / 2.3 |
| `ix_retail_oib_1530_20` | +3.5 | +1.7 | −0.3 | +1.8 | +0.8 | +0.4 | +0.2 | +0.1 | 5.2 / 5.3 / 1.6 |
| `ix_range_shock_e` | +3.6 | +2.5 | +4.1 | +2.4 | +0.9 | +2.1 | +0.5 | −1.8 | 4.1 / 8.4 / 7.2 |
| `ix_trf_chg1_1530` | +0.1 | +2.4 | +0.7 | +1.2 | +0.5 | −0.2 | −0.3 | +5.0 | 3.2 / 3.0 / 3.3 |
| `ix_rkurt_e_21` | +0.7 | +0.4 | +1.8 | +1.2 | +1.1 | +1.4 | +0.5 | +0.1 | 1.2 / 3.6 / 2.9 |
| `ix_rskew_e_21` | +0.3 | +1.8 | −0.0 | −0.2 | +1.6 | +2.3 | +0.8 | +0.8 | 2.8 / 2.3 / 0.9 |
| `ix_vwap_slip_last30` | +7.1 | +6.2 | +2.0 | +1.3 | +1.8 | +0.4 | +2.3 | +1.8 | 8.2 / 7.3 / 15.6 |

**Most of the new 15:30-safe signals weaken after 2016.** Retail OIB and range shock are strongest in 2012-2015, and TRF is concentrated in 2019. Whether they survive the pseudo-holdout (2020-21) is the first thing to check, and retail OIB is exactly where the literature reports problems after 2020 (below).

## Definitions and code

- **Data helpers:** `src/veyra/research/alphas/ix/_ix_data.py`.
  - It lays the trade summary (`trades`), the minute-bar daily features (`feats`) and the 5-minute bar statistics (`bars`, `moments`) onto the daily panel.
  - Results are cached as float32 under `data/research/ix/<panel key>/`.
  - The bar statistics are computed once for 2011-2021 (about 33 s).
- **Signal builders:** every screened signal is in `src/veyra/research/alphas/ix/_ix_sig.py` (`SIGNALS`, 111 entries). `register()` turns one into an `ix_*` alpha in family J.
- **Alpha modules** (auto-imported):
  - `ix/retail.py`: J13;
  - `ix/flow.py`: tick-rule OFI, TRF, odd lots, trade size;
  - `ix/moments.py`: realised moments;
  - `ix/session.py`: returns within the day, VWAP slippage, volume profile, range.
- **Tests:** `tests/test_ix_ix.py` (3 tests).
  - The realised moments match their direct formulas.
  - Long frames land on the right panel cells.
  - **The evaluator handles signals that are NaN on whole rows:** it holds no positions there, the IC is not diluted, and the Sharpe is finite. In the in-sample window this only affects warm-up rows, because bars exist from 2011.

Precise definitions (all have larger = buy):
- **Retail OIB** (`retail_oib[_1530]_w`):
  - the daily imbalance is (retail buy − retail sell shares) / (buy + sell);
  - retail = TRF prints with a sub-penny fraction in (0.6, 1) for buys and (0, 0.4) for sells;
  - the signal is its mean over w sessions (at least 2w/3 observations);
  - `_1530` uses only trades before 15:30.
- **`range_shock_e`:** −[log(H/L) over 09:30-15:30 today − log of its mean over the previous 63 sessions], from bars up to bucket 71. `_f` uses the daily bar's high and low.
- **`trf_chg1_1530`:** today's TRF share of regular-session volume before 15:30, minus its mean over the previous 63 sessions.
- **`rkurt_e_21`, `rskew_e_21`:**
  - the realised kurtosis is n Σr⁴ / RV²;
  - the realised skewness is √n Σr³ / RV^1.5, with RV = Σr²;
  - r are 5-minute log returns from bucket closes, bucket 0 measured from the official open, buckets 0-71;
  - the signal is the 21-session mean, with skewness entering negatively.
- **`ofi_1530_1`:** the tick-rule signed volume over total continuous volume, 09:30-15:30.
- **`rev_pre_cut`:** minus the 15:00-15:30 return from 5-minute bar closes.
- **`vwap_slip_last30`:** −log(official close / VWAP of price-eligible continuous trades 15:30-16:00).
- **`rev_last30`:** −log(official close / last trade before 15:30).
- **`pre_vol_shock5`:** −log(5-session mean pre-market (04:00-09:30) volume / its mean over the previous 63 sessions).
- **`vs_pre_cut_shock`:** the log of the 5-session over the prior 63-session mean of the share of volume up to 15:30 that traded from 15:00 to 15:30.

## What did not work (screens, industry+style neutral; t of the 1-day rank IC)

- **Tick-rule OFI over the session** (t 0.4) and in the first 30 minutes (t −0.5); its 5- and 20-day means were weak too.
  - The flow from 15:00 to 15:30 shows nothing (t 0.6).
  - Only the 09:30-15:30 window shows something, and mostly after controls (residual t 5.0, raw 2.5).
- **Realised measures:**
  - jump share (bipower; t −1.2) and jump counts (t 1.1-1.8);
  - intraday autocorrelation (t 1.4);
  - downside semivariance share and signed jump variation: these are 5-day reversal in disguise (corr 0.6 with `rev5`), and the residual is negative;
  - the realised-volatility shock (t −1.9).
- **Trade-size mix:**
  - block share, level and change (t 0.2-0.6);
  - the TRF share level and its 5-day change (t 0.6-0.8). Only the 1-day jump works.
  - The trade-size change (`ix_tsize_chg`) has gross h0 −0.14. The library's `trade_size` already covers it.
- **Volume profile:**
  - the first-30-minute share (t −1.7);
  - the Herfindahl of bucket volumes (t −2.0);
  - the last-30-minute share (t 2.1);
  - the closing-auction share (t 1.2-2.4).
- **Pre- and after-hours volume:**
  - 1-day shocks are weak (t −1.0 and −1.3; after-hours lagged a session because it is known only after the close);
  - the 5-day pre-market shock is the only usable one (t −3.4, gross h0 0.41);
  - overnight volume (20:00-04:00) is empty before Massive's 2026 overnight session, so it cannot be tested.
- **Overnight versus intraday (J1) as daily signals:**
  - previous close to opening auction (t 3.5, but gross h0 0.47 and 0.46 correlated with `rev_on_5d`);
  - intraday to 15:30 and close to 15:30: these are `rev_1d` (corr 0.86-0.97);
  - the overnight-minus-intraday tug at 1 and 5 days (t 2.3 and 1.6, 0.64 correlated with `rev1`);
  - 5-day overnight reversal (t 0.8).
- **Close location at 15:30** (t 2.2, corr 0.66 with `rev1`; the library's `clv_5d` covers it).
- **Retail variants:**
  - the volume-weighted multi-day OIB is weaker than the mean of daily OIBs (t 3.2-4.5 against 5.5-6.6);
  - the trade-count OIB is equivalent to the share version;
  - the retail-share shock is weak (t −2.2).

## Look-ahead and other risks

1. **Close-dependent signals (`ix_vwap_slip_last30`, `ix_rev_last30`, `_5`, `ix_vwap_slip_tr`, `ix_vwap_slip_reg`).** They compare the official close with earlier prices and are traded at that same close. That is not look-ahead under the harness's same-close convention, but no one can compute them before the auction they trade in.
   - They keep only 20-30% of their IC with a one-day delay.
   - Part of the edge is probably auction-print noise (bounce), which reverses next day by construction.
   - **Treat them as an execution finding:** the closing print overshoots the last-half-hour VWAP, and the overshoot reverses. That bears on MOC against last-30-minute VWAP execution, which is now in the eod agent's territory.
2. **After-hours volume** is known only after 16:00, so `post_vol_*` are lagged a session.
   - The daily-bar VWAP includes after-hours trades, which affects the library (see below).
   - My VWAP signals use the trade summary's regular-session, price-eligible VWAP instead.
3. **The coordinator's bars5 VWAP warning.**
   - **None of my numbers change.** No ix signal reads the bars5 `vwap` field: the bar statistics use only open/high/low/close/volume.
   - The trade-summary VWAPs I use are price-eligible (they exclude trades that do not update the high/low).
   - I screened the all-trades versions too (`vwap_slip_tr_all`, `vwap_slip_last30_all`, Massive's bar definition). They give the same ICs to 0.0001.
   - If bars5 is rebuilt with changed `close`/`high`/`low`, delete `data/research/ix/*/bs_*.npy` so the bar statistics are recomputed.
4. **The retail OIB decays.**
   - Its gross Sharpe falls from +3.5 in 2012-13 to about 0 in 2018-19.
   - Odd lots entered the tape on 2013-12-09, which changes the measure; the 2014 break is visible in the 20-day version.
   - BJZZ's sub-penny rule is known to misclassify many trades. The misclassification grows as wholesalers' price improvement changes, which is the post-2020 issue in the catalogue.
   - Expect the pseudo-holdout to be weak. Do not size it on the 2012-2015 numbers.
5. **Concentration.** `ix_trf_chg1*` earns a large part of its P&L in 2019 (+5.0 that year against −0.2/−0.3 in 2017-18). `ix_range_shock_*` is negative in 2019.
6. **Selection.** These are 29 survivors (plus one diagnostic) of 116 screens. The 15:30 and 16:00 pairs are not independent tests.
7. **Early closes.** The "15:30" cut is 12:30 on 13:00 closes, consistent with the trade summary's `*_1530` columns.

## Changes to shared modules I would want

1. **(Important) `rev_close_vwap`, and any use of `panel.vwap` / `r_vwap` / `ctx.lr_vwap`.**
   - The panel VWAP is the daily bar's, which includes after-hours trades that are not known at the close.
   - The same alpha built on the regular-session tick VWAP (`ix_vwap_slip_reg`, otherwise identical) has gross h0 **1.29 instead of 4.71**, IC t 4.6 instead of 6.7, and P&L corr 0.93.
   - The gap between the two VWAPs is a median of 0.5 bp, yet as a signal on its own it screens at IC t 8.5 (`ix_vwap_panel_err`, logged as screen round `ix2`). Its raw IC with the next overnight return is about 3 times larger in names with high after-hours volume (0.0098 against 0.0032). That fits after-hours information leaking into the close-time signal.
   - `rev_vwap_5d` and `pca_s_vwap` use the same VWAP too.
   - **Suggestion:** replace `panel.vwap` with the trade summary's regular-session `vwap` (2004+; the daily bar's VWAP only as a fallback), and re-run the library and the combiner. `rev_close_vwap` currently has weight in combinations, and its 4.7 is mostly not real.
2. **`trades.scan()` laid onto the panel.** `_ix_data.trades(p, col)` (cached (T, N) per column) is generic and could move to `veyra.research.panel` or `veyra.intraday.trades`. `exec1530._grid` does a similar job.
3. **Bar statistics as a shared daily feature store.** `_ix_data.build_bar_stats` writes 36 daily (T, N) statistics in 33 s. It could become `veyra.research.intraday.daily_stats` for other agents.
4. **`relations.screen` with `neutral="industry+style"`** takes 25-90 s on a loaded machine, against about 15 s with industry only. A cached neutralisation of the controls would make it 3-4 times faster.

## Next steps

1. **Pseudo-holdout (2020-21) for the 15:30 finalists:**
   - `ix_retail_oib_1530_5`;
   - `ix_retail_oib_1530_1`;
   - `ix_range_shock_e`;
   - `ix_trf_chg1_1530`;
   - `ix_rkurt_e_21`.

   The signals already cover 2020-21 (bars and trades are built to 2021).
2. **Feed the recommended 13 to the combiner,** and re-run `exec1530` for them. The `_1530` versions are honest on the 15:30 panel as written. The 16:00 versions are not: they read full-session data through `_ix_data`, whatever the panel.
3. **With quotes:**
   - replace the tick rule with quote-based (Lee-Ready) signing;
   - re-test the BJZZ retail classification with the Barber et al. quote-midpoint refinement, which should repair the post-2017 decay if it is misclassification;
   - re-test `vwap_slip_last30` against the closing mid, to separate auction bounce from real overshoot.
4. **With an LLM news classifier:** split the range shock and the TRF jump by news and no-news days. A low range on a no-news day, or a TRF jump without news, may be where the edge lives.
5. **Execution overlay:**
   - The closing print overshoots the last-30-minute VWAP and reverses (`ix_vwap_slip_last30`, IC t 8, strongest in large caps).
   - For the daily book, compare MOC fills with 15:30-16:00 VWAP fills, conditioned on the 15:30 state: the 15:00-15:30 move and the 15:30 order-flow imbalance.
