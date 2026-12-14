# dx_auction_dislocation_lag__l6_z

Minus the closing-auction dislocation log(auction / last-30-minute VWAP) x relative auction share, sessions t-1..t-L linearly decayed (lagged one session) [L=6, z].

Family D, catalogue idea M8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 4.70 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, best half-life | 0.76 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 10.1% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year | 0.84% / 0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.20 | 0.06 | 0.06 | -0.06 | -0.24 | -0.01 | -0.10 | 0.00 | 0.09 | 0.07 | 0.24 | 0.15 | -0.12 | 0.14 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.07 | 1.16 | -5.40% | 7.18% | 57.0% |
| 2 | -1.40 | 0.93 | -2.41% | 3.75% | 29.8% |
| 5 | -0.74 | 0.86 | -1.28% | 2.51% | 19.9% |
| 10 | -0.36 | 0.81 | -0.62% | 1.79% | 14.2% |
| 20 | -0.10 | 0.76 | -0.17% | 1.28% | 10.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.24 | 0.16 | 0.09 | 0.12 | 0.16 | 0.14 | 0.20 | 0.08 | 0.11 | 0.14 | 0.08 | 0.10 | 0.07 | 0.16 | 0.20 | 0.14 | 0.05 | 0.00 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | 2.02 | 1.05 |
| 2013 | 0.56 | 0.77 | -0.12 |
| 2014 | 0.39 | 1.73 | 0.87 |
| 2015 | 0.17 | -0.65 | -1.45 |
| 2016 | 0.66 | 0.66 | -0.23 |
| 2017 | 0.22 | 0.58 | -0.18 |
| 2018 | 0.44 | -0.05 | -0.94 |
| 2019 | 0.26 | 1.22 | 0.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.22 | 0.48 |
