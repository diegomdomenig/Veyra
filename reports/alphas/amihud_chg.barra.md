# amihud_chg.barra

Change in Amihud illiquidity, 21 over 252 sessions.

Family G, catalogue idea G9; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 6.4% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year | 0.13% / 0.39% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.18 | -0.25 | 0.04 | -0.10 | -0.25 | -0.08 | -0.11 | 0.08 | 0.16 | 0.25 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 0.14 | -3.13% | 3.11% | 24.6% |
| 2 | -0.79 | 0.37 | -1.20% | 1.53% | 12.1% |
| 5 | -0.54 | 0.35 | -0.84% | 1.14% | 9.1% |
| 10 | -0.41 | 0.32 | -0.67% | 0.94% | 7.5% |
| 20 | -0.28 | 0.34 | -0.47% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | 0.03 | 0.01 | 0.02 | -0.01 | -0.00 | 0.00 | -0.02 | -0.04 | -0.07 | -0.05 | -0.04 | -0.06 | -0.07 | -0.12 | -0.14 | -0.16 | -0.13 | -0.13 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.17 | 0.33 | -0.30 |
| 2013 | -0.38 | -0.60 | -1.28 |
| 2014 | -0.54 | -0.08 | -0.72 |
| 2015 | -0.31 | 0.31 | -0.29 |
| 2016 | 0.25 | 1.00 | 0.46 |
| 2017 | 0.07 | 0.57 | -0.12 |
| 2018 | -0.09 | 0.29 | -0.33 |
| 2019 | 0.20 | 0.69 | 0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.02 | -0.33 |
