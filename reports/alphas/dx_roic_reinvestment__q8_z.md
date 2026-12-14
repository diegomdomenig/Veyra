# dx_roic_reinvestment__q8_z

Incremental ROIC x reinvestment: rank of (change in TTM operating income / change in invested capital) times rank of invested-capital growth over q quarters, for firms whose invested capital (assets - current liabilities - cash) grew over 15% [q=8, z].

Family D, catalogue idea FN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, best half-life | -0.34 |
| **Sharpe, net of 5 bps/side** | **-0.62** |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.73% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year | -0.56% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 32% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | 0.07 | -0.01 | 0.04 | 0.09 | 0.21 | -0.01 | 0.21 | -0.02 | -0.14 | -0.11 | 0.04 | -0.05 | 0.22 | 0.15 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.34 | -1.73% | 0.52% | 4.1% |
| 2 | -0.75 | -0.48 | -1.59% | 0.32% | 2.5% |
| 5 | -0.78 | -0.52 | -1.65% | 0.30% | 2.4% |
| 10 | -0.82 | -0.56 | -1.71% | 0.29% | 2.3% |
| 20 | -0.86 | -0.60 | -1.80% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.14 | 0.13 | 0.12 | 0.12 | 0.14 | 0.16 | 0.17 | 0.17 | 0.16 | 0.16 | 0.14 | 0.14 | 0.13 | 0.11 | 0.10 | 0.09 | 0.08 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | -1.96 | -2.26 |
| 2013 | -0.24 | -0.87 | -1.19 |
| 2014 | -0.36 | -0.78 | -1.08 |
| 2015 | 0.42 | 0.26 | 0.02 |
| 2016 | 0.06 | 0.31 | 0.05 |
| 2017 | 0.42 | 0.62 | 0.31 |
| 2018 | 0.39 | -0.22 | -0.50 |
| 2019 | 0.62 | -0.31 | -0.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.22 | -0.13 |
