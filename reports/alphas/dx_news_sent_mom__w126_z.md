# dx_news_sent_mom__w126_z

Mean Jev sentiment (P(positive) - P(negative)) of articles with materiality >= 2 over the last w sessions (0 without such articles), residualised each session on the rank of the w-session return [w=126, z].

Family D, catalogue idea NW4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | -0.15% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.13 | -0.01 | 0.04 | 0.05 | 0.33 | -0.05 | 0.26 | -0.03 | -0.19 | -0.17 | -0.15 | -0.14 | 0.18 | 0.19 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | -0.08 | -1.21% | 0.85% | 6.7% |
| 2 | -0.77 | -0.21 | -1.07% | 0.53% | 4.2% |
| 5 | -0.72 | -0.23 | -1.00% | 0.44% | 3.5% |
| 10 | -0.66 | -0.20 | -0.91% | 0.38% | 3.0% |
| 20 | -0.58 | -0.15 | -0.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.20 | 0.19 | 0.19 | 0.18 | 0.20 | 0.21 | 0.19 | 0.19 | 0.19 | 0.17 | 0.17 | 0.17 | 0.18 | 0.17 | 0.17 | 0.18 | 0.18 | 0.17 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | -0.52 | -1.02 |
| 2013 | 0.11 | -0.23 | -0.74 |
| 2014 | 0.37 | 0.06 | -0.44 |
| 2015 | 0.53 | -0.31 | -0.79 |
| 2016 | -0.24 | -1.90 | -2.25 |
| 2017 | 0.64 | 1.75 | 1.31 |
| 2018 | 0.02 | 1.06 | 0.61 |
| 2019 | 0.27 | -0.40 | -0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.28 | 0.48 |
