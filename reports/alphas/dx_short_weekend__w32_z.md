# dx_short_weekend__w32_z

Weekend short covering: slow short pressure (S1, 32 sessions) long from the Thursday close into Friday, short from the week's last close into Monday; zero on other days [w=32, z].

Family D, catalogue idea S13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0075 |
| IC information ratio, annualised | -2.89 |
| IC t-stat (Newey-West, 10 lags) | -5.22 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | -0.0075 / -5.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -4.59 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.54 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **-2.99** |
| Sharpe, net, traded one session later | -1.90 |
| Sharpe, net of the cost model ($100M) | -5.99 |
| annual return, net of 5 bps | -5.44% |
| daily turnover | 47.1% |
| cost-model cost a year | 13.59% |
| long leg / short leg excess return a year | 0.51% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 40% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.01 | 0.07 | -0.05 | -0.07 | 0.16 | -0.07 | 0.07 | 0.03 | -0.10 | 0.08 | -0.01 | 0.08 | 0.03 | 0.07 | -3.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.26 | -1.54 | -11.66% | 10.16% | 80.6% |
| 2 | -5.29 | 0.51 | -9.11% | 9.60% | 76.2% |
| 5 | -4.76 | 0.49 | -8.23% | 8.71% | 69.1% |
| 10 | -4.03 | 0.45 | -7.08% | 7.54% | 59.9% |
| 20 | -2.99 | 0.43 | -5.44% | 5.94% | 47.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.75 | 0.71 | 0.19 | -0.03 | -0.11 | -0.53 | 0.50 | 0.17 | -0.06 | -0.22 | -0.38 | 0.60 | 0.05 | 0.04 | -0.37 | -0.17 | 0.43 | -0.06 | 0.15 | -0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.90 | 1.18 | -2.49 |
| 2013 | -1.15 | -1.18 | -4.95 |
| 2014 | -0.85 | 2.09 | -1.78 |
| 2015 | -1.24 | 0.42 | -2.29 |
| 2016 | -1.42 | 0.51 | -2.26 |
| 2017 | -0.17 | 0.31 | -4.06 |
| 2018 | -0.38 | -0.13 | -3.70 |
| 2019 | 0.12 | 0.26 | -2.72 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.66 | -0.86 | -0.74 |
