# rev_id_5d.plain

Minus the 5-session intraday (open-to-close) return.

Family A, catalogue idea A1; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 17.5% |
| cost-model cost a year | 3.20% |
| long leg / short leg excess return a year | 1.05% / 1.26% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.47 | 0.25 | -0.08 | 0.01 | -0.21 | -0.52 | -0.08 | -0.14 | 0.04 | 0.44 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | 0.69 | -5.61% | 7.45% | 59.1% |
| 2 | -0.55 | 0.83 | -1.75% | 4.12% | 32.7% |
| 5 | -0.13 | 0.83 | -0.42% | 2.94% | 23.3% |
| 10 | -0.04 | 0.65 | -0.15% | 2.20% | 17.5% |
| 20 | -0.13 | 0.36 | -0.49% | 1.63% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.25 | 0.23 | 0.22 | 0.22 | 0.09 | 0.08 | 0.17 | 0.17 | 0.19 | 0.26 | 0.07 | -0.02 | -0.05 | -0.10 | -0.06 | 0.12 | -0.06 | -0.19 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 1.34 | 0.57 |
| 2013 | 1.07 | 2.45 | 1.40 |
| 2014 | 0.48 | -0.72 | -1.29 |
| 2015 | 0.69 | 0.00 | -0.59 |
| 2016 | 0.02 | 0.76 | 0.21 |
| 2017 | 0.75 | 1.50 | 0.48 |
| 2018 | 0.46 | 0.04 | -0.67 |
| 2019 | 0.28 | 1.20 | 0.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.32 | 0.97 |
