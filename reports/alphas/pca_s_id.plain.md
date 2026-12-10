# pca_s_id.plain

Minus the PCA s-score built from intraday (open-to-close) returns.

Family A, catalogue idea A1,A13; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 7.6% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year | 0.25% / 0.41% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.23 | 0.13 | -0.05 | 0.03 | -0.08 | -0.22 | 0.03 | -0.12 | -0.01 | 0.10 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.38 | 0.83 | -3.28% | 4.18% | 33.2% |
| 2 | -0.90 | 0.71 | -1.19% | 1.90% | 15.1% |
| 5 | -0.56 | 0.65 | -0.75% | 1.37% | 10.8% |
| 10 | -0.45 | 0.56 | -0.61% | 1.12% | 8.9% |
| 20 | -0.40 | 0.44 | -0.57% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.06 | 0.07 | 0.05 | 0.09 | 0.15 | 0.15 | 0.07 | 0.08 | 0.09 | 0.08 | 0.08 | 0.05 | 0.06 | 0.07 | 0.10 | 0.07 | 0.05 | 0.03 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.03 | 1.62 | 0.75 |
| 2013 | 0.35 | 1.97 | 0.92 |
| 2014 | 0.12 | -0.69 | -1.47 |
| 2015 | 0.03 | -0.63 | -1.43 |
| 2016 | 0.28 | -0.22 | -0.93 |
| 2017 | 0.12 | 0.86 | -0.12 |
| 2018 | 0.25 | 0.86 | 0.01 |
| 2019 | 0.04 | 0.45 | -0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.01 | 0.43 |
