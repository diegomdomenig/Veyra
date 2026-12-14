# dx_factor_seasonality__k10_z

Industry seasonality: the SIC2 industry's mean return over the coming 21-session window in years 2..K ago (market-neutral) [last year=10, z].

Family D, catalogue idea C7; neutralisation: market+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, best half-life | 0.73 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 9.8% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year | 1.18% / 1.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 77% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.12 | 0.02 | 0.01 | -0.03 | -0.01 | 0.07 | 0.03 | 0.10 | -0.01 | -0.04 | -0.10 | -0.05 | -0.10 | 0.08 | 0.04 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.95 | -1.43% | 4.09% | 32.5% |
| 2 | 0.23 | 0.88 | 0.70% | 1.77% | 14.0% |
| 5 | 0.26 | 0.73 | 0.83% | 1.24% | 9.8% |
| 10 | 0.15 | 0.53 | 0.47% | 0.96% | 7.6% |
| 20 | 0.06 | 0.38 | 0.19% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.47 | 0.39 | 0.19 | 0.18 | 0.23 | 0.29 | 0.26 | 0.26 | 0.24 | 0.27 | 0.17 | 0.10 | -0.05 | -0.03 | -0.12 | -0.22 | -0.26 | -0.33 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.41 | -0.72 | -1.24 |
| 2013 | 0.18 | -0.29 | -0.91 |
| 2014 | 0.83 | 2.18 | 1.66 |
| 2015 | 0.69 | 0.88 | 0.35 |
| 2016 | 1.29 | -0.05 | -0.42 |
| 2017 | 0.77 | 0.43 | -0.04 |
| 2018 | 0.72 | 2.01 | 1.61 |
| 2019 | 0.38 | 1.23 | 0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.53 | 0.43 |
