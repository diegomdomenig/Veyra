# pca_s_vwap.vol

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
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | 0.63 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 7.9% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 0.42% / 0.33% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.14 | 0.05 | -0.07 | -0.01 | 0.08 | -0.14 | -0.15 | -0.05 | -0.09 | 0.05 | 0.11 | 0.04 | 0.06 | -0.01 | 0.07 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.16 | -0.21 | -4.61% | 4.13% | 32.8% |
| 2 | -1.56 | 0.46 | -1.68% | 1.93% | 15.3% |
| 5 | -0.86 | 0.66 | -0.93% | 1.40% | 11.1% |
| 10 | -0.60 | 0.67 | -0.67% | 1.16% | 9.2% |
| 20 | -0.46 | 0.63 | -0.52% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.09 | 0.14 | 0.17 | 0.19 | 0.17 | 0.16 | 0.13 | 0.17 | 0.11 | 0.08 | 0.09 | 0.10 | 0.10 | 0.15 | 0.13 | 0.11 | 0.08 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 1.94 | 0.84 |
| 2013 | 0.36 | 2.10 | 0.80 |
| 2014 | 0.27 | 0.23 | -0.92 |
| 2015 | 0.08 | -1.63 | -2.67 |
| 2016 | 0.08 | 1.30 | 0.29 |
| 2017 | -0.09 | 0.17 | -1.04 |
| 2018 | 0.13 | 0.68 | -0.32 |
| 2019 | -0.19 | 0.56 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.10 | 0.21 |
