# dx_retail_herding_split__w3_rank

Minus the W-session sum of retail herding: z(retail share of volume vs 63-session norm) x positive retail imbalance x up day, all to 15:30 [W=3, rank].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.43 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.73 |
| **Sharpe, net of 5 bps/side** | **-0.81** |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 13.5% |
| cost-model cost a year | 2.17% |
| long leg / short leg excess return a year | 0.37% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | -0.08 | 0.08 | 0.07 | -0.02 | 0.04 | 0.05 | 0.08 | -0.02 | -0.03 | -0.06 | -0.02 | -0.06 | -0.02 | 0.04 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.86 | 0.22 | -8.22% | 8.23% | 65.3% |
| 2 | -4.12 | 0.28 | -4.89% | 4.97% | 39.5% |
| 5 | -2.47 | 0.46 | -2.98% | 3.29% | 26.1% |
| 10 | -1.47 | 0.64 | -1.81% | 2.34% | 18.6% |
| 20 | -0.81 | 0.73 | -1.02% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.11 | 0.09 | 0.10 | 0.05 | 0.06 | 0.03 | 0.14 | 0.04 | 0.17 | 0.18 | 0.20 | 0.08 | 0.02 | 0.03 | 0.10 | 0.07 | 0.10 | 0.15 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | 1.83 | 0.26 |
| 2013 | 0.28 | -0.31 | -1.96 |
| 2014 | 0.21 | 1.60 | 0.12 |
| 2015 | 0.13 | 0.79 | -0.73 |
| 2016 | 0.07 | 1.31 | -0.15 |
| 2017 | -0.10 | -0.01 | -1.73 |
| 2018 | 0.30 | 0.60 | -0.90 |
| 2019 | 0.61 | -0.05 | -1.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.24 | 0.34 |
