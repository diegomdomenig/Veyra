# dx_cfo_surprise_10q__h80_rank

Seasonally differenced quarterly operating cash flow over assets, standardised by its previous 8 seasonal differences, from the 10-Q/10-K's availability, held h sessions [h=80, rank].

Family D, catalogue idea EA15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 2.69 |
| IC t-stat (Newey-West, 10 lags) | 6.73 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, best half-life | 1.04 |
| **Sharpe, net of 5 bps/side** | **0.57** |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.95% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | -0.02 | 0.05 | 0.02 | 0.01 | 0.37 | 0.05 | 0.10 | 0.04 | -0.14 | -0.22 | 0.07 | -0.16 | 0.30 | 0.27 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.92 | 0.29% | 0.60% | 4.7% |
| 2 | 0.24 | 0.83 | 0.30% | 0.49% | 3.9% |
| 5 | 0.31 | 0.86 | 0.39% | 0.45% | 3.6% |
| 10 | 0.42 | 0.93 | 0.54% | 0.42% | 3.4% |
| 20 | 0.57 | 1.04 | 0.78% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.56 | 0.54 | 0.54 | 0.54 | 0.52 | 0.52 | 0.52 | 0.50 | 0.50 | 0.50 | 0.50 | 0.52 | 0.51 | 0.51 | 0.52 | 0.51 | 0.49 | 0.47 | 0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.66 | 1.64 | 1.14 |
| 2013 | 0.10 | -2.01 | -2.58 |
| 2014 | 0.63 | 2.31 | 1.79 |
| 2015 | 0.80 | 1.45 | 0.97 |
| 2016 | 0.41 | 0.64 | 0.18 |
| 2017 | 1.11 | 1.71 | 1.28 |
| 2018 | 1.06 | 2.17 | 1.76 |
| 2019 | 0.18 | -0.01 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.67 | 0.67 |
