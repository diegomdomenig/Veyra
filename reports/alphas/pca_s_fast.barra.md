# pca_s_fast.barra

PCA s-score only where the fitted half-life is at most 10 sessions.

Family A, catalogue idea A13,A14; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.82** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 8.1% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year | -0.06% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.01 | -0.02 | -0.00 | -0.11 | 0.09 | 0.00 | 0.02 | 0.02 | 0.03 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.83 | 0.53 | -5.27% | 5.75% | 45.6% |
| 2 | -1.18 | 0.66 | -1.45% | 2.00% | 15.9% |
| 5 | -0.98 | 0.42 | -1.19% | 1.45% | 11.5% |
| 10 | -0.95 | 0.24 | -1.16% | 1.19% | 9.5% |
| 20 | -0.82 | 0.19 | -1.02% | 1.01% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | -0.02 | -0.01 | 0.01 | 0.08 | 0.08 | 0.06 | 0.02 | -0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | -0.07 | -0.05 | 0.01 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | -0.11 | -1.21 |
| 2013 | 0.33 | 1.02 | -0.06 |
| 2014 | 0.05 | -0.48 | -1.54 |
| 2015 | -0.26 | -1.32 | -2.37 |
| 2016 | 0.47 | 0.35 | -0.52 |
| 2017 | -0.15 | -0.14 | -1.18 |
| 2018 | -0.12 | 0.85 | -0.10 |
| 2019 | -0.02 | 1.33 | 0.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.01 | 0.19 |
