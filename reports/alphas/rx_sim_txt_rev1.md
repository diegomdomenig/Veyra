# rx_sim_txt_rev1

10-K business-text peers (top 10): minus own-minus-peer residual return of the day (peer-spread reversal).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0098 |
| IC information ratio, annualised | 3.20 |
| IC t-stat (Newey-West, 10 lags) | 6.66 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.99 |
| Sharpe, gross, best half-life | 1.39 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 29.7% |
| cost-model cost a year | 6.22% |
| long leg / short leg excess return a year | 2.10% / 1.38% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.29 | 0.02 | -0.11 | -0.04 | 0.11 | -0.44 | -0.47 | -0.17 | -0.14 | 0.14 | 0.28 | 0.12 | 0.27 | -0.09 | 0.50 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.56 | 1.99 | -13.48% | 16.78% | 133.2% |
| 2 | -2.79 | 2.23 | -5.75% | 10.12% | 80.3% |
| 5 | -1.13 | 2.21 | -2.43% | 6.97% | 55.3% |
| 10 | -0.43 | 1.92 | -0.99% | 5.12% | 40.6% |
| 20 | -0.21 | 1.39 | -0.52% | 3.74% | 29.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.98 | 0.10 | 0.01 | 0.12 | -0.08 | -0.03 | 0.11 | 0.10 | 0.16 | 0.08 | 0.05 | 0.16 | -0.00 | -0.03 | -0.13 | -0.01 | 0.08 | 0.14 | -0.05 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.72 | 3.49 | 1.71 |
| 2013 | 1.33 | 2.56 | 0.43 |
| 2014 | 1.35 | 0.30 | -1.32 |
| 2015 | 1.20 | -0.36 | -1.65 |
| 2016 | 0.51 | 2.95 | 1.43 |
| 2017 | 0.85 | 1.32 | -0.60 |
| 2018 | 0.96 | 0.75 | -0.77 |
| 2019 | 0.90 | 0.97 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.95 | 1.32 |
