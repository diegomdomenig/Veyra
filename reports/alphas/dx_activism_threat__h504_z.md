# dx_activism_threat__h504_z

Activism threat: share of the top-10 business-text peers with a first-time activist 13D in the last 504 sessions x own vulnerability (book-to-price and low payout ranks) [h=504, z].

Family D, catalogue idea O16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | -0.44% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 55% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | 0.07 | -0.04 | -0.01 | 0.01 | -0.04 | -0.05 | -0.07 | 0.02 | -0.05 | 0.09 | 0.08 | 0.02 | 0.00 | 0.04 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | -0.20 | -0.99% | 0.41% | 3.3% |
| 2 | -0.58 | -0.23 | -0.96% | 0.32% | 2.6% |
| 5 | -0.56 | -0.23 | -0.93% | 0.30% | 2.4% |
| 10 | -0.55 | -0.23 | -0.91% | 0.28% | 2.2% |
| 20 | -0.54 | -0.23 | -0.90% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.07 | -0.07 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.07 | -0.06 | -0.05 | -0.04 | -0.04 | -0.03 | -0.04 | -0.06 | -0.06 | -0.07 | -0.07 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 1.76 | 1.45 |
| 2013 | -0.15 | -0.10 | -0.41 |
| 2014 | 0.54 | -0.47 | -0.82 |
| 2015 | -0.52 | -2.15 | -2.44 |
| 2016 | -0.21 | 1.06 | 0.76 |
| 2017 | 0.04 | -0.62 | -0.94 |
| 2018 | -0.23 | -0.86 | -1.15 |
| 2019 | -0.24 | -0.46 | -0.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.16 | -0.02 |
