# amihud_chg.plain

Change in Amihud illiquidity, 21 over 252 sessions.

Family G, catalogue idea G9; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.12 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, best half-life | -0.16 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | -0.25% / -0.43% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.29 | -0.07 | -0.12 | -0.05 | -0.83 | -0.08 | -0.37 | -0.21 | 0.28 | 0.80 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.15 | -2.77% | 2.04% | 16.2% |
| 2 | -0.47 | -0.09 | -1.54% | 1.01% | 8.0% |
| 5 | -0.40 | -0.11 | -1.36% | 0.75% | 6.0% |
| 10 | -0.38 | -0.14 | -1.35% | 0.60% | 4.7% |
| 20 | -0.35 | -0.16 | -1.34% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.32 | -0.34 | -0.35 | -0.37 | -0.38 | -0.38 | -0.40 | -0.41 | -0.44 | -0.44 | -0.44 | -0.46 | -0.49 | -0.51 | -0.55 | -0.55 | -0.56 | -0.56 | -0.60 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.61 | 0.22 | 0.00 |
| 2013 | -0.33 | -1.16 | -1.44 |
| 2014 | -0.67 | -0.19 | -0.46 |
| 2015 | -1.52 | -1.16 | -1.33 |
| 2016 | 0.65 | 0.97 | 0.84 |
| 2017 | -0.19 | -0.66 | -0.92 |
| 2018 | -0.57 | -0.76 | -1.00 |
| 2019 | -0.23 | 0.32 | 0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.49 | -0.49 |
