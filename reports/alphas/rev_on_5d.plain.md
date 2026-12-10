# rev_on_5d.plain

Minus the 5-session overnight return (expected weak).

Family A, catalogue idea A1; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, best half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 11.5% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year | 0.40% / 0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.10 | -0.13 | -0.13 | -0.07 | -0.55 | -0.18 | -0.30 | -0.03 | 0.27 | 0.37 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.94 | -0.07 | -7.43% | 7.01% | 55.6% |
| 2 | -1.64 | 0.06 | -4.07% | 3.98% | 31.6% |
| 5 | -1.03 | 0.17 | -2.61% | 2.80% | 22.2% |
| 10 | -0.67 | 0.19 | -1.79% | 2.04% | 16.2% |
| 20 | -0.45 | 0.14 | -1.29% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.02 | -0.02 | 0.02 | -0.06 | -0.01 | 0.00 | -0.01 | 0.06 | 0.10 | -0.15 | -0.17 | -0.13 | -0.25 | -0.29 | 0.12 | 0.16 | 0.28 | 0.28 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.26 | 0.93 | 0.17 |
| 2013 | 0.51 | -1.39 | -2.14 |
| 2014 | 0.30 | 0.31 | -0.25 |
| 2015 | -0.40 | -1.77 | -2.21 |
| 2016 | 0.62 | 1.29 | 0.78 |
| 2017 | 0.51 | 0.24 | -0.39 |
| 2018 | 0.96 | 1.27 | 0.57 |
| 2019 | -0.56 | 0.58 | -0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.27 | 0.35 |
