# dx_quiet_range_run__k2_z

Minus log of the mean 09:30-15:30 range over the last K sessions over its 63-session mean before (runs of compressed range) [K=2, z].

Family D, catalogue idea M13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 4.97 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, best half-life | -0.22 |
| **Sharpe, net of 5 bps/side** | **-1.09** |
| Sharpe, net, traded one session later | -1.23 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -2.59% |
| daily turnover | 14.5% |
| cost-model cost a year | 2.47% |
| long leg / short leg excess return a year | -0.49% / 0.11% |
| beta to the equal-weighted market | -0.08 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.48 | -0.47 | -0.04 | 0.09 | 0.07 | 0.05 | 0.28 | 0.22 | 0.15 | -0.17 | -0.11 | -0.19 | -0.18 | -0.16 | 0.12 | 0.42 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.95 | 0.94 | -9.29% | 10.82% | 85.8% |
| 2 | -2.93 | 0.01 | -5.68% | 5.45% | 43.3% |
| 5 | -1.99 | -0.19 | -4.09% | 3.44% | 27.3% |
| 10 | -1.45 | -0.22 | -3.17% | 2.44% | 19.3% |
| 20 | -1.09 | -0.22 | -2.59% | 1.83% | 14.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.10 | 0.04 | 0.04 | -0.00 | -0.04 | -0.05 | -0.14 | 0.05 | 0.24 | 0.14 | 0.13 | 0.14 | 0.02 | 0.01 | 0.06 | 0.14 | 0.07 | 0.07 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.03 | -0.66 | -1.75 |
| 2013 | 0.67 | 0.14 | -1.05 |
| 2014 | 1.11 | 1.48 | 0.85 |
| 2015 | 0.79 | 0.53 | -0.26 |
| 2016 | -0.01 | -1.47 | -2.20 |
| 2017 | 0.84 | -0.33 | -1.45 |
| 2018 | 0.38 | 0.13 | -1.06 |
| 2019 | -0.56 | -2.02 | -2.87 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.60 | 0.65 |
