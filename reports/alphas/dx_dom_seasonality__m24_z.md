# dx_dom_seasonality__m24_z

Mean industry-relative return on the coming session's trading day of the month (1-10 from the start, last 10 from the end) over the past M months (skip 21 sessions) [months=24, z].

Family D, catalogue idea C2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.25 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.83% |
| daily turnover | 17.5% |
| cost-model cost a year | 3.64% |
| long leg / short leg excess return a year | 0.35% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.08 | 0.05 | 0.04 | 0.06 | 0.75 | -0.01 | 0.52 | 0.04 | -0.27 | -0.36 | -0.18 | -0.30 | 0.19 | 0.75 | -1.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.50 | 0.70 | -16.30% | 17.56% | 139.4% |
| 2 | -3.36 | 0.27 | -9.04% | 9.52% | 75.6% |
| 5 | -1.79 | 0.15 | -5.86% | 6.12% | 48.5% |
| 10 | -0.96 | 0.16 | -3.48% | 3.80% | 30.2% |
| 20 | -0.49 | 0.17 | -1.83% | 2.20% | 17.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.22 | -0.11 | 0.07 | 0.03 | 0.01 | 0.24 | 0.24 | -0.04 | 0.06 | 0.10 | 0.04 | 0.30 | 0.24 | 0.24 | 0.14 | 0.13 | 0.33 | 0.15 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | 0.66 | -0.07 |
| 2013 | -0.02 | -0.62 | -1.64 |
| 2014 | 0.07 | 0.45 | -0.70 |
| 2015 | 0.66 | 1.30 | 0.79 |
| 2016 | 0.51 | -1.44 | -1.99 |
| 2017 | 0.42 | 1.60 | 0.83 |
| 2018 | 0.05 | -0.69 | -1.31 |
| 2019 | 0.64 | 0.24 | -0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.36 | 0.48 |
