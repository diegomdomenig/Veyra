# pca_s

Minus the Avellaneda-Lee PCA residual s-score (Phase 4 signal).

Family A, catalogue idea A13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year | 0.36% / 0.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.16 | 0.05 | -0.10 | -0.01 | 0.14 | -0.08 | -0.16 | 0.01 | -0.11 | 0.05 | 0.10 | 0.02 | 0.05 | -0.03 | 0.08 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.17 | 1.03 | -3.00% | 4.17% | 33.1% |
| 2 | -0.59 | 1.01 | -0.79% | 1.90% | 15.1% |
| 5 | -0.24 | 0.96 | -0.32% | 1.37% | 10.9% |
| 10 | -0.18 | 0.84 | -0.24% | 1.13% | 9.0% |
| 20 | -0.16 | 0.70 | -0.22% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.08 | 0.09 | 0.10 | 0.14 | 0.21 | 0.15 | 0.13 | 0.10 | 0.08 | 0.09 | 0.06 | 0.07 | 0.07 | 0.07 | 0.12 | 0.08 | 0.06 | 0.04 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | 2.86 | 1.94 |
| 2013 | 0.58 | 2.23 | 1.20 |
| 2014 | 0.27 | -0.92 | -1.84 |
| 2015 | 0.02 | -1.41 | -2.26 |
| 2016 | 0.30 | 1.31 | 0.60 |
| 2017 | -0.04 | 0.68 | -0.27 |
| 2018 | 0.23 | 0.30 | -0.52 |
| 2019 | -0.12 | 0.91 | 0.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.18 | 0.38 |
