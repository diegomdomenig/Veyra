# Pseudo-holdout: `strategy_dx_net_ew_x1530vwap_pipeline_h1`

ew forecast of 70 alphas (`dx_net`, frozen in `strategies.DX_NET`), horizon 1, library pipeline, half-life 5; 15:30 signal, vwap fill. Forecast walk-forward from 2011; nothing chosen on 2020-2021. Net under the cost model with 50 bps a year borrow; lag1 costs: 5 bps.

| | in-sample 2012-2019 | **pseudo-holdout 2020-2021** |
|---|---|---|
| SR gross | 2.54 | **1.53** |
| **SR net (model)** | 1.90 | **1.14** |
| SR net (5 bps) | 2.00 | **1.26** |
| SR lag1 | 1.90 | **1.20** |
| turnover | 7.5% | 7.9% |
| cost / yr | 1.2% | 1.6% |
| max drawdown (net) | -2.2% | -4.4% |

## By year

| period | SR gross | SR net (model) | net return |
|---|---|---|---|
| 2012 | 3.77 | 2.67 | 4.1% |
| 2013 | 3.99 | 3.12 | 5.0% |
| 2014 | 3.42 | 2.69 | 4.9% |
| 2015 | 3.08 | 2.56 | 6.9% |
| 2016 | 1.38 | 0.62 | 1.3% |
| 2017 | 2.43 | 1.80 | 3.5% |
| 2018 | 2.51 | 2.05 | 5.4% |
| 2019 | 1.28 | 0.78 | 2.1% |
| 2020 | 2.42 | 2.01 | 10.8% |
| 2021 | 0.36 | -0.02 | -0.1% |

## Pseudo-holdout by quarter

| period | SR gross | SR net (model) | net return |
|---|---|---|---|
| 2020-01 | 4.58 | 4.24 | 5.7% |
| 2020-04 | 3.60 | 2.94 | 3.9% |
| 2020-07 | 0.30 | -0.08 | -0.1% |
| 2020-10 | 1.18 | 0.90 | 1.3% |
| 2021-01 | -1.02 | -1.26 | -2.1% |
| 2021-04 | 0.86 | 0.32 | 0.2% |
| 2021-07 | 0.03 | -0.67 | -0.3% |
| 2021-10 | 3.69 | 3.15 | 2.1% |
