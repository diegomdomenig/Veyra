# dx_peer_short_flow__w42_z

Minus the top-10 business-text peers' mean abnormal directional shorting (42-session mean of the S2 residual z), residual on the stock's own [w=42, z].

Family D, catalogue idea S12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.46 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | 0.49% / -0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.06 | -0.05 | 0.04 | -0.03 | 0.16 | 0.01 | 0.05 | -0.02 | -0.02 | -0.07 | -0.10 | -0.09 | 0.08 | 0.05 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.11 | -1.95% | 1.53% | 12.1% |
| 2 | -0.83 | -0.03 | -1.25% | 0.96% | 7.6% |
| 5 | -0.69 | -0.00 | -1.04% | 0.79% | 6.3% |
| 10 | -0.60 | 0.01 | -0.93% | 0.69% | 5.5% |
| 20 | -0.51 | 0.04 | -0.79% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.11 | -0.10 | -0.10 | -0.11 | -0.08 | -0.06 | -0.04 | -0.03 | -0.02 | 0.01 | 0.02 | 0.02 | 0.03 | 0.04 | 0.05 | 0.07 | 0.07 | 0.08 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.02 | 0.50 | -0.09 |
| 2013 | -0.21 | -0.23 | -0.88 |
| 2014 | -0.31 | 0.03 | -0.59 |
| 2015 | 0.14 | 0.56 | 0.10 |
| 2016 | -0.26 | -0.61 | -1.12 |
| 2017 | -0.07 | 0.87 | 0.32 |
| 2018 | -0.13 | 0.19 | -0.39 |
| 2019 | -0.14 | -0.94 | -1.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.24 | -0.17 |
