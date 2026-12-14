# rx_sim_txt_rev1_vs

10-K business-text peers (top 10): minus the vol-scaled own-minus-peer residual return of the day (peer-spread reversal).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0104 |
| IC information ratio, annualised | 3.53 |
| IC t-stat (Newey-West, 10 lags) | 7.35 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.21 |
| Sharpe, gross, best half-life | 1.55 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 29.3% |
| cost-model cost a year | 5.25% |
| long leg / short leg excess return a year | 2.15% / 1.33% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.30 | 0.01 | -0.10 | -0.04 | 0.09 | -0.46 | -0.47 | -0.17 | -0.13 | 0.15 | 0.29 | 0.14 | 0.28 | -0.09 | 0.52 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.40 | 2.21 | -13.59% | 16.92% | 134.3% |
| 2 | -3.02 | 2.51 | -5.63% | 10.09% | 80.1% |
| 5 | -1.24 | 2.45 | -2.41% | 6.93% | 55.0% |
| 10 | -0.49 | 2.11 | -1.00% | 5.08% | 40.3% |
| 20 | -0.22 | 1.55 | -0.49% | 3.69% | 29.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.04 | 0.12 | 0.05 | 0.18 | -0.10 | 0.02 | 0.10 | 0.10 | 0.18 | 0.08 | 0.09 | 0.16 | -0.01 | -0.03 | -0.14 | -0.01 | 0.10 | 0.14 | -0.02 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.82 | 3.73 | 1.75 |
| 2013 | 1.37 | 2.96 | 0.53 |
| 2014 | 1.45 | 0.60 | -1.21 |
| 2015 | 1.17 | -0.51 | -1.95 |
| 2016 | 0.58 | 3.11 | 1.40 |
| 2017 | 0.87 | 1.24 | -0.90 |
| 2018 | 0.99 | 0.94 | -0.67 |
| 2019 | 1.08 | 1.33 | -0.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.98 | 1.41 |
