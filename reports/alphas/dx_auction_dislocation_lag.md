# dx_auction_dislocation_lag

Minus the closing-auction dislocation log(auction / last-30-minute VWAP) x relative auction share, sessions t-1..t-L linearly decayed (lagged one session) [L=3, rank].

Family D, catalogue idea M8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.77 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.42 |
| Sharpe, gross, best half-life | 0.67 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 14.2% |
| cost-model cost a year | 2.49% |
| long leg / short leg excess return a year | 0.84% / 0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | -0.19 | 0.04 | 0.03 | -0.06 | -0.30 | -0.03 | -0.13 | -0.01 | 0.11 | 0.11 | 0.25 | 0.17 | -0.16 | 0.18 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.70 | 1.42 | -8.02% | 9.76% | 77.5% |
| 2 | -2.74 | 1.14 | -3.98% | 5.38% | 42.7% |
| 5 | -1.60 | 0.95 | -2.41% | 3.59% | 28.5% |
| 10 | -1.00 | 0.80 | -1.56% | 2.55% | 20.2% |
| 20 | -0.59 | 0.67 | -0.95% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.29 | 0.20 | 0.01 | 0.00 | 0.13 | 0.11 | 0.18 | 0.04 | 0.06 | 0.16 | 0.08 | 0.11 | 0.01 | 0.10 | 0.19 | 0.19 | 0.08 | 0.01 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.33 | 2.18 | 0.69 |
| 2013 | 0.43 | 0.89 | -0.46 |
| 2014 | 0.61 | 1.37 | 0.03 |
| 2015 | 0.31 | -1.00 | -2.25 |
| 2016 | 0.37 | 0.55 | -0.65 |
| 2017 | 0.48 | 0.22 | -0.86 |
| 2018 | 0.52 | 0.42 | -0.86 |
| 2019 | 0.22 | 1.09 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.24 | 0.48 |
