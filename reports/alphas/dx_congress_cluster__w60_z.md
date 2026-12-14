# dx_congress_cluster__w60_z

Congress cluster: net number of member-days with reported purchases minus sales of the stock (periodic transaction reports, dated the session after filing) over w sessions; no leadership weight (no committee/leadership table) [w=60, z].

Family D, catalogue idea GV5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.37 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.32% |
| long leg / short leg excess return a year | 0.67% / -0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 70% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | -0.03 | -0.12 | 0.06 | 0.08 | -0.13 | -0.02 | -0.02 | -0.07 | 0.02 | 0.05 | 0.05 | 0.04 | -0.02 | 0.05 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.14 | -0.75% | 0.73% | 5.8% |
| 2 | -0.35 | 0.27 | -0.38% | 0.50% | 4.0% |
| 5 | -0.19 | 0.35 | -0.21% | 0.41% | 3.2% |
| 10 | -0.12 | 0.37 | -0.13% | 0.35% | 2.8% |
| 20 | -0.12 | 0.32 | -0.13% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | -0.01 | -0.04 | -0.02 | -0.04 | 0.00 | -0.03 | -0.02 | -0.04 | -0.07 | -0.04 | -0.03 | -0.05 | -0.05 | -0.01 | -0.03 | -0.03 | 0.01 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | -0.62 | -0.28 | -0.78 |
| 2015 | 0.04 | 0.51 | -0.10 |
| 2016 | 0.15 | -0.10 | -0.60 |
| 2017 | -0.03 | 1.51 | 0.83 |
| 2018 | -0.19 | -0.14 | -0.72 |
| 2019 | 0.08 | 1.09 | 0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.03 | 0.02 |
