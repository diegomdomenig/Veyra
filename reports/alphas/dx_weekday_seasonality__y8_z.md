# dx_weekday_seasonality__y8_z

Mean industry-relative return on the coming session's weekday over the past Y years (skip 20 sessions) [years=8, z].

Family D, catalogue idea C1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 2.09 |
| IC t-stat (Newey-West, 10 lags) | 5.61 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 9.9% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year | 0.39% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.05 | 0.07 | 0.04 | 0.09 | 0.57 | 0.04 | 0.53 | 0.01 | -0.28 | -0.49 | -0.14 | -0.40 | 0.23 | 0.66 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.27 | 1.20 | -16.26% | 18.38% | 145.9% |
| 2 | -3.08 | 0.61 | -7.94% | 9.26% | 73.5% |
| 5 | -1.25 | 0.43 | -3.44% | 4.39% | 34.8% |
| 10 | -0.56 | 0.37 | -1.55% | 2.32% | 18.4% |
| 20 | -0.21 | 0.34 | -0.56% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.13 | -0.04 | 0.08 | 0.43 | 0.49 | 0.07 | -0.01 | 0.22 | 0.45 | 0.49 | -0.01 | 0.05 | 0.16 | 0.39 | 0.46 | -0.08 | 0.15 | 0.14 | 0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | -0.01 | -0.63 |
| 2013 | 0.68 | -0.59 | -1.45 |
| 2014 | 0.61 | 0.52 | -0.32 |
| 2015 | 0.93 | 1.97 | 1.45 |
| 2016 | 0.01 | -0.88 | -1.30 |
| 2017 | 0.73 | 1.85 | 1.21 |
| 2018 | 1.00 | -0.36 | -0.85 |
| 2019 | 0.44 | 0.51 | 0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.40 | 0.74 |
