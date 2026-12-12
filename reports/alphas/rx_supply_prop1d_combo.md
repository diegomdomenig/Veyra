# rx_supply_prop1d_combo

1-day propagation over four filing-text links: mean rank of today's return of cross-industry customers, co-suppliers, partners and co-customers -> the name tomorrow.

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, best half-life | 0.84 |
| **Sharpe, net of 5 bps/side** | **-1.32** |
| Sharpe, net, traded one session later | -1.74 |
| Sharpe, net of the cost model ($100M) | -2.33 |
| annual return, net of 5 bps | -2.09% |
| daily turnover | 25.2% |
| cost-model cost a year | 4.79% |
| long leg / short leg excess return a year | 0.72% / 0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 71% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | -0.02 | 0.01 | 0.02 | -0.05 | 0.15 | 0.18 | 0.02 | -0.00 | -0.07 | -0.09 | -0.06 | -0.02 | 0.07 | 0.08 | -1.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.59 | 1.39 | -14.87% | 16.77% | 133.1% |
| 2 | -4.95 | 0.96 | -7.42% | 8.61% | 68.4% |
| 5 | -3.27 | 0.72 | -5.04% | 5.90% | 46.8% |
| 10 | -2.24 | 0.70 | -3.49% | 4.33% | 34.4% |
| 20 | -1.32 | 0.84 | -2.09% | 3.18% | 25.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.02 | 0.01 | 0.02 | -0.14 | 0.01 | -0.02 | -0.09 | 0.14 | 0.07 | 0.01 | -0.08 | 0.09 | -0.02 | 0.03 | 0.16 | 0.07 | 0.11 | 0.05 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.58 | 1.74 | -0.69 |
| 2013 | 1.05 | 1.74 | -0.78 |
| 2014 | 0.41 | 1.33 | -0.80 |
| 2015 | 0.09 | 0.40 | -1.36 |
| 2016 | -0.03 | 1.11 | -0.94 |
| 2017 | 0.35 | -1.28 | -3.88 |
| 2018 | 0.54 | 2.15 | 0.16 |
| 2019 | 0.27 | -0.62 | -2.87 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.60 | 0.18 |
