# dx_retail_herding_split__w10_rank

Minus the W-session sum of retail herding: z(retail share of volume vs 63-session norm) x positive retail imbalance x up day, all to 15:30 [W=10, rank].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.74 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, best half-life | 0.71 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 8.3% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year | 0.39% / 0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.01 | 0.02 | 0.06 | 0.01 | 0.03 | 0.04 | 0.08 | -0.03 | -0.05 | -0.04 | -0.08 | -0.08 | 0.00 | 0.03 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.91 | 0.48 | -3.15% | 3.41% | 27.1% |
| 2 | -1.79 | 0.47 | -1.96% | 2.22% | 17.6% |
| 5 | -1.19 | 0.58 | -1.32% | 1.71% | 13.6% |
| 10 | -0.72 | 0.68 | -0.82% | 1.34% | 10.6% |
| 20 | -0.38 | 0.71 | -0.45% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.14 | 0.19 | 0.17 | 0.15 | 0.10 | 0.10 | 0.13 | 0.06 | 0.09 | 0.08 | 0.13 | 0.10 | 0.14 | 0.14 | 0.10 | 0.07 | 0.08 | 0.10 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 1.01 | -0.09 |
| 2013 | 0.10 | -0.85 | -2.03 |
| 2014 | 0.55 | 1.76 | 0.60 |
| 2015 | 0.25 | 1.58 | 0.48 |
| 2016 | -0.02 | 1.57 | 0.52 |
| 2017 | 0.06 | -0.38 | -1.60 |
| 2018 | -0.03 | 1.05 | -0.00 |
| 2019 | 0.22 | -0.15 | -1.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.28 | 0.07 |
