# dx_coverage_change__lag63_z

Change in the number of distinct brokers with an analyst headline on the name in the trailing 252 sessions, over `lag` sessions [lag=63, z].

Family D, catalogue idea AN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.67** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 0.11% / -0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.08 | 0.08 | -0.01 | 0.01 | 0.18 | 0.03 | 0.15 | 0.15 | -0.04 | -0.09 | 0.03 | -0.06 | -0.01 | 0.09 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.19 | -1.27% | 1.28% | 10.1% |
| 2 | -0.72 | 0.10 | -0.94% | 0.81% | 6.5% |
| 5 | -0.68 | -0.01 | -0.89% | 0.64% | 5.1% |
| 10 | -0.67 | -0.08 | -0.89% | 0.53% | 4.2% |
| 20 | -0.68 | -0.16 | -0.91% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.03 | 0.01 | 0.00 | -0.02 | -0.02 | -0.03 | -0.04 | -0.05 | -0.02 | -0.05 | -0.05 | -0.04 | -0.02 | -0.04 | -0.05 | -0.05 | -0.06 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.18 | -0.59 | -1.19 |
| 2013 | -0.04 | -0.43 | -1.08 |
| 2014 | 0.01 | -1.28 | -1.91 |
| 2015 | 0.29 | 0.30 | -0.31 |
| 2016 | -0.12 | 0.09 | -0.55 |
| 2017 | -0.09 | -0.44 | -1.00 |
| 2018 | 0.29 | 1.55 | 0.97 |
| 2019 | 0.22 | -0.00 | -0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.08 | 0.05 |
