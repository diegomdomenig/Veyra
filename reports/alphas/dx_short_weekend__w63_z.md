# dx_short_weekend__w63_z

Weekend short covering: slow short pressure (S1, 63 sessions) long from the Thursday close into Friday, short from the week's last close into Monday; zero on other days [w=63, z].

Family D, catalogue idea S13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0080 |
| IC information ratio, annualised | -3.03 |
| IC t-stat (Newey-West, 10 lags) | -5.42 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | -0.0080 / -5.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -4.25 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.45 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **-2.75** |
| Sharpe, net, traded one session later | -1.81 |
| Sharpe, net of the cost model ($100M) | -5.98 |
| annual return, net of 5 bps | -4.76% |
| daily turnover | 46.4% |
| cost-model cost a year | 13.68% |
| long leg / short leg excess return a year | 0.82% / 0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 40% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.02 | 0.07 | -0.05 | -0.07 | 0.16 | -0.11 | 0.09 | 0.03 | -0.09 | 0.05 | 0.01 | 0.09 | 0.02 | 0.07 | -2.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.13 | -1.45 | -11.60% | 10.16% | 80.7% |
| 2 | -5.40 | 0.42 | -9.33% | 9.70% | 77.0% |
| 5 | -4.82 | 0.54 | -8.29% | 8.85% | 70.2% |
| 10 | -3.94 | 0.70 | -6.78% | 7.62% | 60.4% |
| 20 | -2.75 | 0.82 | -4.76% | 5.85% | 46.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.80 | 0.70 | 0.22 | -0.05 | -0.07 | -0.58 | 0.48 | 0.20 | -0.06 | -0.21 | -0.40 | 0.57 | 0.09 | -0.02 | -0.33 | -0.20 | 0.45 | -0.04 | 0.10 | -0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.72 | 1.33 | -3.69 |
| 2013 | -1.39 | -1.35 | -5.02 |
| 2014 | -0.83 | 2.14 | -1.67 |
| 2015 | -1.50 | 0.79 | -1.57 |
| 2016 | -1.48 | 0.32 | -2.36 |
| 2017 | -0.04 | 2.14 | -2.18 |
| 2018 | -0.54 | 0.56 | -2.98 |
| 2019 | 0.09 | 0.87 | -2.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.78 | -0.80 | -0.90 |
