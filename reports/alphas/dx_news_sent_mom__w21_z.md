# dx_news_sent_mom__w21_z

Mean Jev sentiment (P(positive) - P(negative)) of articles with materiality >= 2 over the last w sessions (0 without such articles), residualised each session on the rank of the w-session return [w=21, z].

Family D, catalogue idea NW4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, best half-life | -0.20 |
| **Sharpe, net of 5 bps/side** | **-0.74** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 5.6% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year | -0.16% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.16 | -0.06 | 0.08 | 0.05 | 0.49 | 0.01 | 0.26 | 0.01 | -0.22 | -0.22 | -0.23 | -0.21 | 0.21 | 0.34 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.20 | -2.26% | 2.33% | 18.5% |
| 2 | -1.22 | -0.16 | -1.98% | 1.46% | 11.6% |
| 5 | -1.13 | -0.27 | -1.86% | 1.16% | 9.2% |
| 10 | -0.96 | -0.26 | -1.62% | 0.93% | 7.4% |
| 20 | -0.74 | -0.20 | -1.30% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.08 | 0.10 | 0.11 | 0.07 | 0.13 | 0.11 | 0.11 | 0.08 | 0.03 | 0.04 | 0.02 | 0.03 | 0.04 | 0.08 | 0.09 | 0.14 | 0.15 | 0.11 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.10 | -0.88 | -1.47 |
| 2013 | 0.29 | 0.46 | -0.12 |
| 2014 | 0.16 | -0.56 | -1.22 |
| 2015 | 0.27 | 0.57 | 0.01 |
| 2016 | -0.09 | -2.50 | -2.95 |
| 2017 | 0.38 | 2.08 | 1.46 |
| 2018 | -0.27 | -0.19 | -0.80 |
| 2019 | 0.58 | 0.14 | -0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.20 | 0.32 |
