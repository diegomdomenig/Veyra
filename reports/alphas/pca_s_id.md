# pca_s_id

Minus the PCA s-score built from intraday (open-to-close) returns.

Family A, catalogue idea A1,A13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, best half-life | 0.55 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year | 0.35% / 0.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.17 | 0.08 | -0.05 | 0.02 | -0.08 | -0.20 | 0.04 | -0.12 | 0.00 | 0.07 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.39 | 0.98 | -3.15% | 4.19% | 33.2% |
| 2 | -0.83 | 0.85 | -1.06% | 1.90% | 15.1% |
| 5 | -0.46 | 0.79 | -0.60% | 1.37% | 10.9% |
| 10 | -0.35 | 0.69 | -0.46% | 1.13% | 8.9% |
| 20 | -0.32 | 0.55 | -0.45% | 0.96% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.07 | 0.08 | 0.07 | 0.11 | 0.16 | 0.17 | 0.08 | 0.10 | 0.10 | 0.07 | 0.08 | 0.04 | 0.07 | 0.08 | 0.12 | 0.09 | 0.05 | 0.02 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 1.93 | 1.05 |
| 2013 | 0.39 | 2.16 | 1.09 |
| 2014 | 0.14 | -0.33 | -1.22 |
| 2015 | 0.08 | -0.48 | -1.37 |
| 2016 | 0.25 | -0.33 | -1.04 |
| 2017 | 0.13 | 0.91 | -0.10 |
| 2018 | 0.22 | 0.90 | 0.03 |
| 2019 | 0.06 | 0.24 | -0.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.00 | 0.43 |
