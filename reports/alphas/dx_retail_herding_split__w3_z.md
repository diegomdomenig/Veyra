# dx_retail_herding_split__w3_z

Minus the W-session sum of retail herding: z(retail share of volume vs 63-session norm) x positive retail imbalance x up day, all to 15:30 [W=3, z].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.66 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.62 |
| **Sharpe, net of 5 bps/side** | **-0.73** |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 11.3% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year | 0.46% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.02 | -0.01 | 0.07 | 0.05 | -0.02 | 0.02 | 0.05 | -0.06 | -0.04 | -0.03 | -0.07 | -0.08 | 0.00 | 0.03 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.99 | 0.14 | -9.03% | 8.99% | 71.4% |
| 2 | -3.44 | 0.35 | -4.68% | 4.90% | 38.9% |
| 5 | -2.11 | 0.44 | -2.68% | 2.99% | 23.8% |
| 10 | -1.29 | 0.55 | -1.59% | 2.02% | 16.1% |
| 20 | -0.73 | 0.62 | -0.91% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.11 | 0.15 | 0.15 | 0.18 | 0.18 | 0.14 | 0.25 | 0.13 | 0.22 | 0.20 | 0.22 | 0.19 | 0.04 | 0.04 | 0.11 | 0.13 | 0.19 | 0.17 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.63 | 0.28 | -1.00 |
| 2013 | 0.32 | -0.15 | -1.70 |
| 2014 | 0.39 | 1.65 | 0.37 |
| 2015 | 0.23 | 0.77 | -0.63 |
| 2016 | 0.04 | 0.99 | -0.33 |
| 2017 | 0.02 | -0.17 | -1.76 |
| 2018 | 0.34 | 1.37 | 0.08 |
| 2019 | 0.62 | -0.01 | -1.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.42 | 0.49 |
