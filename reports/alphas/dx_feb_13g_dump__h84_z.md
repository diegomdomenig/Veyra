# dx_feb_13g_dump__h84_z

13G stake changes: sum of percent-held changes (vs the filer's previous 13G, filers with <= 50 distinct 13G subjects so far) filed in the last 84 sessions [h=84, z].

Family D, catalogue idea O15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, best half-life | -0.20 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -1.62% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year | -0.32% / -0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.08 | 0.03 | -0.02 | -0.05 | 0.02 | -0.21 | -0.02 | -0.06 | 0.02 | 0.09 | 0.04 | -0.01 | 0.09 | -0.01 | 0.06 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.14 | -1.72% | 1.02% | 8.1% |
| 2 | -0.50 | -0.20 | -1.62% | 0.73% | 5.8% |
| 5 | -0.52 | -0.24 | -1.64% | 0.62% | 4.9% |
| 10 | -0.56 | -0.30 | -1.70% | 0.54% | 4.3% |
| 20 | -0.57 | -0.32 | -1.60% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.34 | 0.34 | 0.31 | 0.30 | 0.28 | 0.29 | 0.31 | 0.32 | 0.35 | 0.29 | 0.32 | 0.30 | 0.28 | 0.30 | 0.29 | 0.27 | 0.29 | 0.25 | 0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | -1.85 | -2.24 |
| 2013 | 0.59 | 0.95 | 0.56 |
| 2014 | 0.44 | -0.62 | -0.97 |
| 2015 | 0.89 | -2.09 | -2.38 |
| 2016 | -0.02 | 0.16 | -0.15 |
| 2017 | -0.39 | 0.17 | -0.16 |
| 2018 | 0.33 | 0.04 | -0.20 |
| 2019 | 0.45 | 1.12 | 0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.10 | 0.38 |
