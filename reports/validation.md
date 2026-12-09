# Clean layer validation against Massive

Generated 2026-12-09 16:46. Sample: 40 liquid single-ticker common stocks (10 fixed large caps + a seeded random draw from the 1,500 most liquid).

## Splits: our split-adjusted close vs API `adjusted=true`

**38 of 40** securities agree on every day (no step in the price ratio). A step marks a split one side applies and the other does not; steps where we inferred a split Massive lacks are expected.

| ticker | n_days | median_abs_dev | share_days_off_1pct | n_steps | step_dates | our_inferred_splits |
|---|---|---|---|---|---|---|
| BF.B | 5,770 | 0.9163 | 0.6177 | 3 | 2012-08-13, 2016-08-19, 2018-03-01 | 0 |
| WDC | 5,770 | 0.2757 | 0.9218 | 1 | 2025-02-24 | 0 |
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
| SNPS | 5,770 | 0 | 0 | 0 |  | 0 |
| OA | 837 | 0 | 0 | 0 |  | 0 |
| USFD | 2,649 | 0 | 0 | 0 |  | 0 |
| DRH | 5,418 | 0 | 0 | 0 |  | 0 |
| NEWR | 2,241 | 0 | 0 | 0 |  | 0 |
| FL | 5,454 | 0 | 0 | 0 |  | 0 |
| NUS | 5,770 | 0 | 0 | 0 |  | 0 |
| VRTX | 5,768 | 0 | 0 | 0 |  | 0 |
| ZTS | 3,484 | 0 | 0 | 0 |  | 0 |
| KEY | 5,770 | 0 | 0 | 0 |  | 0 |
| QLYS | 3,568 | 0 | 0 | 0 |  | 0 |
| JBL | 5,770 | 0 | 0 | 0 |  | 0 |
| COF | 5,770 | 0 | 0 | 0 |  | 0 |
| ECL | 5,770 | 0 | 0 | 0 |  | 0 |
| SPLK | 2,996 | 0 | 0 | 0 |  | 0 |
| MU | 5,770 | 0 | 0 | 0 |  | 0 |
| SAIC | 3,318 | 0 | 0 | 0 |  | 0 |
| CHNG | 823 | 0 | 0 | 0 |  | 0 |
| RKT | 1,593 | 0 | 0 | 0 |  | 0 |
| AXSM | 2,778 | 0 | 0 | 0 |  | 0 |
| SHAK | 2,982 | 0 | 0 | 0 |  | 0 |
| ARRY | 3,919 | 0 | 0 | 0 |  | 0 |
| COST | 5,770 | 0 | 0 | 0 |  | 0 |
| QCOM | 5,770 | 0 | 0 | 0 |  | 0 |
| D | 5,770 | 0 | 0 | 0 |  | 0 |
| AVLR | 1,094 | 0 | 0 | 0 |  | 0 |
| IOT | 1,250 | 0 | 0 | 0 |  | 0 |

## Dividends: our cumulative factor vs Massive `historical_adjustment_factor`

Median deviation across securities: 3.50e-07 (log). Max deviations come from individual records (e.g. special dividends).

| ticker | n_dividends | median_abs_dev | max_abs_dev |
|---|---|---|---|
| FL | 108 | 0.01761 | 0.2228 |
| BF.B | 123 | 5.637e-07 | 0.1457 |
| MSFT | 91 | 3.607e-07 | 0.1058 |
| DRH | 71 | 0.0001256 | 0.02219 |
| COST | 97 | 4.198e-07 | 1.874e-06 |
| NVDA | 57 | 2.302e-07 | 1.353e-06 |
| QCOM | 92 | 3.629e-07 | 1.306e-06 |
| D | 92 | 4.583e-07 | 1.19e-06 |
| WDC | 38 | 2.988e-07 | 1.173e-06 |
| JPM | 92 | 3.476e-07 | 1.001e-06 |
| XOM | 92 | 3.808e-07 | 9.887e-07 |
| NUS | 92 | 3.364e-07 | 9.24e-07 |
| KEY | 92 | 4.089e-07 | 9.154e-07 |
| KO | 92 | 3.72e-07 | 8.027e-07 |
| GE | 91 | 2.844e-07 | 7.769e-07 |
| WMT | 91 | 3.314e-07 | 7.378e-07 |
| COF | 91 | 3.644e-07 | 6.703e-07 |
| ECL | 91 | 2.815e-07 | 6.184e-07 |
| SAIC | 53 | 2.678e-07 | 6e-07 |
| JBL | 83 | 2.468e-07 | 5.645e-07 |
| ZTS | 55 | 2.22e-07 | 5.558e-07 |
| RKT | 3 | 2.908e-07 | 5.492e-07 |
| AAPL | 58 | 2.552e-07 | 5.257e-07 |
| MU | 21 | 3.498e-07 | 4.908e-07 |
| OA | 13 | 3.522e-07 | 4.621e-07 |
