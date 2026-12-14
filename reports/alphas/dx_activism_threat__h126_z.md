# dx_activism_threat__h126_z

Activism threat: share of the top-10 business-text peers with a first-time activist 13D in the last 126 sessions x own vulnerability (book-to-price and low payout ranks) [h=126, z].

Family D, catalogue idea O16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | -0.59% / 0.99% |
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
| 0 | -0.43 | -0.03 | -1.03% | 0.72% | 5.7% |
| 2 | -0.27 | 0.08 | -0.61% | 0.53% | 4.2% |
| 5 | -0.19 | 0.13 | -0.42% | 0.46% | 3.6% |
| 10 | -0.15 | 0.15 | -0.33% | 0.40% | 3.2% |
| 20 | -0.10 | 0.19 | -0.20% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.28 | 0.31 | 0.36 | 0.36 | 0.35 | 0.35 | 0.35 | 0.37 | 0.37 | 0.37 | 0.42 | 0.41 | 0.38 | 0.41 | 0.43 | 0.40 | 0.38 | 0.35 | 0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.39 | 1.48 | 1.14 |
| 2013 | -0.05 | 1.25 | 0.92 |
| 2014 | 0.73 | 0.34 | 0.04 |
| 2015 | 0.61 | -1.69 | -1.94 |
| 2016 | -0.20 | 0.88 | 0.59 |
| 2017 | -0.22 | -0.44 | -0.77 |
| 2018 | 0.16 | 0.81 | 0.56 |
| 2019 | 0.58 | -0.66 | -0.93 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.13 | 0.19 |
