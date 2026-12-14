# dx_mood_beta__y3_z

Friday minus Monday market beta over W sessions, long into Fridays and short into Mondays (0 on other sessions) [W=756, z].

Family D, catalogue idea C4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-1.24** |
| Sharpe, net, traded one session later | -1.24 |
| Sharpe, net of the cost model ($100M) | -3.72 |
| annual return, net of 5 bps | -4.32% |
| daily turnover | 32.1% |
| cost-model cost a year | 13.92% |
| long leg / short leg excess return a year | -0.19% / 0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | -0.01 | 0.00 | 0.05 | -0.02 | 0.06 | 0.07 | 0.10 | 0.03 | -0.01 | 0.00 | -0.03 | 0.02 | -0.03 | 0.03 | -1.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.99 | -0.20 | -10.19% | 9.82% | 78.0% |
| 2 | -4.08 | -0.16 | -9.43% | 8.83% | 70.1% |
| 5 | -2.90 | 0.22 | -7.17% | 7.44% | 59.1% |
| 10 | -2.37 | -0.18 | -6.88% | 6.12% | 48.6% |
| 20 | -1.24 | -0.01 | -4.32% | 4.04% | 32.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | -0.04 | 0.06 | 0.22 | -0.30 | 0.24 | -0.11 | -0.04 | 0.17 | -0.21 | 0.21 | -0.07 | 0.02 | 0.16 | -0.19 | 0.31 | -0.09 | 0.04 | 0.13 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.71 | 1.85 | 0.31 |
| 2013 | 0.89 | 1.70 | 0.11 |
| 2014 | -0.09 | 0.51 | -1.55 |
| 2015 | 0.52 | -0.31 | -2.17 |
| 2016 | -0.81 | 0.13 | -1.43 |
| 2017 | -0.26 | -1.06 | -1.45 |
| 2018 | 0.46 | -1.09 | -2.56 |
| 2019 | 0.26 | 0.11 | -1.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.33 | 0.47 |
