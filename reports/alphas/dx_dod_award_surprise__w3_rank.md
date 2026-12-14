# dx_dod_award_surprise__w3_rank

DoD award surprise: award value (split across awardees) over the last w sessions minus the firm's trailing-year run rate for w sessions, over market cap; contractors only [w=3, rank].

Family D, catalogue idea GV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.30** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 1.37% / -1.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 8% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | 0.01 | -0.01 | -0.02 | 0.03 | -0.02 | -0.05 | -0.02 | 0.01 | 0.03 | -0.06 | -0.06 | -0.08 | -0.01 | 0.03 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.08 | -3.62% | 3.63% | 28.8% |
| 2 | -0.59 | -0.06 | -1.62% | 1.21% | 9.6% |
| 5 | -0.42 | -0.08 | -1.18% | 0.72% | 5.7% |
| 10 | -0.34 | -0.07 | -0.95% | 0.50% | 4.0% |
| 20 | -0.30 | -0.07 | -0.84% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.03 | -0.05 | -0.10 | -0.07 | -0.13 | -0.33 | -0.46 | -0.36 | -0.24 | -0.18 | -0.10 | -0.01 | 0.10 | -0.09 | -0.11 | -0.25 | 0.02 | -0.06 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | -0.64 | -0.89 |
| 2013 | -0.14 | -1.05 | -1.30 |
| 2014 | -0.22 | 0.22 | -0.04 |
| 2015 | -0.65 | -2.01 | -2.21 |
| 2016 | -0.51 | 1.03 | 0.83 |
| 2017 | 0.07 | 0.13 | -0.15 |
| 2018 | 0.98 | 1.94 | 1.74 |
| 2019 | 0.41 | -0.49 | -0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | -0.31 |
