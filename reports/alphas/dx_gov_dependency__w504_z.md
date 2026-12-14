# dx_gov_dependency__w504_z

Government dependency: USAspending obligations known over the last w sessions (annualised) / TTM revenue [w=504, z].

Family D, catalogue idea GV3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0077 |
| IC information ratio, annualised | -1.30 |
| IC t-stat (Newey-West, 10 lags) | -3.61 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 65% |
| event IC (scored names only), mean / t-stat | -0.0072 / -2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **0.20** |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 2.20% / -1.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.01 | 0.04 | 0.00 | -0.15 | -0.00 | 0.01 | -0.04 | 0.10 | 0.01 | 0.07 | -0.01 | 0.08 | -0.04 | 0.04 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.36 | 0.63% | 0.31% | 2.5% |
| 2 | 0.20 | 0.35 | 0.65% | 0.27% | 2.2% |
| 5 | 0.20 | 0.35 | 0.65% | 0.27% | 2.1% |
| 10 | 0.20 | 0.35 | 0.65% | 0.26% | 2.1% |
| 20 | 0.20 | 0.35 | 0.65% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.77 | -0.78 | -0.79 | -0.77 | -0.79 | -0.79 | -0.81 | -0.80 | -0.80 | -0.81 | -0.81 | -0.81 | -0.80 | -0.80 | -0.80 | -0.80 | -0.78 | -0.80 | -0.79 | -0.79 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.81 | -0.39 | -0.54 |
| 2013 | -0.84 | -0.31 | -0.49 |
| 2014 | -0.97 | -0.27 | -0.45 |
| 2015 | -1.38 | 1.25 | 1.08 |
| 2016 | 0.27 | 1.18 | 1.06 |
| 2017 | -1.34 | -0.76 | -0.96 |
| 2018 | -0.79 | 0.55 | 0.41 |
| 2019 | -0.32 | 0.74 | 0.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | -0.87 | -0.77 |
