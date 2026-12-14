# dx_peer_short_flow__w10_z

Minus the top-10 business-text peers' mean abnormal directional shorting (10-session mean of the S2 residual z), residual on the stock's own [w=10, z].

Family D, catalogue idea S12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.01 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, best half-life | -0.16 |
| **Sharpe, net of 5 bps/side** | **-0.93** |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.43% |
| daily turnover | 7.4% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year | 0.22% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | 0.04 | -0.04 | 0.03 | -0.02 | 0.11 | -0.01 | -0.00 | -0.02 | 0.01 | -0.05 | -0.08 | -0.05 | 0.07 | 0.03 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.00 | -0.63 | -4.53% | 3.33% | 26.4% |
| 2 | -2.00 | -0.53 | -2.99% | 1.95% | 15.5% |
| 5 | -1.54 | -0.40 | -2.30% | 1.46% | 11.6% |
| 10 | -1.19 | -0.26 | -1.80% | 1.15% | 9.1% |
| 20 | -0.93 | -0.16 | -1.43% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.21 | -0.19 | -0.21 | -0.19 | -0.19 | -0.17 | -0.16 | -0.14 | -0.12 | -0.08 | -0.02 | -0.01 | -0.02 | -0.03 | -0.03 | 0.00 | 0.01 | 0.02 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 0.37 | -0.47 |
| 2013 | -0.30 | -0.93 | -1.91 |
| 2014 | -0.26 | -1.37 | -2.22 |
| 2015 | -0.20 | 0.83 | 0.14 |
| 2016 | -0.16 | -0.02 | -0.73 |
| 2017 | -0.15 | 0.79 | 0.02 |
| 2018 | -0.19 | -0.36 | -1.12 |
| 2019 | -0.19 | -0.84 | -1.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.36 | -0.20 |
