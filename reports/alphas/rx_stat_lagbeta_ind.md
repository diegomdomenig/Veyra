# rx_stat_lagbeta_ind

Industry lag beta: gamma of r_i,t on the SIC2 mean return at t-1 (contemporaneous partialled out, 252d) times today's industry return (propagate).

Family B, catalogue idea B2,B15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 3.92 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-2.39** |
| Sharpe, net, traded one session later | -2.84 |
| Sharpe, net of the cost model ($100M) | -3.55 |
| annual return, net of 5 bps | -3.92% |
| daily turnover | 26.2% |
| cost-model cost a year | 5.24% |
| long leg / short leg excess return a year | 0.42% / -0.76% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.04 | 0.05 | 0.03 | -0.05 | -0.03 | 0.04 | -0.11 | 0.02 | 0.00 | -0.04 | 0.11 | -0.01 | -0.03 | 0.03 | -2.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.92 | 1.45 | -13.51% | 15.38% | 122.1% |
| 2 | -5.51 | 1.02 | -9.01% | 10.42% | 82.7% |
| 5 | -3.90 | 0.54 | -6.32% | 6.94% | 55.1% |
| 10 | -3.03 | 0.13 | -4.92% | 4.88% | 38.7% |
| 20 | -2.39 | -0.23 | -3.92% | 3.30% | 26.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | -0.01 | -0.00 | -0.03 | -0.06 | -0.04 | -0.07 | 0.19 | 0.04 | -0.21 | -0.16 | 0.14 | -0.05 | -0.10 | -0.25 | 0.02 | -0.01 | -0.01 | -0.14 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | -0.51 | -2.84 |
| 2013 | 0.31 | 1.05 | -1.17 |
| 2014 | 0.32 | -1.58 | -4.11 |
| 2015 | 0.78 | 1.12 | -1.45 |
| 2016 | 0.49 | -0.05 | -1.68 |
| 2017 | 0.32 | -0.56 | -2.97 |
| 2018 | 0.71 | 1.02 | -1.25 |
| 2019 | 0.17 | -2.20 | -4.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.41 | 0.41 |
