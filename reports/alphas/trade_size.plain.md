# trade_size.plain

Change in dollars per trade, 5-session over 252-session (falling = retail inflow).

Family G, catalogue idea G11; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 0.46% / 0.55% |
| beta to the equal-weighted market | -0.09 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.30 | -0.40 | -0.07 | 0.15 | 0.01 | 0.83 | 0.14 | 0.32 | 0.24 | -0.26 | 0.86 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.08 | -2.99% | 3.04% | 24.1% |
| 2 | -0.38 | 0.06 | -1.58% | 1.56% | 12.4% |
| 5 | -0.17 | 0.11 | -0.75% | 0.96% | 7.7% |
| 10 | -0.04 | 0.16 | -0.18% | 0.66% | 5.2% |
| 20 | 0.05 | 0.21 | 0.24% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.38 | 0.43 | 0.46 | 0.48 | 0.54 | 0.58 | 0.62 | 0.62 | 0.65 | 0.68 | 0.71 | 0.71 | 0.72 | 0.72 | 0.70 | 0.66 | 0.71 | 0.76 | 0.75 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.61 | -0.68 | -0.83 |
| 2013 | 1.01 | 1.09 | 0.87 |
| 2014 | 0.41 | 0.72 | 0.50 |
| 2015 | 2.18 | 1.49 | 1.36 |
| 2016 | -1.30 | -0.97 | -1.08 |
| 2017 | 0.28 | 0.51 | 0.29 |
| 2018 | 0.78 | 0.71 | 0.52 |
| 2019 | 0.00 | -0.30 | -0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.69 | 0.42 |
