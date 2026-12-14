# dx_short_pre_ea__h20_z

Minus the 5-session mean of abnormal directional shorting (S2 residual z) from 5 sessions before the expected earnings date (last year's + 364 days), frozen at the date and held 20 sessions after [h=20, z].

Family D, catalogue idea S5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, best half-life | -0.44 |
| **Sharpe, net of 5 bps/side** | **-1.15** |
| Sharpe, net, traded one session later | -1.18 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 4.9% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | -0.30% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.01 | 0.02 | 0.03 | 0.03 | 0.13 | 0.01 | 0.09 | 0.06 | -0.12 | -0.08 | -0.05 | -0.08 | 0.07 | 0.04 | -1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.67 | 0.00 | -3.16% | 2.94% | 23.3% |
| 2 | -1.36 | -0.26 | -2.42% | 1.72% | 13.7% |
| 5 | -1.27 | -0.32 | -1.92% | 1.22% | 9.6% |
| 10 | -1.19 | -0.35 | -1.54% | 0.85% | 6.8% |
| 20 | -1.15 | -0.44 | -1.36% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.18 | -0.18 | -0.19 | -0.22 | -0.27 | -0.25 | -0.25 | -0.34 | -0.30 | -0.28 | -0.18 | -0.13 | -0.12 | -0.05 | 0.00 | -0.11 | -0.07 | -0.02 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.96 | -1.09 | -1.43 |
| 2013 | 0.10 | 1.37 | 0.59 |
| 2014 | 0.16 | -0.36 | -1.20 |
| 2015 | 0.43 | 0.67 | -0.15 |
| 2016 | -0.42 | -1.43 | -2.08 |
| 2017 | -0.09 | -0.94 | -1.76 |
| 2018 | -0.56 | -0.29 | -1.14 |
| 2019 | 0.12 | -1.15 | -1.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.09 | -0.05 |
