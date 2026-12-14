# dx_feb_13g_dump__h21_z

13G stake changes: sum of percent-held changes (vs the filer's previous 13G, filers with <= 50 distinct 13G subjects so far) filed in the last 21 sessions [h=21, z].

Family D, catalogue idea O15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 9.6% |
| cost-model cost a year | 2.92% |
| long leg / short leg excess return a year | -0.81% / 0.84% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.06 | -0.00 | -0.04 | -0.05 | 0.03 | -0.14 | -0.02 | -0.05 | 0.03 | 0.11 | 0.04 | 0.01 | 0.06 | -0.00 | 0.04 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.05 | -2.38% | 2.39% | 19.0% |
| 2 | -0.36 | 0.01 | -1.73% | 1.55% | 12.3% |
| 5 | -0.31 | 0.01 | -1.40% | 1.21% | 9.6% |
| 10 | -0.36 | -0.07 | -1.49% | 0.95% | 7.6% |
| 20 | -0.43 | -0.16 | -1.54% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.41 | 0.36 | 0.32 | 0.20 | 0.22 | 0.18 | 0.24 | 0.31 | 0.24 | 0.31 | 0.36 | 0.33 | 0.39 | 0.49 | 0.44 | 0.45 | 0.38 | 0.45 | 0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.80 | -0.31 | -0.65 |
| 2013 | 0.29 | -1.05 | -1.50 |
| 2014 | 1.19 | -0.79 | -1.19 |
| 2015 | 1.42 | -0.40 | -0.70 |
| 2016 | -0.03 | 0.04 | -0.29 |
| 2017 | -0.19 | 0.60 | 0.23 |
| 2018 | 0.09 | 0.82 | 0.58 |
| 2019 | -0.23 | 0.45 | 0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.25 | 0.46 |
