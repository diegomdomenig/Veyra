# dx_quiet_range_run__k8_rank

Minus log of the mean 09:30-15:30 range over the last K sessions over its 63-session mean before (runs of compressed range) [K=8, rank].

Family D, catalogue idea M13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.71** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 9.2% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year | -0.10% / 0.07% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.36 | -0.39 | 0.03 | 0.05 | 0.05 | 0.07 | 0.31 | 0.17 | 0.16 | -0.22 | -0.12 | -0.19 | -0.23 | -0.17 | 0.14 | 0.36 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.70 | 0.14 | -4.56% | 4.55% | 36.1% |
| 2 | -1.86 | -0.22 | -3.21% | 2.58% | 20.5% |
| 5 | -1.34 | -0.16 | -2.43% | 1.89% | 15.0% |
| 10 | -0.98 | -0.10 | -1.90% | 1.46% | 11.6% |
| 20 | -0.71 | -0.05 | -1.51% | 1.17% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.05 | 0.05 | 0.08 | 0.07 | 0.08 | 0.13 | 0.11 | 0.17 | 0.20 | 0.21 | 0.13 | 0.16 | 0.12 | 0.07 | 0.10 | 0.09 | 0.09 | 0.08 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | -0.56 | -1.39 |
| 2013 | 0.52 | 0.47 | -0.45 |
| 2014 | 0.86 | 1.65 | 1.20 |
| 2015 | 0.85 | 0.19 | -0.42 |
| 2016 | -0.21 | -1.39 | -1.95 |
| 2017 | 0.40 | -0.20 | -1.02 |
| 2018 | 0.02 | 0.19 | -0.72 |
| 2019 | -0.94 | -1.20 | -1.87 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.24 | 0.17 |
