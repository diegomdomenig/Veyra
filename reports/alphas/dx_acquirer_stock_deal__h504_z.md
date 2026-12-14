# dx_acquirer_stock_deal__h504_z

Minus the number of original merger registrations (S-4) mapped to the name in the last h sessions (deal size and the debt-exchange S-4s are not separated) [h=504, z].

Family D, catalogue idea EV10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0070 / -3.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, best half-life | 1.18 |
| **Sharpe, net of 5 bps/side** | **0.86** |
| Sharpe, net, traded one session later | 0.87 |
| Sharpe, net of the cost model ($100M) | 0.79 |
| annual return, net of 5 bps | 1.31% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.33% |
| long leg / short leg excess return a year | -0.19% / 1.99% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | 0.10 | -0.02 | -0.02 | 0.03 | 0.16 | 0.15 | 0.09 | -0.02 | -0.04 | -0.26 | -0.14 | -0.33 | -0.10 | 0.19 | 1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.72 | 1.07 | 1.08% | 0.28% | 2.2% |
| 2 | 0.75 | 1.09 | 1.14% | 0.26% | 2.0% |
| 5 | 0.79 | 1.12 | 1.19% | 0.25% | 2.0% |
| 10 | 0.82 | 1.15 | 1.25% | 0.24% | 1.9% |
| 20 | 0.86 | 1.18 | 1.31% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | -0.03 | -0.03 | -0.04 | -0.05 | -0.05 | -0.05 | -0.06 | -0.05 | -0.05 | -0.05 | -0.07 | -0.05 | -0.06 | -0.07 | -0.05 | -0.04 | -0.04 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | 1.75 | 1.42 |
| 2013 | -0.43 | -0.51 | -0.86 |
| 2014 | -0.11 | 0.61 | 0.30 |
| 2015 | -0.02 | 1.41 | 1.13 |
| 2016 | -0.05 | 0.73 | 0.45 |
| 2017 | 0.14 | 2.22 | 1.86 |
| 2018 | -0.14 | 2.06 | 1.73 |
| 2019 | 0.15 | 1.24 | 0.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.00 | -0.25 |
