# dx_insider_sell_cluster__w42_z

Minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions, residualised each session on the rank of the 126-session return [w=42, z].

Family D, catalogue idea IN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, best half-life | 0.91 |
| **Sharpe, net of 5 bps/side** | **0.35** |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.84% / 0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | 0.05 | -0.01 | 0.10 | -0.01 | 0.16 | 0.02 | -0.07 | 0.04 | -0.05 | 0.01 | -0.07 | 0.01 | 0.04 | 0.08 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.71 | -0.60% | 1.17% | 9.3% |
| 2 | -0.31 | 0.56 | -0.36% | 0.77% | 6.1% |
| 5 | -0.15 | 0.59 | -0.17% | 0.62% | 4.9% |
| 10 | 0.10 | 0.74 | 0.11% | 0.51% | 4.0% |
| 20 | 0.35 | 0.91 | 0.40% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.36 | 0.34 | 0.34 | 0.34 | 0.32 | 0.29 | 0.29 | 0.29 | 0.32 | 0.32 | 0.36 | 0.35 | 0.35 | 0.34 | 0.35 | 0.33 | 0.34 | 0.35 | 0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | 1.56 | 0.96 |
| 2013 | 0.70 | 1.79 | 1.18 |
| 2014 | 0.56 | 1.44 | 0.85 |
| 2015 | 0.70 | 0.29 | -0.24 |
| 2016 | -0.10 | 0.60 | -0.00 |
| 2017 | 0.07 | -1.85 | -2.42 |
| 2018 | 0.51 | 2.10 | 1.54 |
| 2019 | 0.22 | 1.39 | 0.87 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.50 | 0.11 |
