# rx_event_eanews_newsbz25_252

News co-mention peers (top 25): mean of peers' earnings-announcement-day abnormal returns summed over 252 sessions (propagate a year of peers' earnings news).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.32 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, best half-life | 0.97 |
| **Sharpe, net of 5 bps/side** | **0.53** |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.57% / 0.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.03 | 0.07 | -0.02 | -0.05 | 0.34 | -0.01 | 0.10 | 0.12 | -0.11 | -0.12 | -0.04 | -0.06 | 0.03 | 0.16 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.88 | 0.11% | 0.75% | 5.9% |
| 2 | 0.35 | 0.95 | 0.45% | 0.50% | 4.0% |
| 5 | 0.46 | 0.98 | 0.59% | 0.42% | 3.3% |
| 10 | 0.50 | 0.98 | 0.65% | 0.36% | 2.9% |
| 20 | 0.53 | 0.97 | 0.70% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.27 | 0.26 | 0.27 | 0.27 | 0.27 | 0.28 | 0.27 | 0.28 | 0.27 | 0.27 | 0.28 | 0.27 | 0.28 | 0.28 | 0.27 | 0.27 | 0.27 | 0.28 | 0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.66 | 2.48 | 2.03 |
| 2013 | -0.09 | 0.92 | 0.36 |
| 2014 | 0.25 | -0.00 | -0.48 |
| 2015 | 0.55 | 1.39 | 1.01 |
| 2016 | 0.10 | 0.19 | -0.17 |
| 2017 | 0.24 | 1.37 | 0.95 |
| 2018 | 0.17 | 0.75 | 0.32 |
| 2019 | 0.17 | 0.75 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.39 | 0.16 |
