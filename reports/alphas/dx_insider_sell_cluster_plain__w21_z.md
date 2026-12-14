# dx_insider_sell_cluster_plain__w21_z

Diagnostic of IN6: minus the number of officer/director non-plan sales of >= 20% of the direct holding over the last w sessions, without IN6's cross-sectional residualisation on the 126-session return rank (non-event names stay at 0) [w=21, z].

Family D, catalogue idea IN6-diag; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 0.81% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.07 | -0.05 | -0.03 | 0.05 | -0.01 | -0.52 | -0.06 | -0.27 | -0.06 | 0.15 | 0.22 | 0.14 | 0.19 | -0.09 | 0.33 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.74 | -0.96% | 1.76% | 14.0% |
| 2 | -0.56 | 0.45 | -0.80% | 1.19% | 9.4% |
| 5 | -0.52 | 0.32 | -0.73% | 0.94% | 7.5% |
| 10 | -0.36 | 0.33 | -0.51% | 0.73% | 5.8% |
| 20 | -0.14 | 0.43 | -0.19% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.39 | 0.38 | 0.42 | 0.44 | 0.39 | 0.35 | 0.39 | 0.36 | 0.36 | 0.34 | 0.37 | 0.38 | 0.36 | 0.39 | 0.43 | 0.40 | 0.45 | 0.43 | 0.46 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 1.57 | 1.03 |
| 2013 | 0.62 | 1.01 | 0.28 |
| 2014 | 0.44 | 0.40 | -0.25 |
| 2015 | 0.69 | -0.62 | -1.16 |
| 2016 | -0.39 | 1.01 | 0.41 |
| 2017 | 0.25 | -2.34 | -2.94 |
| 2018 | 0.21 | 0.70 | 0.17 |
| 2019 | 0.75 | 1.39 | 0.94 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.43 | 0.20 |
