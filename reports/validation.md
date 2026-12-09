# Clean layer validation against Massive

Generated 2026-12-09 15:21. Sample: 40 liquid single-ticker common stocks (10 fixed large caps + a seeded random draw from the 1,500 most liquid).

## Splits: our split-adjusted close vs API `adjusted=true`

**38 of 40** securities agree on every day (no step in the price ratio). A step marks a split one side applies and the other does not; steps where we inferred a split Massive lacks are expected.

| ticker | n_days | median_abs_dev | share_days_off_1pct | n_steps | step_dates | our_inferred_splits |
|---|---|---|---|---|---|---|
| SIRI | 5,770 | 0 | 0.0001733 | 2 | 2007-06-13, 2007-06-14 | 0 |
| VSH | 5,770 | 0 | 0.2839 | 1 | 2010-07-07 | 0 |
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
| APL | 2,808 | 0 | 0 | 0 |  | 0 |
| CVD | 2,801 | 0 | 0 | 0 |  | 0 |
| CLSK | 1,727 | 0 | 0 | 0 |  | 0 |
| CHDN | 5,770 | 1.11e-16 | 0 | 0 |  | 0 |
| FFIV | 5,770 | 0 | 0 | 0 |  | 0 |
| UPL | 3,103 | 0 | 0 | 0 |  | 0 |
| SNAP | 2,457 | 0 | 0 | 0 |  | 0 |
| BX | 4,897 | 0 | 0 | 0 |  | 0 |
| HPE | 2,791 | 0 | 0 | 0 |  | 0 |
| FNSR | 3,938 | 0 | 0 | 0 |  | 0 |
| ZTS | 3,484 | 0 | 0 | 0 |  | 0 |
| AN | 5,770 | 0 | 0 | 0 |  | 0 |
| CB | 5,770 | 0 | 0 | 0 |  | 0 |
| ENPH | 3,694 | 0 | 0 | 0 |  | 0 |
| TSCO | 5,770 | 0 | 0 | 0 |  | 0 |
| MU | 5,770 | 0 | 0 | 0 |  | 0 |
| IPHI | 2,626 | 0 | 0 | 0 |  | 0 |
| ICPT | 3,000 | 0 | 0 | 0 |  | 0 |
| VAR | 4,350 | 0 | 0 | 0 |  | 0 |
| HIW | 5,770 | 0 | 0 | 0 |  | 0 |
| MWV | 2,894 | 0 | 0 | 0 |  | 0 |
| UPWK | 2,056 | 0 | 0 | 0 |  | 0 |
| COST | 5,770 | 0 | 0 | 0 |  | 0 |
| QCOM | 5,770 | 0 | 0 | 0 |  | 0 |
| EMR | 5,770 | 0 | 0 | 0 |  | 0 |
| LITE | 2,854 | 0 | 0 | 0 |  | 0 |

## Dividends: our cumulative factor vs Massive `historical_adjustment_factor`

Median deviation across securities: 3.23e-07 (log). Max deviations come from individual records (e.g. special dividends).

| ticker | n_dividends | median_abs_dev | max_abs_dev |
|---|---|---|---|
| MSFT | 91 | 3.607e-07 | 0.1058 |
| MWV | 47 | 0.0002102 | 0.02911 |
| HPE | 44 | 0.00361 | 0.00361 |
| SIRI | 43 | 0.0001218 | 0.003328 |
| COST | 97 | 4.198e-07 | 1.874e-06 |
| HIW | 93 | 4.351e-07 | 1.6e-06 |
| NVDA | 57 | 2.302e-07 | 1.353e-06 |
| QCOM | 92 | 3.629e-07 | 1.306e-06 |
| JPM | 92 | 3.476e-07 | 1.001e-06 |
| XOM | 92 | 3.808e-07 | 9.887e-07 |
| CB | 101 | 3.104e-07 | 8.549e-07 |
| EMR | 92 | 2.823e-07 | 8.398e-07 |
| KO | 92 | 3.72e-07 | 8.027e-07 |
| TSCO | 68 | 2.435e-07 | 7.866e-07 |
| GE | 91 | 2.844e-07 | 7.769e-07 |
| WMT | 91 | 3.314e-07 | 7.378e-07 |
| SYF | 42 | 3.111e-07 | 6.115e-07 |
| VSH | 52 | 2.731e-07 | 6.051e-07 |
| BX | 29 | 2.203e-07 | 5.922e-07 |
| APL | 20 | 3.14e-07 | 5.884e-07 |
| ZTS | 55 | 2.22e-07 | 5.558e-07 |
| CHDN | 23 | 2.484e-07 | 5.337e-07 |
| AAPL | 58 | 2.552e-07 | 5.257e-07 |
| MU | 21 | 3.498e-07 | 4.908e-07 |
