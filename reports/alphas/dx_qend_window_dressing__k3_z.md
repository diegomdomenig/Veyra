# dx_qend_window_dressing__k3_z

Window dressing: over the last 3 sessions of a quarter long quarter-to-date winners / short losers (rank x active 13F ownership share); the reverse (frozen at the quarter-end ranks) over the first 3 of the next [k=3, z].

Family D, catalogue idea F5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year | -0.45% / 0.49% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 10% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | -0.05 | -0.03 | -0.04 | 0.00 | -0.55 | 0.02 | -0.28 | -0.06 | 0.19 | 0.20 | 0.17 | 0.19 | -0.09 | 0.35 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.18 | -0.71% | 0.85% | 6.8% |
| 2 | -0.59 | -0.19 | -1.83% | 0.98% | 7.8% |
| 5 | -0.48 | -0.13 | -1.68% | 0.96% | 7.7% |
| 10 | -0.41 | -0.09 | -1.52% | 0.94% | 7.5% |
| 20 | -0.29 | 0.02 | -1.09% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.33 | 0.51 | 0.21 | -0.77 | -0.80 | -0.83 | 0.69 | 0.73 | 0.29 | -0.51 | -0.48 | -0.25 | 0.15 | 0.44 | 1.12 | 0.41 | 0.45 | -0.18 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.50 | 1.01 | 0.61 |
| 2013 | 1.82 | -0.66 | -1.16 |
| 2014 | 2.27 | -0.83 | -1.27 |
| 2015 | 1.92 | 0.46 | 0.25 |
| 2016 | -2.27 | 0.84 | 0.56 |
| 2017 | -1.58 | -0.79 | -1.15 |
| 2018 | 2.24 | 0.03 | -0.33 |
| 2019 | -1.07 | -0.50 | -0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.87 | -0.87 | 0.57 |
