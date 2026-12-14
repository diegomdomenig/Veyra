# dx_news_sent_mom__w126_rank

Mean Jev sentiment (P(positive) - P(negative)) of articles with materiality >= 2 over the last w sessions (0 without such articles), residualised each session on the rank of the w-session return [w=126, rank].

Family D, catalogue idea NW4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, best half-life | -0.04 |
| **Sharpe, net of 5 bps/side** | **-0.48** |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 0.01% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.12 | -0.01 | 0.04 | 0.04 | 0.33 | -0.04 | 0.28 | -0.05 | -0.18 | -0.18 | -0.15 | -0.16 | 0.18 | 0.20 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.01 | -1.07% | 0.83% | 6.6% |
| 2 | -0.65 | -0.08 | -0.87% | 0.51% | 4.0% |
| 5 | -0.59 | -0.09 | -0.78% | 0.42% | 3.3% |
| 10 | -0.53 | -0.07 | -0.70% | 0.37% | 2.9% |
| 20 | -0.48 | -0.04 | -0.62% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.24 | 0.25 | 0.25 | 0.24 | 0.25 | 0.26 | 0.24 | 0.25 | 0.24 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 0.28 | -0.23 |
| 2013 | 0.13 | -0.45 | -0.96 |
| 2014 | 0.43 | 0.42 | -0.10 |
| 2015 | 0.53 | -0.00 | -0.48 |
| 2016 | -0.20 | -1.86 | -2.21 |
| 2017 | 0.67 | 1.51 | 1.06 |
| 2018 | 0.03 | 1.04 | 0.58 |
| 2019 | 0.32 | -0.46 | -0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.29 | 0.54 |
