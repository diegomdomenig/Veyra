# dx_weekday_seasonality__y8_rank

Mean industry-relative return on the coming session's weekday over the past Y years (skip 20 sessions) [years=8, rank].

Family D, catalogue idea C1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 2.10 |
| IC t-stat (Newey-West, 10 lags) | 5.71 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.31 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **-0.17** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 10.0% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year | 0.66% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | 0.05 | 0.06 | 0.03 | 0.08 | 0.59 | 0.04 | 0.53 | 0.01 | -0.28 | -0.48 | -0.16 | -0.40 | 0.22 | 0.67 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.57 | 1.31 | -15.55% | 17.42% | 138.3% |
| 2 | -3.52 | 0.72 | -8.02% | 9.40% | 74.6% |
| 5 | -1.38 | 0.54 | -3.38% | 4.46% | 35.4% |
| 10 | -0.57 | 0.48 | -1.42% | 2.35% | 18.7% |
| 20 | -0.17 | 0.45 | -0.40% | 1.26% | 10.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.12 | -0.03 | 0.10 | 0.48 | 0.50 | 0.06 | -0.01 | 0.24 | 0.50 | 0.48 | 0.00 | 0.05 | 0.19 | 0.43 | 0.45 | -0.08 | 0.15 | 0.18 | 0.54 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | 0.43 | -0.27 |
| 2013 | 0.67 | -0.49 | -1.41 |
| 2014 | 0.65 | 0.38 | -0.54 |
| 2015 | 0.97 | 2.01 | 1.41 |
| 2016 | 0.08 | -0.73 | -1.22 |
| 2017 | 0.71 | 1.75 | 1.06 |
| 2018 | 0.96 | -0.08 | -0.63 |
| 2019 | 0.43 | 0.52 | 0.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.42 | 0.73 |
