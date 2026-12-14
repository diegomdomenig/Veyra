# dx_insider_sell_cluster_plain

Diagnostic of IN6: minus the number of officer/director non-plan sales of >= 20% of the direct holding over the last w sessions, without IN6's cross-sectional residualisation on the 126-session return rank (non-event names stay at 0) [w=21, rank].

Family D, catalogue idea IN6-diag; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.80 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, best half-life | 0.52 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.77% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.08 | -0.03 | -0.05 | 0.05 | -0.01 | -0.53 | -0.06 | -0.29 | -0.06 | 0.15 | 0.24 | 0.13 | 0.20 | -0.10 | 0.35 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.96 | -0.60% | 1.66% | 13.2% |
| 2 | -0.35 | 0.70 | -0.47% | 1.16% | 9.2% |
| 5 | -0.33 | 0.56 | -0.43% | 0.92% | 7.3% |
| 10 | -0.22 | 0.52 | -0.29% | 0.71% | 5.7% |
| 20 | -0.07 | 0.52 | -0.10% | 0.54% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.35 | 0.34 | 0.37 | 0.40 | 0.35 | 0.31 | 0.35 | 0.33 | 0.34 | 0.31 | 0.34 | 0.36 | 0.34 | 0.37 | 0.43 | 0.40 | 0.46 | 0.45 | 0.46 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 1.64 | 1.04 |
| 2013 | 0.66 | 1.26 | 0.47 |
| 2014 | 0.43 | 0.71 | -0.02 |
| 2015 | 0.60 | -0.70 | -1.25 |
| 2016 | -0.36 | 1.42 | 0.79 |
| 2017 | 0.10 | -2.39 | -3.02 |
| 2018 | 0.22 | 0.78 | 0.20 |
| 2019 | 0.67 | 1.39 | 0.93 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.41 | 0.19 |
