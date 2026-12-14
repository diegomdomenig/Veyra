# dx_fomc_constrained_lag__h3_z

After an FOMC statement: minus the statement-day 2-year yield change (standardised on pre-2012 statements, known the next session) x financial-constraint rank (small, levered, no dividend, low cash flow), held 3 sessions [h=3, z].

Family D, catalogue idea R3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -1.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | -0.09 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year | -0.76% / 0.57% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 9% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | 0.03 | -0.03 | 0.02 | 0.04 | 0.07 | -0.04 | 0.05 | -0.00 | -0.08 | 0.01 | -0.04 | 0.02 | 0.01 | 0.02 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | -0.00 | -0.78% | 0.75% | 6.0% |
| 2 | -0.52 | 0.08 | -0.89% | 0.78% | 6.2% |
| 5 | -0.48 | -0.02 | -1.02% | 0.72% | 5.7% |
| 10 | -0.47 | -0.09 | -1.09% | 0.63% | 5.0% |
| 20 | -0.68 | -0.34 | -1.60% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.45 | -0.26 | -0.25 | 0.02 | 0.39 | 0.37 | 0.18 | -0.45 | -0.46 | -0.01 | 0.23 | -0.05 | -0.20 | -0.16 | 0.17 | 0.39 | 0.27 | 0.21 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.69 | 0.73 | 0.24 |
| 2013 | 0.11 | -0.57 | -1.03 |
| 2014 | 0.71 | -1.69 | -2.08 |
| 2015 | 0.18 | -0.92 | -1.30 |
| 2016 | -1.18 | -0.82 | -1.09 |
| 2017 | -0.44 | 0.12 | -0.36 |
| 2018 | 0.11 | 1.24 | 0.91 |
| 2019 | -1.20 | 0.69 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.37 | -0.07 |
