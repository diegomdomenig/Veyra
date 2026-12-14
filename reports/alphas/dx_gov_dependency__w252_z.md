# dx_gov_dependency__w252_z

Government dependency: USAspending obligations known over the last w sessions (annualised) / TTM revenue [w=252, z].

Family D, catalogue idea GV3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0082 |
| IC information ratio, annualised | -1.36 |
| IC t-stat (Newey-West, 10 lags) | -3.78 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 68% |
| event IC (scored names only), mean / t-stat | -0.0076 / -3.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, best half-life | 0.47 |
| **Sharpe, net of 5 bps/side** | **0.31** |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 2.61% / -1.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.02 | 0.04 | 0.02 | -0.16 | 0.00 | 0.03 | -0.03 | 0.11 | 0.01 | 0.08 | -0.00 | 0.09 | -0.04 | 0.04 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.46 | 0.86% | 0.33% | 2.6% |
| 2 | 0.30 | 0.47 | 0.93% | 0.28% | 2.2% |
| 5 | 0.31 | 0.47 | 0.96% | 0.27% | 2.1% |
| 10 | 0.30 | 0.46 | 0.94% | 0.26% | 2.1% |
| 20 | 0.28 | 0.44 | 0.88% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.82 | -0.82 | -0.83 | -0.82 | -0.83 | -0.82 | -0.85 | -0.85 | -0.85 | -0.86 | -0.86 | -0.85 | -0.85 | -0.83 | -0.84 | -0.83 | -0.82 | -0.83 | -0.83 | -0.83 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.84 | -0.45 | -0.61 |
| 2013 | -0.78 | -0.36 | -0.55 |
| 2014 | -1.06 | -0.06 | -0.25 |
| 2015 | -1.33 | 1.33 | 1.17 |
| 2016 | 0.03 | 1.88 | 1.73 |
| 2017 | -1.43 | -0.59 | -0.79 |
| 2018 | -0.82 | 0.57 | 0.43 |
| 2019 | -0.36 | 0.76 | 0.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.70 | -0.95 | -0.80 |
