# dx_fomc_constrained_lag

After an FOMC statement: minus the statement-day 2-year yield change (standardised on pre-2012 statements, known the next session) x financial-constraint rank (small, levered, no dividend, low cash flow), held 5 sessions [h=5, rank].

Family D, catalogue idea R3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -1.34 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | -0.0037 / -1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.29 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -2.68% |
| daily turnover | 8.1% |
| cost-model cost a year | 3.82% |
| long leg / short leg excess return a year | -1.91% / 0.51% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.03 | -0.03 | 0.01 | 0.03 | 0.04 | -0.03 | 0.04 | -0.00 | -0.07 | -0.02 | -0.04 | -0.01 | -0.01 | 0.01 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | -0.28 | -0.97% | 0.77% | 6.1% |
| 2 | -0.55 | -0.29 | -2.68% | 1.03% | 8.1% |
| 5 | -0.72 | -0.34 | -1.89% | 0.75% | 5.9% |
| 10 | -0.66 | -0.04 | -1.07% | 0.75% | 6.0% |
| 20 | -0.56 | 0.06 | -0.95% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.19 | -0.14 | 0.06 | 0.30 | 0.20 | -0.05 | -0.03 | -0.13 | -0.10 | -0.14 | 0.03 | 0.09 | 0.00 | 0.15 | 0.29 | 0.23 | 0.29 | 0.33 | 0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.48 | 0.67 | 0.46 |
| 2013 | 0.32 | -0.19 | -0.83 |
| 2014 | 0.42 | 0.32 | 0.06 |
| 2015 | -0.92 | -1.36 | -1.67 |
| 2016 | -1.36 | -1.27 | -1.46 |
| 2017 | -0.66 | 0.66 | 0.18 |
| 2018 | 0.27 | -0.79 | -0.99 |
| 2019 | -0.51 | 0.41 | -0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.30 | -0.29 |
