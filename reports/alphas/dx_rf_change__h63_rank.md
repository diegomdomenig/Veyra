# dx_rf_change__h63_rank

Risk-factor stability: cosine similarity of the 10-K Item 1A to the firm's previous 10-K Item 1A (low = large edits = sell), held h sessions after the 10-K [h=63, rank].

Family D, catalogue idea TX1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | 0.52 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | 0.77% / -0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 23% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.05 | 0.00 | 0.03 | -0.02 | 0.13 | 0.04 | 0.09 | -0.02 | -0.13 | -0.15 | 0.02 | -0.26 | 0.03 | 0.10 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.11 | -1.43% | 1.58% | 12.5% |
| 2 | 0.08 | 0.53 | 0.10% | 0.28% | 2.2% |
| 5 | 0.10 | 0.53 | 0.12% | 0.26% | 2.1% |
| 10 | 0.11 | 0.53 | 0.13% | 0.25% | 2.0% |
| 20 | 0.11 | 0.52 | 0.14% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.19 | 0.21 | 0.25 | 0.18 | 0.20 | 0.25 | 0.25 | 0.28 | 0.22 | 0.26 | 0.29 | 0.18 | 0.00 | 0.20 | 0.28 | 0.24 | 0.28 | 0.29 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 0.61 | 0.23 |
| 2013 | -0.27 | -0.28 | -0.71 |
| 2014 | 0.28 | 0.40 | -0.00 |
| 2015 | 0.22 | 1.39 | 1.00 |
| 2016 | 0.18 | -0.69 | -1.06 |
| 2017 | 0.20 | 1.97 | 1.55 |
| 2018 | 0.50 | 1.05 | 0.65 |
| 2019 | 0.62 | -0.26 | -0.71 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.46 | -0.11 |
