# ix_rskew_e_21

Minus the 21-session mean realised skewness of 5-minute returns (to 15:30).

Family J, catalogue idea J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, best half-life | 0.92 |
| **Sharpe, net of 5 bps/side** | **-0.08** |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year | 0.73% / 0.57% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.27 | 0.07 | -0.08 | 0.01 | 0.07 | -0.14 | -0.27 | -0.05 | -0.11 | 0.07 | 0.15 | 0.10 | 0.09 | -0.01 | 0.16 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | 0.88 | -2.34% | 3.38% | 26.8% |
| 2 | -0.32 | 0.97 | -0.46% | 1.60% | 12.7% |
| 5 | -0.08 | 0.92 | -0.11% | 1.17% | 9.3% |
| 10 | -0.10 | 0.71 | -0.15% | 0.93% | 7.4% |
| 20 | -0.28 | 0.36 | -0.42% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.19 | 0.21 | 0.26 | 0.23 | 0.24 | 0.20 | 0.21 | 0.16 | 0.13 | 0.13 | 0.06 | 0.07 | 0.05 | 0.05 | 0.07 | 0.03 | 0.01 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.11 | 0.82 | -0.15 |
| 2013 | 0.24 | 1.80 | 0.64 |
| 2014 | 0.10 | -0.63 | -1.64 |
| 2015 | 0.05 | 0.11 | -0.80 |
| 2016 | 0.80 | 2.45 | 1.49 |
| 2017 | 0.32 | 1.75 | 0.47 |
| 2018 | 0.05 | 0.19 | -0.78 |
| 2019 | 0.18 | 1.21 | 0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.23 | 0.09 |
