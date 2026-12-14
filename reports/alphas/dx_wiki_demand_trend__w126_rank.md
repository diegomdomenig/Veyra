# dx_wiki_demand_trend__w126_rank

Consumer demand trend: mean log Wikipedia desktop views over w sessions minus the same a year earlier, consumer-facing SIC2 only [w=126, rank].

Family D, catalogue idea AT3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | -0.17% / 0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 13% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | 0.01 | -0.00 | -0.02 | 0.01 | 0.05 | -0.05 | 0.17 | -0.01 | -0.13 | -0.03 | -0.07 | -0.05 | 0.08 | 0.06 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.15 | -0.25% | 0.42% | 3.3% |
| 2 | -0.03 | 0.17 | -0.08% | 0.30% | 2.4% |
| 5 | -0.03 | 0.16 | -0.08% | 0.28% | 2.2% |
| 10 | -0.04 | 0.15 | -0.10% | 0.27% | 2.1% |
| 20 | -0.03 | 0.15 | -0.08% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.43 | 0.42 | 0.41 | 0.41 | 0.41 | 0.41 | 0.43 | 0.43 | 0.43 | 0.43 | 0.43 | 0.39 | 0.40 | 0.40 | 0.42 | 0.42 | 0.43 | 0.43 | 0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 1.47 | 2.27 | 2.05 |
| 2014 | -0.08 | 0.25 | 0.07 |
| 2015 | -0.93 | -1.66 | -1.89 |
| 2016 | 0.65 | 0.30 | 0.05 |
| 2017 | 1.47 | 1.07 | 0.83 |
| 2018 | 0.35 | -0.42 | -0.63 |
| 2019 | 0.26 | -0.05 | -0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.20 | 0.43 |
