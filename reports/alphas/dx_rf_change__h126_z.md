# dx_rf_change__h126_z

Risk-factor stability: cosine similarity of the 10-K Item 1A to the firm's previous 10-K Item 1A (low = large edits = sell), held h sessions after the 10-K [h=126, z].

Family D, catalogue idea TX1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, best half-life | 1.05 |
| **Sharpe, net of 5 bps/side** | **0.68** |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.58% / 1.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.00 | 0.04 | -0.02 | 0.05 | -0.08 | 0.06 | 0.04 | -0.00 | 0.02 | -0.03 | -0.10 | 0.08 | -0.21 | -0.00 | 0.07 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.49 | 0.17% | 0.96% | 7.6% |
| 2 | 0.68 | 1.05 | 1.03% | 0.31% | 2.5% |
| 5 | 0.65 | 1.01 | 0.99% | 0.29% | 2.3% |
| 10 | 0.64 | 0.99 | 0.98% | 0.27% | 2.2% |
| 20 | 0.65 | 0.98 | 0.98% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.31 | 0.32 | 0.27 | 0.27 | 0.22 | 0.18 | 0.19 | 0.12 | 0.05 | 0.04 | 0.06 | 0.07 | 0.08 | 0.12 | 0.16 | 0.12 | 0.14 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.13 | 0.73 | 0.33 |
| 2013 | 0.42 | 1.92 | 1.57 |
| 2014 | 0.27 | 1.20 | 0.81 |
| 2015 | 1.01 | 1.37 | 0.95 |
| 2016 | 0.36 | -0.22 | -0.53 |
| 2017 | 0.35 | 1.27 | 0.85 |
| 2018 | 0.45 | 1.84 | 1.48 |
| 2019 | 0.09 | 0.56 | 0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.30 | -0.05 |
