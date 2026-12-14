# dx_retail_herding_split__w10_z

Minus the W-session sum of retail herding: z(retail share of volume vs 63-session norm) x positive retail imbalance x up day, all to 15:30 [W=10, z].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.55 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 7.4% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year | 0.44% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | 0.07 | -0.05 | 0.05 | 0.05 | -0.07 | 0.01 | 0.03 | -0.07 | -0.02 | -0.00 | -0.08 | -0.08 | -0.01 | 0.04 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.66 | 0.39 | -3.43% | 3.68% | 29.2% |
| 2 | -1.75 | 0.28 | -2.19% | 2.29% | 18.2% |
| 5 | -1.25 | 0.36 | -1.51% | 1.70% | 13.5% |
| 10 | -0.85 | 0.43 | -1.00% | 1.26% | 10.0% |
| 20 | -0.54 | 0.46 | -0.64% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.21 | 0.25 | 0.26 | 0.23 | 0.20 | 0.19 | 0.20 | 0.14 | 0.16 | 0.15 | 0.19 | 0.17 | 0.17 | 0.16 | 0.12 | 0.10 | 0.12 | 0.13 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | 0.08 | -0.89 |
| 2013 | 0.27 | -0.17 | -1.25 |
| 2014 | 0.65 | 1.41 | 0.34 |
| 2015 | 0.30 | 0.54 | -0.45 |
| 2016 | 0.13 | 1.64 | 0.67 |
| 2017 | 0.18 | -0.58 | -1.72 |
| 2018 | -0.06 | 1.01 | 0.07 |
| 2019 | 0.15 | -0.41 | -1.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.40 | 0.14 |
