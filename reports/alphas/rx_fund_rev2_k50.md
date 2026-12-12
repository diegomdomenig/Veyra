# rx_fund_rev2_k50

Fundamental kNN (k=50) peers: revert the 2-day own-minus-peer residual spread.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 1.88 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, best half-life | 1.08 |
| **Sharpe, net of 5 bps/side** | **0.06** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 21.2% |
| cost-model cost a year | 4.20% |
| long leg / short leg excess return a year | 2.03% / 1.06% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.31 | 0.04 | -0.14 | -0.05 | 0.12 | -0.51 | -0.46 | -0.21 | -0.14 | 0.17 | 0.27 | 0.17 | 0.26 | -0.10 | 0.56 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.51 | 1.26 | -9.50% | 11.91% | 94.5% |
| 2 | -1.56 | 1.64 | -3.59% | 7.12% | 56.5% |
| 5 | -0.41 | 1.74 | -0.99% | 4.92% | 39.1% |
| 10 | 0.02 | 1.52 | 0.04% | 3.63% | 28.8% |
| 20 | 0.06 | 1.08 | 0.18% | 2.67% | 21.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.17 | 0.19 | 0.06 | -0.03 | 0.13 | 0.27 | 0.23 | -0.02 | -0.04 | 0.16 | 0.12 | -0.00 | -0.21 | -0.22 | 0.03 | 0.10 | 0.06 | -0.05 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.89 | 2.97 | 1.83 |
| 2013 | 0.69 | 2.66 | 1.26 |
| 2014 | 0.77 | -0.45 | -1.40 |
| 2015 | 1.07 | -0.67 | -1.48 |
| 2016 | 0.51 | 2.71 | 1.67 |
| 2017 | 0.55 | 1.12 | -0.08 |
| 2018 | 1.16 | 0.28 | -0.70 |
| 2019 | 0.15 | 1.16 | 0.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.63 | 1.14 |
