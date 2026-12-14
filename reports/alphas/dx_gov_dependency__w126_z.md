# dx_gov_dependency__w126_z

Government dependency: USAspending obligations known over the last w sessions (annualised) / TTM revenue [w=126, z].

Family D, catalogue idea GV3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0077 |
| IC information ratio, annualised | -1.27 |
| IC t-stat (Newey-West, 10 lags) | -3.48 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | -0.0055 / -2.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 2.40% / -1.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.03 | 0.05 | 0.00 | -0.16 | -0.02 | 0.03 | -0.05 | 0.12 | 0.01 | 0.08 | 0.00 | 0.11 | -0.05 | 0.05 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.40 | 0.61% | 0.38% | 3.0% |
| 2 | 0.23 | 0.41 | 0.69% | 0.30% | 2.4% |
| 5 | 0.22 | 0.40 | 0.68% | 0.28% | 2.2% |
| 10 | 0.20 | 0.37 | 0.62% | 0.27% | 2.2% |
| 20 | 0.17 | 0.34 | 0.53% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.77 | -0.77 | -0.77 | -0.78 | -0.80 | -0.80 | -0.83 | -0.84 | -0.84 | -0.86 | -0.87 | -0.87 | -0.87 | -0.86 | -0.87 | -0.86 | -0.85 | -0.85 | -0.83 | -0.84 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.76 | -0.43 | -0.61 |
| 2013 | -0.67 | -0.30 | -0.51 |
| 2014 | -0.98 | -0.20 | -0.40 |
| 2015 | -1.28 | 0.69 | 0.49 |
| 2016 | 0.10 | 1.76 | 1.60 |
| 2017 | -1.40 | -0.14 | -0.36 |
| 2018 | -0.84 | 0.54 | 0.38 |
| 2019 | -0.34 | 0.85 | 0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | -0.87 | -0.78 |
