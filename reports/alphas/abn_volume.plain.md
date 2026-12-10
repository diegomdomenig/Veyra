# abn_volume.plain

Abnormal dollar volume: 5-session over 252-session mean.

Family G, catalogue idea G6; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year | 0.35% / 0.22% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.31 | -0.04 | 0.20 | -0.01 | 0.72 | 0.08 | 0.31 | 0.45 | -0.21 | 0.84 | -1.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | -0.04 | -3.90% | 3.56% | 28.3% |
| 2 | -0.93 | -0.00 | -2.40% | 2.14% | 17.0% |
| 5 | -0.57 | 0.03 | -1.59% | 1.42% | 11.3% |
| 10 | -0.32 | 0.10 | -0.94% | 0.98% | 7.8% |
| 20 | -0.12 | 0.18 | -0.37% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.06 | 0.11 | 0.18 | 0.19 | 0.20 | 0.19 | 0.17 | 0.16 | 0.16 | 0.19 | 0.18 | 0.20 | 0.23 | 0.25 | 0.29 | 0.36 | 0.39 | 0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | -0.79 | -1.11 |
| 2013 | 0.13 | 0.31 | -0.11 |
| 2014 | -0.23 | 0.04 | -0.32 |
| 2015 | 0.86 | 1.40 | 1.13 |
| 2016 | -0.77 | -0.61 | -0.84 |
| 2017 | -0.42 | 0.45 | 0.05 |
| 2018 | 0.21 | 1.10 | 0.77 |
| 2019 | 0.61 | -0.12 | -0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.12 | -0.03 |
