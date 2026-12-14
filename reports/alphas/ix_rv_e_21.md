# ix_rv_e_21

Minus the 21-session mean realised variance of 5-minute returns (to 15:30).

Family J, catalogue idea J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.97 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 4.9% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | 0.32% / 0.14% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.35 | -0.27 | -0.41 | 0.23 | -0.17 | -0.16 | -0.29 | 0.14 | -0.20 | 0.18 | 0.22 | 0.15 | 0.17 | 0.18 | -0.19 | 0.41 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.40 | -1.11% | 1.64% | 13.0% |
| 2 | -0.30 | 0.33 | -0.59% | 0.98% | 7.8% |
| 5 | -0.25 | 0.27 | -0.49% | 0.77% | 6.1% |
| 10 | -0.24 | 0.21 | -0.47% | 0.62% | 4.9% |
| 20 | -0.25 | 0.14 | -0.48% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.37 | 0.36 | 0.35 | 0.35 | 0.34 | 0.36 | 0.37 | 0.38 | 0.37 | 0.37 | 0.32 | 0.31 | 0.31 | 0.31 | 0.30 | 0.29 | 0.30 | 0.28 | 0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.92 | -0.26 | -0.69 |
| 2013 | 0.24 | -2.04 | -2.58 |
| 2014 | 0.62 | 1.02 | 0.49 |
| 2015 | 0.71 | 1.72 | 1.32 |
| 2016 | 0.69 | 1.41 | 1.01 |
| 2017 | 0.38 | -0.53 | -1.13 |
| 2018 | -0.24 | -0.47 | -0.88 |
| 2019 | -0.19 | 0.13 | -0.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.56 | 0.39 |
