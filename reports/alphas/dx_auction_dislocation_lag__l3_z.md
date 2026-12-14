# dx_auction_dislocation_lag__l3_z

Minus the closing-auction dislocation log(auction / last-30-minute VWAP) x relative auction share, sessions t-1..t-L linearly decayed (lagged one session) [L=3, z].

Family D, catalogue idea M8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.54 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 13.2% |
| cost-model cost a year | 2.58% |
| long leg / short leg excess return a year | 0.82% / 0.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.19 | 0.06 | 0.05 | -0.06 | -0.27 | -0.03 | -0.12 | -0.01 | 0.09 | 0.09 | 0.24 | 0.16 | -0.14 | 0.15 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.88 | 1.22 | -8.70% | 10.62% | 84.3% |
| 2 | -2.29 | 0.96 | -3.91% | 5.31% | 42.1% |
| 5 | -1.28 | 0.85 | -2.20% | 3.40% | 27.0% |
| 10 | -0.74 | 0.77 | -1.29% | 2.38% | 18.9% |
| 20 | -0.36 | 0.70 | -0.65% | 1.66% | 13.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.26 | 0.16 | -0.01 | -0.01 | 0.12 | 0.11 | 0.18 | 0.06 | 0.06 | 0.14 | 0.05 | 0.04 | -0.02 | 0.09 | 0.16 | 0.17 | 0.08 | 0.03 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.32 | 2.18 | 0.95 |
| 2013 | 0.45 | 0.83 | -0.29 |
| 2014 | 0.51 | 1.42 | 0.33 |
| 2015 | 0.20 | -0.81 | -1.82 |
| 2016 | 0.40 | 0.50 | -0.58 |
| 2017 | 0.34 | 0.26 | -0.68 |
| 2018 | 0.46 | 0.33 | -0.80 |
| 2019 | 0.25 | 1.24 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.19 | 0.41 |
