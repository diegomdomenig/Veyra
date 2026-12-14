# dx_mood_beta__y6_rank

Friday minus Monday market beta over W sessions, long into Fridays and short into Mondays (0 on other sessions) [W=1512, rank].

Family D, catalogue idea C4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **-1.56** |
| Sharpe, net, traded one session later | -2.00 |
| Sharpe, net of the cost model ($100M) | -4.02 |
| annual return, net of 5 bps | -4.16% |
| daily turnover | 39.2% |
| cost-model cost a year | 12.85% |
| long leg / short leg excess return a year | 0.20% / 0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.03 | -0.02 | 0.01 | 0.01 | -0.01 | 0.07 | 0.08 | 0.02 | 0.01 | -0.01 | -0.06 | 0.03 | -0.02 | 0.02 | -1.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.04 | 0.24 | -9.67% | 9.82% | 78.0% |
| 2 | -5.06 | 0.15 | -9.31% | 9.31% | 73.9% |
| 5 | -3.94 | 0.25 | -7.80% | 8.02% | 63.6% |
| 10 | -2.79 | 0.39 | -5.95% | 6.50% | 51.6% |
| 20 | -1.56 | 0.39 | -4.16% | 4.93% | 39.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | -0.28 | 0.30 | -0.06 | 0.12 | 0.02 | -0.19 | 0.03 | 0.14 | 0.07 | -0.08 | -0.13 | 0.09 | 0.11 | 0.25 | -0.08 | -0.14 | 0.23 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | 1.50 | -0.53 |
| 2013 | 0.61 | 0.13 | -2.09 |
| 2014 | -0.02 | 0.87 | -1.87 |
| 2015 | 0.48 | 0.32 | -2.19 |
| 2016 | -0.72 | 0.36 | -1.79 |
| 2017 | -0.54 | -0.93 | -1.89 |
| 2018 | 0.75 | 1.22 | -1.47 |
| 2019 | 0.09 | 1.79 | -0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.14 | 0.46 |
