# dx_flow_explained_return

Flow-explained return split (quarterly OLS of return on 13F net buying): z of the unexplained part summed over the last 2 quarters minus z of the flow-explained part summed over quarters 2-6 back [n=2, rank].

Family D, catalogue idea O11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.32 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **0.42** |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 0.90% / 0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.02 | 0.08 | -0.05 | -0.04 | 0.71 | -0.00 | 0.11 | 0.14 | -0.13 | -0.17 | -0.03 | -0.11 | -0.00 | 0.58 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.69 | 0.76% | 0.42% | 3.4% |
| 2 | 0.42 | 0.72 | 0.87% | 0.38% | 3.0% |
| 5 | 0.41 | 0.70 | 0.86% | 0.35% | 2.8% |
| 10 | 0.38 | 0.66 | 0.80% | 0.33% | 2.6% |
| 20 | 0.39 | 0.66 | 0.82% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.58 | 0.58 | 0.58 | 0.60 | 0.61 | 0.58 | 0.58 | 0.57 | 0.56 | 0.57 | 0.55 | 0.55 | 0.53 | 0.54 | 0.53 | 0.54 | 0.51 | 0.51 | 0.52 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.86 | 1.06 | 0.74 |
| 2013 | 0.36 | 0.78 | 0.40 |
| 2014 | 0.76 | 1.26 | 0.93 |
| 2015 | 1.34 | 2.27 | 2.01 |
| 2016 | 0.15 | 0.49 | 0.21 |
| 2017 | 0.24 | 0.09 | -0.23 |
| 2018 | 0.82 | -0.07 | -0.34 |
| 2019 | 0.19 | -0.15 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.84 | 0.59 |
