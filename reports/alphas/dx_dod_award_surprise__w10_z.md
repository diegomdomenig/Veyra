# dx_dod_award_surprise__w10_z

DoD award surprise: award value (split across awardees) over the last w sessions minus the firm's trailing-year run rate for w sessions, over market cap; contractors only [w=10, z].

Family D, catalogue idea GV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year | 1.55% / -1.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 8% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | 0.01 | -0.03 | 0.02 | 0.06 | 0.05 | -0.05 | 0.06 | 0.00 | -0.01 | -0.01 | -0.08 | -0.03 | 0.08 | 0.02 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.28 | -2.00% | 3.01% | 23.9% |
| 2 | -0.39 | 0.08 | -1.49% | 1.56% | 12.4% |
| 5 | -0.28 | 0.08 | -1.10% | 1.15% | 9.1% |
| 10 | -0.32 | -0.05 | -1.28% | 0.85% | 6.7% |
| 20 | -0.47 | -0.26 | -1.94% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.18 | 0.25 | 0.09 | -0.10 | -0.02 | 0.09 | -0.05 | 0.02 | 0.11 | 0.15 | 0.01 | 0.00 | 0.01 | -0.16 | -0.23 | -0.26 | -0.18 | -0.17 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.16 | 1.61 | 1.33 |
| 2013 | 0.43 | -0.78 | -1.16 |
| 2014 | -0.24 | -0.24 | -0.63 |
| 2015 | -0.10 | -1.34 | -1.70 |
| 2016 | 0.31 | -0.28 | -0.59 |
| 2017 | -0.13 | -0.33 | -0.75 |
| 2018 | -0.32 | 1.74 | 1.34 |
| 2019 | 0.56 | -0.41 | -0.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | 0.66 |
