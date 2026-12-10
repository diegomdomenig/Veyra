# abn_trades.plain

Minus abnormal trade count, 5-session over 252-session mean (retail attention).

Family G, catalogue idea G11; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | -0.18 |
| **Sharpe, net of 5 bps/side** | **-0.66** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year | -0.14% / -0.15% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.27 | -0.22 | -0.09 | 0.04 | -0.05 | 0.13 | -0.10 | -0.43 | 0.01 | 0.46 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.99 | 0.25 | -3.31% | 3.47% | 27.6% |
| 2 | -1.35 | 0.05 | -2.28% | 2.11% | 16.7% |
| 5 | -0.94 | -0.00 | -1.66% | 1.40% | 11.1% |
| 10 | -0.75 | -0.08 | -1.38% | 0.98% | 7.8% |
| 20 | -0.66 | -0.18 | -1.27% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.14 | 0.12 | 0.06 | 0.00 | -0.00 | 0.02 | 0.06 | 0.10 | 0.12 | 0.11 | 0.10 | 0.11 | 0.07 | 0.05 | 0.01 | -0.03 | -0.09 | -0.10 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 0.15 | -0.35 |
| 2013 | 0.33 | 0.45 | -0.11 |
| 2014 | 0.42 | 0.30 | -0.09 |
| 2015 | 0.19 | 0.00 | -0.45 |
| 2016 | 0.23 | -0.90 | -1.38 |
| 2017 | 0.57 | -0.47 | -1.08 |
| 2018 | 0.10 | -0.79 | -1.28 |
| 2019 | -0.76 | -0.19 | -0.70 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.18 | 0.17 |
