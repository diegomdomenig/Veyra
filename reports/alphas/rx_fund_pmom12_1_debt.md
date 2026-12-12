# rx_fund_pmom12_1_debt

Debt-structure kNN (k=25) peers: propagate their 12-1 month residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 3.74 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.51% / 0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.00 | 0.15 | 0.03 | -0.15 | 0.13 | 0.47 | -0.02 | 0.23 | -0.05 | -0.17 | -0.21 | -0.26 | -0.22 | 0.18 | 0.35 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.38 | -0.82% | 1.29% | 10.3% |
| 2 | -0.02 | 0.45 | -0.04% | 0.65% | 5.1% |
| 5 | 0.01 | 0.39 | 0.01% | 0.48% | 3.8% |
| 10 | -0.01 | 0.32 | -0.03% | 0.39% | 3.1% |
| 20 | -0.05 | 0.25 | -0.09% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.42 | 0.40 | 0.40 | 0.39 | 0.40 | 0.38 | 0.39 | 0.39 | 0.38 | 0.37 | 0.39 | 0.39 | 0.39 | 0.37 | 0.36 | 0.37 | 0.38 | 0.37 | 0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.12 | -1.45 | -1.99 |
| 2013 | 0.43 | 2.18 | 1.59 |
| 2014 | 0.19 | -1.28 | -1.84 |
| 2015 | 0.88 | 1.11 | 0.85 |
| 2016 | -0.19 | -1.89 | -2.30 |
| 2017 | 0.72 | 1.84 | 1.40 |
| 2018 | 0.88 | 1.36 | 1.02 |
| 2019 | 0.37 | 0.69 | 0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.49 | 0.50 |
