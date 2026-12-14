# dx_qend_window_dressing__k5_z

Window dressing: over the last 5 sessions of a quarter long quarter-to-date winners / short losers (rank x active 13F ownership share); the reverse (frozen at the quarter-end ranks) over the first 5 of the next [k=5, z].

Family D, catalogue idea F5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0073 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year | 0.25% / 0.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 16% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | 0.04 | 0.02 | 0.00 | -0.01 | -0.06 | -0.03 | -0.03 | -0.02 | 0.01 | 0.02 | 0.01 | -0.01 | 0.01 | 0.01 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.69 | -0.13% | 0.90% | 7.1% |
| 2 | -0.51 | -0.09 | -1.52% | 1.01% | 8.1% |
| 5 | -0.46 | -0.07 | -1.46% | 0.99% | 7.8% |
| 10 | -0.47 | -0.12 | -1.62% | 0.96% | 7.6% |
| 20 | -0.37 | -0.03 | -1.30% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.50 | 0.27 | -0.25 | -0.64 | -0.13 | -0.49 | -0.34 | 0.29 | 0.37 | -0.41 | 0.09 | 0.22 | -0.09 | 0.24 | 1.25 | 0.55 | 0.28 | 0.09 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.69 | 0.03 | -0.73 |
| 2013 | 1.38 | 1.10 | -0.04 |
| 2014 | 1.68 | 0.45 | -0.58 |
| 2015 | 2.80 | 1.78 | 1.15 |
| 2016 | -0.17 | 0.24 | -0.55 |
| 2017 | -1.83 | -0.53 | -1.27 |
| 2018 | 2.23 | 1.69 | 0.78 |
| 2019 | 0.48 | 0.80 | 0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.36 | 0.06 | 0.69 |
