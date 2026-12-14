# dx_ea_seasonality__w10_z

Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net income among the last 20 known quarters, minus 0.5, from w sessions before the expected announcement (last year's same-quarter release + 364 days) to 2 after [w=10, z].

Family D, catalogue idea EA4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **-0.52** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 6.3% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year | 0.55% / -0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.03 | -0.04 | -0.01 | 0.04 | -0.09 | 0.01 | -0.07 | -0.04 | 0.09 | -0.02 | -0.06 | -0.02 | -0.02 | 0.03 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 0.10 | -4.00% | 4.06% | 32.2% |
| 2 | -0.72 | 0.18 | -2.13% | 2.41% | 19.1% |
| 5 | -0.74 | 0.08 | -1.74% | 1.66% | 13.2% |
| 10 | -0.71 | 0.08 | -1.24% | 1.12% | 8.9% |
| 20 | -0.52 | 0.20 | -0.75% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.07 | -0.06 | -0.23 | -0.22 | -0.07 | 0.06 | 0.11 | 0.09 | 0.03 | -0.02 | -0.08 | -0.01 | 0.06 | 0.10 | 0.07 | -0.17 | -0.10 | -0.08 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 0.13 | -0.60 |
| 2013 | -0.02 | 1.01 | 0.17 |
| 2014 | 0.18 | -1.17 | -1.99 |
| 2015 | -0.20 | -1.83 | -2.52 |
| 2016 | -0.55 | -1.07 | -1.77 |
| 2017 | -0.26 | 0.52 | -0.22 |
| 2018 | 0.22 | 3.74 | 3.00 |
| 2019 | 0.47 | 0.42 | -0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.07 | -0.10 |
