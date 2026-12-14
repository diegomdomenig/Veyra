# dx_pt_rev_mom__w42_rank

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=42, rank].

Family D, catalogue idea AN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.30 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.59 |
| **Sharpe, net of 5 bps/side** | **0.31** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year | 1.68% / 0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.05 | 0.03 | -0.03 | -0.01 | 0.05 | 0.15 | -0.05 | 0.06 | 0.02 | -0.05 | -0.05 | -0.02 | -0.07 | -0.01 | 0.04 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.00 | 0.81 | -0.00% | 3.41% | 27.1% |
| 2 | 0.27 | 0.75 | 1.16% | 1.81% | 14.3% |
| 5 | 0.28 | 0.65 | 1.13% | 1.27% | 10.0% |
| 10 | 0.27 | 0.58 | 1.02% | 0.96% | 7.7% |
| 20 | 0.31 | 0.59 | 1.05% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.21 | -0.11 | -0.26 | -0.32 | -0.38 | -0.24 | -0.09 | -0.18 | -0.16 | -0.27 | -0.44 | -0.44 | -0.35 | -0.38 | -0.26 | -0.33 | -0.18 | 0.00 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 0.90 | 0.35 |
| 2013 | -0.04 | 0.34 | 0.03 |
| 2014 | -0.51 | 1.33 | 1.03 |
| 2015 | -0.84 | 0.10 | -0.12 |
| 2016 | 0.22 | 1.72 | 1.45 |
| 2017 | -0.61 | 0.08 | -0.20 |
| 2018 | -1.34 | 0.11 | -0.22 |
| 2019 | 0.56 | 0.62 | 0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.26 | -0.22 |
