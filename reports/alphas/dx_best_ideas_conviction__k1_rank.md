# dx_best_ideas_conviction__k1_rank

Best ideas: share of a stock's active 13F holders for which it is among their top 1 volatility-scaled tilts (weight minus market-cap weight in their book) [k=1, rank].

Family D, catalogue idea O6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.50% / -0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.04 | 0.28 | -0.12 | 0.08 | 0.12 | 0.37 | -0.09 | 0.22 | 0.01 | -0.26 | -0.06 | -0.34 | -0.07 | 0.16 | 0.33 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.28 | -0.27% | 0.46% | 3.7% |
| 2 | -0.11 | 0.30 | -0.18% | 0.40% | 3.2% |
| 5 | -0.14 | 0.25 | -0.23% | 0.37% | 2.9% |
| 10 | -0.17 | 0.20 | -0.28% | 0.34% | 2.7% |
| 20 | -0.18 | 0.17 | -0.28% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.14 | 0.13 | 0.11 | 0.10 | 0.10 | 0.10 | 0.13 | 0.13 | 0.12 | 0.10 | 0.11 | 0.11 | 0.09 | 0.10 | 0.09 | 0.09 | 0.06 | 0.06 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 0.67 | 0.18 |
| 2013 | 0.22 | 1.87 | 1.30 |
| 2014 | -0.57 | -1.57 | -2.06 |
| 2015 | 0.69 | 1.36 | 0.98 |
| 2016 | -0.20 | -1.34 | -1.71 |
| 2017 | 0.20 | 0.23 | -0.18 |
| 2018 | 0.22 | 0.33 | -0.05 |
| 2019 | 0.25 | 1.14 | 0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.18 | 0.10 |
