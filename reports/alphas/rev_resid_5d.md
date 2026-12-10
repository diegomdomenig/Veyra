# rev_resid_5d

Minus the 5-session industry-relative return over its 63-session volatility.

Family A, catalogue idea A5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 13.1% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year | 1.29% / 0.84% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.33 | 0.05 | -0.08 | -0.03 | -0.58 | -0.40 | -0.26 | -0.14 | 0.21 | 0.53 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.56 | 0.78 | -5.83% | 7.35% | 58.3% |
| 2 | -0.92 | 0.96 | -2.13% | 4.12% | 32.7% |
| 5 | -0.23 | 1.08 | -0.57% | 2.95% | 23.4% |
| 10 | 0.05 | 0.99 | 0.13% | 2.22% | 17.6% |
| 20 | 0.08 | 0.72 | 0.23% | 1.65% | 13.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.12 | 0.18 | 0.22 | 0.24 | 0.24 | 0.19 | 0.19 | 0.15 | 0.09 | 0.01 | -0.08 | -0.06 | -0.03 | -0.09 | 0.06 | 0.17 | 0.03 | -0.13 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | 2.69 | 1.96 |
| 2013 | 0.80 | 1.62 | 0.71 |
| 2014 | 0.71 | -0.43 | -1.05 |
| 2015 | 0.72 | -1.12 | -1.63 |
| 2016 | 0.13 | 1.94 | 1.27 |
| 2017 | 0.67 | 0.40 | -0.31 |
| 2018 | 0.57 | -0.23 | -0.85 |
| 2019 | -0.16 | 1.79 | 1.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.32 | 0.82 |
