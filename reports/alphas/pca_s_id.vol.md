# pca_s_id.vol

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
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, best half-life | 0.63 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 7.8% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year | 0.58% / 0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.14 | 0.03 | -0.07 | -0.02 | 0.10 | -0.09 | -0.18 | 0.04 | -0.12 | -0.01 | 0.07 | 0.03 | 0.03 | -0.02 | 0.08 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.10 | 1.06 | -3.32% | 4.21% | 33.4% |
| 2 | -1.18 | 0.91 | -1.23% | 1.92% | 15.3% |
| 5 | -0.71 | 0.86 | -0.74% | 1.39% | 11.0% |
| 10 | -0.54 | 0.77 | -0.58% | 1.15% | 9.1% |
| 20 | -0.49 | 0.63 | -0.54% | 0.99% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.07 | 0.08 | 0.08 | 0.12 | 0.16 | 0.17 | 0.09 | 0.10 | 0.10 | 0.07 | 0.08 | 0.04 | 0.07 | 0.09 | 0.12 | 0.09 | 0.05 | 0.02 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 1.57 | 0.50 |
| 2013 | 0.38 | 2.42 | 1.09 |
| 2014 | 0.15 | 0.15 | -0.96 |
| 2015 | 0.07 | -0.40 | -1.56 |
| 2016 | 0.23 | -0.33 | -1.31 |
| 2017 | 0.14 | 0.92 | -0.41 |
| 2018 | 0.23 | 0.54 | -0.52 |
| 2019 | 0.07 | 0.61 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.00 | 0.43 |
