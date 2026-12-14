# dx_gov_dependency__w126_z

Government dependency: USAspending obligations known over the last w sessions (annualised) / TTM revenue [w=126, z].

Family D, catalogue idea GV3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0076 |
| IC information ratio, annualised | -1.30 |
| IC t-stat (Newey-West, 10 lags) | -3.58 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **0.16** |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 2.17% / -1.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | -0.03 | 0.05 | 0.00 | -0.16 | -0.04 | 0.02 | -0.06 | 0.13 | 0.02 | 0.09 | 0.00 | 0.11 | -0.05 | 0.05 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.35 | 0.37% | 0.39% | 3.1% |
| 2 | 0.16 | 0.35 | 0.45% | 0.30% | 2.4% |
| 5 | 0.15 | 0.33 | 0.43% | 0.28% | 2.2% |
| 10 | 0.12 | 0.30 | 0.33% | 0.27% | 2.1% |
| 20 | 0.08 | 0.26 | 0.22% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.76 | -0.76 | -0.76 | -0.76 | -0.79 | -0.79 | -0.82 | -0.83 | -0.83 | -0.85 | -0.86 | -0.86 | -0.85 | -0.84 | -0.84 | -0.83 | -0.82 | -0.82 | -0.81 | -0.81 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.65 | -0.56 | -0.75 |
| 2013 | -0.59 | -0.24 | -0.46 |
| 2014 | -0.98 | -0.31 | -0.54 |
| 2015 | -1.29 | 0.54 | 0.32 |
| 2016 | 0.04 | 1.56 | 1.39 |
| 2017 | -1.42 | -0.22 | -0.45 |
| 2018 | -0.82 | 0.55 | 0.38 |
| 2019 | -0.35 | 0.94 | 0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.68 | -0.83 | -0.76 |
