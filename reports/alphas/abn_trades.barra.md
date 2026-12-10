# abn_trades.barra

Minus abnormal trade count, 5-session over 252-session mean (retail attention).

Family G, catalogue idea G11; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | -0.25 |
| **Sharpe, net of 5 bps/side** | **-1.05** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -1.96% |
| daily turnover | 9.9% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year | -0.57% / 0.23% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.41 | -0.39 | -0.22 | 0.03 | 0.03 | 0.09 | 0.15 | 0.03 | 0.24 | -0.02 | 0.22 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.98 | 0.21 | -4.48% | 4.54% | 36.0% |
| 2 | -2.11 | -0.04 | -3.20% | 2.89% | 22.9% |
| 5 | -1.56 | -0.10 | -2.54% | 2.13% | 16.9% |
| 10 | -1.23 | -0.17 | -2.19% | 1.64% | 13.0% |
| 20 | -1.05 | -0.25 | -1.96% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.13 | 0.11 | 0.04 | 0.01 | 0.04 | 0.05 | 0.09 | 0.11 | 0.14 | 0.14 | 0.15 | 0.18 | 0.17 | 0.15 | 0.14 | 0.14 | 0.05 | 0.02 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | -2.12 | -2.98 |
| 2013 | 0.26 | -0.03 | -1.00 |
| 2014 | 0.65 | 0.25 | -0.54 |
| 2015 | 0.15 | -0.06 | -0.76 |
| 2016 | 0.18 | -0.71 | -1.42 |
| 2017 | 0.40 | -0.42 | -1.38 |
| 2018 | 0.28 | 1.79 | 0.97 |
| 2019 | -0.85 | -0.64 | -1.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.22 | 0.03 |
