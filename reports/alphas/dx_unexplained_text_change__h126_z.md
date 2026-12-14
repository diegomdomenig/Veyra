# dx_unexplained_text_change__h126_z

Unexplained MD&A change: minus the residual of (1 - cosine similarity of the latest 10-K Item 7 / 10-Q MD&A to the previous one) on the trailing-year count of substantive 8-Ks (1.01, 2.01, 2.03, 2.05, 5.02), |asset growth| and |revenue growth|; held h sessions [h=126, z].

Family D, catalogue idea TX2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.43% / -0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | 0.06 | -0.05 | 0.06 | -0.04 | -0.04 | 0.02 | 0.03 | -0.05 | 0.01 | -0.02 | -0.06 | 0.02 | 0.01 | 0.02 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.43 | -0.42% | 0.72% | 5.7% |
| 2 | -0.36 | 0.25 | -0.46% | 0.53% | 4.2% |
| 5 | -0.27 | 0.27 | -0.36% | 0.46% | 3.6% |
| 10 | -0.24 | 0.27 | -0.31% | 0.41% | 3.3% |
| 20 | -0.20 | 0.26 | -0.26% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.03 | 0.03 | 0.01 | 0.02 | 0.04 | 0.01 | 0.01 | 0.00 | 0.02 | 0.02 | 0.01 | -0.01 | -0.02 | -0.02 | -0.03 | 0.01 | 0.00 | 0.01 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | -0.23 | -0.71 |
| 2013 | 0.12 | -0.56 | -1.11 |
| 2014 | -0.25 | 0.55 | 0.04 |
| 2015 | 0.18 | 0.94 | 0.44 |
| 2016 | 0.38 | 0.62 | 0.21 |
| 2017 | 0.26 | 1.37 | 0.84 |
| 2018 | 0.10 | -0.30 | -0.72 |
| 2019 | -0.02 | -0.08 | -0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.11 | -0.05 |
