# Pseudo-holdout: `strategy_dx_net_ew_opt_h1_k0.1_x1530vwap`

ew forecast of 70 alphas (`dx_net`, frozen in `strategies.DX_NET`), horizon 1, cost-aware optimiser, kappa 0.1 (risk aversion 157.3, calibrated in-sample); 15:30 signal, vwap fill. Forecast walk-forward from 2011; nothing chosen on 2020-2021. Net under the cost model with 50 bps a year borrow; lag1 costs: model.

| | in-sample 2012-2019 | **pseudo-holdout 2020-2021** |
|---|---|---|
| SR gross | 2.22 | **1.13** |
| **SR net (model)** | 1.88 | **0.85** |
| SR net (5 bps) | 1.76 | **0.80** |
| SR lag1 | 1.75 | **0.85** |
| turnover | 5.2% | 6.9% |
| cost / yr | 0.4% | 0.7% |
| max drawdown (net) | -1.8% | -4.0% |

## By year

| period | SR gross | SR net (model) | net return |
|---|---|---|---|
| 2012 | 3.04 | 2.65 | 2.4% |
| 2013 | 2.85 | 2.35 | 2.7% |
| 2014 | 3.00 | 2.59 | 4.3% |
| 2015 | 2.81 | 2.43 | 5.8% |
| 2016 | 2.06 | 1.62 | 2.4% |
| 2017 | 2.15 | 1.80 | 4.5% |
| 2018 | 2.57 | 2.29 | 6.4% |
| 2019 | 0.90 | 0.62 | 1.4% |
| 2020 | 1.84 | 1.61 | 5.2% |
| 2021 | 0.45 | 0.13 | 0.4% |

## Pseudo-holdout by quarter

| period | SR gross | SR net (model) | net return |
|---|---|---|---|
| 2020-01 | 5.30 | 4.99 | 2.8% |
| 2020-04 | 2.63 | 2.41 | 0.9% |
| 2020-07 | 0.51 | 0.24 | 0.2% |
| 2020-10 | 1.29 | 1.06 | 1.3% |
| 2021-01 | -0.07 | -0.27 | -0.4% |
| 2021-04 | 0.61 | 0.06 | 0.0% |
| 2021-07 | -0.57 | -1.09 | -0.6% |
| 2021-10 | 3.01 | 2.63 | 1.4% |
