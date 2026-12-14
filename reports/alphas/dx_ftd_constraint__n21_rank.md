# dx_ftd_constraint__n21_rank

Minus fails-to-deliver over shares outstanding (latest SEC publication, mean over its settlement dates), 21-session mean [n=21, rank].

Family D, catalogue idea S7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, best half-life | 0.57 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 0.90% / -0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.19 | 0.21 | -0.02 | -0.43 | -0.10 | -0.01 | -0.00 | 0.17 | 0.08 | 0.12 | 0.20 | 0.15 | -0.13 | 0.26 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.54 | -0.63% | 1.06% | 8.4% |
| 2 | -0.25 | 0.64 | -0.31% | 0.88% | 7.0% |
| 5 | -0.09 | 0.68 | -0.11% | 0.75% | 6.0% |
| 10 | 0.01 | 0.66 | 0.02% | 0.62% | 5.0% |
| 20 | 0.04 | 0.57 | 0.06% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.07 | 0.09 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | 0.86 | 0.32 |
| 2013 | -0.14 | -1.33 | -1.93 |
| 2014 | -0.02 | 0.56 | 0.02 |
| 2015 | 0.30 | 2.09 | 1.55 |
| 2016 | 0.45 | 1.54 | 1.08 |
| 2017 | 0.21 | 1.38 | 0.81 |
| 2018 | -0.53 | -0.96 | -1.53 |
| 2019 | 0.11 | 0.15 | -0.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.06 | 0.12 |
