# abn_volume.barra

Abnormal dollar volume: 5-session over 252-session mean.

Family G, catalogue idea G6; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -1.78 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, best half-life | -0.18 |
| **Sharpe, net of 5 bps/side** | **-1.50** |
| Sharpe, net, traded one session later | -1.60 |
| Sharpe, net of the cost model ($100M) | -1.97 |
| annual return, net of 5 bps | -2.36% |
| daily turnover | 14.4% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year | -0.25% / -0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.06 | 0.09 | 0.01 | 0.01 | -0.01 | 0.01 | -0.04 | -0.18 | -0.06 | 0.04 | -1.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.04 | -0.23 | -5.60% | 5.03% | 39.9% |
| 2 | -2.86 | -0.27 | -3.88% | 3.27% | 26.0% |
| 5 | -2.34 | -0.31 | -3.25% | 2.57% | 20.4% |
| 10 | -1.93 | -0.27 | -2.82% | 2.18% | 17.3% |
| 20 | -1.50 | -0.18 | -2.36% | 1.82% | 14.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.21 | -0.17 | -0.11 | -0.06 | -0.07 | -0.03 | -0.03 | -0.03 | -0.07 | -0.08 | -0.06 | -0.10 | -0.08 | -0.07 | -0.07 | -0.05 | 0.04 | 0.08 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.25 | 0.50 | -0.84 |
| 2013 | -0.03 | -1.01 | -2.38 |
| 2014 | -0.67 | -0.27 | -1.73 |
| 2015 | 0.18 | 0.77 | -0.47 |
| 2016 | -0.60 | -0.52 | -1.78 |
| 2017 | -0.37 | -1.02 | -2.39 |
| 2018 | -0.12 | -1.01 | -2.32 |
| 2019 | 0.62 | 1.00 | -0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.18 | -0.03 |
