# dx_fomc_constrained_lag__h10_z

After an FOMC statement: minus the statement-day 2-year yield change (standardised on pre-2012 statements, known the next session) x financial-constraint rank (small, levered, no dividend, low cash flow), held 10 sessions [h=10, z].

Family D, catalogue idea R3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.44 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year | -0.12% / 0.73% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 29% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.02 | -0.01 | 0.01 | 0.03 | 0.06 | -0.03 | 0.06 | -0.02 | -0.05 | 0.02 | -0.04 | 0.01 | -0.00 | 0.01 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | -0.19 | -1.06% | 0.82% | 6.5% |
| 2 | -0.56 | 0.10 | -0.94% | 0.85% | 6.7% |
| 5 | -0.40 | 0.23 | -0.68% | 0.81% | 6.5% |
| 10 | -0.33 | 0.24 | -0.60% | 0.80% | 6.4% |
| 20 | -0.16 | 0.27 | -0.36% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.18 | -0.11 | -0.06 | 0.05 | -0.02 | -0.02 | 0.00 | -0.10 | -0.02 | 0.05 | 0.09 | 0.15 | 0.14 | 0.18 | 0.42 | 0.35 | 0.33 | 0.29 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 0.82 | 0.27 |
| 2013 | 0.05 | -0.03 | -0.67 |
| 2014 | 0.30 | -0.74 | -1.17 |
| 2015 | -0.50 | -0.69 | -1.09 |
| 2016 | -1.25 | -0.52 | -0.80 |
| 2017 | 0.05 | 0.20 | -0.39 |
| 2018 | -0.08 | 1.83 | 1.53 |
| 2019 | -0.01 | 0.55 | 0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.03 | -0.16 |
