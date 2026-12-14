# dx_weekday_seasonality

Mean industry-relative return on the coming session's weekday over the past Y years (skip 20 sessions) [years=4, rank].

Family D, catalogue idea C1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.42 |
| IC t-stat (Newey-West, 10 lags) | 6.37 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year | 0.63% / 1.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.16 | 0.06 | 0.03 | 0.05 | 0.07 | 0.70 | 0.02 | 0.60 | 0.02 | -0.27 | -0.42 | -0.19 | -0.35 | 0.23 | 0.78 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.02 | 1.40 | -14.80% | 17.13% | 136.0% |
| 2 | -2.40 | 0.82 | -6.72% | 8.75% | 69.4% |
| 5 | -0.80 | 0.64 | -2.42% | 4.09% | 32.4% |
| 10 | -0.22 | 0.58 | -0.66% | 2.16% | 17.2% |
| 20 | 0.08 | 0.56 | 0.25% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.36 | -0.05 | 0.23 | 0.53 | 0.70 | 0.25 | 0.05 | 0.30 | 0.61 | 0.61 | 0.24 | 0.06 | 0.25 | 0.57 | 0.65 | 0.08 | 0.18 | 0.28 | 0.62 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.63 | 0.34 | -0.26 |
| 2013 | 0.64 | 0.04 | -0.66 |
| 2014 | 0.94 | 1.01 | 0.30 |
| 2015 | 1.44 | 2.19 | 1.82 |
| 2016 | 0.52 | -1.03 | -1.39 |
| 2017 | 0.67 | 1.24 | 0.70 |
| 2018 | 1.09 | 0.49 | 0.04 |
| 2019 | 0.42 | 0.40 | 0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.60 | 1.03 |
