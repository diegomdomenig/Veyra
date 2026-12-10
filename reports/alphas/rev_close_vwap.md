# rev_close_vwap

Minus log(close / VWAP) today.

Family A, catalogue idea A8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0108 |
| IC information ratio, annualised | 2.78 |
| IC t-stat (Newey-West, 10 lags) | 6.75 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 4.75 |
| Sharpe, gross, best half-life | 2.13 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | -1.58 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 35.4% |
| cost-model cost a year | 7.30% |
| long leg / short leg excess return a year | 2.49% / 2.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.22 | 0.07 | -0.07 | -0.06 | 0.09 | -0.30 | -0.48 | -0.16 | -0.11 | 0.10 | 0.19 | 0.10 | 0.19 | -0.08 | 0.36 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.01 | 4.75 | -6.65% | 16.90% | 134.1% |
| 2 | -0.47 | 4.03 | -1.02% | 9.64% | 76.5% |
| 5 | 0.02 | 3.07 | 0.05% | 6.33% | 50.3% |
| 10 | 0.02 | 2.13 | 0.05% | 4.46% | 35.4% |
| 20 | -0.13 | 1.28 | -0.31% | 3.13% | 24.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.08 | 0.14 | 0.12 | 0.11 | -0.18 | 0.04 | 0.15 | -0.05 | 0.11 | -0.07 | -0.04 | 0.27 | 0.02 | 0.03 | -0.05 | -0.01 | -0.08 | 0.04 | 0.02 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 3.51 | 1.09 |
| 2013 | 1.05 | 3.90 | 1.37 |
| 2014 | 1.32 | 0.27 | -1.65 |
| 2015 | 1.11 | 2.37 | 0.54 |
| 2016 | 1.08 | 1.86 | -0.10 |
| 2017 | 0.70 | 1.71 | -0.64 |
| 2018 | 1.33 | 0.74 | -1.28 |
| 2019 | 1.50 | 3.41 | 1.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.76 | 1.99 |
