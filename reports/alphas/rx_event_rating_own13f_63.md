# rx_event_rating_own13f_63

13F common-ownership peers: mean net analyst upgrades (Benzinga headlines) over 63 sessions (propagate).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.66 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 0.63% / 0.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.00 | 0.03 | -0.04 | -0.04 | 0.01 | 0.01 | 0.01 | -0.06 | -0.02 | -0.00 | -0.02 | 0.06 | -0.04 | -0.03 | 0.02 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.19 | -1.67% | 1.65% | 13.1% |
| 2 | -0.64 | 0.33 | -0.77% | 0.92% | 7.3% |
| 5 | -0.34 | 0.43 | -0.42% | 0.68% | 5.4% |
| 10 | -0.12 | 0.54 | -0.14% | 0.55% | 4.4% |
| 20 | 0.09 | 0.66 | 0.11% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.08 | 0.09 | 0.07 | 0.07 | 0.03 | 0.04 | 0.03 | 0.03 | 0.03 | 0.05 | 0.06 | 0.07 | 0.11 | 0.09 | 0.10 | 0.07 | 0.07 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.10 | 0.26 | -0.40 |
| 2013 | -0.04 | -0.16 | -0.81 |
| 2014 | 0.30 | -0.33 | -0.99 |
| 2015 | 0.31 | 2.32 | 1.77 |
| 2016 | -0.20 | 0.60 | 0.07 |
| 2017 | -0.01 | -1.35 | -1.90 |
| 2018 | 0.06 | 1.94 | 1.34 |
| 2019 | -0.09 | 1.52 | 1.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.09 | 0.13 |
