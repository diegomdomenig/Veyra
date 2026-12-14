# dx_wiki_demand_trend

Consumer demand trend: mean log Wikipedia desktop views over w sessions minus the same a year earlier, consumer-facing SIC2 only [w=63, rank].

Family D, catalogue idea AT3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | -0.02% / 0.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 13% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | 0.00 | 0.01 | -0.02 | 0.01 | 0.07 | -0.05 | 0.17 | -0.01 | -0.14 | -0.03 | -0.06 | -0.06 | 0.09 | 0.07 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.02 | -0.83% | 0.57% | 4.5% |
| 2 | -0.23 | 0.00 | -0.60% | 0.38% | 3.0% |
| 5 | -0.23 | -0.02 | -0.60% | 0.34% | 2.7% |
| 10 | -0.22 | -0.02 | -0.58% | 0.31% | 2.5% |
| 20 | -0.20 | -0.01 | -0.52% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.28 | 0.30 | 0.30 | 0.32 | 0.33 | 0.34 | 0.33 | 0.34 | 0.33 | 0.32 | 0.32 | 0.33 | 0.32 | 0.34 | 0.34 | 0.35 | 0.34 | 0.34 | 0.34 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 1.06 | 1.41 | 1.20 |
| 2014 | 0.27 | 0.31 | 0.14 |
| 2015 | -1.08 | -1.66 | -1.88 |
| 2016 | 0.44 | 0.02 | -0.22 |
| 2017 | 0.91 | 0.63 | 0.40 |
| 2018 | 0.33 | -0.41 | -0.61 |
| 2019 | 0.15 | -0.24 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.55 | -0.22 | 0.24 |
