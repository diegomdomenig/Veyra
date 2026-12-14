# dx_weekday_seasonality__y2_z

Mean industry-relative return on the coming session's weekday over the past Y years (skip 20 sessions) [years=2, z].

Family D, catalogue idea C1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 2.03 |
| IC t-stat (Newey-West, 10 lags) | 5.61 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 9.0% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year | 0.40% / 0.87% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.09 | 0.04 | 0.05 | 0.04 | 0.78 | -0.00 | 0.54 | 0.04 | -0.26 | -0.37 | -0.19 | -0.29 | 0.19 | 0.79 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.22 | 0.99 | -15.80% | 18.07% | 143.4% |
| 2 | -1.75 | 0.59 | -6.33% | 8.23% | 65.3% |
| 5 | -0.61 | 0.45 | -2.32% | 3.80% | 30.2% |
| 10 | -0.21 | 0.38 | -0.81% | 2.03% | 16.1% |
| 20 | -0.03 | 0.34 | -0.10% | 1.14% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.37 | -0.02 | 0.10 | 0.41 | 0.74 | 0.28 | 0.02 | 0.18 | 0.43 | 0.72 | 0.24 | 0.05 | 0.12 | 0.43 | 0.68 | 0.15 | 0.14 | 0.11 | 0.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | 0.31 | -0.10 |
| 2013 | 0.65 | 0.13 | -0.42 |
| 2014 | 0.74 | 0.56 | 0.00 |
| 2015 | 1.55 | 1.52 | 1.24 |
| 2016 | 0.14 | -0.81 | -1.12 |
| 2017 | 0.56 | 1.18 | 0.76 |
| 2018 | 0.92 | -0.12 | -0.46 |
| 2019 | 0.67 | 0.12 | -0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.64 | 0.88 |
