# dx_ea_seasonality__w10_z

Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net income among the last 20 known quarters, minus 0.5, from w sessions before the expected announcement (last year's same-quarter release + 364 days) to 2 after [w=10, z].

Family D, catalogue idea EA4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 6.3% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year | 0.45% / -0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | 0.03 | -0.04 | -0.01 | 0.05 | -0.10 | 0.01 | -0.07 | -0.04 | 0.09 | -0.02 | -0.05 | -0.02 | -0.02 | 0.03 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.05 | -3.89% | 3.80% | 30.2% |
| 2 | -0.70 | 0.15 | -2.17% | 2.39% | 19.0% |
| 5 | -0.72 | 0.07 | -1.76% | 1.68% | 13.3% |
| 10 | -0.76 | 0.02 | -1.35% | 1.14% | 9.0% |
| 20 | -0.63 | 0.09 | -0.91% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.10 | -0.19 | -0.17 | -0.19 | -0.09 | -0.10 | -0.05 | -0.05 | 0.05 | -0.02 | -0.18 | -0.07 | 0.06 | 0.04 | -0.01 | -0.21 | -0.21 | -0.20 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.04 | -0.31 | -1.07 |
| 2013 | -0.21 | 0.83 | 0.01 |
| 2014 | 0.21 | -1.06 | -1.89 |
| 2015 | 0.01 | -1.71 | -2.39 |
| 2016 | -0.50 | -1.38 | -2.07 |
| 2017 | -0.40 | 0.36 | -0.38 |
| 2018 | 0.05 | 3.67 | 2.94 |
| 2019 | 0.50 | 0.42 | -0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.12 | -0.19 |
