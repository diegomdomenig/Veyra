# dx_dom_seasonality__m24_rank

Mean industry-relative return on the coming session's trading day of the month (1-10 from the start, last 10 from the end) over the past M months (skip 21 sessions) [months=24, rank].

Family D, catalogue idea C2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -1.80% |
| daily turnover | 18.7% |
| cost-model cost a year | 3.41% |
| long leg / short leg excess return a year | 0.58% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.08 | 0.04 | 0.05 | 0.06 | 0.76 | 0.00 | 0.54 | 0.04 | -0.28 | -0.37 | -0.19 | -0.30 | 0.20 | 0.76 | -2.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.90 | 0.80 | -15.35% | 16.47% | 130.7% |
| 2 | -4.10 | 0.33 | -9.45% | 9.96% | 79.1% |
| 5 | -2.15 | 0.21 | -6.20% | 6.57% | 52.1% |
| 10 | -1.12 | 0.23 | -3.62% | 4.11% | 32.6% |
| 20 | -0.54 | 0.24 | -1.80% | 2.36% | 18.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.18 | -0.10 | 0.13 | 0.00 | 0.02 | 0.26 | 0.21 | -0.05 | 0.06 | 0.09 | 0.07 | 0.28 | 0.27 | 0.27 | 0.14 | 0.12 | 0.34 | 0.15 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | 0.64 | -0.23 |
| 2013 | -0.01 | -0.61 | -1.85 |
| 2014 | 0.14 | 0.69 | -0.70 |
| 2015 | 0.61 | 1.22 | 0.64 |
| 2016 | 0.62 | -1.18 | -1.82 |
| 2017 | 0.47 | 1.57 | 0.64 |
| 2018 | -0.00 | -0.44 | -1.18 |
| 2019 | 0.59 | 0.25 | -0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.41 | 0.44 |
