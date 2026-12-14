# dx_competition_centrality__a450_z

Competition centrality: log(1 + number of member firms whose latest 10-K (edges kept a days) names the firm as a competitor) [a=450, z].

Family D, catalogue idea L7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, best half-life | 0.61 |
| **Sharpe, net of 5 bps/side** | **0.25** |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.82% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.12 | -0.05 | -0.13 | 0.06 | 0.19 | -0.32 | -0.07 | -0.18 | -0.16 | 0.04 | 0.22 | 0.05 | 0.08 | -0.06 | 0.23 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.61 | 0.36% | 0.27% | 2.1% |
| 2 | 0.24 | 0.57 | 0.34% | 0.23% | 1.9% |
| 5 | 0.21 | 0.54 | 0.30% | 0.22% | 1.8% |
| 10 | 0.19 | 0.51 | 0.27% | 0.22% | 1.7% |
| 20 | 0.18 | 0.51 | 0.26% | 0.21% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.00 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | 0.27 | -0.07 |
| 2013 | 0.50 | 2.25 | 1.87 |
| 2014 | 0.53 | 1.89 | 1.45 |
| 2015 | -0.07 | 0.62 | 0.21 |
| 2016 | 0.08 | 1.15 | 0.79 |
| 2017 | -0.24 | -0.35 | -0.72 |
| 2018 | 0.03 | 0.59 | 0.24 |
| 2019 | -0.13 | -0.77 | -1.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.21 | 0.58 |
