# dx_div_change_drift__h120_z

Dividend changes at the ex-date: +1 for initiations (first payment in 504 sessions) and raises over 15%, -1 for cuts over 10% and for an omitted quarterly payment (1.5x the last gap + 10 sessions), held h sessions (a later ordinary payment ends it) [h=120, z].

Family D, catalogue idea CA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.40 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 0.29% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.02 | -0.01 | 0.07 | -0.05 | 0.11 | 0.01 | 0.18 | 0.00 | -0.01 | -0.10 | 0.06 | -0.05 | 0.04 | 0.07 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.50 | -0.16% | 0.86% | 6.8% |
| 2 | 0.01 | 0.47 | 0.03% | 0.62% | 4.9% |
| 5 | 0.02 | 0.43 | 0.03% | 0.53% | 4.2% |
| 10 | 0.01 | 0.40 | 0.02% | 0.47% | 3.7% |
| 20 | -0.04 | 0.34 | -0.06% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.24 | -0.24 | -0.23 | -0.26 | -0.25 | -0.27 | -0.30 | -0.30 | -0.24 | -0.26 | -0.25 | -0.23 | -0.26 | -0.30 | -0.30 | -0.30 | -0.30 | -0.33 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.23 | 1.53 | 1.09 |
| 2013 | -0.72 | 0.92 | 0.44 |
| 2014 | -0.28 | 0.69 | 0.19 |
| 2015 | -0.38 | 1.47 | 1.10 |
| 2016 | 0.69 | 0.57 | 0.24 |
| 2017 | -0.94 | 1.46 | 1.02 |
| 2018 | 0.27 | -1.05 | -1.50 |
| 2019 | -0.30 | -1.90 | -2.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.31 | -0.22 |
