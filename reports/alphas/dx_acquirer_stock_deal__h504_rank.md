# dx_acquirer_stock_deal__h504_rank

Minus the number of original merger registrations (S-4) mapped to the name in the last h sessions (deal size and the debt-exchange S-4s are not separated) [h=504, rank].

Family D, catalogue idea EV10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, best half-life | 1.18 |
| **Sharpe, net of 5 bps/side** | **0.86** |
| Sharpe, net, traded one session later | 0.87 |
| Sharpe, net of the cost model ($100M) | 0.79 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.33% |
| long leg / short leg excess return a year | -0.13% / 1.90% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | 0.11 | -0.01 | -0.02 | 0.03 | 0.17 | 0.15 | 0.10 | -0.02 | -0.05 | -0.27 | -0.15 | -0.33 | -0.08 | 0.19 | 1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.73 | 1.08 | 1.07% | 0.28% | 2.2% |
| 2 | 0.77 | 1.11 | 1.14% | 0.25% | 2.0% |
| 5 | 0.80 | 1.13 | 1.19% | 0.24% | 1.9% |
| 10 | 0.83 | 1.16 | 1.23% | 0.24% | 1.9% |
| 20 | 0.86 | 1.18 | 1.28% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 | -0.04 | -0.03 | -0.04 | -0.03 | -0.05 | -0.03 | -0.04 | -0.04 | -0.03 | -0.02 | -0.01 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.09 | 1.87 | 1.53 |
| 2013 | -0.39 | -0.73 | -1.10 |
| 2014 | -0.11 | 0.74 | 0.42 |
| 2015 | -0.02 | 1.37 | 1.08 |
| 2016 | -0.07 | 0.69 | 0.39 |
| 2017 | 0.12 | 2.36 | 1.98 |
| 2018 | -0.08 | 2.18 | 1.84 |
| 2019 | 0.12 | 1.16 | 0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.01 | -0.23 |
