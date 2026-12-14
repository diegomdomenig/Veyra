# dx_short_pre_ea__h20_z

Minus the 5-session mean of abnormal directional shorting (S2 residual z) from 5 sessions before the expected earnings date (last year's + 364 days), frozen at the date and held 20 sessions after [h=20, z].

Family D, catalogue idea S5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | -0.19 |
| **Sharpe, net of 5 bps/side** | **-0.77** |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year | 0.16% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.01 | 0.01 | 0.01 | 0.05 | 0.07 | 0.01 | 0.07 | 0.06 | -0.09 | -0.07 | -0.04 | -0.06 | 0.08 | 0.03 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | -0.17 | -3.75% | 3.05% | 24.2% |
| 2 | -1.10 | -0.28 | -2.74% | 1.80% | 14.2% |
| 5 | -0.95 | -0.21 | -1.93% | 1.27% | 10.1% |
| 10 | -0.84 | -0.16 | -1.40% | 0.89% | 7.1% |
| 20 | -0.77 | -0.19 | -1.17% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.18 | -0.19 | -0.27 | -0.25 | -0.32 | -0.28 | -0.23 | -0.35 | -0.27 | -0.28 | -0.15 | -0.06 | -0.06 | -0.07 | 0.04 | -0.03 | -0.02 | 0.02 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.56 | 0.16 | -0.12 |
| 2013 | 0.08 | 1.45 | 0.69 |
| 2014 | 0.17 | -0.33 | -1.18 |
| 2015 | 0.48 | 0.74 | -0.08 |
| 2016 | -0.38 | -1.51 | -2.15 |
| 2017 | -0.05 | -0.99 | -1.80 |
| 2018 | -0.56 | -0.29 | -1.14 |
| 2019 | 0.11 | -1.13 | -1.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.09 | -0.07 |
