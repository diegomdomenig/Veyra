# dx_ftd_constraint__n5_rank

Minus fails-to-deliver over shares outstanding (latest SEC publication, mean over its settlement dates), 5-session mean [n=5, rank].

Family D, catalogue idea S7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | 0.91% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.20 | 0.22 | -0.00 | -0.44 | -0.08 | -0.03 | 0.01 | 0.18 | 0.06 | 0.10 | 0.22 | 0.15 | -0.12 | 0.27 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | 0.22 | -1.68% | 1.70% | 13.5% |
| 2 | -0.99 | 0.38 | -1.25% | 1.48% | 11.7% |
| 5 | -0.58 | 0.49 | -0.77% | 1.16% | 9.2% |
| 10 | -0.24 | 0.56 | -0.34% | 0.88% | 7.0% |
| 20 | -0.03 | 0.56 | -0.05% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.07 | 0.10 | 0.10 | 0.09 | 0.07 | 0.05 | 0.06 | 0.10 | 0.12 | 0.12 | 0.12 | 0.10 | 0.08 | 0.07 | 0.07 | 0.08 | 0.09 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 0.85 | 0.24 |
| 2013 | -0.06 | -0.73 | -1.41 |
| 2014 | 0.31 | 1.15 | 0.52 |
| 2015 | 0.27 | 1.74 | 1.15 |
| 2016 | 0.47 | 1.17 | 0.69 |
| 2017 | 0.09 | 1.00 | 0.35 |
| 2018 | -0.47 | -1.13 | -1.76 |
| 2019 | -0.01 | 0.24 | -0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.24 | 0.08 |
