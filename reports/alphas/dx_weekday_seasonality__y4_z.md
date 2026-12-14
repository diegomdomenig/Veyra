# dx_weekday_seasonality__y4_z

Mean industry-relative return on the coming session's weekday over the past Y years (skip 20 sessions) [years=4, z].

Family D, catalogue idea C1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 2.43 |
| IC t-stat (Newey-West, 10 lags) | 6.50 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 9.1% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year | 0.46% / 1.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.07 | 0.04 | 0.05 | 0.06 | 0.70 | 0.01 | 0.60 | 0.02 | -0.26 | -0.42 | -0.18 | -0.35 | 0.23 | 0.78 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.79 | 1.29 | -15.46% | 18.16% | 144.1% |
| 2 | -2.04 | 0.72 | -6.50% | 8.53% | 67.7% |
| 5 | -0.70 | 0.54 | -2.37% | 3.95% | 31.4% |
| 10 | -0.22 | 0.47 | -0.74% | 2.10% | 16.6% |
| 20 | 0.02 | 0.44 | 0.07% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.39 | -0.06 | 0.23 | 0.47 | 0.72 | 0.28 | 0.06 | 0.28 | 0.56 | 0.65 | 0.24 | 0.05 | 0.23 | 0.52 | 0.68 | 0.07 | 0.18 | 0.24 | 0.60 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.67 | -0.18 | -0.72 |
| 2013 | 0.61 | 0.01 | -0.62 |
| 2014 | 0.98 | 1.02 | 0.39 |
| 2015 | 1.34 | 1.87 | 1.55 |
| 2016 | 0.55 | -1.20 | -1.53 |
| 2017 | 0.62 | 1.34 | 0.88 |
| 2018 | 1.09 | 0.38 | -0.01 |
| 2019 | 0.45 | 0.47 | 0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.61 | 1.02 |
