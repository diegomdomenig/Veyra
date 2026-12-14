# dx_insider_sell_cluster_plain__w10_z

Diagnostic of IN6: minus the number of officer/director non-plan sales of >= 20% of the direct holding over the last w sessions, without IN6's cross-sectional residualisation on the 126-session return rank (non-event names stay at 0) [w=10, z].

Family D, catalogue idea IN6-diag; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.33 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | 0.77% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.09 | -0.05 | -0.04 | 0.06 | -0.00 | -0.51 | -0.07 | -0.27 | -0.07 | 0.15 | 0.21 | 0.14 | 0.20 | -0.11 | 0.33 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.88 | -1.67% | 2.86% | 22.7% |
| 2 | -0.63 | 0.72 | -0.99% | 1.87% | 14.8% |
| 5 | -0.54 | 0.55 | -0.80% | 1.36% | 10.8% |
| 10 | -0.36 | 0.52 | -0.50% | 0.97% | 7.7% |
| 20 | -0.10 | 0.56 | -0.15% | 0.67% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.40 | 0.41 | 0.39 | 0.41 | 0.40 | 0.40 | 0.33 | 0.32 | 0.40 | 0.39 | 0.43 | 0.43 | 0.43 | 0.48 | 0.57 | 0.52 | 0.62 | 0.68 | 0.63 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.86 | 1.58 | 0.90 |
| 2013 | 1.33 | 1.11 | 0.23 |
| 2014 | 0.70 | 0.38 | -0.42 |
| 2015 | 0.82 | -0.22 | -0.86 |
| 2016 | -0.49 | 0.92 | 0.26 |
| 2017 | 0.21 | -1.97 | -2.68 |
| 2018 | 0.32 | 0.36 | -0.27 |
| 2019 | 0.73 | 1.91 | 1.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.69 | 0.53 |
