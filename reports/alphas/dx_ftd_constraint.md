# dx_ftd_constraint

Minus fails-to-deliver over shares outstanding (latest SEC publication, mean over its settlement dates), 10-session mean [n=10, rank].

Family D, catalogue idea S7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, best half-life | 0.58 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | 0.94% / -0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.20 | 0.22 | -0.01 | -0.43 | -0.08 | -0.02 | 0.00 | 0.18 | 0.06 | 0.10 | 0.21 | 0.14 | -0.12 | 0.27 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.39 | -1.38% | 1.62% | 12.9% |
| 2 | -0.76 | 0.46 | -0.95% | 1.28% | 10.2% |
| 5 | -0.39 | 0.57 | -0.51% | 1.01% | 8.0% |
| 10 | -0.13 | 0.62 | -0.18% | 0.79% | 6.2% |
| 20 | 0.01 | 0.58 | 0.02% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.04 | 0.06 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.11 | 0.10 | 0.09 | 0.09 | 0.08 | 0.06 | 0.05 | 0.05 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 0.84 | 0.24 |
| 2013 | -0.07 | -0.86 | -1.52 |
| 2014 | 0.16 | 0.91 | 0.32 |
| 2015 | 0.28 | 1.91 | 1.33 |
| 2016 | 0.49 | 1.35 | 0.87 |
| 2017 | 0.09 | 1.14 | 0.52 |
| 2018 | -0.46 | -1.01 | -1.62 |
| 2019 | 0.11 | 0.18 | -0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.16 | 0.17 |
