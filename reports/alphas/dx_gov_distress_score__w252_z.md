# dx_gov_distress_score__w252_z

Minus a severity-weighted, exponentially decayed (half-life w/2) count of warning filings (non-reliance 3, delisting notice 2, debt acceleration 2, late filing 2, auditor change 1, impairment 1, amended report 0.5), active when at least two distinct types fired in the last w sessions [w=252, z].

Family D, catalogue idea EV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0071 / -1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **0.48** |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.78% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | 0.50% / 1.90% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.01 | 0.00 | -0.03 | -0.06 | 0.01 | 0.05 | 0.01 | 0.06 | 0.06 | -0.07 | 0.03 | -0.10 | 0.05 | 0.03 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.57 | 1.40% | 0.59% | 4.7% |
| 2 | 0.41 | 0.59 | 1.57% | 0.46% | 3.6% |
| 5 | 0.43 | 0.60 | 1.65% | 0.42% | 3.3% |
| 10 | 0.45 | 0.62 | 1.71% | 0.39% | 3.1% |
| 20 | 0.48 | 0.65 | 1.78% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | 0.03 | 0.02 | 0.00 | 0.01 | 0.02 | 0.04 | 0.06 | 0.06 | 0.09 | 0.12 | 0.12 | 0.09 | 0.08 | 0.06 | 0.09 | 0.05 | 0.08 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.94 | -0.06 | -0.27 |
| 2013 | 0.26 | -1.18 | -1.36 |
| 2014 | 0.18 | 1.30 | 1.15 |
| 2015 | -0.54 | 0.30 | 0.15 |
| 2016 | 0.17 | 1.27 | 1.10 |
| 2017 | 0.40 | -0.29 | -0.49 |
| 2018 | 0.17 | 2.48 | 2.31 |
| 2019 | 0.20 | 0.64 | 0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.03 | 0.09 |
