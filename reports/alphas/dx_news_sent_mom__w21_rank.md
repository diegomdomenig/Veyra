# dx_news_sent_mom__w21_rank

Mean Jev sentiment (P(positive) - P(negative)) of articles with materiality >= 2 over the last w sessions (0 without such articles), residualised each session on the rank of the w-session return [w=21, rank].

Family D, catalogue idea NW4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.56** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 6.0% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year | -0.07% / 0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.14 | -0.10 | 0.05 | 0.08 | 0.20 | -0.07 | 0.14 | -0.04 | -0.12 | -0.10 | -0.11 | -0.09 | 0.16 | 0.10 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 0.74 | -1.87% | 2.71% | 21.5% |
| 2 | -0.67 | 0.53 | -0.99% | 1.52% | 12.0% |
| 5 | -0.65 | 0.32 | -0.96% | 1.19% | 9.4% |
| 10 | -0.63 | 0.16 | -0.97% | 0.96% | 7.6% |
| 20 | -0.56 | 0.07 | -0.89% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.24 | 0.23 | 0.22 | 0.23 | 0.25 | 0.25 | 0.22 | 0.19 | 0.13 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.15 | 0.16 | 0.11 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | 1.04 | 0.35 |
| 2013 | 0.52 | 0.40 | -0.40 |
| 2014 | -0.01 | -0.75 | -1.44 |
| 2015 | 0.30 | -0.26 | -0.90 |
| 2016 | 0.22 | -1.76 | -2.29 |
| 2017 | 0.54 | 2.11 | 1.43 |
| 2018 | -0.16 | -0.57 | -1.23 |
| 2019 | 1.36 | 0.78 | 0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.42 | 0.46 |
