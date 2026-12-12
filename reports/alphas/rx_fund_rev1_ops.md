# rx_fund_rev1_ops

Operating-profile kNN (k=10) peers: revert the 1-day own-minus-peer residual spread.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 2.53 |
| IC t-stat (Newey-West, 10 lags) | 5.45 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.60 |
| Sharpe, gross, best half-life | 1.33 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 29.2% |
| cost-model cost a year | 6.05% |
| long leg / short leg excess return a year | 2.26% / 1.12% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.29 | 0.04 | -0.12 | -0.03 | 0.11 | -0.46 | -0.46 | -0.18 | -0.14 | 0.16 | 0.24 | 0.15 | 0.23 | -0.09 | 0.49 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.13 | 1.60 | -14.03% | 16.94% | 134.5% |
| 2 | -2.73 | 2.02 | -5.89% | 10.01% | 79.4% |
| 5 | -1.16 | 2.06 | -2.56% | 6.85% | 54.4% |
| 10 | -0.47 | 1.81 | -1.09% | 5.02% | 39.9% |
| 20 | -0.21 | 1.33 | -0.55% | 3.68% | 29.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.14 | 0.07 | 0.11 | -0.08 | 0.02 | 0.12 | 0.16 | 0.08 | -0.07 | 0.03 | 0.13 | -0.01 | 0.00 | -0.16 | -0.20 | 0.12 | 0.13 | -0.02 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 3.05 | 1.32 |
| 2013 | 0.55 | 2.71 | 0.70 |
| 2014 | 1.43 | 0.49 | -1.03 |
| 2015 | 1.56 | -0.52 | -1.84 |
| 2016 | 0.70 | 3.10 | 1.60 |
| 2017 | 0.66 | 1.70 | -0.06 |
| 2018 | 1.01 | 0.20 | -1.25 |
| 2019 | 0.87 | 0.73 | -0.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 1.05 | 1.36 |
