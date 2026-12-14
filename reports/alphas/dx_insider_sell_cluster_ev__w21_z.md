# dx_insider_sell_cluster_ev__w21_z

IN6 with the 126-session-return part removed on the names with sales only (others 0): minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions [w=21, z].

Family D, catalogue idea IN6b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.02 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.85% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.03 | 0.07 | -0.02 | 0.07 | 0.01 | 0.02 | -0.05 | -0.08 | 0.02 | -0.04 | 0.10 | -0.04 | 0.06 | -0.00 | 0.04 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 0.59 | -1.57% | 2.16% | 17.1% |
| 2 | -0.92 | 0.22 | -1.27% | 1.32% | 10.5% |
| 5 | -0.83 | 0.11 | -1.10% | 1.00% | 8.0% |
| 10 | -0.60 | 0.21 | -0.75% | 0.76% | 6.0% |
| 20 | -0.26 | 0.42 | -0.30% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.54 | 0.47 | 0.50 | 0.50 | 0.48 | 0.43 | 0.46 | 0.46 | 0.45 | 0.42 | 0.46 | 0.46 | 0.44 | 0.46 | 0.49 | 0.46 | 0.49 | 0.48 | 0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.78 | 1.17 | 0.45 |
| 2013 | 0.75 | 1.53 | 0.74 |
| 2014 | 0.39 | 0.43 | -0.25 |
| 2015 | 1.20 | -0.11 | -0.75 |
| 2016 | -0.37 | 0.74 | 0.03 |
| 2017 | 0.40 | -2.41 | -3.13 |
| 2018 | 0.28 | 1.21 | 0.55 |
| 2019 | 1.05 | 0.81 | 0.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.58 | 0.40 |
