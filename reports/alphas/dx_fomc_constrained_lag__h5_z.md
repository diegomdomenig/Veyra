# dx_fomc_constrained_lag__h5_z

After an FOMC statement: minus the statement-day 2-year yield change (standardised on pre-2012 statements, known the next session) x financial-constraint rank (small, levered, no dividend, low cash flow), held 5 sessions [h=5, z].

Family D, catalogue idea R3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -1.37 |
| IC t-stat (Newey-West, 10 lags) | -1.47 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | -0.0037 / -1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.71 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year | -0.48% / 0.58% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 14% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.02 | -0.02 | 0.02 | 0.04 | 0.06 | -0.04 | 0.05 | -0.02 | -0.05 | 0.00 | -0.04 | -0.00 | -0.00 | 0.01 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.55 | -0.29 | -0.98% | 0.77% | 6.1% |
| 2 | -0.53 | 0.09 | -0.89% | 0.78% | 6.2% |
| 5 | -0.50 | 0.07 | -0.92% | 0.79% | 6.3% |
| 10 | -0.40 | 0.04 | -0.88% | 0.71% | 5.6% |
| 20 | -0.47 | -0.10 | -1.09% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.24 | -0.17 | 0.02 | 0.25 | 0.12 | -0.08 | -0.07 | -0.14 | -0.11 | -0.15 | 0.01 | 0.06 | -0.06 | 0.08 | 0.25 | 0.19 | 0.27 | 0.33 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.39 | 0.71 | 0.16 |
| 2013 | 0.07 | -0.60 | -1.19 |
| 2014 | 0.56 | -1.27 | -1.72 |
| 2015 | -0.78 | -1.08 | -1.46 |
| 2016 | -1.42 | -0.96 | -1.25 |
| 2017 | -0.56 | 0.59 | -0.05 |
| 2018 | 0.17 | 1.58 | 1.22 |
| 2019 | -0.56 | 0.75 | 0.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.28 | -0.41 |
