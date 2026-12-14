# dx_legal_item3_growth__h63_rank

Legal proceedings growth: minus (rank of the log change in Item 3 words + rank of the change in its litigious-word share) against the previous 10-K, held h sessions [h=63, rank].

Family D, catalogue idea TX3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.07 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 0.11% / -0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 23% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.07 | 0.09 | -0.02 | -0.11 | -0.03 | 0.08 | 0.00 | 0.06 | -0.01 | 0.01 | 0.08 | 0.04 | -0.09 | 0.04 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | -0.42 | -3.97% | 1.93% | 15.3% |
| 2 | -0.75 | -0.26 | -0.86% | 0.32% | 2.5% |
| 5 | -0.65 | -0.18 | -0.75% | 0.29% | 2.3% |
| 10 | -0.59 | -0.14 | -0.68% | 0.28% | 2.2% |
| 20 | -0.54 | -0.11 | -0.64% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.37 | -0.49 | -0.48 | -0.48 | -0.33 | -0.10 | -0.01 | 0.03 | -0.04 | 0.06 | 0.13 | 0.02 | -0.06 | -0.05 | 0.07 | 0.11 | 0.17 | 0.13 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.94 | -0.33 | -0.81 |
| 2013 | -0.53 | -0.76 | -1.22 |
| 2014 | -0.76 | -0.85 | -1.31 |
| 2015 | -0.94 | 0.19 | -0.25 |
| 2016 | 0.49 | 0.71 | 0.31 |
| 2017 | -0.36 | 0.10 | -0.38 |
| 2018 | -0.60 | -1.38 | -1.83 |
| 2019 | -0.20 | 1.00 | 0.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | 0.06 | -0.24 |
