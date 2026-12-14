# dx_unexplained_text_change__h126_rank

Unexplained MD&A change: minus the residual of (1 - cosine similarity of the latest 10-K Item 7 / 10-Q MD&A to the previous one) on the trailing-year count of substantive 8-Ks (1.01, 2.01, 2.03, 2.05, 5.02), |asset growth| and |revenue growth|; held h sessions [h=126, rank].

Family D, catalogue idea TX2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.45% / -0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | 0.06 | -0.05 | 0.07 | -0.03 | -0.04 | 0.02 | 0.06 | -0.05 | 0.02 | -0.01 | -0.06 | 0.00 | 0.00 | 0.03 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.24 | -0.68% | 0.72% | 5.7% |
| 2 | -0.62 | 0.04 | -0.73% | 0.53% | 4.2% |
| 5 | -0.54 | 0.05 | -0.65% | 0.46% | 3.6% |
| 10 | -0.49 | 0.05 | -0.59% | 0.41% | 3.2% |
| 20 | -0.42 | 0.08 | -0.51% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.01 | 0.02 | 0.00 | 0.01 | 0.03 | 0.01 | 0.00 | -0.00 | 0.02 | 0.01 | -0.01 | -0.02 | -0.04 | -0.04 | -0.05 | -0.02 | -0.02 | -0.02 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.06 | 0.05 | -0.44 |
| 2013 | 0.16 | -1.50 | -2.11 |
| 2014 | -0.18 | 0.68 | 0.10 |
| 2015 | 0.13 | 0.66 | 0.12 |
| 2016 | 0.39 | 0.45 | 0.04 |
| 2017 | 0.10 | 1.00 | 0.43 |
| 2018 | 0.13 | -0.35 | -0.82 |
| 2019 | -0.12 | -0.35 | -0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.11 | -0.08 |
