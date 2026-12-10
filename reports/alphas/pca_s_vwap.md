# pca_s_vwap

Minus the PCA s-score built from VWAP-to-VWAP returns.

Family A, catalogue idea A1,A13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.08 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year | 0.22% / 0.72% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.14 | 0.06 | -0.08 | -0.02 | 0.10 | -0.11 | -0.16 | -0.04 | -0.10 | 0.06 | 0.13 | 0.03 | 0.08 | -0.02 | 0.08 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.39 | -0.17 | -4.57% | 4.09% | 32.4% |
| 2 | -1.07 | 0.56 | -1.41% | 1.90% | 15.1% |
| 5 | -0.47 | 0.75 | -0.63% | 1.38% | 10.9% |
| 10 | -0.29 | 0.74 | -0.39% | 1.13% | 9.0% |
| 20 | -0.23 | 0.65 | -0.31% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.09 | 0.14 | 0.17 | 0.19 | 0.17 | 0.16 | 0.13 | 0.17 | 0.11 | 0.08 | 0.09 | 0.10 | 0.10 | 0.15 | 0.13 | 0.11 | 0.08 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 2.18 | 1.26 |
| 2013 | 0.36 | 1.88 | 0.83 |
| 2014 | 0.27 | -0.09 | -1.03 |
| 2015 | 0.08 | -1.27 | -2.10 |
| 2016 | 0.08 | 1.52 | 0.75 |
| 2017 | -0.09 | 0.07 | -0.86 |
| 2018 | 0.13 | 0.43 | -0.38 |
| 2019 | -0.19 | 0.74 | -0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.10 | 0.21 |
