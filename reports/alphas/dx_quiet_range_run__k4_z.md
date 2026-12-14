# dx_quiet_range_run__k4_z

Minus log of the mean 09:30-15:30 range over the last K sessions over its 63-session mean before (runs of compressed range) [K=4, z].

Family D, catalogue idea M13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 3.87 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, best half-life | -0.25 |
| **Sharpe, net of 5 bps/side** | **-0.98** |
| Sharpe, net, traded one session later | -1.03 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -2.26% |
| daily turnover | 11.5% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year | -0.51% / 0.05% |
| beta to the equal-weighted market | -0.07 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.44 | -0.44 | -0.01 | 0.07 | 0.07 | 0.06 | 0.29 | 0.20 | 0.15 | -0.20 | -0.11 | -0.20 | -0.19 | -0.17 | 0.13 | 0.40 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.49 | 0.48 | -6.47% | 7.11% | 56.4% |
| 2 | -2.36 | -0.19 | -4.50% | 3.88% | 30.8% |
| 5 | -1.70 | -0.28 | -3.39% | 2.58% | 20.5% |
| 10 | -1.27 | -0.27 | -2.70% | 1.88% | 14.9% |
| 20 | -0.98 | -0.25 | -2.26% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.12 | 0.04 | 0.00 | -0.04 | -0.13 | -0.02 | 0.08 | 0.16 | 0.25 | 0.23 | 0.10 | 0.10 | 0.08 | 0.10 | 0.09 | 0.14 | 0.08 | 0.00 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.90 | -0.73 | -1.64 |
| 2013 | 0.48 | -0.10 | -1.10 |
| 2014 | 0.89 | 1.42 | 0.90 |
| 2015 | 0.99 | 0.42 | -0.24 |
| 2016 | -0.19 | -1.37 | -1.99 |
| 2017 | 0.92 | -0.41 | -1.34 |
| 2018 | 0.40 | 0.06 | -0.93 |
| 2019 | -0.92 | -1.85 | -2.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.41 | 0.40 |
