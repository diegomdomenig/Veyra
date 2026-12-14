# rx_event_shock_tnic3_gap1

TNIC-3 peers: today's mean peer shock minus own residual return, names with a shocked peer (propagate the gap, 1 day).

Family B, catalogue idea B14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0164 |
| IC information ratio, annualised | 2.23 |
| IC t-stat (Newey-West, 10 lags) | 4.23 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 7.6% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year | 0.48% / -0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.14 | 0.00 | -0.09 | 0.06 | 0.07 | -0.15 | -0.19 | -0.00 | -0.09 | 0.04 | 0.09 | 0.05 | 0.08 | -0.03 | 0.09 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.81 | 0.28 | -19.97% | 21.72% | 172.4% |
| 2 | -0.50 | 0.31 | -0.75% | 0.96% | 7.6% |
| 5 | -0.58 | 0.02 | -0.93% | 0.71% | 5.6% |
| 10 | -0.70 | -0.21 | -1.22% | 0.60% | 4.7% |
| 20 | -0.74 | -0.32 | -1.38% | 0.54% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.64 | 0.75 | 0.12 | 0.16 | 0.23 | 0.02 | 0.16 | 0.27 | -0.06 | 0.02 | -0.04 | 0.49 | 0.92 | 0.03 | -0.33 | -0.22 | 0.30 | 0.18 | 0.87 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.72 | 2.48 | 1.62 |
| 2013 | 1.16 | 0.92 | 0.01 |
| 2014 | 2.78 | 0.13 | -0.75 |
| 2015 | 1.64 | -2.58 | -3.36 |
| 2016 | 0.54 | -0.09 | -0.80 |
| 2017 | 2.30 | 1.56 | 0.67 |
| 2018 | 2.83 | 1.00 | 0.10 |
| 2019 | 0.94 | -0.34 | -1.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 3.75 | 1.49 |
