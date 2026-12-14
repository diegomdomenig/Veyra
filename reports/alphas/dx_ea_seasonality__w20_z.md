# dx_ea_seasonality__w20_z

Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net income among the last 20 known quarters, minus 0.5, from w sessions before the expected announcement (last year's same-quarter release + 364 days) to 2 after [w=20, z].

Family D, catalogue idea EA4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | -0.17 |
| **Sharpe, net of 5 bps/side** | **-0.82** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year | 0.39% / -0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.02 | -0.03 | -0.00 | 0.05 | -0.09 | 0.02 | -0.08 | -0.03 | 0.10 | -0.04 | -0.06 | -0.04 | -0.00 | 0.03 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.02 | -2.81% | 2.60% | 20.7% |
| 2 | -0.83 | 0.03 | -1.90% | 1.72% | 13.7% |
| 5 | -0.85 | -0.09 | -1.71% | 1.27% | 10.1% |
| 10 | -0.88 | -0.17 | -1.45% | 0.91% | 7.3% |
| 20 | -0.82 | -0.17 | -1.16% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.09 | -0.12 | -0.14 | -0.13 | -0.12 | -0.12 | -0.07 | -0.08 | -0.12 | -0.15 | -0.12 | -0.06 | -0.04 | -0.00 | -0.04 | -0.02 | -0.00 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.14 | -0.98 | -1.68 |
| 2013 | -0.04 | 0.15 | -0.57 |
| 2014 | 0.28 | -1.05 | -1.81 |
| 2015 | 0.28 | -2.20 | -2.85 |
| 2016 | -0.13 | -0.90 | -1.51 |
| 2017 | -0.37 | 0.21 | -0.47 |
| 2018 | 0.13 | 3.46 | 2.79 |
| 2019 | -0.34 | -0.08 | -0.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.17 | -0.12 |
