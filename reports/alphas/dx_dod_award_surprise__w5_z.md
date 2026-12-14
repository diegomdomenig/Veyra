# dx_dod_award_surprise__w5_z

DoD award surprise: award value (split across awardees) over the last w sessions minus the firm's trailing-year run rate for w sessions, over market cap; contractors only [w=5, z].

Family D, catalogue idea GV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | -0.17 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -1.84% |
| daily turnover | 7.2% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year | 0.97% / -1.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 8% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.01 | 0.01 | -0.04 | 0.01 | 0.06 | 0.06 | -0.05 | 0.04 | -0.00 | -0.01 | -0.01 | -0.07 | -0.06 | 0.08 | 0.02 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.24 | -3.52% | 4.37% | 34.7% |
| 2 | -0.69 | -0.07 | -2.66% | 2.13% | 16.9% |
| 5 | -0.51 | -0.10 | -1.99% | 1.36% | 10.8% |
| 10 | -0.46 | -0.17 | -1.84% | 0.91% | 7.2% |
| 20 | -0.54 | -0.32 | -2.23% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.10 | 0.28 | 0.03 | -0.31 | -0.15 | -0.27 | -0.37 | -0.29 | -0.05 | -0.16 | 0.06 | -0.08 | 0.07 | 0.08 | 0.20 | -0.16 | -0.19 | -0.16 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.39 | 1.04 | 0.80 |
| 2013 | 0.73 | -0.87 | -1.19 |
| 2014 | -0.15 | -0.54 | -0.84 |
| 2015 | -0.26 | -1.89 | -2.18 |
| 2016 | -0.22 | -0.37 | -0.62 |
| 2017 | -0.79 | -1.10 | -1.51 |
| 2018 | 0.33 | 1.90 | 1.63 |
| 2019 | 0.87 | -0.40 | -0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | -0.97 |
