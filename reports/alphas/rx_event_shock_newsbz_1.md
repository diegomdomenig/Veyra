# rx_event_shock_newsbz_1

News co-mention peers: today's mean peer shock, names with a shocked peer, market neutral (propagate, 1 day).

Family B, catalogue idea B14; neutralisation: market+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.13 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, best half-life | -0.10 |
| **Sharpe, net of 5 bps/side** | **-0.52** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year | -0.16% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 8% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | 0.03 | 0.00 | 0.01 | -0.02 | 0.14 | -0.02 | 0.10 | -0.01 | -0.01 | -0.12 | -0.08 | -0.12 | 0.03 | 0.04 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.49 | 0.54 | -19.76% | 22.59% | 179.3% |
| 2 | -1.22 | -0.40 | -1.80% | 0.96% | 7.6% |
| 5 | -0.84 | -0.22 | -1.33% | 0.73% | 5.8% |
| 10 | -0.62 | -0.12 | -1.06% | 0.61% | 4.8% |
| 20 | -0.52 | -0.10 | -0.96% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | -0.23 | -0.34 | -0.24 | 0.36 | -0.45 | -0.04 | 0.61 | 0.16 | -0.29 | -0.40 | -0.07 | -0.66 | -0.10 | 0.27 | -0.92 | -0.48 | 0.07 | 0.37 | -0.50 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.34 | -1.75 | -2.25 |
| 2013 | 1.69 | 0.97 | 0.48 |
| 2014 | 0.25 | 0.19 | -0.25 |
| 2015 | -2.20 | 0.61 | 0.24 |
| 2016 | -0.60 | -0.13 | -0.53 |
| 2017 | 2.15 | -1.95 | -2.43 |
| 2018 | -0.64 | -0.24 | -0.68 |
| 2019 | 2.40 | 1.04 | 0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.96 | 1.34 | 0.31 |
