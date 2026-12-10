# pca_s_fast

PCA s-score only where the fitted half-life is at most 10 sessions.

Family A, catalogue idea A13,A14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, best half-life | 0.86 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 10.5% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year | 0.64% / 0.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.12 | 0.03 | -0.08 | -0.01 | 0.10 | -0.02 | -0.22 | 0.01 | -0.05 | 0.03 | 0.06 | 0.01 | 0.03 | -0.02 | 0.07 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.13 | 0.85 | -4.41% | 5.36% | 42.5% |
| 2 | -0.59 | 1.03 | -0.76% | 1.83% | 14.5% |
| 5 | -0.37 | 0.86 | -0.48% | 1.33% | 10.5% |
| 10 | -0.40 | 0.63 | -0.52% | 1.08% | 8.6% |
| 20 | -0.44 | 0.41 | -0.60% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.10 | 0.06 | 0.10 | 0.15 | 0.24 | 0.19 | 0.16 | 0.12 | 0.08 | 0.08 | 0.05 | 0.06 | 0.09 | 0.08 | 0.15 | 0.10 | 0.07 | 0.09 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 1.63 | 0.32 |
| 2013 | 0.45 | 1.77 | 0.43 |
| 2014 | 0.28 | 0.14 | -1.18 |
| 2015 | -0.04 | -0.30 | -1.61 |
| 2016 | 0.45 | 1.00 | -0.01 |
| 2017 | 0.05 | 0.24 | -1.10 |
| 2018 | 0.32 | 1.10 | -0.06 |
| 2019 | -0.02 | 1.25 | 0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.16 | 0.40 |
