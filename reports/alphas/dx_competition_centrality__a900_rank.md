# dx_competition_centrality__a900_rank

Competition centrality: log(1 + number of member firms whose latest 10-K (edges kept a days) names the firm as a competitor) [a=900, rank].

Family D, catalogue idea L7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.57 |
| **Sharpe, net of 5 bps/side** | **0.21** |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.75% / 0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.12 | -0.08 | -0.08 | 0.00 | 0.17 | -0.31 | -0.07 | -0.17 | -0.15 | 0.03 | 0.21 | 0.06 | 0.11 | -0.07 | 0.20 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.57 | 0.29% | 0.26% | 2.0% |
| 2 | 0.19 | 0.54 | 0.27% | 0.23% | 1.8% |
| 5 | 0.17 | 0.51 | 0.23% | 0.22% | 1.8% |
| 10 | 0.15 | 0.49 | 0.21% | 0.22% | 1.7% |
| 20 | 0.15 | 0.49 | 0.21% | 0.21% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.23 | 0.37 | 0.02 |
| 2013 | 0.54 | 2.11 | 1.72 |
| 2014 | 0.69 | 2.40 | 1.94 |
| 2015 | -0.02 | 0.62 | 0.21 |
| 2016 | -0.01 | 0.64 | 0.30 |
| 2017 | -0.22 | -0.31 | -0.68 |
| 2018 | -0.09 | 0.10 | -0.26 |
| 2019 | -0.04 | -0.48 | -0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.14 | 0.50 |
