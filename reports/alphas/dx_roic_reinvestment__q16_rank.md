# dx_roic_reinvestment__q16_rank

Incremental ROIC x reinvestment: rank of (change in TTM operating income / change in invested capital) times rank of invested-capital growth over q quarters, for firms whose invested capital (assets - current liabilities - cash) grew over 15% [q=16, rank].

Family D, catalogue idea FN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, best half-life | -0.13 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.39% / -0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 32% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.01 | 0.05 | 0.07 | 0.08 | 0.23 | -0.00 | 0.22 | -0.02 | -0.18 | -0.14 | 0.02 | -0.12 | 0.18 | 0.14 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.29 | -1.25% | 0.45% | 3.6% |
| 2 | -0.42 | -0.13 | -0.79% | 0.32% | 2.6% |
| 5 | -0.44 | -0.15 | -0.82% | 0.31% | 2.4% |
| 10 | -0.47 | -0.19 | -0.87% | 0.30% | 2.4% |
| 20 | -0.50 | -0.22 | -0.92% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | 0.15 | 0.14 | 0.11 | 0.10 | 0.10 | 0.08 | 0.08 | 0.06 | 0.06 | 0.08 | 0.08 | 0.09 | 0.09 | 0.07 | 0.08 | 0.09 | 0.07 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.54 | -0.68 |
| 2013 | 0.49 | -0.18 | -0.54 |
| 2014 | -0.44 | 0.47 | 0.12 |
| 2015 | 0.38 | 0.11 | -0.21 |
| 2016 | -0.12 | -1.24 | -1.53 |
| 2017 | 0.06 | -0.14 | -0.46 |
| 2018 | 0.28 | -0.03 | -0.34 |
| 2019 | 0.71 | 0.49 | 0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | -0.13 | 0.23 |
