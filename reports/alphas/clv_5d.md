# clv_5d

Minus the 5-session mean close location in the day's range.

Family G, catalogue idea G15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.53 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 15.6% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year | 0.89% / 0.51% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.21 | 0.04 | -0.10 | -0.04 | 0.13 | -0.45 | -0.39 | -0.18 | -0.13 | 0.13 | 0.22 | 0.13 | 0.22 | -0.08 | 0.42 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.78 | 1.53 | -4.94% | 7.42% | 58.9% |
| 2 | -1.07 | 1.19 | -1.96% | 3.88% | 30.8% |
| 5 | -0.52 | 0.98 | -1.02% | 2.68% | 21.3% |
| 10 | -0.39 | 0.64 | -0.83% | 1.96% | 15.6% |
| 20 | -0.41 | 0.28 | -0.99% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.05 | 0.04 | -0.01 | -0.01 | -0.01 | -0.01 | 0.06 | 0.02 | -0.04 | -0.03 | -0.03 | -0.11 | -0.04 | -0.08 | -0.05 | -0.02 | -0.15 | -0.29 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 1.80 | 0.66 |
| 2013 | 0.63 | 2.50 | 1.21 |
| 2014 | 0.38 | -0.58 | -1.66 |
| 2015 | 0.90 | 0.24 | -0.63 |
| 2016 | 0.22 | 0.72 | -0.24 |
| 2017 | 0.23 | 0.16 | -0.98 |
| 2018 | -0.04 | -1.16 | -2.08 |
| 2019 | 0.52 | 2.03 | 1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.16 | 0.92 |
