# dx_congress_cluster

Congress cluster: net number of member-days with reported purchases minus sales of the stock (periodic transaction reports, dated the session after filing) over w sessions; no leadership weight (no committee/leadership table) [w=60, rank].

Family D, catalogue idea GV5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.37 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.37 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.33% |
| long leg / short leg excess return a year | 0.60% / -0.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 70% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | -0.04 | -0.09 | 0.05 | 0.07 | -0.10 | -0.02 | 0.00 | -0.06 | 0.02 | 0.03 | 0.05 | 0.05 | -0.01 | 0.04 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.23 | -0.61% | 0.67% | 5.3% |
| 2 | -0.28 | 0.34 | -0.30% | 0.48% | 3.8% |
| 5 | -0.17 | 0.38 | -0.18% | 0.40% | 3.2% |
| 10 | -0.13 | 0.37 | -0.14% | 0.35% | 2.8% |
| 20 | -0.15 | 0.30 | -0.16% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.02 | 0.01 | -0.01 | 0.02 | 0.00 | 0.04 | 0.03 | 0.03 | 0.02 | 0.00 | 0.03 | 0.03 | 0.01 | -0.01 | 0.03 | 0.01 | 0.01 | 0.03 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | -0.55 | -0.20 | -0.70 |
| 2015 | 0.06 | 0.84 | 0.24 |
| 2016 | 0.11 | -0.17 | -0.66 |
| 2017 | -0.05 | 1.52 | 0.80 |
| 2018 | -0.14 | -0.15 | -0.78 |
| 2019 | 0.09 | 0.83 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.01 | 0.01 |
