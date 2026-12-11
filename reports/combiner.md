# Cost-aware alpha combiner

Window **is** (2012-01-03 to 2019-12-31), 40 alphas (every registered alpha except the momentum near-copies): abn_trades, accruals, asset_growth, bab, cash_prof, clv_5d, div_month, droa, ea_return, ebit_ev, gross_prof, ivol, max5, mom_id_12m, mom_ind_12_1, mom_ind_1m, net_issuance, pca_s, pca_s_fast, pca_s_id, pca_s_vwap, rev_1d, rev_21d, rev_5d, rev_close_vwap, rev_id_21d, rev_id_5d, rev_ind_hedged_21d, rev_on_5d, rev_resid_5d, rev_volume_5d, rev_vwap_5d, roe, seasonality, strev_turnover, sue, sue_rev, tug_12m, tug_21d, value_composite. Method in `veyra/research/combine.py`.

Forecast: daily cross-sectional ridge regressions of the next `horizon` sessions' industry-relative return on all alpha z-scores, EWMA of the coefficients (half-life 252 sessions), walk-forward. Book: each close maximises forecast minus risk minus kappa x the cost model (half-spread + square-root impact at $100M) of trading from the drifted book, industry and beta/vol/size neutral by penalty, mean gross 1. Net Sharpe is under the cost model (the 5 bps column re-prices the same trades at 5 bps per side), both with 50 bps a year borrow.

Trials in this window, all counted: **1335**.

## Optimiser, every configuration

| horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover | holding days | gross | names | cost/yr | DSR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5 | 3.09 | **1.63** | 1.26 | -0.13 | 21.6% | 9 | 0.97 | 985 | 2.1% | 0.00 |
| 1 | 1 | 1.63 | **1.20** | 0.99 | 0.42 | 6.2% | 32 | 0.99 | 965 | 0.4% | 0.00 |
| 5 | 0.2 | 2.05 | **1.09** | 0.88 | 0.33 | 15.0% | 13 | 0.99 | 986 | 1.5% | 0.00 |
| 20 | 0.1 | 1.45 | **0.81** | 0.69 | 0.50 | 9.6% | 21 | 1.00 | 987 | 1.0% | 0.00 |
| 20 | 0.2 | 1.17 | **0.80** | 0.71 | 0.60 | 5.1% | 39 | 1.00 | 983 | 0.5% | 0.00 |
| 5 | 0.5 | 1.08 | **0.76** | 0.66 | 0.44 | 4.0% | 48 | 0.97 | 970 | 0.3% | 0.00 |
| 20 | 0.5 | 0.89 | **0.69** | 0.64 | 0.57 | 1.6% | 125 | 0.98 | 936 | 0.1% | 0.00 |
| 5 | 1 | 0.79 | **0.60** | 0.56 | 0.44 | 1.1% | 179 | 0.98 | 851 | 0.1% | 0.00 |
| 20 | 0.05 | 1.62 | **0.59** | 0.48 | 0.18 | 15.4% | 13 | 1.00 | 988 | 1.7% | 0.00 |
| 5 | 0.1 | 2.57 | **0.57** | 0.46 | -0.60 | 28.5% | 7 | 1.00 | 988 | 3.4% | 0.00 |
| 20 | 1 | 0.71 | **0.54** | 0.52 | 0.46 | 0.5% | 360 | 0.97 | 708 | 0.0% | 0.00 |
| 1 | 0.2 | 4.36 | **-0.20** | 0.04 | -3.55 | 55.5% | 4 | 0.99 | 987 | 7.4% | 0.00 |
| 5 | 0.05 | 2.91 | **-0.29** | -0.12 | -1.81 | 41.9% | 5 | 1.00 | 988 | 5.6% | 0.00 |
| 1 | 0.1 | 4.71 | **-2.23** | -1.11 | -6.45 | 76.8% | 3 | 1.00 | 987 | 11.6% | 0.00 |
| 1 | 0.05 | 4.82 | **-3.72** | -1.91 | -8.46 | 89.7% | 2 | 1.00 | 987 | 14.4% | 0.00 |

## Baselines (no cost awareness)

`combiner_ridge_h*`: the same forecast through the library pipeline (ranked, neutralised, best EWMA smoothing, gross 1). `combo_*_ew_all`: equal-weight average of the same alphas' scores.

| baseline | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |
|---|---|---|---|---|---|---|
| combiner_ridge_h1 | 5 | 19.6% | 1.84 | 0.54 | 0.10 | -0.36 |
| combiner_ridge_h5 | 2 | 18.9% | 1.73 | 0.56 | 0.15 | -0.16 |
| combiner_ridge_h20 | 5 | 6.3% | 0.96 | 0.53 | 0.45 | 0.40 |
| combo_40_ew_all | 5 | 13.5% | 1.41 | 0.44 | 0.19 | 0.25 |

## Best configuration: combiner_opt_h1_k0.5

Annual gross return 5.0%, cost 2.1%, borrow 0.2%, volatility 1.6%, max drawdown -1.8%. Mean absolute net exposure: industries summed 0.005, beta 0.002, size 0.001 (z-score x capital).

| year | SR gross | SR net (model) |
|---|---|---|
| 2012 | 3.08 | 1.18 |
| 2013 | 4.80 | 2.94 |
| 2014 | 2.49 | 0.79 |
| 2015 | 2.93 | 1.84 |
| 2016 | 3.29 | 1.52 |
| 2017 | 3.62 | 2.00 |
| 2018 | 2.75 | 1.86 |
| 2019 | 2.45 | 1.15 |

## Learned alpha weights (horizon 1)

Mean over the window of the coefficient used each day: forecast daily return in bps per unit of z-score, and the share of days it was positive.

| alpha | bps per z | positive days |
|---|---|---|
| rev_close_vwap | 2.02 | 100% |
| rev_vwap_5d | -1.28 | 0% |
| seasonality | 0.66 | 100% |
| rev_5d | 0.62 | 96% |
| mom_id_12m | 0.61 | 89% |
| cash_prof | 0.47 | 89% |
| sue_rev | 0.45 | 100% |
| rev_ind_hedged_21d | 0.42 | 95% |
| ea_return | 0.41 | 100% |
| ivol | 0.37 | 93% |
| rev_volume_5d | 0.36 | 89% |
| rev_on_5d | 0.35 | 83% |
| value_composite | 0.34 | 78% |
| rev_id_5d | 0.33 | 84% |
| asset_growth | 0.31 | 78% |
| pca_s | 0.28 | 97% |
| clv_5d | 0.26 | 69% |
| rev_id_21d | 0.22 | 53% |
| accruals | 0.22 | 95% |
| pca_s_vwap | -0.20 | 21% |
| mom_ind_1m | -0.20 | 5% |
| rev_21d | 0.17 | 55% |
| tug_21d | 0.14 | 77% |
| rev_1d | -0.11 | 40% |
| roe | 0.10 | 69% |
| sue | 0.10 | 68% |
| rev_resid_5d | 0.09 | 61% |
| strev_turnover | 0.09 | 58% |
| pca_s_id | -0.07 | 34% |
| ebit_ev | 0.06 | 57% |
| droa | 0.06 | 68% |
| pca_s_fast | -0.06 | 42% |
| tug_12m | -0.04 | 41% |
| max5 | 0.04 | 55% |
| abn_trades | -0.03 | 48% |
| bab | -0.03 | 46% |
| div_month | -0.03 | 35% |
| gross_prof | -0.02 | 53% |
| net_issuance | 0.01 | 58% |
| mom_ind_12_1 | 0.01 | 59% |
