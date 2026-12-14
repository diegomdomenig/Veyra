# dx_gov_distress_score__w504_z

Minus a severity-weighted, exponentially decayed (half-life w/2) count of warning filings (non-reliance 3, delisting notice 2, debt acceleration 2, late filing 2, auditor change 1, impairment 1, amended report 0.5), active when at least two distinct types fired in the last w sessions [w=504, z].

Family D, catalogue idea EV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.31 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, best half-life | 0.99 |
| **Sharpe, net of 5 bps/side** | **0.77** |
| Sharpe, net, traded one session later | 0.78 |
| Sharpe, net of the cost model ($100M) | 0.66 |
| annual return, net of 5 bps | 2.07% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | 0.31% / 2.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.04 | 0.00 | -0.05 | -0.09 | 0.04 | 0.06 | 0.01 | 0.08 | 0.08 | -0.17 | 0.08 | -0.17 | 0.03 | 0.08 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.76 | 1.01 | 2.07% | 0.42% | 3.4% |
| 2 | 0.77 | 0.99 | 2.07% | 0.35% | 2.8% |
| 5 | 0.76 | 0.97 | 2.03% | 0.33% | 2.6% |
| 10 | 0.75 | 0.96 | 1.99% | 0.32% | 2.5% |
| 20 | 0.74 | 0.96 | 1.97% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.21 | -0.22 | -0.21 | -0.20 | -0.20 | -0.19 | -0.19 | -0.19 | -0.19 | -0.18 | -0.18 | -0.18 | -0.20 | -0.19 | -0.20 | -0.17 | -0.19 | -0.18 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.86 | 0.68 | 0.37 |
| 2013 | 0.12 | -1.33 | -1.58 |
| 2014 | 0.02 | 0.62 | 0.37 |
| 2015 | -0.98 | 0.39 | 0.19 |
| 2016 | 0.30 | 2.25 | 2.05 |
| 2017 | 0.27 | 1.14 | 0.94 |
| 2018 | -0.00 | 2.81 | 2.59 |
| 2019 | -0.66 | 0.59 | 0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.28 | -0.12 |
