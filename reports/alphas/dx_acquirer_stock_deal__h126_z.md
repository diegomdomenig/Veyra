# dx_acquirer_stock_deal__h126_z

Minus the number of original merger registrations (S-4) mapped to the name in the last h sessions (deal size and the debt-exchange S-4s are not separated) [h=126, z].

Family D, catalogue idea EV10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.73 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.96 |
| **Sharpe, net of 5 bps/side** | **0.69** |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.63 |
| annual return, net of 5 bps | 1.49% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | -1.04% / 3.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.03 | -0.01 | 0.01 | -0.03 | 0.00 | 0.11 | 0.02 | -0.03 | 0.02 | -0.06 | -0.04 | -0.14 | -0.13 | 0.06 | 0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.79 | 0.98% | 0.57% | 4.5% |
| 2 | 0.51 | 0.82 | 1.15% | 0.44% | 3.5% |
| 5 | 0.59 | 0.87 | 1.33% | 0.39% | 3.1% |
| 10 | 0.65 | 0.93 | 1.45% | 0.36% | 2.9% |
| 20 | 0.69 | 0.96 | 1.49% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.27 | -0.27 | -0.26 | -0.28 | -0.27 | -0.27 | -0.27 | -0.26 | -0.23 | -0.23 | -0.24 | -0.25 | -0.23 | -0.19 | -0.21 | -0.25 | -0.27 | -0.27 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.42 | 1.12 | 0.88 |
| 2013 | -0.30 | 0.38 | 0.05 |
| 2014 | -0.45 | 1.77 | 1.53 |
| 2015 | -0.47 | 0.49 | 0.19 |
| 2016 | -0.39 | 0.59 | 0.36 |
| 2017 | 0.17 | 1.83 | 1.53 |
| 2018 | -0.41 | 1.38 | 1.10 |
| 2019 | -0.03 | 0.02 | -0.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.28 | -0.46 |
