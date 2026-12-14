# Composite strategy: `strategy_dx_net_comp_x1530vwap_h5`

Books (43 composites of 70 alphas, half-life 5, 100% of gross) from `veyra.research.composites`, each forecast like the equal-weight method and smoothed on its own, then added into one book that trades the net. 15:30 signal, vwap fill, horizon 1. Net under the cost model with 50 bps a year borrow; lag1 also under the cost model.

| | in-sample 2012-2019 | **pseudo-holdout 2020-2021** |
|---|---|---|
| SR gross | 2.88 | 1.33 |
| **SR net (model)** | 2.27 | 0.90 |
| SR net (5 bps) | 2.35 | 1.04 |
| SR lag1 | 2.16 | 0.77 |
| turnover | 5.7% | 6.2% |
| cost / yr | 1.1% | 1.5% |
| max drawdown (net) | -1.6% | -4.9% |

## By year

| year | SR gross | SR net (model) | net return |
|---|---|---|---|
| 2012 | 3.19 | 2.26 | 3.2% |
| 2013 | 3.21 | 2.43 | 3.4% |
| 2014 | 4.56 | 3.92 | 6.3% |
| 2015 | 4.31 | 3.75 | 7.6% |
| 2016 | 1.85 | 1.10 | 1.8% |
| 2017 | 2.29 | 1.71 | 2.8% |
| 2018 | 2.87 | 2.44 | 5.6% |
| 2019 | 1.47 | 0.96 | 2.1% |
| 2020 | 2.44 | 1.98 | 8.0% |
| 2021 | -0.17 | -0.58 | -1.7% |
