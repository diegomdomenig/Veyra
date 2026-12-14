# dx_weekday_seasonality__y2_rank

Mean industry-relative return on the coming session's weekday over the past Y years (skip 20 sessions) [years=2, rank].

Family D, catalogue idea C1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 5.55 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **-0.02** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year | 0.51% / 0.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.09 | 0.04 | 0.04 | 0.05 | 0.78 | -0.00 | 0.54 | 0.04 | -0.27 | -0.36 | -0.20 | -0.29 | 0.20 | 0.80 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.42 | 1.20 | -14.90% | 17.06% | 135.4% |
| 2 | -2.13 | 0.66 | -6.73% | 8.56% | 67.9% |
| 5 | -0.75 | 0.51 | -2.53% | 4.00% | 31.7% |
| 10 | -0.26 | 0.44 | -0.88% | 2.13% | 16.9% |
| 20 | -0.02 | 0.40 | -0.08% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.38 | -0.01 | 0.12 | 0.43 | 0.74 | 0.29 | 0.03 | 0.19 | 0.46 | 0.71 | 0.23 | 0.08 | 0.12 | 0.45 | 0.67 | 0.14 | 0.17 | 0.13 | 0.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 0.43 | -0.03 |
| 2013 | 0.71 | 0.24 | -0.40 |
| 2014 | 0.69 | 0.62 | -0.04 |
| 2015 | 1.66 | 1.57 | 1.25 |
| 2016 | 0.07 | -0.82 | -1.17 |
| 2017 | 0.68 | 1.15 | 0.66 |
| 2018 | 0.88 | 0.05 | -0.36 |
| 2019 | 0.69 | 0.18 | -0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.66 | 0.86 |
