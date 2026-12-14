# dx_gov_distress_score

Minus a severity-weighted, exponentially decayed (half-life w/2) count of warning filings (non-reliance 3, delisting notice 2, debt acceleration 2, late filing 2, auditor change 1, impairment 1, amended report 0.5), active when at least two distinct types fired in the last w sessions [w=252, rank].

Family D, catalogue idea EV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0104 / -2.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **0.55** |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 2.01% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year | 0.60% / 2.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.01 | -0.00 | -0.04 | -0.06 | 0.01 | 0.05 | 0.01 | 0.07 | 0.05 | -0.06 | 0.03 | -0.09 | 0.05 | 0.03 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.62 | 1.54% | 0.58% | 4.6% |
| 2 | 0.47 | 0.66 | 1.78% | 0.46% | 3.6% |
| 5 | 0.51 | 0.68 | 1.91% | 0.42% | 3.3% |
| 10 | 0.53 | 0.70 | 1.97% | 0.39% | 3.1% |
| 20 | 0.55 | 0.72 | 2.01% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.07 | 0.08 | 0.11 | 0.10 | 0.14 | 0.17 | 0.17 | 0.14 | 0.13 | 0.11 | 0.14 | 0.10 | 0.13 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.00 | 0.11 | -0.11 |
| 2013 | 0.22 | -1.03 | -1.23 |
| 2014 | 0.21 | 1.34 | 1.18 |
| 2015 | -0.38 | 0.40 | 0.25 |
| 2016 | 0.27 | 1.26 | 1.10 |
| 2017 | 0.59 | -0.03 | -0.23 |
| 2018 | 0.01 | 2.38 | 2.22 |
| 2019 | 0.18 | 0.60 | 0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.07 | 0.13 |
