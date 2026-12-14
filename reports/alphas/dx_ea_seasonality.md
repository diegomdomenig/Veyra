# dx_ea_seasonality

Earnings seasonality (EA4 + C6): mean percentile rank of the coming fiscal quarter's net income among the last 20 known quarters, minus 0.5, from w sessions before the expected announcement (last year's same-quarter release + 364 days) to 2 after [w=10, rank].

Family D, catalogue idea EA4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0035 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-0.64** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 5.9% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year | 0.34% / -0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.05 | 0.05 | -0.06 | -0.01 | 0.04 | -0.10 | 0.01 | -0.08 | -0.03 | 0.09 | -0.01 | -0.07 | -0.04 | -0.04 | 0.04 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | -0.02 | -4.13% | 3.83% | 30.4% |
| 2 | -0.81 | 0.11 | -2.33% | 2.40% | 19.1% |
| 5 | -0.78 | 0.09 | -1.69% | 1.64% | 13.0% |
| 10 | -0.78 | 0.08 | -1.20% | 1.07% | 8.5% |
| 20 | -0.64 | 0.14 | -0.82% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | -0.04 | -0.07 | -0.06 | 0.00 | -0.05 | -0.01 | 0.04 | 0.11 | 0.02 | -0.05 | 0.00 | 0.04 | 0.03 | -0.02 | -0.16 | -0.11 | -0.19 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | 0.23 | -0.60 |
| 2013 | -0.01 | 1.66 | 0.73 |
| 2014 | 0.28 | -2.15 | -3.08 |
| 2015 | -0.09 | -1.70 | -2.42 |
| 2016 | -0.53 | -0.72 | -1.46 |
| 2017 | -0.66 | 0.36 | -0.42 |
| 2018 | 0.13 | 3.72 | 2.92 |
| 2019 | 0.36 | -0.01 | -0.67 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.11 | -0.18 |
