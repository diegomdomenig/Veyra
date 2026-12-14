# dx_activist_13d_drift__h63_z

First-time activist 13D (board / strategy / sale / buyback / management / engagement intent, no deal), linearly decaying score over 63 sessions from `known` [h=63, z].

Family D, catalogue idea O13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year | -0.82% / 0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.07 | 0.00 | 0.02 | -0.01 | -0.10 | 0.01 | -0.03 | 0.05 | 0.02 | 0.10 | 0.02 | 0.11 | -0.04 | 0.03 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | -0.16 | -2.22% | 0.99% | 7.8% |
| 2 | -0.27 | -0.10 | -1.63% | 0.78% | 6.2% |
| 5 | -0.22 | -0.06 | -1.26% | 0.67% | 5.3% |
| 10 | -0.27 | -0.12 | -1.49% | 0.60% | 4.7% |
| 20 | -0.42 | -0.27 | -2.08% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.29 | 0.26 | 0.29 | 0.29 | 0.24 | 0.20 | 0.16 | 0.18 | 0.20 | 0.21 | 0.27 | 0.27 | 0.29 | 0.36 | 0.41 | 0.43 | 0.45 | 0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | 2.13 | 1.95 |
| 2013 | 0.55 | -2.16 | -2.32 |
| 2014 | 1.28 | -0.39 | -0.55 |
| 2015 | 0.26 | -0.49 | -0.71 |
| 2016 | -0.20 | 0.40 | 0.25 |
| 2017 | 0.49 | -1.01 | -1.18 |
| 2018 | -1.16 | -0.58 | -0.75 |
| 2019 | 0.62 | 0.91 | 0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.31 | 0.22 |
