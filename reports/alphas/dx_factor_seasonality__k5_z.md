# dx_factor_seasonality__k5_z

Industry seasonality: the SIC2 industry's mean return over the coming 21-session window in years 2..K ago (market-neutral) [last year=5, z].

Family D, catalogue idea C7; neutralisation: market+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **0.31** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.14% |
| daily turnover | 9.8% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year | 1.26% / 1.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.01 | -0.03 | -0.01 | 0.02 | 0.08 | 0.08 | 0.19 | -0.01 | -0.05 | -0.11 | -0.04 | -0.11 | 0.09 | 0.07 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.84 | -1.15% | 3.91% | 31.1% |
| 2 | 0.29 | 0.84 | 1.06% | 1.73% | 13.8% |
| 5 | 0.31 | 0.70 | 1.14% | 1.23% | 9.8% |
| 10 | 0.25 | 0.58 | 0.94% | 0.96% | 7.6% |
| 20 | 0.22 | 0.49 | 0.80% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.35 | 0.28 | 0.13 | 0.15 | 0.14 | 0.09 | 0.12 | 0.09 | 0.03 | 0.01 | -0.08 | -0.14 | -0.24 | -0.37 | -0.45 | -0.41 | -0.31 | -0.37 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.44 | -0.21 | -0.70 |
| 2013 | -0.06 | -0.42 | -1.01 |
| 2014 | 0.00 | 1.40 | 0.88 |
| 2015 | 0.59 | 0.41 | 0.01 |
| 2016 | 0.02 | -0.87 | -1.20 |
| 2017 | 1.08 | 0.92 | 0.56 |
| 2018 | 0.87 | 2.49 | 2.16 |
| 2019 | 1.27 | 1.50 | 1.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.48 | 0.33 |
