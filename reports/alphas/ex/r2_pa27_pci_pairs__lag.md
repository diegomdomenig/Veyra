# r2_pa27_pci_pairs__lag

PA27 served by the previous rebuild's pairs and parameters (the filter runs on; every M^ at least 21 sessions out of sample).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 12% / 10% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.04 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.80 |
| residual Sharpe after momentum and reversal | 1.05 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.78 |
| rank IC x 100 | -0.13 | -0.17 |
| IC t-stat | -1.04 | -1.24 |
| P&L t-stat, gross, unsmoothed | 2.25 | 2.28 |
| Sharpe, gross, best-net half-life | 0.17 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.74 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **1.05** | -0.29 | 0.25 | 0.58 |
| unsmoothed (h0) | 0.80 | 1.05 | -0.29 | 0.25 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.17 | -0.15 | -0.02 | 0.04 | 0.05 | -0.81 | -0.02 | -0.34 | -0.24 | 0.32 | 0.34 | 0.23 | 0.26 | -0.27 | 0.74 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.80 | -1.66% | 3.13% | 24.8% |
| 2 | -0.29 | 0.53 | -0.63% | 1.53% | 12.1% |
| 5 | -0.16 | 0.45 | -0.35% | 1.10% | 8.8% |
| 10 | -0.14 | 0.34 | -0.33% | 0.86% | 6.8% |
| 20 | -0.11 | 0.25 | -0.28% | 0.64% | 5.1% |
| 40 | -0.11 | 0.17 | -0.29% | 0.50% | 4.0% |
| 60 | -0.12 | 0.13 | -0.34% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.15 | -0.18 | -0.24 | -0.22 | -0.20 | -0.23 | -0.25 | -0.26 | -0.22 | -0.22 | -0.27 | -0.28 | -0.29 | -0.27 | -0.28 | -0.30 | -0.29 | -0.33 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.08 | 0.49 | 2.08 | 0.49 | 1.13 | 0.85 |
| 2013 | 0.00 | 1.74 | -1.50 | 1.74 | -1.50 | 0.53 | 0.02 |
| 2014 | -0.09 | 0.60 | -2.50 | 0.60 | -2.50 | 0.37 | -0.17 |
| 2015 | -0.92 | -0.58 | -2.64 | -0.58 | -2.64 | -1.30 | -1.66 |
| 2016 | 0.13 | 0.98 | -1.10 | 0.98 | -1.10 | 1.10 | 0.77 |
| 2017 | 0.30 | 2.00 | -0.76 | 2.00 | -0.76 | 0.20 | -0.24 |
| 2018 | -0.43 | -0.33 | -2.98 | -0.33 | -2.98 | -1.15 | -1.60 |
| 2019 | -0.10 | 0.16 | -1.50 | 0.16 | -1.50 | 0.94 | 0.63 |
| 2020 | -0.15 | 1.34 | 0.53 | 1.34 | 0.53 | 0.11 | -0.04 |
| 2021 | -0.31 | 0.73 | -0.81 | 0.73 | -0.81 | -0.08 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.65% against 1.72%).
- Against the market: long side 1.48% a year (Sharpe 0.92), short side 0.25% (Sharpe 0.16; positive = its names lagged the market); long share 86%. Raw: long 9.36%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.96% | 1.11 | 0.28 |
| mid | 20% | 0.35% | 0.36 | 0.32 |
| high | 24% | 0.41% | 0.37 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.070% | -4.0% | 2432 |
| PVAC@2016-12-28 | PVAC | 0.063% | 3.7% | 344 |
| INSM@2004-01-02 | INSM | 0.048% | 2.8% | 1242 |
| MUR@2004-01-02 | MUR | 0.044% | 2.6% | 2269 |
| ICHR@2016-12-09 | ICHR | 0.040% | 2.3% | 984 |
| GBX@2004-01-02 | GBX | 0.039% | 2.3% | 2203 |
| FII@2004-01-02 | FHI | 0.038% | 2.2% | 2311 |
| WPXw@2011-12-12 |  | 0.036% | 2.1% | 1838 |
| HAL@2004-01-02 | HAL | -0.036% | -2.1% | 2514 |
| BLUE@2013-06-19 | BLUE | -0.032% | -1.9% | 1348 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00216 | 119.6% | 0.2587% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00196 | 130.0% | 0.2548% | 1.5% |  |
| 2020-04-01 | PVAC@2016-12-28 | PVAC | -0.00761 | -26.9% | 0.2045% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00135 | 146.0% | 0.1965% | 1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00162 | 112.2% | 0.1819% | 1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00208 | 83.0% | 0.1722% | 1.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00187 | -82.8% | 0.1551% | 0.9% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00178 | 84.2% | 0.1495% | 0.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00160 | 92.6% | -0.1483% | -0.9% |  |
| 2020-03-24 | GPS@2004-01-02 | GPS | 0.00485 | 29.5% | 0.1428% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.04 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **68,049**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
