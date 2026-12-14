# dx_rf_change__h63_z

Risk-factor stability: cosine similarity of the 10-K Item 1A to the firm's previous 10-K Item 1A (low = large edits = sell), held h sessions after the 10-K [h=63, z].

Family D, catalogue idea TX1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 1.02 |
| **Sharpe, net of 5 bps/side** | **0.68** |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.62 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.64% / 0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 23% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | 0.05 | -0.01 | 0.05 | -0.07 | 0.07 | 0.04 | 0.00 | 0.01 | -0.05 | -0.11 | 0.07 | -0.20 | 0.00 | 0.07 | 0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.02 | -2.03% | 1.68% | 13.3% |
| 2 | 0.56 | 0.93 | 0.84% | 0.32% | 2.6% |
| 5 | 0.61 | 0.96 | 0.93% | 0.29% | 2.3% |
| 10 | 0.65 | 0.99 | 1.00% | 0.28% | 2.2% |
| 20 | 0.68 | 1.02 | 1.06% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.11 | 0.20 | 0.17 | 0.19 | 0.10 | 0.22 | 0.09 | 0.12 | 0.07 | 0.23 | 0.24 | 0.19 | -0.00 | 0.18 | 0.28 | 0.17 | 0.22 | 0.17 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.18 | 0.80 | 0.46 |
| 2013 | -0.23 | 1.67 | 1.35 |
| 2014 | 0.06 | 1.22 | 0.88 |
| 2015 | 0.63 | 1.39 | 1.02 |
| 2016 | 0.12 | -0.47 | -0.76 |
| 2017 | 0.08 | 1.86 | 1.49 |
| 2018 | 0.37 | 1.95 | 1.63 |
| 2019 | 0.36 | 0.15 | -0.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | 0.51 | -0.25 |
