# rx_fund_rev1_k25

Fundamental kNN (k=25) peers: revert the 1-day own-minus-peer residual spread.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0095 |
| IC information ratio, annualised | 2.55 |
| IC t-stat (Newey-West, 10 lags) | 5.36 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, best half-life | 1.25 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 29.3% |
| cost-model cost a year | 6.17% |
| long leg / short leg excess return a year | 2.05% / 1.33% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.30 | 0.05 | -0.14 | -0.04 | 0.12 | -0.48 | -0.48 | -0.20 | -0.13 | 0.16 | 0.26 | 0.14 | 0.27 | -0.09 | 0.54 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.05 | 1.45 | -14.22% | 16.91% | 134.2% |
| 2 | -2.60 | 1.98 | -5.84% | 10.05% | 79.7% |
| 5 | -1.06 | 2.02 | -2.45% | 6.88% | 54.6% |
| 10 | -0.40 | 1.75 | -0.97% | 5.04% | 40.0% |
| 20 | -0.20 | 1.25 | -0.55% | 3.69% | 29.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.95 | 0.18 | 0.08 | 0.12 | -0.14 | -0.01 | 0.10 | 0.16 | 0.04 | -0.09 | 0.09 | 0.13 | -0.01 | 0.01 | -0.16 | -0.17 | 0.10 | 0.12 | -0.05 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 2.93 | 1.30 |
| 2013 | 0.82 | 3.09 | 1.07 |
| 2014 | 1.38 | -0.04 | -1.40 |
| 2015 | 1.39 | -0.40 | -1.58 |
| 2016 | 0.79 | 2.69 | 1.31 |
| 2017 | 0.66 | 1.27 | -0.43 |
| 2018 | 1.04 | 0.29 | -1.11 |
| 2019 | 1.00 | 1.23 | -0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 1.02 | 1.39 |
