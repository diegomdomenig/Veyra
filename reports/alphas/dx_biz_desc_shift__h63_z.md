# dx_biz_desc_shift__h63_z

Business description stability: cosine similarity of 10-K Item 1 to the previous one (low = the business changed); held h sessions [h=63, z].

Family D, catalogue idea TX14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.19% / 0.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 23% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.05 | 0.02 | 0.03 | -0.05 | -0.10 | -0.01 | -0.06 | 0.02 | -0.04 | -0.03 | 0.17 | 0.00 | -0.04 | 0.04 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.53 | -4.29% | 1.65% | 13.1% |
| 2 | -0.22 | 0.17 | -0.32% | 0.32% | 2.5% |
| 5 | -0.19 | 0.18 | -0.28% | 0.29% | 2.3% |
| 10 | -0.16 | 0.20 | -0.24% | 0.27% | 2.2% |
| 20 | -0.09 | 0.26 | -0.13% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.03 | -0.07 | -0.19 | -0.22 | -0.20 | -0.16 | -0.10 | -0.13 | -0.18 | -0.13 | -0.16 | -0.13 | -0.06 | 0.07 | -0.01 | -0.01 | 0.12 | 0.02 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.38 | 0.19 | -0.15 |
| 2013 | 0.26 | 1.67 | 1.32 |
| 2014 | 0.76 | 0.84 | 0.49 |
| 2015 | -0.58 | 0.40 | 0.07 |
| 2016 | 0.38 | -0.07 | -0.41 |
| 2017 | -0.72 | 0.26 | -0.16 |
| 2018 | 0.30 | -1.19 | -1.55 |
| 2019 | -0.49 | 0.03 | -0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.52 | -0.47 |
