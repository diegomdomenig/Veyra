# dx_pt_rev_mom__w10_z

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=10, z].

Family D, catalogue idea AN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0114 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **0.42** |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year | 1.72% / 1.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.07 | -0.02 | 0.04 | 0.03 | 0.38 | 0.01 | 0.12 | 0.09 | -0.12 | -0.18 | -0.10 | -0.18 | 0.12 | 0.19 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.17 | -4.06% | 5.20% | 41.2% |
| 2 | -0.12 | 0.33 | -0.82% | 2.87% | 22.7% |
| 5 | 0.12 | 0.48 | 0.74% | 1.87% | 14.8% |
| 10 | 0.28 | 0.59 | 1.39% | 1.27% | 10.1% |
| 20 | 0.42 | 0.69 | 1.71% | 0.85% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.25 | -0.26 | -0.17 | -0.02 | -0.12 | -0.05 | 0.05 | 0.08 | -0.03 | -0.16 | -0.24 | -0.07 | -0.13 | -0.09 | 0.20 | 0.09 | -0.19 | -0.45 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | -0.12 | -0.56 |
| 2013 | 0.24 | 1.49 | 1.26 |
| 2014 | -0.10 | -0.29 | -0.57 |
| 2015 | -0.81 | 0.78 | 0.55 |
| 2016 | -0.13 | 2.11 | 1.84 |
| 2017 | -0.64 | 1.95 | 1.66 |
| 2018 | -0.09 | -0.61 | -0.91 |
| 2019 | 0.35 | -0.13 | -0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.01 | 0.01 |
