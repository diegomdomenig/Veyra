# rev_on_5d

Minus the 5-session overnight return (expected weak).

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.67** |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 11.6% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year | 0.36% / -0.17% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.17 | -0.12 | -0.07 | -0.07 | -0.63 | -0.17 | -0.34 | -0.04 | 0.27 | 0.45 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.28 | -0.17 | -7.65% | 7.10% | 56.4% |
| 2 | -2.29 | 0.00 | -4.22% | 3.98% | 31.6% |
| 5 | -1.45 | 0.12 | -2.81% | 2.79% | 22.1% |
| 10 | -0.97 | 0.13 | -2.01% | 2.04% | 16.2% |
| 20 | -0.67 | 0.08 | -1.52% | 1.46% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.04 | -0.03 | -0.01 | -0.03 | -0.04 | -0.08 | -0.06 | -0.06 | -0.04 | -0.26 | -0.28 | -0.28 | -0.28 | -0.32 | -0.00 | 0.06 | 0.17 | 0.14 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | 2.16 | 1.16 |
| 2013 | 0.44 | -1.34 | -2.23 |
| 2014 | 0.22 | -0.41 | -1.26 |
| 2015 | -0.26 | -1.93 | -2.45 |
| 2016 | 0.45 | 1.94 | 1.19 |
| 2017 | 0.20 | 0.08 | -0.68 |
| 2018 | 0.54 | 1.18 | 0.37 |
| 2019 | -0.54 | 0.02 | -0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.15 | 0.24 |
