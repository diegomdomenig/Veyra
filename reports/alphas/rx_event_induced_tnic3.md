# rx_event_induced_tnic3

Names expected to announce within ~10 sessions: own market-adjusted return on sessions when TNIC-3 peers announced (last 5 sessions); the induced response continues.

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.02 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-0.61** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year | 0.06% / -0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 7% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.06 | 0.03 | 0.01 | 0.05 | 0.24 | 0.05 | 0.11 | 0.03 | -0.09 | -0.10 | -0.15 | -0.17 | 0.13 | 0.10 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.06 | -7.81% | 7.09% | 56.3% |
| 2 | -1.08 | -0.51 | -1.66% | 0.63% | 5.0% |
| 5 | -0.98 | -0.50 | -1.54% | 0.50% | 4.0% |
| 10 | -0.79 | -0.37 | -1.29% | 0.43% | 3.4% |
| 20 | -0.61 | -0.23 | -1.04% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.01 | 0.02 | -0.26 | -0.05 | -0.64 | -0.71 | -0.64 | -0.61 | -0.48 | -0.33 | -0.11 | -0.26 | -0.38 | 0.13 | 0.04 | 0.24 | 0.30 | 0.26 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.17 | -0.20 | -0.59 |
| 2013 | -1.56 | -3.03 | -3.41 |
| 2014 | -1.26 | -0.12 | -0.53 |
| 2015 | 0.24 | 1.22 | 0.83 |
| 2016 | 0.69 | -0.74 | -1.10 |
| 2017 | 0.04 | 0.09 | -0.33 |
| 2018 | 0.40 | 0.74 | 0.38 |
| 2019 | 0.14 | 0.08 | -0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.78 | 0.03 |
