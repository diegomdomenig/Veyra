# dx_mood_beta

Friday minus Monday market beta over W sessions, long into Fridays and short into Mondays (0 on other sessions) [W=756, rank].

Family D, catalogue idea C4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.59 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-2.28** |
| Sharpe, net, traded one session later | -2.20 |
| Sharpe, net of the cost model ($100M) | -4.72 |
| annual return, net of 5 bps | -5.67% |
| daily turnover | 40.9% |
| cost-model cost a year | 12.90% |
| long leg / short leg excess return a year | -0.39% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.01 | -0.00 | 0.06 | -0.01 | 0.06 | 0.08 | 0.09 | 0.02 | -0.02 | 0.01 | -0.06 | 0.03 | -0.05 | 0.03 | -2.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.27 | -0.21 | -10.14% | 9.82% | 77.9% |
| 2 | -5.04 | -0.08 | -9.67% | 9.27% | 73.6% |
| 5 | -4.23 | -0.06 | -8.45% | 8.09% | 64.2% |
| 10 | -3.37 | -0.07 | -7.07% | 6.68% | 53.0% |
| 20 | -2.28 | -0.11 | -5.67% | 5.16% | 40.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.06 | 0.00 | 0.26 | -0.28 | 0.15 | -0.06 | -0.05 | 0.12 | -0.15 | 0.20 | -0.08 | 0.02 | 0.10 | -0.12 | 0.30 | -0.08 | 0.07 | 0.11 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | 1.58 | -0.77 |
| 2013 | 0.93 | 0.48 | -2.35 |
| 2014 | -0.20 | -0.06 | -2.87 |
| 2015 | 0.41 | -1.06 | -3.74 |
| 2016 | -0.85 | 0.43 | -1.89 |
| 2017 | -0.38 | -1.50 | -2.55 |
| 2018 | 0.53 | -0.11 | -3.03 |
| 2019 | 0.11 | 1.02 | -1.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.29 | 0.31 |
