# dx_short_into_weakness__w10_z

Minus the 10-session sum of abnormal SVR (z vs own 63 sessions) on days the stock fell against its SIC2 industry (shorting into weakness) [w=10, z].

Family D, catalogue idea S3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.19 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 7.5% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year | 0.71% / -0.09% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.23 | -0.10 | 0.13 | -0.02 | -0.06 | 0.28 | 0.03 | 0.24 | 0.13 | -0.11 | -0.09 | -0.06 | -0.04 | 0.04 | 0.17 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | 0.91 | -2.79% | 3.72% | 29.5% |
| 2 | -1.25 | 0.59 | -1.62% | 2.12% | 16.9% |
| 5 | -0.82 | 0.56 | -1.07% | 1.55% | 12.3% |
| 10 | -0.55 | 0.53 | -0.73% | 1.20% | 9.5% |
| 20 | -0.40 | 0.45 | -0.56% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.11 | 0.09 | 0.02 | 0.04 | 0.07 | 0.10 | 0.08 | 0.12 | 0.14 | 0.13 | 0.14 | 0.16 | 0.19 | 0.20 | 0.18 | 0.17 | 0.16 | 0.13 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.04 | 0.97 | 0.02 |
| 2013 | 0.66 | 1.51 | 0.49 |
| 2014 | 0.48 | 1.30 | 0.31 |
| 2015 | 0.29 | 0.46 | -0.39 |
| 2016 | 0.04 | -0.38 | -1.09 |
| 2017 | 0.26 | 0.56 | -0.28 |
| 2018 | -0.19 | 0.18 | -0.74 |
| 2019 | -0.20 | -0.36 | -1.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.22 | 0.18 |
