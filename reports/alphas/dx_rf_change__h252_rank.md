# dx_rf_change__h252_rank

Risk-factor stability: cosine similarity of the 10-K Item 1A to the firm's previous 10-K Item 1A (low = large edits = sell), held h sessions after the 10-K [h=252, rank].

Family D, catalogue idea TX1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.00** |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.33% |
| long leg / short leg excess return a year | 0.50% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.04 | 0.00 | 0.04 | -0.03 | 0.13 | 0.05 | 0.09 | -0.02 | -0.12 | -0.14 | 0.04 | -0.26 | 0.04 | 0.10 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.44 | -0.04% | 0.31% | 2.5% |
| 2 | -0.00 | 0.43 | -0.01% | 0.26% | 2.1% |
| 5 | -0.00 | 0.42 | -0.00% | 0.25% | 2.0% |
| 10 | -0.01 | 0.41 | -0.01% | 0.24% | 1.9% |
| 20 | -0.01 | 0.39 | -0.01% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.16 | 0.17 | 0.17 | 0.16 | 0.17 | 0.16 | 0.17 | 0.17 | 0.17 | 0.16 | 0.17 | 0.16 | 0.16 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 0.41 | 0.00 |
| 2013 | -0.03 | -0.42 | -0.86 |
| 2014 | 0.24 | 0.47 | 0.06 |
| 2015 | 0.41 | 1.05 | 0.64 |
| 2016 | 0.04 | -0.69 | -1.08 |
| 2017 | 0.11 | 1.67 | 1.22 |
| 2018 | 0.39 | 1.58 | 1.17 |
| 2019 | -0.11 | -0.68 | -1.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.25 | 0.02 |
