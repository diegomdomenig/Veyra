# Composite strategy: `strategy_dx_net_ew_x1530vwap_h5`

Books (70 composites of 70 alphas, half-life 5, 100% of gross) from `veyra.research.composites`, each forecast like the equal-weight method and smoothed on its own, then added into one book that trades the net. 15:30 signal, vwap fill, horizon 1. Net under the cost model with 50 bps a year borrow; lag1 also under the cost model.

| | in-sample 2012-2019 | **pseudo-holdout 2020-2021** | **holdout 2022-2026** |
|---|---|---|---|
| SR gross | 2.54 | 1.52 | 0.74 |
| **SR net (model)** | 1.90 | 1.13 | 0.34 |
| SR net (5 bps) | 2.00 | 1.26 | 0.40 |
| SR lag1 | 1.80 | 1.06 | 0.26 |
| turnover | 7.5% | 7.9% | 7.8% |
| cost / yr | 1.4% | 1.9% | 1.4% |
| max drawdown (net) | -2.2% | -4.3% | -5.8% |

## By year

| year | SR gross | SR net (model) | net return |
|---|---|---|---|
| 2012 | 3.77 | 2.67 | 4.1% |
| 2013 | 3.99 | 3.12 | 5.0% |
| 2014 | 3.42 | 2.69 | 4.9% |
| 2015 | 3.08 | 2.56 | 6.9% |
| 2016 | 1.38 | 0.62 | 1.3% |
| 2017 | 2.43 | 1.80 | 3.5% |
| 2018 | 2.51 | 2.05 | 5.4% |
| 2019 | 1.28 | 0.78 | 2.1% |
| 2020 | 2.42 | 2.00 | 10.8% |
| 2021 | 0.35 | -0.03 | -0.1% |
| 2022 | 0.70 | 0.10 | 0.3% |
| 2023 | -0.20 | -0.79 | -1.9% |
| 2024 | 1.01 | 0.49 | 1.2% |
| 2025 | 1.23 | 0.88 | 3.2% |
| 2026 | 0.84 | 0.60 | 3.1% |
