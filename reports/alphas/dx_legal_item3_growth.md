# dx_legal_item3_growth

Legal proceedings growth: minus (rank of the log change in Item 3 words + rank of the change in its litigious-word share) against the previous 10-K, held h sessions [h=126, rank].

Family D, catalogue idea TX3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.48 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.64 |
| Sharpe, gross, best half-life | -0.25 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.05% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.08 | 0.09 | -0.00 | -0.11 | -0.07 | 0.08 | -0.01 | 0.07 | 0.02 | 0.02 | 0.09 | 0.05 | -0.10 | 0.04 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | -0.64 | -2.98% | 1.04% | 8.2% |
| 2 | -0.79 | -0.29 | -0.89% | 0.31% | 2.5% |
| 5 | -0.73 | -0.25 | -0.82% | 0.29% | 2.3% |
| 10 | -0.70 | -0.24 | -0.80% | 0.27% | 2.2% |
| 20 | -0.69 | -0.25 | -0.79% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.21 | -0.17 | -0.13 | -0.10 | -0.10 | -0.07 | -0.09 | -0.09 | -0.11 | -0.08 | -0.13 | -0.10 | -0.14 | -0.13 | -0.14 | -0.12 | -0.14 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.33 | -0.81 | -1.30 |
| 2013 | -0.50 | -0.82 | -1.29 |
| 2014 | -0.59 | -0.72 | -1.19 |
| 2015 | -0.43 | -0.31 | -0.74 |
| 2016 | -0.35 | 0.46 | 0.05 |
| 2017 | 0.62 | 0.01 | -0.49 |
| 2018 | -0.11 | -1.29 | -1.76 |
| 2019 | -0.07 | 1.05 | 0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.01 | 0.01 |
