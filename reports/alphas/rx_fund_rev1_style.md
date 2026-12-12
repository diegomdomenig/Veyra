# rx_fund_rev1_style

Style-exposure kNN (k=10) peers: revert the 1-day own-minus-peer residual spread.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0096 |
| IC information ratio, annualised | 2.89 |
| IC t-stat (Newey-West, 10 lags) | 5.89 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.68 |
| Sharpe, gross, best half-life | 1.31 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 29.7% |
| cost-model cost a year | 6.16% |
| long leg / short leg excess return a year | 1.89% / 1.49% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.34 | 0.10 | -0.14 | -0.04 | 0.10 | -0.44 | -0.53 | -0.19 | -0.14 | 0.14 | 0.22 | 0.14 | 0.24 | -0.07 | 0.55 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.53 | 1.68 | -13.96% | 16.82% | 133.5% |
| 2 | -2.82 | 2.06 | -6.00% | 10.16% | 80.6% |
| 5 | -1.12 | 2.11 | -2.51% | 6.98% | 55.4% |
| 10 | -0.42 | 1.83 | -1.01% | 5.12% | 40.6% |
| 20 | -0.23 | 1.31 | -0.59% | 3.74% | 29.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.96 | 0.08 | 0.08 | 0.10 | -0.07 | 0.04 | 0.17 | 0.15 | 0.03 | -0.10 | -0.03 | 0.14 | 0.06 | 0.04 | -0.23 | -0.17 | 0.12 | 0.09 | -0.06 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | 3.35 | 1.73 |
| 2013 | 0.83 | 2.67 | 0.76 |
| 2014 | 1.42 | -0.25 | -1.56 |
| 2015 | 1.29 | -0.19 | -1.50 |
| 2016 | 0.97 | 2.43 | 0.94 |
| 2017 | 0.64 | 1.43 | -0.38 |
| 2018 | 0.97 | 0.32 | -1.24 |
| 2019 | 1.31 | 1.59 | 0.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 1.07 | 1.34 |
