# dx_peer_short_flow__w21_z

Minus the top-10 business-text peers' mean abnormal directional shorting (21-session mean of the S2 residual z), residual on the stock's own [w=21, z].

Family D, catalogue idea S12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 5.9% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year | 0.35% / -0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.04 | -0.04 | 0.04 | -0.03 | 0.12 | -0.01 | 0.01 | -0.01 | 0.01 | -0.05 | -0.08 | -0.06 | 0.07 | 0.03 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | -0.32 | -2.88% | 2.14% | 17.0% |
| 2 | -1.24 | -0.21 | -1.87% | 1.30% | 10.3% |
| 5 | -0.97 | -0.11 | -1.46% | 1.05% | 8.3% |
| 10 | -0.78 | -0.03 | -1.18% | 0.88% | 7.0% |
| 20 | -0.63 | 0.01 | -0.97% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.14 | -0.14 | -0.16 | -0.16 | -0.14 | -0.14 | -0.13 | -0.10 | -0.10 | -0.08 | -0.06 | -0.06 | -0.04 | -0.02 | -0.01 | 0.04 | 0.04 | 0.05 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | 0.15 | -0.54 |
| 2013 | -0.38 | -0.56 | -1.37 |
| 2014 | -0.27 | -0.72 | -1.44 |
| 2015 | -0.01 | 1.05 | 0.48 |
| 2016 | -0.36 | -0.08 | -0.67 |
| 2017 | -0.14 | 1.02 | 0.37 |
| 2018 | -0.04 | 0.12 | -0.55 |
| 2019 | -0.33 | -1.00 | -1.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.33 | -0.19 |
