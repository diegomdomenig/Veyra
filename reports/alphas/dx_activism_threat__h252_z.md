# dx_activism_threat__h252_z

Activism threat: share of the top-10 business-text peers with a first-time activist 13D in the last 252 sessions x own vulnerability (book-to-price and low payout ranks) [h=252, z].

Family D, catalogue idea O16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | -0.40% / 1.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 55% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.05 | -0.06 | 0.03 | 0.00 | -0.08 | -0.01 | -0.01 | -0.02 | -0.06 | 0.02 | 0.08 | 0.01 | 0.00 | 0.03 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.19 | -0.39% | 0.50% | 4.0% |
| 2 | -0.13 | 0.22 | -0.24% | 0.39% | 3.1% |
| 5 | -0.04 | 0.28 | -0.08% | 0.35% | 2.7% |
| 10 | 0.03 | 0.34 | 0.05% | 0.32% | 2.5% |
| 20 | 0.11 | 0.40 | 0.19% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.10 | 0.11 | 0.11 | 0.13 | 0.13 | 0.15 | 0.16 | 0.18 | 0.17 | 0.20 | 0.19 | 0.19 | 0.17 | 0.15 | 0.17 | 0.15 | 0.13 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | 1.33 | 1.00 |
| 2013 | -0.27 | 1.17 | 0.85 |
| 2014 | 0.74 | 0.24 | -0.09 |
| 2015 | 0.10 | -0.99 | -1.25 |
| 2016 | 0.00 | 1.84 | 1.54 |
| 2017 | -0.51 | 0.08 | -0.23 |
| 2018 | 0.16 | 0.13 | -0.14 |
| 2019 | 0.46 | -0.18 | -0.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.09 | 0.20 |
