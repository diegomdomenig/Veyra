# dx_wiki_demand_trend__w126_z

Consumer demand trend: mean log Wikipedia desktop views over w sessions minus the same a year earlier, consumer-facing SIC2 only [w=126, z].

Family D, catalogue idea AT3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.27** |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | -1.16% / 0.74% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 13% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | 0.02 | -0.03 | 0.03 | 0.00 | 0.01 | -0.05 | 0.15 | -0.03 | -0.10 | -0.03 | -0.02 | -0.04 | 0.05 | 0.04 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.15 | -1.08% | 0.37% | 3.0% |
| 2 | -0.31 | -0.15 | -1.04% | 0.32% | 2.5% |
| 5 | -0.31 | -0.16 | -1.05% | 0.30% | 2.4% |
| 10 | -0.30 | -0.15 | -1.01% | 0.29% | 2.3% |
| 20 | -0.27 | -0.12 | -0.91% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.49 | 0.48 | 0.46 | 0.47 | 0.48 | 0.47 | 0.48 | 0.48 | 0.49 | 0.49 | 0.47 | 0.44 | 0.44 | 0.42 | 0.45 | 0.47 | 0.47 | 0.46 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 1.03 | 0.65 | 0.49 |
| 2014 | -0.03 | -0.51 | -0.66 |
| 2015 | -0.39 | -1.73 | -1.88 |
| 2016 | 0.46 | -0.11 | -0.29 |
| 2017 | 1.68 | 1.60 | 1.39 |
| 2018 | 0.42 | -0.80 | -0.97 |
| 2019 | 0.45 | 0.46 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.38 | 0.49 |
