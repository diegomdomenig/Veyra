# dx_pt_rev_mom__w21_z

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=21, z].

Family D, catalogue idea AN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -1.91 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0131 / 1.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.99 |
| **Sharpe, net of 5 bps/side** | **0.73** |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 2.76% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year | 2.78% / 0.99% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | 0.06 | -0.03 | 0.03 | 0.04 | 0.35 | 0.00 | 0.13 | 0.07 | -0.10 | -0.15 | -0.09 | -0.17 | 0.07 | 0.15 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.56 | -0.63% | 3.96% | 31.4% |
| 2 | 0.21 | 0.61 | 1.24% | 2.08% | 16.5% |
| 5 | 0.52 | 0.84 | 2.71% | 1.45% | 11.5% |
| 10 | 0.66 | 0.95 | 2.96% | 1.05% | 8.4% |
| 20 | 0.73 | 0.99 | 2.76% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.32 | -0.35 | -0.43 | -0.35 | -0.29 | -0.15 | -0.24 | -0.31 | -0.29 | -0.25 | -0.25 | -0.42 | -0.51 | -0.46 | -0.37 | -0.30 | -0.30 | -0.34 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.89 | 0.44 | 0.03 |
| 2013 | 0.32 | 1.76 | 1.51 |
| 2014 | -0.31 | -0.36 | -0.63 |
| 2015 | -0.55 | 1.05 | 0.84 |
| 2016 | -0.90 | 2.39 | 2.13 |
| 2017 | -1.23 | 1.83 | 1.57 |
| 2018 | -0.77 | -0.05 | -0.34 |
| 2019 | -0.59 | 0.39 | 0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.38 | -0.31 |
