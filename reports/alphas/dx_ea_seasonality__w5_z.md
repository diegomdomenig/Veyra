# dx_ea_seasonality__w5_z

Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net income among the last 20 known quarters, minus 0.5, from w sessions before the expected announcement (last year's same-quarter release + 364 days) to 2 after [w=5, z].

Family D, catalogue idea EA4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 6.4% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 0.70% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.04 | 0.05 | -0.05 | -0.03 | 0.04 | -0.10 | -0.01 | -0.06 | -0.05 | 0.09 | -0.00 | -0.08 | -0.01 | -0.04 | 0.04 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.45 | -3.52% | 5.00% | 39.7% |
| 2 | -0.54 | 0.40 | -1.73% | 2.75% | 21.8% |
| 5 | -0.64 | 0.25 | -1.41% | 1.72% | 13.6% |
| 10 | -0.57 | 0.28 | -0.93% | 1.12% | 8.9% |
| 20 | -0.35 | 0.42 | -0.48% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.11 | 0.22 | -0.12 | -0.01 | 0.02 | 0.06 | 0.10 | -0.06 | -0.20 | -0.01 | -0.13 | 0.09 | 0.15 | 0.19 | 0.25 | 0.07 | -0.14 | -0.02 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | 0.92 | 0.16 |
| 2013 | 0.19 | 1.54 | 0.66 |
| 2014 | -0.07 | -1.31 | -2.20 |
| 2015 | 0.47 | -1.72 | -2.42 |
| 2016 | -0.41 | -0.73 | -1.50 |
| 2017 | -0.90 | 0.73 | -0.08 |
| 2018 | 0.12 | 3.72 | 2.95 |
| 2019 | 0.73 | 0.57 | -0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | -0.06 | -0.11 |
