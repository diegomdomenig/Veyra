# rx_sim_txt_leadlag_id

10-K business-text peers (top 10): peer intraday (open-to-close) residual return of the day (propagation).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.53 |
| Sharpe, gross, best half-life | 0.81 |
| **Sharpe, net of 5 bps/side** | **-0.72** |
| Sharpe, net, traded one session later | -1.13 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -1.71% |
| daily turnover | 26.9% |
| cost-model cost a year | 5.24% |
| long leg / short leg excess return a year | 1.38% / 0.55% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.19 | -0.02 | 0.05 | 0.03 | -0.08 | 0.24 | 0.34 | 0.07 | 0.07 | -0.07 | -0.12 | -0.10 | -0.10 | 0.07 | 0.20 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.03 | 1.53 | -14.04% | 17.36% | 137.8% |
| 2 | -3.19 | 1.16 | -7.34% | 9.75% | 77.4% |
| 5 | -2.11 | 0.85 | -4.86% | 6.57% | 52.1% |
| 10 | -1.40 | 0.75 | -3.26% | 4.75% | 37.7% |
| 20 | -0.72 | 0.81 | -1.71% | 3.39% | 26.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.12 | -0.18 | -0.10 | 0.18 | -0.14 | 0.06 | -0.11 | 0.01 | 0.23 | -0.06 | -0.08 | 0.06 | -0.08 | 0.04 | 0.19 | -0.02 | 0.09 | 0.18 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | 1.58 | -0.33 |
| 2013 | 1.19 | 1.05 | -1.19 |
| 2014 | 0.10 | 0.94 | -0.40 |
| 2015 | 0.08 | 0.88 | -0.50 |
| 2016 | -0.36 | 0.99 | -0.36 |
| 2017 | 0.38 | 0.79 | -0.77 |
| 2018 | -0.02 | 1.67 | 0.18 |
| 2019 | 0.20 | -1.14 | -2.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.02 | 0.11 |
