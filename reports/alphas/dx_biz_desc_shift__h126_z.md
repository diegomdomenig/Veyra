# dx_biz_desc_shift__h126_z

Business description stability: cosine similarity of 10-K Item 1 to the previous one (low = the business changed); held h sessions [h=126, z].

Family D, catalogue idea TX14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **-0.02** |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.13% / 0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.07 | 0.05 | 0.03 | -0.06 | -0.10 | -0.00 | -0.05 | 0.05 | -0.05 | -0.04 | 0.18 | -0.01 | -0.04 | 0.05 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.43 | -2.38% | 0.92% | 7.3% |
| 2 | -0.11 | 0.27 | -0.16% | 0.31% | 2.5% |
| 5 | -0.08 | 0.28 | -0.12% | 0.29% | 2.3% |
| 10 | -0.07 | 0.29 | -0.10% | 0.27% | 2.2% |
| 20 | -0.02 | 0.33 | -0.03% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.03 | 0.03 | 0.04 | 0.01 | 0.07 | 0.06 | 0.05 | 0.03 | 0.03 | 0.01 | 0.01 | 0.02 | 0.05 | 0.09 | 0.10 | 0.15 | 0.16 | 0.14 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.38 | 0.11 | -0.24 |
| 2013 | 0.10 | 1.57 | 1.24 |
| 2014 | 0.24 | 1.10 | 0.74 |
| 2015 | 0.47 | 0.36 | 0.04 |
| 2016 | 0.44 | 0.06 | -0.27 |
| 2017 | 0.07 | 0.21 | -0.21 |
| 2018 | -0.21 | -0.94 | -1.31 |
| 2019 | -0.20 | 0.11 | -0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.31 | -0.27 |
