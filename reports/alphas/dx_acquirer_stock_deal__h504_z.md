# dx_acquirer_stock_deal__h504_z

Minus the number of original merger registrations (S-4) mapped to the name in the last h sessions (deal size and the debt-exchange S-4s are not separated) [h=504, z].

Family D, catalogue idea EV10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.44 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, best half-life | 1.18 |
| **Sharpe, net of 5 bps/side** | **0.86** |
| Sharpe, net, traded one session later | 0.87 |
| Sharpe, net of the cost model ($100M) | 0.80 |
| annual return, net of 5 bps | 1.30% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.33% |
| long leg / short leg excess return a year | -0.18% / 1.98% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | 0.10 | -0.02 | -0.02 | 0.03 | 0.16 | 0.15 | 0.09 | -0.02 | -0.04 | -0.26 | -0.14 | -0.33 | -0.09 | 0.19 | 1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.72 | 1.07 | 1.08% | 0.28% | 2.2% |
| 2 | 0.75 | 1.09 | 1.13% | 0.25% | 2.0% |
| 5 | 0.79 | 1.12 | 1.19% | 0.25% | 2.0% |
| 10 | 0.83 | 1.15 | 1.25% | 0.24% | 1.9% |
| 20 | 0.86 | 1.18 | 1.30% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.03 | -0.02 | -0.03 | -0.03 | -0.04 | -0.04 | -0.04 | -0.05 | -0.04 | -0.05 | -0.04 | -0.06 | -0.04 | -0.06 | -0.06 | -0.05 | -0.04 | -0.03 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.06 | 1.77 | 1.44 |
| 2013 | -0.42 | -0.57 | -0.93 |
| 2014 | -0.11 | 0.64 | 0.33 |
| 2015 | -0.02 | 1.41 | 1.13 |
| 2016 | -0.05 | 0.72 | 0.44 |
| 2017 | 0.14 | 2.25 | 1.88 |
| 2018 | -0.12 | 2.10 | 1.77 |
| 2019 | 0.14 | 1.22 | 0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.00 | -0.24 |
