# dx_insider_sell_cluster_plain__w10_rank

Diagnostic of IN6: minus the number of officer/director non-plan sales of >= 20% of the direct holding over the last w sessions, without IN6's cross-sectional residualisation on the 126-session return rank (non-event names stay at 0) [w=10, rank].

Family D, catalogue idea IN6-diag; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.55 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | 0.74% / 0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.09 | -0.04 | -0.05 | 0.06 | 0.00 | -0.51 | -0.07 | -0.27 | -0.08 | 0.15 | 0.22 | 0.13 | 0.20 | -0.11 | 0.34 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.79 | -1.75% | 2.78% | 22.1% |
| 2 | -0.54 | 0.79 | -0.85% | 1.85% | 14.7% |
| 5 | -0.43 | 0.67 | -0.62% | 1.34% | 10.6% |
| 10 | -0.24 | 0.64 | -0.33% | 0.95% | 7.6% |
| 20 | -0.03 | 0.65 | -0.04% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.44 | 0.44 | 0.41 | 0.42 | 0.39 | 0.38 | 0.29 | 0.31 | 0.40 | 0.38 | 0.43 | 0.44 | 0.46 | 0.51 | 0.60 | 0.54 | 0.61 | 0.67 | 0.61 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.93 | 1.92 | 1.20 |
| 2013 | 1.39 | 1.19 | 0.29 |
| 2014 | 0.75 | 0.62 | -0.22 |
| 2015 | 0.80 | -0.25 | -0.87 |
| 2016 | -0.50 | 1.14 | 0.44 |
| 2017 | 0.22 | -2.08 | -2.78 |
| 2018 | 0.53 | 0.63 | -0.02 |
| 2019 | 0.68 | 1.81 | 1.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.73 | 0.57 |
