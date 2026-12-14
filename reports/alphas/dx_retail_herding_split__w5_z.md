# dx_retail_herding_split__w5_z

Minus the W-session sum of retail herding: z(retail share of volume vs 63-session norm) x positive retail imbalance x up day, all to 15:30 [W=5, z].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **-0.60** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 9.5% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year | 0.50% / 0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.03 | -0.02 | 0.06 | 0.06 | -0.04 | 0.02 | 0.04 | -0.06 | -0.03 | -0.02 | -0.08 | -0.08 | 0.00 | 0.03 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.00 | 0.56 | -5.60% | 6.12% | 48.6% |
| 2 | -2.50 | 0.47 | -3.29% | 3.66% | 29.1% |
| 5 | -1.66 | 0.48 | -2.07% | 2.42% | 19.2% |
| 10 | -1.05 | 0.56 | -1.26% | 1.68% | 13.4% |
| 20 | -0.60 | 0.60 | -0.72% | 1.20% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.16 | 0.16 | 0.21 | 0.20 | 0.23 | 0.22 | 0.28 | 0.21 | 0.25 | 0.20 | 0.16 | 0.13 | 0.10 | 0.10 | 0.14 | 0.20 | 0.17 | 0.18 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.84 | 0.17 | -0.98 |
| 2013 | 0.18 | -0.13 | -1.46 |
| 2014 | 0.27 | 1.75 | 0.55 |
| 2015 | 0.01 | 0.74 | -0.49 |
| 2016 | 0.12 | 1.26 | 0.10 |
| 2017 | -0.05 | -0.32 | -1.71 |
| 2018 | 0.09 | 1.26 | 0.13 |
| 2019 | 0.47 | -0.11 | -1.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.41 | 0.37 |
