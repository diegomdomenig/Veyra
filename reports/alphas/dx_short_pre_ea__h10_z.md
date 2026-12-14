# dx_short_pre_ea__h10_z

Minus the 5-session mean of abnormal directional shorting (S2 residual z) from 5 sessions before the expected earnings date (last year's + 364 days), frozen at the date and held 10 sessions after [h=10, z].

Family D, catalogue idea S5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.82** |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 6.1% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year | 0.30% / -0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.01 | 0.01 | -0.00 | 0.04 | 0.06 | 0.01 | 0.06 | 0.05 | -0.08 | -0.07 | -0.04 | -0.06 | 0.07 | 0.03 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | -0.01 | -4.43% | 4.16% | 33.0% |
| 2 | -1.01 | -0.16 | -3.16% | 2.42% | 19.2% |
| 5 | -1.03 | -0.28 | -2.61% | 1.65% | 13.1% |
| 10 | -0.92 | -0.24 | -1.83% | 1.11% | 8.8% |
| 20 | -0.82 | -0.21 | -1.37% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | -0.06 | -0.19 | -0.22 | -0.26 | -0.31 | -0.35 | -0.53 | -0.41 | -0.39 | -0.28 | -0.23 | -0.22 | -0.30 | -0.25 | -0.19 | -0.15 | -0.14 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.34 | -0.01 | -0.29 |
| 2013 | -0.38 | 1.47 | 0.60 |
| 2014 | 0.18 | -0.12 | -1.04 |
| 2015 | -0.17 | 0.26 | -0.61 |
| 2016 | 0.10 | -1.58 | -2.29 |
| 2017 | -0.07 | -0.75 | -1.65 |
| 2018 | -0.42 | 0.27 | -0.60 |
| 2019 | 0.16 | -1.47 | -2.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.02 | -0.30 |
