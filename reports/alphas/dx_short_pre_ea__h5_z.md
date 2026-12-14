# dx_short_pre_ea__h5_z

Minus the 5-session mean of abnormal directional shorting (S2 residual z) from 5 sessions before the expected earnings date (last year's + 364 days), frozen at the date and held 5 sessions after [h=5, z].

Family D, catalogue idea S5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **-0.71** |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -1.96% |
| daily turnover | 22.3% |
| cost-model cost a year | 4.47% |
| long leg / short leg excess return a year | 1.47% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.01 | 0.05 | -0.02 | 0.00 | 0.06 | -0.02 | 0.06 | 0.04 | 0.01 | -0.03 | -0.03 | -0.02 | 0.02 | 0.01 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.68 | -3.28% | 5.21% | 41.4% |
| 2 | -0.71 | 0.39 | -1.96% | 2.81% | 22.3% |
| 5 | -0.90 | 0.07 | -1.85% | 1.78% | 14.1% |
| 10 | -0.92 | -0.04 | -1.42% | 1.14% | 9.0% |
| 20 | -0.91 | -0.15 | -1.19% | 0.76% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.25 | 0.15 | 0.07 | -0.15 | -0.09 | -0.22 | -0.25 | -0.31 | -0.32 | -0.26 | -0.15 | -0.06 | -0.29 | -0.32 | -0.22 | -0.29 | -0.29 | -0.21 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.65 | -0.30 | -0.58 |
| 2013 | 0.02 | 0.95 | -0.19 |
| 2014 | 0.79 | 3.39 | 2.19 |
| 2015 | 0.04 | -0.44 | -1.76 |
| 2016 | 0.43 | -1.63 | -2.75 |
| 2017 | -0.30 | 0.58 | -0.78 |
| 2018 | 0.22 | 1.23 | 0.08 |
| 2019 | 0.21 | -0.83 | -1.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.23 | 0.06 |
