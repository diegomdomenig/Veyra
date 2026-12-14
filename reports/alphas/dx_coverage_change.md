# dx_coverage_change

Change in the number of distinct brokers with an analyst headline on the name in the trailing 252 sessions, over `lag` sessions [lag=126, rank].

Family D, catalogue idea AN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.14 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-0.56** |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year | 0.21% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.02 | 0.01 | -0.01 | 0.04 | 0.18 | 0.01 | 0.16 | 0.10 | -0.02 | -0.10 | 0.01 | -0.08 | -0.02 | 0.07 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.29 | -0.78% | 0.86% | 6.8% |
| 2 | -0.56 | 0.14 | -0.65% | 0.57% | 4.5% |
| 5 | -0.58 | 0.02 | -0.69% | 0.46% | 3.6% |
| 10 | -0.63 | -0.09 | -0.74% | 0.39% | 3.1% |
| 20 | -0.68 | -0.19 | -0.81% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.08 | -0.09 | -0.10 | -0.10 | -0.11 | -0.13 | -0.12 | -0.12 | -0.12 | -0.12 | -0.14 | -0.13 | -0.14 | -0.13 | -0.15 | -0.14 | -0.15 | -0.16 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.34 | -0.68 | -1.36 |
| 2013 | -0.03 | 0.13 | -0.62 |
| 2014 | -0.34 | -1.34 | -2.08 |
| 2015 | 0.13 | -0.08 | -0.82 |
| 2016 | -0.17 | 0.48 | -0.29 |
| 2017 | -0.15 | 0.33 | -0.36 |
| 2018 | 0.26 | 2.00 | 1.35 |
| 2019 | 0.03 | 0.12 | -0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.07 | -0.17 |
