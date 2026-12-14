# dx_dom_seasonality__m48_z

Mean industry-relative return on the coming session's trading day of the month (1-10 from the start, last 10 from the end) over the past M months (skip 21 sessions) [months=48, z].

Family D, catalogue idea C2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.06 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 17.0% |
| cost-model cost a year | 3.32% |
| long leg / short leg excess return a year | 0.70% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 81% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.09 | 0.02 | 0.06 | 0.07 | 0.65 | 0.02 | 0.57 | 0.00 | -0.26 | -0.39 | -0.21 | -0.33 | 0.24 | 0.69 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.47 | 0.57 | -16.68% | 17.55% | 139.2% |
| 2 | -3.62 | 0.28 | -9.04% | 9.50% | 75.4% |
| 5 | -1.84 | 0.24 | -5.59% | 6.08% | 48.3% |
| 10 | -0.88 | 0.32 | -2.93% | 3.76% | 29.8% |
| 20 | -0.32 | 0.38 | -1.10% | 2.14% | 17.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.23 | 0.05 | 0.00 | 0.04 | 0.05 | 0.15 | 0.15 | 0.00 | 0.03 | 0.12 | 0.09 | 0.34 | 0.28 | 0.33 | 0.24 | 0.08 | 0.39 | 0.19 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | -0.25 | -1.18 |
| 2013 | -0.06 | -0.33 | -1.44 |
| 2014 | 0.26 | 0.70 | -0.48 |
| 2015 | 0.76 | 1.68 | 1.11 |
| 2016 | 0.39 | -0.93 | -1.43 |
| 2017 | 0.44 | 1.55 | 0.85 |
| 2018 | 0.06 | 0.25 | -0.36 |
| 2019 | 0.62 | 0.40 | -0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.24 | 0.36 |
