# mom_on_12m.plain

12-1 month sum of overnight returns.

Family C, catalogue idea C16; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.11% / -0.30% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.11 | 0.30 | 0.12 | 0.05 | 0.74 | -0.07 | 0.36 | -0.06 | -0.25 | 0.64 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | -0.04 | -1.07% | 0.70% | 5.6% |
| 2 | -0.29 | -0.06 | -0.85% | 0.41% | 3.3% |
| 5 | -0.28 | -0.08 | -0.81% | 0.34% | 2.7% |
| 10 | -0.28 | -0.09 | -0.82% | 0.30% | 2.4% |
| 20 | -0.29 | -0.11 | -0.82% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.29 | 0.28 | 0.28 | 0.26 | 0.26 | 0.25 | 0.25 | 0.26 | 0.24 | 0.25 | 0.24 | 0.23 | 0.21 | 0.20 | 0.19 | 0.18 | 0.19 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.17 | -0.53 | -0.82 |
| 2013 | 0.08 | 0.25 | -0.00 |
| 2014 | 0.44 | 0.17 | -0.02 |
| 2015 | 1.69 | 1.28 | 1.11 |
| 2016 | -0.33 | -1.73 | -1.91 |
| 2017 | 0.92 | 0.64 | 0.42 |
| 2018 | 0.04 | -0.28 | -0.48 |
| 2019 | -0.08 | -0.37 | -0.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.39 | 0.47 |
