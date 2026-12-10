# rev_21d

Minus the 21-session return (classic 1-month reversal).

Family A, catalogue idea A; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 1.86 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, best half-life | 0.71 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 10.0% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year | 1.00% / 1.01% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.32 | 0.08 | -0.06 | -0.03 | -0.42 | -0.36 | -0.19 | -0.16 | 0.16 | 0.36 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.90 | -1.46% | 3.65% | 28.9% |
| 2 | 0.17 | 0.90 | 0.47% | 1.72% | 13.7% |
| 5 | 0.17 | 0.71 | 0.49% | 1.26% | 10.0% |
| 10 | 0.03 | 0.44 | 0.09% | 1.01% | 8.0% |
| 20 | -0.12 | 0.19 | -0.42% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.21 | 0.16 | 0.15 | 0.15 | 0.13 | 0.12 | 0.05 | 0.05 | -0.00 | -0.05 | -0.06 | -0.14 | -0.18 | -0.16 | -0.21 | -0.19 | -0.24 | -0.30 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | 2.44 | 1.83 |
| 2013 | 0.45 | 0.96 | 0.28 |
| 2014 | 0.16 | -1.10 | -1.60 |
| 2015 | -0.47 | -0.64 | -1.10 |
| 2016 | 1.40 | 2.04 | 1.55 |
| 2017 | 0.44 | 0.66 | 0.01 |
| 2018 | -0.19 | -0.39 | -0.95 |
| 2019 | 1.06 | 1.92 | 1.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.23 | 0.58 |
