# dx_div_raise_miss__h126_z

Missed habitual raise: at a regular ex-date where the firm raised around the same date in at least 2 of the last 3 years, the raise minus the median of those raises; held h sessions [h=126, z].

Family D, catalogue idea CA12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.27% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.12 | -0.08 | 0.07 | 0.09 | 0.25 | 0.02 | 0.18 | -0.07 | -0.23 | -0.08 | -0.10 | -0.13 | 0.07 | 0.13 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.04 | -1.19% | 0.86% | 6.9% |
| 2 | -0.55 | -0.07 | -0.99% | 0.62% | 4.9% |
| 5 | -0.50 | -0.05 | -0.87% | 0.53% | 4.2% |
| 10 | -0.50 | -0.07 | -0.84% | 0.47% | 3.8% |
| 20 | -0.59 | -0.18 | -0.95% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.10 | 0.08 | 0.07 | 0.05 | 0.06 | 0.03 | 0.08 | 0.13 | 0.15 | 0.19 | 0.18 | 0.19 | 0.16 | 0.17 | 0.19 | 0.21 | 0.19 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.16 | -0.88 | -1.28 |
| 2013 | -0.15 | -0.13 | -0.60 |
| 2014 | 0.51 | -0.57 | -1.05 |
| 2015 | 0.01 | 1.97 | 1.60 |
| 2016 | -0.33 | -0.95 | -1.35 |
| 2017 | -0.15 | 0.76 | 0.23 |
| 2018 | 0.43 | 0.28 | -0.19 |
| 2019 | -0.06 | -0.93 | -1.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.05 | 0.22 |
