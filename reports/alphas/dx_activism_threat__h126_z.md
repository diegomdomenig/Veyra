# dx_activism_threat__h126_z

Activism threat: share of the top-10 business-text peers with a first-time activist 13D in the last 126 sessions x own vulnerability (book-to-price and low payout ranks) [h=126, z].

Family D, catalogue idea O16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | -0.54% / 0.94% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 55% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.01 | -0.03 | 0.03 | 0.01 | -0.12 | -0.02 | 0.03 | 0.00 | -0.02 | -0.02 | 0.08 | -0.02 | -0.02 | 0.03 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.02 | -1.01% | 0.72% | 5.7% |
| 2 | -0.27 | 0.08 | -0.59% | 0.53% | 4.2% |
| 5 | -0.18 | 0.14 | -0.40% | 0.46% | 3.6% |
| 10 | -0.15 | 0.16 | -0.32% | 0.40% | 3.2% |
| 20 | -0.10 | 0.20 | -0.20% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.27 | 0.30 | 0.34 | 0.35 | 0.34 | 0.34 | 0.34 | 0.37 | 0.36 | 0.35 | 0.41 | 0.39 | 0.36 | 0.38 | 0.41 | 0.38 | 0.36 | 0.33 | 0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 1.43 | 1.09 |
| 2013 | -0.08 | 1.22 | 0.89 |
| 2014 | 0.70 | 0.36 | 0.05 |
| 2015 | 0.59 | -1.68 | -1.93 |
| 2016 | -0.21 | 0.87 | 0.57 |
| 2017 | -0.19 | -0.38 | -0.72 |
| 2018 | 0.14 | 0.78 | 0.53 |
| 2019 | 0.58 | -0.62 | -0.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.13 | 0.17 |
