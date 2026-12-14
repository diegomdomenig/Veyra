# dx_best_ideas_conviction__k1_z

Best ideas: share of a stock's active 13F holders for which it is among their top 1 volatility-scaled tilts (weight minus market-cap weight in their book) [k=1, z].

Family D, catalogue idea O6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **-0.08** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.66% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.05 | 0.32 | -0.15 | 0.09 | 0.14 | 0.38 | -0.08 | 0.24 | -0.00 | -0.26 | -0.06 | -0.37 | -0.09 | 0.17 | 0.38 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.28 | -0.26% | 0.50% | 3.9% |
| 2 | -0.09 | 0.29 | -0.16% | 0.41% | 3.3% |
| 5 | -0.09 | 0.26 | -0.16% | 0.37% | 2.9% |
| 10 | -0.10 | 0.24 | -0.17% | 0.34% | 2.7% |
| 20 | -0.08 | 0.23 | -0.15% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | 0.03 | 0.02 | 0.01 | 0.01 | 0.01 | 0.03 | 0.03 | 0.03 | 0.01 | 0.01 | 0.01 | 0.00 | 0.01 | -0.01 | -0.01 | -0.03 | -0.03 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.00 | 1.56 | 1.17 |
| 2013 | 0.01 | 1.04 | 0.63 |
| 2014 | -0.68 | -1.46 | -1.83 |
| 2015 | 0.48 | 1.00 | 0.71 |
| 2016 | -0.21 | -1.08 | -1.35 |
| 2017 | 0.08 | 0.28 | -0.03 |
| 2018 | 0.20 | 0.22 | -0.07 |
| 2019 | 0.18 | 0.60 | 0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.04 | 0.02 |
