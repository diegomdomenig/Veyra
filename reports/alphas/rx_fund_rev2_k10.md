# rx_fund_rev2_k10

Fundamental kNN (k=10) peers: revert the 2-day own-minus-peer residual spread.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 2.04 |
| IC t-stat (Newey-West, 10 lags) | 4.60 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, best half-life | 1.03 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 21.3% |
| cost-model cost a year | 4.21% |
| long leg / short leg excess return a year | 1.75% / 0.98% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.31 | 0.03 | -0.12 | -0.05 | 0.11 | -0.51 | -0.43 | -0.21 | -0.13 | 0.17 | 0.26 | 0.17 | 0.26 | -0.10 | 0.53 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.85 | 1.34 | -9.44% | 11.80% | 93.7% |
| 2 | -1.88 | 1.63 | -3.94% | 7.13% | 56.6% |
| 5 | -0.67 | 1.67 | -1.49% | 4.94% | 39.2% |
| 10 | -0.19 | 1.44 | -0.44% | 3.65% | 28.9% |
| 20 | -0.07 | 1.03 | -0.19% | 2.68% | 21.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.14 | 0.14 | 0.04 | -0.04 | 0.11 | 0.20 | 0.20 | 0.01 | -0.05 | 0.12 | 0.11 | -0.01 | -0.21 | -0.22 | 0.03 | 0.10 | 0.08 | -0.02 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.80 | 2.65 | 1.45 |
| 2013 | 0.74 | 3.16 | 1.66 |
| 2014 | 0.80 | -0.64 | -1.68 |
| 2015 | 0.99 | -0.92 | -1.79 |
| 2016 | 0.50 | 2.78 | 1.68 |
| 2017 | 0.50 | 1.11 | -0.21 |
| 2018 | 1.16 | 0.18 | -0.87 |
| 2019 | 0.20 | 1.10 | 0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.64 | 1.12 |
