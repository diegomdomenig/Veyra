# dx_pt_rev_mom__w10_z

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=10, z].

Family D, catalogue idea AN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.00 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | 0.37 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 0.20% / 0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 19% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.11 | -0.02 | 0.02 | 0.09 | 0.33 | -0.00 | 0.10 | 0.05 | -0.17 | -0.09 | -0.18 | -0.13 | 0.09 | 0.16 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.11 | -1.15% | 1.27% | 10.1% |
| 2 | 0.06 | 0.38 | 0.18% | 0.78% | 6.2% |
| 5 | 0.02 | 0.32 | 0.07% | 0.58% | 4.6% |
| 10 | 0.03 | 0.31 | 0.06% | 0.46% | 3.6% |
| 20 | 0.09 | 0.37 | 0.20% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.28 | -0.15 | -0.10 | -0.35 | -0.04 | -0.10 | 0.02 | -0.29 | -0.06 | -0.34 | -0.28 | -0.15 | -0.11 | -0.08 | -0.11 | -0.18 | -0.38 | -0.39 | -0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 0.35 | -0.08 |
| 2013 | -1.11 | 0.52 | 0.22 |
| 2014 | -1.78 | 0.24 | -0.04 |
| 2015 | -0.14 | -1.07 | -1.36 |
| 2016 | -0.87 | 0.25 | -0.00 |
| 2017 | 0.88 | 1.31 | 1.08 |
| 2018 | -0.52 | 0.94 | 0.70 |
| 2019 | 0.20 | 0.12 | -0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.29 | -0.10 |
