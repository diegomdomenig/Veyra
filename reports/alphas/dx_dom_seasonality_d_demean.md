# dx_dom_seasonality_d_demean

Post-hoc diagnostic: dom_seasonality (48 months) minus the stock's mean industry-relative return over the same window.

Family D, catalogue idea C2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, best half-life | -0.47 |
| **Sharpe, net of 5 bps/side** | **-3.74** |
| Sharpe, net, traded one session later | -3.96 |
| Sharpe, net of the cost model ($100M) | -5.73 |
| annual return, net of 5 bps | -6.62% |
| daily turnover | 44.0% |
| cost-model cost a year | 9.08% |
| long leg / short leg excess return a year | -0.33% / -0.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.00 | 0.01 | 0.04 | 0.01 | -0.10 | 0.02 | -0.10 | -0.03 | 0.01 | 0.02 | -0.02 | -0.02 | 0.05 | 0.04 | -3.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.14 | 0.39 | -16.49% | 16.81% | 133.4% |
| 2 | -7.38 | -0.19 | -11.88% | 11.33% | 89.9% |
| 5 | -6.32 | -0.55 | -10.45% | 9.29% | 73.7% |
| 10 | -5.22 | -0.57 | -8.89% | 7.67% | 60.9% |
| 20 | -3.74 | -0.47 | -6.62% | 5.54% | 44.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.01 | -0.16 | -0.16 | -0.15 | -0.14 | -0.05 | -0.07 | -0.20 | -0.11 | -0.08 | -0.07 | 0.13 | 0.12 | 0.19 | 0.07 | -0.11 | 0.21 | 0.04 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.27 | -0.02 | -3.66 |
| 2013 | -0.12 | -1.48 | -5.08 |
| 2014 | 0.12 | -0.07 | -4.12 |
| 2015 | 0.25 | -1.63 | -5.15 |
| 2016 | 0.40 | -0.30 | -2.72 |
| 2017 | 0.24 | 0.40 | -2.82 |
| 2018 | -0.05 | -0.90 | -4.65 |
| 2019 | 0.29 | -0.03 | -2.95 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.09 | 0.16 |
