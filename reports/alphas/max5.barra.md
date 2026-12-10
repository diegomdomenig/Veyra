# max5.barra

Minus the mean of the 5 best days in 21, over 63-session vol.

Family G, catalogue idea G3; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 8.3% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year | 0.35% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.13 | -0.22 | -0.04 | -0.01 | -0.10 | -0.01 | 0.01 | -0.02 | 0.13 | 0.09 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.14 | 0.43 | -3.16% | 3.54% | 28.1% |
| 2 | -1.12 | 0.29 | -1.64% | 1.82% | 14.5% |
| 5 | -0.77 | 0.34 | -1.14% | 1.39% | 11.1% |
| 10 | -0.56 | 0.39 | -0.84% | 1.18% | 9.3% |
| 20 | -0.33 | 0.50 | -0.52% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.14 | 0.11 | 0.07 | 0.13 | 0.12 | 0.13 | 0.12 | 0.10 | 0.11 | 0.09 | 0.05 | -0.00 | -0.02 | 0.03 | -0.03 | -0.05 | -0.07 | -0.06 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.61 | 1.48 | 0.59 |
| 2013 | 0.45 | 1.12 | 0.27 |
| 2014 | 0.48 | -0.10 | -0.96 |
| 2015 | -0.25 | 0.26 | -0.55 |
| 2016 | 1.07 | 2.11 | 1.37 |
| 2017 | -0.02 | -0.61 | -1.47 |
| 2018 | -0.56 | -0.56 | -1.32 |
| 2019 | 0.26 | 0.11 | -0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.25 | 0.23 |
