# dx_qend_window_dressing__k10_z

Window dressing: over the last 10 sessions of a quarter long quarter-to-date winners / short losers (rank x active 13F ownership share); the reverse (frozen at the quarter-end ranks) over the first 10 of the next [k=10, z].

Family D, catalogue idea F5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 68% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 8.1% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year | 0.11% / 0.66% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 32% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.03 | -0.01 | 0.00 | 0.01 | -0.04 | 0.04 | -0.01 | -0.02 | 0.02 | -0.00 | 0.02 | -0.03 | 0.01 | 0.01 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.46 | -0.34% | 1.02% | 8.1% |
| 2 | -0.62 | -0.17 | -1.85% | 1.10% | 8.8% |
| 5 | -0.81 | -0.37 | -2.35% | 1.02% | 8.1% |
| 10 | -0.80 | -0.40 | -2.42% | 0.97% | 7.7% |
| 20 | -0.64 | -0.27 | -2.06% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.29 | 0.33 | 0.07 | -0.13 | -0.11 | -0.23 | -0.08 | 0.10 | 0.04 | 0.06 | 0.16 | 0.26 | 0.15 | 0.39 | 0.57 | 0.27 | -0.00 | -0.09 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.16 | 0.80 | 0.16 |
| 2013 | 1.60 | 1.87 | 0.97 |
| 2014 | -0.12 | -0.58 | -1.27 |
| 2015 | 1.30 | 1.13 | 0.63 |
| 2016 | 0.10 | -0.29 | -0.93 |
| 2017 | -0.07 | -0.11 | -0.84 |
| 2018 | 0.83 | 0.42 | -0.20 |
| 2019 | -0.10 | 0.48 | -0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.13 | 0.34 |
