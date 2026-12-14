# dx_quiet_range_run

Minus log of the mean 09:30-15:30 range over the last K sessions over its 63-session mean before (runs of compressed range) [K=4, rank].

Family D, catalogue idea M13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 3.63 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, best half-life | -0.13 |
| **Sharpe, net of 5 bps/side** | **-0.93** |
| Sharpe, net, traded one session later | -0.99 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -2.04% |
| daily turnover | 11.9% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year | -0.29% / 0.09% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.40 | -0.42 | -0.01 | 0.07 | 0.07 | 0.06 | 0.31 | 0.19 | 0.16 | -0.19 | -0.12 | -0.19 | -0.20 | -0.16 | 0.13 | 0.38 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.71 | 0.61 | -6.12% | 6.87% | 54.5% |
| 2 | -2.51 | -0.14 | -4.38% | 3.88% | 30.8% |
| 5 | -1.77 | -0.22 | -3.32% | 2.66% | 21.1% |
| 10 | -1.28 | -0.18 | -2.57% | 1.96% | 15.6% |
| 20 | -0.93 | -0.13 | -2.04% | 1.51% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.10 | 0.01 | 0.00 | -0.04 | -0.14 | -0.04 | 0.08 | 0.15 | 0.23 | 0.22 | 0.08 | 0.09 | 0.09 | 0.10 | 0.08 | 0.13 | 0.09 | 0.01 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.87 | -0.61 | -1.62 |
| 2013 | 0.44 | 0.32 | -0.78 |
| 2014 | 0.88 | 1.53 | 0.98 |
| 2015 | 1.01 | 0.37 | -0.36 |
| 2016 | -0.18 | -1.45 | -2.13 |
| 2017 | 0.88 | -0.32 | -1.34 |
| 2018 | 0.40 | 0.27 | -0.81 |
| 2019 | -0.98 | -1.65 | -2.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.37 | 0.36 |
