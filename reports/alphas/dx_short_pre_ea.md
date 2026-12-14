# dx_short_pre_ea

Minus the 5-session mean of abnormal directional shorting (S2 residual z) from 5 sessions before the expected earnings date (last year's + 364 days), frozen at the date and held 10 sessions after [h=10, rank].

Family D, catalogue idea S5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.24 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, best half-life | -0.29 |
| **Sharpe, net of 5 bps/side** | **-0.91** |
| Sharpe, net, traded one session later | -0.99 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 6.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year | 0.10% / -0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.01 | 0.02 | -0.01 | 0.05 | 0.05 | -0.00 | 0.05 | 0.05 | -0.06 | -0.07 | -0.04 | -0.06 | 0.07 | 0.02 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 0.01 | -4.29% | 4.10% | 32.5% |
| 2 | -1.06 | -0.16 | -3.19% | 2.47% | 19.6% |
| 5 | -1.03 | -0.24 | -2.50% | 1.67% | 13.2% |
| 10 | -0.94 | -0.24 | -1.81% | 1.11% | 8.8% |
| 20 | -0.91 | -0.29 | -1.48% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.12 | -0.15 | -0.28 | -0.28 | -0.21 | -0.34 | -0.46 | -0.53 | -0.38 | -0.43 | -0.29 | -0.25 | -0.29 | -0.27 | -0.21 | -0.20 | -0.10 | -0.06 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.50 | -0.20 | -0.48 |
| 2013 | -0.17 | 1.44 | 0.49 |
| 2014 | 0.01 | -0.25 | -1.29 |
| 2015 | -0.04 | -0.47 | -1.40 |
| 2016 | 0.02 | -1.53 | -2.32 |
| 2017 | -0.38 | -0.32 | -1.36 |
| 2018 | -0.61 | -0.13 | -1.11 |
| 2019 | 0.01 | -1.22 | -2.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.12 | -0.41 |
