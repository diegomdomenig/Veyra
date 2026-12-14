# dx_dod_award_surprise__w3_z

DoD award surprise: award value (split across awardees) over the last w sessions minus the firm's trailing-year run rate for w sessions, over market cap; contractors only [w=3, z].

Family D, catalogue idea GV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-0.52** |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -2.11% |
| daily turnover | 7.1% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year | 0.86% / -1.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 8% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.01 | -0.04 | 0.00 | 0.07 | 0.06 | -0.05 | 0.04 | -0.01 | -0.01 | -0.02 | -0.07 | -0.07 | 0.08 | 0.03 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 0.04 | -5.79% | 5.75% | 45.6% |
| 2 | -0.85 | -0.16 | -3.32% | 2.43% | 19.3% |
| 5 | -0.59 | -0.18 | -2.36% | 1.40% | 11.1% |
| 10 | -0.52 | -0.23 | -2.11% | 0.90% | 7.1% |
| 20 | -0.57 | -0.36 | -2.37% | 0.64% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.15 | 0.09 | 0.05 | -0.00 | -0.03 | -0.41 | -0.44 | -0.46 | -0.14 | -0.24 | -0.33 | -0.32 | 0.15 | 0.14 | 0.06 | -0.22 | -0.03 | -0.08 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.78 | 0.92 | 0.68 |
| 2013 | 0.56 | -0.91 | -1.24 |
| 2014 | -0.28 | -0.65 | -0.95 |
| 2015 | -0.65 | -1.92 | -2.21 |
| 2016 | -1.22 | -0.64 | -0.89 |
| 2017 | -0.33 | -1.14 | -1.57 |
| 2018 | -0.26 | 1.77 | 1.52 |
| 2019 | 1.01 | -0.25 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | 0.08 |
