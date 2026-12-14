# dx_insider_silence__h60_z

Routine sellers (same calendar month in each of the 3 previous years) who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due; summed over the last h sessions [h=60, z].

Family D, catalogue idea IN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0056 |
| IC information ratio, annualised | -1.27 |
| IC t-stat (Newey-West, 10 lags) | -3.93 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, best half-life | 0.92 |
| **Sharpe, net of 5 bps/side** | **0.52** |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 2.43% / -0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.02 | -0.01 | 0.04 | 0.06 | -0.01 | 0.05 | 0.11 | -0.06 | -0.07 | -0.18 | -0.00 | -0.19 | 0.07 | 0.07 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.83 | 0.51% | 0.70% | 5.5% |
| 2 | 0.45 | 0.90 | 0.77% | 0.54% | 4.3% |
| 5 | 0.52 | 0.92 | 0.89% | 0.45% | 3.5% |
| 10 | 0.51 | 0.90 | 0.87% | 0.39% | 3.1% |
| 20 | 0.43 | 0.80 | 0.70% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.56 | -0.57 | -0.59 | -0.57 | -0.54 | -0.54 | -0.53 | -0.52 | -0.52 | -0.53 | -0.51 | -0.50 | -0.52 | -0.54 | -0.49 | -0.48 | -0.50 | -0.48 | -0.48 | -0.50 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.24 | 0.47 | 0.14 |
| 2013 | -0.81 | 0.04 | -0.33 |
| 2014 | -0.50 | 2.91 | 2.41 |
| 2015 | -0.96 | 2.03 | 1.57 |
| 2016 | -0.12 | 0.80 | 0.39 |
| 2017 | -0.28 | 1.39 | 0.94 |
| 2018 | -0.71 | 1.47 | 1.08 |
| 2019 | -0.86 | -0.96 | -1.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.65 | -0.47 |
