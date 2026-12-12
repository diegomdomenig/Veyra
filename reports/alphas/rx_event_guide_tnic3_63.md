# rx_event_guide_tnic3_63

TNIC-3 peers: mean net guidance raises (Benzinga headlines) over 63 sessions (propagate peers' outlook changes).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.63 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.59 |
| **Sharpe, net of 5 bps/side** | **0.18** |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.85% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.00 | 0.07 | 0.07 | -0.01 | 0.22 | 0.00 | 0.10 | 0.13 | -0.17 | -0.15 | -0.05 | -0.05 | 0.08 | 0.11 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.19 | -0.82% | 0.86% | 6.8% |
| 2 | -0.39 | 0.19 | -0.59% | 0.62% | 5.0% |
| 5 | -0.25 | 0.27 | -0.37% | 0.53% | 4.2% |
| 10 | -0.05 | 0.42 | -0.07% | 0.46% | 3.6% |
| 20 | 0.18 | 0.59 | 0.28% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.22 | 0.22 | 0.20 | 0.18 | 0.19 | 0.18 | 0.16 | 0.15 | 0.16 | 0.15 | 0.15 | 0.12 | 0.14 | 0.14 | 0.15 | 0.14 | 0.13 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | 0.12 | -0.29 |
| 2013 | 0.19 | 0.53 | -0.01 |
| 2014 | 0.32 | 0.93 | 0.43 |
| 2015 | 0.27 | 0.33 | -0.05 |
| 2016 | -0.12 | -0.31 | -0.65 |
| 2017 | 0.24 | 1.51 | 1.06 |
| 2018 | 0.67 | 2.49 | 2.08 |
| 2019 | 0.24 | -0.17 | -0.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.19 | 0.23 |
