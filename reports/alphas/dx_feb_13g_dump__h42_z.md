# dx_feb_13g_dump__h42_z

13G stake changes: sum of percent-held changes (vs the filer's previous 13G, filers with <= 50 distinct 13G subjects so far) filed in the last 42 sessions [h=42, z].

Family D, catalogue idea O15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -2.26% |
| daily turnover | 12.1% |
| cost-model cost a year | 4.58% |
| long leg / short leg excess return a year | -1.27% / 0.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.06 | 0.02 | -0.06 | -0.06 | 0.02 | -0.16 | -0.01 | -0.06 | 0.02 | 0.08 | 0.05 | -0.01 | 0.06 | 0.02 | 0.04 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.12 | -2.26% | 1.52% | 12.1% |
| 2 | -0.60 | -0.28 | -2.38% | 1.04% | 8.2% |
| 5 | -0.63 | -0.34 | -2.38% | 0.85% | 6.7% |
| 10 | -0.63 | -0.35 | -2.21% | 0.72% | 5.7% |
| 20 | -0.62 | -0.37 | -2.03% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.37 | 0.39 | 0.40 | 0.42 | 0.35 | 0.38 | 0.42 | 0.46 | 0.41 | 0.40 | 0.44 | 0.42 | 0.44 | 0.46 | 0.48 | 0.47 | 0.41 | 0.42 | 0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 0.10 | -0.39 |
| 2013 | 0.75 | -0.24 | -0.77 |
| 2014 | 0.74 | -0.14 | -0.73 |
| 2015 | 1.19 | -1.15 | -1.55 |
| 2016 | -0.06 | -1.02 | -1.41 |
| 2017 | -0.95 | -0.66 | -1.16 |
| 2018 | -0.06 | 0.38 | 0.02 |
| 2019 | 0.59 | 1.33 | 0.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.20 | 0.38 |
