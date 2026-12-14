# dx_insider_sell_cluster_ev

IN6 with the 126-session-return part removed on the names with sales only (others 0): minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions [w=21, rank].

Family D, catalogue idea IN6b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.80 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.54 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 0.76% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.02 | 0.08 | -0.04 | 0.06 | 0.03 | 0.01 | -0.03 | -0.07 | 0.02 | -0.00 | 0.10 | -0.03 | 0.05 | 0.01 | 0.04 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | 0.70 | -1.71% | 2.36% | 18.7% |
| 2 | -1.01 | 0.33 | -1.29% | 1.45% | 11.5% |
| 5 | -0.85 | 0.24 | -1.03% | 1.07% | 8.5% |
| 10 | -0.56 | 0.36 | -0.64% | 0.80% | 6.4% |
| 20 | -0.22 | 0.54 | -0.24% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.46 | 0.42 | 0.43 | 0.41 | 0.36 | 0.33 | 0.40 | 0.35 | 0.39 | 0.33 | 0.36 | 0.43 | 0.41 | 0.47 | 0.51 | 0.52 | 0.57 | 0.55 | 0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.87 | 1.22 | 0.40 |
| 2013 | 0.74 | 1.75 | 0.90 |
| 2014 | 0.44 | 0.93 | 0.16 |
| 2015 | 1.06 | -0.14 | -0.84 |
| 2016 | -0.28 | 0.82 | 0.04 |
| 2017 | 0.15 | -2.45 | -3.31 |
| 2018 | 0.33 | 1.07 | 0.34 |
| 2019 | 0.71 | 0.93 | 0.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.55 | 0.35 |
