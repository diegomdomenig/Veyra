# dx_ea_seasonality__w5_rank

Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net income among the last 20 known quarters, minus 0.5, from w sessions before the expected announcement (last year's same-quarter release + 364 days) to 2 after [w=5, rank].

Family D, catalogue idea EA4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year | 0.47% / -0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.05 | 0.04 | -0.07 | -0.02 | 0.04 | -0.08 | 0.01 | -0.07 | -0.04 | 0.08 | 0.00 | -0.07 | -0.03 | -0.04 | 0.03 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.07 | -5.31% | 5.34% | 42.4% |
| 2 | -0.57 | 0.39 | -2.00% | 3.13% | 24.8% |
| 5 | -0.59 | 0.34 | -1.41% | 1.96% | 15.6% |
| 10 | -0.63 | 0.29 | -1.02% | 1.23% | 9.8% |
| 20 | -0.51 | 0.35 | -0.65% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.07 | 0.00 | -0.06 | 0.11 | -0.03 | -0.18 | -0.12 | -0.12 | -0.19 | -0.10 | -0.10 | -0.04 | 0.01 | 0.12 | -0.03 | -0.15 | -0.17 | -0.27 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.08 | 0.88 | -0.01 |
| 2013 | 0.32 | 2.03 | 1.01 |
| 2014 | 0.16 | -1.94 | -2.96 |
| 2015 | 0.10 | -1.45 | -2.24 |
| 2016 | -0.23 | -0.61 | -1.41 |
| 2017 | -1.03 | 0.60 | -0.27 |
| 2018 | 0.10 | 3.65 | 2.76 |
| 2019 | 0.61 | 0.04 | -0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.20 | 0.09 |
