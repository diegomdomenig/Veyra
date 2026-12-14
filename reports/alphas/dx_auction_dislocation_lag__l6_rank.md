# dx_auction_dislocation_lag__l6_rank

Minus the closing-auction dislocation log(auction / last-30-minute VWAP) x relative auction share, sessions t-1..t-L linearly decayed (lagged one session) [L=6, rank].

Family D, catalogue idea M8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.93 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, best half-life | 0.66 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 10.7% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year | 0.78% / 0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.21 | 0.05 | 0.05 | -0.06 | -0.27 | -0.02 | -0.11 | -0.00 | 0.10 | 0.09 | 0.24 | 0.15 | -0.14 | 0.16 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.61 | 1.33 | -5.05% | 6.66% | 52.8% |
| 2 | -1.73 | 1.02 | -2.49% | 3.71% | 29.4% |
| 5 | -1.03 | 0.87 | -1.53% | 2.58% | 20.5% |
| 10 | -0.63 | 0.76 | -0.96% | 1.88% | 15.0% |
| 20 | -0.35 | 0.66 | -0.55% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.27 | 0.20 | 0.10 | 0.11 | 0.15 | 0.14 | 0.21 | 0.08 | 0.12 | 0.16 | 0.11 | 0.16 | 0.12 | 0.17 | 0.22 | 0.15 | 0.02 | -0.05 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.39 | 2.05 | 0.88 |
| 2013 | 0.58 | 0.80 | -0.29 |
| 2014 | 0.44 | 1.62 | 0.57 |
| 2015 | 0.24 | -0.91 | -1.92 |
| 2016 | 0.63 | 0.60 | -0.40 |
| 2017 | 0.31 | 0.50 | -0.39 |
| 2018 | 0.51 | -0.10 | -1.11 |
| 2019 | 0.21 | 1.01 | 0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.26 | 0.55 |
