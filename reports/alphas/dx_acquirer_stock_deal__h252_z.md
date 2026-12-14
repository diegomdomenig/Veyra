# dx_acquirer_stock_deal__h252_z

Minus the number of original merger registrations (S-4) mapped to the name in the last h sessions (deal size and the debt-exchange S-4s are not separated) [h=252, z].

Family D, catalogue idea EV10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.59 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0075 / -2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.80 |
| **Sharpe, net of 5 bps/side** | **0.50** |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | -0.61% / 2.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.08 | -0.03 | -0.00 | -0.00 | 0.09 | 0.12 | 0.08 | -0.05 | -0.02 | -0.19 | -0.14 | -0.25 | -0.11 | 0.13 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.70 | 0.61% | 0.37% | 3.0% |
| 2 | 0.38 | 0.70 | 0.66% | 0.31% | 2.5% |
| 5 | 0.42 | 0.73 | 0.74% | 0.30% | 2.3% |
| 10 | 0.46 | 0.76 | 0.81% | 0.28% | 2.2% |
| 20 | 0.50 | 0.80 | 0.88% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.21 | -0.20 | -0.19 | -0.18 | -0.18 | -0.18 | -0.19 | -0.20 | -0.19 | -0.18 | -0.17 | -0.17 | -0.15 | -0.14 | -0.14 | -0.14 | -0.14 | -0.13 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.57 | 0.37 | 0.10 |
| 2013 | -0.35 | 0.36 | 0.02 |
| 2014 | -0.29 | 0.71 | 0.44 |
| 2015 | -0.11 | 1.07 | 0.78 |
| 2016 | -0.23 | 0.59 | 0.31 |
| 2017 | 0.23 | 1.37 | 1.03 |
| 2018 | -0.28 | 1.80 | 1.49 |
| 2019 | -0.17 | 0.24 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.16 | -0.33 |
