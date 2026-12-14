# dx_coverage_change__lag126_z

Change in the number of distinct brokers with an analyst headline on the name in the trailing 252 sessions, over `lag` sessions [lag=126, z].

Family D, catalogue idea AN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.08% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.03 | 0.02 | -0.01 | 0.04 | 0.16 | 0.02 | 0.17 | 0.09 | -0.03 | -0.09 | 0.00 | -0.08 | -0.02 | 0.06 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.14 | -1.00% | 0.94% | 7.5% |
| 2 | -0.64 | 0.02 | -0.84% | 0.61% | 4.8% |
| 5 | -0.63 | -0.08 | -0.83% | 0.48% | 3.8% |
| 10 | -0.66 | -0.17 | -0.87% | 0.40% | 3.2% |
| 20 | -0.71 | -0.26 | -0.94% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.07 | -0.08 | -0.08 | -0.10 | -0.12 | -0.12 | -0.11 | -0.12 | -0.11 | -0.14 | -0.13 | -0.13 | -0.13 | -0.14 | -0.13 | -0.14 | -0.16 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.32 | -0.47 | -1.03 |
| 2013 | -0.01 | -0.36 | -0.94 |
| 2014 | -0.27 | -1.46 | -2.05 |
| 2015 | 0.13 | -0.35 | -0.94 |
| 2016 | -0.19 | 0.21 | -0.40 |
| 2017 | -0.13 | 0.13 | -0.42 |
| 2018 | 0.20 | 1.39 | 0.88 |
| 2019 | 0.06 | 0.04 | -0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.07 | -0.15 |
