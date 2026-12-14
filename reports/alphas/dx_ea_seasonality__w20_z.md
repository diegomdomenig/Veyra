# dx_ea_seasonality__w20_z

Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net income among the last 20 known quarters, minus 0.5, from w sessions before the expected announcement (last year's same-quarter release + 364 days) to 2 after [w=20, z].

Family D, catalogue idea EA4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.79** |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year | 0.42% / -0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | 0.02 | -0.03 | -0.00 | 0.05 | -0.09 | 0.02 | -0.08 | -0.03 | 0.09 | -0.04 | -0.06 | -0.04 | -0.01 | 0.03 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | -0.02 | -2.96% | 2.65% | 21.0% |
| 2 | -0.84 | 0.04 | -1.90% | 1.74% | 13.8% |
| 5 | -0.82 | -0.06 | -1.65% | 1.28% | 10.2% |
| 10 | -0.85 | -0.14 | -1.40% | 0.93% | 7.3% |
| 20 | -0.79 | -0.14 | -1.13% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.07 | -0.11 | -0.12 | -0.09 | -0.09 | -0.11 | -0.05 | -0.04 | -0.09 | -0.12 | -0.07 | -0.06 | -0.02 | 0.02 | -0.02 | -0.00 | 0.02 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | -0.92 | -1.64 |
| 2013 | -0.01 | 0.21 | -0.51 |
| 2014 | 0.28 | -1.14 | -1.90 |
| 2015 | 0.26 | -2.23 | -2.90 |
| 2016 | -0.10 | -0.90 | -1.52 |
| 2017 | -0.36 | 0.32 | -0.34 |
| 2018 | 0.22 | 3.54 | 2.86 |
| 2019 | -0.37 | -0.02 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.15 | -0.09 |
