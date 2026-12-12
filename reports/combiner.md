# Cost-aware alpha combiner

Window **is** (2012-01-03 to 2019-12-31), 40 alphas (every registered alpha except the momentum near-copies): abn_trades, accruals, asset_growth, bab, cash_prof, clv_5d, div_month, droa, ea_return, ebit_ev, gross_prof, ivol, max5, mom_id_12m, mom_ind_12_1, mom_ind_1m, net_issuance, pca_s, pca_s_fast, pca_s_id, pca_s_vwap, rev_1d, rev_21d, rev_5d, rev_close_vwap, rev_id_21d, rev_id_5d, rev_ind_hedged_21d, rev_on_5d, rev_resid_5d, rev_volume_5d, rev_vwap_5d, roe, seasonality, strev_turnover, sue, sue_rev, tug_12m, tug_21d, value_composite. Method in `veyra/research/combine.py`.

Forecast: daily cross-sectional ridge regressions of the next `horizon` sessions' industry-relative return on all alpha z-scores, EWMA of the coefficients (half-life 252 sessions), walk-forward. Book: each close maximises forecast minus risk minus kappa x the cost model (half-spread + square-root impact at $100M) of trading from the drifted book, industry and beta/vol/size neutral by penalty, mean gross 1. Net Sharpe is under the cost model (the 5 bps column re-prices the same trades at 5 bps per side), both with 50 bps a year borrow.

Trials in this window, all counted: **1345**.

## Optimiser, every configuration

| horizon | kappa | SR gross | **SR net (model)** | SR net (5 bps) | SR net lag1 | turnover | holding days | gross | names | cost/yr | DSR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5 | 3.02 | **1.60** | 1.24 | -0.10 | 21.2% | 9 | 0.97 | 985 | 2.1% | 0.00 |
| 1 | 1 | 1.58 | **1.16** | 0.96 | 0.41 | 6.1% | 33 | 0.99 | 965 | 0.4% | 0.00 |
| 5 | 0.2 | 2.03 | **1.07** | 0.87 | 0.33 | 14.8% | 13 | 0.99 | 986 | 1.5% | 0.00 |
| 20 | 0.1 | 1.42 | **0.79** | 0.67 | 0.48 | 9.6% | 21 | 1.00 | 987 | 1.0% | 0.00 |
| 20 | 0.2 | 1.15 | **0.78** | 0.69 | 0.58 | 5.1% | 39 | 1.00 | 983 | 0.5% | 0.00 |
| 5 | 0.5 | 1.05 | **0.74** | 0.64 | 0.42 | 4.0% | 49 | 0.97 | 970 | 0.3% | 0.00 |
| 20 | 0.5 | 0.87 | **0.66** | 0.62 | 0.54 | 1.6% | 125 | 0.98 | 936 | 0.1% | 0.00 |
| 5 | 1 | 0.78 | **0.59** | 0.55 | 0.44 | 1.1% | 179 | 0.98 | 852 | 0.1% | 0.00 |
| 20 | 0.05 | 1.59 | **0.58** | 0.47 | 0.17 | 15.4% | 13 | 1.00 | 988 | 1.7% | 0.00 |
| 5 | 0.1 | 2.53 | **0.57** | 0.46 | -0.58 | 28.2% | 7 | 1.00 | 988 | 3.3% | 0.00 |
| 20 | 1 | 0.71 | **0.55** | 0.53 | 0.46 | 0.5% | 360 | 0.97 | 706 | 0.0% | 0.00 |
| 1 | 0.2 | 4.30 | **-0.18** | 0.05 | -3.45 | 54.8% | 4 | 0.99 | 987 | 7.3% | 0.00 |
| 5 | 0.05 | 2.87 | **-0.27** | -0.12 | -1.76 | 41.5% | 5 | 1.00 | 988 | 5.5% | 0.00 |
| 1 | 0.1 | 4.65 | **-2.19** | -1.09 | -6.32 | 76.1% | 3 | 1.00 | 987 | 11.5% | 0.00 |
| 1 | 0.05 | 4.77 | **-3.67** | -1.90 | -8.32 | 89.1% | 2 | 1.00 | 988 | 14.3% | 0.00 |

## Baselines (no cost awareness)

`combiner_ridge_h*`: the same forecast through the library pipeline (ranked, neutralised, best EWMA smoothing, gross 1). `combo_*_ew_all`: equal-weight average of the same alphas' scores.

| baseline | h | turnover | SR gross | SR net (5 bps) | SR net (model) | SR lag1 |
|---|---|---|---|---|---|---|
| combiner_ridge_h1 | 5 | 19.4% | 1.80 | 0.53 | 0.09 | -0.35 |
| combiner_ridge_h5 | 2 | 18.8% | 1.71 | 0.55 | 0.15 | -0.15 |
| combiner_ridge_h20 | 5 | 6.3% | 0.94 | 0.51 | 0.43 | 0.38 |
| combo_40_ew_all | 5 | 13.5% | 1.42 | 0.45 | 0.21 | 0.26 |

## Best configuration: combiner_opt_h1_k0.5

Annual gross return 4.9%, cost 2.1%, borrow 0.2%, volatility 1.6%, max drawdown -1.9%. Mean absolute net exposure: industries summed 0.005, beta 0.002, size 0.001 (z-score x capital).

| year | SR gross | SR net (model) |
|---|---|---|
| 2012 | 2.97 | 1.13 |
| 2013 | 4.76 | 2.96 |
| 2014 | 2.41 | 0.73 |
| 2015 | 2.88 | 1.81 |
| 2016 | 3.23 | 1.49 |
| 2017 | 3.54 | 1.97 |
| 2018 | 2.72 | 1.84 |
| 2019 | 2.40 | 1.14 |

## Learned alpha weights (horizon 1)

Mean over the window of the coefficient used each day: forecast daily return in bps per unit of z-score, and the share of days it was positive.

| alpha | bps per z | positive days |
|---|---|---|
| rev_close_vwap | 2.00 | 100% |
| rev_vwap_5d | -1.27 | 0% |
| seasonality | 0.65 | 100% |
| rev_5d | 0.62 | 96% |
| mom_id_12m | 0.62 | 89% |
| cash_prof | 0.47 | 89% |
| sue_rev | 0.45 | 100% |
| rev_ind_hedged_21d | 0.41 | 95% |
| ea_return | 0.41 | 100% |
| ivol | 0.38 | 92% |
| rev_volume_5d | 0.36 | 89% |
| rev_on_5d | 0.35 | 82% |
| value_composite | 0.34 | 78% |
| rev_id_5d | 0.33 | 84% |
| asset_growth | 0.31 | 80% |
| pca_s | 0.27 | 95% |
| clv_5d | 0.25 | 69% |
| rev_id_21d | 0.22 | 53% |
| accruals | 0.21 | 95% |
| pca_s_vwap | -0.21 | 18% |
| mom_ind_1m | -0.19 | 6% |
| rev_21d | 0.17 | 55% |
| tug_21d | 0.14 | 77% |
| roe | 0.10 | 68% |
| rev_1d | -0.10 | 41% |
| sue | 0.10 | 68% |
| strev_turnover | 0.09 | 59% |
| rev_resid_5d | 0.08 | 60% |
| pca_s_id | -0.06 | 34% |
| droa | 0.06 | 67% |
| ebit_ev | 0.06 | 56% |
| max5 | 0.03 | 55% |
| abn_trades | -0.03 | 49% |
| pca_s_fast | -0.03 | 43% |
| tug_12m | -0.03 | 42% |
| div_month | -0.03 | 35% |
| bab | -0.03 | 46% |
| gross_prof | -0.02 | 52% |
| net_issuance | 0.02 | 60% |
| mom_ind_12_1 | 0.01 | 59% |
