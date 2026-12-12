# rx_event_shock_tnic3_gap1

TNIC-3 peers: today's mean peer shock minus own residual return, names with a shocked peer (propagate the gap, 1 day).

Family B, catalogue idea B14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0163 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 4.21 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 7.6% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year | 0.47% / -0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.14 | -0.00 | -0.09 | 0.06 | 0.07 | -0.15 | -0.19 | -0.00 | -0.09 | 0.04 | 0.09 | 0.05 | 0.08 | -0.03 | 0.09 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.80 | 0.24 | -20.23% | 21.72% | 172.4% |
| 2 | -0.50 | 0.31 | -0.75% | 0.96% | 7.6% |
| 5 | -0.59 | 0.00 | -0.95% | 0.71% | 5.6% |
| 10 | -0.71 | -0.23 | -1.24% | 0.60% | 4.7% |
| 20 | -0.76 | -0.34 | -1.41% | 0.54% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.63 | 0.73 | 0.11 | 0.17 | 0.24 | 0.00 | 0.17 | 0.27 | -0.06 | 0.02 | -0.04 | 0.48 | 0.92 | 0.03 | -0.33 | -0.22 | 0.31 | 0.18 | 0.88 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.72 | 2.48 | 1.62 |
| 2013 | 1.16 | 0.92 | 0.01 |
| 2014 | 2.78 | 0.13 | -0.75 |
| 2015 | 1.64 | -2.58 | -3.36 |
| 2016 | 0.50 | -0.07 | -0.77 |
| 2017 | 2.27 | 1.56 | 0.66 |
| 2018 | 2.83 | 1.00 | 0.10 |
| 2019 | 0.93 | -0.38 | -1.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 3.75 | 1.49 |
