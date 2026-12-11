# pca_s.vol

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
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 7.9% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 0.60% / 0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.15 | 0.04 | -0.09 | -0.01 | 0.12 | -0.12 | -0.15 | -0.01 | -0.10 | 0.04 | 0.09 | 0.03 | 0.04 | -0.01 | 0.08 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.97 | 1.01 | -3.34% | 4.22% | 33.5% |
| 2 | -1.04 | 0.96 | -1.13% | 1.93% | 15.3% |
| 5 | -0.60 | 0.89 | -0.66% | 1.40% | 11.1% |
| 10 | -0.49 | 0.77 | -0.55% | 1.16% | 9.2% |
| 20 | -0.40 | 0.68 | -0.46% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.08 | 0.09 | 0.10 | 0.14 | 0.21 | 0.15 | 0.13 | 0.10 | 0.08 | 0.09 | 0.06 | 0.07 | 0.07 | 0.07 | 0.12 | 0.08 | 0.06 | 0.04 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | 2.44 | 1.31 |
| 2013 | 0.58 | 2.37 | 1.08 |
| 2014 | 0.27 | -0.45 | -1.57 |
| 2015 | 0.02 | -1.89 | -2.93 |
| 2016 | 0.30 | 0.99 | 0.03 |
| 2017 | -0.04 | 1.08 | -0.17 |
| 2018 | 0.23 | 0.47 | -0.49 |
| 2019 | -0.12 | 0.95 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.18 | 0.38 |
