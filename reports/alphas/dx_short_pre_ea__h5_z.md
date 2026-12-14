# dx_short_pre_ea__h5_z

Minus the 5-session mean of abnormal directional shorting (S2 residual z) from 5 sessions before the expected earnings date (last year's + 364 days), frozen at the date and held 5 sessions after [h=5, z].

Family D, catalogue idea S5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-0.82** |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -1.53% |
| daily turnover | 6.9% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year | 0.36% / -0.79% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.01 | 0.02 | -0.00 | 0.04 | 0.06 | 0.01 | 0.06 | 0.05 | -0.07 | -0.07 | -0.04 | -0.06 | 0.06 | 0.02 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.08 | -5.19% | 5.32% | 42.2% |
| 2 | -0.89 | -0.04 | -3.45% | 3.05% | 24.2% |
| 5 | -0.95 | -0.21 | -2.86% | 1.98% | 15.7% |
| 10 | -0.90 | -0.23 | -2.04% | 1.28% | 10.2% |
| 20 | -0.82 | -0.23 | -1.53% | 0.86% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.04 | 0.11 | -0.06 | -0.15 | -0.17 | -0.29 | -0.32 | -0.49 | -0.47 | -0.53 | -0.31 | -0.26 | -0.26 | -0.24 | -0.06 | -0.12 | -0.17 | -0.18 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.44 | -0.35 | -0.61 |
| 2013 | -0.08 | 1.69 | 0.81 |
| 2014 | 0.69 | 0.30 | -0.65 |
| 2015 | -0.09 | 0.12 | -0.78 |
| 2016 | 0.02 | -1.84 | -2.58 |
| 2017 | -0.09 | -0.59 | -1.54 |
| 2018 | 0.28 | 0.62 | -0.26 |
| 2019 | 0.29 | -1.37 | -2.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.13 | -0.10 |
