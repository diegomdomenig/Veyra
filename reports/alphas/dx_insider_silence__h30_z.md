# dx_insider_silence__h30_z

Routine sellers (same calendar month in each of the 3 previous years) who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due; summed over the last h sessions [h=30, z].

Family D, catalogue idea IN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -3.53 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0045 / -1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.84 |
| **Sharpe, net of 5 bps/side** | **0.46** |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 2.35% / -0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.01 | 0.00 | 0.04 | 0.07 | -0.01 | 0.05 | 0.09 | -0.04 | -0.08 | -0.19 | -0.02 | -0.21 | 0.07 | 0.08 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.50 | -0.06% | 1.00% | 7.9% |
| 2 | 0.03 | 0.52 | 0.08% | 0.86% | 6.8% |
| 5 | 0.18 | 0.63 | 0.38% | 0.72% | 5.7% |
| 10 | 0.36 | 0.77 | 0.72% | 0.57% | 4.5% |
| 20 | 0.46 | 0.84 | 0.86% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.62 | -0.57 | -0.54 | -0.57 | -0.58 | -0.55 | -0.51 | -0.52 | -0.53 | -0.47 | -0.46 | -0.49 | -0.47 | -0.41 | -0.39 | -0.41 | -0.39 | -0.39 | -0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.17 | 0.44 | 0.14 |
| 2013 | -0.70 | -0.40 | -0.74 |
| 2014 | -0.99 | 2.99 | 2.52 |
| 2015 | -0.40 | 1.93 | 1.51 |
| 2016 | -0.27 | 0.66 | 0.28 |
| 2017 | 0.10 | 1.06 | 0.65 |
| 2018 | -0.88 | 1.82 | 1.45 |
| 2019 | -1.37 | -0.94 | -1.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.59 | -0.62 |
