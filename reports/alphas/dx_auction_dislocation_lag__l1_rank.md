# dx_auction_dislocation_lag__l1_rank

Minus the closing-auction dislocation log(auction / last-30-minute VWAP) x relative auction share, sessions t-1..t-L linearly decayed (lagged one session) [L=1, rank].

Family D, catalogue idea M8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.14 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, best half-life | 0.79 |
| **Sharpe, net of 5 bps/side** | **-0.99** |
| Sharpe, net, traded one session later | -1.12 |
| Sharpe, net of the cost model ($100M) | -1.78 |
| annual return, net of 5 bps | -1.65% |
| daily turnover | 21.5% |
| cost-model cost a year | 4.02% |
| long leg / short leg excess return a year | 0.92% / 0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.17 | 0.03 | 0.02 | -0.05 | -0.35 | -0.04 | -0.16 | -0.00 | 0.12 | 0.14 | 0.23 | 0.17 | -0.16 | 0.19 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.56 | 1.14 | -15.08% | 16.45% | 130.6% |
| 2 | -4.91 | 1.25 | -7.29% | 8.89% | 70.6% |
| 5 | -2.82 | 1.05 | -4.34% | 5.70% | 45.3% |
| 10 | -1.72 | 0.91 | -2.75% | 3.95% | 31.3% |
| 20 | -0.99 | 0.79 | -1.65% | 2.71% | 21.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.25 | 0.21 | 0.01 | -0.02 | 0.05 | -0.07 | 0.17 | -0.02 | 0.01 | 0.11 | 0.02 | 0.13 | 0.00 | 0.04 | 0.14 | 0.09 | 0.11 | 0.08 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.01 | 2.80 | 0.63 |
| 2013 | 0.66 | 0.99 | -0.94 |
| 2014 | 0.54 | 0.95 | -0.98 |
| 2015 | 0.22 | -0.68 | -2.36 |
| 2016 | 0.07 | 0.50 | -1.13 |
| 2017 | 0.37 | -0.04 | -1.60 |
| 2018 | 0.46 | 0.74 | -1.06 |
| 2019 | -0.08 | 1.68 | -0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.00 | 0.26 |
