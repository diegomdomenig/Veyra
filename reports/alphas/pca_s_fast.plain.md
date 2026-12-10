# pca_s_fast.plain

PCA s-score only where the fitted half-life is at most 10 sessions.

Family A, catalogue idea A13,A14; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, best half-life | 0.74 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 10.5% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year | 0.59% / 0.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.15 | 0.09 | -0.06 | -0.02 | -0.03 | -0.23 | -0.02 | -0.05 | 0.02 | 0.07 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.02 | 0.77 | -4.45% | 5.34% | 42.4% |
| 2 | -0.62 | 0.92 | -0.84% | 1.82% | 14.5% |
| 5 | -0.43 | 0.74 | -0.58% | 1.32% | 10.5% |
| 10 | -0.47 | 0.49 | -0.65% | 1.08% | 8.5% |
| 20 | -0.52 | 0.27 | -0.75% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.10 | 0.07 | 0.09 | 0.15 | 0.24 | 0.20 | 0.18 | 0.14 | 0.10 | 0.11 | 0.08 | 0.09 | 0.10 | 0.07 | 0.13 | 0.07 | 0.04 | 0.08 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | 1.35 | 0.11 |
| 2013 | 0.43 | 1.62 | 0.28 |
| 2014 | 0.26 | -0.27 | -1.45 |
| 2015 | -0.00 | -0.43 | -1.64 |
| 2016 | 0.48 | 1.38 | 0.44 |
| 2017 | 0.06 | 0.34 | -0.98 |
| 2018 | 0.39 | 0.98 | -0.14 |
| 2019 | -0.11 | 0.90 | -0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.15 | 0.39 |
