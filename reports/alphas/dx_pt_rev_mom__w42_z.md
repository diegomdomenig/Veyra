# dx_pt_rev_mom__w42_z

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=42, z].

Family D, catalogue idea AN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -1.75 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, best half-life | 0.54 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year | 1.28% / 0.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | 0.03 | -0.03 | 0.03 | 0.13 | 0.22 | -0.03 | 0.10 | 0.00 | -0.09 | -0.11 | -0.06 | -0.15 | 0.01 | 0.08 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.83 | -0.29% | 2.94% | 23.3% |
| 2 | 0.17 | 0.64 | 0.61% | 1.36% | 10.8% |
| 5 | 0.10 | 0.47 | 0.34% | 0.96% | 7.6% |
| 10 | 0.14 | 0.46 | 0.46% | 0.74% | 5.9% |
| 20 | 0.26 | 0.54 | 0.76% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.21 | -0.21 | -0.23 | -0.37 | -0.29 | -0.28 | -0.16 | -0.31 | -0.29 | -0.37 | -0.38 | -0.40 | -0.29 | -0.37 | -0.22 | -0.27 | -0.14 | 0.07 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | 0.77 | 0.34 |
| 2013 | 0.01 | 0.63 | 0.34 |
| 2014 | -0.91 | 0.81 | 0.58 |
| 2015 | -1.86 | -0.24 | -0.51 |
| 2016 | 0.09 | 1.28 | 1.01 |
| 2017 | -0.96 | -0.10 | -0.37 |
| 2018 | -1.11 | 0.43 | 0.12 |
| 2019 | 0.10 | 0.76 | 0.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.37 | -0.43 |
