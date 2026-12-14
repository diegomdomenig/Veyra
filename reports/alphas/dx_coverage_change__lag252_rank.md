# dx_coverage_change__lag252_rank

Change in the number of distinct brokers with an analyst headline on the name in the trailing 252 sessions, over `lag` sessions [lag=252, rank].

Family D, catalogue idea AN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -1.06 |
| IC t-stat (Newey-West, 10 lags) | -3.10 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.42 |
| **Sharpe, net of 5 bps/side** | **-0.95** |
| Sharpe, net, traded one session later | -0.99 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | -0.28% / -0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.07 | -0.01 | 0.00 | 0.10 | 0.13 | 0.00 | 0.16 | 0.02 | -0.06 | -0.11 | -0.06 | -0.11 | -0.04 | 0.06 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.28 | -1.27% | 0.69% | 5.5% |
| 2 | -0.95 | -0.35 | -1.15% | 0.47% | 3.8% |
| 5 | -0.95 | -0.42 | -1.16% | 0.39% | 3.1% |
| 10 | -0.97 | -0.49 | -1.18% | 0.34% | 2.7% |
| 20 | -0.98 | -0.53 | -1.20% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.22 | -0.23 | -0.23 | -0.23 | -0.23 | -0.24 | -0.24 | -0.25 | -0.24 | -0.24 | -0.26 | -0.26 | -0.26 | -0.26 | -0.25 | -0.24 | -0.24 | -0.26 | -0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.33 | -0.51 | -0.96 |
| 2013 | -0.31 | -1.11 | -1.63 |
| 2014 | -0.33 | -1.73 | -2.32 |
| 2015 | -0.12 | -1.09 | -1.72 |
| 2016 | -0.17 | 0.34 | -0.20 |
| 2017 | -0.36 | 0.04 | -0.56 |
| 2018 | 0.03 | -0.10 | -0.59 |
| 2019 | -0.16 | 0.47 | -0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.12 | -0.25 |
