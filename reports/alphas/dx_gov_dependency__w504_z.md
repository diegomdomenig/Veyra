# dx_gov_dependency__w504_z

Government dependency: USAspending obligations known over the last w sessions (annualised) / TTM revenue [w=504, z].

Family D, catalogue idea GV3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0078 |
| IC information ratio, annualised | -1.37 |
| IC t-stat (Newey-West, 10 lags) | -3.77 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 1.96% / -1.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.01 | 0.04 | 0.01 | -0.16 | -0.02 | 0.01 | -0.05 | 0.11 | 0.01 | 0.08 | -0.01 | 0.10 | -0.04 | 0.04 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.28 | 0.32% | 0.30% | 2.4% |
| 2 | 0.11 | 0.28 | 0.34% | 0.26% | 2.1% |
| 5 | 0.11 | 0.28 | 0.34% | 0.26% | 2.0% |
| 10 | 0.11 | 0.27 | 0.32% | 0.25% | 2.0% |
| 20 | 0.10 | 0.27 | 0.31% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.78 | -0.78 | -0.79 | -0.78 | -0.80 | -0.80 | -0.81 | -0.81 | -0.81 | -0.81 | -0.82 | -0.82 | -0.81 | -0.80 | -0.80 | -0.80 | -0.79 | -0.80 | -0.80 | -0.79 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.78 | -0.48 | -0.65 |
| 2013 | -0.88 | -0.46 | -0.66 |
| 2014 | -1.01 | -0.42 | -0.61 |
| 2015 | -1.30 | 1.04 | 0.86 |
| 2016 | 0.15 | 1.15 | 1.01 |
| 2017 | -1.32 | -0.80 | -1.01 |
| 2018 | -0.76 | 0.61 | 0.45 |
| 2019 | -0.34 | 0.80 | 0.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.68 | -0.87 | -0.78 |
