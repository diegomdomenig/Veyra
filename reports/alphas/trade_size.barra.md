# trade_size.barra

Change in dollars per trade, 5-session over 252-session (falling = retail inflow).

Family G, catalogue idea G11; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, best half-life | -0.38 |
| **Sharpe, net of 5 bps/side** | **-1.00** |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -1.78% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year | -0.36% / -0.24% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.31 | -0.26 | -0.05 | 0.02 | 0.04 | 0.07 | 0.15 | -0.01 | 0.14 | -0.07 | 0.12 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | -0.34 | -5.00% | 4.18% | 33.2% |
| 2 | -1.95 | -0.53 | -3.39% | 2.22% | 17.6% |
| 5 | -1.45 | -0.48 | -2.58% | 1.47% | 11.7% |
| 10 | -1.16 | -0.42 | -2.08% | 1.08% | 8.6% |
| 20 | -1.00 | -0.38 | -1.78% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.14 | -0.05 | -0.05 | -0.03 | 0.04 | 0.10 | 0.15 | 0.15 | 0.16 | 0.16 | 0.18 | 0.20 | 0.22 | 0.19 | 0.18 | 0.18 | 0.21 | 0.23 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | -2.41 | -3.03 |
| 2013 | 0.56 | -0.31 | -1.07 |
| 2014 | 0.05 | 0.96 | 0.38 |
| 2015 | 0.73 | 0.08 | -0.49 |
| 2016 | -0.96 | -1.00 | -1.55 |
| 2017 | 0.03 | -0.78 | -1.48 |
| 2018 | 0.35 | 1.04 | 0.39 |
| 2019 | -0.33 | -0.60 | -1.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.11 | 0.06 |
