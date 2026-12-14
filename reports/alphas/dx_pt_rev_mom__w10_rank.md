# dx_pt_rev_mom__w10_rank

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=10, rank].

Family D, catalogue idea AN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **0.36** |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 7.2% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year | 1.59% / 0.97% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.06 | -0.02 | 0.04 | 0.03 | 0.36 | 0.01 | 0.12 | 0.09 | -0.12 | -0.17 | -0.10 | -0.18 | 0.11 | 0.18 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.07 | -4.96% | 5.24% | 41.6% |
| 2 | -0.20 | 0.28 | -1.38% | 3.03% | 24.1% |
| 5 | 0.05 | 0.44 | 0.31% | 1.98% | 15.7% |
| 10 | 0.23 | 0.57 | 1.11% | 1.35% | 10.7% |
| 20 | 0.36 | 0.65 | 1.41% | 0.90% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.25 | -0.28 | -0.10 | 0.02 | -0.17 | -0.04 | 0.07 | 0.10 | 0.00 | -0.03 | -0.26 | -0.12 | -0.14 | -0.19 | 0.31 | 0.08 | -0.28 | -0.47 | -0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | -0.30 | -0.87 |
| 2013 | 0.20 | 1.29 | 1.04 |
| 2014 | -0.18 | -0.14 | -0.43 |
| 2015 | -0.99 | 0.83 | 0.58 |
| 2016 | -0.06 | 2.00 | 1.70 |
| 2017 | -0.64 | 1.95 | 1.65 |
| 2018 | -0.37 | -0.56 | -0.88 |
| 2019 | 0.42 | -0.25 | -0.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.06 | -0.10 |
