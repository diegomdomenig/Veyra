# dx_qend_window_dressing__k3_rank

Window dressing: over the last 3 sessions of a quarter long quarter-to-date winners / short losers (rank x active 13F ownership share); the reverse (frozen at the quarter-end ranks) over the first 3 of the next [k=3, rank].

Family D, catalogue idea F5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -2.46% |
| daily turnover | 11.7% |
| cost-model cost a year | 6.04% |
| long leg / short leg excess return a year | -2.47% / 1.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.07 | 0.03 | -0.03 | 0.03 | -0.16 | -0.02 | -0.06 | -0.04 | 0.07 | 0.03 | 0.06 | 0.02 | -0.00 | 0.04 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.18 | -0.73% | 0.85% | 6.8% |
| 2 | -0.42 | -0.12 | -2.46% | 1.47% | 11.7% |
| 5 | -0.52 | -0.07 | -1.67% | 1.18% | 9.4% |
| 10 | -0.56 | -0.09 | -1.45% | 0.97% | 7.7% |
| 20 | -0.52 | -0.06 | -1.36% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.25 | 0.50 | 0.20 | -0.77 | -0.84 | -0.79 | 0.73 | 0.74 | 0.27 | -0.47 | -0.43 | -0.28 | 0.09 | 0.43 | 1.17 | 0.42 | 0.48 | -0.17 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.74 | 1.94 | 1.63 |
| 2013 | 1.90 | -0.01 | -0.30 |
| 2014 | 2.42 | -0.89 | -1.25 |
| 2015 | 1.95 | -0.30 | -0.57 |
| 2016 | -2.34 | -0.10 | -0.38 |
| 2017 | -1.57 | -0.77 | -1.02 |
| 2018 | 2.16 | -0.36 | -0.68 |
| 2019 | -1.49 | -0.23 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.91 | -0.87 | 0.32 |
