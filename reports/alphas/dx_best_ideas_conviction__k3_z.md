# dx_best_ideas_conviction__k3_z

Best ideas: share of a stock's active 13F holders for which it is among their top 3 volatility-scaled tilts (weight minus market-cap weight in their book) [k=3, z].

Family D, catalogue idea O6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 0.46% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.04 | 0.32 | -0.12 | 0.06 | 0.12 | 0.39 | -0.10 | 0.23 | 0.04 | -0.29 | -0.04 | -0.37 | -0.06 | 0.15 | 0.41 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.20 | -0.37% | 0.51% | 4.1% |
| 2 | -0.14 | 0.21 | -0.26% | 0.41% | 3.2% |
| 5 | -0.14 | 0.18 | -0.28% | 0.36% | 2.9% |
| 10 | -0.17 | 0.13 | -0.33% | 0.33% | 2.6% |
| 20 | -0.18 | 0.10 | -0.35% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.01 | 0.02 | 0.02 | 0.01 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | -0.01 | -0.01 | -0.01 | -0.03 | -0.01 | -0.04 | -0.03 | -0.05 | -0.05 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | 0.79 | 0.34 |
| 2013 | -0.05 | 0.77 | 0.31 |
| 2014 | -0.73 | -1.69 | -2.10 |
| 2015 | 0.61 | 0.84 | 0.51 |
| 2016 | -0.44 | -1.72 | -2.04 |
| 2017 | 0.07 | 0.72 | 0.36 |
| 2018 | 0.29 | 0.94 | 0.64 |
| 2019 | 0.12 | 0.91 | 0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.05 | 0.08 |
