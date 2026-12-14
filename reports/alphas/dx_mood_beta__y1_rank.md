# dx_mood_beta__y1_rank

Friday minus Monday market beta over W sessions, long into Fridays and short into Mondays (0 on other sessions) [W=378, rank].

Family D, catalogue idea C4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, best half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-2.26** |
| Sharpe, net, traded one session later | -2.49 |
| Sharpe, net of the cost model ($100M) | -4.76 |
| annual return, net of 5 bps | -5.48% |
| daily turnover | 41.4% |
| cost-model cost a year | 12.62% |
| long leg / short leg excess return a year | -0.31% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.03 | 0.01 | 0.04 | 0.02 | 0.03 | 0.10 | 0.07 | -0.03 | -0.01 | -0.02 | -0.05 | -0.02 | -0.03 | 0.03 | -2.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.22 | -0.09 | -10.01% | 9.82% | 77.9% |
| 2 | -5.03 | -0.04 | -9.57% | 9.25% | 73.4% |
| 5 | -3.92 | 0.20 | -7.95% | 8.09% | 64.2% |
| 10 | -3.17 | 0.06 | -6.82% | 6.70% | 53.1% |
| 20 | -2.26 | -0.01 | -5.48% | 5.22% | 41.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | -0.10 | 0.20 | -0.22 | 0.14 | 0.06 | -0.19 | 0.12 | -0.19 | 0.19 | 0.07 | -0.10 | 0.03 | -0.24 | 0.30 | 0.15 | -0.04 | 0.00 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.40 | 0.37 | -2.01 |
| 2013 | 1.05 | 0.87 | -2.01 |
| 2014 | -0.81 | 0.32 | -2.16 |
| 2015 | 0.36 | 0.79 | -1.67 |
| 2016 | -0.62 | 0.02 | -2.35 |
| 2017 | 0.09 | -0.38 | -1.79 |
| 2018 | -0.02 | -1.80 | -4.47 |
| 2019 | 0.45 | -0.23 | -2.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.18 | 0.26 |
