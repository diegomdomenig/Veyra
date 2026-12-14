# dx_coverage_change__lag252_z

Change in the number of distinct brokers with an analyst headline on the name in the trailing 252 sessions, over `lag` sessions [lag=252, z].

Family D, catalogue idea AN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -1.02 |
| IC t-stat (Newey-West, 10 lags) | -2.98 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | -0.30 |
| **Sharpe, net of 5 bps/side** | **-0.85** |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | -0.20% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.06 | -0.01 | 0.00 | 0.13 | 0.12 | -0.01 | 0.16 | 0.00 | -0.07 | -0.11 | -0.07 | -0.12 | -0.03 | 0.07 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.21 | -1.29% | 0.75% | 5.9% |
| 2 | -0.85 | -0.30 | -1.16% | 0.50% | 4.0% |
| 5 | -0.88 | -0.40 | -1.19% | 0.41% | 3.2% |
| 10 | -0.91 | -0.47 | -1.24% | 0.35% | 2.8% |
| 20 | -0.94 | -0.53 | -1.28% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.22 | -0.22 | -0.23 | -0.23 | -0.24 | -0.24 | -0.25 | -0.24 | -0.24 | -0.25 | -0.26 | -0.26 | -0.25 | -0.25 | -0.24 | -0.24 | -0.25 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | -0.29 | -0.77 |
| 2013 | -0.27 | -1.41 | -1.97 |
| 2014 | -0.26 | -1.37 | -1.98 |
| 2015 | -0.10 | -0.88 | -1.51 |
| 2016 | -0.15 | 0.15 | -0.41 |
| 2017 | -0.38 | 0.39 | -0.25 |
| 2018 | 0.01 | 0.27 | -0.24 |
| 2019 | -0.22 | 0.46 | -0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.14 | -0.24 |
