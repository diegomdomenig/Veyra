# dx_legal_item3_growth__h252_z

Legal proceedings growth: minus (rank of the log change in Item 3 words + rank of the change in its litigious-word share) against the previous 10-K, held h sessions [h=252, z].

Family D, catalogue idea TX3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, best half-life | -0.37 |
| **Sharpe, net of 5 bps/side** | **-0.72** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 0.20% / -0.74% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.02 | -0.07 | 0.06 | -0.01 | -0.08 | -0.09 | 0.06 | -0.01 | 0.05 | 0.02 | 0.01 | 0.13 | 0.02 | -0.08 | 0.04 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.47 | -1.33% | 0.37% | 3.0% |
| 2 | -0.79 | -0.41 | -1.18% | 0.32% | 2.5% |
| 5 | -0.74 | -0.38 | -1.12% | 0.30% | 2.4% |
| 10 | -0.72 | -0.37 | -1.09% | 0.29% | 2.3% |
| 20 | -0.73 | -0.37 | -1.08% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.13 | -0.12 | -0.11 | -0.10 | -0.11 | -0.11 | -0.10 | -0.10 | -0.12 | -0.12 | -0.13 | -0.14 | -0.15 | -0.15 | -0.14 | -0.14 | -0.14 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.57 | -1.24 | -1.62 |
| 2013 | -0.19 | -1.17 | -1.57 |
| 2014 | -0.38 | -0.60 | -0.99 |
| 2015 | -0.34 | 0.28 | -0.05 |
| 2016 | 0.09 | -0.37 | -0.72 |
| 2017 | -0.06 | 0.69 | 0.31 |
| 2018 | 0.26 | -1.01 | -1.38 |
| 2019 | 0.05 | 0.16 | -0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.13 | -0.00 |
