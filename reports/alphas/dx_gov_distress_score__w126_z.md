# dx_gov_distress_score__w126_z

Minus a severity-weighted, exponentially decayed (half-life w/2) count of warning filings (non-reliance 3, delisting notice 2, debt acceleration 2, late filing 2, auditor change 1, impairment 1, amended report 0.5), active when at least two distinct types fired in the last w sessions [w=126, z].

Family D, catalogue idea EV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.04 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0036 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **0.13** |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | 0.08% / 1.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.01 | -0.00 | -0.01 | -0.05 | 0.06 | 0.05 | 0.02 | 0.02 | -0.00 | -0.08 | 0.03 | -0.09 | 0.05 | 0.02 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.06 | -0.76% | 0.87% | 6.9% |
| 2 | -0.13 | 0.02 | -0.76% | 0.65% | 5.2% |
| 5 | -0.10 | 0.04 | -0.56% | 0.56% | 4.5% |
| 10 | -0.02 | 0.12 | -0.10% | 0.51% | 4.0% |
| 20 | 0.13 | 0.27 | 0.69% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.18 | -0.18 | -0.17 | -0.23 | -0.21 | -0.21 | -0.20 | -0.22 | -0.18 | -0.14 | -0.06 | -0.10 | -0.11 | -0.15 | -0.12 | -0.05 | -0.08 | -0.04 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.02 | -0.49 | -0.67 |
| 2013 | -0.20 | -1.20 | -1.36 |
| 2014 | -0.33 | 1.44 | 1.30 |
| 2015 | -0.65 | 1.00 | 0.91 |
| 2016 | -0.43 | 0.29 | 0.15 |
| 2017 | 0.09 | -1.49 | -1.65 |
| 2018 | 0.57 | 1.46 | 1.32 |
| 2019 | 0.16 | 0.04 | -0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.24 | -0.17 |
