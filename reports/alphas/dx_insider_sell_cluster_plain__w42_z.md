# dx_insider_sell_cluster_plain__w42_z

Diagnostic of IN6: minus the number of officer/director non-plan sales of >= 20% of the direct holding over the last w sessions, without IN6's cross-sectional residualisation on the 126-session return rank (non-event names stay at 0) [w=42, z].

Family D, catalogue idea IN6-diag; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.72% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.06 | -0.05 | -0.03 | 0.04 | -0.01 | -0.53 | -0.05 | -0.29 | -0.07 | 0.16 | 0.22 | 0.14 | 0.20 | -0.07 | 0.35 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.59 | -0.50% | 1.02% | 8.1% |
| 2 | -0.32 | 0.40 | -0.44% | 0.73% | 5.8% |
| 5 | -0.23 | 0.39 | -0.32% | 0.60% | 4.8% |
| 10 | -0.07 | 0.47 | -0.09% | 0.50% | 3.9% |
| 20 | 0.09 | 0.56 | 0.13% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.18 | 0.16 | 0.17 | 0.16 | 0.14 | 0.11 | 0.12 | 0.12 | 0.15 | 0.15 | 0.18 | 0.17 | 0.18 | 0.16 | 0.18 | 0.16 | 0.17 | 0.17 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | 1.52 | 1.07 |
| 2013 | 0.59 | 1.16 | 0.57 |
| 2014 | 0.43 | 0.93 | 0.41 |
| 2015 | 0.21 | -1.03 | -1.48 |
| 2016 | 0.02 | 1.52 | 0.99 |
| 2017 | -0.18 | -2.22 | -2.71 |
| 2018 | 0.25 | 1.12 | 0.69 |
| 2019 | 0.22 | 1.31 | 0.94 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.25 | 0.06 |
