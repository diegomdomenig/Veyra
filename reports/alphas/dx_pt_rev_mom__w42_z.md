# dx_pt_rev_mom__w42_z

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=42, z].

Family D, catalogue idea AN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -1.89 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0055 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **0.39** |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year | 1.90% / 0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.05 | 0.03 | -0.04 | -0.00 | 0.05 | 0.16 | -0.05 | 0.07 | 0.01 | -0.05 | -0.05 | -0.02 | -0.08 | -0.01 | 0.04 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.67 | -0.07% | 3.18% | 25.3% |
| 2 | 0.27 | 0.66 | 1.26% | 1.59% | 12.6% |
| 5 | 0.31 | 0.62 | 1.35% | 1.14% | 9.1% |
| 10 | 0.34 | 0.62 | 1.40% | 0.88% | 7.0% |
| 20 | 0.39 | 0.64 | 1.43% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.31 | -0.25 | -0.28 | -0.33 | -0.29 | -0.23 | -0.08 | -0.13 | -0.10 | -0.22 | -0.39 | -0.45 | -0.41 | -0.37 | -0.22 | -0.21 | -0.15 | -0.06 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | 1.02 | 0.58 |
| 2013 | -0.18 | 0.61 | 0.33 |
| 2014 | -0.63 | 1.20 | 0.93 |
| 2015 | -1.05 | 0.05 | -0.14 |
| 2016 | -0.02 | 1.53 | 1.30 |
| 2017 | -0.52 | 0.27 | 0.02 |
| 2018 | -1.57 | 0.21 | -0.08 |
| 2019 | 0.30 | 0.76 | 0.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.35 | -0.37 |
