# rx_event_guide_combo3_63

TNIC-3, news co-mention and 13F common-ownership peers: average of the three graphs' mean net guidance raises (Benzinga headlines) over 63 sessions (propagate).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.65% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.02 | 0.04 | 0.07 | -0.02 | 0.30 | 0.05 | 0.18 | 0.09 | -0.16 | -0.18 | -0.12 | -0.10 | 0.08 | 0.15 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.78 | -0.37% | 1.15% | 9.1% |
| 2 | -0.06 | 0.70 | -0.07% | 0.75% | 6.0% |
| 5 | 0.04 | 0.68 | 0.06% | 0.60% | 4.8% |
| 10 | 0.09 | 0.64 | 0.12% | 0.50% | 4.0% |
| 20 | 0.07 | 0.55 | 0.10% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.29 | 0.26 | 0.25 | 0.27 | 0.27 | 0.28 | 0.25 | 0.24 | 0.22 | 0.26 | 0.24 | 0.22 | 0.21 | 0.21 | 0.20 | 0.21 | 0.22 | 0.22 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 0.11 | -0.45 |
| 2013 | 0.46 | 0.55 | -0.11 |
| 2014 | 0.44 | 2.25 | 1.62 |
| 2015 | 0.54 | 0.36 | -0.16 |
| 2016 | 0.00 | 0.07 | -0.42 |
| 2017 | -0.16 | -0.12 | -0.71 |
| 2018 | 0.59 | 2.04 | 1.51 |
| 2019 | 0.39 | 0.11 | -0.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.30 | 0.25 |
