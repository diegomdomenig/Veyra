# dx_best_ideas_conviction__k6_rank

Best ideas: share of a stock's active 13F holders for which it is among their top 6 volatility-scaled tilts (weight minus market-cap weight in their book) [k=6, rank].

Family D, catalogue idea O6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-0.18** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 0.33% / -0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | 0.29 | -0.13 | 0.03 | 0.13 | 0.45 | -0.09 | 0.30 | 0.03 | -0.31 | -0.06 | -0.39 | -0.06 | 0.17 | 0.45 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.03 | -0.68% | 0.49% | 3.9% |
| 2 | -0.28 | 0.06 | -0.54% | 0.40% | 3.2% |
| 5 | -0.24 | 0.08 | -0.46% | 0.36% | 2.8% |
| 10 | -0.21 | 0.08 | -0.41% | 0.33% | 2.6% |
| 20 | -0.18 | 0.09 | -0.36% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 | 0.13 | 0.13 | 0.11 | 0.12 | 0.10 | 0.10 | 0.07 | 0.07 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | 0.49 | 0.13 |
| 2013 | 0.06 | 0.32 | -0.03 |
| 2014 | -0.53 | -1.37 | -1.71 |
| 2015 | 0.68 | 0.32 | 0.06 |
| 2016 | -0.33 | -1.57 | -1.82 |
| 2017 | 0.28 | 1.64 | 1.34 |
| 2018 | 0.26 | 0.38 | 0.13 |
| 2019 | 0.21 | 0.60 | 0.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.22 | 0.27 |
