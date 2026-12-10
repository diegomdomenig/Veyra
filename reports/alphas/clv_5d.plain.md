# clv_5d.plain

Minus the 5-session mean close location in the day's range.

Family G, catalogue idea G15; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.01 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 15.4% |
| cost-model cost a year | 2.50% |
| long leg / short leg excess return a year | 0.65% / 0.34% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.51 | 0.30 | -0.13 | 0.00 | -0.44 | -0.42 | -0.22 | -0.20 | 0.11 | 0.55 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.40 | 1.10 | -5.22% | 7.36% | 58.4% |
| 2 | -0.97 | 0.81 | -2.24% | 3.86% | 30.6% |
| 5 | -0.51 | 0.62 | -1.31% | 2.66% | 21.1% |
| 10 | -0.42 | 0.34 | -1.21% | 1.94% | 15.4% |
| 20 | -0.43 | 0.07 | -1.40% | 1.38% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | -0.03 | -0.07 | -0.09 | -0.09 | -0.09 | -0.08 | 0.00 | -0.06 | -0.13 | -0.08 | -0.12 | -0.20 | -0.14 | -0.14 | -0.09 | -0.03 | -0.23 | -0.35 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 1.09 | 0.22 |
| 2013 | 0.43 | 1.96 | 0.97 |
| 2014 | 0.16 | -0.83 | -1.56 |
| 2015 | 0.83 | -0.18 | -0.82 |
| 2016 | 0.33 | 0.81 | 0.21 |
| 2017 | 0.03 | -0.05 | -0.97 |
| 2018 | -0.01 | -1.09 | -1.96 |
| 2019 | 0.72 | 1.29 | 0.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.08 | 0.85 |
