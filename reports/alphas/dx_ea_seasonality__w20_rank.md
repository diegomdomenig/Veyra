# dx_ea_seasonality__w20_rank

Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net income among the last 20 known quarters, minus 0.5, from w sessions before the expected announcement (last year's same-quarter release + 364 days) to 2 after [w=20, rank].

Family D, catalogue idea EA4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.59 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.84** |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year | 0.32% / -0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.05 | 0.03 | -0.05 | -0.01 | 0.04 | -0.09 | 0.01 | -0.08 | -0.03 | 0.09 | -0.03 | -0.09 | -0.05 | -0.03 | 0.05 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | -0.20 | -3.35% | 2.65% | 21.0% |
| 2 | -0.99 | -0.06 | -2.12% | 1.75% | 13.9% |
| 5 | -0.94 | -0.10 | -1.70% | 1.26% | 10.0% |
| 10 | -0.92 | -0.14 | -1.33% | 0.88% | 7.0% |
| 20 | -0.84 | -0.14 | -1.06% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.09 | -0.09 | -0.13 | -0.12 | -0.07 | -0.11 | -0.10 | -0.05 | -0.03 | -0.09 | -0.10 | -0.05 | -0.02 | 0.04 | 0.03 | 0.02 | 0.04 | 0.03 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.07 | -0.30 | -1.09 |
| 2013 | -0.10 | 1.02 | 0.21 |
| 2014 | 0.25 | -2.34 | -3.17 |
| 2015 | 0.11 | -2.36 | -3.05 |
| 2016 | -0.06 | -0.61 | -1.27 |
| 2017 | -0.47 | 0.25 | -0.45 |
| 2018 | 0.08 | 3.57 | 2.84 |
| 2019 | -0.37 | -0.29 | -0.87 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.18 | -0.19 |
