# tug_21d.plain

Share of the last 21 sessions with an overnight gain and intraday loss, minus the reverse.

Family A, catalogue idea A6; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year | 0.16% / 0.35% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.34 | 0.28 | 0.02 | 0.02 | 0.01 | -0.22 | 0.03 | -0.17 | -0.05 | 0.18 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.79 | -2.31% | 3.43% | 27.2% |
| 2 | -0.55 | 0.49 | -0.98% | 1.60% | 12.7% |
| 5 | -0.49 | 0.28 | -0.90% | 1.17% | 9.3% |
| 10 | -0.51 | 0.11 | -0.97% | 0.92% | 7.3% |
| 20 | -0.55 | -0.07 | -1.11% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.04 | 0.01 | -0.02 | -0.04 | -0.04 | 0.00 | 0.01 | -0.05 | -0.07 | -0.04 | -0.07 | -0.08 | -0.10 | -0.08 | -0.10 | -0.12 | -0.15 | -0.18 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.32 | -0.04 | -0.71 |
| 2013 | 0.42 | 2.56 | 1.67 |
| 2014 | 0.12 | -1.57 | -2.30 |
| 2015 | 0.26 | 0.83 | 0.07 |
| 2016 | 0.04 | 0.30 | -0.40 |
| 2017 | 0.27 | 0.53 | -0.39 |
| 2018 | -0.14 | -0.51 | -1.38 |
| 2019 | 0.67 | 0.54 | -0.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.02 | 0.17 |
