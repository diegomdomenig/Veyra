# dx_sp500_event_path__h84_z

S&P 500 event path: non-merger deletions short from `known` to the trade-day close and long 84 sessions after; additions short 28 sessions after the trade day [h=84, z].

Family D, catalogue idea F2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0796 / -1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **0.22** |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.51% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year | 1.28% / 1.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.01 | -0.04 | 0.01 | -0.06 | -0.22 | 0.03 | -0.09 | 0.02 | 0.06 | 0.10 | 0.04 | 0.04 | -0.06 | 0.07 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.06 | -1.02% | 1.42% | 11.3% |
| 2 | 0.20 | 0.36 | 1.58% | 1.07% | 8.5% |
| 5 | 0.22 | 0.38 | 1.51% | 0.86% | 6.8% |
| 10 | 0.14 | 0.30 | 0.87% | 0.71% | 5.6% |
| 20 | -0.03 | 0.13 | -0.14% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.53 | 0.51 | 0.55 | 0.51 | 0.57 | 0.54 | 0.68 | 0.84 | 0.81 | 0.68 | 0.69 | 0.75 | 0.72 | 0.72 | 0.80 | 0.80 | 0.78 | 0.73 | 0.71 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.30 | 0.86 | 0.75 |
| 2013 | 0.57 | 0.92 | 0.72 |
| 2014 | 1.17 | -0.10 | -0.30 |
| 2015 | 2.11 | -1.49 | -1.64 |
| 2016 | 0.41 | 0.55 | 0.36 |
| 2017 | 0.92 | -0.53 | -0.69 |
| 2018 | -0.10 | 1.26 | 1.09 |
| 2019 | -0.80 | 1.28 | 1.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.28 | 0.37 |
