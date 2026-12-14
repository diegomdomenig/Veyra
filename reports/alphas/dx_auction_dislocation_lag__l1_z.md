# dx_auction_dislocation_lag__l1_z

Minus the closing-auction dislocation log(auction / last-30-minute VWAP) x relative auction share, sessions t-1..t-L linearly decayed (lagged one session) [L=1, z].

Family D, catalogue idea M8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.98 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **-0.80** |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.72 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 19.9% |
| cost-model cost a year | 4.17% |
| long leg / short leg excess return a year | 0.86% / 0.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.17 | 0.05 | 0.03 | -0.05 | -0.30 | -0.04 | -0.14 | -0.01 | 0.10 | 0.12 | 0.22 | 0.18 | -0.16 | 0.16 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.12 | 0.81 | -16.70% | 17.93% | 142.3% |
| 2 | -4.20 | 0.98 | -7.11% | 8.52% | 67.6% |
| 5 | -2.38 | 0.88 | -4.04% | 5.28% | 41.9% |
| 10 | -1.43 | 0.80 | -2.49% | 3.62% | 28.8% |
| 20 | -0.80 | 0.72 | -1.45% | 2.50% | 19.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.24 | 0.15 | -0.01 | -0.03 | 0.02 | -0.11 | 0.19 | -0.01 | 0.02 | 0.12 | 0.02 | 0.09 | -0.03 | 0.05 | 0.10 | 0.06 | 0.10 | 0.06 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 2.68 | 0.86 |
| 2013 | 0.69 | 1.05 | -0.56 |
| 2014 | 0.54 | 0.91 | -0.66 |
| 2015 | 0.18 | -0.91 | -2.33 |
| 2016 | -0.00 | 0.56 | -0.88 |
| 2017 | 0.17 | -0.17 | -1.52 |
| 2018 | 0.33 | 0.69 | -0.96 |
| 2019 | -0.07 | 1.53 | 0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | -0.05 | 0.24 |
