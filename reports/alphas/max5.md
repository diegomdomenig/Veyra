# max5

Minus the mean of the 5 best days in 21, over 63-session vol.

Family G, catalogue idea G3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 2.93 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.30** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year | 0.19% / 0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.01 | -0.16 | -0.03 | -0.02 | 0.12 | -0.50 | -0.14 | -0.12 | -0.21 | 0.18 | 0.18 | 0.22 | 0.15 | -0.08 | 0.41 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.67 | -2.04% | 2.94% | 23.3% |
| 2 | -0.51 | 0.60 | -0.86% | 1.62% | 12.9% |
| 5 | -0.33 | 0.53 | -0.58% | 1.25% | 9.9% |
| 10 | -0.30 | 0.38 | -0.57% | 1.04% | 8.2% |
| 20 | -0.30 | 0.22 | -0.63% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.19 | 0.17 | 0.15 | 0.19 | 0.19 | 0.16 | 0.13 | 0.11 | 0.08 | 0.02 | -0.02 | -0.08 | -0.08 | -0.05 | -0.05 | -0.04 | -0.09 | -0.12 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 1.46 | 0.87 |
| 2013 | 0.60 | 0.27 | -0.28 |
| 2014 | 0.55 | -0.57 | -1.14 |
| 2015 | -0.04 | -0.60 | -1.13 |
| 2016 | 0.98 | 1.78 | 1.29 |
| 2017 | 0.33 | -0.79 | -1.33 |
| 2018 | -0.24 | -0.59 | -1.03 |
| 2019 | 0.24 | 0.82 | 0.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.29 | 0.51 |
