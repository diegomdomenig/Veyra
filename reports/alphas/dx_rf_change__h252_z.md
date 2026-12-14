# dx_rf_change__h252_z

Risk-factor stability: cosine similarity of the 10-K Item 1A to the firm's previous 10-K Item 1A (low = large edits = sell), held h sessions after the 10-K [h=252, z].

Family D, catalogue idea TX1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, best half-life | 0.99 |
| **Sharpe, net of 5 bps/side** | **0.67** |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 0.37% / 1.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | 0.02 | -0.02 | 0.06 | -0.06 | 0.06 | 0.05 | 0.00 | -0.00 | -0.05 | -0.12 | 0.10 | -0.24 | 0.01 | 0.09 | 0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.49 | 0.87 | 0.77% | 0.35% | 2.8% |
| 2 | 0.57 | 0.92 | 0.89% | 0.29% | 2.3% |
| 5 | 0.59 | 0.93 | 0.92% | 0.27% | 2.2% |
| 10 | 0.63 | 0.96 | 0.96% | 0.26% | 2.1% |
| 20 | 0.67 | 0.99 | 1.02% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.10 | 0.09 | 0.10 | 0.12 | 0.11 | 0.12 | 0.11 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 0.48 | 0.12 |
| 2013 | -0.16 | 1.37 | 1.07 |
| 2014 | 0.28 | 1.39 | 1.06 |
| 2015 | 0.45 | 0.98 | 0.60 |
| 2016 | -0.12 | -0.43 | -0.72 |
| 2017 | 0.16 | 1.76 | 1.40 |
| 2018 | 0.36 | 2.38 | 2.08 |
| 2019 | -0.27 | 0.16 | -0.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.16 | -0.04 |
