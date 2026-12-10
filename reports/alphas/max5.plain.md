# max5.plain

Minus the mean of the 5 best days in 21, over 63-session vol.

Family G, catalogue idea G3; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | 0.25% / 0.24% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.38 | 0.30 | -0.18 | 0.04 | -0.49 | -0.23 | -0.17 | -0.31 | 0.14 | 0.52 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.56 | -1.94% | 2.84% | 22.5% |
| 2 | -0.37 | 0.52 | -0.76% | 1.57% | 12.5% |
| 5 | -0.27 | 0.42 | -0.58% | 1.21% | 9.6% |
| 10 | -0.26 | 0.28 | -0.60% | 0.99% | 7.9% |
| 20 | -0.25 | 0.16 | -0.63% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.08 | 0.06 | 0.04 | 0.08 | 0.07 | 0.04 | -0.01 | -0.05 | -0.07 | -0.13 | -0.18 | -0.25 | -0.23 | -0.21 | -0.21 | -0.20 | -0.25 | -0.26 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | 1.42 | 0.96 |
| 2013 | 0.27 | 0.68 | 0.17 |
| 2014 | 0.40 | -0.65 | -1.07 |
| 2015 | -0.17 | -0.73 | -1.10 |
| 2016 | 1.32 | 1.60 | 1.25 |
| 2017 | 0.16 | -0.68 | -1.17 |
| 2018 | -0.33 | -0.80 | -1.22 |
| 2019 | 0.28 | 0.27 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.12 | 0.41 |
