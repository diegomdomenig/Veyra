# dx_gov_dependency__w126_rank

Government dependency: USAspending obligations known over the last w sessions (annualised) / TTM revenue [w=126, rank].

Family D, catalogue idea GV3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -1.15 |
| IC t-stat (Newey-West, 10 lags) | -3.29 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, best half-life | -0.17 |
| **Sharpe, net of 5 bps/side** | **-0.53** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.29% |
| long leg / short leg excess return a year | 0.81% / -1.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.12 | 0.04 | 0.01 | -0.22 | -0.34 | -0.04 | -0.26 | 0.11 | 0.14 | 0.27 | 0.17 | 0.29 | -0.14 | 0.25 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.15 | -0.75% | 0.29% | 2.3% |
| 2 | -0.53 | -0.17 | -0.72% | 0.24% | 1.9% |
| 5 | -0.56 | -0.21 | -0.76% | 0.23% | 1.8% |
| 10 | -0.60 | -0.25 | -0.81% | 0.22% | 1.8% |
| 20 | -0.64 | -0.29 | -0.87% | 0.22% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.34 | -0.33 | -0.34 | -0.35 | -0.35 | -0.36 | -0.37 | -0.37 | -0.38 | -0.38 | -0.37 | -0.36 | -0.36 | -0.35 | -0.35 | -0.36 | -0.37 | -0.37 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | -0.61 | -0.98 |
| 2013 | -0.24 | -0.65 | -1.02 |
| 2014 | -0.51 | -0.85 | -1.26 |
| 2015 | -0.61 | -0.65 | -1.00 |
| 2016 | -0.15 | 0.72 | 0.40 |
| 2017 | -0.50 | -0.31 | -0.66 |
| 2018 | -0.29 | 0.01 | -0.33 |
| 2019 | -0.12 | 0.83 | 0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.50 | -0.20 | -0.36 |
