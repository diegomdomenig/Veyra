# dx_activist_13d_drift__h126_z

First-time activist 13D (board / strategy / sale / buyback / management / engagement intent, no deal), linearly decaying score over 126 sessions from `known` [h=126, z].

Family D, catalogue idea O13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0112 / -1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.96 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, best half-life | -0.34 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -2.33% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year | -1.38% / -0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.02 | -0.04 | -0.00 | 0.00 | -0.02 | -0.09 | -0.04 | -0.03 | -0.01 | 0.02 | 0.14 | 0.01 | 0.12 | -0.04 | 0.04 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | -0.32 | -2.40% | 0.65% | 5.1% |
| 2 | -0.51 | -0.34 | -2.33% | 0.53% | 4.2% |
| 5 | -0.54 | -0.38 | -2.46% | 0.49% | 3.9% |
| 10 | -0.65 | -0.49 | -2.87% | 0.46% | 3.6% |
| 20 | -0.78 | -0.62 | -3.27% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.24 | 0.25 | 0.24 | 0.24 | 0.22 | 0.20 | 0.19 | 0.18 | 0.20 | 0.22 | 0.23 | 0.25 | 0.25 | 0.24 | 0.25 | 0.28 | 0.32 | 0.32 | 0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.40 | 1.58 | 1.41 |
| 2013 | 0.51 | -1.82 | -1.99 |
| 2014 | 1.18 | -0.82 | -1.01 |
| 2015 | 0.32 | -0.44 | -0.65 |
| 2016 | -0.56 | -0.35 | -0.50 |
| 2017 | 0.33 | -0.68 | -0.87 |
| 2018 | -0.95 | -1.24 | -1.42 |
| 2019 | 0.74 | 0.44 | 0.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.14 | 0.29 |
