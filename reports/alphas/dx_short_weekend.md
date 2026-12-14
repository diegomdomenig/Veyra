# dx_short_weekend

Weekend short covering: slow short pressure (S1, 63 sessions) long from the Thursday close into Friday, short from the week's last close into Monday; zero on other days [w=63, rank].

Family D, catalogue idea S13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0078 |
| IC information ratio, annualised | -2.95 |
| IC t-stat (Newey-West, 10 lags) | -5.27 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | -0.0078 / -5.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -4.31 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.49 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-4.91** |
| Sharpe, net, traded one session later | -3.29 |
| Sharpe, net of the cost model ($100M) | -8.17 |
| annual return, net of 5 bps | -8.81% |
| daily turnover | 72.3% |
| cost-model cost a year | 19.79% |
| long leg / short leg excess return a year | 0.51% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.04 | 0.08 | -0.04 | -0.05 | 0.14 | -0.10 | 0.06 | 0.03 | -0.05 | 0.06 | 0.04 | 0.10 | 0.02 | 0.07 | -5.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.48 | -1.49 | -11.56% | 10.16% | 80.7% |
| 2 | -5.71 | 0.51 | -9.54% | 9.99% | 79.3% |
| 5 | -5.65 | 0.45 | -9.56% | 9.95% | 78.9% |
| 10 | -5.45 | 0.39 | -9.45% | 9.76% | 77.5% |
| 20 | -4.91 | 0.35 | -8.81% | 9.12% | 72.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.78 | 0.72 | 0.20 | -0.06 | -0.07 | -0.55 | 0.50 | 0.18 | -0.08 | -0.19 | -0.39 | 0.59 | 0.07 | -0.03 | -0.32 | -0.19 | 0.45 | -0.05 | 0.10 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.71 | 1.17 | -5.26 |
| 2013 | -1.41 | -1.83 | -7.02 |
| 2014 | -0.76 | 1.82 | -4.18 |
| 2015 | -1.47 | -0.54 | -4.55 |
| 2016 | -1.43 | 0.09 | -4.18 |
| 2017 | -0.00 | 2.24 | -3.38 |
| 2018 | -0.57 | -0.56 | -6.25 |
| 2019 | 0.10 | 0.67 | -4.94 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.76 | -0.79 | -0.88 |
