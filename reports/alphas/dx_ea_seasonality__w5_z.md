# dx_ea_seasonality__w5_z

Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net income among the last 20 known quarters, minus 0.5, from w sessions before the expected announcement (last year's same-quarter release + 364 days) to 2 after [w=5, z].

Family D, catalogue idea EA4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -1.91% |
| daily turnover | 24.9% |
| cost-model cost a year | 5.30% |
| long leg / short leg excess return a year | 1.93% / -0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | 0.01 | 0.01 | -0.00 | 0.02 | -0.03 | 0.02 | -0.04 | -0.01 | 0.08 | -0.02 | -0.02 | -0.01 | -0.01 | 0.01 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.17 | -4.84% | 5.34% | 42.4% |
| 2 | -0.51 | 0.40 | -1.91% | 3.14% | 24.9% |
| 5 | -0.60 | 0.27 | -1.57% | 2.03% | 16.1% |
| 10 | -0.65 | 0.20 | -1.19% | 1.30% | 10.3% |
| 20 | -0.51 | 0.28 | -0.73% | 0.89% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.00 | -0.15 | -0.19 | -0.10 | -0.17 | -0.27 | -0.21 | -0.18 | -0.21 | -0.08 | -0.21 | -0.11 | -0.01 | 0.15 | -0.06 | -0.17 | -0.23 | -0.27 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.83 | -0.19 | -1.11 |
| 2013 | 0.27 | -0.60 | -1.59 |
| 2014 | 0.00 | 0.26 | -0.68 |
| 2015 | 0.34 | -1.26 | -2.35 |
| 2016 | -0.54 | -0.01 | -0.86 |
| 2017 | -1.01 | 2.16 | 1.24 |
| 2018 | -0.11 | 2.35 | 1.49 |
| 2019 | 0.60 | 0.09 | -0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.09 | -0.02 |
