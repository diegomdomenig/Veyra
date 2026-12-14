# dx_insider_sell_cluster_plain__w42_rank

Diagnostic of IN6: minus the number of officer/director non-plan sales of >= 20% of the direct holding over the last w sessions, without IN6's cross-sectional residualisation on the 126-session return rank (non-event names stay at 0) [w=42, rank].

Family D, catalogue idea IN6-diag; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.71% / -0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.08 | -0.03 | -0.04 | 0.03 | -0.01 | -0.54 | -0.04 | -0.31 | -0.07 | 0.17 | 0.24 | 0.14 | 0.21 | -0.09 | 0.37 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.80 | -0.20% | 0.89% | 7.1% |
| 2 | -0.20 | 0.56 | -0.24% | 0.67% | 5.3% |
| 5 | -0.20 | 0.46 | -0.25% | 0.57% | 4.5% |
| 10 | -0.11 | 0.47 | -0.14% | 0.48% | 3.8% |
| 20 | 0.01 | 0.51 | 0.01% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.09 | 0.10 | 0.08 | 0.07 | 0.05 | 0.06 | 0.07 | 0.10 | 0.10 | 0.14 | 0.12 | 0.12 | 0.12 | 0.12 | 0.10 | 0.12 | 0.11 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.07 | 1.28 | 0.79 |
| 2013 | 0.34 | 1.46 | 0.81 |
| 2014 | 0.47 | 1.01 | 0.44 |
| 2015 | 0.13 | -1.52 | -1.99 |
| 2016 | 0.01 | 1.91 | 1.35 |
| 2017 | -0.21 | -2.16 | -2.69 |
| 2018 | 0.32 | 0.96 | 0.47 |
| 2019 | 0.14 | 1.28 | 0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.21 | -0.03 |
