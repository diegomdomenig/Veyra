# dx_dod_award_surprise__w10_rank

DoD award surprise: award value (split across awardees) over the last w sessions minus the firm's trailing-year run rate for w sessions, over market cap; contractors only [w=10, rank].

Family D, catalogue idea GV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | 1.53% / -1.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 8% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.08 | 0.00 | -0.01 | -0.00 | 0.02 | -0.02 | -0.06 | -0.01 | 0.02 | 0.02 | -0.05 | -0.07 | -0.05 | -0.00 | 0.02 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.23 | -1.83% | 2.32% | 18.4% |
| 2 | -0.35 | 0.11 | -0.95% | 1.01% | 8.0% |
| 5 | -0.28 | 0.08 | -0.77% | 0.75% | 5.9% |
| 10 | -0.25 | 0.04 | -0.71% | 0.56% | 4.5% |
| 20 | -0.27 | -0.02 | -0.74% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.00 | 0.02 | -0.18 | -0.15 | -0.09 | -0.06 | -0.17 | -0.08 | -0.04 | 0.02 | 0.08 | 0.05 | 0.01 | -0.14 | -0.24 | -0.26 | -0.10 | -0.20 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.39 | -0.38 | -0.70 |
| 2013 | 0.14 | -0.60 | -0.93 |
| 2014 | -0.79 | 0.49 | 0.16 |
| 2015 | -0.13 | -2.01 | -2.27 |
| 2016 | 0.11 | 1.30 | 1.07 |
| 2017 | 0.65 | -0.03 | -0.37 |
| 2018 | 0.84 | 1.67 | 1.40 |
| 2019 | -0.16 | -0.31 | -0.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | 1.19 |
