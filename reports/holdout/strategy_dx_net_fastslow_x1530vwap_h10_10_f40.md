# Composite strategy: `strategy_dx_net_fastslow_x1530vwap_h10_10_f40`

Books (12 composites of 22 alphas, half-life 10, 40% of gross; 31 composites of 48 alphas, half-life 10, 60% of gross) from `veyra.research.composites`, each forecast like the equal-weight method and smoothed on its own, then added into one book that trades the net. 15:30 signal, vwap fill, horizon 1. Net under the cost model with 50 bps a year borrow; lag1 also under the cost model.

| | in-sample 2012-2019 | **pseudo-holdout 2020-2021** | **holdout 2022-2026** |
|---|---|---|---|
| SR gross | 2.99 | 1.56 | 0.75 |
| **SR net (model)** | 2.38 | 1.17 | 0.34 |
| SR net (5 bps) | 2.45 | 1.29 | 0.39 |
| SR lag1 | 2.24 | 1.04 | 0.26 |
| turnover | 4.6% | 4.7% | 4.7% |
| cost / yr | 0.9% | 1.1% | 0.9% |
| max drawdown (net) | -1.2% | -3.2% | -4.2% |

## By year

| year | SR gross | SR net (model) | net return |
|---|---|---|---|
| 2012 | 4.11 | 3.18 | 3.4% |
| 2013 | 3.66 | 2.86 | 3.0% |
| 2014 | 4.54 | 3.85 | 4.3% |
| 2015 | 3.92 | 3.37 | 5.4% |
| 2016 | 2.38 | 1.61 | 2.0% |
| 2017 | 2.35 | 1.75 | 2.2% |
| 2018 | 2.84 | 2.43 | 4.5% |
| 2019 | 1.57 | 1.08 | 1.9% |
| 2020 | 2.72 | 2.31 | 7.6% |
| 2021 | -0.02 | -0.40 | -0.9% |
| 2022 | 0.74 | 0.24 | 0.5% |
| 2023 | -0.07 | -0.66 | -1.0% |
| 2024 | 0.58 | 0.07 | 0.1% |
| 2025 | 1.21 | 0.85 | 1.9% |
| 2026 | 1.00 | 0.73 | 2.1% |
