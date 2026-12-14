# dx_quiet_range_run__k8_z

Minus log of the mean 09:30-15:30 range over the last K sessions over its 63-session mean before (runs of compressed range) [K=8, z].

Family D, catalogue idea M13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.21 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-0.76** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.73% |
| daily turnover | 9.0% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year | -0.42% / 0.16% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.40 | -0.41 | 0.03 | 0.05 | 0.06 | 0.08 | 0.30 | 0.17 | 0.15 | -0.23 | -0.12 | -0.19 | -0.22 | -0.18 | 0.14 | 0.39 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.51 | 0.08 | -4.79% | 4.68% | 37.2% |
| 2 | -1.78 | -0.28 | -3.40% | 2.62% | 20.8% |
| 5 | -1.31 | -0.23 | -2.58% | 1.88% | 14.9% |
| 10 | -0.99 | -0.19 | -2.07% | 1.43% | 11.3% |
| 20 | -0.76 | -0.15 | -1.73% | 1.13% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.05 | 0.05 | 0.09 | 0.08 | 0.11 | 0.16 | 0.14 | 0.19 | 0.21 | 0.21 | 0.13 | 0.15 | 0.10 | 0.06 | 0.09 | 0.08 | 0.08 | 0.06 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | -0.64 | -1.39 |
| 2013 | 0.54 | 0.00 | -0.83 |
| 2014 | 0.82 | 1.61 | 1.19 |
| 2015 | 0.82 | 0.11 | -0.45 |
| 2016 | -0.27 | -1.34 | -1.85 |
| 2017 | 0.44 | -0.38 | -1.13 |
| 2018 | 0.05 | 0.17 | -0.65 |
| 2019 | -0.90 | -1.36 | -1.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.25 | 0.19 |
