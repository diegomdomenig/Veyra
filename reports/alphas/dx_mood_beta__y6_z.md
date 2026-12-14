# dx_mood_beta__y6_z

Friday minus Monday market beta over W sessions, long into Fridays and short into Mondays (0 on other sessions) [W=1512, z].

Family D, catalogue idea C4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.81** |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -3.23 |
| annual return, net of 5 bps | -2.96% |
| daily turnover | 29.4% |
| cost-model cost a year | 13.89% |
| long leg / short leg excess return a year | 0.11% / 0.86% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.01 | 0.01 | 0.01 | 0.00 | 0.03 | 0.05 | 0.11 | -0.00 | -0.01 | -0.01 | -0.06 | 0.02 | -0.05 | 0.02 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.75 | 0.23 | -9.63% | 9.82% | 78.0% |
| 2 | -3.92 | 0.04 | -9.00% | 8.84% | 70.1% |
| 5 | -2.77 | 0.29 | -6.95% | 7.41% | 58.8% |
| 10 | -1.92 | 0.16 | -5.85% | 6.08% | 48.3% |
| 20 | -0.81 | 0.27 | -2.96% | 3.71% | 29.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.07 | -0.23 | 0.30 | -0.14 | 0.17 | 0.00 | -0.21 | 0.08 | 0.09 | 0.08 | -0.07 | -0.14 | 0.17 | 0.05 | 0.26 | -0.08 | -0.17 | 0.25 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.78 | 1.42 | 0.54 |
| 2013 | 0.72 | -0.09 | -1.27 |
| 2014 | 0.09 | -0.18 | -1.84 |
| 2015 | 0.54 | 0.31 | -1.34 |
| 2016 | -0.54 | 0.73 | -0.72 |
| 2017 | -0.37 | -0.47 | -0.86 |
| 2018 | 0.71 | 1.36 | 0.11 |
| 2019 | 0.10 | 1.04 | -0.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.24 | 0.49 |
