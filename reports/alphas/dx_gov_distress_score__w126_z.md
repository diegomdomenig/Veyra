# dx_gov_distress_score__w126_z

Minus a severity-weighted, exponentially decayed (half-life w/2) count of warning filings (non-reliance 3, delisting notice 2, debt acceleration 2, late filing 2, auditor change 1, impairment 1, amended report 0.5), active when at least two distinct types fired in the last w sessions [w=126, z].

Family D, catalogue idea EV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -0.74 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | 0.37 |
| **Sharpe, net of 5 bps/side** | **0.22** |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year | 0.32% / 1.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 48% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.00 | 0.02 | -0.02 | -0.06 | 0.04 | 0.08 | 0.02 | 0.04 | 0.05 | -0.12 | 0.05 | -0.12 | -0.02 | 0.04 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.15 | -0.23% | 0.60% | 4.8% |
| 2 | 0.18 | 0.33 | 0.93% | 0.52% | 4.1% |
| 5 | 0.17 | 0.31 | 0.87% | 0.48% | 3.8% |
| 10 | 0.19 | 0.33 | 0.94% | 0.44% | 3.5% |
| 20 | 0.22 | 0.37 | 1.01% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.29 | -0.34 | -0.39 | -0.29 | -0.14 | -0.15 | -0.09 | -0.08 | -0.02 | 0.08 | 0.13 | 0.08 | 0.08 | 0.00 | -0.02 | 0.05 | 0.02 | 0.11 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.09 | -0.36 | -0.54 |
| 2013 | 0.09 | -1.20 | -1.37 |
| 2014 | -0.02 | 1.05 | 0.93 |
| 2015 | -1.15 | 0.71 | 0.59 |
| 2016 | 0.36 | 0.59 | 0.44 |
| 2017 | 0.54 | -1.08 | -1.25 |
| 2018 | 0.72 | 2.22 | 2.07 |
| 2019 | 1.01 | 0.27 | 0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.21 | -0.37 |
