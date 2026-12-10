# pca_s_vwap.plain

Minus the PCA s-score built from VWAP-to-VWAP returns.

Family A, catalogue idea A1,A13; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, best half-life | 0.55 |
| **Sharpe, net of 5 bps/side** | **-0.27** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year | 0.17% / 0.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.23 | 0.14 | -0.06 | -0.02 | -0.15 | -0.20 | -0.10 | -0.10 | 0.07 | 0.11 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.34 | -0.25 | -4.68% | 4.08% | 32.4% |
| 2 | -1.14 | 0.43 | -1.55% | 1.89% | 15.0% |
| 5 | -0.56 | 0.62 | -0.77% | 1.37% | 10.9% |
| 10 | -0.36 | 0.62 | -0.51% | 1.13% | 9.0% |
| 20 | -0.27 | 0.55 | -0.40% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.08 | 0.12 | 0.15 | 0.19 | 0.17 | 0.16 | 0.13 | 0.16 | 0.13 | 0.12 | 0.13 | 0.12 | 0.09 | 0.15 | 0.12 | 0.10 | 0.09 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | 2.21 | 1.29 |
| 2013 | 0.37 | 1.93 | 0.89 |
| 2014 | 0.27 | -0.50 | -1.29 |
| 2015 | 0.05 | -1.45 | -2.21 |
| 2016 | 0.14 | 1.72 | 0.99 |
| 2017 | -0.09 | 0.23 | -0.68 |
| 2018 | 0.14 | 0.18 | -0.61 |
| 2019 | -0.28 | 0.70 | -0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.09 | 0.21 |
