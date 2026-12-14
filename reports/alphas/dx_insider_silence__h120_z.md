# dx_insider_silence__h120_z

Routine sellers (same calendar month in each of the 3 previous years) who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due; summed over the last h sessions [h=120, z].

Family D, catalogue idea IN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -1.44 |
| IC t-stat (Newey-West, 10 lags) | -4.35 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, best half-life | 0.59 |
| **Sharpe, net of 5 bps/side** | **0.21** |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 1.76% / -0.87% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.06 | 0.02 | 0.00 | 0.04 | 0.08 | -0.01 | 0.06 | 0.12 | -0.07 | -0.09 | -0.22 | -0.04 | -0.22 | 0.07 | 0.10 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.60 | 0.22% | 0.46% | 3.6% |
| 2 | 0.20 | 0.61 | 0.30% | 0.38% | 3.0% |
| 5 | 0.21 | 0.59 | 0.32% | 0.33% | 2.6% |
| 10 | 0.17 | 0.54 | 0.26% | 0.30% | 2.4% |
| 20 | 0.10 | 0.45 | 0.15% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.54 | -0.54 | -0.54 | -0.53 | -0.52 | -0.51 | -0.49 | -0.50 | -0.49 | -0.48 | -0.47 | -0.47 | -0.48 | -0.46 | -0.47 | -0.45 | -0.44 | -0.46 | -0.46 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.36 | -0.48 | -0.83 |
| 2013 | -0.91 | -0.72 | -1.07 |
| 2014 | -0.39 | 2.70 | 2.26 |
| 2015 | -1.05 | 2.11 | 1.69 |
| 2016 | -0.23 | -0.12 | -0.49 |
| 2017 | -0.16 | 1.19 | 0.77 |
| 2018 | -0.43 | 2.00 | 1.63 |
| 2019 | -0.79 | -1.13 | -1.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.70 | -0.38 |
