# dx_gov_distress_score__w504_rank

Minus a severity-weighted, exponentially decayed (half-life w/2) count of warning filings (non-reliance 3, delisting notice 2, debt acceleration 2, late filing 2, auditor change 1, impairment 1, amended report 0.5), active when at least two distinct types fired in the last w sessions [w=504, rank].

Family D, catalogue idea EV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.38 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, best half-life | 0.93 |
| **Sharpe, net of 5 bps/side** | **0.70** |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.59 |
| annual return, net of 5 bps | 1.79% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.24% / 2.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.03 | -0.01 | -0.07 | -0.09 | 0.04 | 0.05 | 0.01 | 0.08 | 0.08 | -0.16 | 0.08 | -0.16 | 0.02 | 0.08 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.69 | 0.95 | 1.80% | 0.41% | 3.3% |
| 2 | 0.70 | 0.93 | 1.79% | 0.34% | 2.7% |
| 5 | 0.69 | 0.91 | 1.75% | 0.32% | 2.6% |
| 10 | 0.67 | 0.90 | 1.71% | 0.31% | 2.5% |
| 20 | 0.67 | 0.89 | 1.68% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.21 | -0.21 | -0.20 | -0.19 | -0.19 | -0.18 | -0.17 | -0.17 | -0.18 | -0.17 | -0.16 | -0.16 | -0.18 | -0.18 | -0.19 | -0.15 | -0.17 | -0.16 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.85 | 0.58 | 0.28 |
| 2013 | -0.05 | -1.36 | -1.62 |
| 2014 | 0.11 | 0.39 | 0.11 |
| 2015 | -0.80 | 0.28 | 0.06 |
| 2016 | 0.32 | 1.91 | 1.71 |
| 2017 | 0.30 | 1.37 | 1.16 |
| 2018 | 0.00 | 2.79 | 2.56 |
| 2019 | -0.84 | 0.64 | 0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.28 | -0.19 |
