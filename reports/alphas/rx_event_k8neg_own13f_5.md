# rx_event_k8neg_own13f_5

13F common-ownership peers: minus the mean count of negative 8-K events (non-reliance, restructuring, impairment, bankruptcy, delisting notice, late filing) over 5 sessions.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.22 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | 0.18% / 0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | 0.08 | -0.00 | -0.06 | 0.01 | 0.18 | -0.02 | 0.07 | -0.00 | -0.06 | -0.12 | -0.05 | -0.15 | 0.04 | 0.05 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | -0.55 | -6.57% | 4.67% | 37.0% |
| 2 | -1.37 | -0.36 | -3.48% | 2.38% | 18.9% |
| 5 | -0.93 | -0.08 | -1.77% | 1.42% | 11.3% |
| 10 | -0.52 | 0.22 | -0.80% | 0.94% | 7.4% |
| 20 | -0.34 | 0.30 | -0.45% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.09 | -0.25 | -0.08 | 0.09 | 0.14 | 0.24 | 0.26 | 0.50 | 0.22 | 0.05 | 0.07 | 0.08 | -0.13 | -0.23 | 0.08 | -0.01 | 0.13 | -0.07 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | -0.35 | -1.38 | -1.95 |
| 2014 | 0.09 | -1.10 | -1.88 |
| 2015 | 1.09 | 0.44 | -0.29 |
| 2016 | 1.32 | 0.40 | -0.21 |
| 2017 | 0.70 | 1.92 | 1.21 |
| 2018 | 0.68 | 0.49 | -0.20 |
| 2019 | -0.02 | 0.62 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.64 | 0.58 |
