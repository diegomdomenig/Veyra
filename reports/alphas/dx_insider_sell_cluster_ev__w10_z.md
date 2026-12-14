# dx_insider_sell_cluster_ev__w10_z

IN6 with the 126-session-return part removed on the names with sales only (others 0): minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions [w=10, z].

Family D, catalogue idea IN6b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, best half-life | 0.62 |
| **Sharpe, net of 5 bps/side** | **-0.19** |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 5.5% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year | 0.79% / -0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.05 | 0.05 | -0.04 | 0.07 | 0.03 | -0.01 | -0.05 | -0.07 | 0.01 | -0.01 | 0.11 | -0.02 | 0.07 | -0.02 | 0.04 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | 0.65 | -2.57% | 3.45% | 27.4% |
| 2 | -0.93 | 0.52 | -1.49% | 2.07% | 16.4% |
| 5 | -0.82 | 0.40 | -1.14% | 1.45% | 11.5% |
| 10 | -0.58 | 0.45 | -0.71% | 1.01% | 8.0% |
| 20 | -0.19 | 0.62 | -0.22% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.58 | 0.53 | 0.56 | 0.54 | 0.46 | 0.45 | 0.34 | 0.32 | 0.42 | 0.41 | 0.47 | 0.46 | 0.48 | 0.59 | 0.62 | 0.51 | 0.49 | 0.67 | 0.59 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.90 | 1.24 | 0.33 |
| 2013 | 1.25 | 1.52 | 0.58 |
| 2014 | 0.88 | 0.41 | -0.36 |
| 2015 | 1.34 | 0.37 | -0.44 |
| 2016 | -0.32 | 0.64 | -0.13 |
| 2017 | 0.32 | -1.75 | -2.69 |
| 2018 | 0.60 | 1.07 | 0.31 |
| 2019 | 0.96 | 1.20 | 0.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.92 | 0.64 |
