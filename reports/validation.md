# Clean layer validation against Massive

Generated 2026-12-09 14:48. Sample: 40 liquid single-ticker common stocks (10 fixed large caps + a seeded random draw from the 1,500 most liquid).

## Splits: our split-adjusted close vs API `adjusted=true`

**39 of 40** securities agree on every day (no step in the price ratio). A step marks a split one side applies and the other does not; steps where we inferred a split Massive lacks are expected.

| ticker | n_days | median_abs_dev | share_days_off_1pct | n_steps | step_dates | our_inferred_splits |
|---|---|---|---|---|---|---|
| OAS | 2,598 | 0 | 0.0003849 | 2 | 2020-03-13, 2020-03-16 | 0 |
| TSLA | 4,137 | 2.22e-16 | 0 | 0 |  | 0 |
| AAPL | 5,770 | 1.11e-16 | 0 | 0 |  | 0 |
| AMZN | 5,770 | 0 | 0 | 0 |  | 0 |
| MSFT | 5,770 | 0 | 0 | 0 |  | 0 |
| NVDA | 5,770 | 2.22e-16 | 0 | 0 |  | 0 |
| JPM | 5,770 | 0 | 0 | 0 |  | 0 |
| XOM | 5,770 | 0 | 0 | 0 |  | 0 |
| WMT | 5,770 | 7.241e-07 | 0 | 0 |  | 0 |
| GE | 5,770 | 1.232e-06 | 0 | 0 |  | 0 |
| KO | 5,770 | 0 | 0 | 0 |  | 0 |
| CHTR | 4,084 | 0 | 0 | 0 |  | 0 |
| SYF | 3,108 | 0 | 0 | 0 |  | 0 |
| VAC | 3,782 | 0 | 0 | 0 |  | 0 |
| CSC | 3,335 | 0 | 0 | 0 |  | 0 |
| TU | 5,770 | 0 | 0 | 0 |  | 0 |
| IEX | 5,770 | 0 | 0 | 0 |  | 0 |
| GWR | 4,025 | 0 | 0 | 0 |  | 0 |
| NTRS | 5,770 | 0 | 0 | 0 |  | 0 |
| TRNO | 4,233 | 0 | 0 | 0 |  | 0 |
| SNAP | 2,457 | 0 | 0 | 0 |  | 0 |
| BX | 4,897 | 0 | 0 | 0 |  | 0 |
| HPE | 2,791 | 0 | 0 | 0 |  | 0 |
| NCNO | 1,610 | 0 | 0 | 0 |  | 0 |
| ZTS | 3,484 | 0 | 0 | 0 |  | 0 |
| CINF | 5,770 | 0 | 0 | 0 |  | 0 |
| CB | 5,770 | 0 | 0 | 0 |  | 0 |
| ENPH | 3,694 | 0 | 0 | 0 |  | 0 |
| TSCO | 5,770 | 0 | 0 | 0 |  | 0 |
| MU | 5,770 | 0 | 0 | 0 |  | 0 |
| BOOT | 3,044 | 0 | 0 | 0 |  | 0 |
| LHO | 3,756 | 0 | 0 | 0 |  | 0 |
| TLM | 2,856 | 0 | 0 | 0 |  | 0 |
| WTFC | 5,770 | 0 | 0 | 0 |  | 0 |
| CTLT | 2,614 | 0 | 0 | 0 |  | 0 |
| UPWK | 2,056 | 0 | 0 | 0 |  | 0 |
| COST | 5,770 | 0 | 0 | 0 |  | 0 |
| QCOM | 5,770 | 0 | 0 | 0 |  | 0 |
| EMR | 5,770 | 0 | 0 | 0 |  | 0 |
| HOLX | 5,599 | 0 | 0 | 0 |  | 0 |

## Dividends: our cumulative factor vs Massive `historical_adjustment_factor`

Median deviation across securities: 3.11e-07 (log). Max deviations come from individual records (e.g. special dividends).

| ticker | n_dividends | median_abs_dev | max_abs_dev |
|---|---|---|---|
| MSFT | 91 | 3.607e-07 | 0.1058 |
| TU | 6 | 2.761e-07 | 0.009041 |
| HPE | 44 | 0.00361 | 0.00361 |
| CINF | 93 | 5.93e-07 | 3.278e-06 |
| COST | 97 | 4.198e-07 | 1.874e-06 |
| NTRS | 92 | 4.424e-07 | 1.846e-06 |
| NVDA | 57 | 2.302e-07 | 1.353e-06 |
| QCOM | 92 | 3.629e-07 | 1.306e-06 |
| JPM | 92 | 3.476e-07 | 1.001e-06 |
| XOM | 92 | 3.808e-07 | 9.887e-07 |
| CB | 101 | 3.104e-07 | 8.549e-07 |
| EMR | 92 | 2.823e-07 | 8.398e-07 |
| KO | 92 | 3.72e-07 | 8.027e-07 |
| LHO | 95 | 3.532e-07 | 7.998e-07 |
| TSCO | 68 | 2.435e-07 | 7.866e-07 |
| GE | 91 | 2.844e-07 | 7.769e-07 |
| WMT | 91 | 3.314e-07 | 7.378e-07 |
| TRNO | 63 | 2.881e-07 | 6.958e-07 |
| IEX | 92 | 3.065e-07 | 6.648e-07 |
| SYF | 42 | 3.111e-07 | 6.115e-07 |
| BX | 29 | 2.203e-07 | 5.922e-07 |
| WTFC | 72 | 2.309e-07 | 5.828e-07 |
| VAC | 43 | 3.14e-07 | 5.653e-07 |
| ZTS | 55 | 2.22e-07 | 5.558e-07 |
| TLM | 16 | 1.997e-07 | 5.308e-07 |
| AAPL | 58 | 2.552e-07 | 5.257e-07 |
| MU | 21 | 3.498e-07 | 4.908e-07 |
| CSC | 3 | 2.598e-07 | 4.088e-07 |
