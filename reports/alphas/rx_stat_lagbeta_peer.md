# rx_stat_lagbeta_peer

Lag beta on the correlation-peer basket (top 10 corr peers): gamma of r_i,t on the peer mean return at t-1 times the peer mean return today (propagate).

Family B, catalogue idea B2,B4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 3.86 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-2.67** |
| Sharpe, net, traded one session later | -2.87 |
| Sharpe, net of the cost model ($100M) | -3.97 |
| annual return, net of 5 bps | -3.83% |
| daily turnover | 26.8% |
| cost-model cost a year | 5.30% |
| long leg / short leg excess return a year | 0.42% / -0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | -0.07 | 0.03 | 0.07 | -0.03 | 0.02 | 0.17 | -0.03 | -0.03 | 0.02 | -0.05 | 0.08 | -0.06 | 0.02 | 0.05 | -2.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.16 | 0.99 | -14.65% | 15.64% | 124.1% |
| 2 | -6.93 | 0.62 | -9.76% | 10.37% | 82.3% |
| 5 | -4.83 | 0.32 | -6.75% | 6.95% | 55.2% |
| 10 | -3.54 | 0.13 | -5.00% | 4.93% | 39.2% |
| 20 | -2.67 | -0.14 | -3.83% | 3.38% | 26.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.04 | -0.07 | 0.01 | -0.02 | -0.08 | -0.02 | 0.12 | -0.01 | -0.14 | 0.02 | 0.06 | -0.01 | -0.01 | -0.11 | 0.03 | 0.04 | 0.04 | -0.10 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | -0.60 | -3.66 |
| 2013 | 0.45 | 0.46 | -2.34 |
| 2014 | 0.08 | 1.31 | -0.95 |
| 2015 | 0.31 | -0.59 | -3.51 |
| 2016 | 0.33 | 0.14 | -1.99 |
| 2017 | 0.17 | 0.34 | -2.53 |
| 2018 | 0.40 | -1.84 | -4.25 |
| 2019 | 0.68 | -0.17 | -2.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.15 | 0.23 |
