# dx_qend_window_dressing__k10_rank

Window dressing: over the last 10 sessions of a quarter long quarter-to-date winners / short losers (rank x active 13F ownership share); the reverse (frozen at the quarter-end ranks) over the first 10 of the next [k=10, rank].

Family D, catalogue idea F5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.08 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 8.1% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year | 0.20% / 0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.04 | -0.01 | -0.00 | 0.01 | -0.04 | 0.04 | -0.02 | -0.03 | 0.02 | -0.01 | 0.02 | -0.03 | 0.02 | 0.01 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.45 | -0.42% | 1.03% | 8.1% |
| 2 | -0.53 | -0.09 | -2.03% | 1.45% | 11.5% |
| 5 | -0.74 | -0.22 | -2.01% | 1.16% | 9.2% |
| 10 | -0.73 | -0.22 | -1.88% | 1.06% | 8.4% |
| 20 | -0.71 | -0.21 | -1.80% | 1.00% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.27 | 0.33 | 0.08 | -0.12 | -0.13 | -0.22 | -0.06 | 0.12 | 0.06 | 0.11 | 0.22 | 0.31 | 0.18 | 0.42 | 0.61 | 0.28 | -0.01 | -0.10 | -0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.24 | 0.83 | 0.14 |
| 2013 | 1.61 | 1.95 | 0.93 |
| 2014 | -0.09 | -0.19 | -0.98 |
| 2015 | 1.34 | 1.04 | 0.47 |
| 2016 | 0.21 | -0.22 | -0.93 |
| 2017 | 0.02 | -0.05 | -0.85 |
| 2018 | 0.71 | 0.40 | -0.27 |
| 2019 | -0.31 | -0.03 | -0.92 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.10 | 0.28 |
