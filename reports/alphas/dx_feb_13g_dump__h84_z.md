# dx_feb_13g_dump__h84_z

13G stake changes: sum of percent-held changes (vs the filer's previous 13G, filers with <= 50 distinct 13G subjects so far) filed in the last 84 sessions [h=84, z].

Family D, catalogue idea O15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.37 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.19 |
| **Sharpe, net of 5 bps/side** | **-0.48** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year | -0.37% / -0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | 0.03 | -0.01 | -0.05 | 0.01 | -0.19 | -0.02 | -0.05 | 0.03 | 0.09 | 0.03 | -0.02 | 0.08 | -0.01 | 0.05 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.13 | -1.69% | 0.99% | 7.9% |
| 2 | -0.48 | -0.19 | -1.60% | 0.72% | 5.7% |
| 5 | -0.52 | -0.25 | -1.70% | 0.62% | 4.9% |
| 10 | -0.59 | -0.34 | -1.87% | 0.54% | 4.3% |
| 20 | -0.63 | -0.39 | -1.87% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.30 | 0.31 | 0.27 | 0.27 | 0.25 | 0.24 | 0.26 | 0.28 | 0.30 | 0.25 | 0.26 | 0.24 | 0.22 | 0.23 | 0.23 | 0.21 | 0.25 | 0.22 | 0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | -1.80 | -2.16 |
| 2013 | 0.58 | 0.96 | 0.59 |
| 2014 | 0.42 | -0.54 | -0.87 |
| 2015 | 0.83 | -2.01 | -2.29 |
| 2016 | -0.00 | 0.13 | -0.17 |
| 2017 | -0.34 | 0.12 | -0.19 |
| 2018 | 0.16 | 0.22 | 0.00 |
| 2019 | 0.43 | 0.93 | 0.67 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.09 | 0.36 |
