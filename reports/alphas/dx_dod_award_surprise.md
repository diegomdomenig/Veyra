# dx_dod_award_surprise

DoD award surprise: award value (split across awardees) over the last w sessions minus the firm's trailing-year run rate for w sessions, over market cap; contractors only [w=5, rank].

Family D, catalogue idea GV1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.30** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 1.45% / -1.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 8% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | 0.01 | -0.01 | -0.01 | 0.02 | -0.01 | -0.06 | -0.02 | 0.02 | 0.03 | -0.06 | -0.06 | -0.07 | -0.01 | 0.03 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.09 | -2.96% | 3.00% | 23.8% |
| 2 | -0.51 | 0.01 | -1.39% | 1.18% | 9.3% |
| 5 | -0.40 | -0.03 | -1.10% | 0.76% | 6.0% |
| 10 | -0.33 | -0.05 | -0.94% | 0.53% | 4.2% |
| 20 | -0.30 | -0.07 | -0.84% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.15 | -0.12 | -0.26 | -0.26 | -0.26 | -0.33 | -0.23 | -0.12 | -0.14 | -0.01 | -0.17 | -0.13 | -0.11 | -0.15 | -0.20 | -0.06 | -0.10 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | -0.58 | -0.84 |
| 2013 | -0.12 | -1.09 | -1.36 |
| 2014 | -0.35 | 0.21 | -0.06 |
| 2015 | -0.41 | -2.03 | -2.25 |
| 2016 | 0.11 | 1.10 | 0.90 |
| 2017 | 0.09 | 0.13 | -0.16 |
| 2018 | 1.09 | 1.83 | 1.63 |
| 2019 | 0.01 | -0.44 | -0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | -0.70 |
