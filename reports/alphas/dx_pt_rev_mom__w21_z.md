# dx_pt_rev_mom__w21_z

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=21, z].

Family D, catalogue idea AN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.55 |
| **Sharpe, net of 5 bps/side** | **0.29** |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | 1.39% / 0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.05 | 0.01 | 0.02 | 0.10 | 0.33 | -0.02 | 0.12 | 0.03 | -0.14 | -0.12 | -0.14 | -0.17 | 0.06 | 0.14 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.35 | -1.20% | 2.00% | 15.8% |
| 2 | -0.20 | 0.18 | -0.71% | 1.09% | 8.6% |
| 5 | -0.09 | 0.23 | -0.30% | 0.79% | 6.3% |
| 10 | 0.07 | 0.36 | 0.22% | 0.61% | 4.9% |
| 20 | 0.29 | 0.55 | 0.82% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.22 | -0.10 | -0.18 | -0.27 | -0.30 | -0.12 | -0.26 | -0.29 | -0.04 | -0.13 | -0.20 | -0.14 | -0.25 | -0.34 | -0.25 | -0.24 | -0.29 | -0.28 | -0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.59 | 0.78 | 0.36 |
| 2013 | 1.10 | 0.64 | 0.33 |
| 2014 | 0.44 | -0.84 | -1.04 |
| 2015 | -0.67 | 0.46 | 0.23 |
| 2016 | -0.14 | 2.17 | 1.92 |
| 2017 | -1.08 | 0.19 | -0.04 |
| 2018 | -1.24 | 0.04 | -0.24 |
| 2019 | 0.60 | 0.94 | 0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.09 | -0.31 |
