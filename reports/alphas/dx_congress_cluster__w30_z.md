# dx_congress_cluster__w30_z

Congress cluster: net number of member-days with reported purchases minus sales of the stock (periodic transaction reports, dated the session after filing) over w sessions; no leadership weight (no committee/leadership table) [w=30, z].

Family D, catalogue idea GV5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.52 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.56 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **-0.18** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.38% |
| long leg / short leg excess return a year | 0.72% / -0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 70% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.04 | -0.02 | -0.11 | 0.06 | 0.08 | -0.09 | -0.01 | -0.01 | -0.08 | 0.03 | 0.03 | 0.04 | 0.02 | -0.00 | 0.04 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | -0.18 | -1.54% | 1.14% | 9.1% |
| 2 | -0.85 | -0.06 | -1.03% | 0.78% | 6.2% |
| 5 | -0.61 | 0.06 | -0.73% | 0.63% | 5.0% |
| 10 | -0.38 | 0.21 | -0.44% | 0.52% | 4.1% |
| 20 | -0.18 | 0.33 | -0.20% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.19 | -0.19 | -0.23 | -0.20 | -0.17 | -0.21 | -0.30 | -0.28 | -0.25 | -0.21 | -0.15 | -0.09 | -0.01 | -0.08 | -0.07 | -0.09 | -0.01 | 0.06 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | -1.00 | -0.21 | -0.71 |
| 2015 | -0.23 | 0.79 | 0.12 |
| 2016 | 0.24 | -0.70 | -1.23 |
| 2017 | -0.38 | 1.56 | 0.88 |
| 2018 | -0.18 | 0.32 | -0.30 |
| 2019 | -0.04 | 0.75 | 0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.20 | -0.20 |
