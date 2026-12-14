# dx_factor_seasonality

Industry seasonality: the SIC2 industry's mean return over the coming 21-session window in years 2..K ago (market-neutral) [last year=10, rank].

Family D, catalogue idea C7; neutralisation: market+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 9.7% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year | 1.06% / 0.66% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 77% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | 0.03 | 0.02 | -0.04 | -0.02 | 0.07 | 0.03 | 0.07 | 0.00 | -0.03 | -0.10 | -0.06 | -0.09 | 0.07 | 0.04 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.96 | -1.74% | 3.91% | 31.1% |
| 2 | 0.03 | 0.79 | 0.08% | 1.72% | 13.6% |
| 5 | 0.09 | 0.64 | 0.25% | 1.23% | 9.7% |
| 10 | -0.01 | 0.44 | -0.02% | 0.97% | 7.7% |
| 20 | -0.08 | 0.28 | -0.22% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.36 | 0.31 | 0.13 | 0.12 | 0.15 | 0.23 | 0.17 | 0.18 | 0.15 | 0.19 | 0.10 | 0.05 | -0.09 | -0.11 | -0.17 | -0.28 | -0.30 | -0.36 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.36 | -0.62 | -1.24 |
| 2013 | 0.07 | -0.73 | -1.44 |
| 2014 | 0.76 | 2.16 | 1.58 |
| 2015 | 0.61 | 0.96 | 0.38 |
| 2016 | 1.14 | 0.12 | -0.31 |
| 2017 | 0.63 | -0.12 | -0.70 |
| 2018 | 0.89 | 1.89 | 1.39 |
| 2019 | 0.36 | 1.06 | 0.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.52 | 0.36 |
