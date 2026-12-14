# dx_ma_distance__l100_z

log(short / long moving average of the total-return index), short = long / 10, over 252-session volatility [long MA=100, z].

Family D, catalogue idea P1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 0.11% / 0.46% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.21 | 0.08 | 0.04 | 0.05 | -0.02 | 0.81 | 0.10 | 0.27 | 0.15 | -0.24 | -0.29 | -0.28 | -0.26 | 0.14 | 0.75 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.18 | -1.67% | 0.82% | 6.5% |
| 2 | -0.38 | -0.10 | -1.28% | 0.69% | 5.5% |
| 5 | -0.26 | -0.01 | -0.88% | 0.59% | 4.7% |
| 10 | -0.14 | 0.08 | -0.49% | 0.51% | 4.0% |
| 20 | -0.03 | 0.15 | -0.13% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.33 | 0.36 | 0.39 | 0.41 | 0.44 | 0.47 | 0.48 | 0.49 | 0.50 | 0.52 | 0.54 | 0.55 | 0.56 | 0.57 | 0.59 | 0.62 | 0.64 | 0.66 | 0.67 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.21 | -1.13 | -1.33 |
| 2013 | 0.37 | 0.46 | 0.24 |
| 2014 | 0.50 | 0.85 | 0.64 |
| 2015 | 1.45 | 1.19 | 1.03 |
| 2016 | -0.98 | -1.83 | -2.03 |
| 2017 | 0.51 | 0.92 | 0.73 |
| 2018 | 0.96 | 1.01 | 0.84 |
| 2019 | -0.24 | -0.36 | -0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.44 | 0.15 |
