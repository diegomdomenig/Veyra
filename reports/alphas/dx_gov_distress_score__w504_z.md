# dx_gov_distress_score__w504_z

Minus a severity-weighted, exponentially decayed (half-life w/2) count of warning filings (non-reliance 3, delisting notice 2, debt acceleration 2, late filing 2, auditor change 1, impairment 1, amended report 0.5), active when at least two distinct types fired in the last w sessions [w=504, z].

Family D, catalogue idea EV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0039 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.51 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, best half-life | 0.93 |
| **Sharpe, net of 5 bps/side** | **0.71** |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 1.97% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | 0.29% / 2.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.05 | -0.00 | -0.05 | -0.09 | 0.04 | 0.05 | 0.01 | 0.07 | 0.08 | -0.16 | 0.08 | -0.17 | 0.03 | 0.08 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.70 | 0.95 | 1.98% | 0.43% | 3.4% |
| 2 | 0.71 | 0.93 | 1.97% | 0.36% | 2.8% |
| 5 | 0.70 | 0.91 | 1.93% | 0.33% | 2.7% |
| 10 | 0.70 | 0.90 | 1.92% | 0.32% | 2.6% |
| 20 | 0.71 | 0.91 | 1.93% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.22 | -0.22 | -0.22 | -0.22 | -0.21 | -0.20 | -0.20 | -0.20 | -0.21 | -0.20 | -0.19 | -0.19 | -0.21 | -0.20 | -0.21 | -0.18 | -0.19 | -0.19 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.89 | 0.70 | 0.40 |
| 2013 | 0.16 | -1.37 | -1.61 |
| 2014 | 0.07 | 0.62 | 0.37 |
| 2015 | -1.03 | 0.27 | 0.07 |
| 2016 | 0.25 | 2.16 | 1.96 |
| 2017 | 0.25 | 0.82 | 0.61 |
| 2018 | -0.07 | 2.89 | 2.68 |
| 2019 | -0.58 | 0.68 | 0.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.27 | -0.11 |
