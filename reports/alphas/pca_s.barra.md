# pca_s.barra

Minus the Avellaneda-Lee PCA residual s-score (Phase 4 signal).

Family A, catalogue idea A13; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, best half-life | 0.47 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 8.6% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year | 0.12% / 0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.00 | -0.02 | -0.01 | -0.12 | 0.07 | 0.01 | -0.02 | 0.03 | 0.03 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.94 | 0.66 | -3.93% | 4.56% | 36.2% |
| 2 | -1.18 | 0.61 | -1.52% | 2.07% | 16.4% |
| 5 | -0.81 | 0.56 | -1.04% | 1.49% | 11.8% |
| 10 | -0.72 | 0.46 | -0.91% | 1.24% | 9.9% |
| 20 | -0.57 | 0.47 | -0.73% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.03 | -0.00 | -0.02 | 0.00 | 0.04 | 0.03 | 0.05 | 0.02 | -0.01 | 0.06 | 0.03 | 0.02 | 0.01 | 0.02 | 0.00 | -0.08 | -0.05 | -0.04 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 1.39 | 0.27 |
| 2013 | 0.38 | 1.57 | 0.41 |
| 2014 | 0.05 | -0.33 | -1.37 |
| 2015 | -0.24 | -1.65 | -2.71 |
| 2016 | 0.40 | 0.48 | -0.39 |
| 2017 | -0.31 | 0.28 | -0.81 |
| 2018 | -0.20 | 0.66 | -0.35 |
| 2019 | -0.08 | 1.60 | 0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.00 | 0.17 |
