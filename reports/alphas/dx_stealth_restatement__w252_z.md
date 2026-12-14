# dx_stealth_restatement__w252_z

Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest revision per item and filing over assets; downward revisions counted 1.25x, upward -0.25x), summed over filings known in the last w sessions (negative = revised) [w=252, z].

Family D, catalogue idea FB4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0034 / -1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | -0.16% / 1.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.11 | -0.03 | -0.02 | -0.04 | -0.14 | 0.02 | -0.14 | 0.00 | 0.08 | -0.02 | 0.16 | -0.07 | -0.12 | 0.09 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.44 | 0.66% | 0.43% | 3.4% |
| 2 | 0.21 | 0.40 | 0.62% | 0.35% | 2.8% |
| 5 | 0.23 | 0.42 | 0.70% | 0.33% | 2.6% |
| 10 | 0.25 | 0.44 | 0.76% | 0.31% | 2.5% |
| 20 | 0.26 | 0.44 | 0.75% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.13 | -0.14 | -0.12 | -0.12 | -0.14 | -0.14 | -0.12 | -0.11 | -0.11 | -0.10 | -0.08 | -0.09 | -0.13 | -0.11 | -0.12 | -0.11 | -0.12 | -0.12 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.30 | 1.42 | 1.21 |
| 2013 | -0.13 | -1.15 | -1.39 |
| 2014 | -0.20 | 0.96 | 0.73 |
| 2015 | -0.36 | 0.43 | 0.28 |
| 2016 | -0.41 | 1.68 | 1.52 |
| 2017 | 0.04 | 0.04 | -0.19 |
| 2018 | -0.07 | 0.06 | -0.19 |
| 2019 | 0.32 | -0.69 | -0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.09 | -0.19 |
