# dx_short_weekend__w126_rank

Weekend short covering: slow short pressure (S1, 126 sessions) long from the Thursday close into Friday, short from the week's last close into Monday; zero on other days [w=126, rank].

Family D, catalogue idea S13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0077 |
| IC information ratio, annualised | -2.85 |
| IC t-stat (Newey-West, 10 lags) | -5.20 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.45 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **-4.78** |
| Sharpe, net, traded one session later | -3.55 |
| Sharpe, net of the cost model ($100M) | -7.90 |
| annual return, net of 5 bps | -8.99% |
| daily turnover | 73.1% |
| cost-model cost a year | 19.65% |
| long leg / short leg excess return a year | 0.64% / -0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.02 | 0.07 | -0.07 | -0.03 | 0.16 | -0.08 | 0.08 | 0.05 | -0.04 | 0.01 | 0.03 | 0.03 | -0.01 | 0.05 | -5.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.45 | -1.45 | -11.54% | 10.16% | 80.7% |
| 2 | -5.83 | 0.37 | -9.75% | 10.02% | 79.5% |
| 5 | -5.73 | 0.33 | -9.76% | 9.98% | 79.2% |
| 10 | -5.49 | 0.31 | -9.64% | 9.85% | 78.1% |
| 20 | -4.78 | 0.29 | -8.99% | 9.21% | 73.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.77 | 0.63 | 0.21 | -0.10 | 0.02 | -0.62 | 0.45 | 0.23 | -0.11 | -0.14 | -0.41 | 0.54 | 0.08 | -0.03 | -0.31 | -0.21 | 0.46 | -0.05 | 0.11 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.49 | -0.08 | -4.48 |
| 2013 | -1.58 | -0.89 | -5.97 |
| 2014 | -0.73 | 1.89 | -4.08 |
| 2015 | -1.45 | -0.37 | -4.75 |
| 2016 | -1.33 | -0.21 | -4.21 |
| 2017 | -0.03 | 2.42 | -4.19 |
| 2018 | -0.49 | -0.64 | -6.04 |
| 2019 | -0.04 | 0.96 | -4.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.78 | -0.72 | -0.87 |
