# rx_fund_pmom12_1_k50_xown

Fundamental kNN (k=50) peers' 12-1 month residual return, residualised on own 12-1.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.17% / 0.55% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | 0.07 | -0.05 | -0.09 | 0.12 | -0.09 | -0.02 | 0.13 | -0.07 | -0.04 | -0.27 | -0.12 | -0.14 | 0.11 | 0.17 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.47 | -0.67% | 1.26% | 10.0% |
| 2 | -0.04 | 0.45 | -0.06% | 0.61% | 4.9% |
| 5 | 0.01 | 0.40 | 0.01% | 0.45% | 3.6% |
| 10 | -0.01 | 0.34 | -0.01% | 0.37% | 3.0% |
| 20 | -0.03 | 0.29 | -0.05% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.15 | 0.16 | 0.16 | 0.17 | 0.18 | 0.20 | 0.19 | 0.19 | 0.19 | 0.20 | 0.20 | 0.20 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | 0.20 | -0.26 |
| 2013 | -0.03 | -0.49 | -0.99 |
| 2014 | -0.20 | -0.58 | -1.05 |
| 2015 | 0.01 | 0.61 | 0.21 |
| 2016 | 0.03 | -0.55 | -0.85 |
| 2017 | -0.05 | 0.20 | -0.24 |
| 2018 | 0.88 | 2.13 | 1.81 |
| 2019 | 0.63 | 1.16 | 0.81 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.34 | 0.07 |
