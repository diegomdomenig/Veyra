# pca_s_vwap

Minus the PCA s-score built from VWAP-to-VWAP returns.

Family A, catalogue idea A1,A13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, best half-life | 0.73 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year | 0.28% / 0.78% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.14 | 0.07 | -0.08 | -0.01 | 0.09 | -0.11 | -0.16 | -0.04 | -0.10 | 0.06 | 0.12 | 0.03 | 0.07 | -0.02 | 0.08 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.34 | 0.89 | -3.13% | 4.08% | 32.3% |
| 2 | -0.72 | 0.91 | -0.94% | 1.90% | 15.0% |
| 5 | -0.28 | 0.94 | -0.38% | 1.37% | 10.9% |
| 10 | -0.17 | 0.86 | -0.23% | 1.13% | 9.0% |
| 20 | -0.15 | 0.73 | -0.21% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.08 | 0.10 | 0.14 | 0.17 | 0.20 | 0.19 | 0.17 | 0.15 | 0.18 | 0.12 | 0.08 | 0.09 | 0.10 | 0.11 | 0.16 | 0.13 | 0.10 | 0.07 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 2.33 | 1.43 |
| 2013 | 0.41 | 2.01 | 0.96 |
| 2014 | 0.27 | -0.19 | -1.13 |
| 2015 | 0.10 | -1.26 | -2.10 |
| 2016 | 0.12 | 1.80 | 1.02 |
| 2017 | -0.03 | 0.22 | -0.71 |
| 2018 | 0.21 | 0.42 | -0.40 |
| 2019 | -0.14 | 0.72 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.12 | 0.30 |
