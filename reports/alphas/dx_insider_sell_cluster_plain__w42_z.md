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
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.54 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.71% / 0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.06 | -0.05 | -0.03 | 0.04 | -0.01 | -0.53 | -0.05 | -0.29 | -0.07 | 0.15 | 0.22 | 0.14 | 0.20 | -0.07 | 0.34 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.57 | -0.51% | 1.02% | 8.1% |
| 2 | -0.33 | 0.39 | -0.45% | 0.73% | 5.8% |
| 5 | -0.24 | 0.37 | -0.34% | 0.60% | 4.8% |
| 10 | -0.08 | 0.46 | -0.11% | 0.50% | 3.9% |
| 20 | 0.08 | 0.54 | 0.11% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.18 | 0.16 | 0.17 | 0.15 | 0.14 | 0.10 | 0.11 | 0.11 | 0.15 | 0.15 | 0.18 | 0.16 | 0.18 | 0.16 | 0.18 | 0.16 | 0.17 | 0.17 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | 1.54 | 1.10 |
| 2013 | 0.59 | 1.15 | 0.56 |
| 2014 | 0.44 | 0.92 | 0.39 |
| 2015 | 0.21 | -1.00 | -1.45 |
| 2016 | 0.02 | 1.45 | 0.92 |
| 2017 | -0.18 | -2.23 | -2.72 |
| 2018 | 0.26 | 1.08 | 0.65 |
| 2019 | 0.22 | 1.26 | 0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.25 | 0.06 |
