# pca_s_vwap.barra

Minus the PCA s-score built from VWAP-to-VWAP returns.

Family A, catalogue idea A1,A13; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **-0.61** |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 8.6% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year | 0.02% / 0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.00 | -0.02 | -0.01 | -0.14 | 0.05 | -0.03 | -0.02 | 0.04 | 0.03 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.22 | -0.56 | -5.51% | 4.54% | 36.0% |
| 2 | -1.58 | 0.25 | -2.00% | 2.06% | 16.4% |
| 5 | -0.99 | 0.41 | -1.23% | 1.49% | 11.9% |
| 10 | -0.80 | 0.40 | -1.00% | 1.24% | 9.9% |
| 20 | -0.61 | 0.44 | -0.77% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.06 | 0.01 | 0.03 | 0.04 | 0.04 | 0.06 | 0.08 | 0.04 | 0.09 | 0.09 | 0.06 | 0.05 | 0.03 | 0.06 | 0.02 | -0.03 | 0.00 | 0.00 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 0.80 | -0.32 |
| 2013 | 0.20 | 1.56 | 0.33 |
| 2014 | 0.04 | 0.55 | -0.53 |
| 2015 | -0.18 | -1.53 | -2.54 |
| 2016 | 0.21 | 0.85 | -0.08 |
| 2017 | -0.34 | -0.38 | -1.44 |
| 2018 | -0.22 | 0.68 | -0.30 |
| 2019 | -0.14 | 1.30 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.05 | 0.00 |
