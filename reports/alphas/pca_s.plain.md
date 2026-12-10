# pca_s.plain

Minus the Avellaneda-Lee PCA residual s-score (Phase 4 signal).

Family A, catalogue idea A13; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, best half-life | 0.62 |
| **Sharpe, net of 5 bps/side** | **-0.19** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year | 0.33% / 0.64% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.24 | 0.14 | -0.08 | -0.01 | -0.12 | -0.20 | -0.05 | -0.11 | 0.06 | 0.11 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.09 | 0.97 | -3.01% | 4.16% | 33.0% |
| 2 | -0.58 | 0.95 | -0.82% | 1.90% | 15.1% |
| 5 | -0.25 | 0.89 | -0.36% | 1.37% | 10.9% |
| 10 | -0.20 | 0.76 | -0.29% | 1.13% | 9.0% |
| 20 | -0.19 | 0.62 | -0.28% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.08 | 0.10 | 0.10 | 0.15 | 0.21 | 0.16 | 0.16 | 0.13 | 0.10 | 0.11 | 0.09 | 0.10 | 0.10 | 0.06 | 0.11 | 0.07 | 0.06 | 0.04 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | 2.90 | 2.00 |
| 2013 | 0.57 | 2.14 | 1.11 |
| 2014 | 0.27 | -1.17 | -1.94 |
| 2015 | 0.04 | -1.55 | -2.29 |
| 2016 | 0.34 | 1.64 | 0.95 |
| 2017 | -0.03 | 0.82 | -0.10 |
| 2018 | 0.29 | 0.15 | -0.64 |
| 2019 | -0.18 | 0.83 | 0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.17 | 0.39 |
