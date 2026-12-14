# dx_roic_reinvestment

Incremental ROIC x reinvestment: rank of (change in TTM operating income / change in invested capital) times rank of invested-capital growth over q quarters, for firms whose invested capital (assets - current liabilities - cash) grew over 15% [q=8, rank].

Family D, catalogue idea FN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, best half-life | -0.46 |
| **Sharpe, net of 5 bps/side** | **-0.77** |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -1.92% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | -0.53% / -0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 32% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | 0.03 | 0.01 | 0.05 | 0.06 | 0.19 | -0.02 | 0.21 | 0.00 | -0.13 | -0.09 | 0.08 | -0.00 | 0.19 | 0.14 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.46 | -1.92% | 0.53% | 4.2% |
| 2 | -0.86 | -0.56 | -1.62% | 0.31% | 2.4% |
| 5 | -0.89 | -0.60 | -1.68% | 0.29% | 2.3% |
| 10 | -0.93 | -0.64 | -1.74% | 0.28% | 2.2% |
| 20 | -0.97 | -0.69 | -1.83% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.13 | 0.11 | 0.09 | 0.09 | 0.14 | 0.15 | 0.16 | 0.15 | 0.15 | 0.15 | 0.13 | 0.12 | 0.12 | 0.11 | 0.10 | 0.08 | 0.07 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.17 | -2.00 | -2.32 |
| 2013 | -0.19 | -0.86 | -1.24 |
| 2014 | -0.40 | -0.77 | -1.10 |
| 2015 | 0.33 | -0.10 | -0.36 |
| 2016 | 0.08 | 0.27 | -0.01 |
| 2017 | 0.43 | 0.32 | -0.03 |
| 2018 | 0.35 | -0.30 | -0.62 |
| 2019 | 0.68 | -0.43 | -0.71 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.20 | -0.15 |
