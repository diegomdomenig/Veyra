# rx_stat_lagbeta_peer

Lag beta on the correlation-peer basket (top 10 corr peers): gamma of r_i,t on the peer mean return at t-1 times the peer mean return today (propagate).

Family B, catalogue idea B2,B4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 3.85 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-2.69** |
| Sharpe, net, traded one session later | -2.89 |
| Sharpe, net of the cost model ($100M) | -3.99 |
| annual return, net of 5 bps | -3.85% |
| daily turnover | 26.8% |
| cost-model cost a year | 5.30% |
| long leg / short leg excess return a year | 0.40% / -0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.07 | 0.03 | 0.07 | -0.03 | 0.03 | 0.17 | -0.03 | -0.03 | 0.02 | -0.05 | 0.08 | -0.06 | 0.02 | 0.05 | -2.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.13 | 0.99 | -14.64% | 15.64% | 124.1% |
| 2 | -6.90 | 0.64 | -9.72% | 10.37% | 82.3% |
| 5 | -4.81 | 0.35 | -6.72% | 6.95% | 55.2% |
| 10 | -3.54 | 0.14 | -4.99% | 4.93% | 39.2% |
| 20 | -2.69 | -0.15 | -3.85% | 3.38% | 26.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.04 | -0.06 | 0.02 | -0.02 | -0.08 | -0.02 | 0.12 | -0.01 | -0.14 | 0.02 | 0.06 | -0.00 | -0.01 | -0.12 | 0.03 | 0.05 | 0.04 | -0.10 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | -0.60 | -3.66 |
| 2013 | 0.45 | 0.46 | -2.34 |
| 2014 | 0.08 | 1.31 | -0.95 |
| 2015 | 0.31 | -0.59 | -3.51 |
| 2016 | 0.33 | 0.14 | -1.98 |
| 2017 | 0.16 | 0.23 | -2.67 |
| 2018 | 0.40 | -1.84 | -4.26 |
| 2019 | 0.70 | -0.20 | -2.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.15 | 0.24 |
