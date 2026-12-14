# dx_qend_window_dressing

Window dressing: over the last 5 sessions of a quarter long quarter-to-date winners / short losers (rank x active 13F ownership share); the reverse (frozen at the quarter-end ranks) over the first 5 of the next [k=5, rank].

Family D, catalogue idea F5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0068 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 7.1% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year | 0.24% / 0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | 0.05 | 0.02 | 0.00 | -0.01 | -0.05 | -0.04 | -0.03 | -0.02 | 0.01 | 0.02 | 0.01 | -0.00 | 0.01 | 0.01 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.64 | -0.26% | 0.90% | 7.1% |
| 2 | -0.25 | 0.07 | -1.34% | 1.46% | 11.6% |
| 5 | -0.31 | 0.18 | -0.90% | 1.18% | 9.4% |
| 10 | -0.55 | -0.05 | -1.40% | 1.02% | 8.1% |
| 20 | -0.57 | -0.09 | -1.45% | 0.98% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.44 | 0.22 | -0.28 | -0.63 | -0.15 | -0.47 | -0.30 | 0.33 | 0.38 | -0.39 | 0.11 | 0.22 | -0.11 | 0.24 | 1.32 | 0.58 | 0.30 | 0.12 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.83 | 0.00 | -0.81 |
| 2013 | 1.43 | 1.15 | -0.17 |
| 2014 | 1.74 | 0.79 | -0.34 |
| 2015 | 2.94 | 1.63 | 0.93 |
| 2016 | -0.16 | 0.23 | -0.65 |
| 2017 | -1.85 | -0.50 | -1.31 |
| 2018 | 2.01 | 1.60 | 0.62 |
| 2019 | 0.26 | 0.44 | -0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.40 | -0.01 | 0.59 |
