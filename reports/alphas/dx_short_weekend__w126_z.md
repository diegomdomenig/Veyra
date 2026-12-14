# dx_short_weekend__w126_z

Weekend short covering: slow short pressure (S1, 126 sessions) long from the Thursday close into Friday, short from the week's last close into Monday; zero on other days [w=126, z].

Family D, catalogue idea S13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0080 |
| IC information ratio, annualised | -2.98 |
| IC t-stat (Newey-West, 10 lags) | -5.45 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | -0.0080 / -5.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -4.26 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.46 |
| Sharpe, gross, best half-life | 0.57 |
| **Sharpe, net of 5 bps/side** | **-2.45** |
| Sharpe, net, traded one session later | -1.62 |
| Sharpe, net of the cost model ($100M) | -5.24 |
| annual return, net of 5 bps | -4.72% |
| daily turnover | 43.7% |
| cost-model cost a year | 12.82% |
| long leg / short leg excess return a year | 0.74% / 0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.02 | 0.06 | -0.07 | -0.04 | 0.16 | -0.09 | 0.11 | 0.04 | -0.07 | 0.01 | -0.02 | 0.01 | 0.01 | 0.06 | -2.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.13 | -1.46 | -11.61% | 10.16% | 80.7% |
| 2 | -5.46 | 0.37 | -9.42% | 9.71% | 77.1% |
| 5 | -4.84 | 0.43 | -8.46% | 8.86% | 70.3% |
| 10 | -3.80 | 0.48 | -6.99% | 7.54% | 59.8% |
| 20 | -2.45 | 0.57 | -4.72% | 5.51% | 43.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.80 | 0.60 | 0.23 | -0.09 | 0.02 | -0.64 | 0.43 | 0.26 | -0.10 | -0.15 | -0.42 | 0.53 | 0.10 | -0.02 | -0.32 | -0.23 | 0.47 | -0.04 | 0.12 | -0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.54 | -0.16 | -3.18 |
| 2013 | -1.55 | 0.26 | -3.27 |
| 2014 | -0.86 | 1.49 | -1.89 |
| 2015 | -1.45 | 1.14 | -0.79 |
| 2016 | -1.38 | 0.02 | -2.34 |
| 2017 | -0.09 | 1.61 | -2.10 |
| 2018 | -0.48 | -0.31 | -3.78 |
| 2019 | -0.03 | 0.91 | -2.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.81 | -0.71 | -0.91 |
