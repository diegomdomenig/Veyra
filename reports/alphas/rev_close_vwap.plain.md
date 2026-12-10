# rev_close_vwap.plain

Minus log(close / VWAP) today.

Family A, catalogue idea A8; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0106 |
| IC information ratio, annualised | 2.13 |
| IC t-stat (Newey-West, 10 lags) | 5.58 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 3.59 |
| Sharpe, gross, best half-life | 1.82 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | -1.10 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 35.8% |
| cost-model cost a year | 7.38% |
| long leg / short leg excess return a year | 2.62% / 2.49% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.37 | 0.20 | -0.03 | 0.00 | -0.26 | -0.49 | -0.17 | -0.11 | 0.09 | 0.37 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | 3.59 | -7.08% | 16.80% | 133.4% |
| 2 | -0.38 | 3.23 | -1.04% | 9.72% | 77.2% |
| 5 | 0.11 | 2.54 | 0.31% | 6.40% | 50.8% |
| 10 | 0.11 | 1.82 | 0.32% | 4.51% | 35.8% |
| 20 | -0.04 | 1.12 | -0.11% | 3.16% | 25.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.06 | 0.19 | 0.13 | 0.19 | -0.11 | 0.10 | 0.19 | -0.12 | 0.13 | -0.19 | 0.00 | 0.33 | 0.08 | 0.16 | 0.02 | -0.11 | -0.16 | -0.08 | 0.02 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | 2.84 | 0.81 |
| 2013 | 0.93 | 3.69 | 1.43 |
| 2014 | 1.12 | 0.07 | -1.29 |
| 2015 | 1.14 | 1.63 | 0.21 |
| 2016 | 1.08 | 1.32 | -0.18 |
| 2017 | 0.73 | 1.95 | -0.24 |
| 2018 | 1.61 | 1.17 | -0.51 |
| 2019 | 1.60 | 3.30 | 1.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.72 | 1.94 |
