# mom_resid.plain

12-1 month industry-relative return over its volatility (residual momentum).

Family C, catalogue idea C2; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0105 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.42 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 0.63% / 0.36% |
| beta to the equal-weighted market | -0.08 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.41 | -0.07 | 0.19 | -0.01 | 0.83 | 0.11 | 0.36 | 0.16 | -0.27 | 0.83 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.29 | -0.03% | 1.07% | 8.5% |
| 2 | 0.07 | 0.25 | 0.32% | 0.51% | 4.1% |
| 5 | 0.08 | 0.22 | 0.34% | 0.38% | 3.0% |
| 10 | 0.07 | 0.20 | 0.32% | 0.32% | 2.5% |
| 20 | 0.07 | 0.19 | 0.30% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.05 | 1.00 | 0.94 | 0.93 | 0.95 | 0.96 | 0.96 | 0.96 | 0.95 | 0.94 | 0.92 | 0.94 | 0.95 | 0.93 | 0.91 | 0.92 | 0.91 | 0.91 | 0.90 | 0.88 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.34 | -0.05 | -0.21 |
| 2013 | 0.74 | 0.68 | 0.42 |
| 2014 | 0.95 | 0.70 | 0.49 |
| 2015 | 2.99 | 1.83 | 1.71 |
| 2016 | -0.75 | -1.18 | -1.28 |
| 2017 | 1.35 | 0.88 | 0.69 |
| 2018 | 1.34 | 0.45 | 0.27 |
| 2019 | 0.42 | -0.42 | -0.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.93 | 1.11 | 1.09 |
