# clv_5d.barra

Minus the 5-session mean close location in the day's range.

Family G, catalogue idea G15; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 3.52 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.87 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-1.26** |
| Sharpe, net, traded one session later | -1.52 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -1.77% |
| daily turnover | 11.9% |
| cost-model cost a year | 1.96% |
| long leg / short leg excess return a year | 0.13% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.10 | -0.02 | -0.01 | -0.01 | -0.10 | 0.04 | -0.07 | -0.02 | 0.07 | 0.05 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.00 | 1.87 | -5.37% | 7.63% | 60.6% |
| 2 | -2.16 | 1.02 | -2.85% | 3.96% | 31.4% |
| 5 | -1.65 | 0.57 | -2.22% | 2.73% | 21.7% |
| 10 | -1.44 | 0.21 | -1.98% | 2.02% | 16.0% |
| 20 | -1.26 | -0.02 | -1.77% | 1.50% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.07 | -0.01 | -0.06 | -0.08 | -0.09 | -0.08 | 0.02 | -0.00 | -0.05 | 0.05 | 0.08 | -0.01 | 0.03 | 0.04 | -0.05 | -0.10 | -0.17 | -0.27 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.60 | 0.55 | -0.79 |
| 2013 | 0.49 | 2.67 | 1.29 |
| 2014 | 0.33 | 0.05 | -1.22 |
| 2015 | 0.65 | 1.24 | -0.00 |
| 2016 | 0.22 | -1.41 | -2.60 |
| 2017 | -0.00 | -1.30 | -2.70 |
| 2018 | -0.33 | -2.59 | -3.64 |
| 2019 | 0.84 | 1.17 | 0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.08 | 0.73 |
