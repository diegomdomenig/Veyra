# rx_stat_lagbeta_mkt

Dimson lag beta on the market: gamma of r_i,t on the EW market at t-1 (252d, contemporaneous partialled out) times today's market return (propagate).

Family B, catalogue idea B2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.19 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, best half-life | -0.44 |
| **Sharpe, net of 5 bps/side** | **-1.96** |
| Sharpe, net, traded one session later | -2.08 |
| Sharpe, net of the cost model ($100M) | -3.43 |
| annual return, net of 5 bps | -4.18% |
| daily turnover | 23.8% |
| cost-model cost a year | 6.39% |
| long leg / short leg excess return a year | -0.84% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.05 | -0.00 | -0.01 | -0.01 | -0.05 | 0.02 | -0.11 | 0.02 | 0.00 | 0.02 | 0.09 | 0.04 | -0.03 | 0.02 | -1.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.85 | 0.60 | -12.16% | 13.09% | 103.9% |
| 2 | -4.33 | 0.24 | -9.20% | 9.45% | 75.0% |
| 5 | -3.16 | -0.04 | -6.75% | 6.41% | 50.9% |
| 10 | -2.23 | -0.11 | -4.80% | 4.31% | 34.2% |
| 20 | -1.96 | -0.44 | -4.18% | 2.99% | 23.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | -0.10 | -0.04 | -0.05 | 0.03 | -0.32 | 0.00 | 0.09 | 0.01 | -0.03 | -0.13 | -0.00 | -0.10 | 0.06 | -0.22 | 0.07 | -0.09 | -0.09 | -0.22 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.52 | -1.11 | -3.01 |
| 2013 | 0.42 | 2.03 | 0.86 |
| 2014 | 0.42 | -0.80 | -2.30 |
| 2015 | 0.46 | 0.27 | -2.10 |
| 2016 | 0.06 | -1.02 | -2.47 |
| 2017 | 0.51 | -0.13 | -1.39 |
| 2018 | 0.84 | -1.52 | -2.41 |
| 2019 | -0.19 | -0.79 | -2.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.28 | 0.35 |
