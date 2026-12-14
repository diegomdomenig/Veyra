# dx_best_ideas_conviction

Best ideas: share of a stock's active 13F holders for which it is among their top 3 volatility-scaled tilts (weight minus market-cap weight in their book) [k=3, rank].

Family D, catalogue idea O6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 0.28% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | 0.30 | -0.11 | 0.06 | 0.12 | 0.45 | -0.09 | 0.27 | 0.03 | -0.31 | -0.06 | -0.38 | -0.07 | 0.17 | 0.44 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.17 | -0.43% | 0.49% | 3.9% |
| 2 | -0.15 | 0.20 | -0.28% | 0.40% | 3.2% |
| 5 | -0.15 | 0.18 | -0.28% | 0.36% | 2.9% |
| 10 | -0.17 | 0.14 | -0.32% | 0.33% | 2.7% |
| 20 | -0.19 | 0.11 | -0.35% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.08 | 0.07 | 0.07 | 0.08 | 0.05 | 0.07 | 0.05 | 0.05 | 0.02 | 0.02 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.01 | 0.28 | -0.16 |
| 2013 | 0.11 | 0.93 | 0.48 |
| 2014 | -0.69 | -1.79 | -2.19 |
| 2015 | 0.79 | 1.11 | 0.80 |
| 2016 | -0.43 | -2.02 | -2.32 |
| 2017 | 0.19 | 0.99 | 0.66 |
| 2018 | 0.29 | 0.76 | 0.47 |
| 2019 | 0.17 | 1.00 | 0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.15 | 0.12 |
